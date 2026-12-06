import json
import queue
import signal
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

from PySide6.QtCore import QThread, QTimer, QUrl, Signal, Qt
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QApplication, QComboBox, QFileDialog, QGridLayout, QHBoxLayout, QLabel, QLineEdit, QMainWindow, QMessageBox, QPushButton, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget

from .catalogue import CASES, specs
from .client import Client
from .ioc import ROOT
from .recording import reopen, save_bundle


class Worker(QThread):
    updated = Signal(object)
    failed = Signal(str)

    def __init__(self, config):
        super().__init__()
        self.config = config
        self.selected = ["1", "6"]
        self.commands = queue.Queue()
        self.safety_commands = queue.Queue()
        self.selection_generation = 0
        self.running = True

    def prioritize_stops(self, cases):
        while True:
            try:
                self.commands.get_nowait()
            except queue.Empty:
                break
        for case_id in cases:
            if "STOP" in specs(case_id):
                self.safety_commands.put((case_id, "STOP", 1))

    def run(self):
        client = Client(self.config)
        try:
            while self.running:
                for _ in range(20):
                    if not self.running:
                        break
                    try:
                        case_id, suffix, value = self.safety_commands.get_nowait()
                    except queue.Empty:
                        try:
                            case_id, suffix, value = self.commands.get_nowait()
                        except queue.Empty:
                            break
                    try:
                        client.write(case_id, suffix, value)
                    except Exception as error:
                        self.failed.emit(f"{suffix}: {error}")
                if not self.running:
                    break
                try:
                    selection_generation = self.selection_generation
                    selected = list(self.selected)
                    values = client.snapshot(selected, cancelled=lambda: not self.running or not self.safety_commands.empty() or selection_generation != self.selection_generation)
                    self.updated.emit({"timestamp": time.time(), "values": values, "selection_generation": selection_generation})
                except Exception as error:
                    self.failed.emit(str(error))
                self.msleep(250)
        finally:
            client.close()


