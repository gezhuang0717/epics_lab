"""Experiment studio extending the tested LAB controls and localhost CA client."""
from __future__ import annotations

import argparse
from datetime import datetime
import json
import math
from pathlib import Path
import sys
import time

from PySide6.QtCore import QPointF, QRectF, Qt, QTimer, QUrl
from PySide6.QtGui import QColor, QDesktopServices, QPainter, QPen
from PySide6.QtWidgets import (QApplication, QComboBox, QFileDialog, QFrame, QGridLayout,
                              QHBoxLayout, QLabel, QProgressBar, QPushButton, QScrollArea,
                              QSizePolicy, QStackedWidget, QTableWidget, QTableWidgetItem,
                              QVBoxLayout, QWidget)

from .ioc import ROOT
from .lab_models import FAMILIES, MODEL_INFO, SPECS, load_config
from .lab_ui import LabWindow
from .projects import PROJECTS, ProjectController, export_project, verify_project
from .recording import save_bundle

COLOURS = ["#147d92", "#d48a20", "#7e60ad", "#39895d"]
ACTIVE = {"RUNNING", "WAITING", "STOPPING", "STARTING"}
FINISHED = {"COMPLETE", "COMPLETED", "DONE", "FAILED", "CANCELLED"}

STYLE = """
QMainWindow,QWidget#studioRoot{background:#edf2f7;color:#192b40}
QWidget{font-family:"Helvetica Neue","PingFang SC",sans-serif;font-size:13px;color:#192b40}
QFrame#side{background:#f9fbfe;border:1px solid #d9e3ed;border-radius:14px}
QFrame#card{background:white;border:1px solid #dbe4ed;border-radius:12px}
QLabel#muted{color:#63758b} QLabel#heading{font-size:24px;font-weight:700}
QLabel#section{font-size:17px;font-weight:650}
QPushButton{background:white;border:1px solid #cdd9e5;border-radius:7px;padding:9px 12px;font-weight:550}
QPushButton:hover{background:#e9f4f7;border-color:#9bc6d2}
QPushButton:checked{background:#e1f1f5;color:#075b6e;border:1px solid #75b5c5}
QPushButton:disabled{color:#95a2af;background:#f0f3f6;border-color:#e0e6ed}
QPushButton#primary{background:#146e83;color:white;border-color:#146e83}
QPushButton#primary:disabled{background:#adcad2;color:#f8fbfd;border-color:#adcad2}
QPushButton#stop{background:#ad3d38;color:white;border-color:#ad3d38}
QPushButton#stop:disabled{background:#e4d3d2;color:#fff;border-color:#e4d3d2}
QComboBox{background:white;border:1px solid #cfdae6;border-radius:6px;padding:7px}
QProgressBar{background:#e3ebf2;border:0;border-radius:5px;height:10px;text-align:center}
QProgressBar::chunk{background:#238c9d;border-radius:5px}
QTableWidget{background:white;alternate-background-color:#f5f8fb;border:1px solid #dbe4ed;gridline-color:#e7edf3}
QHeaderView::section{background:#edf3f8;border:0;border-bottom:1px solid #dbe4ed;padding:7px;font-weight:600}
QScrollArea{border:0;background:transparent}
QToolTip{background:#fffdf5;color:#20354a;border:1px solid #cfd9e4;padding:5px}
"""


def label(text="", role=None):
    widget = QLabel(text)
    widget.setWordWrap(True)
    if role:
        widget.setObjectName(role)
    return widget


def card():
    widget = QFrame()
    widget.setObjectName("card")
    layout = QVBoxLayout(widget)
    layout.setContentsMargins(18, 15, 18, 15)
    layout.setSpacing(10)
    return widget, layout


