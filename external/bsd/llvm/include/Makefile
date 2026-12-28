# Auto-generated for LLVM/Clang 23.1.8 by gen-llvm23-tablegen-rules.py

.include <bsd.init.mk>

.PATH: \
	${CLANG_SRCDIR}/include/clang/AST \
	${CLANG_SRCDIR}/include/clang/Basic \
	${CLANG_SRCDIR}/include/clang/Options \
	${CLANG_SRCDIR}/include/clang/Parse \
	${CLANG_SRCDIR}/include/clang/Sema \
	${CLANG_SRCDIR}/include/clang/Serialization \
	${CLANG_SRCDIR}/include/clang/StaticAnalyzer/Checkers \
	${CLANG_SRCDIR}/include/clang/Tooling/Syntax \
	${CLANG_SRCDIR}/lib/AST/ByteCode \
	${CLANG_SRCDIR}/lib/Sema \
	${LLVM_SRCDIR}/include/llvm/Analysis \
	${LLVM_SRCDIR}/include/llvm/CodeGen \
	${LLVM_SRCDIR}/include/llvm/Frontend/OpenACC \
	${LLVM_SRCDIR}/include/llvm/Frontend/OpenMP \
	${LLVM_SRCDIR}/include/llvm/IR \
	${LLVM_SRCDIR}/include/llvm/TargetParser \
	${LLVM_SRCDIR}/lib/ExecutionEngine/JITLink \
	${LLVM_SRCDIR}/lib/Target/AArch64 \
	${LLVM_SRCDIR}/lib/Target/ARM \
	${LLVM_SRCDIR}/lib/Target/PowerPC \
	${LLVM_SRCDIR}/lib/Target/RISCV

MIN_TABLEGEN_INCLUDES+= -I${LLVM_SRCDIR}/lib/Target/AArch64 -I${LLVM_SRCDIR}/lib/Target/ARM -I${LLVM_SRCDIR}/lib/Target/PowerPC -I${LLVM_SRCDIR}/lib/Target/RISCV
TABLEGEN_INCLUDES+= -I${CLANG_SRCDIR}/include -I${CLANG_SRCDIR}/include/clang/Options -I${LLVM_SRCDIR}/lib/Target/AArch64 -I${LLVM_SRCDIR}/lib/Target/ARM -I${LLVM_SRCDIR}/lib/Target/PowerPC -I${LLVM_SRCDIR}/lib/Target/RISCV
CLANG_TABLEGEN_INCLUDES+= -I${CLANG_SRCDIR}/include -I${CLANG_SRCDIR}/include/clang/AST -I${CLANG_SRCDIR}/include/clang/Basic -I${CLANG_SRCDIR}/include/clang/Options -I${CLANG_SRCDIR}/include/clang/Parse -I${CLANG_SRCDIR}/include/clang/Sema -I${CLANG_SRCDIR}/include/clang/Serialization -I${CLANG_SRCDIR}/include/clang/StaticAnalyzer/Checkers -I${CLANG_SRCDIR}/include/clang/Tooling/Syntax -I${CLANG_SRCDIR}/lib/AST/ByteCode -I${CLANG_SRCDIR}/lib/Sema

MIN_TABLEGEN_SRC+= \
	AArch64.td \
	ARM.td \
	Attributes.td \
	Intrinsics.td \
	PPC.td \
	RISCV.td \
	RuntimeLibcalls.td \
	TargetLibraryInfo.td \
	ValueTypes.td

MIN_TABLEGEN_OUTPUT.AArch64.td+= \
	llvm/TargetParser/AArch64TargetParserDef.inc|-gen-arm-target-def

MIN_TABLEGEN_OUTPUT.ARM.td+= \
	llvm/TargetParser/ARMTargetParserDef.inc|-gen-arm-target-def

MIN_TABLEGEN_OUTPUT.Attributes.td+= \
	llvm/IR/Attributes.inc|-gen-attrs

