# More experiments: change one thing, observe, save, stop

Begin with **case 15: potentiometer**. You will request a synthetic input, see its scaled value, save a report, and stop. No electronics or Python knowledge is needed. The desktop performs the experiment; this website gives the instructions.

## First do case 15

1. In Finder press **Command–Shift–G**, enter `/Volumes/PSSD/codex/epics/releases/2026-10-25.1`, and double-click **Start_Kit_Examples.command**. Keep its Terminal window open.
2. Select **case 15** and click **Start simulation**. Wait for connected, fresh **SIM** data.
3. Select its example and click **Load example**. Only the visible controls are filled. Click **Enable outputs** for this example, then **Apply example**. Compare each readback with the [case 15 practice page](../../site/practice_15_en.html), including its exact values and formula.
4. Click **Save selected lesson → Open saved result**. In `report.html`, find case 15's cards and **Recorded range**. The sequence finishes with STOP, so the final LED ACK is zero; **Scalar CSV** retains the earlier input plateaus and their LED values. Your new folder is `outputs/example-15-<timestamp>/`; the desktop shows the full path.
5. Click **STOP**, wait for acknowledgement/disabled outputs, then **Stop simulation**. Open the saved report again and confirm the saved values remain available.

The example's **PASS** is a software model check. Write down your actual values and result path before moving on. If you have never saved a result, [L001: LEDs and one button](../../site/first-steps_en.html) remains available.


## Case 15: the exact first check

Watch these values while the example runs. The table rounds numbers as the display does; the practice page retains exact automated tolerances. The sequence sends STOP itself at its last step, so save the recorded plateaus after it finishes.

| Step | Named request | Displayed observation (rounded) |
| --- | --- | --- |
| 1 | Potentiometer wiper code → `64` | ADC conversion code = `64` count; Normalized conversion ≈ `0.251`; Synthetic LED duty ≈ `25.1` % |
| 2 | Potentiometer wiper code → `192` | ADC conversion code = `192` count; Normalized conversion ≈ `0.7529`; Synthetic LED duty ≈ `75.29` % |
| 3 | Potentiometer wiper code → `128` | ADC conversion code = `128` count |
| 4 | STOP and disable outputs → `1` | Output permission ACK = `0`; STOP:ACK = `1` |

## Twelve kit experiments, in order

Complete one row at a time. Each practice page gives the exact named fields, requests, settling time, expected observations, equations, save route and cleanup. To send one custom value, change its named field and click the adjacent **Apply**. **Load example** alone sends nothing; **Apply example** sends the explicit sequence.

| Order | Practice page | What you will learn |
| --- | --- | --- |
| 1 | [Case 15 · Potentiometer](../../site/practice_15_en.html) | Turn a virtual potentiometer |
| 2 | [Case 12 · ADC conversion module](../../site/practice_12_en.html) | Convert two ADC codes |
| 3 | [Case 14 · PS2 joystick](../../site/practice_14_en.html) | Find the joystick centre and two directions |
| 4 | [Case 25 · DS18B20 temperature](../../site/practice_25_en.html) | Change probe temperature and inject a CRC failure |
| 5 | [Case 27 · DHT11 temperature/humidity](../../site/practice_27_en.html) | Change temperature while humidity follows time |
| 6 | [Case 2 · RGB LED](../../site/practice_2_en.html) | Mix red, blue and magenta |
| 7 | [Case 29 · I2C LCD1602](../../site/practice_29_en.html) | Write two LCD rows, then clear |
| 8 | [Case 24 · Ultrasonic range](../../site/practice_24_en.html) | Convert centimetres to distance and echo time |
| 9 | [Case 34 · UART RFID reader](../../site/practice_34_en.html) | Read the fixed valid frame and disable the reader |
| 10 | [Case 26 · Rotary encoder](../../site/practice_26_en.html) | Accumulate reverse steps, hold and reset |
| 11 | [Case 36 · Geared stepper motor](../../site/practice_36_en.html) | Command 64 steps, then return 64 steps |
| 12 | [Case 40 · Two HT16K33 16x8 matrix backpacks](../../site/practice_40_en.html) | Acknowledge a generated matrix pattern and clear |

## Nine laboratory process goals

Open **Start_Lab_Controls.command** from the same release. This is a separate desktop with three synthetic laboratory processes. Click **Start simulation**, select a family, and wait for fresh **SIM** data. The family selector stops all outputs when changed, so click **Enable outputs** again before sending that family's settings.

Choose the example ID in the preset selector, click **Enable outputs**, then **Apply preset**. **Apply preset sends the preset settings immediately**; it does not only fill fields. To try your own values, edit named controls and click **Apply controls**. Observe for the listed interval, then click **Save my run → Open my result**. Each save creates `outputs/lab-YYYYmmdd-HHMMSS-ffffff/report.html` and companion recording files. Save one result per goal and write its path beside your observation.


[Open an existing saved simulation record](../../site/../outputs/lab-20261025-175456-453305/report.html) — Your run saves to a separate timestamped folder.

