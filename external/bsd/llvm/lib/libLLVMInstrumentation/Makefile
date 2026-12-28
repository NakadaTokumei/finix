# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMInstrumentation

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Transforms/Instrumentation
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Transforms/Instrumentation

SRCS+= \
	AddressSanitizer.cpp \
	AllocToken.cpp \
	BoundsChecking.cpp \
	CGProfile.cpp \
	ControlHeightReduction.cpp \
	DataFlowSanitizer.cpp \
	GCOVProfiling.cpp \
	BlockCoverageInference.cpp \
	MemProfInstrumentation.cpp \
	MemProfUse.cpp \
	MemorySanitizer.cpp \
	NumericalStabilitySanitizer.cpp \
	IndirectCallPromotion.cpp \
	InstrProfiling.cpp \
	KCFI.cpp \
	LowerAllowCheckPass.cpp \
	PGOCtxProfFlattening.cpp \
	PGOCtxProfLowering.cpp \
	PGOForceFunctionAttrs.cpp \
	PGOInstrumentation.cpp \
	PGOMemOPSizeOpt.cpp \
	SanitizerCoverage.cpp \
	SanitizerBinaryMetadata.cpp \
	ValueProfileCollector.cpp \
	ThreadSanitizer.cpp \
	TypeSanitizer.cpp \
	HWAddressSanitizer.cpp \
	RealtimeSanitizer.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: Analysis Core Demangle MC Support TargetParser TransformUtils ProfileData

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