MIN_TABLEGEN_OUTPUT.Intrinsics.td+= \
	llvm/IR/IntrinsicImpl.inc|-gen-intrinsic-impl \
	llvm/IR/IntrinsicEnums.inc|-gen-intrinsic-enums \
	llvm/IR/IntrinsicsAArch64.h|-gen-intrinsic-enums^-intrinsic-prefix=aarch64 \
	llvm/IR/IntrinsicsAMDGPU.h|-gen-intrinsic-enums^-intrinsic-prefix=amdgcn \
	llvm/IR/IntrinsicsARM.h|-gen-intrinsic-enums^-intrinsic-prefix=arm \
	llvm/IR/IntrinsicsAVR.h|-gen-intrinsic-enums^-intrinsic-prefix=avr \
	llvm/IR/IntrinsicsBPF.h|-gen-intrinsic-enums^-intrinsic-prefix=bpf \
	llvm/IR/IntrinsicsDirectX.h|-gen-intrinsic-enums^-intrinsic-prefix=dx \
	llvm/IR/IntrinsicsHexagon.h|-gen-intrinsic-enums^-intrinsic-prefix=hexagon \
	llvm/IR/IntrinsicsLoongArch.h|-gen-intrinsic-enums^-intrinsic-prefix=loongarch \
	llvm/IR/IntrinsicsMips.h|-gen-intrinsic-enums^-intrinsic-prefix=mips \
	llvm/IR/IntrinsicsNVPTX.h|-gen-intrinsic-enums^-intrinsic-prefix=nvvm \
	llvm/IR/IntrinsicsPowerPC.h|-gen-intrinsic-enums^-intrinsic-prefix=ppc \
	llvm/IR/IntrinsicsR600.h|-gen-intrinsic-enums^-intrinsic-prefix=r600 \
	llvm/IR/IntrinsicsRISCV.h|-gen-intrinsic-enums^-intrinsic-prefix=riscv \
	llvm/IR/IntrinsicsSPIRV.h|-gen-intrinsic-enums^-intrinsic-prefix=spv \
	llvm/IR/IntrinsicsS390.h|-gen-intrinsic-enums^-intrinsic-prefix=s390 \
	llvm/IR/IntrinsicsWebAssembly.h|-gen-intrinsic-enums^-intrinsic-prefix=wasm \
	llvm/IR/IntrinsicsX86.h|-gen-intrinsic-enums^-intrinsic-prefix=x86 \
	llvm/IR/IntrinsicsXCore.h|-gen-intrinsic-enums^-intrinsic-prefix=xcore \
	llvm/IR/IntrinsicsVE.h|-gen-intrinsic-enums^-intrinsic-prefix=ve

MIN_TABLEGEN_OUTPUT.PPC.td+= \
	llvm/TargetParser/PPCGenTargetFeatures.inc|-gen-target-features

MIN_TABLEGEN_OUTPUT.RISCV.td+= \
	llvm/TargetParser/RISCVTargetParserDef.inc|-gen-riscv-target-def

MIN_TABLEGEN_OUTPUT.RuntimeLibcalls.td+= \
	llvm/IR/RuntimeLibcalls.inc|-gen-runtime-libcalls

MIN_TABLEGEN_OUTPUT.TargetLibraryInfo.td+= \
	llvm/Analysis/TargetLibraryInfo.inc|-gen-target-library-info

MIN_TABLEGEN_OUTPUT.ValueTypes.td+= \
	llvm/CodeGen/GenVT.inc|-gen-vt

.if !defined(MIN_TABLEGEN_ONLY)
TABLEGEN_SRC+= \
	ACC.td \
	COFFOptions.td \
	OMP.td \
	Options.td

TABLEGEN_OUTPUT.ACC.td+= \
	llvm/Frontend/OpenACC/ACC.h.inc|--gen-directive-decl \
	llvm/Frontend/OpenACC/ACC.inc|--gen-directive-impl

TABLEGEN_OUTPUT.COFFOptions.td+= \
	COFFOptions.inc|-gen-opt-parser-defs

TABLEGEN_OUTPUT.OMP.td+= \
	llvm/Frontend/OpenMP/OMP.h.inc|--gen-directive-decl \
	llvm/Frontend/OpenMP/OMP.inc|--gen-directive-impl

