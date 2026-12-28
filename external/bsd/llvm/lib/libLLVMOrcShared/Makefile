# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMOrcShared

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/ExecutionEngine/Orc/Shared
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/ExecutionEngine/Orc/Shared

SRCS+= \
	AllocationActions.cpp \
	MachOObjectFormat.cpp \
	ObjectFormats.cpp \
	OrcError.cpp \
	OrcRTBridge.cpp \
	SimpleRemoteEPCUtils.cpp \
	SymbolStringPool.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
