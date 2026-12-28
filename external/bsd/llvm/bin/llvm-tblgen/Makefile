# Auto-generated from LLVM 23.1.8 CMakeLists.txt
PROG_CXX=	llvm-tblgen
NOMAN=		yes

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/utils/TableGen ${LLVM_SRCDIR}/utils/TableGen/Basic
CPPFLAGS+= -I${LLVM_SRCDIR}/utils/TableGen

SRCS+= \
	ARMTargetDefEmitter.cpp \
	Attributes.cpp \
	CodeGenIntrinsics.cpp \
	DirectiveEmitter.cpp \
	IntrinsicEmitter.cpp \
	RISCVTargetDefEmitter.cpp \
	RuntimeLibcallsEmitter.cpp \
	RuntimeLibcalls.cpp \
	SDNodeProperties.cpp \
	TableGen.cpp \
	TargetFeaturesEmitter.cpp \
	TargetLibraryInfoEmitter.cpp \
	VTEmitter.cpp \
	AsmMatcherEmitter.cpp \
	AsmWriterEmitter.cpp \
	CallingConvEmitter.cpp \
	CodeEmitterGen.cpp \
	CodeGenMapTable.cpp \
	CompressInstEmitter.cpp \
	CTagsEmitter.cpp \
	DAGISelEmitter.cpp \
	DAGISelMatcher.cpp \
	DAGISelMatcherEmitter.cpp \
	DAGISelMatcherGen.cpp \
	DAGISelMatcherOpt.cpp \
	DecoderEmitter.cpp \
	DecoderTableEmitter.cpp \
	DecoderTree.cpp \
	DFAEmitter.cpp \
	DFAPacketizerEmitter.cpp \
	DisassemblerEmitter.cpp \
	DXILEmitter.cpp \
	ExegesisEmitter.cpp \
	FastISelEmitter.cpp \
	GlobalISelCombinerEmitter.cpp \
	GlobalISelEmitter.cpp \
	InstrDocsEmitter.cpp \
	InstrInfoEmitter.cpp \
	llvm-tblgen.cpp \
	MacroFusionPredicatorEmitter.cpp \
	OptionParserEmitter.cpp \
	OptionRSTEmitter.cpp \
	PseudoLoweringEmitter.cpp \
	RegisterBankEmitter.cpp \
	RegisterInfoEmitter.cpp \
	SDNodeInfoEmitter.cpp \
	SearchableTableEmitter.cpp \
	SubtargetEmitter.cpp \
	WebAssemblyDisassemblerEmitter.cpp \
	X86InstrMappingEmitter.cpp \
	X86DisassemblerTables.cpp \
	X86FoldTablesEmitter.cpp \
	X86MnemonicTables.cpp \
	X86ModRMFilters.cpp \
	X86RecognizableInstr.cpp

LLVM_LIBS+= TableGenCommon TableGen CodeGenTypes Support Demangle

.include "${.PARSEDIR}/../../link.mk"
.include <bsd.prog.mk>
