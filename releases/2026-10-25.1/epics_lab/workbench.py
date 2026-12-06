"""Named kit controls on top of the preserved training desktop and CA client."""
import argparse
import json
import math
import sys
import time
from datetime import datetime

from PySide6.QtCore import QPointF, QTimer, Qt
from PySide6.QtGui import QColor, QPainter, QPen, QDesktopServices
from PySide6.QtWidgets import (QApplication, QComboBox, QDoubleSpinBox, QGridLayout,
                              QHBoxLayout, QLabel, QLineEdit, QPushButton,
                              QScrollArea, QVBoxLayout, QWidget)
from PySide6.QtCore import QUrl

from .catalogue import specs
from .config import load
from .client import Client
from .ioc import ROOT
from .recipes import RECIPES
from .ui import Window


class Trace(QWidget):
    def __init__(self):
        super().__init__()
        self.points = []
        self.label = ""
        self.setMinimumHeight(125)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor("#f1f6f8"))
        painter.setPen(QColor("#254352"))
        painter.drawText(12, 23, self.label or "A live synthetic trace appears after Start simulation / 启动后显示模拟曲线")
        if not self.points:
            return
        lo, hi = min(self.points), max(self.points)
        span = hi - lo or 1
        width, height = max(1, self.width() - 40), max(1, self.height() - 58)
        points = [QPointF(20 + width * index / max(1, len(self.points) - 1), 35 + height * (1 - (value - lo) / span)) for index, value in enumerate(self.points)]
        painter.setPen(QPen(QColor("#176b65"), 2))
        for start, end in zip(points, points[1:]):
            painter.drawLine(start, end)
        painter.setPen(QColor("#254352"))
        painter.drawText(12, self.height() - 5, f"min {lo:.5g}   max {hi:.5g} · last {len(points)} samples / 最近采样")


def condition_met(actual, condition):
    expected = condition.get("value")
    operation = condition.get("op", "eq")
    if operation in ("eq", "=="):
        return actual == expected
    if operation in ("ne", "!="):
        return actual != expected
    if operation == "approx":
        return isinstance(actual, (int, float)) and abs(actual - expected) <= condition.get("tolerance", 1e-6)
    if operation in ("gte", "ge", ">="):
        return actual >= expected
    if operation in ("lte", "le", "<="):
        return actual <= expected
    if operation in ("gt", ">"):
        return actual > expected
    if operation in ("lt", "<"):
        return actual < expected
    if operation == "contains":
        return expected in actual
    if operation in ("between", "range"):
        return expected[0] <= actual <= expected[1]
    if operation == "finite":
        return isinstance(actual, (int, float)) and math.isfinite(actual)
    if operation == "length":
        return len(actual) == expected
    raise ValueError(f"Unsupported example condition: {operation}")


