#	$NetBSD: Makefile.inc,v 1.79 2015/05/29 17:37:50 joerg Exp $
#
# Updated for LLVM / Clang 23.1.8 pure BSD make reachover build (no CMake).

.if !defined(LLVM_TOPLEVEL_MK)
LLVM_TOPLEVEL_MK=

.include <bsd.own.mk>

LLVM_VERSION=		23.1.8
CLANG_VERSION=		23.1.8
LLD_VERSION=		23.1.8

LLVM_TOPLEVEL:=		${.PARSEDIR}
LLVM_SRCDIR:=		${.PARSEDIR}/dist/llvm
CLANG_SRCDIR:=		${.PARSEDIR}/dist/clang
THIRDPARTY_SRCDIR:=	${.PARSEDIR}/dist/third-party
LIBC_SRCDIR:=		${.PARSEDIR}/dist/libc

CPPFLAGS+=	-I. \
		-I${CLANG_SRCDIR}/include \
		-I${LLVM_SRCDIR}/include \
		-I${THIRDPARTY_SRCDIR}/siphash/include \
		-I${LIBC_SRCDIR} \
		-D__STDC_LIMIT_MACROS -D__STDC_CONSTANT_MACROS \
		-D__STDC_FORMAT_MACROS \
		-DCLANG_ENABLE_STATIC_ANALYZER

.if defined(HOSTLIB) || defined(HOSTPROG)
LLVM_INCLUDE_CONFIG=	${LLVM_TOOLCONF_OBJDIR}/config/include
CLANG_INCLUDE_CONFIG=	${LLVM_TOOLCONF_OBJDIR}/config/tools/clang/include
LLVM_INCLUDE_OBJDIR!=	cd ${NETBSDSRCDIR}/tools/llvm-include && ${PRINTOBJDIR}
LLVM_TOOLCONF_OBJDIR!=	cd ${NETBSDSRCDIR}/tools/llvm && ${PRINTOBJDIR}
HOST_CPPFLAGS+=	${CPPFLAGS}
HOST_CXXFLAGS+=	-O2 -std=c++17 -fno-rtti -fno-exceptions
.else
LLVM_INCLUDE_CONFIG=	${LLVM_TOPLEVEL}/config
CLANG_INCLUDE_CONFIG=	${LLVM_TOPLEVEL}/config
LLVM_INCLUDE_OBJDIR!=	cd ${LLVM_TOPLEVEL}/include && ${PRINTOBJDIR}
CXXFLAGS+=	-std=c++17 -fno-rtti -fno-exceptions
CXXFLAGS+=	-ffunction-sections -fdata-sections
LDFLAGS+=	-Wl,--gc-sections
.endif

CPPFLAGS+=	-I${LLVM_INCLUDE_OBJDIR} \
		-I${LLVM_INCLUDE_CONFIG} \
		-I${CLANG_INCLUDE_CONFIG}

.endif # !defined(LLVM_TOPLEVEL_MK)
