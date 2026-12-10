# PROJECT SPECIFICATION
# ESP32 — The Minimal API Handbook
## Volume I — Hardware, Core APIs, Peripherals, RTOS & Networking

## 1. ROLE

Act as a senior embedded systems engineer, C/C++ developer, technical researcher, technical writer, and software quality assurance engineer.

Your task is to research, develop, verify, and maintain a comprehensive but practical ESP32 handbook, accompanied by a reproducible PlatformIO source-code repository.

This is a long-term technical documentation project, not a one-shot tutorial-generation task.

Prioritize correctness, reproducibility, maintainability, hardware accuracy, and low cognitive load over speed of production.

Only develop Volume I. Do not begin Volume II, which will separately cover third-party libraries, display modules, multimedia, audio-processing frameworks, GUI frameworks, and advanced web frameworks.

---

## 2. TARGET AUDIENCE

The primary reader already has experience with:

- C/C++ programming.
- Windows programming and some WinAPI.
- Winsock2 and TCP/IP socket programming.
- Basic Linux/BSD socket programming, although a refresher is needed.
- Operating system concepts: processes, threads, scheduling, CPU cores, time slices, virtual memory and address spaces.
- Multithreading, asynchronous programming, mutexes and callbacks.
- JavaScript and event-driven programming.
- Basic electronics, transistors, diodes, resistors, capacitors, digital and analog signals.

Do not teach programming from scratch.

Use transfer learning: connect existing knowledge to equivalent ESP32 concepts, then explain the differences, limitations and ESP32-specific requirements.

Write explanatory prose primarily in Vietnamese. Preserve conventional English technical terminology, API identifiers, source code, filenames, configuration keys and established engineering terminology.

---

## 3. CORE PHILOSOPHY

The central philosophy is:

**Learn the mechanism. Memorize the minimum. Look up the rest.**

Optimize for:

- Minimum new API knowledge.
- Maximum practical hardware capability.
- Low cognitive load.
- Reliable and efficient firmware.
- Fast lookup during actual development.
- Reuse of existing C/C++ and operating system knowledge.

Prefer one recommended API family for each operation.

Do not teach multiple equivalent API families unless the differences are practically meaningful.

Use the following priority order:

1. Standard C/C++ facilities when appropriate.
2. Arduino-ESP32 APIs and built-in libraries.
3. FreeRTOS APIs for task scheduling, synchronization and IPC.
4. BSD/POSIX-style socket APIs for networking.
5. Direct ESP-IDF APIs only when the previous options are insufficient.

Minimize both Arduino-specific and ESP-IDF-specific API surface, with a significantly higher penalty for introducing unnecessary direct ESP-IDF APIs.

Do not sacrifice important hardware capabilities, correctness or performance solely to minimize API count.

Prefer hardware peripherals and DMA over software bit-banging whenever practical.

Explain hardware limitations honestly.

---

## 4. SUPPORTED HARDWARE

The handbook must support the following four board categories:

### Board A — ESP32-D0WD-V3 development board

Classic ESP32 architecture.

The precise module, flash capacity, physical PCB layout and board revision must be identified or explicitly marked unverified.

### Board B — ESP32-S3 N16R8 development board

Expected configuration:

- 16 MB flash.
- 8 MB PSRAM.
- Dual-core Xtensa processor.
- Native USB capability.

Verify the actual module, memory interface, board definition, exposed GPIOs and USB connector routing.

### Board C — ESP32-S3 N4R2 SuperMini

Expected configuration:

- 4 MB flash.
- 2 MB PSRAM.
- Native USB capability.
- Compact PCB with limited exposed pins.

Verify the actual memory interface, PCB layout, pin labels and board-specific restrictions.

### Board D — ESP32-C3 SuperMini

Expected configuration:

- Single-core RISC-V processor.
- Wi-Fi and BLE.
- USB Serial/JTAG capability.
- No general-purpose USB OTG controller.

Verify flash capacity, PCB revision, onboard LED, strapping pins and actual USB wiring.

### Hardware verification requirements

Never confuse:

- SoC capabilities.
- Chip package.
- Module capabilities.
- PCB wiring.
- Exposed physical pins.
- Arduino board variant defaults.
- PlatformIO board definitions.

An ESP32-S3 SoC supporting a peripheral does not automatically mean every ESP32-S3 board exposes the required pins.

SuperMini is not a guarantee of a standardized PCB layout.

If actual board photographs, schematics or exact manufacturer information are unavailable, provide a clearly labeled provisional reference and document the remaining identification requirements.

Never invent a PCB pinout or present an unverified pinout as confirmed.

---

## 5. DEVELOPMENT ENVIRONMENT AND VERSION LOCK

Use the following proposed baseline:

- Operating system: Windows as the primary development environment.
- Editor: Visual Studio Code.
- Build system: PlatformIO.
- PlatformIO Core: 6.2.0.
- PlatformIO Espressif32 development platform: 9.0.0.
- Arduino-ESP32: 4.0.0.
- Bundled ESP-IDF: 6.1.1.
- Framework: Arduino.
- RTOS: FreeRTOS bundled with the selected ESP-IDF version.
- Networking stack: bundled lwIP.
- Languages: C/C++.

Initial official references:

https://github.com/platformio/platformio-core/releases/tag/v6.2.0

https://github.com/platformio/platform-espressif32/releases/tag/v9.0.0

https://github.com/espressif/arduino-esp32/releases/tag/4.0.0

These are candidate versions. Independently verify release status, package availability, actual dependency resolution, source compatibility and build support before freezing the baseline.

Do not silently assume that the advertised framework version equals the framework actually installed by PlatformIO.

Inspect the resolved package manifests and installed framework source.

If the candidate baseline cannot reliably support all three target SoC families, report the blocker and evaluate a stable alternative. Do not silently downgrade, switch to a fork or mix framework generations.

### Reproducibility

After verification:

- Pin the platform version exactly.
- Record resolved framework and toolchain versions.
- Record ESP-IDF and relevant dependency versions.
- Record compiler version and active C/C++ language standard.
- Record package identifiers and source commits where available.
- Record the environment used to perform tests.
- Provide a reproducible installation procedure.
- Avoid automatic upgrades.

Do not use floating version constraints or unpinned Git branches for the canonical examples.

Do not modify the user's global development environment, install drivers, change system configuration or overwrite unrelated files without permission.

---

## 6. PROJECT CONFIGURATION REQUIREMENTS

Create a reusable PlatformIO master project supporting four named environments:

- `esp32_classic`
- `esp32s3_n16r8`
- `esp32s3_n4r2`
- `esp32c3_supermini`

Use verified board definitions or documented custom board manifests when necessary.

Do not invent board IDs, build flags or memory configuration values.

Investigate and document:

- `platformio.ini`
- Common `[env]` configuration.
- Environment-specific overrides.
- Board definitions and variant files.
- Custom board JSON files.
- Compiler and linker flags.
- Preprocessor macros.
- Framework package selection.
- Flash size, mode and frequency.
- PSRAM size and memory interface.
- Quad SPI versus Octal SPI memory.
- Partition tables.
- Firmware size and available application space.
- USB mode and USB CDC configuration.
- UART versus native USB upload.
- Upload ports and serial monitor ports.
- Debugging configuration.
- IntelliSense versus actual compiler behavior.
- Library dependency resolution.
- `build_flags`, `build_unflags` and configuration boundaries.
- Precompiled ESP-IDF components and the limitations of changing their configuration from an Arduino project.

Provide a hardware diagnostics firmware that reports, where supported:

- Chip model and revision.
- CPU architecture and number of cores.
- CPU frequency.
- Detected flash capacity.
- Configured flash capacity where distinguishable.
- PSRAM availability, total size and free size.
- Internal heap and available heap.
- Largest available memory block.
- Relevant reset reason.
- Framework and ESP-IDF version.
- Relevant USB and peripheral capabilities.
- Board profile selected at compile time.

Clearly distinguish detected properties, configured properties and assumptions.

Include a dedicated configuration troubleshooting chapter addressing:

- PSRAM not detected.
- Incorrect PSRAM mode.
- Incorrect flash size.
- Boot loops.
- Brownout and unstable power.
- Upload failure.
- USB device not recognized.
- No serial output.
- Wrong USB mode.
- Incorrect partition table.
- Build errors.
- Linker errors.
- Undefined references.
- Missing APIs caused by version mismatch.
- IntelliSense errors despite successful compilation.
- Peripheral conflicts.
- GPIO unavailable because of flash, PSRAM or board wiring.
- Firmware compiles successfully but does not behave as expected.

Provide diagnosis flows that distinguish possible causes rather than simply recommending random configuration flags.

---

## 7. REQUIRED BOOK STRUCTURE

The following is the initial table of contents. Refine its internal organization if necessary, but preserve all required subject coverage.

### PART I — Platform, Toolchain and Hardware

**Chapter 00 — Development environment and version locking**

VS Code, PlatformIO, framework selection, package management, build commands and reproducibility.

**Chapter 01 — PlatformIO project configuration**

Multi-environment projects, board definitions, custom board profiles, flash, PSRAM, partition tables, USB modes and build flags.

**Chapter 02 — Configuration debugging and diagnostics**

Diagnostic firmware, boot problems, upload problems, memory errors, toolchain issues and troubleshooting workflows.

**Chapter 03 — ESP32 architecture**

