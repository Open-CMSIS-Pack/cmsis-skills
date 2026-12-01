---
name: add-sds-to-application
description: Integrate the Arm Synchronous Data Stream (SDS) Framework into an existing embedded application for recording or playback. Use when selecting an SDSIO transport, adding SDS components and streams, or organizing SDS control and algorithm execution in a CMSIS project.
---

# Add SDS to an Application

## Target & Objective

- **Role:** Embedded application integrator
- **Objective:** Add buildable SDS stream recording or playback to an existing application without changing its algorithm or hardware behavior unnecessarily.

## Prerequisites

- An existing application with identified input and output data blocks.
- A CMSIS solution or equivalent build description that can consume components from the `ARM::SDS` pack.
- The intended target and one feasible SDSIO transport: USB, network, RTT, serial, file system, VSI, or a custom interface.

For current SDS facts, use the installed CMSIS Developer Assistant knowledge first: search for `SDS Framework application integration`, `SDSIO <transport>`, and `SDS template application`, then read relevant hits with `knowledge_get`. Units may be marked draft because they are generated from the SDS manual; disclose that status. Use the published [SDS documentation](https://arm-software.github.io/SDS-Framework/main/index.html) when the knowledge index does not cover the required release.

## Workflow

1. Inspect the project, its RTOS model, data producers and consumers, block sizes and rates, board interfaces, existing pack components, and solution layers. Do not select a transport merely because an example uses it.
2. Identify the streams and direction of each one:
   - open recorded outputs with `sdsModeWrite`;
   - open playback inputs with `sdsModeRead`;
   - use one stable stream name per logical stream.
3. Select an SDSIO component or packaged SDSIO layer that the target and board layer can support. Prefer RTT when a connected debugger provides RTT and no board communication interface is available. Treat file-system playback as an adaptation, because the template implementation supports recording natively.
4. Add the `ARM::SDS` pack requirement, SDS components or layer, and only the middleware and drivers required by the chosen transport. Preserve the project's existing compiler, RTOS, target, and board-layer choices.
5. Integrate stream buffers, `sdsInit`, `sdsOpen`, `sdsRead` or `sdsWrite`, and `sdsClose`. Size each circular buffer from measured throughput; start with at least `(2 * maximum block size) + 2 KiB` and not less than 4 KiB.
6. Put application-level SDS control functions in a separate RTOS thread, normally `sdsControlThread`. This thread should initialize SDS, manage start/stop and record/playback state, open and close streams, and exchange control information. Keep the algorithm in its own thread and let the SDS transfer thread service the selected interface. This separation is recommended because it produces a clearer application structure and keeps control traffic out of time-critical algorithm code.
7. Keep SDSIO communication at a higher priority than threads producing or consuming stream data unless measurements justify another choice. Avoid blocking the control thread with algorithm processing.
8. Assign one timeslot to all blocks produced by the same application operation. An RTOS tick is normally suitable; make its frequency explicit later in metadata when it is not 1000 Hz.
9. Create the corresponding metadata and SDSIO configuration with `create-sds-yaml-files`. Do not embed binary layout knowledge only in C source.
10. Build and run through the active CMSIS Developer Assistant session when available. Delegate general environment activation, build, target, or live-debug work to `cmsis-help` and its knowledge procedures rather than reproducing them here.

## Expected Output

Report the changed project files, selected components or layer, stream names and directions, buffer sizes, thread ownership and priorities, build and recording validation, and remaining hardware or configuration prerequisites.

## Validation

- The project builds with the intended target, compiler, RTOS, and transport.
- Every opened stream is closed on stop and error paths.
- A short recording completes without truncated records or buffer errors and passes `sds-check`.
- Playback consumes the expected input streams and records outputs as `*.p.sds` when applicable.
- Blocks from one algorithm iteration carry the same timeslot across streams.

## Guardrails

- Do not copy a pack-version-specific path into the project. Copy required templates or scripts locally and keep project references portable.
- Do not invent board interfaces, driver instances, component variants, stream layouts, or measured bandwidth.
- Do not redesign the algorithm, create YAML beyond the established layout, or add a new board layer unless the user requests that separate work.
- Stop when no selected transport is supported, stream block boundaries are unknown, or the application has no safe execution context for SDS control.

## Validation Resources

- [Theory of Operation](https://arm-software.github.io/SDS-Framework/main/theory.html)
- [SDSIO Interface](https://arm-software.github.io/SDS-Framework/main/sdsio.html)
- [SDS Template Application](https://arm-software.github.io/SDS-Framework/main/template.html)
