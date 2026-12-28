# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMLinker

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Linker
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Linker

SRCS+= \
	IRMover.cpp \
	LinkModules.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: Core Object Support TransformUtils TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
