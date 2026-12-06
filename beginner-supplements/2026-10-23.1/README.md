# Beginner foundations supplement

## What is in it

Owner-requested expansion for readers starting from zero: EPICS, installation, terminal basics, voltage/current/ground, power versus signals, RX/TX/unknown RA labels, USB and other interfaces, Raspberry Pi setup, camera installation, troubleshooting and illustrated learning requirements.

- [English foundations manual](BASICS_EN.md)
- [中文基础手册](BASICS_ZH.md)
- [English web edition](BASICS_EN.html)
- [中文网页](BASICS_ZH.html)
- [English learning route](LEARNING_PATH_EN.html) / [中文学习路线](LEARNING_PATH_ZH.html)
- [English exercise cookbook](EXAMPLES_EN.html) / [中文练习手册](EXAMPLES_ZH.html): 96 practice cards, 12 locally executed offline examples, plus links to the existing 41 kit lessons (overlapping skills are not new experiments)
- [English resource directory](RESOURCES_EN.html) / [中文资源目录](RESOURCES_ZH.html): all three supplied lists, 210 distinct URLs, 17 official pages read; other entries remain reference only
- [Saved offline results](evidence/offline-20261023-r2/report.html) / [executed receipt](evidence/offline-20261023-r2/receipt.json)
- [Editable example source](examples/offline_practice.py), [curriculum data](CURRICULUM.json), [reference catalogue and source hashes](REFERENCE_CATALOGUE.json)
- [Validation and source record](VALIDATION.json)

These supplemental files are maintained separately so the main thread's working release, generated manuals, reviewed PDF/DOCX files and running services are not changed by this side conversation. Integration into those exports remains a main-task action. The English/Chinese Markdown is authored content; its camera instructions are source-checked guidance, not a record of installation on the owner's unverified hardware.

## How to use it

Read the English or Chinese edition in order. Start with the software-only lesson. Before any physical wiring, identify the exact board, module, power supply, connector and signal levels. Use the linked official documentation for the model-specific camera cable orientation. Existing simulator screenshot evidence is linked as a real software example; actual camera/board photographs remain to be captured from identified hardware.

Generate or refresh the HTML from this directory with the installed Pandoc:

```sh
pandoc BASICS_EN.md --standalone --toc --metadata lang=en --css assets/manual.css -o BASICS_EN.html
pandoc BASICS_ZH.md --standalone --toc --metadata lang=zh-CN --css assets/manual.css -o BASICS_ZH.html
```

Regenerate both reading directories and all eight HTML editions, then run static validation:

```sh
python3 -B tools/create_curriculum.py
python3 -B tools/build_learning_library.py
python3 -B tools/validate_supplement.py
```

The reference importer accepts the three original attachment paths as explicit arguments; the retained JSON allows later rendering without those private attachment paths. External repositories/tutorials are not bulk copied or executed. No installation, IOC startup, GPIO output, camera capture or hardware command was executed to author this supplement. Twelve bounded synthetic examples were executed locally. Source URLs, source hashes, commands and validation limits are recorded in `VALIDATION.json`.

## Why it works

The sequence connects vocabulary to a visible result: identify a component, understand its electrical/interface contract, perform a bounded step, compare the expected observation and save evidence. It separates supply voltage from logic voltage, a simulator acknowledgement from a measured result, and model-specific connectors from generic diagrams.
