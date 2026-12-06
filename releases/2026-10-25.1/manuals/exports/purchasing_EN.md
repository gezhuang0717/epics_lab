# Laboratory equipment, connections and supplier guide

Manual edition 2026-10-25.1. This edition is a source-audited future-integration guide. Actual isolated tests, exported-page review and physical commissioning are independent evidence classes.

## Buy for a defined experiment

Delivery destinations are Finland and China. Existing exact device models, budget and first physical subsystem are still unknown. Inventory the purchased kit and equipment before ordering. The minimum learning bench is one identified input and one low-energy output with a current-limited supply and independent meter; reuse compatible owned equipment. A future full laboratory needs a separately approved BOM.

## Choose in this order

1. Complete an identity/photo inventory: manufacturer, full article number/suffix, revision, serial, firmware, supplied cables, manuals and current ownership. A library filename or historical Ready status is not proof of ownership.

2. Choose the first learning result: WAGO voltage/switch fixture, identified serial gauge, bench supply or other bounded family. Specify signal type/range, channel count, update rate, quality and stop state.

3. Ask the manufacturer or confirmed regional distributor for one complete compatible package, including controller, terminals, field feeds, end module, service cable/software, connectors, enclosure and test load.

4. Resolve every conditional item below before converting a quote into an order. No purchase, contact message or price comparison was performed by this guide.

## Finland and China quotation sheet

| Question | Record separately for each destination |
|---|---|
| Delivery | Destination Finland or China, delivery address, required date and local support contact |
| Exact configuration | Full model/suffix/revision, module order, signal ranges, channels and included accessories |
| Electrical compatibility | Manufacturer-approved input power/plug, system/field24V budget, isolation and enclosure; no mains rating assumed |
| Commercial terms | Currency, tax/shipping/import handling, quote validity, warranty and local repair; ask the seller to confirm |
| Software and protocol | Required licences, firmware, diagnostic cable, SDK/runtime and supported protocol documentation |
| Acceptance | Factory evidence plus the chosen local low-energy commissioning plan and return/repair procedure |

## Official company and product links

Links below were checked for the stated identity/specification scope on 2026-10-25. A product page is not confirmation of stock, price, suitability for a particular load or regional distribution rights. Follow the official country selector or ask the manufacturer to identify its current Finland/China sales channel.

## WAGO · 750-362

Candidate future process-I/O head

Specification checked: Modbus TCP fieldbus coupler, 4th generation

Selection condition: Confirm existing head first; not an approved drop-in replacement for legacy750-352. Verify firmware, terminal support and process image.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/global/i-o-systems/fieldbus-coupler-modbus-tcp/p/750-362)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 750-430

Switch/limit teaching inputs

Specification checked: 8 digital inputs,24VDC,3ms

Selection condition: 24V input needs rated sensor/contact wiring; never connect directly to Pi3.3V GPIO.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/global/i-o-systems/8-channel-digital-input/p/750-430)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 750-530

Low-energy indicator/driver requests

Specification checked: 8 digital outputs,24VDC,0.5A

Selection condition: Check per-channel and total load, protection, suppression and separate supply; not a safety relay.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/global/i-o-systems/8-channel-digital-output/p/750-530)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 750-468

Voltage monitor teaching input

Specification checked: 4 analog inputs,0..10V,single-ended

Selection condition: This is not an RTD module. Confirm common reference and raw encoding.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/us/controllers-bus-couplers-i-o/4-channel-analog-input/p/750-468)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 750-559

Bench setpoint into a meter/dummy input

Specification checked: 4 analog outputs,0..10V

Selection condition: Validate range/scale and meter readback; do not connect a high-voltage supply for the first lesson.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/global/i-o-systems/4-channel-analog-output/p/750-559)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 750-461

Optional temperature sensor input

Specification checked: 2 analog inputs for Pt100/RTD

Selection condition: Exact suffix matters: Pt100/Pt1000 and status encoding differ. Match probe and2/3/4wire support.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/global/i-o-systems/2-channel-analog-input/p/750-461)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 750-517

Optional isolated low-energy contact

Specification checked: 2 changeover relay outputs,AC250V,1A

Selection condition: 1A rating is not16A. Apply exact load category and independent isolation/protection.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/global/i-o-systems/2-channel-relay-output/p/750-517)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 750-600

Required stack termination

Specification checked: End module for I/O stack

Selection condition: Include the correct end module and complete ordered terminal list.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/us/controllers-bus-couplers-i-o/end-module/p/750-600)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO · 787-722

Optional engineered cabinet power

Specification checked: Eco power supply,24VDC,5A output

Selection condition: Mains installation requires appropriate enclosure, protection and competent installation. For beginner bench prefer approved enclosed current-limited24V supply.750-602 is passive field feed, not an AC/DC supply.

Quantity basis: One only if required by verified bench design

