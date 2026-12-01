---
name: create-sds-yaml-files
description: Create or update SDS metadata, data-tag, and SDSIO configuration YAML files from known stream layouts and workflow requirements. Use when SDS binary data, interfaces, playback, classes, labels, or viewer visibility must be described and schema-validated.
---

# Create SDS YAML Files

## Target & Objective

- **Role:** SDS format and configuration author
- **Objective:** Create the smallest correct YAML files that describe known data and requested behavior, validated against the current SDS schemas.

Search the CMSIS Developer Assistant knowledge for `SDS YAML metadata`, `SDSIO configuration`, or `SDS data tags`, then read matching units with `knowledge_get`. Use the current [SDS YAML Files](https://arm-software.github.io/SDS-Framework/main/yaml.html) chapter and schemas from the matching SDS release as authoritative.

## Select the File

- `<stream-name>.sds.yml`: pure binary stream description: frequency, classes, optional block header, and value, audio, or image content.
- `[<stream-name>.]<label>[.p].sds-tag.yml`: annotations for one stream or sensor-fusion annotations for several streams.
- `*.sdsio.yml`: interface, work directory, streams, playback steps, flags, and viewer visibility. User interaction state belongs here, not in stream metadata.

## Workflow

1. Establish facts from source declarations, producer code, file-format requirements, hardware configuration, or an existing validated recording. Require exact field order, C types, dimensions, frequencies, and stream names; do not guess them.
2. Preserve existing YAML style and unrelated fields when updating a file.
3. For metadata:
   - describe multi-byte data as little-endian and values in stored order with no implicit padding;
   - use only supported C data types;
   - set `tick-frequency` when timeslots are not 1000 Hz;
   - set `sample-frequency` only when repeated records are temporal samples;
   - use `header` only for fixed block-level values followed by value records, never with audio or image content;
   - define classes as integer-to-label maps and reference them only from integer fields.
4. Treat class names as global within one SDSIO configuration scope. Definitions with the same class name must have identical mappings and selection behavior. Omit `selection` for the default `one-of`; use `multiple` only when several labels may be active.
5. For data tags:
   - allow an empty file created by the viewer;
   - require `timeslot` for every tag and use `end-timeslot` only as an exclusive interval end;
   - without an end, a `one-of` class remains active until replaced, while an unclassified or `multiple` tag applies to that block only;
   - use a scalar for `one-of` and a scalar or non-empty list for `multiple`;
   - omit the stream name from the filename only for sensor-fusion tags.
6. For SDSIO configuration:
   - configure only the selected transport and documented options;
   - keep paths relative to the configuration file when portability matters;
   - define playback labels and stream mappings consistently with actual filenames;
   - streams and values display by default; store exceptions as `display: hide` and `hide-values`.
7. Use exact filenames and suffixes so the VS Code CMSIS SDS extension and utilities associate files correctly.

## Expected Output

Provide the requested YAML files and report the source facts used, created or changed paths, schema result, cross-file checks, and unresolved information. Do not present inferred layout details as facts.

## Validation

1. Validate every file against the matching schema: `sds.schema.json`, `sds-tag.schema.json`, or `sdsio.schema.json`. Prefer validation supplied by the VS Code CMSIS SDS extension; otherwise use the schemas from the same SDS release.
2. Cross-check metadata record sizes against representative SDS block sizes and any C `sizeof` expectations.
3. Check that class references resolve, tag labels exist in their class, interval ends exceed starts, and correlated streams share a tick-frequency domain.
4. For SDSIO configuration, confirm referenced files and work directories resolve and playback steps name existing input recordings.

## Guardrails

- Do not alter a schema to make invalid YAML pass.
- Do not place viewer state in `<stream-name>.sds.yml`.
- Do not add `header` to audio or image metadata.
- Do not encode absolute pack-version paths. Copy required scripts or templates locally when a project needs them.

## Validation Resources

- [SDS YAML Files](https://arm-software.github.io/SDS-Framework/main/yaml.html)
- [SDS schemas](https://github.com/ARM-software/SDS-Framework/tree/main/schema)
