# Auto-generated for Clang 23.1.8 by gen-llvm23-bsd-makefiles.py

PROG_CXX=	clang
NOMAN=		yes

.if !defined(HOSTPROG)
SYMLINKS+=	clang ${BINDIR}/clang++
SYMLINKS+=	clang ${BINDIR}/clang-cpp
SYMLINKS+=	clang ${BINDIR}/cc
SYMLINKS+=	clang ${BINDIR}/c++
SYMLINKS+=	clang ${BINDIR}/cpp
.endif

.include <bsd.init.mk>

.PATH: ${.PARSEDIR} ${CLANG_SRCDIR}/tools/driver

SRCS=	clang-driver.cpp \
	driver.cpp \
	cc1_main.cpp \
	cc1as_main.cpp \
	cc1gen_reproducer_main.cpp

CLANG_LIBS+= \
	clangFrontendTool \
	clangStaticAnalyzerFrontend \
	clangStaticAnalyzerCheckers \
	clangStaticAnalyzerCore \
	clangRewriteFrontend \
	clangExtractAPI \
	clangInstallAPI \
	clangCrossTU \
	clangDriver \
	clangScalableStaticAnalysisSourceTransformation \
	clangToolingCore \
	clangRewrite \
	clangScalableStaticAnalysisFrontend \
	clangScalableStaticAnalysisAnalyses \
	clangScalableStaticAnalysisCore \
	clangUnifiedSymbolResolution \
	clangDependencyScanning \
	clangCodeGen \
	clangFrontend \
	clangSerialization \
	clangParse \
	clangSema \
	clangSupport \
	clangOptions \
	clangEdit \
	clangAnalysisLifetimeSafety \
	clangAnalysis \
	clangASTMatchers \
	clangAST \
	clangLex \
	clangAPINotes \
	clangBasic

LLVM_LIBS+= \
	X86TargetMCA \
	X86CodeGen \
	X86AsmParser \
	X86Desc \
	X86Info \
	WindowsDriver \
	TextAPIBinaryReader \
	ScalarOpts \
	Option \
	ObjCARCOpts \
	MCDisassembler \
	MCA \
	LTO \
	Plugins \
	Passes \
	IRPrinter \
	HipStdPar \
	GlobalISel \
	SelectionDAG \
	FrontendDriver \
	Extensions \
	Coverage \
	Coroutines \
	ipo \
	Vectorize \
	SandboxIR \
	Linker \
	Instrumentation \
	InstCombine \
	FrontendOpenMP \
	FrontendOffloading \
	ObjectYAML \
	FrontendDirective \
	FrontendAtomic \
	CFGuard \
	AsmPrinter \
	CodeGen \
	Target \
	CodeGenTypes \
	CGData \
	BitWriter \
	AggressiveInstCombine \
	TransformUtils \
	Analysis \
	ProfileData \
	Symbolize \
	DebugInfoPDB \
	DebugInfoMSF \
	DebugInfoCodeView \
	DebugInfoGSYM \
	DebugInfoBTF \
	DebugInfoDWARF \
	Object \
	TextAPI \
	MCParser \
	MC \
	DebugInfoDWARFLowLevel \
	IRReader \
	AsmParser \
	BitReader \
	FrontendHLSL \
	ABI \
	Core \
	Remarks \
	BitstreamReader \
	BinaryFormat \
	TargetParser \
	Support \
	Demangle

LDADD+=	-Wl,--start-group
.include "${.PARSEDIR}/../../link.mk"
LDADD+=	-Wl,--end-group -lz
.if !defined(HOSTPROG)
DPADD+=	${LIBZ}
.endif

.include <bsd.prog.mk>
