# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangFormat

.include <bsd.init.mk>

.PATH: ${CLANG_SRCDIR}/lib/Format
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/Format

SRCS+= \
	AffectedRangeManager.cpp \
	BreakableToken.cpp \
	ContinuationIndenter.cpp \
	DefinitionBlockSeparator.cpp \
	Format.cpp \
	FormatToken.cpp \
	FormatTokenLexer.cpp \
	IntegerLiteralSeparatorFixer.cpp \
	MacroCallReconstructor.cpp \
	MacroExpander.cpp \
	MatchFilePath.cpp \
	NamespaceEndCommentsFixer.cpp \
	NumericLiteralCaseFixer.cpp \
	NumericLiteralInfo.cpp \
	ObjCPropertyAttributeOrderFixer.cpp \
	QualifierAlignmentFixer.cpp \
	SortJavaScriptImports.cpp \
	TokenAnalyzer.cpp \
	TokenAnnotator.cpp \
	UnwrappedLineFormatter.cpp \
	UnwrappedLineParser.cpp \
	UsingDeclarationsSorter.cpp \
	WhitespaceManager.cpp

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
