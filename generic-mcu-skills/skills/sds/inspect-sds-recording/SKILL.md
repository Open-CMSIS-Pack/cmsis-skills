---
name: inspect-sds-recording
description: Interpret, inspect, and correlate one or more SDS recordings using their metadata, data tags, classes, and timeslots. Use when explaining recorded values, structured algorithm output, synchronized streams, or normal versus anomalous blocks.
---

# Inspect an SDS Recording

## Target & Objective

- **Role:** SDS data analyst
- **Objective:** Produce an evidence-based interpretation of recorded blocks without changing the recording.

Search the CMSIS Developer Assistant knowledge for `SDS data file format`, `SDS metadata`, and the relevant stream type, then read matching units with `knowledge_get`. Prefer the VS Code CMSIS SDS extension for interactive multi-stream inspection.

## Workflow

1. Inventory the recording set and companion files:
   - `<stream-name>.<label>[.p].sds` data;
   - `<stream-name>.sds.yml` layout;
   - optional stream-specific or sensor-fusion `*.sds-tag.yml` tags;
   - optional `*.sdsio.yml` grouping, class scope, and viewer selection.
2. Do not interpret content values without compatible metadata. Without it, report only raw record facts: timeslot, block size, offsets, truncation, and file length.
3. Read each record as an 8-byte little-endian header followed by exactly the declared block size. Treat a complete zero-size block as a valid empty result, not an error.
4. Decode value records in metadata order with no implicit padding. Apply offset and scale, append units, and map integer classes to labels. Show `?` for an unmapped class index while preserving the numeric value.
5. For an optional data-block `header`, decode it once, then calculate repeated content count as `(block size - header size) / content record size`. Reject a negative remainder or non-integral count as incompatible data.
6. Interpret repeated value records correctly:
   - with `sample-frequency`, they form a temporal sequence within the block;
   - without it, they are a result collection sharing the block timeslot.
7. Decode audio and image content only with the documented format, dimensions, channel count, bit depth, stride, and sample frequency. A metadata `header` cannot be combined with audio or image content.
8. Correlate streams by equal timeslots and the shared tick-frequency domain. Do not require every stream to have a block at every cursor position; distinguish "no block at cursor" from "no overlapping timeslots."
9. Apply data tags by their start and optional end timeslot. Respect global class mappings and `one-of` replacement versus `multiple` selection behavior.
10. Use `sds-check` or `sds-convert` through `use-sds-utilities` when a structural or tabular representation is needed. Preserve source files.

## Expected Output

Report:

- recording label, stream names, metadata and tag files used;
- tick and sample frequencies and the interpreted time span;
- block counts and sizes, including valid empty blocks;
- decoded values or structured records with class labels and units;
- cross-stream matches, gaps, and tag intervals;
- errors, warnings, and normal conditions separately;
- any conclusion limited by missing or conflicting metadata.

## Guardrails

- Never infer structure from apparent byte patterns when metadata is missing.
- Do not silently reconcile class conflicts, tick-frequency mismatches, stale hidden-value names, or truncated records.
- Do not modify viewer configuration, tags, metadata, or recordings during inspection unless separately requested.

## Validation Resources

- [Theory of Operation](https://arm-software.github.io/SDS-Framework/main/theory.html)
- [SDS YAML Files](https://arm-software.github.io/SDS-Framework/main/yaml.html)
