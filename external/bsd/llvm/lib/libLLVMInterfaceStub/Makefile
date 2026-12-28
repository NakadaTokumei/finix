# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMInterfaceStub

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/InterfaceStub
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/InterfaceStub

SRCS+= \
	ELFObjHandler.cpp \
	IFSHandler.cpp \
	IFSStub.cpp

# LLVM LINK_COMPONENTS: BinaryFormat MC Object Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
