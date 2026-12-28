# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMBinaryFormat

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/BinaryFormat
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/BinaryFormat

SRCS+= \
	AMDGPUMetadataVerifier.cpp \
	COFF.cpp \
	Dwarf.cpp \
	DXContainer.cpp \
	ELF.cpp \
	MachO.cpp \
	Magic.cpp \
	MsgPackDocument.cpp \
	MsgPackDocumentYAML.cpp \
	MsgPackReader.cpp \
	MsgPackWriter.cpp \
	SFrame.cpp \
	Wasm.cpp \
	XCOFF.cpp

# LLVM LINK_COMPONENTS: Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
