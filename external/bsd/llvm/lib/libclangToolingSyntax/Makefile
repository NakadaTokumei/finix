# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangToolingSyntax

.include <bsd.init.mk>

.PATH: ${CLANG_SRCDIR}/lib/Tooling/Syntax
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/Tooling/Syntax

SRCS+= \
	BuildTree.cpp \
	ComputeReplacements.cpp \
	Nodes.cpp \
	Mutations.cpp \
	TokenBufferTokenManager.cpp \
	Synthesis.cpp \
	Tokens.cpp \
	Tree.cpp

# TableGen/generated deps from CMake: omp_gen

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
