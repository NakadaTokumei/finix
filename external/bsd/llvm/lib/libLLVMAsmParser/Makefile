# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMAsmParser

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/AsmParser
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/AsmParser

SRCS+= \
	AsmParserContext.cpp \
	LLLexer.cpp \
	LLParser.cpp \
	Parser.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: BinaryFormat Core Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
