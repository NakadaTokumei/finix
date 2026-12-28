# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMOrcTargetProcess

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/ExecutionEngine/Orc/TargetProcess
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/ExecutionEngine/Orc/TargetProcess

SRCS+= \
	ExecutorSharedMemoryMapperService.cpp \
	DefaultHostBootstrapValues.cpp \
	ExecutorResolver.cpp \
	LibraryResolver.cpp \
	JITLoaderGDB.cpp \
	JITLoaderPerf.cpp \
	JITLoaderVTune.cpp \
	LibraryScanner.cpp \
	OrcRTBootstrap.cpp \
	RegisterEHFrames.cpp \
	SimpleExecutorDylibManager.cpp \
	SimpleExecutorMemoryManager.cpp \
	SimpleRemoteEPCServer.cpp \
	TargetExecutionUtils.cpp \
	UnwindInfoManager.cpp

# LLVM LINK_COMPONENTS: IntelJITProfiling BinaryFormat Object OrcShared Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
