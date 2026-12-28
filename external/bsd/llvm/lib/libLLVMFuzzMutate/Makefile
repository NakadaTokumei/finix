# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMFuzzMutate

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/FuzzMutate
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/FuzzMutate

SRCS+= \
	IRMutator.cpp \
	OpDescriptor.cpp \
	Operations.cpp \
	RandomIRBuilder.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: Analysis BitReader BitWriter Core Scalar Support TargetParser TransformUtils

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