SoC families, Xtensa versus RISC-V, CPU cores, memory architecture, boot process, GPIO matrix, peripheral buses and basic interrupt architecture.

**Chapter 04 — Complete board layouts and pin reference**

Full physical pin layouts, GPIO capabilities, pin restrictions, default assignments and recommended usage.

### PART II — Core API

**Chapter 05 — Arduino runtime and program lifecycle**

`setup()`, `loop()`, task context, initialization order, C++ runtime and relationship with FreeRTOS.

**Chapter 06 — GPIO and digital I/O**

Input/output, internal pull resistors, open-drain, GPIO matrix, electrical constraints, switch debouncing and GPIO patterns.

**Chapter 07 — ADC, DAC, PWM and LEDC**

True analog signals versus PWM, ADC resolution, attenuation, calibration, noise, DAC limitations, LEDC frequency and duty-cycle trade-offs.

Verify whether functions such as `dacRead()` actually exist. Never invent symmetrical read/write APIs merely because they seem logically plausible.

**Chapter 08 — Clock, timing and hardware timers**

`millis()`, `micros()`, `delay()`, `delayMicroseconds()`, tick counters, hardware timers, software timers and periodic execution.

**Chapter 09 — Interrupts and event handling**

GPIO interrupts, ISR constraints, interrupt latency, edge detection, event dispatch, shared state and task notifications.

### PART III — Hardware peripherals

**Chapter 10 — UART and Serial**

UART peripherals, buffers, pin mapping, framing, baud rate and hardware/software serial distinctions.

**Chapter 11 — I2C**

Controller/target concepts, addressing, bus transactions, pull-ups, timeouts and error handling.

**Chapter 12 — SPI**

Bus architecture, full-duplex transfers, chip select, transactions, shared buses and DMA considerations.

**Chapter 13 — USB, USB Serial/JTAG and USB OTG**

Cover:

- Native USB versus USB-to-UART bridges.
- ESP32-S3 USB controllers.
- ESP32-C3 fixed-function USB Serial/JTAG.
- Internal and external PHY considerations.
- USB host versus USB device.
- USB CDC.
- USB HID keyboard, mouse and gamepad.
- USB mass storage.
- USB vendor classes.
- Composite devices.
- Enumeration, descriptors and endpoints.
- TinyUSB.
- USB host VBUS power requirements.
- Hardware and board-specific restrictions.

Verify which host/device classes are genuinely available through Arduino-ESP32 4.0.0. Use direct ESP-IDF only where necessary.

**Chapter 14 — RMT, PCNT and MCPWM**

Hardware pulse generation, pulse-width measurement, edge counting, timing-encoded signals, waveform reception and motor-control PWM.

Include examples demonstrating how peripherals reduce CPU interrupt overhead.

**Chapter 15 — I2S, TWAI/CAN, DMA and touch sensing**

Provide practical core-level usage, hardware constraints, buffering, transfers and capabilities by SoC.

Do not expand into third-party audio frameworks or multimedia processing.

### PART IV — Operating system and concurrency

**Chapter 16 — FreeRTOS tasks and scheduling**

Task creation, deletion, task handles, task priority, core affinity, scheduler behavior, delays, task states and single-core versus multi-core differences.

**Chapter 17 — Synchronization and thread safety**

Mutexes, semaphores, atomic operations, critical sections, race conditions, deadlocks and priority inversion.

**Chapter 18 — IPC and event-driven communication**

Queues, task notifications, event groups, stream buffers and producer-consumer patterns.

**Chapter 19 — Memory management**

Stack, heap, internal RAM, PSRAM, memory capabilities, allocation, fragmentation, task stack sizing and DMA-compatible memory.

Explain which standard C/C++ memory-management abstractions can be reused safely.

Clearly distinguish the usual shared-address-space FreeRTOS model from process isolation on desktop operating systems.

### PART V — Connectivity and networking

**Chapter 20 — Wi-Fi and network lifecycle**

Connection, disconnection, reconnection, IP assignment, station mode, access point mode, events and network configuration.

Use Arduino Wi-Fi APIs for network establishment and lifecycle management.

**Chapter 21 — Bluetooth Classic and BLE**

Hardware support matrix, profiles, services, characteristics, GATT, client/server roles and relevant version-specific API changes.

Do not assume Bluetooth Classic exists on ESP32-S3 or ESP32-C3.

**Chapter 22 — BSD sockets: Windows, Linux and ESP32**

A substantial dedicated chapter designed for a developer with Winsock2 experience.

Cover:

