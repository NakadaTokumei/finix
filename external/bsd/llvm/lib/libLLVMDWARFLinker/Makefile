# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMDWARFLinker

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/DWARFLinker
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/DWARFLinker

SRCS+= \
	DWARFLinkerBase.cpp \
	Utils.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: BinaryFormat CodeGen DebugInfoDWARF Object Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