class Plot(QWidget):
    """Two-dimensional, unit-labelled view of actual received model snapshots."""
    def __init__(self):
        super().__init__()
        self.series = []
        self.title, self.xlabel, self.ylabel, self.log_y = "", "Elapsed / s", "", False
        self.setMinimumHeight(230)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

    def set_data(self, title, series, xlabel, ylabel, log_y=False):
        self.title, self.series, self.xlabel, self.ylabel, self.log_y = title, series, xlabel, ylabel, log_y
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.setPen(QPen(QColor("#dce5ee"), 1))
        p.setBrush(QColor("white"))
        p.drawRoundedRect(QRectF(.5, .5, self.width()-1, self.height()-1), 10, 10)
        p.setPen(QColor("#243b52"))
        p.drawText(18, 24, self.title)
        area = QRectF(67, 53, max(50, self.width()-91), max(40, self.height()-101))
        data = []
        for name, points in self.series:
            data.append((name, [(x, math.log10(y) if self.log_y else y) for x, y in points if math.isfinite(x) and math.isfinite(y) and (y > 0 or not self.log_y)]))
        all_points = [point for _, points in data for point in points]
        if not all_points:
            p.setPen(QColor("#728298"))
            p.drawText(area, Qt.AlignmentFlag.AlignCenter, "Start simulation to see the model response\n启动模拟，观察过程响应")
            return
        xs, ys = zip(*all_points)
        xmin, xmax = min(xs), max(xs)
        ymin, ymax = min(ys), max(ys)
        if xmax-xmin < 1e-9:
            xmax = xmin+1
        pad = (ymax-ymin)*.09 or max(abs(ymax)*.05, .1)
        ymin -= pad; ymax += pad
        for index in range(5):
            fraction = index/4
            x = area.left()+area.width()*fraction
            y = area.bottom()-area.height()*fraction
            p.setPen(QColor("#e7edf3"))
            p.drawLine(QPointF(x, area.top()), QPointF(x, area.bottom()))
            p.drawLine(QPointF(area.left(), y), QPointF(area.right(), y))
            p.setPen(QColor("#60758b"))
            p.drawText(QRectF(x-30, area.bottom()+7, 60, 17), Qt.AlignmentFlag.AlignCenter, f"{xmin+(xmax-xmin)*fraction:.3g}")
            value = ymin+(ymax-ymin)*fraction
            tick = f"1e{value:.1f}" if self.log_y else f"{value:.3g}"
            p.drawText(QRectF(4, y-9, 57, 18), Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter, tick)
        p.setPen(QColor("#71869a")); p.drawRect(area)
        p.save(); p.setClipRect(area)
        for index, (name, points) in enumerate(data):
            p.setPen(QPen(QColor(COLOURS[index % len(COLOURS)]), 2.3))
            previous = None
            for x, y in points:
                point = QPointF(area.left()+(x-xmin)/(xmax-xmin)*area.width(), area.bottom()-(y-ymin)/(ymax-ymin)*area.height())
                if previous is not None:
                    p.drawLine(previous, point)
                else:
                    p.drawEllipse(point, 2, 2)
                previous = point
        p.restore()
        x = 20
        for index, (name, _) in enumerate(data):
            p.setPen(QPen(QColor(COLOURS[index % len(COLOURS)]), 3)); p.drawLine(x, 41, x+16, 41)
            p.setPen(QColor("#526b82")); p.drawText(x+23, 45, name)
            x += max(130, len(name)*7+45)
        p.setPen(QColor("#5f7388"))
        p.drawText(QRectF(area.left(), self.height()-23, area.width(), 18), Qt.AlignmentFlag.AlignCenter, self.xlabel)
        p.save(); p.translate(15, area.center().y()); p.rotate(-90)
        p.drawText(QRectF(-area.height()/2, -10, area.height(), 18), Qt.AlignmentFlag.AlignCenter, self.ylabel)
        p.restore()


