# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMCGData

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/CGData
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/CGData

SRCS+= \
	CodeGenData.cpp \
	CodeGenDataReader.cpp \
	CodeGenDataWriter.cpp \
	OutlinedHashTree.cpp \
	OutlinedHashTreeRecord.cpp \
	StableFunctionMap.cpp \
	StableFunctionMapRecord.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: BitReader BitWriter Core Support Object

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
