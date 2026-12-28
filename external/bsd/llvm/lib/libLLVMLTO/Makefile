# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMLTO

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/LTO
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/LTO

SRCS+= \
	LTO.cpp \
	LTOBackend.cpp \
	LTOModule.cpp \
	LTOCodeGenerator.cpp \
	UpdateCompilerUsed.cpp \
	ThinLTOCodeGenerator.cpp

# TableGen/generated deps from CMake: intrinsics_gen llvm_vcsrevision_h
# LLVM LINK_COMPONENTS: AggressiveInstCombine Analysis BinaryFormat BitReader BitWriter CGData CodeGen CodeGenTypes Core Extensions IPO InstCombine Instrumentation Linker MC ObjCARC Object Passes Plugins Remarks Scalar Support Target TargetParser TransformUtils

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
