# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMWindowsDriver

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/WindowsDriver
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/WindowsDriver

SRCS+= \
	MSVCPaths.cpp

# LLVM LINK_COMPONENTS: Option Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
