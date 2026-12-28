# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMTextAPIBinaryReader

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/TextAPI/BinaryReader
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/TextAPI/BinaryReader

SRCS+= \
	DylibReader.cpp

# LLVM LINK_COMPONENTS: DebugInfoDWARF Support Object TextAPI TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
