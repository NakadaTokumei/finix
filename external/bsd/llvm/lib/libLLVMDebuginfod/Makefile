# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMDebuginfod

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Debuginfod
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Debuginfod

SRCS+= \
	BuildIDFetcher.cpp \
	Debuginfod.cpp

# LLVM LINK_COMPONENTS: Support Symbolize DebugInfoDWARF BinaryFormat Object

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
