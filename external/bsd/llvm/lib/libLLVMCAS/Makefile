# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMCAS

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/CAS
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/CAS

SRCS+= \
	ActionCache.cpp \
	ActionCaches.cpp \
	BuiltinCAS.cpp \
	BuiltinObjectHasher.cpp \
	BuiltinUnifiedCASDatabases.cpp \
	CASNodeSchema.cpp \
	DatabaseFile.cpp \
	InMemoryCAS.cpp \
	MappedFileRegionArena.cpp \
	NamedValuesSchema.cpp \
	ObjectStore.cpp \
	OnDiskCAS.cpp \
	OnDiskCASLogger.cpp \
	OnDiskCommon.cpp \
	OnDiskDataAllocator.cpp \
	OnDiskGraphDB.cpp \
	OnDiskKeyValueDB.cpp \
	OnDiskTrieRawHashMap.cpp \
	UnifiedOnDiskCache.cpp

# LLVM LINK_COMPONENTS: Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
