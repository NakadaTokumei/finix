# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMX86AsmParser

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Target/X86/AsmParser
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Target/X86/AsmParser

X86_OBJDIR!=	cd ${.CURDIR}/../libLLVMX86CodeGen && ${PRINTOBJDIR}
CPPFLAGS+=	-I${X86_OBJDIR} -I${LLVM_SRCDIR}/lib/Target/X86

SRCS+= \
	X86AsmParser.cpp

# LLVM LINK_COMPONENTS: MC MCParser Support X86Desc X86Info

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
