# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMTableGen

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/TableGen
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/TableGen

SRCS+= \
	DetailedRecordsBackend.cpp \
	Error.cpp \
	JSONBackend.cpp \
	Main.cpp \
	Parser.cpp \
	Record.cpp \
	SetTheory.cpp \
	StringMatcher.cpp \
	StringToOffsetTable.cpp \
	TableGenBackend.cpp \
	TableGenBackendSkeleton.cpp \
	TGLexer.cpp \
	TGParser.cpp \
	TGTimer.cpp

# LLVM LINK_COMPONENTS: Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
