---
name: use-sds-utilities
description: Select and run SDSIO Server, SDS-Check, or SDS-Convert for an SDS recording. Use for host-side recording and playback, validation, conversion, or CI automation; do not use the deprecated SDS-View when the VS Code CMSIS SDS extension is available.
---

# Use SDS Utilities

## Target & Objective

- **Role:** SDS host-tool operator
- **Objective:** Run the smallest suitable SDS utility with version-correct options while preserving source data.

Search the CMSIS Developer Assistant knowledge for the exact utility and operation, such as `SDS utilities sds-check` or `SDS convert csv`, and read matching units with `knowledge_get`. Confirm commands against the installed tool's `--help` because options vary by release.

## Tool Selection

- **SDSIO Server:** Record or play streams over USB, socket, or serial and expose the monitor interface.
- **SDS-Check:** Check record structure, file-size consistency, timeslots, and data rates.
- **SDS-Convert:** Convert supported SDS value, audio, or image streams to documented output formats; use Qeexo V2 CSV only in its supported directions.
- **Viewing:** Use the VS Code CMSIS SDS extension. SDS-View is deprecated and must not be introduced into new workflows.

## Setup Rules

1. In VS Code, use the utility actions provided by the VS Code CMSIS SDS extension; do not add a separate tools configuration merely to obtain them.
2. In GitHub Actions, declare `arm:tools/arm/sds-toolbox` in `vcpkg-configuration.json` and use `ARM-software/cmsis-actions/vcpkg@v1` so subsequent steps receive the environment.
3. If Python sources are explicitly required, copy the needed scripts and requirements into a project-local tools directory. Never generate an absolute path containing a particular installed SDS pack version; that pack may move or be absent in CI.
4. Do not install, upgrade, or download tools without user authorization.

## Workflow

1. Inspect the input filenames, companion metadata, SDSIO configuration, requested output, and whether the operation may overwrite anything.
2. For command-line operation, run `<tool> --version` and `<tool> --help`; record the executable and version when reproducibility matters. For an extension action, record the extension version and selected action instead.
3. For SDSIO Server, select the interface from the configuration unless the user intentionally requests a command-line override. Keep the monitor port consistent with the VS Code CMSIS SDS extension. Use `--exit-after-playback`, `--no-progress-info`, and `--log` for unattended CI where supported.
4. For SDS-Check, use the intended tick rate. Its default is 1000 Hz and it does not read stream metadata.
5. For conversion, require compatible metadata and an explicit output path. Respect frequency semantics:
   - CSV uses `tick-frequency` for block time and `sample-frequency` for temporal records;
   - WAV and video require `sample-frequency`;
   - Qeexo V2 CSV currently assumes millisecond timeslots.
6. Run non-destructively. Preserve the input and do not reuse an existing output path without authorization.
7. Capture exit status and relevant diagnostics. Validate generated SDS with SDS-Check and generated media or CSV with a format-appropriate readback or structural check.

## Expected Output

Report the selected tool, version, complete command, inputs, outputs, exit status, validation result, and any frequency or format assumption. If the requested conversion is unsupported, state the unsupported direction rather than approximating it.

## Guardrails

- Do not guess utility syntax from an older manual when the installed command can report it.
- Do not treat a valid zero-size block as corruption.
- Do not start a persistent server, occupy a port, or modify a live target unless the request authorizes recording or playback.
- Route target build, load, run, or live-debug work through `cmsis-help`; this skill covers host-side SDS utilities.

## Validation Resources

- [SDS Utilities](https://arm-software.github.io/SDS-Framework/main/utilities.html)
- [SDS YAML Files](https://arm-software.github.io/SDS-Framework/main/yaml.html)