TABLEGEN_OUTPUT.Options.td+= \
	clang/Options/Options.inc|-gen-opt-parser-defs

CLANG_TABLEGEN_SRC+= \
	Attr.td \
	BuiltinTemplates.td \
	Builtins.td \
	BuiltinsAArch64.td \
	BuiltinsAMDGPU.td \
	BuiltinsBPF.td \
	BuiltinsDirectX.td \
	BuiltinsHexagon.td \
	BuiltinsNVPTX.td \
	BuiltinsRISCV.td \
	BuiltinsSPIRVCL.td \
	BuiltinsSPIRVCommon.td \
	BuiltinsSPIRVVK.td \
	BuiltinsSystemZ.td \
	BuiltinsX86.td \
	BuiltinsX86_64.td \
	BuiltinsZOS.td \
	Checkers.td \
	CommentCommands.td \
	CommentHTMLNamedCharacterReferences.td \
	CommentHTMLTags.td \
	CommentNodes.td \
	DeclNodes.td \
	Diagnostic.td \
	Nodes.td \
	Opcodes.td \
	OpenCLBuiltins.td \
	PropertiesBase.td \
	StmtDataCollectors.td \
	StmtNodes.td \
	TypeNodes.td \
	TypeProperties.td \
	arm_cde.td \
	arm_fp16.td \
	arm_mve.td \
	arm_neon.td \
	arm_sme.td \
	arm_sve.td \
	riscv_andes_vector.td \
	riscv_sifive_vector.td \
	riscv_vector.td

CLANG_TABLEGEN_OUTPUT.Attr.td+= \
	clang/AST/Attrs.inc|-gen-clang-attr-classes \
	clang/AST/AttrImpl.inc|-gen-clang-attr-impl \
	clang/AST/AttrTextNodeDump.inc|-gen-clang-attr-text-node-dump \
	clang/AST/AttrNodeTraverse.inc|-gen-clang-attr-node-traverse \
	clang/AST/AttrVisitor.inc|-gen-clang-attr-ast-visitor \
	clang/Basic/AttrList.inc|-gen-clang-attr-list \
	clang/Basic/AttrParsedAttrList.inc|-gen-clang-attr-parsed-attr-list \
	clang/Basic/AttrSubMatchRulesList.inc|-gen-clang-attr-subject-match-rule-list \
	clang/Basic/RegularKeywordAttrInfo.inc|-gen-clang-regular-keyword-attr-info \
	clang/Basic/AttrHasAttributeImpl.inc|-gen-clang-attr-has-attribute-impl \
	clang/Basic/CXX11AttributeInfo.inc|-gen-cxx11-attribute-info \
	clang/Basic/AttributeSpellingList.inc|-gen-attribute-spelling-list \
	clang/Parse/AttrParserStringSwitches.inc|-gen-clang-attr-parser-string-switches \
	clang/Parse/AttrSubMatchRulesParserStringSwitches.inc|-gen-clang-attr-subject-match-rules-parser-string-switches \
	clang/Sema/AttrTemplateInstantiate.inc|-gen-clang-attr-template-instantiate \
	clang/Sema/AttrParsedAttrKinds.inc|-gen-clang-attr-parsed-attr-kinds \
	clang/Sema/AttrIsTypeDependent.inc|-gen-clang-attr-is-type-dependent \
	clang/Sema/AttrSpellingListIndex.inc|-gen-clang-attr-spelling-index \
	clang/Sema/AttrParsedAttrImpl.inc|-gen-clang-attr-parsed-attr-impl \
	clang/Serialization/AttrPCHRead.inc|-gen-clang-attr-pch-read \
	clang/Serialization/AttrPCHWrite.inc|-gen-clang-attr-pch-write \
	AttrDocTable.inc|-gen-clang-attr-doc-table

CLANG_TABLEGEN_OUTPUT.BuiltinTemplates.td+= \
	clang/Basic/BuiltinTemplates.inc|-gen-clang-builtin-templates

