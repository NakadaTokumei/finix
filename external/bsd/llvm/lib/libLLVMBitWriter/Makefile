# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMBitWriter

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Bitcode/Writer
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Bitcode/Writer

SRCS+= \
	BitWriter.cpp \
	BitcodeWriter.cpp \
	BitcodeWriterPass.cpp \
	ValueEnumerator.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: Analysis Core MC Object ProfileData Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
