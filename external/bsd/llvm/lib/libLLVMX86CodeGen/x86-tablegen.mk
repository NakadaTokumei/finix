# Auto-generated X86 TableGen rules from LLVM 23.1.8
.PATH: ${LLVM_SRCDIR}/lib/Target/X86
TABLEGEN_INCLUDES+= -I${LLVM_SRCDIR}/lib/Target/X86

TABLEGEN_SRC+= \
	X86.td

TABLEGEN_OUTPUT.X86.td+= \
	X86GenAsmMatcher.inc|-gen-asm-matcher \
	X86GenAsmWriter.inc|-gen-asm-writer \
	X86GenAsmWriter1.inc|-gen-asm-writer^-asmwriternum=1 \
	X86GenCallingConv.inc|-gen-callingconv \
	X86GenDAGISel.inc|-gen-dag-isel \
	X86GenDisassemblerTables.inc|-gen-disassembler \
	X86GenInstrMapping.inc|-gen-x86-instr-mapping \
	X86GenExegesis.inc|-gen-exegesis \
	X86GenFastISel.inc|-gen-fast-isel \
	X86GenGlobalISel.inc|-gen-global-isel \
	X86GenInstrInfo.inc|-gen-instr-info^-instr-info-expand-mi-operand-info=0 \
	X86GenMnemonicTables.inc|-gen-x86-mnemonic-tables^-asmwriternum=1 \
	X86GenRegisterBank.inc|-gen-register-bank \
	X86GenRegisterInfo.inc|-gen-register-info \
	X86GenSDNodeInfo.inc|-gen-sd-node-info \
	X86GenSubtargetInfo.inc|-gen-subtarget \
	X86GenFoldTables.inc|-gen-x86-fold-tables^-asmwriternum=1 \
	X86GenPreLegalizeGICombiner.inc|-gen-global-isel-combiner^-combiners=X86PreLegalizerCombiner \
	X86GenPostLegalizeGICombiner.inc|-gen-global-isel-combiner^-combiners=X86PostLegalizerCombiner

.include "${.PARSEDIR}/../../tablegen.mk"
