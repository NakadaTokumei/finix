#!/usr/bin/env python3
"""Parse NetBSD/MINIX checkflist output and update distrib/sets/lists/minix-*/mi.

Usage examples:
  # 1. Run checkflist directly and preview diff
  ./releasetools/update_flist.py --run --dry-run

  # 2. Apply directly after preview
  ./releasetools/update_flist.py --run

  # 3. Pipe build.sh / nbmake checkflist output
  ./build.sh ... |& ./releasetools/update_flist.py --dry-run

  # 4. Read from saved log file (with optional condition tag for new entries)
  ./releasetools/update_flist.py --input checkflist.log --flag crypto --dry-run
"""

from __future__ import annotations

import argparse
import difflib
import glob
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

HEADER = """#
# Sorted using sort_set.pl in releasetools.
# to add an entry simply add it at the end of the
# file and run
# ../../../../releasetools/sort_set.pl < mi > out
# mv out mi
#
"""

SETS = ("minix-base", "minix-comp", "minix-debug", "minix-man")

# Match versioned shared library paths like ./usr/lib/liblzma.so.2.0.1
VERSIONED_SO_RE = re.compile(r"^\./usr/lib/(lib[^/]+\.so\.\d+\.\d+(?:\.\d+)*)$")


def parse_checkflist(text: str) -> Tuple[List[str], List[str]]:
    """Extract (extra_files, missing_files) from checkflist output."""
    extra: List[str] = []
    missing: List[str] = []
    mode: Optional[str] = None

    for raw in text.splitlines():
        line = raw.strip()
        if "extra files in DESTDIR" in line:
            mode = "extra"
            continue
        if "missing files in DESTDIR" in line:
            mode = "missing"
            continue
        if line.startswith("=========") and "end of" in line:
            mode = None
            continue
        if line.startswith("========") and "end of" in line:
            mode = None
            continue

        if mode in ("extra", "missing") and line.startswith("./"):
            if mode == "extra":
                extra.append(line)
            else:
                missing.append(line)

    return extra, missing


def route_extra(path: str, flag: Optional[str] = None) -> Tuple[str, Optional[str]]:
    """Return (set_name, condition) for a newly added DESTDIR path."""
    if path.startswith("./usr/man/") or path.startswith("./usr/share/man/"):
        return "minix-man", flag
    if path.startswith("./usr/libdata/debug/"):
        cond = f"{flag},debug" if flag else "debug"
        return "minix-debug", cond
    if path.startswith("./usr/lib/") and path.endswith("_g.a"):
        cond = f"{flag},debuglib" if flag else "debuglib"
        return "minix-debug", cond
    if path.startswith("./usr/lib/bc/"):
        cond = f"{flag},bitcode" if flag else "bitcode"
        return "minix-comp", cond
    if path.startswith("./usr/include/"):
        return "minix-comp", flag
    if path.startswith("./usr/lib/") and path.endswith(".a"):
        return "minix-comp", flag
    return "minix-base", flag


