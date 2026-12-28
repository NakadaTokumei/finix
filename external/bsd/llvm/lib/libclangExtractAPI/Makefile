# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangExtractAPI

.include <bsd.init.mk>

.PATH: \
	${CLANG_SRCDIR}/lib/ExtractAPI \
	${CLANG_SRCDIR}/lib/ExtractAPI/Serialization
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/ExtractAPI

SRCS+= \
	API.cpp \
	APIIgnoresList.cpp \
	ExtractAPIConsumer.cpp \
	DeclarationFragments.cpp \
	SymbolGraphSerializer.cpp \
	TypedefUnderlyingTypeResolver.cpp

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
