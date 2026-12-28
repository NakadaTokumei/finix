# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMTextAPI

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/TextAPI
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/TextAPI

SRCS+= \
	Architecture.cpp \
	ArchitectureSet.cpp \
	InterfaceFile.cpp \
	TextStubV5.cpp \
	PackedVersion.cpp \
	Platform.cpp \
	RecordsSlice.cpp \
	RecordVisitor.cpp \
	Symbol.cpp \
	SymbolSet.cpp \
	Target.cpp \
	TextAPIError.cpp \
	TextStub.cpp \
	TextStubCommon.cpp \
	Utils.cpp

# LLVM LINK_COMPONENTS: Support BinaryFormat TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