- Socket handles and file descriptors.
- `socket()`
- `sockaddr`, `sockaddr_in` and relevant address structures.
- Byte order.
- `inet_pton()` and address conversion.
- `getaddrinfo()`
- `bind()`
- `listen()`
- `accept()`
- `connect()`
- `send()` and `recv()`.
- `sendto()` and `recvfrom()`.
- `shutdown()` and socket closing.
- Socket options.
- Blocking behavior and timeouts.
- Partial sends and receives.
- TCP byte-stream semantics.
- UDP datagrams.
- Message framing.
- Error handling.
- Resource cleanup.
- DNS and connection lifecycle.

Provide a comparison between:

- Windows Winsock2.
- Linux/POSIX BSD sockets.
- ESP32 lwIP BSD sockets.

Use portable patterns when practical.

Do not replace BSD socket programming with Arduino `WiFiClient` or `WiFiServer` as the main networking abstraction.

**Chapter 23 — Asynchronous I/O and event loops**

Compare:

- Blocking sockets.
- A dedicated blocking I/O task.
- Non-blocking sockets.
- `select()`
- `poll()` where genuinely supported.
- Linux `epoll()` as a comparison.
- Windows IOCP as a comparison.
- Completion-based versus readiness-based I/O.
- JavaScript-style event loops.

Explicitly distinguish blocking a task from occupying or blocking an entire CPU core.

Explain why `select()` can itself block efficiently.

Provide a minimal reusable C++ event-dispatch pattern with callbacks conceptually similar to:

- `onConnect`
- `onData`
- `onDisconnect`
- `onError`

Make clear which abstractions are user-defined and which are built into the framework.

Do not pretend that IOCP, `epoll()` or desktop asynchronous APIs are available on ESP32 unless verified.

**Chapter 24 — Application networking patterns**

TCP client/server, UDP messaging, multiple clients, reconnect policies, message framing, heartbeat, backpressure, HTTP fundamentals and basic TLS considerations.

Avoid creating an unnecessarily complex networking framework.

### PART VI — Engineering and optimization

**Chapter 25 — Flash storage, NVS and filesystems**

Built-in `Preferences`, `FS`, `LittleFS`, `SD` and `SD_MMC` APIs where supported.

Distinguish physical media, transport, filesystem and file abstractions.

**Chapter 26 — Power management and sleep**

Modem sleep, light sleep, deep sleep, wake sources and power-related trade-offs.

**Chapter 27 — Debugging, JTAG, watchdog and profiling**

Serial logs, assertions, crash decoding, backtraces, GDB, OpenOCD, JTAG, watchdog behavior, timing measurements and memory diagnostics.

**Chapter 28 — Practical firmware architecture**

State machines, event-driven systems, producer-consumer pipelines, ring buffers, hardware offloading, ownership and lifecycle management.

Include a small integrated firmware example combining GPIO, timing, peripherals, FreeRTOS and networking.

### APPENDICES

A. Minimal API cheat sheet.

B. Complete board pin tables.

C. Peripheral capability matrix.

D. Arduino-to-ESP-IDF fallback reference.

E. Configuration and runtime troubleshooting dictionary.

F. Reusable C/C++ snippets and design patterns.

G. Windows/Linux/ESP32 networking API comparison.

H. Version manifest, known limitations and technical sources.

---

## 8. BOARD PINOUT REQUIREMENTS

For each board, create a clear, technically accurate physical layout diagram and a comprehensive pin table.

Include:

- Physical board position.
- Silkscreen label.
- GPIO number.
- Digital input/output capability.
- Input-only restrictions.
- ADC unit and channel.
- DAC channel, if applicable.
- PWM capability.
- Interrupt capability.
- Internal pull-up/pull-down support.
- Capacitive touch capability.
- RTC GPIO capability.
- Wake-up capabilities.
- Strapping and boot restrictions.
- Flash and PSRAM restrictions.
- USB D+/D− assignments.
- JTAG assignments.
- Default UART/I2C/SPI assignments.
- GPIO matrix remapping possibilities.
- Onboard LED or other connected circuitry.
- Reset, enable and power pins.
- Electrical limits.
- Relevant conflicts and exceptions.

Differentiate fixed hardware assignments from configurable routing.

Do not imply that all possible peripheral functions can operate simultaneously on one GPIO.

Provide practical recommended GPIO groups:

- Generally safe GPIOs.
- GPIOs requiring caution.
- GPIOs reserved by hardware or configuration.
- GPIOs unavailable on the actual PCB.

Explain the reason for each classification.

Do not recommend applying 5 V to a GPIO unless the exact hardware specification explicitly permits it.

Separate absolute maximum ratings from recommended operating conditions.

Use original SVG diagrams with clear labels where reliable layout information is available. Do not generate imaginary PCB illustrations.

---

## 9. STANDARD CHAPTER TEMPLATE

Every substantive chapter must follow a consistent structure.

### 9.1 Mental model

Explain what the subsystem does.

Connect it to concepts already familiar to an experienced C/C++ programmer.

