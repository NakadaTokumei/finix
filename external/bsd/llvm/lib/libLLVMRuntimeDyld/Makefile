# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMRuntimeDyld

.include <bsd.init.mk>

.PATH: \
	${LLVM_SRCDIR}/lib/ExecutionEngine/RuntimeDyld \
	${LLVM_SRCDIR}/lib/ExecutionEngine/RuntimeDyld/Targets
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/ExecutionEngine/RuntimeDyld

SRCS+= \
	JITSymbol.cpp \
	RTDyldMemoryManager.cpp \
	RuntimeDyld.cpp \
	RuntimeDyldChecker.cpp \
	RuntimeDyldCOFF.cpp \
	RuntimeDyldELF.cpp \
	RuntimeDyldMachO.cpp \
	RuntimeDyldELFMips.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: Core MC Object Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
