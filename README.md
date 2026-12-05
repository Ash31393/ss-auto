# SS-Auto

A planned Windows desktop utility for user-controlled, automated screenshot capture. Capture media, tutorials, or visual references at configurable intervals and save them locally.

**Status:** initialized Python package; capture functionality and executable distribution are not implemented yet.

## Planned interface

```text
+------------------------------------------------+
| SS-Auto                         Capture: Idle  |
| Destination [Pictures/SS-Auto       ] [Browse] |
| Interval (seconds) [5]   Start delay [5]        |
| Monitor [Primary]        Format [PNG]           |
| Maximum time (min) [60]                         |
| Maximum storage (MB) [1024]                     |
| Maximum screenshots [1000]                     |
| [Start] [Pause] [Resume] [Stop] [Open folder]    |
| Captured: 0    Elapsed: 00:00    Storage: 0 MB   |
+------------------------------------------------+
```

Zero disables an individual limit. Capture stops when any enabled limit is reached. The storage limit applies to new images in the session, not existing files.

## Technology

| Tool | Purpose |
|---|---|
| Python / uv | Runtime and dependency management |
| MSS | Monitor and region capture |
| Pillow | PNG, JPEG, WebP encoding |
| Typer | CLI |
| Tkinter | Native GUI and folder dialog |
| threading / queue | Responsive GUI and worker communication |
| pathlib / JSON | Paths and persistent preferences |
| pytest / Ruff | Tests and lint |
| PyInstaller | Windows executable |
| GitHub Actions | Windows build and release automation |

## Proposed architecture

```mermaid
flowchart TD
    GUI[Desktop GUI] --> Config[Validated session configuration]
    CLI[CLI] --> Config
    Config --> Engine[Capture engine]
    Engine --> MSS[MSS screen capture]
    Engine --> Limits[Time and count limits]
    MSS --> Encode[Pillow image encoding]
    Encode --> Storage[Storage budget and file writer]
    Storage --> Folder[User-selected folder]
    Engine --> Status[Progress and stop reason]
    Status --> GUI
    Status --> CLI
```

Proposed package modules under `src/ss_auto/`: capture.py, config.py, limits.py, storage.py, gui.py, cli.py, and a shared entry point. Keep existing package conventions and the declared console entry point working.

## Capture session lifecycle

```mermaid
flowchart TD
    A[Explicit Start] --> B[Validate settings and destination]
    B --> C[Interruptible countdown]
    C --> D{Stop requested or time/count limit?}
    D -->|Yes| Z[Finish and report reason]
    D -->|No| E[Capture and encode image in memory]
    E --> F{Would image exceed byte budget?}
    F -->|Yes| Z
    F -->|No| G[Save with unique filename]
    G --> H[Update count and actual bytes]
    H --> I[Interruptible wait or pause]
    I --> D
```

## Requirements

- Browse or type an output folder; validate accessibility.
- Positive capture interval, optional start countdown, monitor selection and later custom region.
- Maximum duration, cumulative session bytes, and screenshot count; zero disables each limit. Default to bounded sessions. Use decimal MB (1,000,000 bytes), clearly label units.
- Use monotonic time and interruptible waits; no catch-up burst after pause or slow captures. Duration includes pauses, excludes countdown.
- Encode to memory before saving; do not write if the actual encoded size exceeds the remaining budget. Recheck cancellation and duration before committing the file.
- Unique timestamped filenames; never overwrite or automatically delete user files. Handle failed writes and insufficient disk space.
- PNG, JPEG and WebP; adjustable quality for lossy formats. Optional per-image limit after core limits work.
- Start, pause, resume, stop, open folder, live count, elapsed time, bytes and stop reason.
- Keep GUI updates on the main thread; worker owns its capture context. Prevent concurrent sessions and shut down safely.
- Explicit user initiation, visible capture state, local-only storage, no telemetry or covert background recording. Protected media may produce black frames.

## Development roadmap

| Phase | Deliverable | Verification |
|---|---|---|
| 0 | Activate shared agent instructions; inspect setup | Review active rules and Git status |
| 1 | Save one image, then timed capture | Run on Windows and inspect output |
| 2 | Validated settings and time/count/byte limits | Unit tests with fake clock and capture backend |
| 3 | Typer CLI and error handling | CLI help and bounded capture |
| 4 | Tkinter GUI and worker lifecycle | Start/stop/pause smoke tests |
| 5 | Monitor/region selection, encoding and preferences | Multi-monitor and filesystem tests |
| 6 | Standalone Windows executable | Test on Windows without Python |
| 7 | Automated build and tagged GitHub releases | CI tests and downloadable artifact |
| 8 | Optional duplicate detection, OpenCV scene changes, FFmpeg file extraction, OCR, local vision AI and NAS integration | Separate feature checkpoints |

## Source setup

```powershell
uv sync
uv run ss-auto
```

Currently the entry point only prints a greeting. Future CLI example (not implemented):

```powershell
uv run ss-auto capture --interval 5 --output "D:\Media\Screenshots" --max-minutes 60 --max-mb 1024 --max-count 1000
```

## Packaging and releases (planned)

Create scripts/build.ps1 and a dedicated GUI launcher that imports the installed package. On Windows, after implementation and testing:

```powershell
uv run pyinstaller --onefile --windowed --name SS-Auto scripts/gui_entry.py
```

Expected output: dist/SS-Auto.exe. Keep console CLI available separately. Test the frozen executable and document unsigned SmartScreen warnings. A Windows GitHub Actions workflow should run tests and lint, build and upload artifacts, and publish tagged releases only when authorized. Never commit generated binaries or screenshots.

```powershell
gh release create v0.1.0 ".\dist\SS-Auto.exe" --title "SS-Auto v0.1.0" --generate-notes
```

This is a future release command, not a published release. Download location once published: https://github.com/Ash31393/ss-auto/releases

## Agent workflow

The imported framework lives in [shared-agent-framework](shared-agent-framework/README.md). Its main instructions are in [cursor-agent-framework/AGENTS.md](shared-agent-framework/cursor-agent-framework/AGENTS.md) within the subtree. Activate root instructions and reconcile active Cursor rules before implementation; do not modify upstream files for project-specific changes. Follow learning-first section checkpoints: one small outcome, explanation, verification and user review before dependent work. Do not invent test results or commit/push without approval.

To update the framework later, follow the reusable prompt in its README; verify clean working tree, existing prefix and squash history first. For the standard squashed import:

```powershell
git subtree pull --prefix=shared-agent-framework https://github.com/Ash31393/Agent-template.git main --squash
```

Then reconcile active instructions, preserving project-specific requirements and learning history.