class Studio(LabWindow):
    def __init__(self, config, config_path=None):
        self.controller = None
        self.language = "en"
        self.project_id = "supply_sweep"
        self.run_start = self.command_start = 0
        self.saved_terminal = None
        self.recorded_points = []
        self._source_progress = {}
        self._recovery_stops = None
        super().__init__(config, config_path)
        manual = self.takeCentralWidget()
        self.setWindowTitle(f"EPICS Laboratory Studio · 实验室工作台 · {ROOT.name}")
        self.resize(1320, 940)
        self.setStyleSheet(STYLE)
        root = QWidget(); root.setObjectName("studioRoot"); self.setCentralWidget(root)
        layout = QHBoxLayout(root); layout.setContentsMargins(16,16,16,16); layout.setSpacing(16)
        side = QFrame(); side.setObjectName("side"); side.setFixedWidth(225)
        sidebar = QVBoxLayout(side); sidebar.setContentsMargins(16,20,16,20); sidebar.setSpacing(12)
        sidebar.addWidget(label("EPICS\nLABORATORY STUDIO", "section"))
        sidebar.addWidget(label("Guided experiments\n完整实验与过程控制", "muted"))
        self.project_buttons = {}
        for pid, definition in PROJECTS.items():
            button = QPushButton(); button.setCheckable(True); button.setMinimumHeight(64)
            button.clicked.connect(lambda checked=False, pid=pid: self.select_project(pid))
            sidebar.addWidget(button); self.project_buttons[pid] = button
        self.manual_nav = QPushButton("Manual controls / 手动控制")
        self.manual_nav.clicked.connect(self.show_manual); sidebar.addWidget(self.manual_nav)
        self.manual_guide = QPushButton("Build and setup guide\n搭建与安装手册")
        self.manual_guide.clicked.connect(self.open_studio_guide); sidebar.addWidget(self.manual_guide)
        self.lang_button = QPushButton("English / 中文"); self.lang_button.clicked.connect(self.toggle_language); sidebar.addWidget(self.lang_button)
        sidebar.addStretch()
        sidebar.addWidget(label("SIM ONLY · LOCALHOST\nCalculated signals\nPhysical hardware unverified\n仅本机模拟，实物未验收", "muted"))
        layout.addWidget(side)
        self.stack = QStackedWidget(); layout.addWidget(self.stack, 1)
        self.experiment_page = QWidget(); self.stack.addWidget(self.experiment_page)
        scroll = QScrollArea(); scroll.setWidgetResizable(True); scroll.setWidget(manual); self.stack.addWidget(scroll)
        page = QVBoxLayout(self.experiment_page); page.setContentsMargins(0,0,0,0); page.setSpacing(12)
        title_row = QHBoxLayout()
        self.project_heading = label("", "heading"); title_row.addWidget(self.project_heading,1)
        self.health = label("SIM · waiting / 等待连接"); self.health.setStyleSheet("background:#e3edf4;color:#536c80;padding:9px;border-radius:7px")
        title_row.addWidget(self.health); page.addLayout(title_row)
        self.project_description = label("", "muted"); page.addWidget(self.project_description)
        command_row = QHBoxLayout()
        self.studio_start = QPushButton("Start simulation / 启动模拟"); self.studio_start.clicked.connect(self.start_simulation)
        self.studio_enable = QPushButton("Enable outputs / 使能输出"); self.studio_enable.clicked.connect(self.enable_outputs)
        self.profile = QComboBox(); self.profile.addItem("Quick preview / 快速预览", "QUICK"); self.profile.addItem("Full experiment / 完整实验", "FULL")
        self.run_button = QPushButton("Run experiment / 运行实验"); self.run_button.setObjectName("primary"); self.run_button.clicked.connect(self.run_project)
        self.studio_stop = QPushButton("STOP all / 全部停止"); self.studio_stop.setObjectName("stop"); self.studio_stop.clicked.connect(self.stop_outputs)
        for widget in (self.studio_start,self.studio_enable,self.profile,self.run_button,self.studio_stop): command_row.addWidget(widget)
        page.addLayout(command_row)
        # Keep STOP visible while the scientific content scrolls on laptop screens.
        body = QWidget()
        self.dashboard_scroll = QScrollArea()
        self.dashboard_scroll.setWidgetResizable(True)
        self.dashboard_scroll.setWidget(body)
        page.addWidget(self.dashboard_scroll, 1)
        page = QVBoxLayout(body)
        page.setContentsMargins(0, 0, 0, 0)
        page.setSpacing(12)
        self.metrics = []; grid = QHBoxLayout()
        for index in range(4):
            host, box = card(); name=label("—", "muted"); value=label("—"); value.setStyleSheet("font-size:25px;font-weight:650;color:#173b50")
            box.addWidget(name); box.addWidget(value); grid.addWidget(host,1); self.metrics.append((name,value))
        page.addLayout(grid)
        plot_row = QHBoxLayout(); self.plot_primary=Plot();self.plot_secondary=Plot()
        plot_row.addWidget(self.plot_primary,3); plot_row.addWidget(self.plot_secondary,2);page.addLayout(plot_row,2)
        execution, execution_box = card()
        self.execution_card = execution
        self.phase_label = label("", "section"); execution_box.addWidget(self.phase_label)
        self.progress_bar = QProgressBar(); self.progress_bar.setRange(0,1000); self.progress_bar.setTextVisible(False); execution_box.addWidget(self.progress_bar)
        self.instruction = label(); execution_box.addWidget(self.instruction)
        self.phase_list = label("", "muted"); execution_box.addWidget(self.phase_list)
        page.addWidget(execution)
        self.point_table = QTableWidget(0,4); self.point_table.setMaximumHeight(145); self.point_table.setAlternatingRowColors(True)
        self.point_table.horizontalHeader().setStretchLastSection(True);page.addWidget(self.point_table,1)
        result_row = QHBoxLayout()
        self.studio_save = QPushButton("Save experiment / 保存实验");self.studio_save.clicked.connect(self.save_project)
        self.studio_open = QPushButton("Open report / 打开报告");self.studio_open.clicked.connect(self.open_result)
        self.studio_reopen = QPushButton("Reopen / 重开");self.studio_reopen.clicked.connect(self.choose_bundle)
        self.reset_button = QPushButton("Reset model / 复位模型");self.reset_button.clicked.connect(self.reset_model)
        self.shutdown_button = QPushButton("Stop simulation / 结束模拟");self.shutdown_button.clicked.connect(self.stop_simulation)
        for widget in (self.studio_save,self.studio_open,self.studio_reopen,self.reset_button,self.shutdown_button):result_row.addWidget(widget)
        page.addLayout(result_row)
        self.studio_result_path=label("No saved experiment / 尚无保存实验", "muted");self.studio_result_path.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse);page.addWidget(self.studio_result_path)
        self.studio_message=label("Start simulation. Select a project, enable outputs, then run. / 启动模拟、选择实验、使能，然后运行。", "muted");page.addWidget(self.studio_message)
        self.family_box.currentIndexChanged.connect(self.manual_family_changed)
        self.timer = QTimer(self);self.timer.setInterval(150);self.timer.timeout.connect(self.tick_project);self.timer.start()
        self.select_project(self.project_id)

    def definition(self):
        return PROJECTS[self.project_id]

    def running(self):
        return self.controller is not None and str(self.controller.state).upper() in ACTIVE

    def current_snapshot(self):
        if not (self.snapshots and self.worker and not self.read_only):
            return None
        return dict(self.snapshots[-1], evidence_class="STUDIO_LOCALHOST_CA_SIM")

    def source_fresh(self, family, values):
        # The synthetic source timestamp is model time, not the wall clock.
        pair = (values.get("HEARTBEAT"), values.get("TIMESTAMP"))
        now = time.monotonic()
        previous, advanced = self._source_progress.get(family, (None, now))
        if pair != previous:
            advanced = now
            self._source_progress[family] = (pair, advanced)
        age = values.get("DATA:AGE", math.inf)
        return bool(self.worker and not self.read_only and self.snapshots
                    and values.get("QUALITY") == "GOOD" and values.get("CONNECTED") == 1
                    and time.time()-self.snapshots[-1]["timestamp"] < 1.5
                    and isinstance(age, (int, float)) and 0 <= age <= 1.5
                    and now-advanced < 1.5 and not self.last_error)

    def select_project(self, project_id):
        if self.running():
            self.stop_outputs()
        self.project_id = project_id
        family = PROJECTS[project_id]["family"]
        self.family_box.setCurrentIndex(self.family_box.findData(family))
        self.stack.setCurrentIndex(0)
        self.render_studio()

    def manual_family_changed(self):
        if self.running():
            self.controller.cancel("family changed")

    def show_manual(self):
        if self.running():self.stop_outputs()
        self.stack.setCurrentIndex(1)

    def toggle_language(self):
        self.language = "zh" if self.language == "en" else "en"
        self.render_studio()

    def reset_model(self):
        self.stop_simulation()
        if self.worker is None:self.start_simulation()

    def run_project(self):
        if self.running() or self.read_only:return
        self.run_start=max(0,len(self.snapshots)-1);self.command_start=max(0,len(self.commands)-2)
        self.saved_terminal=None;self.recorded_points=[]
        self.controller=ProjectController(self.submit,self.current_snapshot)
        try:
            self.controller.start(self.project_id,self.profile.currentData())
            self.studio_message.setText("Experiment started; phase requests and actual CA observations are recorded. / 实验开始，记录步骤请求与真实 CA 观察。")
        except Exception as error:
            self.studio_message.setText(str(error))
        self.render_studio()

    def tick_project(self):
        if self.running():
            try:self.controller.tick()
            except Exception as error:
                self.controller.cancel(str(error));self.studio_message.setText(str(error))
        if self.controller and str(self.controller.state).upper() in FINISHED and self.saved_terminal is None:
            if self.snapshots and len(self.snapshots)>self.run_start:
                self.save_project(auto=True)
        self.render_studio()

    def stop_outputs(self):
        if self.controller and self.running():self.controller.cancel("operator STOP")
        super().stop_outputs()

    def stop_simulation(self):
        if self.controller and self.running():self.controller.cancel("simulation stopped")
        super().stop_simulation()

    def failed(self,message,generation):
        super().failed(message,generation)
        if generation!=self.generation or self.read_only:return
        if self.running():self.controller.cancel("CA request error: "+message)
        if self.worker:
            previous=self.snapshots[-1]["values"] if self.snapshots else {}
            self._recovery_stops={family:previous.get(family,{}).get("STOP:ACK",0) for family in FAMILIES}
            super().stop_outputs()
            self.last_error=message[:240]

    def received(self,snapshot,generation):
        if generation!=self.generation or self.read_only:return
        if self.last_error and self._recovery_stops is not None:
            values=snapshot.get("values",{})
            recovered=all(values.get(family,{}).get("QUALITY")=="GOOD"
                          and values[family].get("CONNECTED")==1
                          and values[family].get("OUTPUT:ENABLED")==0
                          and values[family].get("STOP:ACK",0)>baseline
                          and 0<=values[family].get("DATA:AGE",math.inf)<=1.5
                          for family,baseline in self._recovery_stops.items())
            if recovered and -1<=time.time()-snapshot.get("timestamp",0)<=1.5:
                self.last_error="";self._recovery_stops=None
                self.studio_message.setText("Connection recovered; STOP confirmed. Enable explicitly for a new experiment. / 连接恢复且停止已确认；新实验需要重新明确使能。")
        super().received(snapshot,generation)

    def render(self):
        super().render()
        if hasattr(self,"stack"):self.render_studio()

    def render_studio(self):
        if not hasattr(self,"studio_start"):return
        definition=self.definition();family=definition["family"]
        title=definition.get("title_"+self.language,definition.get("title_en",self.project_id))
        self.project_heading.setText(title)
        self.project_description.setText(definition.get("purpose_"+self.language,"Guided sequence, live response and saved analysis / 引导序列、实时响应与保存分析"))
        for pid,button in self.project_buttons.items():
            short={"vacuum_cycle":"Vacuum cycle\n真空循环","supply_sweep":"Voltage current sweep\n电压电流扫描","thermal_response":"Temperature response\n温度响应"}
            button.setText(short.get(pid,pid));button.setChecked(pid==self.project_id);button.setEnabled(not self.running() or pid==self.project_id)
        values=self.snapshots[-1]["values"].get(family,{}) if self.snapshots else {}
        live=bool(self.worker) and not self.read_only
        fresh=self.source_fresh(family, values)
        enabled=fresh and bool(values.get("OUTPUT:ENABLED"))
        state=str(self.controller.state).upper() if self.controller and getattr(self.controller,"project_id",self.project_id)==self.project_id else "IDLE"
        self.health.setText("RECORDED / 记录" if self.read_only else f"SIM · {'GOOD' if fresh else 'WAIT / 等待'} · {family}")
        self.health.setStyleSheet("background:"+("#e1f1eb;color:#25624e" if fresh else "#e7edf4;color:#64758a")+";padding:9px;border-radius:7px")
        self.studio_start.setEnabled(self.worker is None and self.process is None)
        self.studio_enable.setEnabled(live and fresh and not enabled and not self.running())
        self.run_button.setEnabled(enabled and not self.running())
        self.studio_stop.setEnabled(live);self.shutdown_button.setEnabled(bool(self.worker or self.process));self.reset_button.setEnabled(not self.running())
        self.profile.setEnabled(not self.running());self.studio_save.setEnabled(bool(self.snapshots) and self.controller is not None and not self.running() and not self.read_only)
        self.studio_open.setEnabled(self.last_bundle is not None)
        suffixes=MODEL_INFO[family]["readbacks"][:4]
        for index,(name,value) in enumerate(self.metrics):
            suffix=suffixes[index] if index<len(suffixes) else "QUALITY"
            spec=SPECS[family].get(suffix,{})
            name.setText(spec.get("label_"+self.language) or suffix)
            actual=values.get(suffix,"—")
            rendered=f"{actual:.5g}" if isinstance(actual,(int,float)) else str(actual)
            value.setText(rendered+" "+spec.get("unit",""))
        phase=getattr(self.controller,"current_phase",{}) if self.controller else {}
        phase=phase or {}
        phase_title=phase.get("title_"+self.language,phase.get("name_"+self.language,phase.get("id",""))) if isinstance(phase,dict) else str(phase)
        self.phase_label.setText(f"{state} · {phase_title}")
        self.progress_bar.setValue(round(max(0,min(1,getattr(self.controller,"progress",0) if self.controller else 0))*1000))
        if self.read_only:instruction="Read-only record. Start a new simulation to perform a new experiment. / 只读记录；启动新模拟后再实验。"
        elif not self.worker:instruction="1 Start simulation → 2 Enable outputs → 3 Run experiment / 启动模拟 → 使能输出 → 运行实验"
        elif not enabled and not self.running():instruction="Wait for fresh data, then Enable outputs. Thermal response needs a fresh model near 22°C. / 等待新鲜数据，再使能；温度响应需要新模型约 22℃。"
        elif self.running():instruction="Executing the selected phase. STOP all cancels queued work and stops outputs. / 正在执行当前阶段；全部停止会取消排队操作并停止输出。"
        else:instruction="Save/Open the report to inspect phase means, curves, CSV and raw-data integrity. / 保存并打开报告，查看阶段均值、曲线、CSV 及原始数据完整性。"
        self.instruction.setText(instruction)
        phases=definition.get("phases",[])
        self.phase_list.setText("  →  ".join(str(item.get("title_"+self.language,item.get("name_"+self.language,item.get("id",index+1)))) for index,item in enumerate(phases)))
        snapshots=self.snapshots[self.run_start:] if self.controller and not self.read_only else self.snapshots
        snapshots=snapshots[-1600:]
        origin=snapshots[0]["timestamp"] if snapshots else 0
        def timeseries(suffix):return [(row["timestamp"]-origin,float(row["values"][family][suffix])) for row in snapshots if family in row["values"] and isinstance(row["values"][family].get(suffix),(int,float))]
        if family=="SUPPLY":
            self.plot_primary.set_data("Voltage ramp / 电压响应",[("Readback / 读回",timeseries("VOLTAGE:RB")),("Request / 请求",timeseries("VOLTAGE:CMD"))],"Elapsed / s","Voltage / V")
            pairs=[(float(row["values"][family]["VOLTAGE:RB"]),float(row["values"][family]["CURRENT:RB"])) for row in snapshots if family in row["values"]]
            self.plot_secondary.set_data("Current versus voltage / 电流电压",[("Model / 模型",pairs)],"Voltage / V","Current / A")
        elif family=="VACUUM":
            self.plot_primary.set_data("Pump, leak and recovery / 抽气与恢复",[("Pressure / 压强",timeseries("PRESSURE:RB"))],"Elapsed / s","Pressure / mbar",True)
            self.plot_secondary.set_data("Gas admission / 进气",[("Flow / 流量",timeseries("FLOW:ACK"))],"Elapsed / s","Flow / sccm")
        else:
            self.plot_primary.set_data("Temperature response / 温度响应",[("Readback / 读回",timeseries("TEMP:RB")),("Setpoint / 设定",timeseries("SETPOINT:ACK"))],"Elapsed / s","Temperature / °C")
            self.plot_secondary.set_data("Controller effort / 控制输出",[("Heater / 加热",timeseries("HEATER:RB"))],"Elapsed / s","Heater / %")
        results=getattr(self.controller,"results",{}) if self.controller else {}
        matching=self.controller and getattr(self.controller,"project_id",self.project_id)==self.project_id
        points=self.recorded_points if self.read_only else results.get("points",[]) if isinstance(results,dict) and matching else []
        self.point_table.setHorizontalHeaderLabels(["Phase / 阶段","Observation / 观察","Value / 数值","Quality / 质量"])
        self.point_table.setRowCount(len(points))
        for row,point in enumerate(points):
            mean=point.get("means",point.get("values",point))
            numeric=[(key,value) for key,value in mean.items() if isinstance(value,(int,float)) and key not in {"timestamp","duration_s","samples"}]
            shown=" · ".join(f"{key}={value:.4g}" for key,value in numeric[:3])
            for column,text in enumerate((str(point.get("phase_id",point.get("phase",row+1))),str(point.get("samples",point.get("sample_count","")))+" samples",shown,str(point.get("quality","GOOD")))):self.point_table.setItem(row,column,QTableWidgetItem(text))
        self.point_table.resizeColumnsToContents()

    def save_project(self,checked=False,auto=False):
        if self.read_only or not self.controller:return
        snapshots=self.snapshots[self.run_start:]
        if not snapshots:return
        try:
            destination=ROOT/"outputs"/datetime.now().strftime(f"studio-{self.project_id}-%Y%m%d-%H%M%S-%f")
            self.last_bundle=save_bundle(destination,self.config,snapshots,self.commands[self.command_start:])
            definition=dict(PROJECTS[getattr(self.controller,"project_id",self.project_id)])
            definition["run_state"]=str(self.controller.state)
            export_project(destination,self.controller.results,self.controller.events,definition)
            self.saved_terminal=str(destination)
            self.studio_result_path.setText(str(destination))
            self.studio_message.setText("Saved experiment. Open report for curves, phase results and reproduction details. / 实验已保存，打开报告查看曲线、分阶段结果与复现信息。")
        except Exception as error:
            # Avoid repeated I/O attempts from the timer after a storage error.
            self.saved_terminal="save_failed"
            self.studio_message.setText("Save failed / 保存失败: "+str(error))
        self.render_studio()

    def open_result(self):
        if self.last_bundle:
            path=self.last_bundle/"project-report.html"
            if not path.exists():path=self.last_bundle/"report.html"
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(path)))

    def choose_bundle(self):
        path=QFileDialog.getExistingDirectory(self,"Reopen experiment / 重开实验",str(ROOT/"outputs"))
        if path:self.open_bundle(path)

    def open_bundle(self,path):
        result = None
        if (Path(path)/"project-results.json").exists() or (Path(path)/"project-manifest.json").exists():
            try:
                result = verify_project(path)
            except Exception as error:
                self.studio_message.setText("Reopen failed / 重开失败: "+str(error))
                return
        super().open_bundle(path)
        if self.read_only:
            self.controller=None;self.recorded_points=[]
            if result is not None:
                self.recorded_points=result.get("points",[])
                if result.get("project_id") in PROJECTS:self.select_project(result["project_id"])
            self.studio_result_path.setText(str(path));self.stack.setCurrentIndex(0);self.render_studio()

    def open_studio_guide(self):
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(ROOT/"site"/f"studio-setup_{self.language}.html")))


def main():
    parser=argparse.ArgumentParser(description="EPICS Laboratory Studio with guided experiments")
    parser.add_argument("--config",default=str(ROOT/"examples/lab_sim.json"));args=parser.parse_args()
    app=QApplication.instance() or QApplication(sys.argv)
    window=Studio(load_config(args.config),args.config);window.show()
    return app.exec()


if __name__=="__main__":raise SystemExit(main())
