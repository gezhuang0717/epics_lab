# Case-to-EPICS planning matrix

2026-10-21 · revision 2 · Planning/static inspection only

41 source-defined kit cases; this is a proposed implementation/test/manual contract, not working device code or a finished manual.

41 canonical cases / 52 notebooks / 11 duplicate aliases; case 3 is missing.

Only notebook code cells and selected helper text were inspected. Every implementation, simulation, IOC/client, hardware, manual and export status remains planned. No vendor cells or startup scripts ran.

## How to read and use this matrix

Start with cases 1 and 6 for one complete virtual lesson, then follow the phase order in the project plan. Numeric case order is a source identifier, not the implementation priority.

The full structured record is [JSON](CASE_REQUIREMENTS.json); [CSV](CASE_REQUIREMENTS.csv) supports spreadsheet filtering. Full canonical paths, 64-character hashes, aliases, PV metadata, per-case status and exact shared-resource overlaps are retained there.

No case 3 notebook is present in the inventoried collection. Ask for vendor/BOM clarification during P0; do not invent a purchased module or count a fabricated lesson as coverage.

## Shared device/PV/test rules

All suffixes are proposed. SIM and HW prefixes are mutually exclusive deployment profiles. *_ACK is driver acknowledgement; actual measured feedback needs an independently verified sensor. Source numeric settings do not become electrical limits.

PV units: `count` raw, `1` normalized, `%` command duty, `degC`, `%RH`, `m`, `mm`, `hPa`, `s`, `Hz`; avoid calibrated units unless conversion evidence exists.

Common suffixes: `MODE`, `CONNECTED`, `QUALITY`, `TIMESTAMP`, `AGE`, `HEARTBEAT`, `ERROR:CODE`, `ERROR:TEXT`, `SAMPLE:PERIOD`, `STALE:AFTER`, `ACQ:ENABLE`.

Output lessons additionally define: `ENABLE`, `STOP`, `ENABLED`, `STOP:ACK`, `READBACK:KIND`.

All shown commands are PV contract proposals, not available shell programs. Parameters marked with source settings do not approve electrical operating limits.

- `COMMON`: Enforce PV type and finite values; sample age/stale, adapter loss/reconnect, timeout, configuration save/reopen, and strict SIM isolation from hardware.
- `OUTPUT`: Inactive startup; explicit enable; reject invalid/out-of-limit request; atomic update; bounded STOP; late/duplicate acknowledgement; reconnect/restart does not rearm. Verify software stop separately from physical observations.
- `EDGE`: Debounce, pulse width, rising/falling edges, duplicate events and finite counter rollover; event-rate limitations are recorded.
- `ADC`: Raw endpoint and midscale, reference-voltage configuration, saturation and invalid/NaN; normalized and calibrated engineering units remain distinct.
- `I2C`: Wrong/missing address, NACK, timeout, partial read, bus recovery and address collision; do not auto-probe unknown hardware in simulation.
- `ONEWIRE`: Explicit device ID; valid/invalid CRC, malformed/short/missing file, repeated samples and bounded retry; no sentinel interpreted as valid temperature.
- `FRAME`: Deterministic byte/event streams; framing across chunks, unknown keys/IDs, repeats, malformed input and reconnect resynchronisation.
- `DISPLAY`: Text/frame shape/encoding limits, empty/clear, bounded animation cancellation, partial update failure and acknowledgement-versus-visible-image distinction.
- `MOTION`: Finite command length, rate/ramp/direction constraints, nonblocking cancel/stop, stalled/missed-step model and honest command-derived position labels.

## Wiring and hardware evidence gate

- Confirm photographed board/module model, connector labels, supply and logic levels, polarity, required driver/level translation, and exact BCM-to-physical-pin mapping from authoritative model documentation.
- Create an approved isolated wiring profile and power budget before connecting; simultaneous lessons need an allocated GPIO/bus/address/channel map.
- The notebook assignments below are source observations only. Physical wiring drawings, exact voltages and component values remain unverified until the hardware inventory gate passes.

Record operator/date, exact hardware/firmware/library versions, source/config hashes, verified wire table, reference instruments, declared tolerances, observations and saved evidence paths. Approve numerical tolerances from the identified datasheets/reference equipment before testing. No simulated pass closes this gate.

Each case gets equivalent EN/ZH lessons: contents, beginner task, BOM/photo, verified schematic and wire table, SIM and later HW workflow, PV types/units/ranges, expected screen/trend/log, fault recovery, save/reopen, principles, troubleshooting and physical acceptance sheet. Editable source generates Markdown/TeX/PDF/DOCX/HTML and local-site cards; no exports currently exist.

Fixture filenames are suggestions for later versioned release tests, not existing files. Prefer synthetic traces and generated test patterns; retain provenance for measured/vendor samples and do not republish licensed raw notebooks/assets.

## Coverage at a glance

