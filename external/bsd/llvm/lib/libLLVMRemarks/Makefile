# Auto-generated from LLVM 23.1.8 CMakeLists.txt by gen-llvm23-bsd-makefiles.py

LIB=	LLVMRemarks

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/lib/Remarks
CPPFLAGS+=	-I${LLVM_SRCDIR}/lib/Remarks

SRCS+= \
	BitstreamRemarkParser.cpp \
	BitstreamRemarkSerializer.cpp \
	Remark.cpp \
	RemarkFormat.cpp \
	RemarkLinker.cpp \
	RemarkParser.cpp \
	RemarkSerializer.cpp \
	RemarkStreamer.cpp \
	RemarkStringTable.cpp \
	YAMLRemarkParser.cpp \
	YAMLRemarkSerializer.cpp

# TableGen/generated deps from CMake: intrinsics_gen
# LLVM LINK_COMPONENTS: BitstreamReader Support

.if defined(HOSTLIB)
.include <bsd.hostlib.mk>
.else
.include <bsd.lib.mk>
.endif
