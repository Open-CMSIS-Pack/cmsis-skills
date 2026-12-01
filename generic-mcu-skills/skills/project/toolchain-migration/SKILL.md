---
name: toolchain-migration
description: Plan or perform an Arm Compiler 6 to LLVM Clang and LLD migration for a Cortex-M CMSIS solution in Keil Studio. Use for compiler, startup, scatter-file, linker, or C runtime conversion and for verifying the migrated image and runtime behavior.
---

# Toolchain Migration

## Prerequisites & Context

Use a Cortex-M CMSIS solution in VS Code with CMSIS Solution, CMSIS Developer Assistant, the project packs, AC6 and LLVM Clang/LLD. Use Picolibc by default or LLVM libc when requested. Runtime proof requires a configured FVP or a board with CMSIS Debugger and a supported probe. Derive device, core and optional RTOS, TrustZone and multi-image checks from the project.

## Workflow

Read the [migration workflow](references/migration-workflow.md) before starting. Use its discovery, confirmation and editing rules, then record the build, image and runtime results for the selected contexts. Follow applicable project instructions.

## Expected Output

Phase 1 returns a numbered subtask proposal. Execution produces the selected project changes and a workspace-root `MIGRATION_REPORT.md` with build, image and runtime evidence.

## Validation Resources

- [CMSIS Developer Assistant validation procedure](references/migration-workflow.md#validation)
- [CMSIS-Toolbox linker inputs](https://github.com/Open-CMSIS-Pack/cmsis-toolbox/blob/main/docs/YML-Input-Format.md#linker) and [resolved build metadata](https://github.com/Open-CMSIS-Pack/cmsis-toolbox/blob/main/docs/YML-CBuild-Format.md#linker)
- [Arm Toolchain for Embedded runtime and linker options](https://github.com/arm/arm-toolchain/tree/arm-software/arm-software/embedded)
