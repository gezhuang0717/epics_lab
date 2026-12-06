"""Three useful laboratory experiments through actual localhost Channel Access."""
from __future__ import annotations
import argparse
from collections import deque
from datetime import datetime
import json
from pathlib import Path
import signal
import subprocess
import sys
import threading
import time

from PySide6.QtCore import QThread, QTimer, QUrl, Signal, Qt
from PySide6.QtGui import QColor, QDesktopServices, QPainter, QPen
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDoubleSpinBox,
    QFileDialog, QGridLayout, QHBoxLayout, QLabel, QMainWindow, QPushButton,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

from .ioc import ROOT
from .lab_client import LabClient
from .lab_models import EXAMPLES, FAMILIES, MODEL_INFO, SPECS, load_config
from .recording import reopen, save_bundle

class LabWorker(QThread):
    updated = Signal(object)
    failed = Signal(str)
    acknowledged = Signal(object)

    def __init__(self, config):
        super().__init__()
        self.config, self.running = config, True
        self.pending, self.lock = deque(), threading.Lock()

    def submit(self, commands, safety=False):
        with self.lock:
            if safety:
                self.pending.clear()
                self.pending.appendleft(list(commands))
            else:
                self.pending.append(list(commands))

    def run(self):
        client = LabClient(self.config)
        try:
            while self.running:
                with self.lock:
                    batch = self.pending.popleft() if self.pending else []
                for family, suffix, value in batch:
                    if not self.running:
                        break
                    try:
                        client.write(family, suffix, value)
                        self.acknowledged.emit({"timestamp": time.time(), "family": family, "suffix": suffix, "value": value, "status": "CA_WRITE_ACK"})
                    except Exception as error:
                        self.failed.emit(f"{family}:{suffix}: {error}")
                        break
                if not self.running:
                    break
                try:
                    values = client.snapshot(cancelled=lambda: not self.running)
                    self.updated.emit({"timestamp": time.time(), "values": values})
                except Exception as error:
                    if self.running:
                        self.failed.emit(str(error))
                self.msleep(120)
        finally:
            client.close()

class Trend(QWidget):
    def __init__(self):
        super().__init__()
        self.points, self.caption = [], "Start simulation to see a trend / 开始模拟后显示趋势"
        self.setMinimumHeight(145)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor("#f0f6f5"))
        painter.setPen(QColor("#163f38"))
        painter.drawText(16, 22, self.caption)
        if len(self.points) < 2:
            return
        lo, hi = min(value for _, value in self.points), max(value for _, value in self.points)
        x0, x1 = self.points[0][0], self.points[-1][0]
        span = hi - lo or max(abs(hi) * .01, 1e-9)
        painter.drawText(16, 43, f"{lo:.5g} .. {hi:.5g}; elapsed {x1-x0:.1f} s")
        painter.setPen(QPen(QColor("#187a6d"), 2))
        previous = None
        for stamp, value in self.points:
            point = (int(25 + (self.width() - 50) * (stamp - x0) / max(x1 - x0, 1e-9)), int(self.height() - 15 - (self.height() - 70) * (value - lo) / span))
            if previous:
                painter.drawLine(*previous, *point)
            previous = point

