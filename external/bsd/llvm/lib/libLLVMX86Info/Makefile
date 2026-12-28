# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMX86Info

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Target/X86/TargetInfo
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Target/X86/TargetInfo

X86_OBJDIR!=	cd ${.CURDIR}/../libLLVMX86CodeGen && ${PRINTOBJDIR}
CPPFLAGS+=	-I${X86_OBJDIR} -I${LLVM_SRCDIR}/lib/Target/X86

SRCS+= \
	X86TargetInfo.cpp

# LLVM LINK_COMPONENTS: MC Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
