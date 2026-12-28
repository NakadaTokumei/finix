#!/usr/bin/env python3
"""
netbsd-sync.py - Subtree 3-way sync utility for upgrading NetBSD userland in finix.

Reads upstream NetBSD base/target trees from a separate local NetBSD/src Git clone
(keeping finix's .git repository small) and performs safe, subtree-scoped 3-way
merges via `git merge-file`, preserving MINIX-only files, __minix guards, and
local Clang/LLVM 23 patches.

Performance optimizations for `--filter=blob:none` partial clones & large subtrees:
  1. Single-request batch promisor prefetch per remote (`git fetch --stdin`)
  2. Single-process binary-safe `git cat-file --batch` blob reader with in-memory cache
  3. Multithreaded 3-way merge & file processing (`--jobs`, default min(8, cpu_count))

Examples:
  # Preview syncing usr.bin/make from minix-base to netbsd-10 (no files modified)
  ./netbsd-sync.py \
    --finix /home/nonebuild/workspace/finix \
    --netbsd-repo /home/nonebuild/workspace/netbsd-src.git \
    --base-ref minix-base/master \
    --target-ref netbsd-10 \
    --dry-run \
    usr.bin/make tools/make

  # Apply sync and record state
  ./netbsd-sync.py \
    --finix /home/nonebuild/workspace/finix \
    --netbsd-repo /home/nonebuild/workspace/netbsd-src.git \
    --base-ref minix-base/master \
    --target-ref netbsd-10 \
    --record /home/nonebuild/workspace/finix-utils/netbsd-sync-state.json \
    share/mk
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple


PROTECTED_PREFIXES = (
    "minix",
    "releasetools",
    "external/bsd/llvm",
    ".git",
    ".gitmodules",
)

MINIX_MARKER_RE = re.compile(rb"\bminix\b", re.IGNORECASE)
PREFETCH_CHUNK_SIZE = 2000


@dataclass
class TreeEntry:
    mode: str  # e.g. '100644', '100755', '120000'
    sha: str


@dataclass
class ActionResult:
    path: str
    status: str
    detail: str = ""


def run_git(
    repo: Path,
    args: List[str],
    check: bool = True,
    input_bytes: Optional[bytes] = None,
) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        input=input_bytes,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=check,
    )


def resolve_ref(repo: Path, ref: str) -> str:
    res = run_git(repo, ["rev-parse", "--verify", f"{ref}^{{commit}}"], check=False)
    if res.returncode != 0:
        err = res.stderr.decode("utf-8", errors="replace").strip()
        raise SystemExit(f"ERROR: cannot resolve ref '{ref}' in {repo}: {err}")
    return res.stdout.decode("ascii").strip()


def list_tree(repo: Path, ref: str, subpaths: List[str]) -> Dict[str, TreeEntry]:
    """Return {relpath: TreeEntry} for all files/symlinks under subpaths in ref."""
    cmd = ["ls-tree", "-r", "-z", ref, "--", *subpaths]
    res = run_git(repo, cmd, check=False)
    if res.returncode != 0:
        return {}
    entries: Dict[str, TreeEntry] = {}
    for raw in res.stdout.split(b"\0"):
        if not raw:
            continue
        meta, path_b = raw.split(b"\t", 1)
        parts = meta.decode("ascii").split()
        mode, obj_type, sha = parts[0], parts[1], parts[2]
        if obj_type != "blob":
            continue
        rel = path_b.decode("utf-8", errors="surrogateescape")
        entries[rel] = TreeEntry(mode=mode, sha=sha)
    return entries


def get_promisor_remotes(repo: Path) -> List[str]:
    """Return list of remote names configured with promisor=true."""
    res = run_git(repo, ["config", "--get-regexp", r"^remote\..*\.promisor$"], check=False)
    if res.returncode != 0:
        return []
    remotes: List[str] = []
    for line in res.stdout.decode("utf-8", errors="replace").splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[1].lower() == "true":
            key = parts[0]  # remote.<name>.promisor
            if key.startswith("remote.") and key.endswith(".promisor"):
                remotes.append(key[len("remote.") : -len(".promisor")])
    return remotes


def guess_remote_for_ref(repo: Path, ref: Optional[str], promisor_remotes: List[str]) -> Optional[str]:
    """Infer which promisor remote owns `ref` (e.g. 'minix-base/master' -> 'minix-base')."""
    if not promisor_remotes:
        return None
    if ref:
        # 1. Explicit <remote>/<branch> prefix
        for r in promisor_remotes:
            if ref.startswith(r + "/") or ref.startswith(f"refs/remotes/{r}/"):
                return r
        # 2. Local branch tracking config: branch.<name>.remote
        branch_name = ref[len("refs/heads/") :] if ref.startswith("refs/heads/") else ref
        cfg = run_git(repo, ["config", "--get", f"branch.{branch_name}.remote"], check=False)
        if cfg.returncode == 0:
            tracked = cfg.stdout.decode("utf-8", errors="replace").strip()
            if tracked in promisor_remotes:
                return tracked
    return "origin" if "origin" in promisor_remotes else promisor_remotes[0]


def list_present_objects(repo: Path) -> Set[str]:
    """List all locally present object SHAs without triggering promisor fetches."""
    res = run_git(
        repo,
        ["cat-file", "--batch-all-objects", "--batch-check=%(objectname)"],
        check=False,
    )
    if res.returncode != 0:
        return set()
    return set(res.stdout.decode("ascii", errors="ignore").splitlines())


def prefetch_missing_blobs(
    repo: Path,
    base_ref: Optional[str],
    target_ref: str,
    base_shas: Set[str],
    target_shas: Set[str],
) -> None:
    """Batch-prefetch missing blobs from promisor remotes in 1 HTTP request per remote."""
    promisor_remotes = get_promisor_remotes(repo)
    if not promisor_remotes:
        return
    if not base_shas and not target_shas:
        return

    present = list_present_objects(repo)
    missing_by_remote: Dict[str, List[str]] = {}

    if base_shas:
        m_base = sorted(base_shas - present)
        if m_base:
            r_base = guess_remote_for_ref(repo, base_ref, promisor_remotes)
            if r_base:
                missing_by_remote.setdefault(r_base, []).extend(m_base)

    if target_shas:
        m_tgt = sorted(target_shas - present)
        if m_tgt:
            r_tgt = guess_remote_for_ref(repo, target_ref, promisor_remotes)
            if r_tgt:
                missing_by_remote.setdefault(r_tgt, []).extend(m_tgt)

    # Deduplicate per remote
    for r in list(missing_by_remote.keys()):
        missing_by_remote[r] = sorted(set(missing_by_remote[r]))
        if not missing_by_remote[r]:
            del missing_by_remote[r]

    if not missing_by_remote:
        return

    def _fetch_remote(remote: str, shas: List[str]) -> Tuple[str, int, float, Optional[str]]:
        t0 = time.monotonic()
        err_msg: Optional[str] = None
        for i in range(0, len(shas), PREFETCH_CHUNK_SIZE):
            chunk = shas[i : i + PREFETCH_CHUNK_SIZE]
            payload = ("\n".join(chunk) + "\n").encode("ascii")
            res = run_git(
                repo,
                [
                    "-c",
                    "fetch.negotiationAlgorithm=noop",
                    "fetch",
                    remote,
                    "--no-tags",
                    "--no-write-fetch-head",
                    "--recurse-submodules=no",
                    "--filter=blob:none",
                    "--stdin",
                ],
                check=False,
                input_bytes=payload,
            )
            if res.returncode != 0:
                err_msg = res.stderr.decode("utf-8", errors="replace").strip()
                break
        return remote, len(shas), time.monotonic() - t0, err_msg

    # Prefetch per remote (if both base and target remotes need blobs, fetch concurrently)
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(missing_by_remote)) as ex:
        futs = [ex.submit(_fetch_remote, r, shas) for r, shas in missing_by_remote.items()]
        for fut in concurrent.futures.as_completed(futs):
            remote, count, elapsed, err = fut.result()
            if err:
                print(
                    f"    prefetch:    WARNING: batch fetch of {count} blob(s) from '{remote}' "
                    f"failed ({err.splitlines()[0] if err else 'unknown error'}); falling back to lazy fetch"
                )
            else:
                print(f"    prefetch:    {count} missing blob(s) from '{remote}' in {elapsed:.2f}s")


def batch_read_blobs(repo: Path, shas: Set[str]) -> Dict[str, bytes]:
    """Read all requested blob SHAs in a single `git cat-file --batch` process."""
    if not shas:
        return {}
    ordered = sorted(shas)
    payload = ("\n".join(ordered) + "\n").encode("ascii")
    res = run_git(repo, ["cat-file", "--batch"], check=True, input_bytes=payload)
    buf = res.stdout
    pos = 0
    total = len(buf)
    cache: Dict[str, bytes] = {}

    for expected_sha in ordered:
        nl = buf.find(b"\n", pos)
        if nl == -1:
            raise RuntimeError(f"Unexpected EOF from git cat-file --batch for {expected_sha}")
        header = buf[pos:nl].decode("ascii")
        pos = nl + 1
        parts = header.split()
        if len(parts) >= 2 and parts[1] == "missing":
            raise RuntimeError(f"Blob {expected_sha} missing in {repo}")
        if len(parts) < 3:
            raise RuntimeError(f"Malformed git cat-file --batch header: {header!r}")
        sha, _obj_type, size_s = parts[0], parts[1], parts[2]
        size = int(size_s)
        end = pos + size
        if end > total:
            raise RuntimeError(f"Truncated blob {sha} in git cat-file --batch")
        cache[sha] = buf[pos:end]
        pos = end + 1  # skip trailing '\n'

    return cache


def list_working_files(root: Path, subpaths: List[str]) -> Dict[str, str]:
    """Return {relpath: mode} for existing files/symlinks under subpaths in finix."""
    found: Dict[str, str] = {}
    for sp in subpaths:
        target = root / sp
        if not target.exists() and not target.is_symlink():
            continue
        if target.is_symlink():
            found[sp] = "120000"
        elif target.is_file():
            st = target.lstat()
            found[sp] = "100755" if (st.st_mode & stat.S_IXUSR) else "100644"
        elif target.is_dir():
            for dirpath, dirnames, filenames in os.walk(target):
                dirnames[:] = [d for d in dirnames if d != ".git"]
                for fn in filenames:
                    full = Path(dirpath) / fn
                    rel = full.relative_to(root).as_posix()
                    st = full.lstat()
                    if stat.S_ISLNK(st.st_mode):
                        found[rel] = "120000"
                    else:
                        found[rel] = "100755" if (st.st_mode & stat.S_IXUSR) else "100644"
                # Also catch directory symlinks
                for d in list(dirnames):
                    full = Path(dirpath) / d
                    if full.is_symlink():
                        rel = full.relative_to(root).as_posix()
                        found[rel] = "120000"
                        dirnames.remove(d)
    return found


def read_working_file(path: Path, mode: str) -> bytes:
    if mode == "120000":
        return os.readlink(path).encode("utf-8", errors="surrogateescape")
    return path.read_bytes()


def write_working_file(path: Path, content: bytes, mode: str, fs_lock: threading.Lock) -> None:
    with fs_lock:
        path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_symlink() or path.exists():
        path.unlink()
    if mode == "120000":
        os.symlink(content.decode("utf-8", errors="surrogateescape"), path)
    else:
        path.write_bytes(content)
        perm = 0o755 if mode == "100755" else 0o644
        os.chmod(path, perm)


def remove_working_file(root: Path, rel: str, fs_lock: threading.Lock) -> None:
    p = root / rel
    with fs_lock:
        if p.is_symlink() or p.exists():
            p.unlink()
        # Prune empty parent directories up to root
        cur = p.parent
        while cur != root and cur.exists():
            try:
                cur.rmdir()
            except OSError:
                break
            cur = cur.parent


def is_binary(*blobs: Optional[bytes]) -> bool:
    for b in blobs:
        if b is not None and b"\x00" in b:
            return True
    return False


def merge_three_way(
    cur_bytes: bytes,
    base_bytes: bytes,
    tgt_bytes: bytes,
    base_label: str,
    target_label: str,
) -> Tuple[int, bytes]:
    """Run `git merge-file -p` on temporary files and return (returncode, merged_bytes)."""
    with tempfile.TemporaryDirectory(prefix="netbsd-sync-") as tmp:
        td = Path(tmp)
        f_cur = td / "cur"
        f_base = td / "base"
        f_tgt = td / "tgt"
        f_cur.write_bytes(cur_bytes)
        f_base.write_bytes(base_bytes)
        f_tgt.write_bytes(tgt_bytes)
        res = subprocess.run(
            [
                "git",
                "merge-file",
                "-p",
                "-L",
                "finix (current)",
                "-L",
                base_label,
                "-L",
                target_label,
                str(f_cur),
                str(f_base),
                str(f_tgt),
            ],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        return res.returncode, res.stdout


def normalize_subpaths(raw_paths: List[str]) -> List[str]:
    out: List[str] = []
    for p in raw_paths:
        norm = Path(p).as_posix().strip("/")
        if not norm or norm == "." or norm.startswith(".."):
            raise SystemExit(f"ERROR: invalid relative subpath '{p}'")
        out.append(norm)
    return out


def check_protected(subpaths: List[str], allow_protected: bool) -> None:
    if allow_protected:
        return
    for sp in subpaths:
        for pref in PROTECTED_PREFIXES:
            if sp == pref or sp.startswith(pref + "/"):
                raise SystemExit(
                    f"ERROR: '{sp}' is a protected path ({pref}). "
                    f"Pass --allow-protected if you really intend to sync it."
                )


def check_clean_subpaths(finix_repo: Path, subpaths: List[str], allow_dirty: bool) -> None:
    if allow_dirty:
        return
    res = run_git(finix_repo, ["status", "--porcelain", "--", *subpaths], check=False)
    dirty = res.stdout.decode("utf-8", errors="replace").strip()
    if dirty:
        raise SystemExit(
            "ERROR: finix working tree has uncommitted changes in target path(s):\n"
            f"{dirty}\n"
            "Commit/stash them first or pass --allow-dirty."
        )


def collect_needed_blobs(
    all_paths: List[str],
    base_sha: Optional[str],
    base_tree: Dict[str, TreeEntry],
    target_tree: Dict[str, TreeEntry],
    finix_files: Dict[str, str],
) -> Tuple[Set[str], Set[str]]:
    """Determine minimal sets of (base_shas, target_shas) that actually need to be read."""
    base_needed: Set[str] = set()
    target_needed: Set[str] = set()

    for rel in all_paths:
        b_ent = base_tree.get(rel)
        t_ent = target_tree.get(rel)
        f_mode = finix_files.get(rel)

        if not base_sha:
            if t_ent is not None:
                target_needed.add(t_ent.sha)
            continue

        if b_ent is None and t_ent is None:
            continue
        if b_ent is not None and t_ent is None:
            if f_mode is not None:
                base_needed.add(b_ent.sha)
            continue
        if b_ent is None and t_ent is not None:
            target_needed.add(t_ent.sha)
            continue

        assert b_ent is not None and t_ent is not None
        if b_ent.sha == t_ent.sha and b_ent.mode == t_ent.mode:
            continue
        if f_mode is None:
            continue
        base_needed.add(b_ent.sha)
        target_needed.add(t_ent.sha)

    return base_needed, target_needed


def sync_subtrees(args: argparse.Namespace) -> int:
    t_start = time.monotonic()
    finix_repo = Path(args.finix).resolve()
    netbsd_repo = Path(args.netbsd_repo).resolve()
    subpaths = normalize_subpaths(args.paths)

    if not (finix_repo / ".git").exists():
        raise SystemExit(f"ERROR: {finix_repo} is not a Git repository.")
    if not (netbsd_repo / ".git").exists() and not (netbsd_repo / "HEAD").exists():
        raise SystemExit(f"ERROR: {netbsd_repo} is not a Git repository.")

    check_protected(subpaths, args.allow_protected)
    check_clean_subpaths(finix_repo, subpaths, args.allow_dirty or args.dry_run)

    target_sha = resolve_ref(netbsd_repo, args.target_ref)
    base_sha = resolve_ref(netbsd_repo, args.base_ref) if args.base_ref else None
    jobs = max(1, args.jobs)

    mode_str = "3-way" if base_sha else "2-way (no --base-ref)"
    dry_str = " [DRY-RUN]" if args.dry_run else ""
    print(f"==> netbsd-sync ({mode_str}){dry_str}")
    print(f"    finix:       {finix_repo}")
    print(f"    netbsd-repo: {netbsd_repo}")
    if base_sha:
        print(f"    base-ref:    {args.base_ref} ({base_sha[:12]})")
    print(f"    target-ref:  {args.target_ref} ({target_sha[:12]})")
    print(f"    paths:       {', '.join(subpaths)}")
    print(f"    jobs:        {jobs}")

    target_tree = list_tree(netbsd_repo, target_sha, subpaths)
    base_tree = list_tree(netbsd_repo, base_sha, subpaths) if base_sha else {}
    finix_files = list_working_files(finix_repo, subpaths)

    if not target_tree and not base_tree:
        raise SystemExit(
            f"ERROR: none of {subpaths} exist in NetBSD target '{args.target_ref}'."
        )

    all_paths = sorted(set(target_tree.keys()) | set(base_tree.keys()) | set(finix_files.keys()))

    # 1. Prefetch all missing promisor blobs in bulk (1 HTTP request per remote)
    base_needed, target_needed = collect_needed_blobs(
        all_paths, base_sha, base_tree, target_tree, finix_files
    )
    prefetch_missing_blobs(netbsd_repo, args.base_ref, args.target_ref, base_needed, target_needed)

    # 2. Read all needed blobs in a single `git cat-file --batch` call
    blob_cache = batch_read_blobs(netbsd_repo, base_needed | target_needed)

    base_label = f"netbsd-base ({args.base_ref})" if args.base_ref else "netbsd-base"
    target_label = f"netbsd-target ({args.target_ref})"
    fs_lock = threading.Lock()

    def process_one(rel: str) -> ActionResult:
        b_ent = base_tree.get(rel)
        t_ent = target_tree.get(rel)
        f_mode = finix_files.get(rel)

        # 2-way safe fallback when --base-ref is not provided
        if not base_sha:
            if t_ent is None:
                return ActionResult(rel, "SKIP_MINIX_ONLY")
            t_bytes = blob_cache[t_ent.sha]
            if f_mode is None:
                if not args.dry_run:
                    write_working_file(finix_repo / rel, t_bytes, t_ent.mode, fs_lock)
                return ActionResult(rel, "ADD")
            f_bytes = read_working_file(finix_repo / rel, f_mode)
            if f_bytes == t_bytes and f_mode == t_ent.mode:
                return ActionResult(rel, "UNCHANGED")
            if MINIX_MARKER_RE.search(f_bytes):
                return ActionResult(
                    rel,
                    "CONFLICT_2WAY_MINIX",
                    "contains 'minix' marker; pass --base-ref for 3-way merge",
                )
            if not args.dry_run:
                write_working_file(finix_repo / rel, t_bytes, t_ent.mode, fs_lock)
            return ActionResult(rel, "UPDATE_2WAY")

        # --- Full 3-way merge logic ---
        # Case 1: Only in finix (never existed in base or target)
        if b_ent is None and t_ent is None:
            return ActionResult(rel, "SKIP_MINIX_ONLY")

        # Case 2: Deleted in NetBSD between base and target
        if b_ent is not None and t_ent is None:
            if f_mode is None:
                return ActionResult(rel, "UNCHANGED")
            f_bytes = read_working_file(finix_repo / rel, f_mode)
            b_bytes = blob_cache[b_ent.sha]
            if f_bytes == b_bytes:
                if args.no_delete:
                    return ActionResult(rel, "SKIP_NO_DELETE")
                if not args.dry_run:
                    remove_working_file(finix_repo, rel, fs_lock)
                return ActionResult(rel, "DELETE")
            return ActionResult(
                rel,
                "CONFLICT_MOD_DEL",
                "modified in finix, deleted in NetBSD target (kept finix file)",
            )

        # Case 3: Newly added in NetBSD target (not in base)
        if b_ent is None and t_ent is not None:
            t_bytes = blob_cache[t_ent.sha]
            if f_mode is None:
                if not args.dry_run:
                    write_working_file(finix_repo / rel, t_bytes, t_ent.mode, fs_lock)
                return ActionResult(rel, "ADD")
            f_bytes = read_working_file(finix_repo / rel, f_mode)
            if f_bytes == t_bytes and f_mode == t_ent.mode:
                return ActionResult(rel, "UNCHANGED")
            return ActionResult(
                rel,
                "CONFLICT_ADD_ADD",
                "added independently in finix and NetBSD target (kept finix file)",
            )

        # Case 4: Present in both base and target
        assert b_ent is not None and t_ent is not None
        if b_ent.sha == t_ent.sha and b_ent.mode == t_ent.mode:
            return ActionResult(rel, "UNCHANGED")

        if f_mode is None:
            return ActionResult(
                rel,
                "SKIP_REMOVED_IN_FINIX",
                "deleted in finix, updated in NetBSD target (kept deleted)",
            )

        f_bytes = read_working_file(finix_repo / rel, f_mode)
        t_bytes = blob_cache[t_ent.sha]
        if f_bytes == t_bytes and f_mode == t_ent.mode:
            return ActionResult(rel, "UNCHANGED")

        b_bytes = blob_cache[b_ent.sha]
        if f_bytes == b_bytes:
            if not args.dry_run:
                write_working_file(finix_repo / rel, t_bytes, t_ent.mode, fs_lock)
            return ActionResult(rel, "UPDATE")

        # Modified in BOTH finix and NetBSD target -> 3-way merge
        if f_mode == "120000" or b_ent.mode == "120000" or t_ent.mode == "120000":
            return ActionResult(
                rel,
                "CONFLICT_SYMLINK",
                "symlink changed in both finix and NetBSD target",
            )

        if is_binary(f_bytes, b_bytes, t_bytes):
            return ActionResult(
                rel,
                "CONFLICT_BINARY",
                "binary file modified in both finix and NetBSD target",
            )

        rc, merged = merge_three_way(f_bytes, b_bytes, t_bytes, base_label, target_label)
        out_mode = t_ent.mode if f_mode == b_ent.mode else f_mode
        if rc == 0:
            if not args.dry_run:
                write_working_file(finix_repo / rel, merged, out_mode, fs_lock)
            return ActionResult(rel, "MERGE_CLEAN")
        if rc > 0:
            if not args.dry_run:
                write_working_file(finix_repo / rel, merged, out_mode, fs_lock)
            return ActionResult(
                rel,
                "CONFLICT_MERGE",
                f"{rc} conflict hunk(s) written with standard markers",
            )
        return ActionResult(rel, "CONFLICT_ERROR", f"git merge-file failed (rc={rc})")

    # 3. Execute comparisons & 3-way merges in parallel (preserving sorted path order)
    if jobs == 1 or len(all_paths) <= 4:
        results = [process_one(rel) for rel in all_paths]
    else:
        with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as ex:
            results = list(ex.map(process_one, all_paths))

    # Print per-file actions (skip UNCHANGED unless --verbose)
    print("")
    counts: Dict[str, int] = {}
    conflicts: List[ActionResult] = []
    for r in results:
        counts[r.status] = counts.get(r.status, 0) + 1
        if r.status.startswith("CONFLICT"):
            conflicts.append(r)
        if r.status != "UNCHANGED" or args.verbose:
            suffix = f"  ({r.detail})" if r.detail else ""
            print(f"  [{r.status:21s}] {r.path}{suffix}")

    elapsed_total = time.monotonic() - t_start
    print(f"\n==> Summary ({elapsed_total:.2f}s)")
    for k in sorted(counts.keys()):
        print(f"    {k:22s}: {counts[k]}")

    if conflicts:
        print(f"\n==> {len(conflicts)} conflict(s) require manual resolution:")
        for c in conflicts:
            print(f"    - {c.path}: {c.detail}")

    if args.record and not args.dry_run:
        record_path = Path(args.record)
        state: Dict[str, object] = {}
        if record_path.exists():
            state = json.loads(record_path.read_text(encoding="utf-8"))
        now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
        for sp in subpaths:
            sp_conflicts = [c.path for c in conflicts if c.path == sp or c.path.startswith(sp + "/")]
            state[sp] = {
                "base_ref": args.base_ref,
                "base_sha": base_sha,
                "target_ref": args.target_ref,
                "target_sha": target_sha,
                "synced_at": now_iso,
                "conflicts": sp_conflicts,
            }
        record_path.parent.mkdir(parents=True, exist_ok=True)
        record_path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(f"\n==> Recorded sync state to {record_path}")

    return 2 if conflicts else 0


def parse_args(argv: List[str]) -> argparse.Namespace:
    default_jobs = min(8, os.cpu_count() or 4)
    p = argparse.ArgumentParser(
        description="Subtree-scoped 3-way NetBSD userland sync utility for finix."
    )
    p.add_argument("--finix", required=True, help="Path to finix Git repository")
    p.add_argument(
        "--netbsd-repo",
        required=True,
        help="Path to separate local NetBSD/src Git repository",
    )
    p.add_argument(
        "--base-ref",
        default=None,
        help="Upstream NetBSD base ref for 3-way merge (e.g. minix-base/master)",
    )
    p.add_argument(
        "--target-ref",
        required=True,
        help="Upstream NetBSD target ref (e.g. netbsd-10, netbsd-10-0-RELEASE, trunk)",
    )
    p.add_argument(
        "-j",
        "--jobs",
        type=int,
        default=default_jobs,
        help=f"Worker threads for parallel 3-way merge (default: {default_jobs})",
    )
    p.add_argument(
        "-n",
        "--dry-run",
        action="store_true",
        help="Preview all actions and conflict counts without modifying any files",
    )
    p.add_argument(
        "--no-delete",
        action="store_true",
        help="Do not delete files removed between base-ref and target-ref",
    )
    p.add_argument(
        "--allow-protected",
        action="store_true",
        help="Allow syncing protected paths (minix/, releasetools/, external/bsd/llvm/)",
    )
    p.add_argument(
        "--allow-dirty",
        action="store_true",
        help="Allow running when target paths in finix have uncommitted changes",
    )
    p.add_argument(
        "--record",
        default=None,
        help="Optional JSON file path to record synced subtrees and target SHAs",
    )
    p.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Also print UNCHANGED files",
    )
    p.add_argument(
        "paths",
        nargs="+",
        help="One or more relative subtrees/files to sync (e.g. usr.bin/make share/mk)",
    )
    return p.parse_args(argv)


def main(argv: List[str]) -> int:
    args = parse_args(argv)
    return sync_subtrees(args)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))