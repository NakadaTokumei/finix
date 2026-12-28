# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMPasses

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Passes
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Passes

SRCS+= \
	CodeGenPassBuilder.cpp \
	PassBuilder.cpp \
	PassBuilderBindings.cpp \
	PassBuilderPipelines.cpp \
	StandardInstrumentations.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: AggressiveInstCombine Analysis CFGuard CodeGen GlobalISel Core Coroutines HipStdPar IPO InstCombine IRPrinter ObjCARC Scalar Support Target TransformUtils Vectorize Instrumentation

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
