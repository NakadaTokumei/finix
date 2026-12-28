# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMDebugInfoDWARFLowLevel

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/DebugInfo/DWARF/LowLevel
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/DebugInfo/DWARF/LowLevel

SRCS+= \
	DWARFCFIProgram.cpp \
	DWARFExpression.cpp \
	DWARFUnwindTable.cpp

# LLVM LINK_COMPONENTS: BinaryFormat Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
