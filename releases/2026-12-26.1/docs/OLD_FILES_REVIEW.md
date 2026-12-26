# Problems found in the older EPICS files

Source: `epics_bk` commit 460bf1a, file `epics-servers-main.zip` (dated 10 December 2025).
Both faults were reproduced by loading the original database files, unchanged, into an isolated EPICS 7.0.10 IOC on 24 December 2026. **The files in use at the lab may differ. Check there before relying on this.**

`old-igisol-fixes/run_test.sh` repeats the comparison of old and repaired files; `result.txt` is its last output. The repaired files have not run at the lab.

## 1. Trap bender can be switched while its high voltage is on

`wago_trap/trapbend.db`, record `Trap:InhibitBendChange`, should block switching when any of three supplies is above 50 V. It reads `Trap:QPR:VMon` and `Trap:QPS:VMon`. `trap.substitutions` now creates `Trap:QPR+`, `Trap:QPR-`, `Trap:QPS+` and `Trap:QPS-` instead, so both links lead nowhere (unless another IOC still serves the old names).

| Test | Block active? | Relay moved? |
|---|---|---|
| All four supplies at 5000 V, names as in the repository | **no** (value 0, severity INVALID) | **yes** |
| Only the third supply, `Line`, at 5000 V | **no** | **yes** |
| All four at 5000 V, with records named QPR and QPS | yes | no |

A `calc` record with a broken link does not calculate at all, so the lockout ignores `Line` as well.

Repair: `old-igisol-fixes/repaired/` reads all four new names and also blocks when a supply cannot be read.

## 2. A gauge that is off looks like a perfect vacuum

`wago_vertical/local_templates/calcPressure.template` calculates `10^(1.667*A-11.33)`. `wago_frontend/local_templates/valve_interlock.template` then only asks whether the pressure is below the limit.

| Gauge signal | Pressure shown | Interlock side 1 of `Vacuum:VT20:ILK` |
|---|---|---|
| 0 V (gauge off, or broken wire) | 4.7e-12 mbar | **Ok** |
| 8.6 V (air) | 1014 mbar | too high |

Repair: `old-igisol-fixes/repaired/` treats signals outside the gauge's valid voltage as INVALID, and tests the severity as well as the value. Other gauges in these files use custom functions (`PFPE`, `PFPI`) from a patched EPICS Base that is not in the repository, so they were not tested. The interlock template is the same for them.

## Also worth knowing

- The startup scripts need `global_wago_templates`, the `hprf` driver and the patched EPICS Base. None of them is in `epics_bk`.
- Several pressure records set `HSV` twice. The second line was probably meant to be `HHSV`.
- `epics_lab/releases/2026-10-25.1/integration/SOURCE_REVIEW_EN.md` lists 14 further points.

## 3. Two outputs on one relay contact

Found on 25 December 2026 by `./lab import`: in `wago_cooler/cooler.substitutions` both `RFQ:BendToTrapRelaySet` (line 21) and `Cooler:PlatformISEG:Power` (line 33) write `Cooler_platform_DO`, offset 0. If both are in use, switching one also switches the other. Not tested; read from the file only. More shared terminals are listed in the report that `./lab import` writes; several of them are the same signal served under two names.
