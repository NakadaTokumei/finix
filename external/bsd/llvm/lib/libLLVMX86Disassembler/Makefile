# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMX86Disassembler

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Target/X86/Disassembler
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Target/X86/Disassembler

X86_OBJDIR!=	cd ${.CURDIR}/../libLLVMX86CodeGen && ${PRINTOBJDIR}
CPPFLAGS+=	-I${X86_OBJDIR} -I${LLVM_SRCDIR}/lib/Target/X86

SRCS+= \
	X86Disassembler.cpp

# LLVM LINK_COMPONENTS: MCDisassembler Support X86Info

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
