# Generic MCU Skills

This cmsis-skills collection contains skills for AI agents that create, bring up, debug, package, and automate microcontroller software through CMSIS and Open-CMSIS-Pack workflows.

"Generic MCU" describes reuse across multiple microcontroller families. It does not mean ecosystem-neutral. The skills use CMSIS interfaces, Open-CMSIS-Pack formats and tools, and the associated Visual Studio Code extensions. They avoid unnecessary compiler-, RTOS-, and vendor-specific behavior. Each skill identifies any additional device family, compiler, debugger, probe, RTOS, or vendor tool that it uses.

## List of skills

### Project

| Skill | Purpose | Artifacts |
| --- | --- | --- |
| [`add-cmsis-target`](skills/project/add-cmsis-target/SKILL.md) | Add a verified board or device target and offer compatible packaged board layers. | |
| [`check-cmsis-environment`](skills/project/check-cmsis-environment/SKILL.md) | Verify the exported CMSIS tools environment, CMSIS-Toolbox, CMake, Ninja, and available compiler toolchains. | |
| [`check-zephyr-environment`](skills/project/check-zephyr-environment/SKILL.md) | Verify a Zephyr workspace, its Python virtual environment, and venv-local west installation. | |
| [`configure-cmsis-gitignore`](skills/project/configure-cmsis-gitignore/SKILL.md) | Configure shared ignore policy during solution authoring or repository setup, using verified outputs and preserving project inputs and drop-ins. | <ul><li>Output: solution-local `.gitignore`</li></ul> |
| [`configure-cmsis-vscode-dropins`](skills/project/configure-cmsis-vscode-dropins/SKILL.md) | Place and validate solution-specific VS Code launch and task overrides beside their owning CMSIS solution files. | <ul><li>Output: solution-local `.vscode.d/launch.json` and/or `.vscode.d/tasks.json`</li></ul> |
| [`identify-cmsis-board-layer`](skills/project/identify-cmsis-board-layer/SKILL.md) | Identify packaged board layers compatible with a CMSIS target and its connections. | |
| [`identify-cmsis-board-support`](skills/project/identify-cmsis-board-support/SKILL.md) | Identify a CMSIS BSP for a board or a DFP for its fitted device. | |
| [`identify-zephyr-board`](skills/project/identify-zephyr-board/SKILL.md) | Resolve a physical board to its exact Zephyr board target and fitted MCU or SoC. | |
| [`prepare-cmsis-mlops-handoff`](skills/project/prepare-cmsis-mlops-handoff/SKILL.md) | Generate and validate the files exchanged between a CMSIS solution and an external MLOps system. | <ul><li>Input: generated `*.cbuild-mlops.yml` and referenced target configuration</li><li>Output: complete directory containing the declared `model.clayer` path</li></ul> |
| [`start-zephyr-project`](skills/project/start-zephyr-project/SKILL.md) | Create an initial west-integrated CMSIS solution and validated ignore rules for a Zephyr-supported board. | <ul><li>Output: solution-local `.gitignore` via `configure-cmsis-gitignore`</li></ul> |

### SDS

| Skill | Purpose | Artifacts |
| --- | --- | --- |
| [`add-sds-to-application`](skills/sds/add-sds-to-application/SKILL.md) | Integrate SDS recording or playback into an existing embedded application. | |
| [`create-sds-recording`](skills/sds/create-sds-recording/SKILL.md) | Capture, import, or generate a validated SDS recording. | <ul><li>Output: synchronized `*.sds` files and their descriptions</li></ul> |
| [`create-sds-yaml-files`](skills/sds/create-sds-yaml-files/SKILL.md) | Create and validate SDS metadata, data-tag, and configuration files. | <ul><li>Output: `*.sds.yml`, `*.sds-tag.yml`, or `*.sdsio.yml`</li></ul> |
| [`diagnose-sds-workflow`](skills/sds/diagnose-sds-workflow/SKILL.md) | Diagnose SDS integration, transport, data, synchronization, and viewer problems. | |
| [`inspect-sds-recording`](skills/sds/inspect-sds-recording/SKILL.md) | Interpret and correlate recorded SDS streams, tags, and classes. | |
| [`use-sds-utilities`](skills/sds/use-sds-utilities/SKILL.md) | Run SDSIO Server, SDS-Check, or SDS-Convert safely. | |

