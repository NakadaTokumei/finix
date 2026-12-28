# Bootstrap stage 1: generate MIN_TABLEGEN headers (e.g. GenVT.inc) in tools/llvm-include objdir
.include <bsd.init.mk>

obj: .PHONY
	cd ${.CURDIR}/../llvm-include && ${MAKE} obj

realdepend realall: .PHONY
	cd ${.CURDIR}/../llvm-include && ${MAKE} MIN_TABLEGEN_ONLY=yes dependall

install: .PHONY
