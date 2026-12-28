# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMVectorize

.include <bsd.init.mk>

.PATH: \
	${LLVM_SRCDIR}/lib/Transforms/Vectorize \
	${LLVM_SRCDIR}/lib/Transforms/Vectorize/SLPVectorizer \
	${LLVM_SRCDIR}/lib/Transforms/Vectorize/SandboxVectorizer \
	${LLVM_SRCDIR}/lib/Transforms/Vectorize/SandboxVectorizer/Passes
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Transforms/Vectorize

SRCS+= \
	LoadStoreVectorizer.cpp \
	LoopIdiomVectorize.cpp \
	LoopVectorizationLegality.cpp \
	LoopVectorizationPlanner.cpp \
	LoopVectorize.cpp \
	DependencyGraph.cpp \
	InstrMaps.cpp \
	Interval.cpp \
	Legality.cpp \
	BottomUpVec.cpp \
	LoadStoreVec.cpp \
	PackReuse.cpp \
	RegionsFromBBs.cpp \
	RegionsFromMetadata.cpp \
	SeedCollection.cpp \
	TransactionAcceptOrRevert.cpp \
	TransactionSave.cpp \
	RegionWithScore.cpp \
	SandboxVectorizer.cpp \
	SandboxVectorizerIR.cpp \
	SandboxVectorizerPassBuilder.cpp \
	Scheduler.cpp \
	SeedCollector.cpp \
	VecUtils.cpp \
	SLPUtils.cpp \
	SLPVectorizer.cpp \
	Vectorize.cpp \
	VectorCombine.cpp \
	VPlan.cpp \
	VPlanAnalysis.cpp \
	VPlanConstruction.cpp \
	VPlanPredicator.cpp \
	VPlanRecipes.cpp \
	VPlanTransforms.cpp \
	VPlanUnroll.cpp \
	VPlanVerifier.cpp \
	VPlanUtils.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: Analysis Core Support TransformUtils SandboxIR

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