### Bring-up

| Skill | Purpose | Artifacts |
| --- | --- | --- |
| [`board-debug-knowledge`](skills/bring-up/board-debug-knowledge/SKILL.md) | Build an evidenced record of a named board's debug and trace routing alternatives without narrowing device-level Pack support. | |
| [`check-pyocd-availability`](skills/bring-up/check-pyocd-availability/SKILL.md) | Check whether pyOCD is on PATH or, in VS Code, locate the CMSIS Debugger bundle. | |
| [`pyocd-detect-debug-topology`](skills/bring-up/pyocd-detect-debug-topology/SKILL.md) | Capture supplementary pyOCD debug and CoreSight topology observations without inferring undocumented hardware facts. | |
| [`debug-access-knowledge`](skills/bring-up/debug-access-knowledge/SKILL.md) | Build a documented, reviewable record of an SoC's reusable CMSIS debug access topology. | <ul><li>Output: `.agent-artifacts/{pdsc-stem}.debug-access-knowledge.md`: verified processor, DP/AP, protocol, and dormant-state facts</li></ul> |
| [`debug-knowledge`](skills/bring-up/debug-knowledge/SKILL.md) | Build a documented, reviewable record of device debug behavior after access topology is known. | <ul><li>Input: `.agent-artifacts/{pdsc-stem}.debug-access-knowledge.md`</li><li>Output: `.agent-artifacts/{pdsc-stem}.debug-knowledge.md`: verified reset, unlock, boot, flash, and low-power facts</li></ul> |
| [`resolve-official-device-documentation`](skills/bring-up/resolve-official-device-documentation/SKILL.md) | Recover a traceable official vendor source for an unavailable device document. | |
| [`trace-knowledge`](skills/bring-up/trace-knowledge/SKILL.md) | Build a documented, reviewable record of an SoC's CoreSight trace topology and operating requirements. | <ul><li>Input: `.agent-artifacts/{pdsc-stem}.debug-access-knowledge.md` when trace evidence needs reusable access facts</li><li>Output: `.agent-artifacts/{pdsc-stem}.trace-knowledge.md`: verified trace paths, constraints, and readiness state</li></ul> |

### Debug

| Skill | Purpose | Artifacts |
| --- | --- | --- |
| [`prepare-cbuild-run-change`](skills/debug/prepare-cbuild-run-change/SKILL.md) | Scope and prepare a target-local debug or trace change in an existing `cbuild-run` file. | |
| [`manage-debug-variables`](skills/debug/manage-debug-variables/SKILL.md) | Design documented runtime choices for PDSC `debugvars` or `cbuild-run` `debug-vars`. | |
| [`validate-cbuild-run-yaml`](skills/debug/validate-cbuild-run-yaml/SKILL.md) | Validate YAML syntax and common debug-runtime structure in a `cbuild-run` file. | |
| [`apply-confirmed-cbuild-run-proposal`](skills/debug/apply-confirmed-cbuild-run-proposal/SKILL.md) | Create and validate one conversation-scoped sibling `cbuild-run` candidate without modifying the original. | <ul><li>Output: sibling `{base}.proposed-{conversation-id}.cbuild-run.yml`, reused for later confirmed edits in that conversation</li></ul> |
| [`generate-debug-description`](skills/debug/generate-debug-description/SKILL.md) | Propose verified non-sequence debug runtime definitions and apply confirmed changes only through destination-specific sibling candidates. | <ul><li>Input: `.agent-artifacts/{pdsc-stem}.debug-access-knowledge.md`</li></ul> |
| [`generate-debug-sequences`](skills/debug/generate-debug-sequences/SKILL.md) | Propose evidence-backed device-specific non-trace sequences and apply confirmed changes only through destination-specific sibling candidates. | <ul><li>Input: `.agent-artifacts/{pdsc-stem}.debug-access-knowledge.md`</li><li>Input: `.agent-artifacts/{pdsc-stem}.debug-knowledge.md`</li><li>Output: `.agent-artifacts/{destination-stem}.debug-sequences.md`: private proposal record containing rendered XML or YAML, variables, evidence, and validation status</li></ul> |
| [`generate-trace-sequences`](skills/debug/generate-trace-sequences/SKILL.md) | Propose modular, evidence-backed CoreSight trace sequences and apply confirmed changes only through destination-specific sibling candidates. | <ul><li>Input: `.agent-artifacts/{pdsc-stem}.trace-knowledge.md`</li><li>Input: `.agent-artifacts/{pdsc-stem}.debug-access-knowledge.md` when required by the trace record</li><li>Output: `.agent-artifacts/{destination-stem}.trace-sequences.md`: private proposal record containing rendered XML or YAML, variables, evidence, and validation status</li></ul> |

