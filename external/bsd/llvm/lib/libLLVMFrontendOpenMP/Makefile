# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMFrontendOpenMP

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Frontend/OpenMP
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Frontend/OpenMP

SRCS+= \
	OMP.cpp \
	OMPContext.cpp \
	OMPIRBuilder.cpp \
	DirectiveNameParser.cpp

# TableGen/generated deps from CMake: intrinsics_gen omp_gen
# LLVM LINK_COMPONENTS: Core Support TargetParser TransformUtils Analysis Demangle MC Scalar BitReader FrontendOffloading FrontendAtomic FrontendDirective

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
