# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMJITLink

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/ExecutionEngine/JITLink
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/ExecutionEngine/JITLink

SRCS+= \
	CompactUnwindSupport.cpp \
	DWARFRecordSectionSplitter.cpp \
	EHFrameSupport.cpp \
	JITLink.cpp \
	JITLinkGeneric.cpp \
	JITLinkMemoryManager.cpp \
	MachO.cpp \
	MachO_arm64.cpp \
	MachO_x86_64.cpp \
	MachOLinkGraphBuilder.cpp \
	ELF.cpp \
	ELFLinkGraphBuilder.cpp \
	ELF_aarch32.cpp \
	ELF_aarch64.cpp \
	ELF_hexagon.cpp \
	ELF_loongarch.cpp \
	ELF_ppc64.cpp \
	ELF_riscv.cpp \
	ELF_systemz.cpp \
	ELF_x86.cpp \
	ELF_x86_64.cpp \
	COFF.cpp \
	COFFDirectiveParser.cpp \
	COFFLinkGraphBuilder.cpp \
	COFF_x86_64.cpp \
	XCOFF.cpp \
	XCOFF_ppc64.cpp \
	XCOFFLinkGraphBuilder.cpp \
	aarch32.cpp \
	aarch64.cpp \
	hexagon.cpp \
	loongarch.cpp \
	ppc64.cpp \
	riscv.cpp \
	systemz.cpp \
	x86.cpp \
	x86_64.cpp

# TableGen/generated deps from CMake: intrinsics_gen JITLinkTableGen
# LLVM LINK_COMPONENTS: BinaryFormat Object Option OrcTargetProcess Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
