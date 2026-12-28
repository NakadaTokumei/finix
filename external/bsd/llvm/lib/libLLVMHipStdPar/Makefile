# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMHipStdPar

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Transforms/HipStdPar
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Transforms/HipStdPar

SRCS+= \
	HipStdPar.cpp

# TableGen/generated deps from CMake: intrinsics_gen LLVMAnalysis
# LLVM LINK_COMPONENTS: Analysis Core Support TransformUtils

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
