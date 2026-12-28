# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMSandboxIR

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/SandboxIR
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/SandboxIR

SRCS+= \
	Argument.cpp \
	BasicBlock.cpp \
	Constant.cpp \
	Context.cpp \
	Function.cpp \
	Instruction.cpp \
	Module.cpp \
	Pass.cpp \
	PassManager.cpp \
	Region.cpp \
	Tracker.cpp \
	Type.cpp \
	User.cpp \
	Use.cpp \
	Value.cpp

# LLVM LINK_COMPONENTS: Core Support Analysis

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
