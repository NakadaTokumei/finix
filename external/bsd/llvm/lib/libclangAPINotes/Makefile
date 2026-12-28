# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangAPINotes

.include <bsd.init.mk>

.PATH: ${CLANG_SRCDIR}/lib/APINotes
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/APINotes

SRCS+= \
	APINotesManager.cpp \
	APINotesReader.cpp \
	APINotesTypes.cpp \
	APINotesWriter.cpp \
	APINotesYAMLCompiler.cpp

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