class Window(QMainWindow):
    def __init__(self, config, config_path=None):
        super().__init__()
        self.config = config
        self.config_path = config_path
        self.language = "en"
        self.worker = None
        self.process = None
        self.log_stream = None
        self.snapshots = []
        self.commands = []
        self.last_bundle = None
        self.start_generation = 0
        self.selection_generation = 0
        self.display_cases = []
        self.read_only = False
        self.client_error = None
        self.first_progress = set()
        self.button_baseline = None
        self.press_busy = False
        self.pulse_state = None
        self.pulse_token = 0
        self.pulse_baseline = 0
        self.setWindowTitle("EPICS · My first experiment / 我的第一个实验 · 2026-10-23.3")
        self.resize(1120, 820)
        container = QWidget()
        self.setCentralWidget(container)
        layout = QVBoxLayout(container)
        self.banner = QLabel("SIMULATION · localhost · hardware unverified / 模拟 · 本机 · 实物未验证")
        self.banner.setStyleSheet("font-size:19px;font-weight:700;padding:14px;background:#dcefe9;color:#16483a")
        layout.addWidget(self.banner)
        toolbar = QHBoxLayout()
        self.lesson = QComboBox()
        self.lesson.addItem("L001 · LED + button / LED 和按键", [case for case in ("1", "6") if case in config["cases"]])
        for case_id in config["cases"]:
            row = CASES[case_id]
            self.lesson.addItem(f"{case_id} · {row['title']['en']} / {row['title']['zh']}", [case_id])
        self.lesson.currentIndexChanged.connect(self.select_lesson)
        toolbar.addWidget(self.lesson, 1)
        self.start_button = QPushButton("Start simulation / 启动模拟")
        self.start_button.clicked.connect(self.start)
        toolbar.addWidget(self.start_button)
        self.language_button = QPushButton("中文 / English")
        self.language_button.clicked.connect(self.switch_language)
        toolbar.addWidget(self.language_button)
        layout.addLayout(toolbar)
        self.status = QLabel("Ready. Choose a lesson, then Start simulation. / 选择课程后启动模拟。")
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        self.first_panel = QWidget()
        first = QVBoxLayout(self.first_panel)
        first.addWidget(QLabel("<h2>1. Change a light → 2. Count a press → 3. Save your result<br>改变灯光 → 按键计数 → 保存结果</h2>"))
        self.next_step = QLabel("Click Start simulation above. No board or wires are needed. / 点击上方“启动模拟”，无需板卡或接线。")
        self.next_step.setWordWrap(True)
        self.next_step.setStyleSheet("font-size:16px;padding:12px;background:#fff1ce;color:#49380e")
        first.addWidget(self.next_step)
        instruments = QHBoxLayout()
        self.red_light = QLabel("RED / 红\n0%")
        self.green_light = QLabel("GREEN / 绿\n0%")
        for light in (self.red_light, self.green_light):
            light.setAlignment(Qt.AlignCenter)
            light.setFixedSize(115, 115)
            instruments.addWidget(light)
        self.button_count = QLabel("Button presses / 按键次数\n0")
        self.button_count.setAlignment(Qt.AlignCenter)
        self.button_count.setStyleSheet("font-size:24px;padding:12px;color:#183747")
        instruments.addWidget(self.button_count, 1)
        first.addLayout(instruments)
        quick = QHBoxLayout()
        self.red_button = QPushButton("Red 25% / 红灯 25%")
        self.red_button.clicked.connect(lambda: self.command("1", "RED:SET", 25))
        self.green_button = QPushButton("Green 75% / 绿灯 75%")
        self.green_button.clicked.connect(lambda: self.command("1", "GREEN:SET", 75))
        self.press_once_button = QPushButton("Press + release once / 按一下并松开")
        self.press_once_button.clicked.connect(self.press_once)
        for button in (self.red_button, self.green_button, self.press_once_button):
            button.setMinimumHeight(42)
            button.setEnabled(False)
            quick.addWidget(button)
        first.addLayout(quick)
        save_quick = QHBoxLayout()
        self.first_save_button = QPushButton("Save my first run / 保存我的第一次运行")
        self.first_save_button.clicked.connect(self.save_first_run)
        self.first_save_button.setEnabled(False)
        self.first_open_button = QPushButton("Open my result / 打开我的结果")
        self.first_open_button.clicked.connect(self.open_results)
        self.first_open_button.setEnabled(False)
        save_quick.addWidget(self.first_save_button)
        save_quick.addWidget(self.first_open_button)
        first.addLayout(save_quick)
        self.first_checks = QLabel("Start → Enable → Red → Green → Press → Save / 启动 → 使能 → 红 → 绿 → 按键 → 保存")
        self.first_checks.setWordWrap(True)
        first.addWidget(self.first_checks)
        note = QLabel("The circles illustrate accepted simulated duty values; they are not measured light brightness.\n圆圈表示模拟器接受的占空比，不是实测亮度。")
        note.setWordWrap(True)
        first.addWidget(note)
        layout.addWidget(self.first_panel)
        actions = QHBoxLayout()
        for text, method in (("Enable outputs / 使能", self.enable), ("Press / 按下", lambda: self.press(1)), ("Release / 松开", lambda: self.press(0)), ("STOP / 停止输出", self.stop_outputs), ("Stop simulation / 结束模拟", self.stop_simulation)):
            button = QPushButton(text)
            button.clicked.connect(method)
            if text.startswith("STOP"):
                button.setStyleSheet("background:#b33232;color:white;font-weight:bold;padding:8px")
            actions.addWidget(button)
        layout.addLayout(actions)
        self.advanced_button = QPushButton("Show advanced PV controls / 显示进阶 PV 控制")
        self.advanced_button.setCheckable(True)
        layout.addWidget(self.advanced_button)
        self.technical = QWidget()
        technical = QVBoxLayout(self.technical)
        self.advanced_button.toggled.connect(self.technical.setVisible)
        controls = QGridLayout()
        self.target = QComboBox()
        self.suffix = QComboBox()
        self.target.currentTextChanged.connect(self.populate_suffixes)
        self.value = QLineEdit("50")
        self.value.setPlaceholderText("Number, ASCII text or JSON byte array / 数值、文本或 JSON 数组")
        self.apply_button = QPushButton("Apply request / 发送请求")
        self.apply_button.clicked.connect(self.apply)
        controls.addWidget(QLabel("Case / 实验"), 0, 0)
        controls.addWidget(self.target, 0, 1)
        controls.addWidget(QLabel("PV suffix / 后缀"), 0, 2)
        controls.addWidget(self.suffix, 0, 3)
        controls.addWidget(self.value, 1, 0, 1, 3)
        controls.addWidget(self.apply_button, 1, 3)
        technical.addLayout(controls)
        faults = QHBoxLayout()
        self.fault = QComboBox()
        self.fault.addItems(["normal", "disconnect", "freeze", "malformed"])
        self.fault.currentTextChanged.connect(self.inject_fault)
        faults.addWidget(QLabel("Synthetic fault / 模拟故障"))
        faults.addWidget(self.fault)
        self.indicator = QLabel("LED requests and driver acknowledgements appear in the table. / 下表区分请求与驱动确认。")
        faults.addWidget(self.indicator, 1)
        technical.addLayout(faults)
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["Case / 实验", "PV suffix / 后缀", "Value / 数值", "Unit / 单位", "Access / 读写"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setColumnWidth(1, 245)
        self.table.setColumnWidth(2, 410)
        technical.addWidget(self.table, 1)
        layout.addWidget(self.technical, 1)
        saving = QHBoxLayout()
        for text, method in (("Save run / 保存", self.save), ("Open results / 打开结果", self.open_results), ("Reopen run / 重开记录", self.reopen_run), ("Guide / 手册", self.open_guide)):
            button = QPushButton(text)
            button.clicked.connect(method)
            saving.addWidget(button)
        layout.addLayout(saving)
        self.path_label = QLabel(f"Results / 结果: {ROOT / 'outputs'}")
        self.path_label.setWordWrap(True)
        self.path_label.setTextInteractionFlags(__import__("PySide6.QtCore", fromlist=["Qt"]).Qt.TextSelectableByMouse)
        layout.addWidget(self.path_label)
        self.select_lesson()
        self.paint_lights(0, 0)

    def selected(self):
        return self.lesson.currentData() or self.config["cases"][:1]

    def select_lesson(self):
        selected = self.selected()
        if self.worker and self.display_cases != selected:
            self.stop_outputs()
        self.selection_generation += 1
        self.display_cases = list(selected)
        self.target.clear()
        self.target.addItems(selected)
        if self.worker:
            self.worker.selected = selected
            self.worker.selection_generation = self.selection_generation
        self.press_busy = False
        self.pulse_state = None
        self.pulse_token += 1
        self.client_error = None
        self.snapshots = []
        self.commands = []
        first_lesson = set(selected) == {"1", "6"}
        self.first_panel.setVisible(first_lesson)
        self.advanced_button.setChecked(not first_lesson)
        self.technical.setVisible(not first_lesson)

    def paint_lights(self, red, green):
        for label, value, color, name in ((self.red_light, red, (210, 44, 52), "RED / 红"), (self.green_light, green, (20, 144, 75), "GREEN / 绿")):
            level = max(0, min(100, value)) / 100
            rgb = tuple(round(238 + (component - 238) * level) for component in color)
            label.setText(f"{name}\n{value:.0f}% ACK")
            label.setStyleSheet(f"border-radius:56px;border:3px solid #b5c3ca;background:rgb{rgb};font-size:19px;font-weight:700;color:#122d3b")

    def press_once(self):
        if not self.worker or self.press_busy:
            return
        if not self.snapshots or self.snapshots[-1]["values"].get("6", {}).get("BUTTON:STATE") != 0:
            self.next_step.setText("Wait for the button to be released / 等待按键恢复松开状态")
            return
        self.press_busy = True
        self.pulse_state = "pressing"
        self.pulse_baseline = int(self.snapshots[-1]["values"]["6"]["EVENT:COUNT"])
        self.pulse_token += 1
        token = self.pulse_token
        self.press_once_button.setEnabled(False)
        generation = self.start_generation
        self.press(1)
        def timeout():
            if generation == self.start_generation and token == self.pulse_token and self.press_busy:
                self.press(0)
                self.press_busy = False
                self.pulse_state = None
                self.status.setText("Button response timed out; release requested. Check connection. / 按键响应超时；已请求松开，请检查连接。")
        QTimer.singleShot(8000, timeout)

    def save_first_run(self):
        destination = ROOT / "outputs" / datetime.now().strftime("first-lesson-%Y%m%d-%H%M%S-%f")
        try:
            self.save_to(destination)
            self.first_progress.add("Save")
            self.first_snapshot(self.snapshots[-1])
        except Exception as error:
            QMessageBox.warning(self, "Recording failed / 保存失败", str(error))

    def populate_suffixes(self):
        case_id = self.target.currentText()
        self.suffix.clear()
        if case_id:
            self.suffix.addItems([suffix for suffix, spec in specs(case_id).items() if spec["access"] != "ro"])
            if "RED:SET" in specs(case_id):
                self.suffix.setCurrentText("RED:SET")

    def switch_language(self):
        self.language = "zh" if self.language == "en" else "en"
        self.status.setText("语言已切换。手册将在同一课程打开。" if self.language == "zh" else "Language changed. Guide opens the same lesson.")

    def start(self):
        if self.worker:
            return
        self.first_progress.clear()
        self.button_baseline = None
        self.press_busy = False
        self.pulse_state = None
        self.pulse_token += 1
        self.snapshots = []
        self.commands = []
        self.last_bundle = None
        self.read_only = False
        self.client_error = None
        self.first_open_button.setEnabled(False)
        runtime = ROOT / ".runtime"
        runtime.mkdir(exist_ok=True)
        active = runtime / "desktop-config.json"
        active.write_text(json.dumps(self.config, indent=2))
        self.log_stream = (runtime / "desktop-ioc.log").open("a")
        self.process = subprocess.Popen([sys.executable, "-B", "-m", "epics_lab", "run", "--config", str(active)], cwd=ROOT, stdout=self.log_stream, stderr=self.log_stream)
        self.start_generation += 1
        generation = self.start_generation
        self.start_button.setEnabled(False)
        self.status.setText("Starting local IOC… / 正在启动本机 IOC…")
        QTimer.singleShot(1200, lambda: self.begin_worker(generation))

    def begin_worker(self, generation):
        if not self.process or self.worker or generation != self.start_generation:
            return
        if self.process.poll() is not None:
            self.status.setText(f"IOC start failed. See {ROOT / '.runtime/desktop-ioc.log'}")
            self.start_button.setEnabled(True)
            return
        self.worker = Worker(self.config)
        self.worker.selected = self.selected()
        self.worker.selection_generation = self.selection_generation
        self.worker.updated.connect(lambda snapshot: self.update_values(snapshot) if generation == self.start_generation and self.worker else None)
        self.worker.failed.connect(lambda message: self.worker_failed(message) if generation == self.start_generation and self.worker else None)
        self.worker.start()

    def worker_failed(self, message):
        self.client_error = str(message)
        self.status.setText("Connection/request error; retained values are history / 连接或请求错误，保留值为历史: " + str(message)[:200])

    def command(self, case_id, suffix, value):
        if not self.worker:
            self.status.setText("Start simulation first / 请先启动模拟")
            return
        if self.read_only or (self.client_error and suffix not in ("STOP", "SIM:FAULT")):
            self.status.setText("Restore live fresh data before requests; STOP remains available / 请先恢复实时新数据；STOP 仍可用")
            return
        if suffix not in ("STOP", "SIM:FAULT"):
            try:
                if not self.snapshots:
                    raise TimeoutError("Wait for a source sample / 请等待来源采样")
                Client.validate_freshness(self.snapshots[-1]["values"])
            except TimeoutError as error:
                self.worker_failed(str(error))
                return
        if suffix == "STOP" and value:
            self.worker.prioritize_stops([case_id])
        else:
            self.worker.commands.put((case_id, suffix, value))
        self.commands.append({"timestamp": time.time(), "case_id": case_id, "suffix": suffix, "value": value, "state": "requested", "evidence_class": "UI_IOC_CLIENT_SIM"})

    def enable(self):
        for case_id in self.selected():
            if "ENABLE" in specs(case_id):
                self.command(case_id, "ENABLE", 1)

    def press(self, value):
        self.command("6" if "6" in self.selected() else self.target.currentText(), "SIM:PRESS", value)

    def stop_outputs(self):
        if not self.worker:
            return
        self.worker.prioritize_stops(self.config["cases"])
        for case_id in self.config["cases"]:
            if "STOP" in specs(case_id):
                self.commands.append({"timestamp": time.time(), "case_id": case_id, "suffix": "STOP", "value": 1, "state": "priority_requested", "evidence_class": "UI_IOC_CLIENT_SIM"})

    def inject_fault(self, fault):
        for case_id in self.selected():
            self.command(case_id, "SIM:FAULT", fault)

    def apply(self):
        suffix = self.suffix.currentText()
        case_id = self.target.currentText()
        text = self.value.text()
        try:
            value = text if specs(case_id)[suffix]["type"] == "string" else json.loads(text)
            self.command(case_id, suffix, value)
        except (ValueError, KeyError) as error:
            self.status.setText(str(error))

    def update_values(self, snapshot):
        if self.read_only or snapshot.get("selection_generation", self.selection_generation) != self.selection_generation or set(snapshot["values"]) != set(self.selected()):
            return
        self.client_error = None
        self.snapshots.append(snapshot)
        self.snapshots = self.snapshots[-10000:]
        self.show_snapshot(snapshot)
        qualities = ", ".join(f"{case_id}: {values['QUALITY']}" for case_id, values in snapshot["values"].items())
        self.status.setText(f"SIM · {qualities} · {len(self.snapshots)} snapshots / 采样记录")
        if "1" in snapshot["values"]:
            led = snapshot["values"]["1"]
            count = snapshot["values"].get("6", {}).get("EVENT:COUNT", "—")
            self.indicator.setText(f"LED ACK · red / 红 {led['RED:ACK']:.1f}% · green / 绿 {led['GREEN:ACK']:.1f}% · button count / 按键计数 {count}")
        else:
            self.indicator.setText("SIM values · acknowledgements are synthetic / 模拟数值与合成确认")

    def first_snapshot(self, snapshot):
        values = snapshot["values"]
        if "1" not in values or "6" not in values:
            return
        led, button = values["1"], values["6"]
        self.paint_lights(led["RED:ACK"], led["GREEN:ACK"])
        count = int(button["EVENT:COUNT"])
        self.button_count.setText(f"Button presses / 按键次数\n{count}")
        live = bool(self.worker) and led["QUALITY"] == "GOOD" and button["QUALITY"] == "GOOD"
        if live and self.pulse_state == "pressing" and button["BUTTON:STATE"] == 1 and count > self.pulse_baseline:
            # Release only after the sampled press is visible, not after a
            # fixed UI delay that can expire before a queued CA write arrives.
            self.pulse_state = "releasing"
            self.press(0)
        elif live and self.pulse_state == "releasing" and button["BUTTON:STATE"] == 0:
            self.pulse_state = None
            self.press_busy = False
            self.pulse_token += 1
        for control in (self.red_button, self.green_button):
            control.setEnabled(live and bool(led["ENABLED"]))
        self.press_once_button.setEnabled(live and not self.press_busy and button["BUTTON:STATE"] == 0)
        self.first_save_button.setEnabled(live)
        if not live:
            return
        if self.button_baseline is None:
            self.button_baseline = count
        self.first_progress.add("Start")
        if led["ENABLED"]:
            self.first_progress.add("Enable")
        if led["RED:ACK"] == 25:
            self.first_progress.add("Red")
        if led["GREEN:ACK"] == 75:
            self.first_progress.add("Green")
        if count > self.button_baseline:
            self.first_progress.add("Press")
        ordered = ("Start", "Enable", "Red", "Green", "Press", "Save")
        self.first_checks.setText("   ".join(("✓ " if step in self.first_progress else "○ ") + step for step in ordered))
        directions = {
            "Enable": "Click Enable outputs below. / 点击下方“使能”。",
            "Red": "Click Red 25%. The red circle should show 25%. / 点击“红灯 25%”，观察红圈数值。",
            "Green": "Click Green 75%. Compare the two simulated levels. / 点击“绿灯 75%”，比较两个模拟值。",
            "Press": "Click Press + release once. Watch the count increase by one. / 点击“按一下并松开”，观察计数加一。",
            "Save": "Click Save my first run. No folder selection is needed. / 点击“保存我的第一次运行”，无需选择文件夹。",
        }
        remaining = next((step for step in ordered if step not in self.first_progress), None)
        self.next_step.setText(directions.get(remaining, "Click Open my result, then STOP and Stop simulation. / 打开结果，然后停止输出并结束模拟。"))

    def show_snapshot(self, snapshot):
        self.first_snapshot(snapshot)
        entries = [(case_id, suffix, value) for case_id, values in snapshot["values"].items() for suffix, value in values.items()]
        self.table.setRowCount(len(entries))
        for row, (case_id, suffix, value) in enumerate(entries):
            spec = specs(case_id)[suffix]
            for column, text in enumerate((case_id, suffix, str(value), spec.get("unit", ""), spec["access"])):
                item = QTableWidgetItem(text)
                item.setToolTip(text)
                self.table.setItem(row, column, item)

    def save_to(self, path):
        if self.read_only:
            raise ValueError("Read-only record; start a new simulation before saving / 只读记录，请启动新模拟后再保存")
        if not self.snapshots:
            raise ValueError("No samples to save / 尚无采样")
        self.last_bundle = save_bundle(path, self.config, self.snapshots, self.commands)
        self.path_label.setText(f"Saved / 已保存: {self.last_bundle}")
        self.first_open_button.setEnabled(True)
        return self.last_bundle

    def save(self):
        default = ROOT / "outputs" / datetime.now().strftime("run-%Y%m%d-%H%M%S")
        path, _ = QFileDialog.getSaveFileName(self, "New run directory / 新运行目录", str(default))
        if path:
            try:
                self.save_to(path)
            except Exception as error:
                QMessageBox.warning(self, "Recording failed / 保存失败", str(error))

    def open_results(self):
        if self.last_bundle:
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.last_bundle / "report.html")))

    def reopen_from(self, path):
        manifest, snapshots = reopen(path)
        self.stop_simulation()
        if self.worker:
            raise RuntimeError("Wait for simulation to stop before reopening / 请等待模拟停止后重开")
        self.last_bundle = Path(path)
        self.read_only = True
        self.commands = []
        if snapshots:
            cases = set(snapshots[-1]["values"])
            for index in range(self.lesson.count()):
                if set(self.lesson.itemData(index)) == cases:
                    self.lesson.setCurrentIndex(index)
                    break
        self.snapshots = snapshots
        self.first_open_button.setEnabled(True)
        if snapshots:
            self.show_snapshot(snapshots[-1])
        self.path_label.setText(f"Read only reopened / 只读重开: {path}")
        self.status.setText(f"{manifest['samples']} saved snapshots · no commands replayed / 未重发命令")
        return manifest

    def reopen_run(self):
        path = QFileDialog.getExistingDirectory(self, "Open saved run / 打开记录", str(ROOT / "outputs"))
        if path:
            try:
                self.reopen_from(path)
            except Exception as error:
                QMessageBox.warning(self, "Cannot reopen / 无法打开", str(error))

    def open_guide(self):
        case_id = self.selected()[0]
        name = f"first-steps_{self.language}.html" if set(self.selected()) == {"1", "6"} else f"lesson-{case_id}_{self.language}.html"
        page = ROOT / "site" / name
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(page)))

    def stop_simulation(self):
        self.start_generation += 1
        self.press_busy = False
        self.pulse_state = None
        self.pulse_token += 1
        for control in (self.red_button, self.green_button, self.press_once_button, self.first_save_button):
            control.setEnabled(False)
        if self.worker:
            self.worker.running = False
            self.worker.wait(5000)
            if self.worker.isRunning():
                self.status.setText("Waiting for bounded client operation / 正在等待客户端操作结束")
                return
            self.worker = None
        if self.process:
            self.process.send_signal(signal.SIGINT)
            try:
                self.process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait()
            self.process = None
        if self.log_stream:
            self.log_stream.close()
            self.log_stream = None
        self.start_button.setEnabled(True)
        self.status.setText("Simulation stopped. Restart requires explicit output enable. / 模拟已结束，重启须重新使能。")

    def closeEvent(self, event):
        self.stop_simulation()
        event.accept() if self.worker is None else event.ignore()


def launch(config, config_path=None):
    app = QApplication.instance() or QApplication(sys.argv)
    window = Window(config, config_path)
    window.show()
    return app.exec()
