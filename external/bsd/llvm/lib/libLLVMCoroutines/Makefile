# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMCoroutines

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Transforms/Coroutines
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Transforms/Coroutines

SRCS+= \
	Coroutines.cpp \
	CoroAnnotationElide.cpp \
	CoroCleanup.cpp \
	CoroConditionalWrapper.cpp \
	CoroEarly.cpp \
	CoroElide.cpp \
	CoroFrame.cpp \
	CoroSplit.cpp \
	SuspendCrossingInfo.cpp \
	SpillUtils.cpp \
	MaterializationUtils.cpp

# TableGen/generated deps from CMake: intrinsics_gen LLVMAnalysis
# LLVM LINK_COMPONENTS: Analysis Core IPO Scalar Support TransformUtils TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
