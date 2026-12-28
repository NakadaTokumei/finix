# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMDWARFLinkerClassic

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/DWARFLinker/Classic
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/DWARFLinker/Classic

SRCS+= \
	DWARFLinkerCompileUnit.cpp \
	DWARFLinkerDeclContext.cpp \
	DWARFLinker.cpp \
	DWARFStreamer.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: AsmPrinter BinaryFormat CodeGen CodeGenTypes DebugInfoDWARF DebugInfoDWARFLowLevel DWARFLinker MC Object Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
