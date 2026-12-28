# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMMCA

.include <bsd.init.mk>

.PATH: \
	${LLVM_SRCDIR}/lib/MCA \
	${LLVM_SRCDIR}/lib/MCA/HardwareUnits \
	${LLVM_SRCDIR}/lib/MCA/Stages
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/MCA

SRCS+= \
	CodeEmitter.cpp \
	Context.cpp \
	CustomBehaviour.cpp \
	HWEventListener.cpp \
	HardwareUnit.cpp \
	LSUnit.cpp \
	RegisterFile.cpp \
	ResourceManager.cpp \
	RetireControlUnit.cpp \
	Scheduler.cpp \
	IncrementalSourceMgr.cpp \
	InstrBuilder.cpp \
	Instruction.cpp \
	Pipeline.cpp \
	DispatchStage.cpp \
	EntryStage.cpp \
	ExecuteStage.cpp \
	InOrderIssueStage.cpp \
	InstructionTables.cpp \
	MicroOpQueueStage.cpp \
	RetireStage.cpp \
	Stage.cpp \
	Support.cpp \
	View.cpp

# LLVM LINK_COMPONENTS: MC Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
