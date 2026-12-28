# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangToolingRefactoring

.include <bsd.init.mk>

.PATH: \
	${CLANG_SRCDIR}/lib/Tooling/Refactoring \
	${CLANG_SRCDIR}/lib/Tooling/Refactoring/Extract \
	${CLANG_SRCDIR}/lib/Tooling/Refactoring/Rename
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/Tooling/Refactoring

SRCS+= \
	ASTSelection.cpp \
	ASTSelectionRequirements.cpp \
	AtomicChange.cpp \
	Extract.cpp \
	SourceExtraction.cpp \
	Lookup.cpp \
	RefactoringActions.cpp \
	RenamingAction.cpp \
	SymbolOccurrences.cpp \
	USRFinder.cpp \
	USRFindingAction.cpp \
	USRLocFinder.cpp

# TableGen/generated deps from CMake: omp_gen

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