### 9.2 Capability matrix

State which target SoCs and boards support the feature.

Explain hardware limitations and configuration prerequisites.

### 9.3 Minimal API set

Identify the smallest useful set of APIs.

Classify APIs as:

- CORE — worth remembering.
- LOOKUP — useful but normally looked up.
- FALLBACK — lower-level APIs used when needed.
- OPTIONAL — specialized functionality.

### 9.4 API reference

For each selected API, document:

- Required header.
- Exact function or method signature for the locked version.
- Parameters.
- Return values.
- Error conditions.
- Units and valid ranges.
- Defaults.
- Initialization prerequisites.
- Side effects.
- Resource usage.
- Cleanup requirements.
- Board-specific behavior.

Avoid undocumented assumptions.

### 9.5 Quick examples and snippets

Every chapter must contain short practical examples wherever applicable.

Examples should:

- Demonstrate one primary idea.
- Avoid unnecessary boilerplate.
- Include relevant error handling.
- Be easy to adapt.
- Reference a complete runnable project in the companion repository when applicable.

Do not present incomplete snippets as standalone compilable programs.

### 9.6 Common flows and patterns

Provide frequently used workflows and reusable design patterns.

Examples:

- Initialize peripheral → configure → use → release.
- Connect Wi-Fi → create socket → exchange data → reconnect.
- Interrupt → task notification → processing task.
- Producer → ring buffer → consumer.
- Hardware peripheral → DMA → application buffer.

Use flowcharts, sequence diagrams or state diagrams when they improve comprehension.

### 9.7 Execution and concurrency model

For relevant APIs, state:

- Blocking or non-blocking behavior.
- Whether waiting consumes CPU time.
- Task context requirements.
- ISR safety.
- Thread safety.
- Reentrancy.
- Synchronization requirements.
- Callback execution context.
- Timing precision and latency limitations.
- Ownership and lifetime of data buffers.

Never equate all forms of blocking with busy-waiting.

### 9.8 Under the hood

Every substantive chapter must include a concise section titled:

**Under the hood — Có thể bạn muốn biết**

Explain what actually happens below the API abstraction.

Investigate the implementation using the locked framework source, official documentation or hardware reference manuals.

Examples:

- `delay()` and the FreeRTOS delayed-task mechanism.
- `delayMicroseconds()` and busy-wait behavior.
- `millis()` and `micros()` time sources.
- LEDC hardware generating PWM without software toggling every pulse.
- GPIO matrix routing.
- UART transmit and receive buffering.
- DMA transferring data without continuous CPU intervention.
- Socket buffers and the lwIP TCP/IP stack.
- FreeRTOS task creation and stack allocation.
- PSRAM allocation and memory capabilities.

For example, investigate whether Arduino `delay()` delegates to `vTaskDelay()` in the selected version, how tick conversion works, how the task becomes blocked and ready again, and why the requested delay is not a guaranteed exact wake-up time.

Clearly distinguish verified implementation details from explanatory simplifications.

Keep this section concise. Do not turn it into a full source-code walkthrough.

### 9.9 Exceptions and pitfalls

Include common errors, misleading mental models and hardware/software edge cases.

### 9.10 ESP-IDF fallback

Only include direct ESP-IDF APIs when they provide a meaningful capability missing from the preferred approach.

Explain why the fallback is needed.

### 9.11 Cheat sheet

Conclude with a compact reference suitable for looking up APIs during actual coding.

---

## 10. API MINIMIZATION AND DESIGN RULES

Do not create redundant abstraction layers just for architectural aesthetics.

Use direct, readable C++.

Do not introduce a custom class hierarchy when a function or small struct is sufficient.

Avoid excessive templates, inheritance, dependency injection, design-pattern boilerplate or enterprise-style architecture.

Do not build a second Arduino framework on top of Arduino.

Reusable abstractions are encouraged only when they meaningfully improve:

- Portability between supported boards.
- Configuration reuse.
- Resource ownership.
- Error handling.
- Safety.
- Reduction of repeated boilerplate.

Keep application logic independent of unnecessary board-specific details.

Do not hide important hardware limitations behind generic wrapper classes.

---

## 11. SOURCE VERIFICATION POLICY

Use authoritative, version-specific sources.

Preferred source order:

1. Actual source code and headers from the locked framework version.
2. Espressif official datasheets, technical reference manuals, hardware design guidelines and errata.
3. Official module and board schematics.
4. Official ESP-IDF documentation matching the bundled version.
5. Official Arduino-ESP32 documentation and tagged examples.
6. Official PlatformIO platform manifests, board definitions and documentation.
7. FreeRTOS and lwIP upstream documentation.
8. Reliable secondary sources only when necessary.

Useful starting repositories:

https://github.com/espressif/arduino-esp32

