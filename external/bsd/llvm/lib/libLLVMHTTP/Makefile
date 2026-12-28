# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMHTTP

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/HTTP
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/HTTP

SRCS+= \
	HTTPClient.cpp \
	HTTPServer.cpp \
	StreamedHTTPResponseHandler.cpp

# LLVM LINK_COMPONENTS: Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
