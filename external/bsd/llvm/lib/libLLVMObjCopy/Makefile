# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMObjCopy

.include <bsd.init.mk>

.PATH: \
	${LLVM_SRCDIR}/lib/ObjCopy \
	${LLVM_SRCDIR}/lib/ObjCopy/COFF \
	${LLVM_SRCDIR}/lib/ObjCopy/DXContainer \
	${LLVM_SRCDIR}/lib/ObjCopy/ELF \
	${LLVM_SRCDIR}/lib/ObjCopy/MachO \
	${LLVM_SRCDIR}/lib/ObjCopy/XCOFF \
	${LLVM_SRCDIR}/lib/ObjCopy/wasm
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/ObjCopy

SRCS+= \
	Archive.cpp \
	DXContainerObjcopy.cpp \
	DXContainerObject.cpp \
	DXContainerReader.cpp \
	DXContainerWriter.cpp \
	CommonConfig.cpp \
	ObjCopy.cpp \
	ConfigManager.cpp \
	COFFObjcopy.cpp \
	COFFObject.cpp \
	COFFReader.cpp \
	COFFWriter.cpp \
	ELFObjcopy.cpp \
	ELFObject.cpp \
	MachOObjcopy.cpp \
	MachOReader.cpp \
	MachOWriter.cpp \
	MachOLayoutBuilder.cpp \
	MachOObject.cpp \
	WasmObject.cpp \
	WasmReader.cpp \
	WasmWriter.cpp \
	WasmObjcopy.cpp \
	XCOFFObjcopy.cpp \
	XCOFFReader.cpp \
	XCOFFWriter.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: BinaryFormat Object Support MC

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