CLANG_TABLEGEN_OUTPUT.Builtins.td+= \
	clang/Basic/Builtins.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.BuiltinsAArch64.td+= \
	clang/Basic/BuiltinsAArch64.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.BuiltinsAMDGPU.td+= \
	clang/Basic/BuiltinsAMDGPU.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.BuiltinsBPF.td+= \
	clang/Basic/BuiltinsBPF.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.BuiltinsDirectX.td+= \
	clang/Basic/BuiltinsDirectX.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.BuiltinsHexagon.td+= \
	clang/Basic/BuiltinsHexagon.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.BuiltinsNVPTX.td+= \
	clang/Basic/BuiltinsNVPTX.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.BuiltinsRISCV.td+= \
	clang/Basic/BuiltinsRISCV.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.BuiltinsSPIRVCL.td+= \
	clang/Basic/BuiltinsSPIRVCL.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.BuiltinsSPIRVCommon.td+= \
	clang/Basic/BuiltinsSPIRVCommon.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.BuiltinsSPIRVVK.td+= \
	clang/Basic/BuiltinsSPIRVVK.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.BuiltinsSystemZ.td+= \
	clang/Basic/BuiltinsSystemZ.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.BuiltinsX86.td+= \
	clang/Basic/BuiltinsX86.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.BuiltinsX86_64.td+= \
	clang/Basic/BuiltinsX86_64.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.BuiltinsZOS.td+= \
	clang/Basic/BuiltinsZOS.inc|-gen-clang-builtins

CLANG_TABLEGEN_OUTPUT.Checkers.td+= \
	clang/StaticAnalyzer/Checkers/Checkers.inc|-gen-clang-sa-checkers

CLANG_TABLEGEN_OUTPUT.CommentCommands.td+= \
	clang/AST/CommentCommandInfo.inc|-gen-clang-comment-command-info \
	clang/AST/CommentCommandList.inc|-gen-clang-comment-command-list

CLANG_TABLEGEN_OUTPUT.CommentHTMLNamedCharacterReferences.td+= \
	clang/AST/CommentHTMLNamedCharacterReferences.inc|-gen-clang-comment-html-named-character-references

CLANG_TABLEGEN_OUTPUT.CommentHTMLTags.td+= \
	clang/AST/CommentHTMLTags.inc|-gen-clang-comment-html-tags \
	clang/AST/CommentHTMLTagsProperties.inc|-gen-clang-comment-html-tags-properties

CLANG_TABLEGEN_OUTPUT.CommentNodes.td+= \
	clang/AST/CommentNodes.inc|-gen-clang-comment-nodes

CLANG_TABLEGEN_OUTPUT.DeclNodes.td+= \
	clang/AST/DeclNodes.inc|-gen-clang-decl-nodes

