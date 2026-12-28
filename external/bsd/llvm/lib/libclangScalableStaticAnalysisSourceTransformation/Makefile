# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangScalableStaticAnalysisSourceTransformation

.include <bsd.init.mk>

.PATH: ${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/SourceTransformation
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/SourceTransformation

SRCS+= \
	SARIFTransformationReportFormat.cpp \
	TransformationRegistry.cpp \
	YAMLSourceEditFormat.cpp

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
