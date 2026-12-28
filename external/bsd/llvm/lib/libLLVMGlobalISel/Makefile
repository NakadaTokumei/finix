# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMGlobalISel

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/CodeGen/GlobalISel
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/CodeGen/GlobalISel

SRCS+= \
	CSEInfo.cpp \
	GISelValueTracking.cpp \
	CSEMIRBuilder.cpp \
	CallLowering.cpp \
	GlobalISel.cpp \
	Combiner.cpp \
	CombinerHelper.cpp \
	CombinerHelperArtifacts.cpp \
	CombinerHelperCasts.cpp \
	CombinerHelperCompares.cpp \
	CombinerHelperVectorOps.cpp \
	GIMatchTableExecutor.cpp \
	GISelChangeObserver.cpp \
	IRTranslator.cpp \
	InlineAsmLowering.cpp \
	InstructionSelect.cpp \
	InstructionSelector.cpp \
	LegalityPredicates.cpp \
	LegalizeMutations.cpp \
	Legalizer.cpp \
	LegalizerHelper.cpp \
	LegalizerInfo.cpp \
	LoadStoreOpt.cpp \
	Localizer.cpp \
	LostDebugLocObserver.cpp \
	MachineFloatingPointPredicateUtils.cpp \
	MachineIRBuilder.cpp \
	RegBankSelect.cpp \
	Utils.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: Analysis CodeGen CodeGenTypes Core MC SelectionDAG Support Target TransformUtils

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