CLANG_TABLEGEN_OUTPUT.Diagnostic.td+= \
	clang/Basic/DiagnosticAnalysisKinds.inc|-gen-clang-diags-defs^-clang-component=Analysis \
	clang/Basic/DiagnosticAnalysisEnums.inc|-gen-clang-diags-enums^-clang-component=Analysis \
	clang/Basic/DiagnosticAnalysisCompatIDs.inc|-gen-clang-diags-compat-ids^-clang-component=Analysis \
	clang/Basic/DiagnosticAnalysisInterface.inc|-gen-clang-diags-iface^-clang-component=Analysis \
	clang/Basic/DiagnosticASTKinds.inc|-gen-clang-diags-defs^-clang-component=AST \
	clang/Basic/DiagnosticASTEnums.inc|-gen-clang-diags-enums^-clang-component=AST \
	clang/Basic/DiagnosticASTCompatIDs.inc|-gen-clang-diags-compat-ids^-clang-component=AST \
	clang/Basic/DiagnosticASTInterface.inc|-gen-clang-diags-iface^-clang-component=AST \
	clang/Basic/DiagnosticCommentKinds.inc|-gen-clang-diags-defs^-clang-component=Comment \
	clang/Basic/DiagnosticCommentEnums.inc|-gen-clang-diags-enums^-clang-component=Comment \
	clang/Basic/DiagnosticCommentCompatIDs.inc|-gen-clang-diags-compat-ids^-clang-component=Comment \
	clang/Basic/DiagnosticCommentInterface.inc|-gen-clang-diags-iface^-clang-component=Comment \
	clang/Basic/DiagnosticCommonKinds.inc|-gen-clang-diags-defs^-clang-component=Common \
	clang/Basic/DiagnosticCommonEnums.inc|-gen-clang-diags-enums^-clang-component=Common \
	clang/Basic/DiagnosticCommonCompatIDs.inc|-gen-clang-diags-compat-ids^-clang-component=Common \
	clang/Basic/DiagnosticCommonInterface.inc|-gen-clang-diags-iface^-clang-component=Common \
	clang/Basic/DiagnosticCrossTUKinds.inc|-gen-clang-diags-defs^-clang-component=CrossTU \
	clang/Basic/DiagnosticCrossTUEnums.inc|-gen-clang-diags-enums^-clang-component=CrossTU \
	clang/Basic/DiagnosticCrossTUCompatIDs.inc|-gen-clang-diags-compat-ids^-clang-component=CrossTU \
	clang/Basic/DiagnosticCrossTUInterface.inc|-gen-clang-diags-iface^-clang-component=CrossTU \
	clang/Basic/DiagnosticDriverKinds.inc|-gen-clang-diags-defs^-clang-component=Driver \
	clang/Basic/DiagnosticDriverEnums.inc|-gen-clang-diags-enums^-clang-component=Driver \
	clang/Basic/DiagnosticDriverCompatIDs.inc|-gen-clang-diags-compat-ids^-clang-component=Driver \
	clang/Basic/DiagnosticDriverInterface.inc|-gen-clang-diags-iface^-clang-component=Driver \
	clang/Basic/DiagnosticFrontendKinds.inc|-gen-clang-diags-defs^-clang-component=Frontend \
	clang/Basic/DiagnosticFrontendEnums.inc|-gen-clang-diags-enums^-clang-component=Frontend \
	clang/Basic/DiagnosticFrontendCompatIDs.inc|-gen-clang-diags-compat-ids^-clang-component=Frontend \
	clang/Basic/DiagnosticFrontendInterface.inc|-gen-clang-diags-iface^-clang-component=Frontend \
	clang/Basic/DiagnosticInstallAPIKinds.inc|-gen-clang-diags-defs^-clang-component=InstallAPI \
	clang/Basic/DiagnosticInstallAPIEnums.inc|-gen-clang-diags-enums^-clang-component=InstallAPI \
	clang/Basic/DiagnosticInstallAPICompatIDs.inc|-gen-clang-diags-compat-ids^-clang-component=InstallAPI \
	clang/Basic/DiagnosticInstallAPIInterface.inc|-gen-clang-diags-iface^-clang-component=InstallAPI \
	clang/Basic/DiagnosticLexKinds.inc|-gen-clang-diags-defs^-clang-component=Lex \
	clang/Basic/DiagnosticLexEnums.inc|-gen-clang-diags-enums^-clang-component=Lex \
	clang/Basic/DiagnosticLexCompatIDs.inc|-gen-clang-diags-compat-ids^-clang-component=Lex \
	clang/Basic/DiagnosticLexInterface.inc|-gen-clang-diags-iface^-clang-component=Lex \
	clang/Basic/DiagnosticParseKinds.inc|-gen-clang-diags-defs^-clang-component=Parse \
	clang/Basic/DiagnosticParseEnums.inc|-gen-clang-diags-enums^-clang-component=Parse \
	clang/Basic/DiagnosticParseCompatIDs.inc|-gen-clang-diags-compat-ids^-clang-component=Parse \
	clang/Basic/DiagnosticParseInterface.inc|-gen-clang-diags-iface^-clang-component=Parse \
	clang/Basic/DiagnosticRefactoringKinds.inc|-gen-clang-diags-defs^-clang-component=Refactoring \
	clang/Basic/DiagnosticRefactoringEnums.inc|-gen-clang-diags-enums^-clang-component=Refactoring \
	clang/Basic/DiagnosticRefactoringCompatIDs.inc|-gen-clang-diags-compat-ids^-clang-component=Refactoring \
	clang/Basic/DiagnosticRefactoringInterface.inc|-gen-clang-diags-iface^-clang-component=Refactoring \
	clang/Basic/DiagnosticSemaKinds.inc|-gen-clang-diags-defs^-clang-component=Sema \
	clang/Basic/DiagnosticSemaEnums.inc|-gen-clang-diags-enums^-clang-component=Sema \
	clang/Basic/DiagnosticSemaCompatIDs.inc|-gen-clang-diags-compat-ids^-clang-component=Sema \
	clang/Basic/DiagnosticSemaInterface.inc|-gen-clang-diags-iface^-clang-component=Sema \
	clang/Basic/DiagnosticSerializationKinds.inc|-gen-clang-diags-defs^-clang-component=Serialization \
	clang/Basic/DiagnosticSerializationEnums.inc|-gen-clang-diags-enums^-clang-component=Serialization \
	clang/Basic/DiagnosticSerializationCompatIDs.inc|-gen-clang-diags-compat-ids^-clang-component=Serialization \
	clang/Basic/DiagnosticSerializationInterface.inc|-gen-clang-diags-iface^-clang-component=Serialization \
	clang/Basic/DiagnosticTrapKinds.inc|-gen-clang-diags-defs^-clang-component=Trap \
	clang/Basic/DiagnosticTrapEnums.inc|-gen-clang-diags-enums^-clang-component=Trap \
	clang/Basic/DiagnosticTrapCompatIDs.inc|-gen-clang-diags-compat-ids^-clang-component=Trap \
	clang/Basic/DiagnosticTrapInterface.inc|-gen-clang-diags-iface^-clang-component=Trap \
	clang/Basic/DiagnosticGroups.inc|-gen-clang-diag-groups \
	clang/Basic/DiagnosticIndexName.inc|-gen-clang-diags-index-name \
	clang/Basic/DiagnosticStableIDs.inc|-gen-clang-diags-stable-ids \
	clang/Basic/DiagnosticAllCompatIDs.inc|-gen-clang-diags-compat-ids