| Goal | Family | Observe | Initial state and expected observation |
| --- | --- | --- | --- |
| [V1 · Pump down](../../site/lab-practice_vacuum_en.html#v1) | Vacuum and gas | 5 s | Use a fresh simulation for the quoted 5 s value. Pressure falls from about 0.001 to 7.73e-6 mbar after 5 s from a fresh model. |
| [V2 · Find a leak](../../site/lab-practice_vacuum_en.html#v2) | Vacuum and gas | 5 s | Continue from V1 with the same family. Pumping remains on; added leak raises the equilibrium toward 0.003001 mbar. |
| [V3 · Admit gas](../../site/lab-practice_vacuum_en.html#v3) | Vacuum and gas | 5 s | Continue from V2; this preset also removes the leak disturbance. At 2 sccm with valve and pump on, pressure approaches 0.002001 mbar; close the valve to recover. |
| [S1 · Set 5 V](../../site/lab-practice_supply_en.html#s1) | DC supply and current limit | 2 s | Select Supply; this stops all outputs. Explicitly enable before applying. At 10 ohm, voltage reaches 5 V and current 0.5 A; regulation becomes CV. |
| [S2 · Current limit](../../site/lab-practice_supply_en.html#s2) | DC supply and current limit | 2 s | Continue from S1 without changing family. A 12 V request is limited to 2 V and 0.2 A on 10 ohm; regulation is CC. |
| [S3 · Slow voltage ramp](../../site/lab-practice_supply_en.html#s3) | DC supply and current limit | 10 s | Click STOP outputs, then Enable outputs before this preset so the voltage starts from zero. From zero, voltage rises 1 V/s toward 10 V; current rises toward 1 A. |
| [T1 · Temperature step to 40](../../site/lab-practice_thermal_en.html#t1) | Temperature controller | 60 s | For a 22 degC start, stop/start the simulation; then select Thermal and enable explicitly. Heater initially saturates at 100%, then falls; temperature approaches 40 degC over about 60 s. |
| [T2 · Change setpoint to 30](../../site/lab-practice_thermal_en.html#t2) | Temperature controller | 60 s | Do this after T1 in the same family without STOP, keeping the temperature and bounded PI integral. From 40 degC, heater drops and passive cooling approaches 30 degC; there is no active cooling. |
| [T3 · Cooling disturbance](../../site/lab-practice_thermal_en.html#t3) | Temperature controller | 60 s | First reapply T1 and let it approach equilibrium; note heater percentage. Then apply T3 without STOP and compare after the listed interval. At the same setpoint, cooling requires about 15 percentage points more heater at equilibrium. |

After each saved goal, follow its page's stop instructions. T2/T3 deliberately retain thermal state: complete the specified comparison before stopping. At the end click **STOP outputs → Stop simulation**. For an initial state reset, stop/start the IOC; STOP alone retains the current thermal temperature.


## All 41 kit practice pages

The route above is a starting order. Use the following index when you want another device behavior. Case 3 was absent from the supplied collection; 9-1 and 9-2 are distinct cases.

| Case | Practice | Goal |
| --- | --- | --- |
| 1 | [Dual-colour LED](../../site/practice_1_en.html) | Compare two LED duties |
| 2 | [RGB LED](../../site/practice_2_en.html) | Mix red, blue and magenta |
| 4 | [Relay](../../site/practice_4_en.html) | Request relay on, then off |
| 5 | [Laser module output](../../site/practice_5_en.html) | Observe an automatic on-time limit |
| 6 | [Push button](../../site/practice_6_en.html) | Press and release the button once |
| 7 | [Tilt switch](../../site/practice_7_en.html) | Tilt and restore a virtual switch |
| 8 | [Vibration switch](../../site/practice_8_en.html) | Apply and release one vibration-level event |
| 9-1 | [Active buzzer](../../site/practice_9-1_en.html) | Observe a bounded active-buzzer pulse |
| 9-2 | [Passive tonal buzzer](../../site/practice_9-2_en.html) | Prepare and play one simulated A4 tone |
| 10 | [Reed switch](../../site/practice_10_en.html) | Activate and release a virtual reed switch |
| 11 | [U-slot photoelectric switch](../../site/practice_11_en.html) | Block and clear the virtual slot |
| 12 | [ADC conversion module](../../site/practice_12_en.html) | Convert two ADC codes |
| 13 | [Rain detector](../../site/practice_13_en.html) | Compare synthetic wetness codes |
| 14 | [PS2 joystick](../../site/practice_14_en.html) | Find the joystick centre and two directions |
| 15 | [Potentiometer](../../site/practice_15_en.html) | Turn a virtual potentiometer |
| 16 | [Analog Hall sensor](../../site/practice_16_en.html) | Compare relative Hall bands |
| 17 | [Analog temperature / thermistor](../../site/practice_17_en.html) | Calculate temperature and reject an endpoint |
| 18 | [Sound sensor](../../site/practice_18_en.html) | Cross the synthetic sound threshold |
| 19 | [Photoresistor](../../site/practice_19_en.html) | Compare two light-divider codes |
| 20 | [Flame detector teaching input](../../site/practice_20_en.html) | Compare flame-module teaching codes |
| 21 | [Smoke / gas module teaching input](../../site/practice_21_en.html) | Trigger and mute the synthetic gas indicator |
| 22 | [IR remote decoding and RGB](../../site/practice_22_en.html) | Inspect the fixed key and map limitation |
| 23 | [Touch switch](../../site/practice_23_en.html) | Touch and release a virtual switch |
| 24 | [Ultrasonic range](../../site/practice_24_en.html) | Convert centimetres to distance and echo time |
| 25 | [DS18B20 temperature](../../site/practice_25_en.html) | Change probe temperature and inject a CRC failure |
| 26 | [Rotary encoder](../../site/practice_26_en.html) | Accumulate reverse steps, hold and reset |
| 27 | [DHT11 temperature/humidity](../../site/practice_27_en.html) | Change temperature while humidity follows time |
| 28 | [IR obstacle switch](../../site/practice_28_en.html) | Introduce and remove a virtual obstacle |
| 29 | [I2C LCD1602](../../site/practice_29_en.html) | Write two LCD rows, then clear |
| 30 | [BMP280 pressure/temperature](../../site/practice_30_en.html) | Compare pressure altitude reference settings |
| 31 | [MPU6050 acceleration/gyro](../../site/practice_31_en.html) | Inspect gravity-like Z and time-based motion channels |
| 32 | [DS1307 real-time clock](../../site/practice_32_en.html) | Prepare a UTC timestamp and apply it explicitly |
| 33 | [Line-tracking switch](../../site/practice_33_en.html) | Cross and leave the virtual line |
| 34 | [UART RFID reader](../../site/practice_34_en.html) | Read the fixed valid frame and disable the reader |
| 35 | [DC motor / fan](../../site/practice_35_en.html) | Ramp the accepted fan command forward and reverse |
| 36 | [Geared stepper motor](../../site/practice_36_en.html) | Command 64 steps, then return 64 steps |
| 37 | [PIR motion indicator](../../site/practice_37_en.html) | Compare PIR idle and motion after warmup |
| 38 | [MAX30102 optical pulse teaching sensor](../../site/practice_38_en.html) | Acquire optical demo data with explicit invalid physiology flags |
| 39 | [VL53L0X ToF range](../../site/practice_39_en.html) | Translate fixture units to ToF millimetres |
| 40 | [Two HT16K33 16x8 matrix backpacks](../../site/practice_40_en.html) | Acknowledge a generated matrix pattern and clear |
| 41 | [Integrated temperature teaching system](../../site/practice_41_en.html) | Visit cold, normal and hot bands, then mute |

## Only after doing: PV, IOC, model and evidence

A **PV** is one named value or request. An **IOC** serves PVs and handles commands. Here the desktop uses actual **Channel Access (CA)** communication with a simulator bound to localhost. A named widget is a readable way to set a PV; opening a guide is not a command. The advanced PV table is available when you want the technical names.

The model equations on each practice page describe this software, with stated units and assumptions. A simulation ACK reports a software acknowledgement. It does not prove physical brightness, flow, position, pressure, current or temperature. Physical board/module identity, supplies, logic levels, wiring, bus conflicts and exact WAGO register maps remain unverified. No safety or medical function is established by a teaching module.

All requested values, simulated acknowledgements, quality, timestamps and saved results need to be interpreted together. Case 38 deliberately finishes with acquisition paused and its last sample **STALE**; save that expected historical state and use its practice page's explicit restart route for another run. For an unexpected stale state, injected fault or disconnect, retain the failure text, click **STOP**, and stop the simulation. After restarting, outputs remain disabled until explicitly enabled. Saved reports are read-only records and send no requests when opened.

If the client reports **source sample is old despite IOC GOOD**, the server stopped publishing new samples. The panel retains its last observation as history; do not treat it as fresh feedback. Save the failure text and stop/restart the simulation. Example execution has a finite deadline even when no new snapshot arrives.

Changing the kit lesson cancels the sequence, discards queued requests and stops outputs. Wait for the new lesson's sample and enable explicitly again. STOP takes priority after any already-in-flight bounded CA operation. A reopened run is read-only: it replaces the view, clears the previous example's PASS and cannot be saved as a new experiment; start a new simulation first.

## Terminal fallback and reproducible guide build

If double-click does not open the kit workbench, open Terminal and run:

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-25.1'
./Start_Kit_Examples.command
```

For the three separate process models, use `./Start_Lab_Controls.command` from the same folder. The kit IOC owns localhost ports **6064/6065**; process models use **6074/6075**. Start only one instance per pair. An “address already in use” error means that pair is occupied. Close the instance you started before trying again.

To regenerate these new MD/HTML guides with the installed project runtime:

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-25.1'
../../runtime/py312/bin/python -B tools/build_more_examples.py
```

The generator reads `epics_lab/recipes.py` and `epics_lab/lab_models.py`; its receipt is `evidence/MORE_EXAMPLES_BUILD.json`. It builds documents and does not execute device actions. The separate .1 PDF/DOCX/TeX handbooks remain preserved reference editions; these new .3 guides are MD/HTML. A successful document build is separate from model tests, actual IOC/client checks, native UI observation and operator-observed hardware acceptance.
