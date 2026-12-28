# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangAnalysisFlowSensitiveModels

.include <bsd.init.mk>

.PATH: ${CLANG_SRCDIR}/lib/Analysis/FlowSensitive/Models
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/Analysis/FlowSensitive/Models

SRCS+= \
	ChromiumCheckModel.cpp \
	UncheckedOptionalAccessModel.cpp \
	UncheckedStatusOrAccessModel.cpp

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
