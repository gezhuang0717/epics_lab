# Start Here: first saved experiment

Manual edition 2026-10-25.1. This is a simulator learning and reference manual. Actual IOC/client checks, document rendering and physical commissioning have separate evidence; consult the current handoff and validation records. Synthetic model observations and ACK values are not independent physical measurements.

## Make your first saved experiment

1. On this Mac, keep PSSD connected. In Finder press Command Shift G and open the following directory. Double-click **Start_Lab_Studio.command** and keep its Terminal window open.

   ```text
   /Volumes/PSSD/codex/epics/releases/2026-10-25.1
   ```
2. In the Studio sidebar select the vacuum project. Choose **Quick preview** for the first run. Read its purpose and initial-state note. Quick preview shortens observation time; it uses the same plant equations and gains as Full experiment.
3. Click **Start simulation**. Wait for **SIM**, connected data, and fresh source values. Opening the program alone does not start the IOC.
4. Click **Enable outputs**, then **Run experiment**. Follow the current phase and plot: pump down, leak, leak recovery, admitted gas, gas recovery. Do not edit Manual controls during a guided run.
5. Wait for the experiment to reach its terminal state. Read any failed phase or stop acknowledgement before calling the run complete. The nominal holds exclude connection, acknowledgement, and settling time.
6. Click **Save experiment**, then **Open report**. Record the exact saved directory displayed by the program. In the report find project ID, profile, phase observations, plots, measured simulator samples, and final state. A save error is not a saved result.
7. Click **STOP all**, wait for disabled outputs and stop acknowledgement, then stop the simulation from the program. Open the saved report again. The report is a read-only record and sends no commands.

If data is already stale, a second instance owns the ports, or a phase reports a failure, use Troubleshooting below. Preserve the failure record. Try Full experiment only after you can find and reopen your first result.

## LED and button foundation

Aim for 5–10 minutes on this Mac. This is an estimated learning time, not a measured first-user result.
You will set two virtual LEDs, count one button press, save a report and stop the experiment.
You do not need to read the full handbook, understand Python or connect any electronics first.

### Start here

The website is your reading guide. The separate desktop window runs the virtual experiment.
Clicking a lesson link in the website does not start a simulation.
This Mac already has the project dependencies installed. Keep the PSSD drive connected.
Use this release, `2026-10-25.1`; keep the earlier release as it is.

#### 1. Open the desktop — about one minute

**Do:** In Finder, press **Command–Shift–G**, paste the following folder and press Return:

```text
/Volumes/PSSD/codex/epics/releases/2026-10-25.1
```

Double-click **Start_First_Lesson.command**. A Terminal window may also appear; leave it open for now.
**Look for:** The EPICS Lab desktop and the lesson **L001**, combining cases **1** and **6**.
**If it does not appear:** Confirm the PSSD drive is mounted and the folder name matches. Use the Terminal fallback below if double-clicking fails.

#### 2. Start the virtual experiment — about one minute

**Do:** Keep **L001** selected and click **Start simulation** once. Allow a few seconds for connection.
**Look for:** **SIM** mode, connected/current data, two coloured LED circles and a large button count.
The count starts at **0** in a fresh simulation. The LEDs start inactive.
**If data is disconnected or stale:** Wait for a connection before continuing. Close a second training simulator if one is open; only one can use the training ports.

#### 3. Allow the virtual outputs — a few seconds

**Do:** Click **Enable outputs**.
**Look for:** The output state changes to enabled. The LED values remain zero until you request a setting.
**If it stays disabled:** Check that the simulation is connected. After a stop or restart, you must enable outputs again explicitly.

#### 4. Set the two LEDs — about one minute

**Do:** Click **Red 25%**, wait for its acknowledgement, then click **Green 75%**.
**Look for:** The red circle shows **25%** and the green circle **75%** in their **ACK** values.
The circles give a visual hint; use the numbers to compare the settings.
**If the ACK does not change:** Check enabled/connected status. A requested value alone does not show that the simulator accepted it.
If data becomes stale or disconnected, click **STOP**, stop/start the simulation, enable outputs and repeat this step.

#### 5. Count one press — about one minute