class Workbench(Window):
    def __init__(self, config, config_path=None):
        self.run_token = 0
        self.active_example = None
        self.example_result = None
        super().__init__(config, config_path)
        self.setWindowTitle("EPICS · Kit examples and controls / 套件实验与控制 · 2026-10-23.3")
        self.named_panel = QWidget()
        named = QVBoxLayout(self.named_panel)
        self.recipe_title = QLabel()
        self.recipe_title.setWordWrap(True)
        self.recipe_title.setStyleSheet("font-size:19px;font-weight:700;color:#174b5c")
        named.addWidget(self.recipe_title)
        self.recipe_goal = QLabel()
        self.recipe_goal.setWordWrap(True)
        named.addWidget(self.recipe_goal)
        choices = QHBoxLayout()
        choices.addWidget(QLabel("Example / 示例"))
        self.scenario = QComboBox()
        choices.addWidget(self.scenario, 1)
        self.load_example_button = QPushButton("Load example / 载入示例")
        self.load_example_button.clicked.connect(self.load_example)
        choices.addWidget(self.load_example_button)
        self.run_example_button = QPushButton("Apply example / 执行示例")
        self.run_example_button.clicked.connect(self.apply_example)
        choices.addWidget(self.run_example_button)
        self.cancel_example_button = QPushButton("Cancel example / 取消示例")
        self.cancel_example_button.clicked.connect(self.cancel_example)
        choices.addWidget(self.cancel_example_button)
        named.addLayout(choices)
        self.example_status = QLabel("Load fills controls only. Apply sends requests. / 载入仅填写；执行才发送请求。")
        self.example_status.setWordWrap(True)
        self.example_status.setStyleSheet("background:#fff3d5;padding:9px;color:#574317")
        named.addWidget(self.example_status)
        self.readback_box = QWidget()
        self.readback_grid = QGridLayout(self.readback_box)
        named.addWidget(self.readback_box)
        self.trace = Trace()
        named.addWidget(self.trace)
        self.control_scroll = QScrollArea()
        self.control_scroll.setWidgetResizable(True)
        self.control_scroll.setMinimumHeight(160)
        self.control_scroll.setMaximumHeight(290)
        named.addWidget(self.control_scroll)
        self.model_button = QPushButton("How this model works / 模型原理")
        self.model_button.setCheckable(True)
        self.model_text = QLabel()
        self.model_text.setWordWrap(True)
        self.model_text.hide()
        self.model_button.toggled.connect(self.model_text.setVisible)
        named.addWidget(self.model_button)
        named.addWidget(self.model_text)
        bottom = QHBoxLayout()
        self.named_fault = QComboBox()
        self.named_fault.addItems(["normal", "disconnect", "freeze", "malformed"])
        self.named_fault.currentTextChanged.connect(self.inject_fault)
        bottom.addWidget(QLabel("Synthetic fault / 模拟故障"))
        bottom.addWidget(self.named_fault)
        self.selected_save_button = QPushButton("Save selected lesson / 保存当前实验")
        self.selected_save_button.clicked.connect(self.save_selected)
        bottom.addWidget(self.selected_save_button)
        self.selected_open_button = QPushButton("Open saved result / 打开保存结果")
        self.selected_open_button.clicked.connect(self.open_results)
        bottom.addWidget(self.selected_open_button)
        named.addLayout(bottom)
        self.named_scroll = QScrollArea()
        self.named_scroll.setWidgetResizable(True)
        self.named_scroll.setMinimumHeight(310)
        self.named_scroll.setWidget(self.named_panel)
        self.centralWidget().layout().insertWidget(4, self.named_scroll, 1)
        # Keep saving accessible even when a long profile needs scrolling.
        for button in self.findChildren(QPushButton):
            if button.text().startswith("Save run /"):
                button.clicked.disconnect()
                button.clicked.connect(self.save_selected)
                button.setText("Save selected lesson / 保存当前实验")
            elif button.text().startswith("Open results /"):
                button.setText("Open saved result / 打开保存结果")
        self.control_widgets = {}
        self.readback_widgets = {}
        self.control_buttons = []
        self.select_lesson()

    def select_lesson(self):
        self.cancel_example()
        self.example_result = None
        super().select_lesson()
        if not hasattr(self, "named_panel"):
            return
        selected = self.selected()
        is_first = set(selected) == {"1", "6"}
        self.named_panel.setVisible(not is_first)
        self.named_scroll.setVisible(not is_first)
        self.advanced_button.setChecked(False)
        self.technical.hide()
        if is_first:
            return
        self.recipe = RECIPES[selected[0]]
        self.recipe_title.setText(self.recipe["title_en"] + " / " + self.recipe["title_zh"])
        self.recipe_goal.setText(self.recipe["goal_en"] + "\n" + self.recipe["goal_zh"])
        self.scenario.clear()
        for example in self.recipe["scenarios"]:
            self.scenario.addItem(example["title_en"] + " / " + example["title_zh"], example)
        self.control_widgets = {}
        self.control_buttons = []
        controls = QWidget()
        grid = QGridLayout(controls)
        for row, control in enumerate(self.recipe["controls"]):
            label = QLabel(control["label_en"] + " / " + control["label_zh"])
            label.setWordWrap(True)
            label.setToolTip(control.get("help_en", "") + "\n" + control.get("help_zh", ""))
            grid.addWidget(label, row, 0)
            kind = control["kind"]
            if kind == "number":
                widget = QDoubleSpinBox()
                widget.setDecimals(4)
                widget.setRange(control.get("min", -1e6), control.get("max", 1e6))
                widget.setValue(control.get("default", 0))
                widget.setSuffix(" " + control.get("unit", ""))
            elif kind == "choice":
                widget = QComboBox()
                for option in control.get("options", []):
                    if isinstance(option, dict):
                        widget.addItem(option.get("label_en", str(option["value"])) + " / " + option.get("label_zh", ""), option["value"])
                    else:
                        widget.addItem(str(option), option)
                widget.setCurrentIndex(max(0, widget.findData(control.get("default"))))
            else:
                default = control.get("default", 1 if kind == "action" else "")
                widget = QLineEdit(json.dumps(default) if isinstance(default, (list, dict)) else str(default))
                if kind == "action":
                    widget.setReadOnly(True)
            self.control_widgets[control["suffix"]] = (control, widget)
            grid.addWidget(widget, row, 1)
            button = QPushButton("Apply / 发送")
            button.clicked.connect(lambda checked=False, suffix=control["suffix"]: self.apply_control(suffix))
            grid.addWidget(button, row, 2)
            self.control_buttons.append(button)
            for column, preset in enumerate(control.get("presets", [])[:3], 3):
                button = QPushButton(preset.get("label_en", str(preset["value"])))
                button.setToolTip(preset.get("label_zh", "") + " · fills only / 仅填写")
                button.clicked.connect(lambda checked=False, suffix=control["suffix"], value=preset["value"]: self.fill_control(suffix, value))
                grid.addWidget(button, row, column)
        self.control_scroll.setWidget(controls)
        while self.readback_grid.count():
            item = self.readback_grid.takeAt(0)
            widget = item.widget()
            if widget:
                widget.hide()
                widget.setParent(None)
                widget.deleteLater()
        self.readback_widgets = {}
        for index, readback in enumerate(self.recipe["readbacks"]):
            label = QLabel(readback["label_en"] + " / " + readback["label_zh"] + "\n—")
            label.setWordWrap(True)
            label.setStyleSheet("background:#eaf4f0;padding:9px;font-size:14px")
            label.setToolTip(readback.get("meaning_en", "") + "\n" + readback.get("meaning_zh", ""))
            self.readback_grid.addWidget(label, index // 3, index % 3)
            self.readback_widgets[readback["suffix"]] = (readback, label)
        details = []
        for readback in self.recipe["readbacks"]:
            details.append(readback.get("formula_en", "") + " / " + readback.get("formula_zh", ""))
        self.model_text.setText("\n".join(details) + "\nSynthetic model; physical wiring remains unverified / 合成模型，实物接线未验证")
        self.model_button.setChecked(False)
        self.model_text.hide()
        self.trace.points = []
        self.trace.label = ""
        self.trace.update()
        self.example_status.setText("Start simulation. Load an example to inspect its settings. / 启动模拟，再载入示例查看设置。")

    def fill_control(self, suffix, value):
        if suffix not in self.control_widgets:
            return
        _, widget = self.control_widgets[suffix]
        if isinstance(widget, QDoubleSpinBox):
            widget.setValue(value)
        elif isinstance(widget, QComboBox):
            widget.setCurrentIndex(max(0, widget.findData(value)))
        else:
            widget.setText(json.dumps(value) if isinstance(value, (dict, list)) else str(value))

    def apply_control(self, suffix):
        control, widget = self.control_widgets[suffix]
        try:
            if isinstance(widget, QDoubleSpinBox):
                number = widget.value()
                value = int(number) if specs(self.selected()[0])[suffix]["type"] in {"integer", "enum"} else number
            elif isinstance(widget, QComboBox):
                value = widget.currentData()
            else:
                value = widget.text() if specs(self.selected()[0])[suffix]["type"] == "string" else json.loads(widget.text())
            self.command(self.selected()[0], suffix, value)
        except (ValueError, TypeError) as error:
            self.example_status.setText(str(error))

    def load_example(self):
        example = self.scenario.currentData()
        if not example:
            return
        seen = set()
        for step in example["steps"]:
            for suffix, value in step["writes"]:
                if suffix not in seen:
                    self.fill_control(suffix, value)
                    seen.add(suffix)
        self.example_status.setText("Loaded only; no commands sent. Enable outputs if required, then Apply example. / 仅载入，未发送命令。需要输出时先使能，再执行示例。")

    def apply_example(self):
        example = self.scenario.currentData()
        if not example or not self.worker or not self.snapshots:
            self.example_status.setText("Start simulation and wait for fresh values first / 请先启动模拟并等待新采样")
            return
        case_id = self.selected()[0]
        if self.read_only or self.client_error:
            self.example_status.setText("Restore live fresh data before applying / 请先恢复实时新采样")
            return
        try:
            Client.validate_freshness(self.snapshots[-1]["values"])
            if time.time() - self.snapshots[-1]["timestamp"] > 2.5:
                raise TimeoutError("No recent snapshot / 没有近期快照")
        except TimeoutError as error:
            self.worker_failed(str(error))
            self.example_status.setText(str(error))
            return
        values = self.snapshots[-1]["values"].get(case_id, {})
        restart_acquisition = (
            case_id == "38" and values.get("QUALITY") == "STALE"
            and values.get("CONNECTED") == 1 and values.get("SIM:FAULT") == "normal"
            and values.get("ACQ:ENABLE") == 0
            and any(suffix == "ACQ:ENABLE" and value == 1 for suffix, value in example["steps"][0]["writes"])
        )
        if values.get("QUALITY") != "GOOD" and not restart_acquisition:
            self.example_status.setText("Restore normal quality before the example / 先恢复正常数据状态")
            return
        if example.get("requires_enable") and not values.get("ENABLED"):
            self.example_status.setText("Click Enable outputs first, then Apply example / 先点击使能，再执行示例")
            return
        self.cancel_example()
        self.example_result = None
        self.active_example = {"example": example, "case_id": case_id, "step": 0, "stage": "send", "generation": self.start_generation}
        self._advance_example(self.run_token)

    def cancel_example(self):
        self.run_token += 1
        self.active_example = None

    def _advance_example(self, token):
        active = self.active_example
        if token != self.run_token or not active or active["generation"] != self.start_generation or not self.worker:
            return
        steps = active["example"]["steps"]
        if active["step"] == len(steps):
            self.example_result = {"status": "pass", "case_id": active["case_id"], "example": active["example"]["id"], "evidence_class": "UI_LOCAL_CA_MODEL_EXPECTATIONS"}
            self.example_status.setText("PASS · model observations matched. Save selected lesson, then STOP. / 模型观察符合示例，请保存当前实验，再停止输出。")
            self.active_example = None
            return
        step = steps[active["step"]]
        if active["stage"] == "send":
            try:
                if self.client_error or self.read_only or time.time() - self.snapshots[-1]["timestamp"] > 2.5:
                    raise TimeoutError("No live fresh snapshot / 没有实时新采样")
                Client.validate_freshness(self.snapshots[-1]["values"])
            except TimeoutError as error:
                self.example_result = {"status": "failed", "case_id": active["case_id"], "example": active["example"]["id"], "step": active["step"], "reason": str(error)}
                self.stop_outputs()
                self.example_status.setText("Example stopped: " + str(error))
                return
            for suffix, value in step["writes"]:
                self.command(active["case_id"], suffix, value)
            active.update(stage="observe", wait_until=time.monotonic() + step.get("settle", 0.5), deadline=time.monotonic() + step.get("settle", 0.5) + 8, sample_time=self.snapshots[-1]["timestamp"])
            self.example_status.setText(f"Step {active['step'] + 1}/{len(steps)} · {step.get('text_en', '')}\n{step.get('text_zh', '')}")
        elif time.monotonic() > active["deadline"]:
            self.example_result = {"status": "failed", "case_id": active["case_id"], "example": active["example"]["id"], "step": active["step"], "observed": self.snapshots[-1]["values"].get(active["case_id"], {}), "reason": "Expected fresh observation did not arrive before the deadline"}
            self.example_status.setText("Expected fresh observation not reached. Save evidence; check connection/quality and STOP. / 未及时收到预期新采样；请保存证据、检查连接与质量并停止输出。")
            self.active_example = None
            return
        elif time.monotonic() >= active["wait_until"] and self.snapshots[-1]["timestamp"] > active["sample_time"]:
            values = self.snapshots[-1]["values"].get(active["case_id"], {})
            try:
                expected_quality = next((check["value"] for check in step.get("expected", []) if check["suffix"] == "QUALITY" and check.get("op", "eq") == "eq"), "GOOD")
                passed = values.get("QUALITY") == expected_quality and all(condition_met(values.get(check["suffix"]), check) for check in step.get("expected", []))
            except (TypeError, ValueError):
                passed = False
            if passed:
                active["step"] += 1
                active["stage"] = "send"
        QTimer.singleShot(100, lambda: self._advance_example(token))

    def show_snapshot(self, snapshot):
        super().show_snapshot(snapshot)
        if not hasattr(self, "named_panel") or len(self.selected()) != 1:
            return
        values = snapshot["values"].get(self.selected()[0])
        if not values:
            return
        self.named_fault.blockSignals(True)
        self.named_fault.setCurrentText(values.get("SIM:FAULT", "normal"))
        self.named_fault.blockSignals(False)
        for suffix, (spec, label) in self.readback_widgets.items():
            value = values.get(suffix, "—")
            text = f"{value:.5g}" if isinstance(value, float) else str(value)
            if isinstance(value, list) and len(value) > 8:
                text = str(value[:8]) + "…"
            label.setText(spec["label_en"] + " / " + spec["label_zh"] + "\n" + text + " " + spec.get("unit", ""))
        numeric = next(((suffix, spec) for suffix, (spec, _) in self.readback_widgets.items() if isinstance(values.get(suffix), (int, float))), None)
        if numeric and self.worker:
            suffix, spec = numeric
            self.trace.label = spec["label_en"] + " / " + spec["label_zh"] + " · " + spec.get("unit", "") + " · " + values.get("QUALITY", "unavailable")
            if values.get("QUALITY") == "GOOD":
                self.trace.points = (self.trace.points + [float(values[suffix])])[-120:]
            self.trace.update()

    def save_selected(self):
        try:
            case_id = self.selected()[0]
            destination = ROOT / "outputs" / datetime.now().strftime(f"example-{case_id}-%Y%m%d-%H%M%S-%f")
            self.save_to(destination)
            if self.example_result:
                (destination / "example-check.json").write_text(json.dumps(self.example_result, indent=2) + "\n")
            self.example_status.setText("Saved. Click Open saved result. / 已保存，请打开保存结果。")
        except Exception as error:
            self.example_status.setText("Save failed / 保存失败: " + str(error))

    def stop_outputs(self):
        self.cancel_example()
        super().stop_outputs()

    def stop_simulation(self):
        self.cancel_example()
        self.example_result = None
        super().stop_simulation()

    def open_guide(self):
        if len(self.selected()) == 1:
            path = ROOT / "site" / f"practice_{self.selected()[0]}_{self.language}.html"
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(path)))
        else:
            super().open_guide()


def main():
    parser = argparse.ArgumentParser(description="Guided named kit controls using the training IOC")
    parser.add_argument("--config", default=str(ROOT / "examples/sim.json"))
    args = parser.parse_args()
    app = QApplication.instance() or QApplication(sys.argv)
    window = Workbench(load(args.config), args.config)
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
