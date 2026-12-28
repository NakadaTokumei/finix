# Pure BSD make config staging for LLVM 23.1.8 (NO cmake, NO configure).
.include <bsd.init.mk>
.include "Makefile.inc"
.include "${LLVM_TOPLEVEL}/lib/Makefile.inc"

realdepends realall: config-stamp need-dl need-terminfo

config-stamp:
	mkdir -p config/include/llvm/Config
	mkdir -p config/include/llvm/Support
	mkdir -p config/include/llvm/Transforms/IPO
	mkdir -p config/tools/clang/include/clang/Config
	mkdir -p config/tools/clang/include/clang/Basic
	cp ${LLVM_TOPLEVEL}/config/llvm/Config/*.def config/include/llvm/Config/
	cp ${LLVM_TOPLEVEL}/config/llvm/Config/*.h   config/include/llvm/Config/
	cp ${LLVM_TOPLEVEL}/config/llvm/Support/*    config/include/llvm/Support/
	cp ${LLVM_TOPLEVEL}/config/llvm/Transforms/IPO/* config/include/llvm/Transforms/IPO/
	cp ${LLVM_TOPLEVEL}/config/clang/Config/*.h  config/tools/clang/include/clang/Config/
	cp ${LLVM_TOPLEVEL}/config/clang/Basic/*     config/tools/clang/include/clang/Basic/
	cp ${LLVM_TOPLEVEL}/config/clang/Basic/VCSVersion.inc config/tools/clang/include/VCSVersion.inc
	touch ${.TARGET}

need-dl:
	printf '#include <dlfcn.h>\nint main(void){void *p; return dladdr(p, p);}' > need-dl.c
	if ${HOST_CC} -o need-dl.out -D_GNU_SOURCE need-dl.c > /dev/null 2>&1; then \
		echo > ${.TARGET}; \
	elif ${HOST_CC} -o need-dl.out -D_GNU_SOURCE need-dl.c -ldl > /dev/null 2>&1; then \
		echo -ldl > ${.TARGET}; \
	else \
		echo > ${.TARGET}; \
	fi

need-terminfo:
	printf '#include <term.h>\nint main(void){return setupterm(0, 0, 0);}' > need-terminfo.c
	for lib in tinfo terminfo ncurses curses; do \
		if ${HOST_CC} -o need-terminfo.out need-terminfo.c -l$$lib > /dev/null 2>&1; then \
			echo -l$$lib > ${.TARGET}; \
			break; \
		fi; \
	done
	test -f ${.TARGET} || echo > ${.TARGET}

CLEANFILES+= config-stamp need-dl need-dl.c need-dl.out need-terminfo need-terminfo.c need-terminfo.out

cleandir: cleandir-llvm
cleandir-llvm: .PHONY
	test ! -d config || rm -rf config

.include <bsd.hostprog.mk>
