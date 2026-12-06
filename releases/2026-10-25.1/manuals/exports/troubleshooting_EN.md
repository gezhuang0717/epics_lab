# Troubleshooting and recovery

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

## Troubleshoot one failure at a time

| Symptom | Next action and expected recovery |
| --- | --- |
| No window | Run the exact interpreter command above and retain Terminal error text; confirm current folder and imports |
| Address already in use | Close the laboratory instance you started; one owner is allowed on 6074/6075. Do not kill an unidentified process |
| Disconnected or stale source | Preserve the failure text, STOP all, check the connection and restart the owned simulation; re-enable explicitly |
| Run refuses to start | Read the initial-state condition, output permission, profile and quality; thermal projects need a fresh ambient start |
| Request differs from readback | Check ACK, units, current limit, ramp rate and elapsed phase time; a supply in CC can correctly read below the voltage request |
| A phase times out | Save the failed/partial record, inspect its command acknowledgement and source samples, then stop and retry from documented initial conditions |
| Save fails | Check mounted PSSD, writable directory and free space; retain the error and retry to a new directory |
| Report does not open | Use the displayed saved directory in Finder and open `project-report.html`; the raw scalar report is `report.html`. Do not assume a missing report was saved |
| Chinese glyphs missing in an export | Use the project's font configuration and bundled renderer; preserve the failed render and review the new file's final pages |

Do not clear an injected fault and assume that old requests should replay. The recovery path leaves outputs disabled until explicit enable. Do not replace a failure with an unqualified PASS because a later independent run succeeded.

## Source freshness, ownership and restart

Inspect mode, connection, quality, source timestamp and output enable together. A connected transport may still contain an old sample. After STOP, restart, a fault or a device-family switch, enable explicitly; no automatic output replay is expected. Keep the exact error and save a partial run before recovery. For kit case 38, acquisition intentionally stops and its last sample becomes STALE: use its documented explicit acquisition restart. For case 9-1, a short pulse can be missed visually under scheduling load; its individual manual describes a three-second manual variation without changing the default recipe. Read each case's own expected quality and timeout before interpreting a retained value as a failure. An unexpected IOC sampling pause longer than 3 s latches STOP and stale/disconnected status: Reset or stop/start the owned simulation, then explicitly Enable outputs before another run.

## Recording and export failures

Keep an unsuccessful save distinct from a complete bundle. Do not edit existing run folders or replace original acquisition files with a derived CSV. Check free space, permissions and the displayed path, then save to a new folder. If a PDF or Word edition has missing glyphs, broken tables or clipped commands, retain its editable Markdown/TeX and rebuild with the configured fonts; generation alone is not visual acceptance.

## Source and update record

Manual ID: `troubleshooting`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/content/HANDBOOK_EN.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `tools/manual_content.py`
