# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMFrontendAtomic

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Frontend/Atomic
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Frontend/Atomic

SRCS+= \
	Atomic.cpp

# TableGen/generated deps from CMake: LLVMAnalysis LLVMTargetParser
# LLVM LINK_COMPONENTS: Core Support Analysis

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
