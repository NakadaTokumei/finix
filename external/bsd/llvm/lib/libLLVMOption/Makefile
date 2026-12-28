# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMOption

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Option
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Option

SRCS+= \
	Arg.cpp \
	ArgList.cpp \
	Option.cpp \
	OptTable.cpp

# LLVM LINK_COMPONENTS: Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
