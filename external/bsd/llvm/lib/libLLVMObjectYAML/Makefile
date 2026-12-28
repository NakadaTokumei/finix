# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMObjectYAML

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/ObjectYAML
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/ObjectYAML

SRCS+= \
	ArchiveEmitter.cpp \
	ArchiveYAML.cpp \
	BBAddrMapYAML.cpp \
	CodeViewYAMLDebugSections.cpp \
	CodeViewYAMLSymbols.cpp \
	CodeViewYAMLTypeHashing.cpp \
	CodeViewYAMLTypes.cpp \
	COFFEmitter.cpp \
	COFFYAML.cpp \
	ContiguousBlobAccumulator.cpp \
	DWARFEmitter.cpp \
	DWARFYAML.cpp \
	DXContainerEmitter.cpp \
	DXContainerYAML.cpp \
	ELFEmitter.cpp \
	ELFYAML.cpp \
	GOFFEmitter.cpp \
	GOFFYAML.cpp \
	MachOEmitter.cpp \
	MachOYAML.cpp \
	ObjectYAML.cpp \
	MinidumpEmitter.cpp \
	MinidumpYAML.cpp \
	OffloadEmitter.cpp \
	OffloadYAML.cpp \
	WasmEmitter.cpp \
	WasmYAML.cpp \
	XCOFFEmitter.cpp \
	XCOFFYAML.cpp \
	YAML.cpp \
	yaml2obj.cpp

# LLVM LINK_COMPONENTS: BinaryFormat Object Support TargetParser DebugInfoCodeView MC

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
