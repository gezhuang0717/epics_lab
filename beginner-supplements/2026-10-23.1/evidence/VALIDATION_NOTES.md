# Supplement validation notes

The first static validator encountered macOS AppleDouble `._*.html` metadata on the external filesystem and tried to decode it as HTML. No authored page was damaged. The validator now skips AppleDouble sidecars without removing them.

The first offline model run passed its 12 bounded model checks, but its manifest included AppleDouble metadata. The example runner now excludes those nonportable sidecars. The original `offline-20261023` folder is preserved; `offline-20261023-r2` is the current source-bound run and directory linked by the manuals. These are offline model results only.
