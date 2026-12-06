# Documentation sources and exports

This directory holds the English and Chinese handbook sources, individual lesson sources, the editable connection concept drawing and generated export records. The generator reads the portable catalogue at `epics_lab/data/cases.json`. Original notebooks remain outside the release.

From the release directory, run `python tools/build_docs.py` to generate Markdown and the offline website. Run `python tools/build_docs.py --formats md,html,tex,docx,pdf` when Pandoc and XeLaTeX are available. Binary export generation must be followed by rendered-page review before those files are described as visually accepted.

The handbook covers eight manual families. The 41 lesson pages retain source case IDs; L001 combines cases 1 and 6 for the introductory simulator journey. Connection concepts and source pin observations are drafts until the exact physical equipment is identified and checked.

Website files use local assets and can be opened through `site/index.html`. The site does not send device commands. `docs/BUILD_MANIFEST.json` records generator inputs, outputs, hashes and export command results; it does not establish physical or fresh-user acceptance.