CLANG_TABLEGEN_OUTPUT.Nodes.td+= \
	clang/Tooling/Syntax/Nodes.inc|-gen-clang-syntax-node-list \
	clang/Tooling/Syntax/NodeClasses.inc|-gen-clang-syntax-node-classes

CLANG_TABLEGEN_OUTPUT.Opcodes.td+= \
	Opcodes.inc|-gen-clang-opcodes

CLANG_TABLEGEN_OUTPUT.OpenCLBuiltins.td+= \
	OpenCLBuiltins.inc|-gen-clang-opencl-builtins

CLANG_TABLEGEN_OUTPUT.PropertiesBase.td+= \
	clang/AST/AbstractBasicReader.inc|-gen-clang-basic-reader \
	clang/AST/AbstractBasicWriter.inc|-gen-clang-basic-writer

CLANG_TABLEGEN_OUTPUT.StmtDataCollectors.td+= \
	clang/AST/StmtDataCollectors.inc|-gen-clang-data-collectors

CLANG_TABLEGEN_OUTPUT.StmtNodes.td+= \
	clang/AST/StmtNodes.inc|-gen-clang-stmt-nodes

CLANG_TABLEGEN_OUTPUT.TypeNodes.td+= \
	clang/AST/TypeNodes.inc|-gen-clang-type-nodes

CLANG_TABLEGEN_OUTPUT.TypeProperties.td+= \
	clang/AST/AbstractTypeReader.inc|-gen-clang-type-reader \
	clang/AST/AbstractTypeWriter.inc|-gen-clang-type-writer

