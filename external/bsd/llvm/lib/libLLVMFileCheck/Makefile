# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMFileCheck

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/FileCheck
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/FileCheck

SRCS+= \
	FileCheck.cpp

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
