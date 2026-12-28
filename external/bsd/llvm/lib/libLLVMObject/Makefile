# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMObject

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Object
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Object

SRCS+= \
	Archive.cpp \
	ArchiveWriter.cpp \
	BBAddrMap.cpp \
	Binary.cpp \
	BuildID.cpp \
	COFFImportFile.cpp \
	COFFModuleDefinition.cpp \
	COFFObjectFile.cpp \
	Decompressor.cpp \
	DXContainer.cpp \
	ELF.cpp \
	ELFObjectFile.cpp \
	Error.cpp \
	GOFFObjectFile.cpp \
	FaultMapParser.cpp \
	IRObjectFile.cpp \
	IRSymtab.cpp \
	MachOObjectFile.cpp \
	MachOUniversal.cpp \
	Minidump.cpp \
	ModuleSymbolTable.cpp \
	Object.cpp \
	ObjectFile.cpp \
	OffloadBinary.cpp \
	OffloadBundle.cpp \
	RecordStreamer.cpp \
	RelocationResolver.cpp \
	SFrameParser.cpp \
	SymbolicFile.cpp \
	SymbolSize.cpp \
	TapiFile.cpp \
	TapiUniversal.cpp \
	MachOUniversalWriter.cpp \
	WasmObjectFile.cpp \
	WindowsMachineFlag.cpp \
	WindowsResource.cpp \
	XCOFFObjectFile.cpp

# TableGen/generated deps from CMake: intrinsics_gen llvm_vcsrevision_h
# LLVM LINK_COMPONENTS: BitReader Core MC IRReader BinaryFormat MCParser Support TargetParser TextAPI

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
