# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMMIRParser

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/CodeGen/MIRParser
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/CodeGen/MIRParser

SRCS+= \
	MILexer.cpp \
	MIParser.cpp \
	MIRParser.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: AsmParser BinaryFormat CodeGen CodeGenTypes Core MC Support Target

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