def load_mi(path: Path) -> Dict[str, Tuple[str, str, Optional[str]]]:
    """Load an mi file using the exact key semantics of releasetools/sort_set.pl."""
    entries: Dict[str, Tuple[str, str, Optional[str]]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.lstrip().startswith("#"):
            continue
        parts = line.split()
        if len(parts) >= 3:
            f, s, c = parts[0], parts[1], parts[2]
            entries[f"{f}.{c}"] = (f, s, c)
        elif len(parts) == 2:
            f, s = parts[0], parts[1]
            entries[f"{f}."] = (f, s, None)
    return entries


def format_mi(entries: Dict[str, Tuple[str, str, Optional[str]]]) -> str:
    """Format entries identically to releasetools/sort_set.pl."""
    out: List[str] = [HEADER]
    for key in sorted(entries.keys()):
        f, s, c = entries[key]
        f_col = f"{f:<55} " if len(f) < 56 else f"{f} "
        if c is not None:
            s_col = f"{s:<15} " if len(s) < 16 else f"{s} "
            out.append(f"{f_col}{s_col}{c}\n")
        else:
            out.append(f"{f_col}{s}\n")
    return "".join(out)


def mark_obsolete(
    all_sets: Dict[str, Dict[str, Tuple[str, str, Optional[str]]]], target_path: str
) -> bool:
    """Mark any active entry for target_path as obsolete across all sets."""
    changed = False
    for set_name, entries in all_sets.items():
        matching_keys = [
            k
            for k, (f, _s, c) in entries.items()
            if f == target_path and c != "obsolete"
        ]
        for k in matching_keys:
            f, s, _c = entries.pop(k)
            entries[f"{f}.obsolete"] = (f, s, "obsolete")
            changed = True
    return changed


def add_entry(
    all_sets: Dict[str, Dict[str, Tuple[str, str, Optional[str]]]],
    set_name: str,
    target_path: str,
    cond: Optional[str],
) -> None:
    """Add or reactivate target_path in set_name."""
    entries = all_sets[set_name]
    # Remove obsolete entry if the file came back
    entries.pop(f"{target_path}.obsolete", None)
    key = f"{target_path}.{cond or ''}"
    entries[key] = (target_path, set_name, cond)


def run_checkflist(finix_root: Path, objdir: Path, arch: str) -> str:
    """Run nbmake-<arch> checkflist inside distrib/sets and return combined output."""
    pattern = str(objdir / "tooldir.*" / "bin" / f"nbmake-{arch}")
    matches = sorted(glob.glob(pattern))
    if not matches:
        raise FileNotFoundError(
            f"Could not find nbmake-{arch} matching {pattern}. "
            "Pass --objdir or pipe checkflist output via stdin."
        )
    nbmake = matches[-1]
    sets_dir = finix_root / "distrib" / "sets"
    proc = subprocess.run(
        [nbmake, "checkflist"],
        cwd=sets_dir,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    return proc.stdout


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Update MINIX distrib/sets/lists/minix-*/mi from checkflist output."
    )
    parser.add_argument(
        "--finix",
        type=Path,
        default=Path.cwd(),
        help="Path to finix repository root (default: current directory)",
    )
    parser.add_argument(
        "--objdir",
        type=Path,
        default=None,
        help="Path to objdir for --run (default: <finix>/../obj.<arch>)",
    )
    parser.add_argument(
        "--arch",
        default="i386",
        help="Target architecture for --run (default: i386)",
    )
    parser.add_argument(
        "--run",
        action="store_true",
        help="Run nbmake-<arch> checkflist automatically instead of reading stdin",
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=None,
        help="Read checkflist output from a file instead of stdin",
    )
    parser.add_argument(
        "--flag",
        default=None,
        help="Optional condition flag to attach to newly added entries (e.g. crypto)",
    )
    parser.add_argument(
        "--no-debug-sync",
        action="store_true",
        help="Do not auto-sync minix-debug/mi entries for versioned .so files",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show unified diff without modifying any files",
    )
    args = parser.parse_args()

    finix_root = args.finix.resolve()
    lists_dir = finix_root / "distrib" / "sets" / "lists"
    if not lists_dir.is_dir():
        print(f"error: {lists_dir} not found", file=sys.stderr)
        return 1

    if args.run:
        objdir = (args.objdir or (finix_root.parent / f"obj.{args.arch}")).resolve()
        raw_output = run_checkflist(finix_root, objdir, args.arch)
    elif args.input:
        raw_output = args.input.read_text(encoding="utf-8")
    else:
        if sys.stdin.isatty():
            print(
                "Paste checkflist output and press Ctrl-D (or pass --run / --input):",
                file=sys.stderr,
            )
        raw_output = sys.stdin.read()

    extra, missing = parse_checkflist(raw_output)
    if not extra and not missing:
        print("No extra or missing files found in checkflist output.")
        return 0

    print(f"Parsed {len(extra)} extra file(s), {len(missing)} missing file(s).")

    mi_paths = {s: lists_dir / s / "mi" for s in SETS}
    originals = {s: p.read_text(encoding="utf-8") for s, p in mi_paths.items()}
    all_sets = {s: load_mi(p) for s, p in mi_paths.items()}

    for path in missing:
        found = mark_obsolete(all_sets, path)
        if not found:
            print(f"warning: missing path not found in active flists: {path}", file=sys.stderr)
        if not args.no_debug_sync:
            m = VERSIONED_SO_RE.match(path)
            if m:
                dbg_path = f"./usr/libdata/debug/usr/lib/{m.group(1)}.debug"
                mark_obsolete(all_sets, dbg_path)

    for path in extra:
        set_name, cond = route_extra(path, args.flag)
        add_entry(all_sets, set_name, path, cond)
        if not args.no_debug_sync:
            m = VERSIONED_SO_RE.match(path)
            if m:
                dbg_path = f"./usr/libdata/debug/usr/lib/{m.group(1)}.debug"
                dbg_cond = f"{args.flag},debug" if args.flag else "debug"
                add_entry(all_sets, "minix-debug", dbg_path, dbg_cond)

    any_change = False
    for s in SETS:
        updated = format_mi(all_sets[s])
        if updated == originals[s]:
            continue
        any_change = True
        rel = mi_paths[s].relative_to(finix_root)
        diff = difflib.unified_diff(
            originals[s].splitlines(keepends=True),
            updated.splitlines(keepends=True),
            fromfile=f"a/{rel}",
            tofile=f"b/{rel}",
        )
        sys.stdout.writelines(diff)
        if not args.dry_run:
            mi_paths[s].write_text(updated, encoding="utf-8")

    if not any_change:
        print("No flist changes needed.")
    elif args.dry_run:
        print("\n[dry-run] No files were modified.")
    else:
        print("\nUpdated flist files successfully.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())