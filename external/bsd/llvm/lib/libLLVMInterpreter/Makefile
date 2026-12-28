# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMInterpreter

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/ExecutionEngine/Interpreter
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/ExecutionEngine/Interpreter

SRCS+= \
	Execution.cpp \
	ExternalFunctions.cpp \
	Interpreter.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: CodeGen Core ExecutionEngine Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
