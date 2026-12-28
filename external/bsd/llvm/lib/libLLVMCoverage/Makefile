# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMCoverage

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/ProfileData/Coverage
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/ProfileData/Coverage

SRCS+= \
	CoverageMapping.cpp \
	CoverageMappingWriter.cpp \
	CoverageMappingReader.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: Core Object ProfileData Support TargetParser

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
