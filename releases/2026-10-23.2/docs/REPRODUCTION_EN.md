# Reproduction and continuation guide

Run from the release directory. `../../runtime/py312/bin/python -B` is the verified owner interpreter. A friend uses an installed Python 3.12 environment with `requirements.lock`; no owner's Downloads path is required by the simulator.

1. Run `python -m epics_lab doctor` and `python -m epics_lab validate-config examples/sim.json`.
2. Run `python -m unittest discover -s tests -v`. These are model, bundle, lifecycle and offline adapter checks.
3. Close existing training instances. Run `python tools/validate_integration.py` for an owned local IOC/client check. It saves a new dated evidence directory and shuts down its own IOC/repeater.
4. Run `python tools/validate_desktop.py` in a graphical macOS session. Its receipt is programmatic native Qt workflow evidence, not uncoached fresh-user evidence.
5. Use `python tools/build_docs.py --formats md,html,tex,docx,pdf` with Pandoc/XeLaTeX and the document authoring runtime. To rebuild one export language, add `--export-languages en` or `zh`. Both editable language sources remain generated. Inspect new rendered bytes before reusing a visual receipt.
6. Run `python tools/validate_docs.py`. This checks all-case coverage, links, language switching targets, privacy and output hashes; it cannot establish browser appearance.
7. Preserve final-file-hash visual records. The project-local DOCX renderer and Fontconfig recipe are under `evidence/tools/`; use a short CJK canary before a full render. All-page contact coverage and representative standalone inspection are explicitly different scopes.
8. Run `python tools/compile_release_status.py`, `python tools/package_release.py` and `python tools/validate_portable.py` in the owner package after the final evidence is ready. The extracted-package check reuses the verified runtime; a fresh dependency installation requires its own record.

For a local website preview, serve the release root: `python -m http.server 8768 --bind 127.0.0.1 --directory .`, then open `http://127.0.0.1:8768/site/index.html`. Serving only `site/` prevents the sibling manual download URLs from resolving. The site uses local assets and has no hardware write controls. Keep the 4 GiB storage reserve and preserve old evidence. The portable archive excludes environments, raw vendor sources and rendered QA images.

Continue with explicit gaps: exhaustive case-specific frame/timing/calibration scenarios, a fresh user's timed tasks, other-computer/platform installation, then a verified first board/input/low-energy output. B9 real protocol drivers and scanner/studio adapters follow exact model/capability contracts; offline model success does not commission those interfaces.
