# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMAsmPrinter

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/CodeGen/AsmPrinter
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/CodeGen/AsmPrinter

SRCS+= \
	AccelTable.cpp \
	AddressPool.cpp \
	AIXException.cpp \
	ARMException.cpp \
	AsmPrinter.cpp \
	AsmPrinterDwarf.cpp \
	AsmPrinterInlineAsm.cpp \
	DbgEntityHistoryCalculator.cpp \
	DebugHandlerBase.cpp \
	DebugLocStream.cpp \
	DIE.cpp \
	DIEHash.cpp \
	DwarfCFIException.cpp \
	DwarfCompileUnit.cpp \
	DwarfDebug.cpp \
	DwarfExpression.cpp \
	DwarfFile.cpp \
	DwarfStringPool.cpp \
	DwarfUnit.cpp \
	EHStreamer.cpp \
	ErlangGCPrinter.cpp \
	OcamlGCPrinter.cpp \
	PseudoProbePrinter.cpp \
	WinCFGuard.cpp \
	WinException.cpp \
	CodeViewDebug.cpp \
	WasmException.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: Analysis BinaryFormat CodeGen CodeGenTypes Core DebugInfoCodeView DebugInfoDWARF DebugInfoDWARFLowLevel MC MCParser ProfileData Remarks Support Target TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
