# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMABI

.include <bsd.init.mk>

.PATH: \
	${LLVM_SRCDIR}/lib/ABI \
	${LLVM_SRCDIR}/lib/ABI/Targets
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/ABI

SRCS+= \
	Types.cpp \
	FunctionInfo.cpp \
	TargetInfo.cpp \
	IRTypeMapper.cpp \
	BPF.cpp \
	X86.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: Core Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
