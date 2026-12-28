# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangScalableStaticAnalysisCore

.include <bsd.init.mk>

.PATH: \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Core \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Core/EntityLinker \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Core/Model \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Core/Serialization \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Core/Serialization/JSONFormat \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Core/SummaryData \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Core/Support \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Core/TUSummary \
	${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Core/WholeProgramAnalysis
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/ScalableStaticAnalysis/Core

SRCS+= \
	ASTEntityMapping.cpp \
	EntityLinker.cpp \
	BuildNamespace.cpp \
	EntityId.cpp \
	EntityIdTable.cpp \
	EntityLinkage.cpp \
	EntityName.cpp \
	SummaryName.cpp \
	Artifact.cpp \
	JSONEntitySummaryEncoding.cpp \
	JSONFormatImpl.cpp \
	LUSummary.cpp \
	LUSummaryEncoding.cpp \
	MultiArchStaticLibrary.cpp \
	MultiArchSharedLibrary.cpp \
	StaticLibrary.cpp \
	TUSummary.cpp \
	TUSummaryEncoding.cpp \
	WPASuite.cpp \
	SerializationFormatRegistry.cpp \
	LUSummaryConsumer.cpp \
	SummaryDataBuilderRegistry.cpp \
	ErrorBuilder.cpp \
	ExtractorRegistry.cpp \
	TUSummaryBuilder.cpp \
	TUSummaryExtractor.cpp \
	AnalysisDriver.cpp \
	AnalysisName.cpp \
	AnalysisRegistry.cpp

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