class LabWindow(QMainWindow):
    def __init__(self, config, config_path=None):
        super().__init__()
        self.config, self.config_path = config, config_path
        self.worker = self.process = self.log_stream = None
        self.snapshots, self.commands = [], []
        self.last_bundle = None
        self.generation, self.read_only = 0, False
        self.last_error = ""
        self.setWindowTitle("EPICS · Laboratory practice / 实验室练习 · 2026-10-23.3")
        self.resize(1160, 910)
        container = QWidget(); self.setCentralWidget(container)
        layout = QVBoxLayout(container)
        self.banner = QLabel("SIMULATION · localhost CA 6074/6075 · calculated readbacks · hardware unverified / 本机模拟，实物未验证")
        self.banner.setStyleSheet("font-size:16px;font-weight:700;background:#dcefe9;padding:12px;color:#16483a")
        self.banner.setWordWrap(True); layout.addWidget(self.banner)
        select = QHBoxLayout(); layout.addLayout(select)
        self.family_box = QComboBox()
        for family in FAMILIES:
            self.family_box.addItem(f"{MODEL_INFO[family]['title_en']} / {MODEL_INFO[family]['title_zh']}", family)
        select.addWidget(self.family_box, 1)
        self.preset_box = QComboBox(); select.addWidget(self.preset_box, 2)
        self.guide_button = QPushButton("Guide / 操作指南"); select.addWidget(self.guide_button)
        run = QHBoxLayout(); layout.addLayout(run)
        self.start_button = QPushButton("Start simulation / 开始模拟")
        self.enable_button = QPushButton("Enable outputs / 启用输出")
        self.stop_button = QPushButton("STOP outputs / 停止输出")
        self.stop_sim_button = QPushButton("Stop simulation / 结束模拟")
        self.stop_button.setStyleSheet("QPushButton{background:#b13c32;color:white;font-weight:700;padding:9px} QPushButton:disabled{background:#ddd;color:#888}")
        for button in (self.start_button, self.enable_button, self.stop_button, self.stop_sim_button):
            run.addWidget(button)
        self.next_step = QLabel()
        self.next_step.setWordWrap(True)
        self.next_step.setStyleSheet("background:#fff2c6;color:#654915;font-size:16px;padding:12px")
        layout.addWidget(self.next_step)
        self.summary = QLabel("No live data / 尚无实时数据")
        self.summary.setStyleSheet("font-size:22px;font-weight:600;padding:8px")
        self.summary.setWordWrap(True); layout.addWidget(self.summary)
        self.quality = QLabel("Quality: not connected / 质量：未连接")
        layout.addWidget(self.quality)
        self.control_host = QWidget(); self.control_grid = QGridLayout(self.control_host); layout.addWidget(self.control_host)
        self.fields = {}
        apply_row = QHBoxLayout(); layout.addLayout(apply_row)
        self.apply_preset_button = QPushButton("Apply preset / 应用预设")
        self.apply_controls_button = QPushButton("Apply controls / 应用参数")
        apply_row.addWidget(self.apply_preset_button); apply_row.addWidget(self.apply_controls_button)
        self.fault_box = QComboBox()
        self.fault_box.addItem("Normal / 正常", 0); self.fault_box.addItem("Freeze sample / 冻结采样", 1); self.fault_box.addItem("Disconnect model / 模型断连", 2)
        apply_row.addWidget(self.fault_box)
        self.apply_fault_button = QPushButton("Apply fault / 应用故障"); apply_row.addWidget(self.apply_fault_button)
        self.trend = Trend(); layout.addWidget(self.trend)
        self.table = QTableWidget(0, 3); self.table.setHorizontalHeaderLabels(["PV suffix / 后缀", "Value / 数值", "Unit / 单位"])
        self.table.horizontalHeader().setStretchLastSection(True); self.table.setMaximumHeight(160)
        layout.addWidget(self.table)
        results = QHBoxLayout(); layout.addLayout(results)
        self.save_button = QPushButton("Save my run / 保存本次")
        self.open_button = QPushButton("Open my result / 打开结果")
        self.reopen_button = QPushButton("Reopen saved run / 重开记录")
        for button in (self.save_button, self.open_button, self.reopen_button):
            results.addWidget(button)
        self.result_path = QLabel("Saved result: none / 尚无保存结果")
        self.result_path.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.result_path.setWordWrap(True); layout.addWidget(self.result_path)
        self.status = QLabel("Ready. Starting this window does not start an IOC. / 界面就绪，尚未启动 IOC。")
        self.status.setWordWrap(True); layout.addWidget(self.status)
        self.start_button.clicked.connect(self.start_simulation)
        self.enable_button.clicked.connect(self.enable_outputs)
        self.stop_button.clicked.connect(self.stop_outputs)
        self.stop_sim_button.clicked.connect(self.stop_simulation)
        self.apply_preset_button.clicked.connect(self.apply_preset)
        self.apply_controls_button.clicked.connect(self.apply_controls)
        self.apply_fault_button.clicked.connect(lambda: self.submit([(self.family(), "FAULT:MODE", self.fault_box.currentData())], safety=True))
        self.family_box.currentIndexChanged.connect(self.family_changed)
        self.preset_box.currentIndexChanged.connect(self.preset_changed)
        self.guide_button.clicked.connect(self.open_guide)
        self.save_button.clicked.connect(self.save_run)
        self.open_button.clicked.connect(self.open_result)
        self.reopen_button.clicked.connect(self.reopen_saved)
        self.family_changed()

    def family(self):
        return self.family_box.currentData()

    def family_changed(self):
        if self.worker:
            self.stop_outputs()
        while self.control_grid.count():
            item = self.control_grid.takeAt(0)
            widget = item.widget()
            if widget:
                widget.hide()
                widget.setParent(None)
                widget.deleteLater()
        self.fields = {}
        family = self.family()
        for index, suffix in enumerate(MODEL_INFO[family]["controls"]):
            item = SPECS[family][suffix]
            label = QLabel(f"{item['label_en']} / {item['label_zh']} ({item['unit'] or '0=off, 1=on'})")
            label.setWordWrap(True)
            if item["type"] == "int":
                field = QCheckBox("On / 开")
            else:
                field = QDoubleSpinBox(); field.setRange(*item["limits"]); field.setDecimals(4)
                field.setSingleStep(.001 if suffix == "LEAK:CMD" else .1)
                field.setSuffix(" " + item["unit"])
            self.fields[suffix] = field
            self.control_grid.addWidget(label, index // 2, (index % 2) * 2)
            self.control_grid.addWidget(field, index // 2, (index % 2) * 2 + 1)
        self.preset_box.blockSignals(True); self.preset_box.clear()
        for example in EXAMPLES:
            if example["family"] == family:
                self.preset_box.addItem(f"{example['id']} · {example['title_en']} / {example['title_zh']}", example["id"])
        self.preset_box.blockSignals(False)
        self.preset_changed(); self.render()

    def example(self):
        return next(item for item in EXAMPLES if item["id"] == self.preset_box.currentData())

    def preset_changed(self):
        if self.preset_box.currentData() is None:
            return
        for suffix, value in self.example()["settings"].items():
            field = self.fields[suffix]
            field.setChecked(bool(value)) if isinstance(field, QCheckBox) else field.setValue(value)
        self.render()

    def submit(self, commands, safety=False):
        if not self.worker or self.read_only:
            return
        self.last_error = ""
        self.commands.extend({"timestamp": time.time(), "family": family, "suffix": suffix, "value": value, "status": "REQUEST_QUEUED"} for family, suffix, value in commands)
        self.worker.submit(commands, safety=safety)

    def enable_outputs(self):
        self.submit([(self.family(), "OUTPUT:ENABLE", 1)])

    def stop_outputs(self):
        self.submit([(family, "STOP", 1) for family in FAMILIES], safety=True)

    def apply_preset(self):
        self.preset_changed()
        self.apply_controls()

    def apply_controls(self):
        family = self.family()
        commands = [(family, suffix, int(field.isChecked()) if isinstance(field, QCheckBox) else field.value()) for suffix, field in self.fields.items()]
        # Apply bounds and load before the energizing voltage request.
        commands.sort(key=lambda command: command[1] == "VOLTAGE:CMD")
        self.submit(commands)

    def start_simulation(self):
        if self.process or self.worker:
            return
        import shutil
        if shutil.disk_usage(ROOT).free < 4 * 2**30:
            self.status.setText("Start refused: preserve 4 GiB free on PSSD / 空间不足，需保留 4 GiB")
            return
        self.generation += 1; generation = self.generation
        self.read_only = False; self.snapshots = []; self.commands = []; self.last_error = ""
        runtime = ROOT / ".runtime"; runtime.mkdir(exist_ok=True)
        config_path = runtime / "lab-desktop-config.json"
        config_path.write_text(json.dumps(self.config, indent=2) + "\n")
        self.log_stream = (runtime / "lab-desktop.log").open("a")
        self.process = subprocess.Popen([sys.executable, "-B", "-m", "epics_lab.lab_ioc", "--config", str(config_path)], cwd=ROOT, stdout=self.log_stream, stderr=self.log_stream)
        self.status.setText("Starting owned localhost IOC; outputs disabled / 正在启动本机 IOC，输出禁用")
        self.render()
        def connect_owned():
            if generation != self.generation or not self.process:
                return
            if self.process.poll() is not None:
                self.status.setText("IOC start failed: check .runtime/lab-desktop.log (owner or port conflict). / IOC 启动失败，请检查日志。")
                self.process = None
                if self.log_stream:
                    self.log_stream.close(); self.log_stream = None
                self.render(); return
            self.worker = LabWorker(self.config)
            self.worker.updated.connect(lambda snapshot: self.received(snapshot, generation))
            self.worker.failed.connect(lambda message: self.failed(message, generation))
            self.worker.acknowledged.connect(lambda command: self.commands.append(command) if generation == self.generation else None)
            self.worker.start()
            self.render()
        QTimer.singleShot(1200, connect_owned)

    def received(self, snapshot, generation):
        if generation != self.generation or self.read_only:
            return
        self.snapshots.append(snapshot)
        self.status.setText(("CA warning / 连接警告: " + self.last_error) if self.last_error else f"Live localhost CA · {len(self.snapshots)} snapshots · SIM readbacks / 本机模拟实时采样")
        self.render()

    def failed(self, message, generation):
        if generation == self.generation and not self.read_only:
            self.last_error = message[:240]
            self.status.setText("CA error / 连接错误: " + message[:240])
            self.quality.setText("CLIENT DISCONNECTED / 客户端断连 · last values retained, outputs unconfirmed / 保留旧值，输出未确认")
            self.enable_button.setEnabled(False); self.apply_preset_button.setEnabled(False); self.apply_controls_button.setEnabled(False)

    def render(self):
        family = self.family()
        values = self.snapshots[-1]["values"].get(family, {}) if self.snapshots else {}
        live = self.worker is not None and not self.read_only
        enabled = bool(values.get("OUTPUT:ENABLED")) and values.get("QUALITY") == "GOOD" and live
        self.start_button.setEnabled(self.process is None and self.worker is None)
        self.stop_sim_button.setEnabled(self.process is not None or self.worker is not None)
        self.enable_button.setEnabled(live and bool(values) and not enabled and values.get("FAULT:MODE") == 0)
        self.stop_button.setEnabled(live); self.apply_fault_button.setEnabled(live)
        self.apply_preset_button.setEnabled(enabled); self.apply_controls_button.setEnabled(enabled)
        self.save_button.setEnabled(bool(self.snapshots))
        self.open_button.setEnabled(self.last_bundle is not None)
        for field in self.fields.values():
            field.setEnabled(enabled)
        if values:
            suffixes = MODEL_INFO[family]["readbacks"]
            self.summary.setText("  ·  ".join(f"{suffix} {values.get(suffix, '?'):.5g} {SPECS[family][suffix]['unit']}" if isinstance(values.get(suffix), (int, float)) else f"{suffix} {values.get(suffix, '?')}" for suffix in suffixes[:4]))
            mode = "RECORDED / 记录值 · live IOC stopped / 实时 IOC 已停止 · " if self.read_only else ""
            self.quality.setText(mode + f"{values['QUALITY']} · age {values['DATA:AGE']:.2f} s · outputs {'ENABLED' if values['OUTPUT:ENABLED'] else 'DISABLED'} · {values['ERROR:TEXT']} / 质量、数据年龄、输出状态")
            table_suffixes = [*suffixes, "OUTPUT:ENABLED", "QUALITY", "DATA:AGE", "HEARTBEAT", "STOP:ACK"]
            self.table.setRowCount(len(table_suffixes))
            for row, suffix in enumerate(table_suffixes):
                for column, text in enumerate((suffix, str(values.get(suffix, "")), SPECS[family][suffix]["unit"])):
                    self.table.setItem(row, column, QTableWidgetItem(text))
            self.table.resizeColumnsToContents()
        else:
            self.summary.setText("No live data / 尚无实时数据")
        if self.read_only:
            step = "READ ONLY saved result; starting a new simulation sends no saved commands. / 只读记录；重启不会重放。"
        elif not self.process:
            step = "1. Start simulation → 2. Enable outputs → 3. Apply preset → observe → Save my run. / 开始模拟 → 启用输出 → 应用预设 → 观察 → 保存。"
        elif not values:
            step = "Waiting for actual localhost CA connection; outputs start disabled. / 等待本机 CA 连接，输出初始禁用。"
        elif not enabled:
            step = "Enable outputs before Apply preset. After a fault, select Normal → Apply fault → Enable outputs. / 先启用输出；故障后选正常 → 应用故障 → 启用输出。"
        else:
            example = self.example()
            step = f"{example['id']} · Apply preset, then observe {example['observe_s']} s: {example['expected_en']} / {example['expected_zh']}"
        self.next_step.setText(step)
        suffix = MODEL_INFO[family]["readback"]
        self.trend.points = [(snapshot["timestamp"], snapshot["values"][family][suffix]) for snapshot in self.snapshots[-600:] if family in snapshot["values"]]
        self.trend.caption = f"{family} {suffix} ({MODEL_INFO[family]['unit']}) · synthetic trend / 模拟趋势"
        self.trend.update()

    def save_run(self):
        if not self.snapshots:
            return
        path = ROOT / "outputs" / datetime.now().strftime("lab-%Y%m%d-%H%M%S-%f")
        try:
            self.last_bundle = save_bundle(path, self.config, self.snapshots, self.commands)
            self.result_path.setText(str(self.last_bundle / "report.html"))
            self.status.setText("Saved. Open my result shows the report; Reopen saved run stops live simulation and loads read only. / 已保存，可打开报告或只读重开。")
            self.render()
        except Exception as error:
            self.status.setText(f"Save failed / 保存失败: {error}")

    def open_result(self):
        if self.last_bundle:
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.last_bundle / "report.html")))

    def open_guide(self):
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(ROOT / "site" / f"lab-practice_{self.family().lower()}_en.html")))

    def reopen_saved(self):
        path = self.last_bundle or QFileDialog.getExistingDirectory(self, "Choose saved lab run / 选择实验记录", str(ROOT / "outputs"))
        if path:
            self.open_bundle(path)

    def open_bundle(self, path):
        try:
            manifest, snapshots = reopen(path)
            if any(not set(FAMILIES).issubset(snapshot["values"]) for snapshot in snapshots):
                raise ValueError("Choose a LAB bundle containing all three families")
            self.stop_simulation()
            self.read_only = True
            self.snapshots = snapshots; self.last_bundle = Path(path)
            self.result_path.setText(str(self.last_bundle / "report.html"))
            self.status.setText(f"READ ONLY / 只读 · {manifest['samples']} recorded snapshots; no commands replayed / 未重放命令")
            self.render()
        except Exception as error:
            self.status.setText(f"Reopen failed / 重开失败: {error}")

    def stop_simulation(self):
        self.generation += 1
        if self.worker:
            self.worker.running = False
            with self.worker.lock:
                self.worker.pending.clear()
            self.worker.wait(6500)
            if self.worker.isRunning():
                self.status.setText("Worker is closing; retry Stop simulation / 客户端正在关闭，请重试")
                return
            self.worker = None
        if self.process:
            if self.process.poll() is None:
                self.process.send_signal(signal.SIGINT)
                try:
                    self.process.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    self.process.terminate(); self.process.wait(timeout=2)
            self.process = None
        if self.log_stream:
            self.log_stream.close(); self.log_stream = None
        self.status.setText("Simulation stopped; saved results remain available. / 模拟已结束，保存结果仍可查看。")
        self.render()

    def closeEvent(self, event):
        self.stop_simulation()
        if self.worker:
            event.ignore()
        else:
            event.accept()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default=str(ROOT / "examples/lab_sim.json"))
    args = parser.parse_args()
    app = QApplication(sys.argv)
    window = LabWindow(load_config(args.config), args.config)
    window.show()
    return app.exec()

if __name__ == "__main__":
    raise SystemExit(main())
