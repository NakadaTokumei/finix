# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMTargetParser

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/TargetParser
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/TargetParser

SRCS+= \
	AArch64TargetParser.cpp \
	AMDGPUTargetParser.cpp \
	ARMTargetParserCommon.cpp \
	ARMTargetParser.cpp \
	AVRTargetParser.cpp \
	CSKYTargetParser.cpp \
	Host.cpp \
	LoongArchTargetParser.cpp \
	PPCTargetParser.cpp \
	RISCVISAInfo.cpp \
	RISCVTargetParser.cpp \
	SubtargetFeature.cpp \
	TargetParser.cpp \
	Triple.cpp \
	TargetDataLayout.cpp \
	X86TargetParser.cpp \
	XtensaTargetParser.cpp

# TableGen/generated deps from CMake: target_parser_gen
# LLVM LINK_COMPONENTS: Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
