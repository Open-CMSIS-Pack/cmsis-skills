---
name: diagnose-sds-workflow
description: Diagnose SDS application integration, recording, playback, utility, YAML, synchronization, and viewer problems. Use when SDS files are missing, invalid, truncated, mismatched, uncorrelated, mislabeled, or unavailable through the configured transport; report the cause before changing files or firmware.
---

# Diagnose an SDS Workflow

## Target & Objective

- **Role:** SDS troubleshooting engineer
- **Objective:** Identify the failing layer with evidence and propose the smallest relevant next step without applying a fix unless requested.

Search the CMSIS Developer Assistant knowledge using the exact error text first, then SDS terms such as `SDSIO recording`, `SDS data file`, or the selected transport. Read matching units with `knowledge_get`. SDS entries generated from the manual may be draft; say so. Use `cmsis-help` for session health, general builds, target execution, faults, hangs, and live inspection rather than duplicating those procedures.

## Workflow

1. **Reproduce and scope:** Capture the requested operation, target or CI context, tool and extension versions, complete error, affected files, and last known working state. Do not mutate inputs during diagnosis.
2. **Configuration and schemas:** Validate `*.sds.yml`, `*.sds-tag.yml`, and `*.sdsio.yml` with matching-release schemas. Check filenames, relative paths, workdir, stream names, playback labels, interface options, class definitions, and stale `hide-values`.
3. **File integrity:** Run SDS-Check and independently verify record boundaries where needed. Classify missing files, invalid schema, truncated record headers or content, and block sizes incompatible with metadata as errors. A complete zero-size block is valid.
4. **Timing and correlation:** Compare tick frequencies and timeslot ranges across streams and tags. Classify mismatched tick frequency, no overlapping or matching timeslots, tags outside the recording, and inconsistent class definitions as warnings unless they prevent the requested operation. "No block at cursor" is normal when streams are sparse.
5. **Transport and server:** Confirm target and server select the same transport and options, the SDSIO Server is running, and the monitor port is available and matches the extension. A port already in use must cause a clear startup failure or selection of a different coordinated port; do not kill an unknown process.
6. **Application integration:** Check SDS initialization, stream directions and names, buffer sizes, timeslot assignment, control state, close paths, and thread priorities. Prefer a separate `sdsControlThread`; verify SDSIO communication is not starved by the algorithm thread.
7. **Playback:** Confirm requested source labels exist, input streams open in read mode, output streams use write mode, and recorded playback outputs use `.p.sds`.
8. **Viewer and classes:** Treat an empty tag file, an unmapped class value shown as `?`, a valid zero-size block, and absence of a block at a cursor as normal. Report class conflicts, unsupported structured layout, or metadata/data disagreement with evidence.

## Severity Model

- **Error:** The requested operation cannot be performed or data cannot be decoded safely: missing required file, invalid schema, truncated record, impossible block layout, failed transport startup.
- **Warning:** Data remains accessible but correlation or presentation may be misleading: frequency mismatch, no overlap, tags outside range, class conflict, stale hidden value.
- **Normal:** Valid state that may look empty: sparse cursor, zero-size block, empty tag file, unmapped class index.

## Expected Output

Report:

- symptom and reproducible operation;
- failing layer and evidence;
- severity and why it has that classification;
- commands or read-only checks performed and their results;
- most likely root cause, clearly separated from alternatives;
- smallest corrective action, ownership, and validation to run after a fix.

If evidence is insufficient, state the exact missing artifact or observation. Do not claim resolution merely because a likely cause was found.

## Guardrails

- Diagnose first; do not edit YAML, firmware, CI, recordings, or schemas unless the user requests a fix.
- Do not add temporary printf, UART logging, or LED signaling when the CMSIS Developer Assistant can inspect the live target.
- Do not reinterpret valid empty states as corruption or silently downgrade structural errors.
- Stop before deleting files, terminating processes, changing ports used by another service, or overwriting recordings.

## Validation Resources

- [SDS Utilities](https://arm-software.github.io/SDS-Framework/main/utilities.html)
- [SDS YAML Files](https://arm-software.github.io/SDS-Framework/main/yaml.html)
- [SDSIO Interface](https://arm-software.github.io/SDS-Framework/main/sdsio.html)
