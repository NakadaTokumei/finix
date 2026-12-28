# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangOptions

.include <bsd.init.mk>

.PATH: ${CLANG_SRCDIR}/lib/Options
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/Options

SRCS+= \
	DriverOptions.cpp \
	OptionUtils.cpp

# TableGen/generated deps from CMake: ClangDriverOptions target_parser_gen

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