CLANG_TABLEGEN_OUTPUT.arm_cde.td+= \
	clang/Basic/arm_cde_builtins.inc|-gen-arm-cde-builtin-def \
	clang/Basic/arm_cde_builtin_cg.inc|-gen-arm-cde-builtin-codegen \
	clang/Basic/arm_cde_builtin_sema.inc|-gen-arm-cde-builtin-sema \
	clang/Basic/arm_cde_builtin_aliases.inc|-gen-arm-cde-builtin-aliases

CLANG_TABLEGEN_OUTPUT.arm_fp16.td+= \
	clang/Basic/arm_fp16.inc|-gen-arm-neon-sema

CLANG_TABLEGEN_OUTPUT.arm_mve.td+= \
	clang/Basic/arm_mve_builtins.inc|-gen-arm-mve-builtin-def \
	clang/Basic/arm_mve_builtin_cg.inc|-gen-arm-mve-builtin-codegen \
	clang/Basic/arm_mve_builtin_sema.inc|-gen-arm-mve-builtin-sema \
	clang/Basic/arm_mve_builtin_aliases.inc|-gen-arm-mve-builtin-aliases

CLANG_TABLEGEN_OUTPUT.arm_neon.td+= \
	clang/Basic/arm_neon.inc|-gen-arm-neon-sema

CLANG_TABLEGEN_OUTPUT.arm_sme.td+= \
	clang/Basic/arm_sme_builtins.inc|-gen-arm-sme-builtins \
	clang/Basic/arm_sme_builtins.json|-gen-arm-sme-builtins-json \
	clang/Basic/arm_sme_builtin_cg.inc|-gen-arm-sme-builtin-codegen \
	clang/Basic/arm_sme_sema_rangechecks.inc|-gen-arm-sme-sema-rangechecks \
	clang/Basic/arm_sme_streaming_attrs.inc|-gen-arm-sme-streaming-attrs \
	clang/Basic/arm_sme_builtins_za_state.inc|-gen-arm-sme-builtin-za-state

CLANG_TABLEGEN_OUTPUT.arm_sve.td+= \
	clang/Basic/arm_immcheck_types.inc|-gen-arm-immcheck-types \
	clang/Basic/arm_sve_builtins.inc|-gen-arm-sve-builtins \
	clang/Basic/arm_sve_builtins.json|-gen-arm-sve-builtins-json \
	clang/Basic/arm_sve_builtin_cg.inc|-gen-arm-sve-builtin-codegen \
	clang/Basic/arm_sve_typeflags.inc|-gen-arm-sve-typeflags \
	clang/Basic/arm_sve_sema_rangechecks.inc|-gen-arm-sve-sema-rangechecks \
	clang/Basic/arm_sve_streaming_attrs.inc|-gen-arm-sve-streaming-attrs

CLANG_TABLEGEN_OUTPUT.riscv_andes_vector.td+= \
	clang/Basic/riscv_andes_vector_builtins.inc|-gen-riscv-andes-vector-builtins \
	clang/Basic/riscv_andes_vector_builtin_cg.inc|-gen-riscv-andes-vector-builtin-codegen \
	clang/Basic/riscv_andes_vector_builtin_sema.inc|-gen-riscv-andes-vector-builtin-sema

CLANG_TABLEGEN_OUTPUT.riscv_sifive_vector.td+= \
	clang/Basic/riscv_sifive_vector_builtins.inc|-gen-riscv-sifive-vector-builtins \
	clang/Basic/riscv_sifive_vector_builtin_cg.inc|-gen-riscv-sifive-vector-builtin-codegen \
	clang/Basic/riscv_sifive_vector_builtin_sema.inc|-gen-riscv-sifive-vector-builtin-sema

CLANG_TABLEGEN_OUTPUT.riscv_vector.td+= \
	clang/Basic/riscv_vector_builtins.inc|-gen-riscv-vector-builtins \
	clang/Basic/riscv_vector_builtin_cg.inc|-gen-riscv-vector-builtin-codegen \
	clang/Basic/riscv_vector_builtin_sema.inc|-gen-riscv-vector-builtin-sema

.endif

.include "${.PARSEDIR}/../tablegen.mk"

depend dependall all: ${DPSRCS}

.include <bsd.prog.mk>
