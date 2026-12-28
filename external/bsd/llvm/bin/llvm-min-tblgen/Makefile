# Auto-generated from LLVM 23.1.8 CMakeLists.txt
PROG_CXX=	llvm-min-tblgen
NOMAN=		yes

.include <bsd.init.mk>

.PATH: ${LLVM_SRCDIR}/utils/TableGen ${LLVM_SRCDIR}/utils/TableGen/Basic
CPPFLAGS+= -I${LLVM_SRCDIR}/utils/TableGen

SRCS+= \
	ARMTargetDefEmitter.cpp \
	Attributes.cpp \
	CodeGenIntrinsics.cpp \
	DirectiveEmitter.cpp \
	IntrinsicEmitter.cpp \
	RISCVTargetDefEmitter.cpp \
	RuntimeLibcallsEmitter.cpp \
	RuntimeLibcalls.cpp \
	SDNodeProperties.cpp \
	TableGen.cpp \
	TargetFeaturesEmitter.cpp \
	TargetLibraryInfoEmitter.cpp \
	VTEmitter.cpp \
	llvm-min-tblgen.cpp

LLVM_LIBS+= TableGen Support Demangle

.include "${.PARSEDIR}/../../link.mk"
.include <bsd.prog.mk>
