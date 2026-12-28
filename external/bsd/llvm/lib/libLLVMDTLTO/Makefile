# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMDTLTO

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/DTLTO
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/DTLTO

SRCS+= \
	DTLTOInputFiles.cpp \
	DTLTO.cpp \
	DTLTODistributionDriver.cpp

# LLVM LINK_COMPONENTS: BinaryFormat Core LTO Object Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
