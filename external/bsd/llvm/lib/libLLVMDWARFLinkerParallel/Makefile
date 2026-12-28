# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMDWARFLinkerParallel

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/DWARFLinker/Parallel
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/DWARFLinker/Parallel

SRCS+= \
	AcceleratorRecordsSaver.cpp \
	DependencyTracker.cpp \
	DIEAttributeCloner.cpp \
	DWARFEmitterImpl.cpp \
	DWARFLinker.cpp \
	DWARFLinkerCompileUnit.cpp \
	DWARFLinkerTypeUnit.cpp \
	DWARFLinkerImpl.cpp \
	DWARFLinkerUnit.cpp \
	OutputSections.cpp \
	SyntheticTypeNameBuilder.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: AsmPrinter BinaryFormat CodeGen DebugInfoDWARF DebugInfoDWARFLowLevel DWARFLinker MC Object Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
