---
name: create-sds-recording
description: Create a valid SDS recording by capturing target streams, importing supported data, or generating synthetic data. Use when test, playback, regression, or algorithm-development input must be represented as one or more synchronized *.sds files.
---

# Create an SDS Recording

## Target & Objective

- **Role:** Test-data and recording engineer
- **Objective:** Produce a validated, reproducible set of SDS data files and the descriptions needed to use them.

Use the CMSIS Developer Assistant knowledge first: search for `SDS recording playback`, `SDS data file format`, and the selected transport or converter, then read relevant units with `knowledge_get`. Use the current [SDS manual](https://arm-software.github.io/SDS-Framework/main/index.html) for details absent from the index.

## Choose the Source

1. **Target capture:** Use an SDS-enabled application and SDSIO Server or the file-system interface.
2. **Supported import:** Use `sds-convert` only when its documented mode supports the source format and direction.
3. **Synthetic data:** Generate each binary SDS file locally from an explicit stream layout. Use synthetic input for repeatable boundary cases, timing patterns, empty results, and algorithm regression tests.

Do not imply that arbitrary plain CSV import is supported. If no documented import mode fits, generate the SDS records directly or ask for a supported source representation.

## Workflow

1. Define the recording set: stream names, value/audio/image layout, label, tick frequency, block cadence, number of blocks, and which streams share an application operation.
2. Create or verify one `<stream-name>.sds.yml` metadata file per distinct stream layout before generating non-trivial data. Use `create-sds-yaml-files` for this step.
3. For target capture, configure `*.sdsio.yml`, start the matching transport, run the application, and explicitly start and stop recording. Preserve existing recordings; SDS uses sequential labels and may retain a prior file as `.bak`.
4. For synthetic data, write every record in little-endian order as:
   - unsigned 32-bit timeslot;
   - unsigned 32-bit block size;
   - exactly `block size` bytes matching the metadata, without implicit padding.
5. A zero-size block is valid and represents an operation that produced no content. Include it deliberately when the test requires alignment without output; do not treat it as end-of-file.
6. For value streams, distinguish temporal samples from result collections. `sample-frequency` means repeated records are time samples within the block; without it, repeated records share the block timeslot. Account for any fixed `header` once per block.
7. Use the same timeslot for blocks from different streams that belong to the same operation. Wrap timeslots as unsigned 32-bit values and keep the chosen tick frequency consistent across correlated streams and tags.
8. Name files `<stream-name>.<label>.sds`. Reserve `<stream-name>.<label>.p.sds` for outputs recorded during playback.
9. Add data tags only when requested; do not encode labels into binary stream content unless they are actual recorded values.

## Expected Output

Provide the recording files and companion descriptions, then report the source method, filenames, metadata, tick frequency, block count, size, time span, validation command, and any intentional edge cases.

## Validation

- Run `sds-check` on every generated or captured file.
- Confirm that each file size equals the sum of all 8-byte record headers and declared block sizes.
- Decode representative first, middle, empty, and last blocks using the metadata.
- Confirm monotonic ordering where the use case requires it and matching timeslots across correlated streams.
- When creating regression input, perform one playback and verify that the expected `*.p.sds` output is produced.

## Guardrails

- Never infer a binary value layout from filenames or file size alone.
- Do not overwrite recordings or choose a new label silently.
- Keep generator scripts and their inputs in the project when reproducibility is required; do not reference a fixed SDS pack installation path.
- Do not claim captured data is physically meaningful when it is synthetic.

## Validation Resources

- [SDS Data Files](https://arm-software.github.io/SDS-Framework/main/theory.html#sds-data-files)
- [SDS YAML Files](https://arm-software.github.io/SDS-Framework/main/yaml.html)
- [SDS Utilities](https://arm-software.github.io/SDS-Framework/main/utilities.html)
