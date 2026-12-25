# Code Walkthrough Index

This is an index of project-specific explanations, not a substitute for them. Technical depth belongs in `TECHNICAL_WALKTHROUGH.md`; intuitive learning belongs in `BEGINNER_EXPLANATIONS.md`; cross-language lessons in `MULTI_LANGUAGE_COMPARISONS.md`.

| Topic / symbol | Source path | Covered revision | Technical | Analogy | Cross-language | Verification |
|---|---|---|---|---|---|---|
| `capture_single_screenshot` (Verified) | `src/ss_auto/capture.py` | `22a4e9e` (working tree) | Explained in chat + debugger trace | Pending specialist checkpoint | Pending specialist checkpoint | Verified via `uv run ss-auto` -> `screenshots\2026-12-23_19-54-28.png` |
| `build_unique_filepath` & `run_timed_capture` (Proposed) | `src/ss_auto/capture.py` | `22a4e9e` (working tree) | Explained in chat + debugger trace | Pending specialist checkpoint | Pending specialist checkpoint | Proposed — awaiting user verification |

## Rules
- Record real file/function references and Git revision or diff baseline.
- Explain modified code once; edit outdated entries rather than append duplicates.
- Distinguish features that have only been proposed from code that exists.
- Line numbers are helpful but should be refreshed when the file changes.