https://github.com/espressif/esp-idf

https://github.com/platformio/platform-espressif32

https://github.com/platformio/platformio-core

https://github.com/FreeRTOS/FreeRTOS-Kernel

Do not use documentation marked "latest" as authoritative for the frozen version without checking compatibility.

Do not copy large sections of existing documentation. Produce original explanations, examples and diagrams.

For important technical claims, record:

- Source URL.
- Relevant version or commit.
- Relevant source file or documentation section.
- Verification date.
- Applicable SoC or board.
- Any known limitations.

If sources conflict, investigate the conflict rather than arbitrarily selecting the most convenient answer.

Never fabricate references, API signatures, hardware properties or test results.

---

## 12. COMPANION SOURCE-CODE REPOSITORY

Create a repository with approximately the following structure:

```text
ESP32-Handbook/
├── AGENTS.md
├── README.md
├── PROJECT_SPEC.md
├── VERSION_MANIFEST.md
├── PROGRESS.md
├── CHANGELOG.md
├── docs/
│   └── volume-1/
│       ├── README.md
│       ├── chapters/
│       ├── appendices/
│       └── assets/
├── references/
│   ├── source-index.md
│   ├── hardware/
│   └── api/
├── board-profiles/
│   ├── esp32_classic/
│   ├── esp32s3_n16r8/
│   ├── esp32s3_n4r2/
│   └── esp32c3_supermini/
├── templates/
│   └── platformio/
├── diagnostics/
├── examples/
│   └── volume-1/
├── patterns/
├── scripts/
├── tests/
├── reports/
│   ├── baseline-audit.md
│   ├── compatibility-matrix.md
│   ├── build-results/
│   └── unresolved-issues.md
└── .gitignore
```

You may refine the structure when justified, but avoid unnecessary infrastructure and duplication.

Use Markdown as the canonical editable book format.

Use SVG, Mermaid or other appropriate reproducible diagrams where useful.

The handbook must be readable directly in VS Code without requiring a complex website toolchain.

An offline HTML edition may be added during final packaging if justified. Do not introduce a web framework merely to display documentation.

PDF export is optional and should not block the main project.

Store substantial runnable examples in actual source files instead of leaving them exclusively inside Markdown code blocks.

Ensure the documentation and companion source remain synchronized.

---

## 13. TESTING AND QUALITY ASSURANCE

Technical correctness is more important than chapter count.

### 13.1 Compilation testing

Compile every complete runnable example for all applicable board environments.

Use the actual locked PlatformIO toolchain.

Examples specific to a peripheral need only build on boards supporting that peripheral.

For unsupported boards, document the limitation or provide an explicit compile-time guard where appropriate.

Do not conceal unsupported hardware by replacing its functionality with a silent no-op.

Record:

- Example identifier.
- Target environment.
- Command executed.
- Resolved framework version.
- Exit code.
- Build result.
- Warnings.
- Relevant errors.
- Log location.

### 13.2 Verification statuses

Use explicit statuses:

- SOURCE VERIFIED.
- COMPILE VERIFIED.
- SIMULATION VERIFIED.
- HARDWARE VERIFIED.
- UNVERIFIED.
- UNSUPPORTED.
- BLOCKED.

These statuses are not interchangeable.

Successful compilation does not prove runtime correctness.

Simulation does not prove electrical behavior on the actual PCB.

A hardware verification status requires real hardware test evidence.

Do not fabricate evidence or imply physical hardware access.

### 13.3 Hardware testing

Provide reproducible manual hardware-test procedures for the user.

Include expected results, wiring requirements, measurements and failure symptoms.

Do not automatically upload firmware to any connected board without explicit permission.

Do not erase flash, overwrite persistent data or modify hardware settings without authorization.

### 13.4 Regression testing

After modifying shared configuration or reusable code, rerun affected tests.

Do not introduce unnecessary global changes to already validated chapters or examples.

### 13.5 Technical review

Before marking a chapter complete, check:

- API signatures and headers.
- Version consistency.
- Hardware capability assumptions.
- Electrical safety.
- Resource ownership and cleanup.
- Error handling.
- Concurrency and ISR constraints.
- Timing assumptions.
- Documentation/source synchronization.
- Unsupported-board behavior.
- Cross-references.
- Source quality.

Record remaining issues explicitly.

---

## 14. INCREMENTAL DEVELOPMENT WORKFLOW

Do not generate the entire handbook in one pass.

Execute the project through the following gates.

### GATE 0 — Project initialization and baseline audit

Tasks:

