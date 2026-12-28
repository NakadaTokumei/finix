# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangTooling

.include <bsd.init.mk>

.PATH: ${CLANG_SRCDIR}/lib/Tooling
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/Tooling

SRCS+= \
	AllTUsExecution.cpp \
	ArgumentsAdjusters.cpp \
	CommonOptionsParser.cpp \
	CompilationDatabase.cpp \
	DependencyScanningTool.cpp \
	Execution.cpp \
	ExpandResponseFilesCompilationDatabase.cpp \
	FileMatchTrie.cpp \
	FixIt.cpp \
	GuessTargetAndModeCompilationDatabase.cpp \
	InterpolatingCompilationDatabase.cpp \
	JSONCompilationDatabase.cpp \
	LocateToolCompilationDatabase.cpp \
	Refactoring.cpp \
	RefactoringCallbacks.cpp \
	StandaloneExecution.cpp \
	Tooling.cpp

# TableGen/generated deps from CMake: ClangDriverOptions omp_gen

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