| Case | Lesson | Phase | Device link |
|---|---|---|---|
| 1 | [Dual-colour LED](#case-1) | P2 | GPIO PWM |
| 2 | [RGB LED](#case-2) | P3a | GPIO PWM |
| 4 | [Relay](#case-4) | P4a | GPIO digital output |
| 5 | [Laser module output](#case-5) | P4a | GPIO digital output |
| 6 | [Push button](#case-6) | P2 | GPIO digital input + indicator outputs |
| 7 | [Tilt switch](#case-7) | P3a | GPIO digital input + indicator outputs |
| 8 | [Vibration switch](#case-8) | P3a | GPIO digital input + indicator outputs |
| 9-1 | [Active buzzer](#case-9-1) | P4a | GPIO digital output |
| 9-2 | [Passive tonal buzzer](#case-9-2) | P4a | GPIO tone/PWM |
| 10 | [Reed switch](#case-10) | P3a | GPIO digital input + indicator outputs |
| 11 | [U-slot photoelectric switch](#case-11) | P3a | GPIO digital input + indicator outputs |
| 12 | [ADC conversion module](#case-12) | P3b | SPI MCP3008 + GPIO |
| 13 | [Rain detector](#case-13) | P3b | SPI MCP3008 + GPIO |
| 14 | [PS2 joystick](#case-14) | P3b | SPI MCP3008 |
| 15 | [Potentiometer](#case-15) | P3b | SPI MCP3008 + GPIO |
| 16 | [Analog Hall sensor](#case-16) | P3b | SPI MCP3008 |
| 17 | [Analog temperature / thermistor](#case-17) | P3b | SPI MCP3008 + GPIO |
| 18 | [Sound sensor](#case-18) | P3b | SPI MCP3008 |
| 19 | [Photoresistor](#case-19) | P3b | SPI MCP3008 |
| 20 | [Flame detector teaching input](#case-20) | P3b | SPI MCP3008 + GPIO |
| 21 | [Smoke / gas module teaching input](#case-21) | P3b | SPI MCP3008 + GPIO |
| 22 | [IR remote decoding and RGB](#case-22) | P3c | LIRC receiver + GPIO RGB |
| 23 | [Touch switch](#case-23) | P3a | GPIO digital input + indicator outputs |
| 24 | [Ultrasonic range](#case-24) | P3c | GPIO trigger/echo timing |
| 25 | [DS18B20 temperature](#case-25) | P3c | Linux 1-wire sysfs |
| 26 | [Rotary encoder](#case-26) | P3c | GPIO quadrature + button |
| 27 | [DHT11 temperature/humidity](#case-27) | P3c | GPIO DHT timing |
| 28 | [IR obstacle switch](#case-28) | P3a | GPIO digital input |
| 29 | [I2C LCD1602](#case-29) | P3d | I2C LCD backpack |
| 30 | [BMP280 pressure/temperature](#case-30) | P3d | I2C BMP280 |
| 31 | [MPU6050 acceleration/gyro](#case-31) | P3d | I2C MPU6050 |
| 32 | [DS1307 real-time clock](#case-32) | P3d | I2C DS1307 |
| 33 | [Line-tracking switch](#case-33) | P3a | GPIO digital input |
| 34 | [UART RFID reader](#case-34) | P3c | UART 2400 8N1 + GPIO enable |
| 35 | [DC motor / fan](#case-35) | P4b | GPIO motor-driver inputs |
| 36 | [Geared stepper motor](#case-36) | P4b | GPIO four-coil driver |
| 37 | [PIR motion indicator](#case-37) | P3a | GPIO PIR + RGB outputs |
| 38 | [MAX30102 optical pulse teaching sensor](#case-38) | P3e | I2C MAX30102 FIFO |
| 39 | [VL53L0X ToF range](#case-39) | P3d | I2C VL53L0X |
| 40 | [Two HT16K33 16x8 matrix backpacks](#case-40) | P3d | I2C HT16K33 |
| 41 | [Integrated temperature teaching system](#case-41) | P4c | 1-wire + SPI MCP3008 + GPIO RGB/buzzer |

## Per-case contract

### Outputs

<a id="case-1"></a>

#### 1 — Dual-colour LED (P2)

Source: 1.双色LED实验.ipynb · SHA-256 `844f481caa857ae5865b31cd0279bcf9c08735aeca7c0f4de0f78505ece0aea5` · 1 duplicate alias(es)

Observed source settings: GPIO17 red, GPIO18 green; source PWM 2000 Hz, 0..255 packed colour mapped to 0..1 duty; changes every 0.5 s.

Proposed PVs: `RED:SET` rw [%]; `RED:ACK` ro [%]; `GREEN:SET` rw [%]; `GREEN:ACK` ro [%]; `PWM:FREQUENCY` rw [Hz].

Connection dependencies: Verify common-anode/cathode, series resistors, polarity and logic current; treat pins as one lesson profile.

Virtual acceptance: Set red/green independently and replay the four source colours; ACK follows the accepted request. Reject negative, >100%, NaN and nonpositive frequency; no implicit output at startup. Profiles `COMMON`, `OUTPUT`; future fixture `led_levels_and_colour_sequence.json`.

Later physical acceptance: Observe each colour, off and several duty levels; record verified pin table and measured PWM where available.

Manual focus: Explain packed RGB bytes versus percent duty, polarity, resistor selection and requested/acknowledged/observed state.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

<a id="case-2"></a>

#### 2 — RGB LED (P3a)

Source: 2.RGB-LED灯实验.ipynb · SHA-256 `68c82912a7e2cdbb1686773766b8903b74a9216acac850d436ace523486d939f` · 1 duplicate alias(es)

Observed source settings: RGBLED GPIO17/18/27; red, green, blue, yellow, magenta, cyan at 0.5 s.

Proposed PVs: `RED:SET` rw [%]; `RED:ACK` ro [%]; `GREEN:SET` rw [%]; `GREEN:ACK` ro [%]; `BLUE:SET` rw [%]; `BLUE:ACK` ro [%].

Connection dependencies: Verify channel order and common terminal; do not assume case 37 uses the same RGB profile.

Virtual acceptance: Replay primary and mixed colours and verify percent values. Reject malformed triplets, out-of-range channel values and partial updates; apply colour atomically. Profiles `COMMON`, `OUTPUT`; future fixture `rgb_primary_secondary_atomic.json`.

Later physical acceptance: Observe three separate channels and six named colours after wiring verification.

Manual focus: Include colour mixing, atomic multi-channel updates and beginner presets.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

<a id="case-4"></a>

#### 4 — Relay (P4a)

Source: 4.继电器实验.ipynb · SHA-256 `a27bd612affa8d31b9b1a4a9632e5120da78d5ec84378c2cb1b5661fcbee83a0` · 1 duplicate alias(es)

Observed source settings: LED(17) abstraction; off in setup; alternates 0.5 s on/off.

Proposed PVs: `STATE:SET` wo; `STATE:ACK` ro.

Connection dependencies: Verify input polarity, coil/driver supply, isolation and COM/NO/NC; first physical exercise uses an isolated low-energy load.

Virtual acceptance: Enable then toggle logical relay state; verify default off and explicit arm. Reject nonboolean state and fast toggle requests beyond configured lesson rate. Profiles `COMMON`, `OUTPUT`; future fixture `relay_startup_stop_and_reconnect.json`.

Later physical acceptance: Observe contact continuity in both states and on stop, restart and adapter loss; driver ACK alone is insufficient.

Manual focus: Show contact diagram and distinguish control voltage from switched circuit and coil drive.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

<a id="case-5"></a>

#### 5 — Laser module output (P4a)

Source: 5.激光传感器实验.ipynb · SHA-256 `b859ce97226e97e42eea2f3d1a44b31d5a07b40f3fd6384db20ce60f5b67b5cf` · 1 duplicate alias(es)

Observed source settings: Source calls LED(17), setup off, 0.5 s on/off; filename calls it a sensor.

Proposed PVs: `STATE:SET` wo; `STATE:ACK` ro; `ON:MAX_DURATION` rw [s].

Connection dependencies: Identify exact emitter module, rating, polarity and driver; verify a contained demonstration arrangement before enabling.

Virtual acceptance: Bound a requested pulse by maximum on duration and return inactive. Reject overlong pulse, invalid duration and unarmed activation. Profiles `COMMON`, `OUTPUT`; future fixture `laser_bounded_pulse.json`.

Later physical acceptance: After identity and setup checks, observe off/on/off and loss/stop behavior with a suitable target arrangement.

Manual focus: Clarify that this source drives an emitter and supplies no measured distance or beam-presence readback.

Static findings / pending audit: Sensor title conflicts with output-only implementation; exact module identity pending.

<a id="case-9-1"></a>

#### 9-1 — Active buzzer (P4a)

Source: 9-1.有源蜂鸣器实验.ipynb · SHA-256 `d4d1c08bbc01b7aab55574eb2448407293a6022bce8fc211ccd191b903d15f05` · 1 duplicate alias(es)

Observed source settings: GPIO17 Buzzer active_high=False; 0.5 s on/off.

Proposed PVs: `STATE:SET` wo; `STATE:ACK` ro; `BEEP:DURATION` rw [s].

Connection dependencies: Confirm active buzzer, active-low trigger and module driver current; distinguish from passive buzzer.

Virtual acceptance: Single bounded beep and repeated sequence with inactive gaps. Reject negative duration; stop interrupts a sequence rather than waiting for it to finish. Profiles `COMMON`, `OUTPUT`; future fixture `active_buzzer_sequence.json`.

Later physical acceptance: Observe active/inactive polarity and bounded silence after stop, process exit and reconnect.

Manual focus: Explain active-low logic, maximum demonstration duration and stop behavior.

Static findings / pending audit: destroy() references undefined p_G and does not close bz.

<a id="case-9-2"></a>

#### 9-2 — Passive tonal buzzer (P4a)

Source: 9-2.无源蜂鸣器实验.ipynb · SHA-256 `cbff434240a59e60ed0c6fc23c40d56702f11ca6f5d0678ffaf8f2d93fec85cd` · 1 duplicate alias(es)

Observed source settings: GPIO17 TonalBuzzer; source table spans 220..880 Hz and beat duration 0.5 s multiples; song loop begins at index 1.

Proposed PVs: `TONE:FREQUENCY` rw [Hz]; `TONE:DURATION` rw [s]; `PLAY` wo; `PLAYING` ro.

Connection dependencies: Verify passive transducer, required driver and supported tone range; source frequencies are examples, not device limits.

Virtual acceptance: Play a generated short tone sequence and pause gaps; keep stop responsive. Reject unsupported frequency/duration and malformed sequence; compare note/beat lengths. Profiles `COMMON`, `OUTPUT`; future fixture `passive_buzzer_generated_tones.json`.

Later physical acceptance: Verify a few bounded tones and silence after stop; measure frequency if equipment is available.

Manual focus: Explain frequency, period and duration; keep music data provenance/licensing separate.

Static findings / pending audit: Source starts songs at index 1, skipping first note; resource closing and note/beat cardinality need review.

### Digital inputs and indicators

<a id="case-6"></a>

#### 6 — Push button (P2)

Source: 6.轻触按键实验.ipynb · SHA-256 `2a5d720bd417b49206671777ac7fd9d01904379a94e36ca2748d2931a43e18b6` · 1 duplicate alias(es)

Observed source settings: Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

Proposed PVs: `BUTTON:STATE` ro; `EVENT:COUNT` ro [count]; `DEBOUNCE` rw [s]; `IND:RED:ACK` ro [%]; `IND:GREEN:ACK` ro [%].

Connection dependencies: Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

Virtual acceptance: Replay press/release and bounce; count debounced events and update indicators. Inject chatter, narrow pulses and invalid levels; document event versus polling limits. Profiles `COMMON`, `EDGE`, `OUTPUT`; future fixture `button_edges_debounce.csv`.

Later physical acceptance: Operate the physical input several times; record observed polarity, event count and indicator relation.

Manual focus: Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

Static findings / pending audit: Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

<a id="case-7"></a>

#### 7 — Tilt switch (P3a)

Source: 7.倾斜开关实验.ipynb · SHA-256 `3843fac73e8fa73d03aa742010aeedabcedbb66f8f3e2ccdc17b94ae39aa0128` · 1 duplicate alias(es)

Observed source settings: Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

Proposed PVs: `TILT:STATE` ro; `EVENT:COUNT` ro [count]; `DEBOUNCE` rw [s]; `IND:RED:ACK` ro [%]; `IND:GREEN:ACK` ro [%].

Connection dependencies: Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

Virtual acceptance: Replay two stable orientations and chatter; count debounced events and update indicators. Inject chatter, narrow pulses and invalid levels; document event versus polling limits. Profiles `COMMON`, `EDGE`, `OUTPUT`; future fixture `tilt_edges_debounce.csv`.

Later physical acceptance: Operate the physical input several times; record observed polarity, event count and indicator relation.

Manual focus: Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

Static findings / pending audit: Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

<a id="case-8"></a>

#### 8 — Vibration switch (P3a)

Source: 8.振动传感器实验.ipynb · SHA-256 `dcbd3739b2856ce52dd6b7995d1941bc5070db7f542a228f0da3bd86bd371b2b` · 1 duplicate alias(es)

Observed source settings: Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

Proposed PVs: `VIBRATION:STATE` ro; `EVENT:COUNT` ro [count]; `DEBOUNCE` rw [s]; `IND:RED:ACK` ro [%]; `IND:GREEN:ACK` ro [%].

Connection dependencies: Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

Virtual acceptance: Replay short impulses versus sustained active; count debounced events and update indicators. Inject chatter, narrow pulses and invalid levels; document event versus polling limits. Profiles `COMMON`, `EDGE`, `OUTPUT`; future fixture `vibration_edges_debounce.csv`.

Later physical acceptance: Operate the physical input several times; record observed polarity, event count and indicator relation.

Manual focus: Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

Static findings / pending audit: Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

<a id="case-10"></a>

#### 10 — Reed switch (P3a)

Source: 10.干簧管传感器实验.ipynb · SHA-256 `9945f7e05b834efd92a983746e534894277865e64e254a10d6de2e9d0421d7fc` · 1 duplicate alias(es)

Observed source settings: Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

Proposed PVs: `REED:STATE` ro; `EVENT:COUNT` ro [count]; `DEBOUNCE` rw [s]; `IND:RED:ACK` ro [%]; `IND:GREEN:ACK` ro [%].

Connection dependencies: Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

Virtual acceptance: Replay magnet approach/removal and bounce; count debounced events and update indicators. Inject chatter, narrow pulses and invalid levels; document event versus polling limits. Profiles `COMMON`, `EDGE`, `OUTPUT`; future fixture `reed_edges_debounce.csv`.

Later physical acceptance: Operate the physical input several times; record observed polarity, event count and indicator relation.

Manual focus: Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

Static findings / pending audit: Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

<a id="case-11"></a>

#### 11 — U-slot photoelectric switch (P3a)

Source: 11.U 型光电传感器实验.ipynb · SHA-256 `fe3c71e88aa0ffa03519ac70b4e9580bad65fa0274a3b4e6076a79c5ddf8cbef` · 1 duplicate alias(es)

Observed source settings: Signal GPIO17; red GPIO18, green GPIO27; Button default pull-up must be confirmed.

Proposed PVs: `BLOCKED:STATE` ro; `EVENT:COUNT` ro [count]; `DEBOUNCE` rw [s]; `IND:RED:ACK` ro [%]; `IND:GREEN:ACK` ro [%].

Connection dependencies: Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

Virtual acceptance: Replay blocked/clear polarity; count debounced events and update indicators. Inject chatter, narrow pulses and invalid levels; document event versus polling limits. Profiles `COMMON`, `EDGE`, `OUTPUT`; future fixture `blocked_edges_debounce.csv`.

Later physical acceptance: Operate the physical input several times; record observed polarity, event count and indicator relation.

Manual focus: Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

Static findings / pending audit: Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

<a id="case-23"></a>

#### 23 — Touch switch (P3a)

Source: 23.触摸开关传感器实验.ipynb · SHA-256 `9fefcd30ceae2cbb938b43807bdf0b4c879826cf4cadb96853daab6c6521f833`

Observed source settings: Signal GPIO17; red GPIO18, green GPIO27; pull_up=False.

Proposed PVs: `TOUCH:STATE` ro; `EVENT:COUNT` ro [count]; `DEBOUNCE` rw [s]; `IND:RED:ACK` ro [%]; `IND:GREEN:ACK` ro [%].

Connection dependencies: Verify module signal polarity, pull-up/down, supply and indicator resistors; reserve all three pins.

Virtual acceptance: Replay touch/release and startup state; count debounced events and update indicators. Inject chatter, narrow pulses and invalid levels; document event versus polling limits. Profiles `COMMON`, `EDGE`, `OUTPUT`; future fixture `touch_edges_debounce.csv`.

Later physical acceptance: Operate the physical input several times; record observed polarity, event count and indicator relation.

Manual focus: Show raw/active/debounced states and event counter; distinguish input stop from indicator off.

Static findings / pending audit: Input device is not explicitly closed by source cleanup; indicator-only cleanup requires review.

<a id="case-28"></a>

#### 28 — IR obstacle switch (P3a)

Source: 28.红外避障传感器实验.ipynb · SHA-256 `2560ce2e44212144379d4c7d687f5fdea476ea126453fe219c08cd81c243b48f`

Observed source settings: Button17,pull_up=True; source sleeps1s only when active.

Proposed PVs: `OBSTACLE` ro; `EVENT:COUNT` ro [count]; `DEBOUNCE` rw [s].

Connection dependencies: Verify optical threshold, signal polarity, supply and response to target reflectivity.

Virtual acceptance: Obstacle present/absent transitions at bounded acquisition rate. Persistent clear state must not produce a busy loop; inject chatter and saturation. Profiles `COMMON`, `EDGE`; future fixture `obstacle_state_changes.csv`.

Later physical acceptance: Observe several target surfaces and distances; record comparator state without claiming calibrated range.

Manual focus: Explain comparator adjustment and distinction from a distance sensor.

Static findings / pending audit: No sleep when inactive; source can busy-loop; no explicit input cleanup.

<a id="case-33"></a>

#### 33 — Line-tracking switch (P3a)

Source: 33.循迹传感器实验.ipynb · SHA-256 `4801a189a1999ba925fb3fa8ef301475073dc1b5948d8c9c745dca16a9a6a0b9`

Observed source settings: Button17 pull_up=True,0.2s; code labels active white and inactive black.

Proposed PVs: `LINE:STATE` ro; `RAW:STATE` ro; `DEBOUNCE` rw [s].

Connection dependencies: Verify black/white mapping at actual height and illumination; no universal colour polarity.

Virtual acceptance: Known white/black transitions with explicit polarity configuration. Chatter, unknown reflectance and reversed polarity. Profiles `COMMON`, `EDGE`; future fixture `line_reflectance_states.csv`.

Later physical acceptance: Observe actual black/white surfaces and capture threshold/height settings.

Manual focus: Explain reflectance, polarity and threshold rather than absolute colour detection.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

<a id="case-37"></a>

#### 37 — PIR motion indicator (P3a)

Source: 37.PIR人热释电感应模块实验.ipynb · SHA-256 `2ceb6200e8dba4cfe1f903dd90fc3202a874325d22e00a3501bf6c6b852175d8`

Observed source settings: MotionSensor17, RGB18/19/27; active yellow, inactive blue,loop0.1s.

Proposed PVs: `MOTION` ro; `EVENT:COUNT` ro [count]; `WARMUP` rw [s]; `RGB:ACK` ro [%].

Connection dependencies: Verify PIR supply/logic, warm-up, retrigger and sensitivity; its RGB pins differ from case2.

Virtual acceptance: Warm-up then motion/no-motion transitions with hold/retrigger model. Warm-up and retrigger chatter do not become repeated presence counts; simulate stuck output. Profiles `COMMON`, `EDGE`, `OUTPUT`; future fixture `pir_warmup_retrigger.csv`.

Later physical acceptance: Record warm-up and detection/reset timing for controlled movement; absence is not proof of no person.

Manual focus: Explain motion versus occupancy, warm-up and configurable delay.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

### ADC and analog inputs

<a id="case-12"></a>

#### 12 — ADC conversion module (P3b)

Source: 12.ADC模数转换模块实验.ipynb · SHA-256 `831dc560f28c511f91a8042a02e35d4c0cad3c8c1efecbb4cfbb6e37ad70223f`

Observed source settings: MCP3008(channel=0), PWMLED(17), direct normalized input-to-duty link.

Proposed PVs: `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `LED:DUTY:ACK` ro [%].

Connection dependencies: Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

Virtual acceptance: sweep ADC endpoints and midscale Reject raw beyond ADC resolution and invalid normalized values. Profiles `COMMON`, `ADC`, `OUTPUT`; future fixture `adc_raw_and_faults.csv`.

Later physical acceptance: Apply verified reference/midscale input and compare raw code, normalized value and LED duty.

Manual focus: Derive voltage from measured reference, not an assumed 3.3 V; document code endpoint convention.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

<a id="case-13"></a>

#### 13 — Rain detector (P3b)

Source: 13.雨滴探测传感器实验.ipynb · SHA-256 `d00861f71120faf2b01e1f14fdfa60acd1d4675204c2a385ecb9ef6fea5dffe3`

Observed source settings: DO Button(17), MCP3008 ch0 mapped 0..100, sample 0.2 s.

Proposed PVs: `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `RAIN:DIGITAL` ro.

Connection dependencies: Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

Virtual acceptance: dry/wet trend and digital threshold Reject NaN; compare inconsistent analog/digital signals. Profiles `COMMON`, `ADC`; future fixture `rain_raw_and_faults.csv`.

Later physical acceptance: Observe repeatable dry/wet change and comparator setting; do not label percent as calibrated rainfall.

Manual focus: Include electrode corrosion/cleaning, raw scaling and comparator adjustment.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

<a id="case-14"></a>

#### 14 — PS2 joystick (P3b)

Source: 14.PS2操纵杆实验.ipynb · SHA-256 `5708b1c26e51a5f607c543e5f84813718a233937cf449b6354eea4866dea5be7`

Observed source settings: MCP3008 ch0/1/2; normalized*1024 then map 0..1023 to 0..255; thresholds 30/225 and center about 125.

Proposed PVs: `X:RAW` ro [count]; `Y:RAW` ro [count]; `Z:RAW` ro [count]; `DIRECTION` ro; `DEADBAND` rw [count].

Connection dependencies: Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

Virtual acceptance: center, cardinal/diagonal directions and press Test full-scale rounding, deadband boundaries and direction priority. Profiles `COMMON`, `ADC`; future fixture `joystick_raw_and_faults.csv`.

Later physical acceptance: Record actual channel/axis/sign/press mapping and neutral deadband.

Manual focus: Explain analog switch channel, calibration and independent axes before direction decoding.

Static findings / pending audit: Multiplication by 1024 then 1023 mapping can overshoot; verify axis labels, press logic and branch priority.

<a id="case-15"></a>

#### 15 — Potentiometer (P3b)

Source: 15.电位器传感器实验.ipynb · SHA-256 `f1c3b3e3209c4ebca46ddffcbb22ba3ad4b2904aade8406ba4ad54164dbe6b01`

Observed source settings: MCP3008 ch0; printed normalized*1000; PWMLED GPIO17; 0.5 s.

Proposed PVs: `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `LED:DUTY:ACK` ro [%].

Connection dependencies: Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

Virtual acceptance: monotonic sweep and LED duty Inject wiper disconnection, endpoints and invalid reference. Profiles `COMMON`, `ADC`, `OUTPUT`; future fixture `pot_raw_and_faults.csv`.

Later physical acceptance: Measure endpoint and midpoint voltages and observe monotonicity.

Manual focus: Show three potentiometer terminals, wiper and reference supply.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

<a id="case-16"></a>

#### 16 — Analog Hall sensor (P3b)

Source: 16.模拟霍尔传感器实验.ipynb · SHA-256 `e6075d2aa755c5054864b1ca34bf26dc53dd8046c2b7dbcd92ef2c3c862cdf31`

Observed source settings: MCP3008 ch0; scaled 0..255; source neutral test 129..137, <128 or >138 other states.

Proposed PVs: `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `POLE:RELATIVE` ro; `HYSTERESIS` rw [count].

Connection dependencies: Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

Virtual acceptance: neutral and opposite magnet orientations Exercise 127,128,129,137,138,139 and hysteresis. Profiles `COMMON`, `ADC`; future fixture `hall_raw_and_faults.csv`.

Later physical acceptance: Observe polarity with identified magnet orientation; label result relative until calibrated.

Manual focus: Explain midpoint offset, hysteresis and why raw code is not magnetic-field units.

Static findings / pending audit: Source can leave makerobo_tmp unset at exactly128/138; destroy() undefined; pole comments/labels inconsistent.

<a id="case-17"></a>

#### 17 — Analog temperature / thermistor (P3b)

Source: 17.模拟温度传感器实验.ipynb · SHA-256 `32980aca4ac0e8014260a337f2eae5ba3b0f5ca4f73e4acdc06c0a9b543e05a9`

Observed source settings: MCP3008 ch0 + DO17; source assumes 3.3 V, 10 kohm, beta3950, reference25 C; 0.2 s.

Proposed PVs: `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `THERMISTOR:DIGITAL` ro; `TEMP` ro [degC]; `THERMISTOR:BETA` rw [K]; `THERMISTOR:R0` rw [ohm]; `THERMISTOR:T0` rw [degC].

Connection dependencies: Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

Virtual acceptance: known divider resistances produce temperatures Test ADC0/1 before logarithm/division, invalid beta and missing calibration. Profiles `COMMON`, `ADC`; future fixture `thermistor_raw_and_faults.csv`.

Later physical acceptance: Compare against a reference thermometer at several steady conditions with approved tolerances.

Manual focus: Show divider orientation, equation, constants and uncertainty; comparator is separate.

Static findings / pending audit: ADC endpoints cause division/log singularities; source constants and divider orientation need physical verification.

<a id="case-18"></a>

#### 18 — Sound sensor (P3b)

Source: 18.声音传感器模块实验.ipynb · SHA-256 `5f73e49e3591c53be1428411de4fdb2e177cea738af81ec900dea5684d2cfd44`

Observed source settings: MCP3008 ch0 to 0..255; source increments count when nonzero and <100; sleeps only for nonzero.

Proposed PVs: `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `EVENT:COUNT` ro [count]; `THRESHOLD` rw [count].

Connection dependencies: Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

Virtual acceptance: baseline, pulse and sustained signal Test zero input CPU-rate bound and threshold crossing without multiple event counts. Profiles `COMMON`, `ADC`; future fixture `sound_raw_and_faults.csv`.

Later physical acceptance: Observe response to repeatable sound without claiming calibrated dB.

Manual focus: Distinguish analog envelope/amplitude and event counts from acoustic sound pressure.

Static findings / pending audit: Count is per sample below threshold, not sound-event edges; zero input has no sleep; comment threshold80 differs from code100.

<a id="case-19"></a>

#### 19 — Photoresistor (P3b)

Source: 19.光敏传感器实验.ipynb · SHA-256 `e6ecb553063fcab35b3073db08233ac0980b2556bf42af483f52a076b6bbda8a`

Observed source settings: MCP3008 ch0 to 0..255, 0.2 s.

Proposed PVs: `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V].

Connection dependencies: Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

Virtual acceptance: covered-to-illuminated trend Test saturation and reversed divider polarity. Profiles `COMMON`, `ADC`; future fixture `light_raw_and_faults.csv`.

Later physical acceptance: Observe dark/ambient/bright raw response; calibrate separately before claiming lux.

Manual focus: Show divider polarity and raw-versus-calibrated units.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

<a id="case-20"></a>

#### 20 — Flame detector teaching input (P3b)

Source: 20.火焰报警实验.ipynb · SHA-256 `137043e8544bbfeb7381da0f020ef9ace3c7c881ab36390443f7734bd4eba34c`

Observed source settings: DO17 + MCP3008 ch0 to0..255; source loop0.2s.

Proposed PVs: `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `FLAME:DIGITAL` ro.

Connection dependencies: Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

Virtual acceptance: analog trend and comparator events Detect mismatch, saturation and repeated-state logging. Profiles `COMMON`, `ADC`; future fixture `flame_raw_and_faults.csv`.

Later physical acceptance: Use an appropriate controlled optical stimulus and record raw/comparator response; no safety-system acceptance.

Manual focus: Explain spectral response, threshold and teaching-only alarm wording.

Static findings / pending audit: Writes status instead of makerobo_status, so prior state is not updated correctly.

<a id="case-21"></a>

#### 21 — Smoke / gas module teaching input (P3b)

Source: 21.烟雾传感器检测.ipynb · SHA-256 `e37d2c6ed16a6446f9c889e660b3f8334a1670526eb0c4f2ed22db1fea5a7623`

Observed source settings: DO17, MCP3008 ch0, active-low buzzer18; source0.2s toggles buzzer.

Proposed PVs: `ADC:RAW` ro [count]; `ADC:NORM` ro [1]; `ADC:VREF` rw [V]; `GAS:DIGITAL` ro; `BUZZER:MUTE` wo; `BUZZER:ACK` ro.

Connection dependencies: Verify exact analog module, supply/output swing, ADC reference and shared SPI/chip-select; allocate channels instead of reusing ch0 across simultaneous lessons.

Virtual acceptance: baseline, threshold excursion and bounded buzzer Test warm-up/invalid readings, missing sensor and silence on stop. Profiles `COMMON`, `ADC`, `OUTPUT`; future fixture `gas_raw_and_faults.csv`.

Later physical acceptance: Verify module/heater supply and warm-up; observe controlled supplied-test response without claiming concentration or safety certification.

Manual focus: Document heater current, raw signal, comparator, warm-up and optional buzzer mute.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

### Decoded input

<a id="case-22"></a>

#### 22 — IR remote decoding and RGB (P3c)

Source: 22.红外遥控器控制.ipynb · SHA-256 `cfe2eed4bd9a9a8cb7258c447abfe9848dcc64e002dac1c06f8da4428a30f4e9`

Observed source settings: pylirc config /etc/lirc/conf; receiver pin not stated; RGB18/19/20; inverse mapping100/20/0.

Proposed PVs: `KEY` ro; `REPEAT:COUNT` ro [count]; `KEY:MAP:LOAD` wo; `RGB:ACK` ro [%].

Connection dependencies: Identify receiver model/pin/interface and keymap; verify RGB polarity; do not import host /etc paths.

Virtual acceptance: Replay known keys and repeats; update matching channel once per configured action. Unknown/truncated keys and held-key repeat do not trigger unbounded actions. Profiles `COMMON`, `FRAME`, `OUTPUT`; future fixture `ir_keys_repeats.jsonl`.

Later physical acceptance: Capture actual remote keycodes, verify held-key behavior and measured indicator response.

Manual focus: Include receiver wiring, capture/mapping workflow and output polarity.

Static findings / pending audit: External LIRC configuration and receiver pin are not supplied by this notebook.

<a id="case-26"></a>

#### 26 — Rotary encoder (P3c)

Source: 26.旋转编码器实验.ipynb · SHA-256 `348eb13965cf9d423cdc2e3320ea811852ee8f4cd6eb08eca96df9388785951e`

Observed source settings: A17/B18, button27; source polls0.1s, adds encoder.steps then clears; button resets count.

Proposed PVs: `COUNT` ro [count]; `DIRECTION` ro; `BUTTON` ro; `COUNT:RESET` wo.

Connection dependencies: Verify A/B/SW polarity, pull-ups and steps-per-detent; reserve pins; do not assume default max_steps is unlimited.

Virtual acceptance: Replay forward/reverse quadrature and reset without lost increments. Illegal transition, bounce, reset race and bursts exceeding polling interval. Profiles `COMMON`; future fixture `encoder_quadrature_edges.csv`.

Later physical acceptance: Manually count equal clockwise/anticlockwise detents and reset; record sign and detent ratio.

Manual focus: Explain quadrature decoding, count limits, event timing and reset semantics.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

<a id="case-34"></a>

#### 34 — UART RFID reader (P3c)

Source: 34.RFID 射频卡模块实验.ipynb · SHA-256 `10c7e6167bf9c7562f1b0561beb6a4ed22bf3ee4a59fb0e0547a4ed9e8d4768e`

Observed source settings: /dev/ttyAMA0,2400baud8N1,timeout1s; ENABLE17 active low;12-byte frame LF +10 chars+CR.

Proposed PVs: `CARD:ID` ro; `FRAME:VALID` ro; `READ:COUNT` ro [count]; `READER:ENABLE` wo; `READER:ENABLE:ACK` ro.

Connection dependencies: Verify actual reader model/protocol and TTL versus RS232 levels; confirm Pi4 UART mapping and console ownership, not Pi5 comment alone.

Virtual acceptance: Stream valid card frames across arbitrary byte boundaries and handle repeat policy. Partial/concatenated/non-ASCII/incorrect delimiters and serial timeout must not accept false IDs. Profiles `COMMON`, `FRAME`, `OUTPUT`; future fixture `rfid_2400_8n1_byte_chunks.jsonl`.

Later physical acceptance: Read known purchased tags, record IDs/protocol, test disable and physical serial disconnect/reconnect.

Manual focus: Show RX/TX signal direction, enable polarity, framing and identity privacy handling.

Static findings / pending audit: except Exception does not bind e but prints e; no reliable finally cleanup; short serial reads assumed complete.

### Range

<a id="case-24"></a>

#### 24 — Ultrasonic range (P3c)

Source: 24.超声波传感器距离检测.ipynb · SHA-256 `69b4ab680c845bc18a644e6beeceb80931c0257d7af7c53ad6d486073c85e064`

Observed source settings: echo17, trigger18, max_distance3m, threshold0.2m, outputcm, interval0.3s.

Proposed PVs: `DISTANCE` ro [m]; `ECHO:TIME` ro [s]; `RANGE:MAX` rw [m]; `NEAR:THRESHOLD` rw [m].

Connection dependencies: Verify exact sensor and echo voltage compatibility/level shifting; timing acquisition belongs on the Pi/device side.

Virtual acceptance: Model several distances and near threshold with unit conversion. No echo, stuck echo, out-of-range and timeout cannot become a valid zero distance. Profiles `COMMON`; future fixture `ultrasonic_echo_timing.csv`.

Later physical acceptance: Compare several measured target distances within approved usable range, including no target and stop sampling.

Manual focus: Show round-trip timing equation and environmental assumptions; source3m is not a verified range.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

<a id="case-39"></a>

#### 39 — VL53L0X ToF range (P3d)

Source: 39.VL53L0X ToF激光雷达距离传感器实验.ipynb · SHA-256 `52df51020c182e800edd6f2ee59a5dc8d9da7b2091c67e7ef5ad91ec8ebd8b56`

Observed source settings: busio.I2C(board.SCL,board.SDA), library default address not explicit; printsmm every1s.

Proposed PVs: `DISTANCE` ro [mm]; `RANGE:STATUS` ro; `TIMING:BUDGET` rw [ms].

Connection dependencies: Verify module identity, bus voltage, dependency default address, XSHUT/address-change support and optical target constraints.

Virtual acceptance: Known ranges with explicit timing budget and status. Out of range, low signal, status errors and bus loss must not retain fresh valid distance. Profiles `COMMON`, `I2C`; future fixture `vl53l0x_range_status.csv`.

Later physical acceptance: Compare suitable targets at measured distances; record ambient/target conditions and status.

Manual focus: Show mm/m units, timing budget and validity rather than constant reliable max range.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

### Environmental and inertial

<a id="case-25"></a>

#### 25 — DS18B20 temperature (P3c)

Source: 25.DS18B20温度传感器实验.ipynb · SHA-256 `68da5b5ade0ad91207c29849b029e3b30f696b6ca6e20d0a6fc02fa1a7cc4248`

Observed source settings: modprobe w1-gpio/w1-therm at import; scans all /sys/bus/w1/devices and keeps last nonmaster ID; t/1000.

Proposed PVs: `TEMP` ro [degC]; `SENSOR:ID` ro; `CRC:OK` ro.

Connection dependencies: Verify sensor type, parasite/externally powered topology, pull-up and explicitly selected unique sensor ID; GPIO overlay pin not given by notebook.

Virtual acceptance: Parse positive, negative and valid0C files with CRC metadata. Missing/short/bad CRC/unparsable payload gives invalid quality, never valid0C. Profiles `COMMON`, `ONEWIRE`; future fixture `w1_slave_valid_crc_bad_missing.txt`.

Later physical acceptance: Verify selected ID, compare steady temperatures with reference and reconnect the same device.

Manual focus: Document overlay setup as explicit installation step, CRC, unique identity and conversion cadence.

Static findings / pending audit: Import changes kernel state; CRC ignored; parse error returns0; arbitrary sensor selection, double read and busy loop.

<a id="case-27"></a>

#### 27 — DHT11 temperature/humidity (P3c)

Source: 27.湿度传感器检测实验.ipynb · SHA-256 `aef3bab5dd1fc25394c06f0a5c797e2ffb8bbcb55581dd92871c279abb37b672`

Observed source settings: adafruit_dht.DHT11(board.D17), interval2s; RuntimeError retried.

Proposed PVs: `TEMP` ro [degC]; `HUMIDITY` ro [%RH]; `READ:FAILURES` ro [count].

Connection dependencies: Verify DHT11 identity, supply/logic, pull-up and library timing support on exact Pi/OS.

Virtual acceptance: Valid temperature/humidity samples and transient-retry recovery. Checksum/timing error, impossible humidity and sample-too-fast requests retain invalid quality. Profiles `COMMON`; future fixture `dht11_success_runtime_error.jsonl`.

Later physical acceptance: Compare with reference under stable conditions using datasheet-based tolerances and observe disconnect recovery.

Manual focus: Explain minimum sample interval, retry counts and sample validity.

Static findings / pending audit: Exception handler references undefined dhtDevice instead of makerobo_dhtDevice; shutdown cleanup missing.

<a id="case-30"></a>

#### 30 — BMP280 pressure/temperature (P3d)

Source: 30.BMP280气压传感器实验.ipynb · SHA-256 `445c62172c316e03faa8b25ef67d6b1b3c7717ee0739be717718189e15983e7e`

Observed source settings: board.I2C(),explicit0x76; sea_level_pressure1013.25hPa;2s samples.

Proposed PVs: `TEMP` ro [degC]; `PRESSURE` ro [hPa]; `ALTITUDE:DERIVED` ro [m]; `SEA_LEVEL_PRESSURE` rw [hPa].

Connection dependencies: Verify BMP280 rather than BME280, address strap, bus voltage and pressure-port condition.

Virtual acceptance: Pressure changes with recalculated altitude and configurable reference pressure. Invalid pressure/reference, NACK and stale samples invalidate derived altitude. Profiles `COMMON`, `I2C`; future fixture `bmp280_pressure_reference.csv`.

Later physical acceptance: Compare pressure/temperature with a suitable reference at stable conditions; altitude remains derived.

Manual focus: Explain hPa conversion, reference atmosphere and altitude assumptions.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

<a id="case-31"></a>

#### 31 — MPU6050 acceleration/gyro (P3d)

Source: 31.MPU6050陀螺仪加速度传感器实验.ipynb · SHA-256 `8637c6e982312f561b4762a90c43a1bc8ab525561ebb7eaa99cca5cbdc9eea55`

Observed source settings: mpu6050(0x68), accel/gyro/temp,0.5s; units delegated to dependency.

Proposed PVs: `ACCEL:X` ro [m/s^2]; `ACCEL:Y` ro [m/s^2]; `ACCEL:Z` ro [m/s^2]; `GYRO:X` ro [deg/s]; `GYRO:Y` ro [deg/s]; `GYRO:Z` ro [deg/s]; `TEMP` ro [degC].

Connection dependencies: Verify address, axis orientation, full-scale configuration and dependency unit conversion; resolve address0x68 conflict with DS1307 before combined use.

Virtual acceptance: Static gravity vectors and controlled angular-rate traces; explicit units. Axis swap/sign, saturation, missing sample and bus errors. Profiles `COMMON`, `I2C`; future fixture `mpu6050_axes_stationary_rotation.csv`.

Later physical acceptance: Observe gravity response for labelled orientations and controlled rotation direction; calibrate bias separately.

Manual focus: Include board-to-world axes, library-unit check, bias and range; do not claim integrated position accuracy.

Static findings / pending audit: Exact library/version and configured full-scale/units not pinned by notebook.

Known conflict: case 31 and 32 both explicitly use 0x68. Separate bus, verified address change or multiplexer must be chosen before simultaneous wiring.

### Clock

<a id="case-32"></a>

#### 32 — DS1307 real-time clock (P3d)

Source: 32.DS1307实时时钟模块实验.ipynb · SHA-256 `91d4d9d15f2145ff45eaf89b2a74e5c5a89a320febae4adc52a3416c82ce56de`

Observed source settings: SDL_DS1307 bus1 address0x68; write_now() runs at top level; reads every10s.

Proposed PVs: `RTC:UTC` ro; `RTC:OFFSET` ro [s]; `RTC:SET:UTC` rw; `RTC:APPLY` wo; `RTC:SET:ACK` ro.

Connection dependencies: Verify backup cell/module, pull-up voltage and timezone convention; resolve MPU6050 address0x68 conflict.

Virtual acceptance: Read without writing; explicitly stage/apply a UTC set and verify readback. Invalid calendar/BCD, clock halt, battery-loss model and timezone offset errors; restart must not set clock. Profiles `COMMON`, `I2C`, `OUTPUT`; future fixture `rtc_rollover_bcd_invalid.json`.

Later physical acceptance: Record reference time, rollover, explicit set, drift interval and power-cycle retention.

Manual focus: Explain UTC/local display, explicit write operation, readback and backup behavior.

Static findings / pending audit: Import unconditionally writes the RTC; mixes local-time write/display and utcnow bookkeeping; private helper methods used.

Known conflict: case 31 and 32 both explicitly use 0x68. Separate bus, verified address change or multiplexer must be chosen before simultaneous wiring.

### Displays

<a id="case-29"></a>

#### 29 — I2C LCD1602 (P3d)

Source: 29.I2C LCD1602液晶显示实验.ipynb · SHA-256 `953d14dda6118bcccc32b329918301a1dae40e0d8cbc3342a9f85223066eba02`

Observed source settings: LCD1602 helper SMBus1, address0x27, backlight1,16-character rows, source scroll0.8s.

Proposed PVs: `TEXT:ROW1` rw; `TEXT:ROW2` rw; `CLEAR` wo; `TEXT:ACK` ro; `SCROLL:PERIOD` rw [s].

Connection dependencies: Verify backpack chip/address/voltage, pull-up rail, LCD contrast and character ROM; do not assume Chinese glyph support.

Virtual acceptance: Write both rows, clear and scroll deterministic text with defined padding. Overlength/non-supported characters, NACK and bus recovery; define reject/truncate policy. Profiles `COMMON`, `I2C`, `DISPLAY`, `OUTPUT`; future fixture `lcd_rows_ascii_and_errors.json`.

Later physical acceptance: Operator observes text/backlight and clear; I2C ACK is not proof of visible characters.

Manual focus: Show row/column limits, character encoding and physical observation field.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

<a id="case-40"></a>

#### 40 — Two HT16K33 16x8 matrix backpacks (P3d)

Source: 40.16X16点阵模块显示实验.ipynb · SHA-256 `e0eb7678497158cb3acad503cfc30a18125d15f2fe444e865c8d9ff443052285`

Observed source settings: Two MatrixBackpack16x8; first dependency-default address,second0x71; source refers undefined display;0.5s shifts;local image assets.

Proposed PVs: `FRAME:SET` rw [bit]; `BRIGHTNESS` rw [%]; `BLINK:RATE` rw [Hz]; `CLEAR` wo; `FRAME:ACK` ro.

Connection dependencies: Verify two-board geometry/orientation, both addresses, voltage and current; identify image assets/licence and actual assembled16x16 arrangement.

Virtual acceptance: Generated test pattern, both halves, controlled shift, brightness and clear. Wrong frame shape, missing asset, one-board NACK and invalid brightness/blink. Profiles `COMMON`, `I2C`, `DISPLAY`, `OUTPUT`; future fixture `matrix_generated_checkerboard_and_rows.json`.

Later physical acceptance: Observe row/column orientation, both displays, brightness and clear; save physical image as observation.

Manual focus: Provide editable pixel map and generated patterns, asset manifest and visual acceptance sheet.

Static findings / pending audit: Undefined display variable; notebook prose unrelated; title16x16 versus two16x8 needs assembly verification; external images required.

### Optical teaching sensor

<a id="case-38"></a>

#### 38 — MAX30102 optical pulse teaching sensor (P3e)

Source: 38.MAX30120脉搏血氧及心率传感器实验.ipynb · SHA-256 `3aec8647580c706d83720672a6e0c12e8b24375ee2d801490fa758a57d62b4c1`

Observed source settings: Title MAX30120 but helper MAX30102 bus1 addr0x57;15s run;100-sample window; hrcalc25Hz assumption, device100Hz/average4 configuration.

Proposed PVs: `PPG:RED` ro [count]; `PPG:IR` ro [count]; `HEART_RATE:DEMO` ro [beat/min]; `SPO2:DEMO` ro [%]; `HR:VALID` ro; `SPO2:VALID` ro; `RUN:DURATION` rw [s]; `ACQ:STOP` wo.

Connection dependencies: Resolve exact chip/model, power/logic and sample-rate/averaging correspondence; LED register limits need model-specific approval.

Virtual acceptance: Use synthetic PPG with known period; preserve raw arrays and validity of each derived teaching metric. No finger, saturation, short window, invalid algorithm flags, FIFO overflow and thread exception; shutdown must join or report failure. Profiles `COMMON`, `I2C`; future fixture `synthetic_ppg_25hz_valid_invalid.csv`.

Later physical acceptance: Verify identity and raw optical response; compare only educational waveform repeatability; no medical accuracy acceptance.

Manual focus: Explain sample clock/window, two validity flags, raw versus derived outputs and educational scope.

Static findings / pending audit: MAX30120/MAX30102 naming mismatch; helper prints SpO2 without using valid_spo2; thread errors and timeout join are not surfaced robustly.

### Motion

<a id="case-35"></a>

#### 35 — DC motor / fan (P4b)

Source: 35.直流电机风扇模块实验.ipynb · SHA-256 `6bcdb927ff698a45f8435856886a69e1a15c218ff4421ef080e4e40201497dd7`

Observed source settings: Motor forward17/backward18/enable19; forward/STOP/reverse/STOP each5s.

Proposed PVs: `SPEED:SET` rw [%]; `SPEED:ACK` ro [%]; `DIRECTION` ro; `RAMP:TIME` rw [s].

Connection dependencies: Verify driver topology, motor/supply rating, common ground, protection, enable polarity and reversal behavior; GPIO cannot drive the motor directly.

Virtual acceptance: Bounded ramp, stop and reversal with explicit dead time. Reject speed beyond bounds, conflicting direction and re-enable on reconnect; stalled-rotor model is explicit. Profiles `COMMON`, `MOTION`, `OUTPUT`; future fixture `fan_speed_ramp_reversal_stop.json`.

Later physical acceptance: Observe rotation direction and stop; measure supply/current as approved; RPM requires added tachometer rather than command echo.

Manual focus: Show power/logic separation, reversal interlock, output ramp and absent speed measurement.

Static findings / pending audit: No additional defect established in this static pass; this is not a correctness certificate.

<a id="case-36"></a>

#### 36 — Geared stepper motor (P4b)

Source: 36.步进电机驱动模块实验.ipynb · SHA-256 `fa371c96b34aaef80aba6d70a16d2b4def9e61e362efac107baf4b0f3c8d8ec3`

Observed source settings: Pins17/18/19/20; source300rpm,32 internal steps*64 reduction=2048 requested output steps; helper blocks in step().

Proposed PVs: `SPEED:SET` rw [rpm]; `MOVE:STEPS` rw [step]; `MOVE:START` wo; `STEPS:COMMANDED` ro [step]; `BUSY` ro.

Connection dependencies: Verify motor/driver, coil order, gearing and achievable step rate; separately define stop coil-hold/de-energize policy; add limits/home only with actual hardware.

Virtual acceptance: Finite forward/reverse steps with bounded cancellation and logged commanded count. Zero/negative/overspeed, excessive move length, stop during move and model missed steps; no inferred actual position. Profiles `COMMON`, `MOTION`, `OUTPUT`; future fixture `stepper_moves_cancel_missed_steps.json`.

Later physical acceptance: Observe known finite moves/direction and stop latency; verify gear ratio independently; measured position needs encoder/reference.

Manual focus: Explain requested versus physical steps, gear approximation, bounded moves and coil policy.

Static findings / pending audit: Infinite repeated moves; no motor cleanup; helper blocks without cancel; direction labels/sign and300rpm need verification.

### Integrated lesson

<a id="case-41"></a>

#### 41 — Integrated temperature teaching system (P4c)

Source: 41.综合案例-智能温度测量系统.ipynb · SHA-256 `c72c5083937f30a9b13bef45aac8134477f817ffc1c9e933475fc11bc700f459`

Observed source settings: DS18B20 ID discovery, ADC0/1/2 joystick, RGB17/18/19,buzzer20 active-low; low29C/high31C;source accepts-20..100C.

Proposed PVs: `TEMP` ro [degC]; `TEMP:LOW` rw [degC]; `TEMP:HIGH` rw [degC]; `BAND:STATE` ro; `JOYSTICK:STATE` ro; `RGB:ACK` ro [%]; `BUZZER:ACK` ro; `BUZZER:MUTE` wo.

Connection dependencies: Create dedicated combined pin/bus allocation, explicit sensor ID and supply budget; verify ADC chip-select and 1-wire GPIO against RGB/buzzer.

Virtual acceptance: Temperature below/in/above band; atomic LOW<HIGH edits, joystick changes and responsive mute/stop. Threshold inversion/equality, invalid/stale temperature, repeated joystick hold, missing devices and stop during beep. Profiles `COMMON`, `ADC`, `ONEWIRE`, `OUTPUT`; future fixture `integrated_temp_bands_joystick_faults.jsonl`.

Later physical acceptance: First commission each module separately, then combined supply/wiring; observe all bands and fault indication with reference temperature.

Manual focus: Show state diagram, threshold transaction, faults versus temperature band, independent buzzer mute and combined wiring.

Static findings / pending audit: Pressed versus pressed makes exit unreachable; threshold branch checks adjust opposite limits inconsistently; invalid1000 sentinel/CRC ignored; blocking beeps delay control; buzzer cleanup absent.

## Remaining gaps before implementation

Exact purchased BOM and board revisions; case 3; source/dependency licences; six helper-module full audit; alternate examples diff; bounded driver timing; model-specific operating limits; exact pin/voltage diagrams; approved physical tolerances. The accompanying project plan schedules these gates.
