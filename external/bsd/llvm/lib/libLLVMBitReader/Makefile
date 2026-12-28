# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMBitReader

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Bitcode/Reader
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Bitcode/Reader

SRCS+= \
	BitcodeAnalyzer.cpp \
	BitReader.cpp \
	BitcodeReader.cpp \
	MetadataLoader.cpp \
	ValueList.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: BitstreamReader Core Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