### Ethos-U

| Skill | Purpose | Artifacts |
| --- | --- | --- |
| [`evaluate-ethos-u-variants`](skills/ethos-u/evaluate-ethos-u-variants/SKILL.md) | Compare Vela memory requirements and estimated performance for a quantized model across Ethos-U configurations. | <ul><li>Input: pre-trained quantized `.tflite` or `.tosa` model</li><li>Output: `.agent-artifacts/ethos-u-evaluation/&lt;model&gt;-&lt;timestamp&gt;/comparison.md` and `comparison.csv`</li></ul> |

### DevOps

| Skill | Purpose | Artifacts |
| --- | --- | --- |
| [`audit-cmsis-repository-release`](skills/devops/audit-cmsis-repository-release/SKILL.md) | Perform a read-only publication audit of a CMSIS solution repository. | <ul><li>Output: release status, blockers, warnings, and validation evidence</li></ul> |
| [`create-csolution-github-action`](skills/devops/create-csolution-github-action/SKILL.md) | Create build or optional FVP-test GitHub Actions for selected targets of the loaded CMSIS solution. | <ul><li>Output: `.github/workflows/build-&lt;solution-name&gt;.yml` or `test-&lt;solution-name&gt;.yml`</li></ul> |

### Pack

| Skill | Purpose | Artifacts |
| --- | --- | --- |
| [`prepare-pdsc-sequence-change`](skills/pack/prepare-pdsc-sequence-change/SKILL.md) | Scope and prepare a debug or trace PDSC sequence change for domain assembly. | |
| [`validate-pdsc-sequence-xml`](skills/pack/validate-pdsc-sequence-xml/SKILL.md) | Validate shared PDSC sequence XML and C-like block formatting. | |
| [`apply-confirmed-pdsc-proposal`](skills/pack/apply-confirmed-pdsc-proposal/SKILL.md) | Create and validate conversation-scoped sibling PDSC candidates without modifying the originals. | <ul><li>Output: sibling `{stem}.proposed-{conversation-id}.pdsc` and optional `.dbgconf` candidate, each reused for later confirmed edits in that conversation</li></ul> |

## CMSIS foundation

The collection builds on these components and tools:

- [CMSIS 6](https://github.com/ARM-software/CMSIS_6) provides the common processor, driver, and RTOS interfaces used by MCU software, including CMSIS-Core, CMSIS-Driver, and CMSIS-RTOS2.
- [Open-CMSIS-Pack](https://github.com/Open-CMSIS-Pack) provides the software-pack and project specifications used to describe devices, boards, components, projects, build configurations, and execution settings.
- [CMSIS-Toolbox](https://github.com/Open-CMSIS-Pack/cmsis-toolbox) provides the command-line tools for CMSIS solution projects and software packs.
- [CMSIS Solution](https://github.com/Open-CMSIS-Pack/vscode-cmsis-solution) provides project creation, configuration, build, run, and debug workflows in Visual Studio Code.
- [CMSIS Debugger](https://github.com/Open-CMSIS-Pack/vscode-cmsis-debugger) provides Visual Studio Code debugging for Arm Cortex-M targets and supported debug adapters.

Individual skills use the subset required for their task and list the exact tools, extensions, packs, hardware, and reference material in their prerequisites.

### Zephyr

[Zephyr](https://github.com/zephyrproject-rtos/zephyr) is supported where a task uses CMSIS interfaces, CMSIS-Pack content, CMSIS tooling, or a compatible debug and trace workflow. Zephyr-native dependencies such as `west`, CMake, Kconfig, devicetree, and the Zephyr SDK are explicit prerequisites when a skill uses them. General Zephyr workflows unrelated to CMSIS are outside this collection.

## Scope

Each skill performs one small, composable step with an observable result. Complex workflows combine several skills, with the verified output of one skill serving as input to another.

For example, a trace enablement workflow for a new device can consist of separate skills that:

1. Create or identify a test project with a working debug connection.
2. Configure the trace connection in the project metadata.
3. Verify that trace data can be collected.
4. Integrate the verified trace configuration into a Device Family Pack (DFP).

This separation makes failures easier to diagnose and enables subsequent skills to reuse verified outputs.

Higher-level CMSIS project and solution authoring workflows should invoke [configure-cmsis-gitignore](skills/project/configure-cmsis-gitignore/SKILL.md) after creating a solution or introducing or changing disposable output paths during conversion, target integration, or layer integration. Pass the selected solution and verified configuration or available build metadata; accept a no-op when existing rules suffice. Keep ignore validation distinct from project validation. Read-only discovery and environment checks do not configure repository policy.

## Top-level directory structure

```text
generic-mcu-skills/
|-- README.md
|-- templates/
|   `-- SKILL_TEMPLATE.md
`-- skills/
```

## Catalog

Skills are grouped by their primary purpose:

| Directory | Purpose |
| --- | --- |
| `skills/project/` | Create, inspect, convert, or manage MCU projects. |
| `skills/sds/` | Integrate SDS, create and inspect recordings, and operate SDS tooling. |
| `skills/bring-up/` | Establish basic device and board operation, including an initial debug connection. |
| `skills/debug/` | Configure and verify debug, trace, and runtime analysis. |
| `skills/ethos-u/` | Evaluate quantized ML models across Arm Ethos-U configurations. |
| `skills/pack/` | Create or update reusable device and software pack content. |
| `skills/devops/` | Create build, test, release, and CI/CD automation. |

Each skill lives in `skills/<category>/<skill-name>/` and contains a `SKILL.md`. Optional resource directories hold only the files needed to execute the skill:

```text
skill-name/
|-- SKILL.md
|-- scripts/       # Deterministic helpers, when needed
|-- references/    # Specifications or detailed guidance, when needed
`-- assets/        # Templates or files copied into generated output, when needed
```

## Using a skill

Choose the smallest skill that matches the task and give the agent the inputs named in its prerequisites. Review its declared dependencies and guardrails before execution, then use the validation procedure in the skill to check the result. Agent products discover and install skills differently; consult the documentation for the agent you use.

Generic skills share CMSIS-based procedures across device families. Device-, toolchain-, debugger-, and RTOS-specific choices come from the user, the input project, or the dependencies declared by the skill.

## Contributing a skill

1. Copy [`templates/SKILL_TEMPLATE.md`](templates/SKILL_TEMPLATE.md) to `skills/<category>/<skill-name>/SKILL.md`.
2. Use a lowercase, hyphen-separated skill name that describes one action.
3. State both what the skill does and when the agent activates it in the frontmatter `description`.
4. Treat the CMSIS foundation above as the catalog baseline. Declare every additional input and dependency, including the compiler, build system, debugger, RTOS, device family, vendor tool, or cloud service.
5. Define a strict workflow, blockers, expected output, and a repeatable validation method.
6. Add scripts, references, or assets only when they are necessary for the skill.
7. Generate `agents/openai.yaml` with the available skill tooling. Set `interface.display_name` to `CMSIS: <skill display name>` to namespace the skill in selection interfaces.
8. Test the skill with representative inputs, including more than one MCU family, toolchain, or execution environment when portability is claimed.

See the repository [CONTRIBUTING.md](../CONTRIBUTING.md) for the contribution process. The structure and template follow the design discussed in [issue #2](https://github.com/Open-CMSIS-Pack/cmsis-skills/issues/2).

## Example projects

The [Arm Examples](https://github.com/Arm-Examples) organization contains embedded example projects that provide realistic inputs and validation targets for skills. These projects are not skills: an example can intentionally demonstrate a specific device, toolchain, RTOS, or technology. Such project-specific details remain test data or explicit skill dependencies rather than catalog-wide requirements.