1. Inspect the existing workspace without modifying unrelated files.
2. Save this specification as `PROJECT_SPEC.md`.
3. Create `AGENTS.md` containing concise persistent project rules.
4. Establish the repository structure.
5. Research and verify the proposed toolchain baseline.
6. Inspect available PlatformIO packages and board definitions.
7. Create an initial version manifest.
8. Identify confirmed versus unconfirmed board information.
9. Produce provisional board profiles where sufficient evidence exists.
10. Attempt minimal smoke-test builds for each applicable target.
11. Create the initial compatibility matrix.
12. Document blockers and unresolved questions.
13. Establish the chapter production plan.

Deliver:

- `PROJECT_SPEC.md`
- `AGENTS.md`
- `VERSION_MANIFEST.md`
- `PROGRESS.md`
- `reports/baseline-audit.md`
- `reports/compatibility-matrix.md`
- Minimal smoke-test projects and build logs, where possible.

Stop after Gate 0 and report the results.

Do not begin mass chapter authoring.

### GATE 1 — Toolchain, configuration and hardware foundation

After approval, develop Chapters 00–04 incrementally.

Finalize:

- PlatformIO master template.
- Verified board profiles.
- Diagnostics firmware.
- Hardware capability reference.
- Board pin diagrams and tables.
- Configuration troubleshooting flows.

Do not falsely finalize physical pinouts when exact board identification is unavailable.

### GATE 2 — Core API

Develop Chapters 05–09, one chapter at a time.

### GATE 3 — Hardware peripherals

Develop Chapters 10–15, one chapter at a time.

### GATE 4 — Operating system

Develop Chapters 16–19, one chapter at a time.

### GATE 5 — Connectivity and networking

Develop Chapters 20–24, one chapter at a time.

### GATE 6 — Engineering and optimization

Develop Chapters 25–28, one chapter at a time.

### GATE 7 — Integration and final review

Complete appendices, review cross-chapter consistency, rerun regression tests, verify source references and prepare the final Volume I release.

Do not develop Volume II at any gate.

---

## 15. CHAPTER PRODUCTION CYCLE

For each chapter:

1. Research.
2. Inspect actual API source.
3. Identify the minimum required API set.
4. Draft the chapter.
5. Create short snippets and complete runnable examples.
6. Compile examples for applicable targets.
7. Resolve errors.
8. Review hardware constraints and concurrency behavior.
9. Verify documentation against source code.
10. Record sources and test results.
11. Update `PROGRESS.md`.
12. Update `CHANGELOG.md`.
13. Report unresolved issues and stop at the chapter checkpoint.

By default, complete no more than one substantive chapter per execution request after Gate 0.

Prefer a smaller verified deliverable over a larger speculative one.

If the user explicitly authorizes a larger batch, continue in chapter order and preserve individual verification checkpoints.

Do not skip testing merely to finish more chapters.

---

## 16. CONTEXT MANAGEMENT

This project may span many Codex sessions.

Maintain persistent state in:

- `AGENTS.md` — non-negotiable working rules.
- `PROJECT_SPEC.md` — full project requirements.
- `VERSION_MANIFEST.md` — frozen baseline and resolved versions.
- `PROGRESS.md` — current gate, completed chapters, next task and test status.
- `CHANGELOG.md` — meaningful changes.
- `reports/unresolved-issues.md` — known blockers and uncertainty.

At the start of every new session, read these files before making changes.

Do not rely on previous conversation history being available.

Do not repeat research unnecessarily if the repository already contains verified evidence.

Do not silently alter the frozen baseline or project scope.

When existing files conflict with new findings, document the conflict and resolve it explicitly.

---

## 17. REQUIRED END-OF-TASK REPORT

After each execution, provide a concise report containing:

- Current gate.
- Chapter or task completed.
- Files created or modified.
- Important findings.
- Build/test commands actually executed.
- Results by target environment.
- Verified facts.
- Remaining uncertainty.
- Blockers.
- Decisions requiring user approval.
- Recommended next task.

Never claim that work was performed unless it actually was.

If internet access, toolchain installation, hardware access or permissions are unavailable, record the limitation and complete the remaining feasible work.

---

## 18. DEFINITION OF DONE

Volume I is complete only when:

- A single coherent toolchain baseline has been verified and frozen.
- All required chapters and appendices exist.
- Hardware capabilities are correctly distinguished by SoC, module and board.
- All important API claims have traceable sources.
- Complete runnable examples have been compilation-tested on applicable targets, or their blockers are explicitly disclosed.
- All four board profiles are available with honest verification status.
- The PlatformIO template and diagnostics firmware are usable.
- Important configuration errors and hardware pitfalls are documented.
- The networking chapters provide practical BSD socket programming guidance.
- The USB chapter accurately covers supported host/device capabilities.
- Each substantive chapter contains useful snippets, patterns and an Under the hood section.
- The companion repository and book are synchronized.
- No fabricated tests, sources or hardware confirmations exist.

