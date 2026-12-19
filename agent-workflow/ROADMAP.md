# SS-Auto Development Roadmap & Section Checkpoints

This document tracks the phased development plan from `README.md` broken down into small, learning-first section checkpoints. Each section produces one verifiable outcome before moving to the next.

## Phase Overview

| Phase | Deliverable | Target Modules | Verification | Status |
|---|---|---|---|---|
| **0** | Activate shared agent instructions; inspect setup & `.gitignore` | `AGENTS.md`, `.cursor/`, `agent-workflow/`, `.gitignore` | Review active rules, environment, and Git status | Completed (uncommitted) |
| **1** | Save one image, then timed capture | `src/ss_auto/capture.py`, `src/ss_auto/__init__.py` | Run `uv run ss-auto` on Windows and inspect saved PNG | **In Progress (Section 1.1 Proposed)** |
| **2** | Validated settings and time/count/byte limits | `src/ss_auto/config.py`, `src/ss_auto/limits.py`, `src/ss_auto/storage.py` | Unit tests with `uv run pytest` using fake clock and mock backend | Planned |
| **3** | Typer CLI and error handling | `src/ss_auto/cli.py`, `src/ss_auto/__init__.py` | `uv run ss-auto --help` and bounded CLI capture | Planned |
| **4** | Tkinter GUI and worker lifecycle | `src/ss_auto/gui.py`, worker queue/thread coordination | Start/stop/pause/resume GUI smoke tests | Planned |
| **5** | Monitor/region selection, Pillow encoding, and JSON preferences | `src/ss_auto/capture.py`, `src/ss_auto/storage.py`, `src/ss_auto/config.py` | Multi-monitor, PNG/JPEG/WebP, and filesystem tests | Planned |
| **6** | Standalone Windows executable | `scripts/gui_entry.py`, `scripts/build.ps1` | Build with PyInstaller and test `dist/SS-Auto.exe` | Planned |
| **7** | Automated build and tagged GitHub releases | `.github/workflows/` | CI lint/test/build and authorized release artifact | Planned |
| **8** | Optional advanced features (duplicate detection, OpenCV scene changes, FFmpeg, OCR, local vision AI, NAS) | Feature modules | Separate feature checkpoints | Planned |

---

## Phase 1 Breakdown: Core Screen Capture with MSS

- **Section 1.1 — Single Screenshot Capture inside the Package (`src/ss_auto/capture.py` & `src/ss_auto/__init__.py`)**
  - **Goal:** Move from the root prototype (`main.py`) to a clean, reusable `capture_single_screenshot()` function inside `src/ss_auto/capture.py` wired into the `ss-auto` entry point (`src/ss_auto/__init__.py`), capturing a single timestamped PNG from primary monitor `1` and exiting cleanly.
  - **Verification:** Run `uv run ss-auto` and confirm one new PNG is created in `screenshots/` and the command exits immediately.
  - **Limitation to address next:** Captures only a single frame and does not yet support a bounded timed loop or collision-safe unique filenames when multiple captures happen within the same second.
- **Section 1.2 — Collision-Safe Timestamped Filenames**
  - **Goal:** Ensure generated filenames never overwrite existing user files even if two captures occur within the same second.
  - **Verification:** Call capture twice within the same second (or with a fixed timestamp) and verify distinct files are saved.
- **Section 1.3 — Bounded Timed Capture Loop using Monotonic Time**
  - **Goal:** Capture multiple screenshots at a configurable interval with a bounded count using `time.monotonic()` rather than an unbounded `while True:` loop.
  - **Verification:** Run a 3-frame bounded capture via `uv run ss-auto` and verify timing and clean termination.
