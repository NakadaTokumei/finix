# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangScalableStaticAnalysisAnalyses

.include <bsd.init.mk>

.PATH: \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Analyses \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Analyses/CallGraph \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Analyses/EntityPointerLevel \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Analyses/PointerFlow \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Analyses/TypeConstrainedPointers \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Analyses/UnsafeBufferUsage
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Analyses

SRCS+= \
	CallGraphExtractor.cpp \
	CallGraphJSONFormat.cpp \
	EntityPointerLevel.cpp \
	EntityPointerLevelFormat.cpp \
	PointerFlow.cpp \
	PointerFlowAnalysis.cpp \
	PointerFlowExtractor.cpp \
	PointerFlowFormat.cpp \
	SSAFAnalysesCommon.cpp \
	TypeConstrainedPointers.cpp \
	UnsafeBufferUsage.cpp \
	UnsafeBufferUsageAnalysis.cpp \
	UnsafeBufferUsageExtractor.cpp \
	UnsafeBufferUsageFormat.cpp

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
