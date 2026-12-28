# Auto-generated from LLVM 23.1.8 CMakeLists.txt
LIB=	LLVMTableGenCommon

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/utils/TableGen/Common ${LLVM_SRCDIR}/utils/TableGen/Common/GlobalISel ${LLVM_SRCDIR}/utils/TableGen/Common/GlobalISel/MatchTable
CPPFLAGS+= -I${LLVM_SRCDIR}/utils/TableGen

SRCS+= \
	MatchTable.cpp \
	Matchers.cpp \
	GISelTypes.cpp \
	CodeExpander.cpp \
	CombinerUtils.cpp \
	CXXPredicates.cpp \
	GlobalISelMatchTableExecutorEmitter.cpp \
	PatternParser.cpp \
	Patterns.cpp \
	AsmWriterInst.cpp \
	CodeGenDAGPatterns.cpp \
	CodeGenHwModes.cpp \
	CodeGenInstAlias.cpp \
	CodeGenInstruction.cpp \
	CodeGenRegisters.cpp \
	CodeGenSchedule.cpp \
	CodeGenTarget.cpp \
	InfoByHwMode.cpp \
	InstructionEncoding.cpp \
	OptEmitter.cpp \
	PredicateExpander.cpp \
	SubtargetFeatureInfo.cpp \
	Types.cpp \
	Utils.cpp \
	VarLenCodeEmitterGen.cpp

GISelTypes.cpp:
	printf '#include "Common/GlobalISel/MatchTable/Types.cpp"\n' > ${.TARGET}
CLEANFILES+= GISelTypes.cpp
DPSRCS+= GISelTypes.cpp

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
