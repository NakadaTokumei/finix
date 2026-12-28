# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMFuzzerCLI

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/FuzzMutate
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/FuzzMutate

SRCS+= \
	FuzzerCLI.cpp

# LLVM LINK_COMPONENTS: Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
