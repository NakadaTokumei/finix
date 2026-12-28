# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMXRay

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/XRay
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/XRay

SRCS+= \
	BlockIndexer.cpp \
	BlockPrinter.cpp \
	BlockVerifier.cpp \
	FDRRecordProducer.cpp \
	FDRRecords.cpp \
	FDRTraceExpander.cpp \
	FDRTraceWriter.cpp \
	FileHeaderReader.cpp \
	InstrumentationMap.cpp \
	LogBuilderConsumer.cpp \
	Profile.cpp \
	RecordInitializer.cpp \
	RecordPrinter.cpp \
	Trace.cpp

# LLVM LINK_COMPONENTS: Support Object TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