[Official company](https://www.wago.com/) · [Official product](https://www.wago.com/global/power-supply-modules/power-supply/p/787-722)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## Moxa · NPort5150

Optional Ethernet/serial bridge

Specification checked: RS232/422/485 serial device server

Selection condition: Choose transparent TCP server mode and exact serial settings/cable; verify installed bridge first. True RS232 is not TTL UART.

Quantity basis: One only if required by verified bench design

[Official company](https://www.moxa.com/) · [Official product](https://www.moxa.com/en/products/industrial-edge-connectivity/serial-device-servers/general-device-servers/nport-5100-series/nport-5150)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## RBD Instruments · 9103 variants

Optional current measurement

Specification checked: USB controlled picoammeter family; bias/HV variants differ

Selection condition: Identify exact model and floating/bias capability, guard cable and calibration before quote. Filename teslameter does not identify a magnetic sensor.

Quantity basis: One only if required by verified bench design

[Official company](https://www.rbdinstruments.com/) · [Official product](https://www.rbdinstruments.com/products/picoammeter.html)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## iseg · EHS family

Later engineered HV branch

Specification checked: Multi-channel high-voltage module family

Selection condition: Quote only after voltage/polarity/current/channel count, compatible crate/controller, connector and independent interlock are specified.

Quantity basis: No beginner purchase; per approved experiment design

[Official company](https://iseg-hv.com/) · [Official product](https://iseg-hv.com/en/products/detail/EHS)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## Spellman · MPS family

Later analog-programmed HV branch

Specification checked: 10W high-voltage module family; model/options determine interfaces

Selection condition: Exact polarity/rating/options change wiring; reference legacy map is not purchase approval. Independent inhibited output required.

Quantity basis: No beginner purchase; per approved experiment design

[Official company](https://www.spellmanhv.com/) · [Official product](https://www.spellmanhv.com/-/media/en/Products/MPS.pdf)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WIENER · MPOD system

Optional nativeEPICS/SNMP crate branch

Specification checked: Modular low/high-voltage crate family with controller options

Selection condition: Match crate/backplane/module/controller/connector; confirm actual nativeIOC orSNMP options before buying.

Quantity basis: No beginner purchase; per approved experiment design

[Official company](https://www.wiener-d.com/) · [Official product](https://www.wiener-d.com/power-supplies/mpod-lv-hv/)

Verification scope: Official product page checked 2026-10-25; no price, availability or installed-device compatibility verified

## WAGO package requirements

Confirm an Ethernet coupler versus programmable controller; exact software support differs. Specify the ordered terminal list with full suffixes and optional status/control bytes. Calculate head-station/system current and field/coil load separately, with supply feeds, fusing, jumper continuity, common/shield and isolation. A 750-602 candidate distributes external 24 V field power; it is not an AC/DC converter.

750-468 is voltage input, not RTD. A 750-461 suffix must match Pt100/Pt1000 and 2/3 wire. A 750-517 is not the 16 A relay claimed in an old manual; select contact/load category and inrush from the exact datasheet. No mains-switching circuit is approved here. Confirm diagnostics entitlement and compatible service cable instead of assuming free software.

## Family-specific conditional shopping

RF: exact generator/channel count, VXI-11/GPIB support, amplitude definition, impedance, trigger levels and rated dummy termination.

Vacuum: pump and controller separately, compatible gauge/head, flange, backing, pressure range, gas dependence, cables and actual serial/analog protocol. A successor model does not inherit an old instrument profile.

Current measurement: input floor/range, guarding, compliance, bias and actual RS232/GPIB/Ethernet interface; a picoammeter file under teslameter does not identify a magnetic-field probe.

HV: crate, controller and modules must form a compatible set with specified channel count, polarity, voltage/current/power, ripple/ramp, connector/cable and hardware interlock. Native SNMP/CAN/iCS/SCPI support is model/controller-specific.

Motion/gas/grounding hammer: actuator force/stroke, sensors, fail-state, supply and independently designed protection are separate requirements; no software family table is a complete mechanical or safety specification.

## Editable inventory, BOM and connection records

Use these project-local records before an order or connection:

- [BOM_REQUIREMENTS.csv](<../../integration/reference/BOM_REQUIREMENTS.csv>)
- [CONNECTION_WORKSHEET.csv](<../../integration/reference/CONNECTION_WORKSHEET.csv>)
- [OFFICIAL_PRODUCTS.json](<../../integration/OFFICIAL_PRODUCTS.json>)

All quantities remain conditional except the chosen minimum learning fixture. Existing hardware is UNVERIFIED until its identity and accessory list are recorded. Physical acceptance remains NOT PERFORMED.

## Source and update record

Manual ID: `purchasing`. Full inputs and SHA-256 are recorded in the integration manual catalogue. Rebuild after any source, dependency or evidence change.

[Integration catalogue](<../../integration/MANUAL_CATALOGUE.json>) · [Source audit](<../../integration/SERVER_SOURCE_INVENTORY.json>)
