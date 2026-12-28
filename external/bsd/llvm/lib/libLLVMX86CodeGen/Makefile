# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMX86CodeGen

.include <bsd.init.mk>

.PATH: \
	${LLVM_SRCDIR}/lib/Target/X86 \
	${LLVM_SRCDIR}/lib/Target/X86/GISel
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Target/X86

.sinclude "${.PARSEDIR}/x86-tablegen.mk"

SRCS+= \
	X86ArgumentStackSlotRebase.cpp \
	X86AsmPrinter.cpp \
	X86AvoidTrailingCall.cpp \
	X86CallFrameOptimization.cpp \
	X86CallingConv.cpp \
	X86CleanupLocalDynamicTLS.cpp \
	X86CmovConversion.cpp \
	X86CodeGenPassBuilder.cpp \
	X86DomainReassignment.cpp \
	X86GlobalBaseReg.cpp \
	X86LowerTileCopy.cpp \
	X86LowerAMXType.cpp \
	X86LowerAMXIntrinsics.cpp \
	X86TileConfig.cpp \
	X86FastPreTileConfig.cpp \
	X86FastTileConfig.cpp \
	X86PreTileConfig.cpp \
	X86ExpandPseudo.cpp \
	X86FastISel.cpp \
	X86FixupBWInsts.cpp \
	X86FixupLEAs.cpp \
	X86FixupInstTuning.cpp \
	X86FixupVectorConstants.cpp \
	X86AvoidStoreForwardingBlocks.cpp \
	X86DynAllocaExpander.cpp \
	X86FixupSetCC.cpp \
	X86FlagsCopyLowering.cpp \
	X86FloatingPoint.cpp \
	X86FrameLowering.cpp \
	X86ISelDAGToDAG.cpp \
	X86ISelLowering.cpp \
	X86ISelLoweringCall.cpp \
	X86IndirectBranchTracking.cpp \
	X86IndirectThunks.cpp \
	X86InsertVZeroUpper.cpp \
	X86InsertX87Wait.cpp \
	X86InterleavedAccess.cpp \
	X86InstCombineIntrinsic.cpp \
	X86InstrFMA3Info.cpp \
	X86InstrFoldTables.cpp \
	X86InstrInfo.cpp \
	X86CompressEVEX.cpp \
	X86LoadValueInjectionLoadHardening.cpp \
	X86LoadValueInjectionRetHardening.cpp \
	X86MCInstLower.cpp \
	X86MachineFunctionInfo.cpp \
	X86MacroFusion.cpp \
	X86OptimizeLEAs.cpp \
	X86PadShortFunction.cpp \
	X86PartialReduction.cpp \
	X86RegisterInfo.cpp \
	X86ReturnThunks.cpp \
	X86SelectionDAGInfo.cpp \
	X86ShuffleDecodeConstantPool.cpp \
	X86SpeculativeLoadHardening.cpp \
	X86SpeculativeExecutionSideEffectSuppression.cpp \
	X86Subtarget.cpp \
	X86SuppressAPXForReloc.cpp \
	X86TargetMachine.cpp \
	X86TargetObjectFile.cpp \
	X86TargetTransformInfo.cpp \
	X86WinEHState.cpp \
	X86WinEHUnwindV2.cpp \
	X86WinEHUnwindV3.cpp \
	X86CallLowering.cpp \
	X86InstructionSelector.cpp \
	X86LegalizerInfo.cpp \
	X86PostLegalizerCombiner.cpp \
	X86PreLegalizerCombiner.cpp \
	X86RegisterBankInfo.cpp

# LLVM LINK_COMPONENTS: Analysis AsmPrinter CFGuard CodeGen CodeGenTypes Core GlobalISel IRPrinter Instrumentation MC ObjCARC ProfileData Scalar SelectionDAG Support Target TargetParser TransformUtils X86Desc X86Info

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
