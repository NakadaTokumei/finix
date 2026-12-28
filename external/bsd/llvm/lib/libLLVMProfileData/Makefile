# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMProfileData

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/ProfileData
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/ProfileData

SRCS+= \
	DataAccessProf.cpp \
	ETMTraceDecoder.cpp \
	GCOV.cpp \
	IndexedMemProfData.cpp \
	InstrProf.cpp \
	InstrProfCorrelator.cpp \
	InstrProfReader.cpp \
	InstrProfWriter.cpp \
	ItaniumManglingCanonicalizer.cpp \
	MemProf.cpp \
	MemProfCommon.cpp \
	MemProfReader.cpp \
	MemProfRadixTree.cpp \
	MemProfSummary.cpp \
	MemProfSummaryBuilder.cpp \
	PGOCtxProfReader.cpp \
	PGOCtxProfWriter.cpp \
	ProfileSummaryBuilder.cpp \
	SampleProf.cpp \
	SampleProfReader.cpp \
	SampleProfWriter.cpp \
	SymbolRemappingReader.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: BitstreamReader Core Object Support Demangle Symbolize DebugInfoDWARF DebugInfoDWARFLowLevel TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
