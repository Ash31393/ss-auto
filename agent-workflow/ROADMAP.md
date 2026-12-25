# SS-Auto Development Roadmap & Section Checkpoints

This document tracks the phased development plan from `README.md` broken down into small, learning-first section checkpoints. Each section produces one verifiable outcome before moving to the next.

## Phase Overview

| Phase | Deliverable | Target Modules | Verification | Status |
|---|---|---|---|---|
| **0** | Activate shared agent instructions; inspect setup & `.gitignore` | `AGENTS.md`, `.cursor/`, `agent-workflow/`, `.gitignore` | Review active rules, environment, and Git status | Completed (uncommitted) |
| **1** | Save one image, then timed capture | `src/ss_auto/capture.py`, `src/ss_auto/__init__.py` | Run `uv run ss-auto` on Windows and inspect saved PNG | **In Progress (Section 1.1 Verified; Section 1.2 Proposed)** |
| **2** | Validated settings and time/count/byte limits | `src/ss_auto/config.py`, `src/ss_auto/limits.py`, `src/ss_auto/storage.py` | Unit tests with `uv run pytest` using fake clock and mock backend | Planned |
| **3** | Typer CLI and error handling | `src/ss_auto/cli.py`, `src/ss_auto/__init__.py` | `uv run ss-auto --help` and bounded CLI capture | Planned |
| **4** | Tkinter GUI and worker lifecycle | `src/ss_auto/gui.py`, worker queue/thread coordination | Start/stop/pause/resume GUI smoke tests | Planned |
| **5** | Monitor/region selection, Pillow encoding, and JSON preferences | `src/ss_auto/capture.py`, `src/ss_auto/storage.py`, `src/ss_auto/config.py` | Multi-monitor, PNG/JPEG/WebP, and filesystem tests | Planned |
| **6** | Standalone Windows executable | `scripts/gui_entry.py`, `scripts/build.ps1` | Build with PyInstaller and test `dist/SS-Auto.exe` | Planned |
| **7** | Automated build and tagged GitHub releases | `.github/workflows/` | CI lint/test/build and authorized release artifact | Planned |
| **8** | Optional advanced features (duplicate detection, OpenCV scene changes, FFmpeg, OCR, local vision AI, NAS) | Feature modules | Separate feature checkpoints | Planned |

---

## Phase 1 Breakdown: Core Screen Capture with MSS

- **Section 1.1 — Single Screenshot Capture inside the Package (`src/ss_auto/capture.py` & `src/ss_auto/__init__.py`) [COMPLETED & VERIFIED]**
  - **Goal:** Move from the root prototype (`main.py`) to a clean, reusable `capture_single_screenshot()` function inside `src/ss_auto/capture.py` wired into the `ss-auto` entry point (`src/ss_auto/__init__.py`), capturing a single timestamped PNG from primary monitor `1` and exiting cleanly.
  - **Verification:** Ran `uv run ss-auto` -> `Saved: screenshots\2026-12-23_19-54-28.png` and verified the captured image in the IDE.
  - **Limitation to address next:**
    1. `mss.mss()` is deprecated in `mss 10.2.0` in favor of `mss.MSS()`.
    2. If two captures happen within the same second (`%Y-%m-%d_%H-%M-%S`), `sct.shot()` overwrites the existing file (violating the requirement to never overwrite user files).
    3. It only takes one screenshot instead of a bounded timed capture session.
- **Section 1.2 — Bounded Timed Capture Loop, `mss.MSS()`, & Collision-Safe Filenames [PROPOSED]**
  - **Goal:** Upgrade `mss.mss()` to `mss.MSS()` (clearing the deprecation warning), add collision-safe filename generation (`build_unique_filepath`) so existing files are never overwritten, and add `run_timed_capture()` using `time.monotonic()` to take a bounded number of screenshots (`max_count=3`) at a set interval (`interval_seconds=2.0`).
  - **Verification:** Run `uv run ss-auto` and observe 3 timestamped screenshots saved 2 seconds apart, then a clean exit.
