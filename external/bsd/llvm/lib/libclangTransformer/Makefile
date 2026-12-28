# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangTransformer

.include <bsd.init.mk>

.PATH: ${CLANG_SRCDIR}/lib/Tooling/Transformer
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/Tooling/Transformer

SRCS+= \
	Parsing.cpp \
	RangeSelector.cpp \
	RewriteRule.cpp \
	SourceCode.cpp \
	SourceCodeBuilders.cpp \
	Stencil.cpp \
	Transformer.cpp

# TableGen/generated deps from CMake: omp_gen

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
