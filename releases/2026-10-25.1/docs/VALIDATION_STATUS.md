# Validation status

This is a working release for synthetic training. All 41 cases have a baseline model, local IOC reads/common fault checks and native desktop sample-display evidence. These shared checks do not establish every proposed device-specific scenario. Physical backends, exact wiring/BOM, fresh-user timing, other-computer installation and Linux/Pi/Windows support remain unverified.

The actual machine-readable status and source/device/PV/test/manual coverage are `../evidence/RELEASE_STATUS.json` and `../evidence/SOURCE_DEVICE_PV_TEST_MANUAL.csv`. The standalone dependency versions are Python 3.12.14, caproto 1.2.0, NumPy 2.2.6, PySide6 Essentials/shiboken6 6.8.3 on macOS. The latest regression receipt contains 41 passing tests, including 18 offline adapter tests.

| Evidence | Receipt | Scope |
|---|---|---|
| Model/contracts/adapters | `../evidence/model-tests.txt` | 41 executed regressions; all-case baseline and selected specific behavior |
| IOC/client | `../evidence/integration-20261023-005329/receipt.json` | 923 PVs, 41 cases, normal/stale/malformed/disconnect/reconnect; selected get/put/monitor/limits/stop/late/restart, wire units/limits and save/reopen |
| Native desktop | `../evidence/desktop-20261023-002019/receipt.json` | B1 operation, disconnect recovery, save/stop/reopen without replay, all-case panel sample display |
| Website/static content | `STATIC_VALIDATION.json` and `../evidence/BROWSER_VALIDATION.json` | Local links/search/PVs, EN/ZH commands, source-path privacy, actual browser PV search and same-lesson language switch; eight manual URLs return HTTP 200 |
| PDF | `../evidence/pdf-en-review/reserved/EN_VISUAL_REVIEW.json` and `../evidence/pdf-zh-review/final/ZH_VISUAL_REVIEW.json` | Final-file-hash review; all-page contact sheets plus selected standalone pages, with exact limits in each receipt |
| Word | `../evidence/DOCX_VISUAL_REVIEW.json` and `DOCX_RENDER_MANIFEST.json` beside it | EN 133 and ZH 147 pages, all-page contacts plus 18 standalone pages; minor readable table wraps recorded |
| Portable archive | `../dist/PACKAGE_RECEIPT.json` and `../evidence/portable-*/receipt.json` | ZIP CRC/file hashes and extracted local doctor/config/IOC/record/report; verified owner runtime reused, independent install untested |

Preserve the earlier failed attempts. Initial case-38 integration timing, transient cold startup and sequential I/O timeouts prompted fixture/read-path and journaling corrections. Earlier PDF clipping, stale contents pagination and CJK renderer failures remain in their dated review folders; corrected bytes have separate hash-bound receipts. The renderer font canary and project-only temporary/configuration paths are documented under `../evidence/tools/`.

The offline website uses local assets. Browser behavior was checked over localhost HTTP; direct file URLs were blocked by the automated browser policy and were not bypassed. Mobile layout has not received a separate browser acceptance record. The documentation site sends no device commands. No connected hardware, external publication, Git push, existing-laboratory application modification or automatic device service was performed.

The portable ZIP includes selected compact receipts. Referenced raw run bundles, screenshots, rendered QA images, renderer tools and historical failed attempts remain in the owner's project. Absolute owner runtime paths are reduced to reference basenames in packaged review metadata; reviewed document hashes remain unchanged. The archive's own hash and extracted-package check are external delivery receipts produced after packaging.
