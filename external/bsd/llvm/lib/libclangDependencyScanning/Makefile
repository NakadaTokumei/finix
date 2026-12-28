# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	clangDependencyScanning

.include <bsd.init.mk>

.PATH: ${CLANG_SRCDIR}/lib/DependencyScanning
CPPFLAGS+=	-I${CLANG_SRCDIR}/lib/DependencyScanning

SRCS+= \
	DependencyGraph.cpp \
	DependencyScanningFilesystem.cpp \
	DependencyScanningService.cpp \
	DependencyScanningWorker.cpp \
	DependencyScanningUtils.cpp \
	DependencyScannerImpl.cpp \
	InProcessModuleCache.cpp \
	ModuleDepCollector.cpp

# TableGen/generated deps from CMake: ClangDriverOptions

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
