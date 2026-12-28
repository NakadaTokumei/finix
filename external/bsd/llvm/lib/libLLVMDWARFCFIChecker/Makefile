# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMDWARFCFIChecker

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/DWARFCFIChecker
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/DWARFCFIChecker

SRCS+= \
	DWARFCFIAnalysis.cpp \
	DWARFCFIFunctionFrameAnalyzer.cpp \
	DWARFCFIFunctionFrameStreamer.cpp \
	DWARFCFIState.cpp

# LLVM LINK_COMPONENTS: MC DebugInfoDWARFLowLevel Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
