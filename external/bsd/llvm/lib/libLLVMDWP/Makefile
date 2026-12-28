# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMDWP

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/DWP
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/DWP

SRCS+= \
	DWP.cpp \
	DWPError.cpp \
	ELFWriter.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: DebugInfoDWARF Object Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
