# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangScalableStaticAnalysisTool

.include <bsd.init.mk>

.PATH: ${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Tool
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Tool

SRCS+= \
	Utils.cpp

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
