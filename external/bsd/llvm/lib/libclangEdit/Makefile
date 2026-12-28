# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangEdit

.include <bsd.init.mk>

.PATH: ${CLANG_SRCDIR}/lib/Edit
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/Edit

SRCS+= \
	Commit.cpp \
	EditedSource.cpp \
	RewriteObjCFoundationAPI.cpp

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
