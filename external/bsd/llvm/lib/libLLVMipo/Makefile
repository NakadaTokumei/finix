# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMipo

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Transforms/IPO
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Transforms/IPO

SRCS+= \
	AlwaysInliner.cpp \
	Annotation2Metadata.cpp \
	ArgumentPromotion.cpp \
	Attributor.cpp \
	AttributorAttributes.cpp \
	BarrierNoopPass.cpp \
	BlockExtractor.cpp \
	CalledValuePropagation.cpp \
	ConstantMerge.cpp \
	CrossDSOCFI.cpp \
	DeadArgumentElimination.cpp \
	ElimAvailExtern.cpp \
	EmbedBitcodePass.cpp \
	ExpandVariadics.cpp \
	ExtractGV.cpp \
	FatLTOCleanup.cpp \
	ForceFunctionAttrs.cpp \
	FunctionAttrs.cpp \
	FunctionImport.cpp \
	FunctionSpecialization.cpp \
	GlobalDCE.cpp \
	GlobalOpt.cpp \
	GlobalSplit.cpp \
	HotColdSplitting.cpp \
	IPO.cpp \
	IROutliner.cpp \
	InferFunctionAttrs.cpp \
	Inliner.cpp \
	Instrumentor.cpp \
	InstrumentorUtils.cpp \
	InstrumentorConfigFile.cpp \
	InstrumentorStubPrinter.cpp \
	Internalize.cpp \
	LoopExtractor.cpp \
	LowerTypeTests.cpp \
	MemProfContextDisambiguation.cpp \
	MergeFunctions.cpp \
	ModuleInliner.cpp \
	OpenMPOpt.cpp \
	PartialInlining.cpp \
	SampleContextTracker.cpp \
	SampleProfile.cpp \
	SampleProfileMatcher.cpp \
	SampleProfileProbe.cpp \
	SCCP.cpp \
	StripDeadPrototypes.cpp \
	StripSymbols.cpp \
	ThinLTOBitcodeWriter.cpp \
	WholeProgramDevirt.cpp

# TableGen/generated deps from CMake: intrinsics_gen omp_gen
# LLVM LINK_COMPONENTS: AggressiveInstCombine Analysis BitReader BitWriter Core Demangle FrontendOpenMP InstCombine IRReader Demangle Linker Object ProfileData Scalar Support TargetParser TransformUtils Vectorize Instrumentation

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
