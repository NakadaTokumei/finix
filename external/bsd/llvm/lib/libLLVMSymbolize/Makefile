# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMSymbolize

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/DebugInfo/Symbolize
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/DebugInfo/Symbolize

SRCS+= \
	DIPrinter.cpp \
	Markup.cpp \
	MarkupFilter.cpp \
	SymbolizableObjectFile.cpp \
	Symbolize.cpp

# LLVM LINK_COMPONENTS: DebugInfoDWARF DebugInfoGSYM DebugInfoPDB DebugInfoBTF Object Support Demangle TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
