# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMDebugInfoGSYM

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/DebugInfo/GSYM
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/DebugInfo/GSYM

SRCS+= \
	DwarfTransformer.cpp \
	Header.cpp \
	HeaderV2.cpp \
	FileWriter.cpp \
	FunctionInfo.cpp \
	GlobalData.cpp \
	GsymCreator.cpp \
	GsymCreatorV1.cpp \
	GsymCreatorV2.cpp \
	GsymContext.cpp \
	GsymReader.cpp \
	GsymReaderV1.cpp \
	GsymReaderV2.cpp \
	InlineInfo.cpp \
	LineTable.cpp \
	LookupResult.cpp \
	CallSiteInfo.cpp \
	MergedFunctionsInfo.cpp \
	ObjectFileTransformer.cpp \
	ExtractRanges.cpp

# TableGen/generated deps from CMake: LLVMMC
# LLVM LINK_COMPONENTS: MC Object Support TargetParser DebugInfoDWARF

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
