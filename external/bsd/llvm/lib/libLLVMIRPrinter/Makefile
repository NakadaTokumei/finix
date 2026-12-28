# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMIRPrinter

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/IRPrinter
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/IRPrinter

SRCS+= \
	IRPrintingPasses.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: Analysis Core Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
