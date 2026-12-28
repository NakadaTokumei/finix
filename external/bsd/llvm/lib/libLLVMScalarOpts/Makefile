# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMScalarOpts

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Transforms/Scalar
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Transforms/Scalar

SRCS+= \
	ADCE.cpp \
	AlignmentFromAssumptions.cpp \
	AnnotationRemarks.cpp \
	BDCE.cpp \
	CallSiteSplitting.cpp \
	ConstantHoisting.cpp \
	ConstraintElimination.cpp \
	CorrelatedValuePropagation.cpp \
	DCE.cpp \
	DeadStoreElimination.cpp \
	DFAJumpThreading.cpp \
	DivRemPairs.cpp \
	DropUnnecessaryAssumes.cpp \
	EarlyCSE.cpp \
	ExpandMemCmp.cpp \
	FlattenCFGPass.cpp \
	Float2Int.cpp \
	GuardWidening.cpp \
	GVN.cpp \
	GVNHoist.cpp \
	GVNSink.cpp \
	IVUsersPrinter.cpp \
	InductiveRangeCheckElimination.cpp \
	IndVarSimplify.cpp \
	InferAddressSpaces.cpp \
	InferAlignment.cpp \
	InstSimplifyPass.cpp \
	JumpThreading.cpp \
	JumpTableToSwitch.cpp \
	LICM.cpp \
	LoopAccessAnalysisPrinter.cpp \
	LoopBoundSplit.cpp \
	LoopSink.cpp \
	LoopDeletion.cpp \
	LoopDataPrefetch.cpp \
	LoopDistribute.cpp \
	LoopFuse.cpp \
	LoopIdiomRecognize.cpp \
	LoopInstSimplify.cpp \
	LoopInterchange.cpp \
	LoopFlatten.cpp \
	LoopLoadElimination.cpp \
	LoopPassManager.cpp \
	LoopPredication.cpp \
	LoopRotation.cpp \
	LoopSimplifyCFG.cpp \
	LoopStrengthReduce.cpp \
	LoopTermFold.cpp \
	LoopUnrollPass.cpp \
	LoopUnrollAndJamPass.cpp \
	LoopVersioningLICM.cpp \
	LowerAtomicPass.cpp \
	LowerConstantIntrinsics.cpp \
	LowerExpectIntrinsic.cpp \
	LowerGuardIntrinsic.cpp \
	LowerMatrixIntrinsics.cpp \
	LowerWidenableCondition.cpp \
	MakeGuardsExplicit.cpp \
	MemCpyOptimizer.cpp \
	MergeICmps.cpp \
	MergedLoadStoreMotion.cpp \
	NaryReassociate.cpp \
	NewGVN.cpp \
	PartiallyInlineLibCalls.cpp \
	PlaceSafepoints.cpp \
	Reassociate.cpp \
	Reg2Mem.cpp \
	RewriteStatepointsForGC.cpp \
	SCCP.cpp \
	SROA.cpp \
	Scalar.cpp \
	Scalarizer.cpp \
	ScalarizeMaskedMemIntrin.cpp \
	SeparateConstOffsetFromGEP.cpp \
	SimpleLoopUnswitch.cpp \
	SimplifyCFGPass.cpp \
	Sink.cpp \
	SpeculativeExecution.cpp \
	StraightLineStrengthReduce.cpp \
	StructurizeCFG.cpp \
	TailRecursionElimination.cpp \
	WarnMissedTransforms.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: AggressiveInstCombine Analysis Core InstCombine ProfileData Support TransformUtils

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
