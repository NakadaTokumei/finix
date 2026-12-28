# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangStaticAnalyzerFrontend

.include <bsd.init.mk>

.PATH: ${CLANG_SRCDIR}/lib/StaticAnalyzer/Frontend
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/StaticAnalyzer/Frontend

SRCS+= \
	AnalysisConsumer.cpp \
	AnalyzerHelpFlags.cpp \
	CheckerRegistry.cpp \
	CreateCheckerManager.cpp \
	FrontendActions.cpp \
	ModelConsumer.cpp \
	ModelInjector.cpp

# TableGen/generated deps from CMake: omp_gen ClangDriverOptions

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
