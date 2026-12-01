# Migration Workflow and Runtime Contract

Migrate Cortex-M firmware from Arm Compiler 6 (armclang, armasm, armar, armlink and the Arm C library) to LLVM Clang (clang/clang++, llvm-ar, LLD, llvm-objcopy and llvm-objdump). Use Picolibc by default or LLVM libc when requested. Both toolchains must already be installed. Use the CMSIS Developer Assistant to activate the existing tool environment.

Read this entire contract and applicable project instructions before starting any migration, including a recovery or rerun.

## Contents

- [Phase 1 — Analyze and propose subtasks](#phase-1--analyze-and-propose-subtasks)
- [Phase 2 — Execute selected subtasks](#phase-2--execute-selected-subtasks)
- [Startup conversion requirements](#startup-conversion-requirements)
- [Linker migration requirements](#linker-migration-requirements)
- [Build, image and runtime validation](#validation)
- [Phase 3 — Report](#phase-3--report)

## Phase 1 — Analyze and propose subtasks

### Discovery and YAML scope

Phase 1 is read-only. Resolve the solution, target type or target set, build types, project/image contexts and cores. Use the user's selection or a unique match. If multiple solutions or targets remain, ask for the selection in the proposal before validating one. Use the effective `device` field from the solution or project for device-specific decisions.

- In both phases, inspect, reference and propose edits to YAML only under `*.csolution.yml`, `*.cproject.yml`, `*.cgen.yml` and `*.clayer.yml`. Inspect relevant non-YAML startup, scatter, linker, assembly, source and header files. Ignore CMake, Ninja and clangd inputs. If a setting appears to be available only in an excluded file such as `cdefault.yml`, describe the unknown in a manual-review subtask and omit the excluded YAML path from `Impacted files`.
- During Phase 2 validation only, read generated `*.cbuild*.yml` as evidence of the effective compiler, linker script, region header and artifacts. These files are read-only.
- If discovery is empty, incomplete or contradictory, use `rg --files` with scoped filename globs and open the allowed files directly. Read at least one allowed manifest when accessible. If visibility is still insufficient, add one manual-review subtask with the exact missing or unreadable files/references and request access. Continue Phase 1 with any verified partial findings.

### Classify migration candidates

Check for AC6-specific compiler and linker options, startup or assembly in armasm syntax, custom scatter placement and RW/ZI, RAM functions, no-init sections and linker symbols. Also review source portability, converter/post-build commands, vendor low-level routines, C runtime integration, RTOS/middleware object layouts and multi-core or multi-image boot. Use the Phase 2 conversion sections to identify what would need to change and which evidence each change requires.

- **Automatic** — Deterministic toolchain switches in the solution/project, compiler and warning flags, executable names, include paths, defines, utility swaps and output names with a verified mapping.
- **Manual review required** — Startup, linker options or semantics, scatter files, inline assembly, nonportable attributes, runtime assumptions and entry changes, custom RAM initialization, RTOS object and middleware pool contracts, MPU/safety-zone behavior and multi-core boot.

If LLVM libc was requested, include its configuration as a selectable subtask. Group related edits or state their dependencies in their scope.

### Phase 1 response contract

Emit only the following shape, with literal sentinel lines and two headings in order. A visibility blocker takes one numbered manual-review item and stays inside the sentinels. Give each numbered subtask a title and exactly the three shown fields. Use `automatic` or `manual review required` and plain workspace-relative impacted paths without links or URLs.

```text
BEGIN_PHASE1_OUTPUT
Proposed subtasks
1. <subtask title>
Scope: ...
Risk class: automatic
Impacted files: path1, path2, ...

Execution confirmation
Reply with: execute <id list> (example: execute 1, 3, 5) or execute all.
END_PHASE1_OUTPUT
```

Check the sentinels, two headings, subtask titles and fields, paths and final confirmation prompt. Regenerate an invalid response before sending. If the exact format cannot be emitted, return `PHASE1_CONTRACT_VIOLATION` and stop. Relay the payload verbatim, including when asked to summarize or reformat it.

## Phase 2 — Execute selected subtasks

### Confirmation, preflight and backups

Start Phase 2 in a later turn after receiving `execute <id list>`, `execute all`, or `all subtasks` in response to Phase 1. Only execute selected subtasks. Generic replies such as `continue`, `go ahead`, `do it`, or the initial request for a full migration do not supply subtask confirmation. Stop at the Phase 1 proposal until there is an explicit selection.

Before editing, produce a preflight checklist covering the complete contract read, explicit subtask selection, existing-file backups, AC6 map backups, startup and linker-template provenance, which generated build metadata will prove the active inputs, and readiness to populate the completion evidence table.

- Before modifying or overwriting any existing file, including a template destination, copy it in place with its extension followed by `.bk` (for example, `startup.c.bk`). Keep the original backup on reruns.
- Back up all existing maps/listings (`*.map`, `*.lst`) at workspace-root `backup_AC6_maps/` under their existing filenames. Use context subdirectories to preserve same-name files. Capture [AC6 baseline evidence](#ac6-baseline) before refresh or build can replace the artifacts.
- Stop immediately with `LINKER_TEMPLATE_CONTRACT_VIOLATION` if the backup, startup-template, linker-template, linker provenance or completion-table requirements cannot be met.

### Conversion and editing rules

Apply selected automatic changes and make a best-effort attempt at selected manual-review conversions. Verify equivalent behavior step by step. Change functional semantics only when evidence establishes the change is safe. Keep unsupported original source, preserve comments unless obsolete, and keep unrelated code out of the migration. Create a distinct file for semantic rewrites. If no safe equivalent exists or equivalence is uncertain, keep a buildable fallback, add specific TODOs or comments, and report the outstanding verification, assumptions and any workarounds or behavior changes with their evidence.

### Source-level portability review

Check `section` and `used` attributes, packed/aligned structures, weak symbols, aliases, naked functions, interrupt handlers, compiler pragmas and predefined macros, armclang intrinsics and builtins, inline assembly syntax and constraints, and references to linker-generated symbols. Map compiler flags and post-build operations only when the target equivalent is verified.

### LLVM libc configuration

For a selected LLVM libc migration, merge the following into `solution.misc` in the project's `*.csolution.yml` alongside `compiler: CLANG`. Reuse an applicable CLANG entry when present. Preserve unrelated compiler entries and options and the existing context restrictions. Avoid duplicate flags and keys.

```yaml
misc:
  - for-compiler: CLANG
    C-CPP:
      - --config=llvmlibc.cfg
    Link:
      - -nostartfiles
      - -lcrt0
      - --config=llvmlibc.cfg
```

Verify effective C/C++ and link options and that startup, retargeting and linked libraries use LLVM libc. Reconcile the startup library with the semihosting configuration where applicable.

### Startup conversion requirements

Apply the common checklist before evaluating each special case. Adapt startup and the active linker input together.

#### Common startup conversion

1. Reuse an existing AC6 C startup if it works with CLANG and the selected runtime. Also prefer an existing GNU-compatible startup or a vendor-supported GNU/LLVM alternative that preserves the reset and runtime contract. If there is no suitable vendor path and the original cannot safely be adapted, such as an armasm-only startup, derive a distinct C startup from the [CMSIS startup template](https://github.com/ARM-software/CMSIS_6/blob/0a30407922e6d745f1a2b35301090872fe983798/CMSIS/Core/Template/Device_M/Source/startup_Device.c).
2. Include the device header or other headers declaring the required external symbols. For the CMSIS CLANG template, explicitly declare/use the template's `__INITIAL_SP`, `__STACK_LIMIT` and `__STACK_SEAL` symbols as applicable to the core. Bind vector entry zero to `__INITIAL_SP`, use CMSIS stack sealing for CMSE, match the vector section to the linker's retained input section, and leave stack/heap allocations to the linker. Preserve the template symbol names.
3. Keep the original startup file unchanged for comparison and fallback unless the user authorized replacing it. Select exactly one startup provider per image when testing. Update the preferred project/generator startup path and remove the old build reference from the migrated context only after the replacement builds, its reset/runtime behavior is verified and the path is recorded. Report reuse or generation, assumptions and remaining manual adaptations. A selected startup conversion requires a verified compatible or template-derived startup in the build unless a tooling blocker is explicit.

#### Startup ordering

Trace reset through interrupt masking/unmasking, FPU enable, TCM/cache/ECC/MPU setup, vector relocation, custom RAM initialization, `SystemInit`, C runtime entry, constructors, RTOS/toolchain hooks and `main`. Preserve the original order unless evidence shows a change is needed. Verify the effective order from source and linked/runtime evidence. Prove hooks such as `software_init_hook()` are reached using references, linked evidence, runtime documentation or debugger observations.

#### Special handling A — Scatter-loaded RAM execution and custom initialization

Apply when the AC6 startup or scatter file uses ROM-loaded RAM code/data, veneers/trampolines, vector relocation/aliasing, or custom RW/ZI. AC6 `__main`/`__scatterload` can handle ranges that the target `__PROGRAM_START` path does not initialize. Determine what `_start` or the chosen runtime initializes, including actual `.data`, `.bss`, TLS (`.tdata`, `.tbss`) and constructors.

- Map each AC6 execution region. Classify custom regions as copied, zeroed, preserved no-init, intentionally uninitialized or unused/unreachable. Use the final CLANG script, startup and linked layout to prove which input sections the actual ranges cover. Section names alone do not prove coverage.
- Provide explicit placement and load source, run destination and size for sections whose load and execution addresses differ or whose startup handling lies outside default ranges. Preserve deterministic RAM order where needed, such as a veneer first in its RAM window, with ROM LMA and RAM VMA. Place new veneer or vector relocation assembly in a dedicated source file and avoid hard-coded literal-offset tables in C inline assembly.
- Copy uncovered initialized RAM and zero uncovered ZI before `__PROGRAM_START` unless the selected runtime/linker combination is proven to cover those exact sections. Record the copy behavior and source/destination/size evidence.
- Couple startup and linker symbols to the same initialization model. Use the existing/default model if it already works. Contiguous ranges must expose the runtime's generic symbols, table-driven startup must have the exact table symbols, and per-region startup must consume matching named symbols with correct load/run semantics. Provide equivalent start/end/limit/length symbols for source or middleware consumers, or explain why a reference is unused/unreachable. Suggested names are `__<region>_start`, `__<region>_end`, `__<region>_size` and for copies `__<region>_source`.
- Prove broad ranges such as `__bss_start` to `__bss_end` cover every intended ZI section and exclude preserved/no-init, heap, stack, DMA descriptors, shared memory, and retained RTOS, MPU/safety and Event Recorder windows. Prove custom copy/zero hooks honor those exclusions using final linked evidence.

#### Vendor no-init and retained state

Search source and generated headers for `CY_NOINIT`, `NO_INIT`, `__NO_INIT`, section/used attributes and timing state such as `SystemCoreClock` or `cy_delayFreqMhz`. Inspect emitted or preprocessed names when practical. On Infineon CAT1/T2G check explicitly for names such as `__DATA, __noinit`.

Place those exact inputs in explicit allocatable, writable `NOLOAD`/`NOBITS` sections in the intended RAM, outside startup and runtime copy/zero ranges. Verify section type, flags, placement and retention in the linked image. Show that values written before C runtime entry survive it. Missing preservation evidence fails the custom RAM init model gate.

#### Cortex-M0/M0+ vector relocation gate

For Cortex-M0/M0+ and other images with relocated vectors, verify the RAM vector section is allocatable/writable (ELF flags equivalent to `WA`) and `NOBITS`/`NOLOAD` when retained. The startup symbol such as `__ramVectors` must resolve to a nonzero, device-aligned address in the intended writable SRAM. Prove the copy/install precedes interrupt use and that VTOR, where present, or the device-specific remap selects that identical address. Missing evidence blocks completion, including for boot and multi-image targets.

#### Special handling B — TrustZone/CMSE startup and linking

Apply for Armv8-M with TrustZone, or when CMSE options, macros, attributes, intrinsics, partition headers, startup/handoff code, gateway veneers, imported CMSE libraries, or security-domain regions/symbols are present.

1. Identify the actual image model from project and linker inputs. Distinguish Secure-only, Non-secure-only, Secure plus imported Non-secure symbols, separate Secure/Non-secure sections in one ELF, and separate output images. A section such as `.text.ns` alone is insufficient. Locate attribution setup in startup, partition headers, generated RTE, BSP, bootloader or an external security controller.
2. Trace initial stack symbols, vectors, VTOR, attribution, stack seal, C runtime handoff and Non-secure transition. Inspect MSP/PSP setup, reset entry, callbacks, gateway calls and linker-symbol references. Preserve Secure sealing and the original attribution/runtime/handoff order, with SAU/IDAU or external attribution in place before dependent access or branching. Preserve Non-secure stack top, MSP/PSP and VTOR setup where used, and the reset handoff ABI, including pointer type, Thumb bit/state, registers, stack state, privilege and barriers.
3. Reconcile Secure and Non-secure code/data, heaps, stacks, stack seal, NSC gateways, shared memory, boot metadata, veneers/trampolines and externally attributed windows. Preserve bases, sizes, alignment, LMA/VMA, permissions, init policy and attribution. Provide equivalent boundary symbols or documented compatibility aliases for stack tops/limits, heaps, images, vectors, NSC start/end and shared memory. Add linker overlap/overflow assertions for reservations, especially stack/heap/seal, NSC, Non-secure stack, shared memory and boot metadata.
4. Record the AC6 scatter region collecting `*(Veneer$$CMSE)` with base, size, alignment and load/run addresses. Apply [case A](#special-handling-a--scatter-loaded-ram-execution-and-custom-initialization) when it is scatter-loaded.
   - With only a gateway veneer and direct branch reach to the Secure implementation, place `KEEP(*(.gnu.sgstubs))` in NSC. Pass `-Wl,--cmse-implib` and `-Wl,--out-implib=<secure_import_library.o>` when an import object is required. Verify the public symbol resolves to the SG veneer and `__acle_se_<name>` to the Secure implementation.
   - If AC6 has an extra long veneer (`Veneer$$Code`, `Long Thumb to Thumb Veneer`) or branch reachability requires one, preserve the SG entry and implement a verified long-branch mechanism, such as an assembly trampoline or linker-provided equivalent. Document the attempt and evidence. Use the editing rules for unresolved reset, attribution, vector, seal or transition behavior.

#### Special handling C — Bootloader, secondary-core or multi-image handoff

Apply when there is a bootloader, secondary image/core, boot metadata, handoff symbols or reset-time transfer. Preserve image boundaries, vectors, stacks, reset entry, handoff ABI, shared-memory ownership/cacheability and boot metadata. Verify the order of cache/MPU, security attribution, interrupt, stack and vector setup at the handoff. Verify boot addresses and handoff symbols against each linked image and its generated metadata. Record the handoff path, image bounds, vectors, stacks and shared-memory rules. Unverified boot or secondary-core behavior requires manual review.

### Low-level device/runtime helpers

Verify CLANG selects compatible delay loops, critical-section entry/exit, interrupt enable/disable and dispatch, fault handlers, cache/ECC setup, weak startup hooks, syscalls/retargeting, semihosting stubs and RTOS/toolchain hooks. Keep working vendor GNU assembly unless concrete evidence shows incompatible semantics. Prefer proven vendor GNU/Clang implementations when ABI, registers or timing matter. For any unavoidable replacement, verify symbol resolution, calling convention, clobbers, section placement, generated instructions and timing where relevant. Record that evidence in the report.

### Linker migration requirements

#### Select the script

- Trace the active AC6 scatter file, region header and startup values. For an explicit AC6 scatter entry, add `for-compiler: AC6` before switching to CLANG. The optional field scopes the script to AC6. Keep any version and context restrictions and other entry settings. Scope explicit CLANG entries to CLANG.

  ```yaml
  linker:
    - script: linker/ac6.sct
      for-compiler: AC6
  ```

- Prefer an adaptable project- or board-layer CLANG/GNU script and its matching header. Preserve its project-specific topology, section order, symbols and startup contract. Record why it was selected. If none fits, select CLANG in the solution/project and [refresh](#build-and-refresh) to generate `clang_linker_script.ld.src` and `regions_*.h`. Rediscover the generated files before proceeding.
- Use the generic CMSIS template only after inspecting the project-specific scatter, headers and other linker candidates, documenting incompatibilities, adapting the template to equivalent topology and verifying final linked placement.
- Adapt an existing or generated script whenever one can meet the contract. The original custom-script exception applies only when neither can preserve required AC6 topology. Document rejected paths and exact missing semantics, preserve original topology, order, startup symbols, stack/heap and RTOS/middleware sections, and require final layout and symbol evidence. Compact or reduced replacements are prohibited.

#### Reconcile memory and validate the active inputs

- Use the AC6 scatter and memory layout headers as authority for each image/core's ROM/RAM bases, sizes and reserved windows, including SROM/private SRAM and core-specific slices. Preserve them exactly unless a documented source input establishes a change. Avoid duplicate constants or DFP-wide defaults where an image has a smaller partition. Prove final named regions, placements and bounds.
- Reconcile original stack and heap values from startup, scatter or linker symbols in the active CLANG header/script. Apply the relevant startup, RTOS/middleware and security checks to the same script.
- Before editing and at final validation identify the active script and effective memory header using generated `*.cbuild.yml` `linker.script` and `linker.regions` or the linker/preprocessor command. Verify the correct project/image is selected when multiple candidates exist. At final review, compare the script to the chosen baseline, restrict edits to contract-required fields, verify ordering and required sections, and confirm the final build references the edited input and header. Failure of template origin, allowed changes, active input or linked-placement checks is `LINKER_TEMPLATE_CONTRACT_VIOLATION`.
- Convert armlink options only to verified Clang/LLD mappings. Preserve AC6 semihosting through the selected runtime. For Picolibc or LLVM libc, try `-nostartfiles -lcrt0-semihost -lsemihost` where the libraries and target support it. Verify linkage and observed behavior.

### RTOS and middleware runtime contracts

Apply for CMSIS-RTOS2/RTX, FreeRTOS, ThreadX, Zephyr, vendor middleware, network/file/USB stacks, safety frameworks or other users of named memory sections. Inspect configuration, startup/vectors and linked layout.

- Preserve SVC, PendSV, SysTick, timer and fault handler ownership. Verify idle/timer/default/user thread, ISR and middleware stacks, ISR/message queues, object control blocks, data pools, DMA descriptors, non-cacheable buffers, shared memory, fault frames, interrupt tables and MPU/safety boundaries. Place specific inputs ahead of catch-alls such as `.bss.*`, `.data.*` or `.bss.os*` when location matters.
- Supply concrete, non-discarded start/end/length symbols on the active script for all applicable statically allocated classes when object pointer checking, usage accounting, safety classes, execution/MPU zones, object validation, debugger awareness or enumeration use them. Prove they enclose the objects. Weak undefined, orphaned or zero-length nonempty ranges fail the RTOS gate.
- For CMSIS-RTX, Event Recorder, safety classes, MPU zones or object pointer checking, verify static control blocks, idle/timer stacks, diagnostic buffers, filters/status and safety/zone sections. Check applicable concrete symbols such as `osRtxInfo`, `os_idle_thread_stack`, `os_timer_thread_stack`, `SysTimerState`, `EventBuffer`, `EventFilter`, `EventStatus`, or equivalents. Prove these objects are in intended RAM rather than generic data, heap or shared memory, and that any no-init diagnostic input maps to its intended specific `NOLOAD`/`NOBITS` output.
- Compare final addresses for RTOS, middleware, diagnostics, DMA and shared memory against the MPU/safety region table or actual runtime configuration and permissions. Keep object/stack checks, MPU zones, safety classes, watchdogs and privilege protections in the migrated build. Mark and revert any temporary diagnostic changes, and report them.
- If `osKernelInitialize()` or equivalent fails, audit active linker metadata, RTX/Event Recorder placement, no-init handling, vectors and SVC/PendSV/SysTick before editing RTOS source. For failed or unverified bring-up, report exact watch points, such as kernel start status, idle-thread counter, tick state, active thread and last RTOS error.

### Validation

Use the CMSIS Developer Assistant for build, image and runtime operations. Open the intended solution with `cmsis_action` `open_solution` and its absolute path if needed. Use `activate_environment` to resolve the installed toolchains. Pass the selected target type or `type@set` and verify the returned target. For artifact tools filter to the intended context/image/core and verify returned paths and compiler. Follow `get_session_status` and `get_recent_problems` after two identical failures.

#### AC6 baseline

Find the same-workspace, same-context AC6 AXF/ELF and armlink map/listing, including under `backup_AC6_maps/`. Before switching or overwriting outputs, use the [static audit](#post-link-static-audit) tools on AC6 and record context, compiler, exact paths and evidence. Build the matching AC6 context if output is missing/stale and baseline generation is in scope. If no matching baseline exists, record the search patterns and directories and mark baseline parity `N/A`. A known matching map whose evidence cannot be inspected or compared fails parity. The scatter parity check still applies.

#### Build and refresh

Use `cmsis_action` `refresh` to update CMSIS/RTE inputs and generate linker templates. Use `build` for ordinary incremental iterations once the generated graph is current. Use `rebuild` for toolchain or target/context switches, RTE/generator refresh, source-list changes, linker-template generation, suspected stale state, and the final clean build. Attempt final validation only after all selected edits affecting build inputs. Label earlier generation/probing actions and record any build side effects separately.

Allow at least 600 seconds for ordinary builds and up to 1200 seconds for clean, pack-regeneration or first builds. The action wait is capped at 600 seconds per call. If the wait expires or the task is still running, record the wait outcome and poll `cmsis_action` `status` for the same task. Record the action, target, final exit/result and relevant output. Use `get_build_diagnostics` for exact failure messages. Use the assistant tools for the CMSIS build graph throughout.

#### Post-link static audit

After every successful final rebuild, audit the active CLANG image and record exact evidence. Use the same tools for the AC6 baseline. Increase output limits where needed and check the linked image against every applicable conversion rule.

| Tool | Required evidence |
| --- | --- |
| `list_build_artifacts` | Exact context, compiler, fresh AXF/ELF and map paths, and reported memory regions. Use the generated metadata or effective command from the [linker check](#reconcile-memory-and-validate-the-active-inputs) to prove active script and header. |
| `get_section_layout` | Load segments, LMA/VMA, section extents/flags and contributing input objects where reported. Verify vector and relocation placement, default data/BSS/TLS, custom copy/zero/no-init, and RTOS, middleware, diagnostic, DMA, shared and vendor sections. Prove expected KEEP inputs, vectors, constructor arrays, objects/pools, RAM functions and boot metadata survive. Relevant orphaned or discarded inputs fail the audit. |
| `get_memory_usage` | Named ROM/RAM usage, fit in the intended per-image partitions and no overlap with reserved windows. |
| `lookup_symbol` | Check image/app entry, reset handler, `_start` or selected C entry, `main`, vectors, initial stack and limit, heap bounds and startup init symbols. Check RTOS/middleware/MPU/safety, fault frame and interrupt table, diagnostic and applicable DMA, boot and security symbols. Require concrete definitions and nonzero values where expected. |

Check reset-to-runtime ordering and prove startup's linked symbols and layout cover the actual copy, zero and preserved ranges. For the AC6 comparison, map each AC6 execution region to a CLANG equivalent and compare region bases/sizes, LMA/VMA, initialization and preserved state, section ordering, relevant RTOS/middleware/diagnostic/DMA/shared placements, MPU/safety access and validation boundaries. Exact order is required where source, scatter, RTOS, middleware, DMA hardware or MPU/safety policy depends on it. Document the reason and final evidence for intentional address/order deltas. Fix any mismatch or demonstrate equivalent behavior backed by linked evidence. If a required detail is unavailable through the tools, record the missing evidence and the exact manual check needed.

#### Runtime proof

Run a project smoke check with an observable expected application result, covering startup and the migration-sensitive features in use, such as custom RAM initialization, RTOS startup/ticks, and security, boot or multi-core handoff.

- On an FVP use `cmsis_action` `load_and_run` and capture application output or the test result.
- On a board use `cmsis_action` `load_and_debug` and observe the expected breakpoint/state or capture test output with debugger or `serial_*` tools. Clear temporary breakpoints as needed and `continue_execution` to leave the target running.
- Record context, FVP/board, exact image, action and expected/actual result. Mark missing runtime evidence unverified and document the next test. Session readiness alone is insufficient.

## Phase 3 — Report

Always create or update workspace-root `MIGRATION_REPORT.md` for Phase 2. Use these report sections:

- Overview
- Files inspected
- Automatic changes applied
- Manual review required items
- Flag mapping notes
- Linker template provenance
- Startup and runtime contract notes
- Post-link map/symbol audit
- AC6 baseline map comparison
- Validation checklist
- Open questions

Include unresolved issues, startup adaptation tasks, files needing review, assumptions, workarounds and exact next validation steps. For linker work record the chosen origin, rejected script candidates, provenance, active input evidence, template-preserved sections and explicit deviations. For stack/heap reconciliation record the startup source and original values, active script and region header, effective `__STACK_SIZE`/`__HEAP_SIZE` values and delta rationale.

### Required completion evidence table

Before the final response, populate this table for the selected contexts/images. Use only `PASS`, `FAIL` or `N/A`. Explain why a gate genuinely does not apply when using `N/A`.

| Gate | Required evidence | Status |
| ---- | ----------------- | ------ |
| Active linker verified | Generated build metadata or linker command references edited linker script | PASS/FAIL/N/A |
| Region header verified | Generated build metadata or linker command references edited region header | PASS/FAIL/N/A |
| AC6 scatter parity | Each AC6 execution region mapped to a CLANG equivalent | PASS/FAIL/N/A |
| AC6 baseline map parity | Existing AC6/armlink map from the same workspace/context is compared with the final CLANG map, or explicit search evidence proves no baseline map exists | PASS/FAIL/N/A |
| Custom RAM init model | Copy/zero/no-init policy and startup code evidence | PASS/FAIL/N/A |
| Startup/linker coupling | Startup symbols match linker symbols and map output | PASS/FAIL/N/A |
| Vendor no-init sections | No-init/retained-state variables are in intended NOLOAD/NOBITS regions | PASS/FAIL/N/A |
| Vector relocation | Cortex-M0/M0+ and relocated vector tables are in aligned writable SRAM | PASS/FAIL/N/A |
| RTOS sections | Idle/timer/thread stacks and RTOS objects placed intentionally | PASS/FAIL/N/A |
| RTOS validation boundaries | Object validation start/end/length symbols are concrete and match placed objects | PASS/FAIL/N/A |
| MPU/safety region access | RTOS, middleware, diagnostic, DMA, and shared-memory objects are inside runtime-accessible MPU/safety regions | PASS/FAIL/N/A |
| Middleware sections | DMA/shared/non-cacheable/middleware buffers placed intentionally | PASS/FAIL/N/A |
| Orphan section audit | Relevant no-init, RTOS, middleware, diagnostic, DMA, and shared inputs are explicitly placed | PASS/FAIL/N/A |
| Map audit | Final map addresses prove expected region placement | PASS/FAIL/N/A |
| Build validation | Final CMSIS Developer Assistant `rebuild` result | PASS/FAIL/N/A |
| Runtime proof | Observed application result from the FVP or board smoke check | PASS/FAIL/N/A |

### Completion and final response

Start with one exact status line:

- `Status: MIGRATION_COMPLETE` only when the proposal and execution contract was followed and every applicable conversion, evidence and validation gate passed.
- `Status: MIGRATION_INCOMPLETE` when selected work proceeds but there is a failed or unverified applicable gate, including missing, generic, contradictory or deferred evidence. For a build pass with a runtime failure or missing proof, include `MIGRATION_INCOMPLETE: build passes, runtime contract not proven` in the findings.
- `Status: MIGRATION_BLOCKED` when a prerequisite prevents the selected work from proceeding.
- `Status: LINKER_TEMPLATE_CONTRACT_VIOLATION` for the hard stops in the preflight and linker requirements.

Build success, caveats, assumptions, TODOs, manual-review items and unresolved risks do not satisfy evidence gates. For any status other than complete, put failed or unverified gates first and avoid describing the migration as complete, done, finished or migrated. After the status line, use **Findings**, **Automatic edits**, **Manual review items**, and **Validation steps** in that order.
