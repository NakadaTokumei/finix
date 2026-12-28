# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangDynamicASTMatchers

.include <bsd.init.mk>

.PATH: ${CLANG_SRCDIR}/lib/ASTMatchers/Dynamic
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/ASTMatchers/Dynamic

SRCS+= \
	Diagnostics.cpp \
	Marshallers.cpp \
	Parser.cpp \
	Registry.cpp \
	VariantValue.cpp

# TableGen/generated deps from CMake: omp_gen ClangDriverOptions

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
