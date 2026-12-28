# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMFrontendDriver

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Frontend/Driver
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Frontend/Driver

SRCS+= \
	CodeGenOptions.cpp

# TableGen/generated deps from CMake: LLVMAnalysis LLVMTargetParser
# LLVM LINK_COMPONENTS: Core Support Analysis Instrumentation

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
