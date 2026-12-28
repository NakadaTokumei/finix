# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMFrontendOffloading

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Frontend/Offloading
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Frontend/Offloading

SRCS+= \
	Utility.cpp \
	OffloadWrapper.cpp \
	PropertySet.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: Core BinaryFormat Object ObjectYAML Support TransformUtils TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