**Do:** Note the current large count. Click **Press + release once** once, then wait for the next update.
**Look for:** The count increases by **one**: normally **0 → 1**, or your noted count **N → N + 1**.
You do not need to hold down a key or connect a physical button.
**If the count does not increase:** Check that fresh connected data is arriving. Wait for the update before clicking again, so extra clicks do not confuse the result.
The on-screen checklist helps you see which first-lesson actions have been completed.

#### 6. Save and see your result — about two minutes

**Do:** While the LED acknowledgements still show **25% / 75%**, click **Save my first run** once.
**Look for:** A displayed full result-folder path. Now click **Open my result** to open the HTML report in your browser.
There is no folder-selection dialog. A new folder is created inside this release's `outputs` folder:

```text
/Volumes/PSSD/codex/epics/releases/2026-10-25.1/outputs/first-lesson-YYYYMMDD-HHMMSS-microseconds/
```

The date/time part is replaced by your actual save time. Use the exact path displayed in the desktop.
In the report, find the saved LED acknowledgements and button count. This is a saved record of simulation data.
**If the browser does not open:** Click **Open my result**, or use Finder's **Command–Shift–G** with the displayed folder path and double-click `report.html`.
**If saving reports an error:** Keep the desktop open, check that PSSD is available and has free space, then retry. Do not treat an error message as a saved result.

#### 7. Stop cleanly, then open the saved result — about one minute

**Do:** Click **STOP**. Wait for both LED acknowledgements to return to **0%** and outputs to become disabled.
Then click **Stop simulation**.
**Look for:** The virtual experiment stops; the result-folder path remains available.
Click **Open my result** to read the saved report again. Its recorded values remain the values saved in step 6.
**If an LED acknowledgement does not return to zero:** Check the connection/status message before claiming STOP was acknowledged. Stop the simulation and retain any error text.
Opening the report sends no device commands. The advanced **Reopen** action can load a saved folder for inspection later.

### Only now: what did you learn?

**EPICS** is a toolkit that lets control panels and experiment equipment exchange named values and commands.
A **PV** (process variable) is one named value, such as LED duty or button count. You can leave the **Advanced PV table** hidden for this lesson.
An **IOC** is the program serving those values and handling requests; here it serves virtual devices on this Mac.
**Duty** is the percentage of each repeating on/off cycle spent on. Here **25% / 75%** are simulated settings.
**ACK** means the simulated driver acknowledged the setting. It is not an independently measured physical brightness.
Your saved report demonstrates a local software experiment; no physical device was tested.

### If the launcher does not open

Open Terminal, paste these two lines together and press Return:

```sh
cd '/Volumes/PSSD/codex/epics/releases/2026-10-25.1'
../../runtime/py312/bin/python -B -m epics_lab run --config examples/first_lesson.json --desktop
```

Keep that Terminal window open while using the desktop. If it shows an error, retain the exact message.
“Address already in use” usually means another training instance owns the ports; close that instance before retrying.
If `epics_lab` cannot be found, check the `cd` path. If the Python file is absent, the project runtime is unavailable; a documentation page alone cannot run the experiment.

### What to try next

After L001, try **case 15: Potentiometer**, then **case 25: DS18B20 temperature**, then **case 12: ADC conversion module**.
Follow one case's guide at a time; the L001 percentage buttons belong to this first lesson.
These teach changing input, temperature with units/quality, then conversion of analogue input to numbers.
Move to hardware only after the exact board/module identity, supply, signal levels, wiring and bus allocation have been verified for that device.

### Three checks for yourself

1. Which two ACK numbers showed that your LED requests were accepted?
2. What was the count before and after one **Press + release once**?
3. Can you find your saved `report.html` and open it after stopping the simulation?

If you can answer these, you have completed your first virtual lesson. Keep the displayed result path with your notes.

## Choose the next manual

After saving one result, read Installation for another computer, Fundamentals for concepts, and the selected kit, laboratory or project manual for the next experiment. The complete compilation contains every topic, but it is a reference book rather than a prerequisite for your first run.

## Source and update record

Manual ID: `start-here`. Source hashes are recorded with this ID in [the catalogue](<../CATALOGUE.json>). Edit the listed maintained sources or code metadata and rebuild; generated manuals are not the authority for changing device behavior.

- `docs/content/FIRST_STEPS_EN.md`
- `docs/content/HANDBOOK_EN.md`
- `docs/content/STUDIO_SETUP_EN.md`
- `tools/manual_content.py`
