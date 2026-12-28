# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMFrontendHLSL

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Frontend/HLSL
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Frontend/HLSL

SRCS+= \
	CBuffer.cpp \
	HLSLBinding.cpp \
	HLSLResource.cpp \
	HLSLRootSignature.cpp \
	RootSignatureMetadata.cpp \
	RootSignatureValidations.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: BinaryFormat Core Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
