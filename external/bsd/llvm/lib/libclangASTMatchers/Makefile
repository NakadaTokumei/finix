# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangASTMatchers

.include <bsd.init.mk>

.PATH: ${CLANG_SRCDIR}/lib/ASTMatchers
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/ASTMatchers

SRCS+= \
	ASTMatchFinder.cpp \
	ASTMatchersInternal.cpp \
	LowLevelHelpers.cpp

# TableGen/generated deps from CMake: omp_gen ClangDriverOptions

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
