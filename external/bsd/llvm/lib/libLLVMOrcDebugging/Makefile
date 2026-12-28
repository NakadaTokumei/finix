# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMOrcDebugging

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/ExecutionEngine/Orc/Debugging
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/ExecutionEngine/Orc/Debugging

SRCS+= \
	DebugInfoSupport.cpp \
	DebuggerSupport.cpp \
	DebuggerSupportPlugin.cpp \
	ELFDebugObjectPlugin.cpp \
	LLJITUtilsCBindings.cpp \
	PerfSupportPlugin.cpp \
	VTuneSupportPlugin.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: BinaryFormat DebugInfoDWARF JITLink Object OrcJIT OrcShared Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
