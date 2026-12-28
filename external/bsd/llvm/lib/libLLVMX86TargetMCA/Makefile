# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMX86TargetMCA

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Target/X86/MCA
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Target/X86/MCA

X86_OBJDIR!=	cd ${.CURDIR}/../libLLVMX86CodeGen && ${PRINTOBJDIR}
CPPFLAGS+=	-I${X86_OBJDIR} -I${LLVM_SRCDIR}/lib/Target/X86

SRCS+= \
	X86CustomBehaviour.cpp

# LLVM LINK_COMPONENTS: CodeGenTypes MC MCA MCParser Support TargetParser X86Desc X86Info

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