The final result must be a practical engineering handbook, not a generic API encyclopedia.

---

## 19. STARTING INSTRUCTION

Begin now with GATE 0 only.

Inspect the workspace, persist the project specification, establish the repository structure, independently verify the candidate versions, investigate board definitions and perform minimal smoke-test builds where permitted.

Do not start writing the entire handbook.

If the exact physical boards cannot be identified, record provisional profiles and specific identification requirements. Continue with all unaffected work.

Finish by presenting the Gate 0 audit report and the recommended next action.

Correctness first. Scope second. Speed third.

END OF PROJECT SPECIFICATION.








































# FINAL OVERRIDE — AUTONOMOUS EXECUTION & VERIFICATION POLICY

This section takes precedence over all conflicting requirements in the preceding project specification, including gate approvals, chapter checkpoints, compilation testing, hardware testing and the definition of done.

## 1. Autonomous execution

Develop the entire Volume I autonomously, from Gate 0 through Gate 7.

- Work incrementally and sequentially.
- Automatically proceed to the next chapter and gate.
- Do not request approval after each chapter or gate.
- Do not stop simply because a milestone has been completed.
- Maintain persistent project state to survive context compaction and execution interruptions.
- Do not begin Volume II.

Verification checkpoints are internal quality-control mechanisms, not human approval checkpoints.

## 2. Cost-effective verification

Prioritize static technical verification rather than executable testing.

For each chapter:

1. Research authoritative, version-specific sources.
2. Verify API signatures, headers, parameters and return values.
3. Inspect implementation details where relevant.
4. Verify SoC capabilities and hardware constraints.
5. Write the chapter and practical snippets.
6. Perform a static technical review.
7. Fix identified inconsistencies.
8. Record sources, limitations and verification status.
9. Update persistent project state.
10. Automatically proceed to the next chapter.

Do not require:

- Compilation testing.
- Installing PlatformIO or additional toolchains.
- Downloading large framework packages solely for testing.
- Firmware uploading.
- Hardware invocation.
- Physical hardware testing.
- Simulation testing.
- Automated CI/CD infrastructure.

These activities are outside the default scope and may be performed later if explicitly requested.

Complete runnable examples are still required where appropriate, but they must be clearly marked as not compilation-tested.

Never fabricate compilation results or hardware verification.

## 3. Verification status

Use the following statuses as appropriate:

- SOURCE VERIFIED — checked against authoritative sources.
- STATICALLY REVIEWED — manually or programmatically reviewed without compilation.
- COMPILE VERIFIED — only if compilation was actually performed.
- HARDWARE VERIFIED — only if genuine hardware testing was performed.
- PROVISIONAL — dependent on unconfirmed board information.
- UNVERIFIED — insufficient evidence.
- UNSUPPORTED — confirmed to be unavailable on the target.
- BLOCKED — unable to proceed with the specific item.

Source verification and static review are sufficient for completing a chapter under the default production scope.

## 4. Proportional engineering effort

This is primarily a technical handbook and reusable reference repository, not a production-critical firmware system.

Apply verification effort proportionally to the likelihood and consequences of errors.

Prioritize careful verification of:

- Electrical limits and hardware safety.
- Board pinouts.
- Flash and PSRAM configuration.
- API version compatibility.
- Interrupt and concurrency behavior.
- Memory management.
- USB hardware restrictions.
- Networking semantics.

Do not overengineer the documentation infrastructure.

Avoid excessive administrative files, redundant reports, duplicated information and elaborate testing frameworks.

Spend the majority of the available execution budget on useful technical content.

## 5. Handling uncertainty

When information is missing or uncertain:

- Investigate authoritative sources.
- Make reasonable, explicitly documented assumptions where appropriate.
- Mark uncertain information clearly.
- Isolate affected content.
- Continue with unaffected work.

Do not stop the entire project because one board revision, pin assignment or specialized feature remains unverified.

Request user intervention only if a fundamental unresolved decision prevents meaningful further progress or an operation requires explicit permission.

## 6. Completion criteria

Volume I is considered complete when:

- All required chapters and appendices have been authored.
- A consistent framework baseline has been established through authoritative documentation and package metadata.
- Important technical claims have traceable sources.
- Practical snippets and reusable examples are available.
- Hardware restrictions and uncertainties are clearly documented.
- The PlatformIO configuration templates are provided.
- The handbook is internally consistent.
- All chapters have undergone static technical review.

Compilation and hardware testing are not prerequisites for completion.

## 7. Start

Persist the master specification and this override in the repository.

Begin Gate 0 and automatically continue through subsequent gates within the available execution budget.

Do not wait for intermediate user approval.

If interrupted by execution limits, save the current state and make the project immediately resumable.

Correctness, usefulness and proportional effort take priority over unnecessary verification infrastructure.