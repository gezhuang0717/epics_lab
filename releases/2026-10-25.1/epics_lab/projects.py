"""Guided multi-phase projects over injected, measured simulator snapshots.

This module creates no IOC/client and never enables outputs. Studio supplies
its actual CA snapshots and a nonblocking command-queue callback. Tests may
inject a deterministic model; that is separate from transport evidence.
"""
from __future__ import annotations

import copy
import csv
from datetime import datetime, timezone
import hashlib
import html
import json
import math
from pathlib import Path
import re
import statistics
import time

from .lab_models import MODEL_INFO, SPECS

ROOT = Path(__file__).resolve().parents[1]
MAX_TRACE_POINTS = 40000
MAX_EVENTS = 10000

def _phase(identifier, en, zh, commands, quick, full, *, plateau=False):
    return {"id": identifier, "title_en": en, "title_zh": zh, "commands": commands,
            "hold_s": {"QUICK": float(quick), "FULL": float(full)},
            "plateau": plateau, "minimum_samples": 3}

def _observable(suffix, unit, en, zh):
    return {"suffix": suffix, "unit": unit, "label_en": en, "label_zh": zh}

PROJECTS = {
    "vacuum_cycle": {
        "id": "vacuum_cycle", "family": "VACUUM",
        "title_en": "Vacuum cycle: pump, leak, gas and recovery",
        "title_zh": "真空循环：抽气、漏气、进气与恢复",
        "purpose_en": "Record a complete pressure response and show how a leak differs from a controlled gas load.",
        "purpose_zh": "记录完整压强响应，比较漏气与受控进气负载。",
        "initial_conditions_en": "Start a fresh simulation for the reference 0.001 mbar starting pressure; the recorded actual starting value is retained.",
        "initial_conditions_zh": "参考起始压强为新模拟的 0.001 mbar；始终保留记录中的实际起始值。",
        "expected_en": "Pumping approaches 1e-6 mbar. A 0.003 mbar leak approaches 0.003001 mbar; 2 sccm admitted gas approaches 0.002001 mbar. Recovery closes the valve and removes the leak while pumping.",
        "expected_zh": "抽气趋近 1e-6 mbar；0.003 mbar 漏气使压强趋近 0.003001 mbar；2 sccm 进气使其趋近 0.002001 mbar。恢复阶段关阀并清除漏气、继续抽气。",
        "observables": [_observable("PRESSURE:RB", "mbar", "Pressure", "压强"), _observable("FLOW:ACK", "sccm", "Accepted flow", "已接受流量"), _observable("PUMP:ACK", "", "Pump state", "泵状态"), _observable("VALVE:ACK", "", "Valve state", "阀状态")],
        "plot_kind": "vacuum",
        "phases": [
            _phase("pump_down", "Pump down", "抽真空", {"PUMP:CMD": 1, "VALVE:CMD": 0, "FLOW:CMD": 0., "LEAK:CMD": 0.}, 4, 8),
            _phase("leak", "Inject a leak", "施加漏气", {"PUMP:CMD": 1, "VALVE:CMD": 0, "FLOW:CMD": 0., "LEAK:CMD": .003}, 3, 6),
            _phase("recover_leak", "Recover from leak", "漏气后恢复", {"PUMP:CMD": 1, "VALVE:CMD": 0, "FLOW:CMD": 0., "LEAK:CMD": 0.}, 3, 6),
            _phase("admit_gas", "Admit 2 sccm gas", "通入 2 sccm 气体", {"PUMP:CMD": 1, "VALVE:CMD": 1, "FLOW:CMD": 2., "LEAK:CMD": 0.}, 3, 6),
            _phase("recover_gas", "Close valve and recover", "关阀恢复", {"PUMP:CMD": 1, "VALVE:CMD": 0, "FLOW:CMD": 0., "LEAK:CMD": 0.}, 4, 8),
        ],
    },
    "supply_sweep": {
        "id": "supply_sweep", "family": "SUPPLY",
        "title_en": "Voltage and current sweep with measured plateaus",
        "title_zh": "电压电流扫描与平台读回",
        "purpose_en": "Sweep a 10 ohm load through CV and CC regulation, average actual readbacks at each stable plateau, then compare a higher current limit.",
        "purpose_zh": "对 10 ohm 负载扫描，跨越 CV/CC 状态，平均每个平台的实际读回，再比较较高限流值。",
        "initial_conditions_en": "The first phase commands zero volts. The simulated ramp stays 10 V/s; no model time acceleration is used.",
        "initial_conditions_zh": "首阶段请求零电压。模拟斜率始终为 10 V/s，不加速模型时间。",
        "expected_en": "At 0.4 A limit and 10 ohm, 2 V gives 0.2 A; requests above 4 V plateau at about 4 V/0.4 A. Raising the limit to 0.8 A permits about 8 V/0.8 A for a 10 V request. Accepted request and calculated readback remain separate.",
        "expected_zh": "0.4 A 限流、10 ohm 负载下，2 V 对应 0.2 A；请求超过 4 V 后平台约为 4 V/0.4 A。限流升至 0.8 A 时，请求 10 V 得到约 8 V/0.8 A。请求确认与计算读回分别保留。",
        "observables": [_observable("VOLTAGE:ACK", "V", "Accepted voltage request", "已接受电压请求"), _observable("VOLTAGE:RB", "V", "Voltage readback", "电压读回"), _observable("CURRENT:RB", "A", "Current readback", "电流读回"), _observable("POWER:RB", "W", "Power readback", "功率读回"), _observable("REGULATION", "", "Regulation", "调节状态")],
        "plot_kind": "iv",
        "phases": [
            _phase("zero", "Zero-volt baseline", "零电压基线", {"LOAD:OHM": 10., "CURRENT:LIMIT": .4, "RAMP:RATE": 10., "VOLTAGE:CMD": 0.}, 1, 3, plateau=True),
            *[_phase(f"v{voltage}", f"Request {voltage} V at 0.4 A limit", f"0.4 A 限流时请求 {voltage} V", {"LOAD:OHM": 10., "CURRENT:LIMIT": .4, "RAMP:RATE": 10., "VOLTAGE:CMD": float(voltage)}, 1, 3, plateau=True) for voltage in (2, 4, 6, 8, 10)],
            _phase("higher_limit", "Raise limit to 0.8 A", "限流升至 0.8 A", {"LOAD:OHM": 10., "CURRENT:LIMIT": .8, "RAMP:RATE": 10., "VOLTAGE:CMD": 10.}, 1, 3, plateau=True),
            _phase("return6", "Return to 6 V in CV", "以 CV 返回 6 V", {"LOAD:OHM": 10., "CURRENT:LIMIT": .8, "RAMP:RATE": 10., "VOLTAGE:CMD": 6.}, 1, 3, plateau=True),
            _phase("return0", "Return to zero", "返回零电压", {"LOAD:OHM": 10., "CURRENT:LIMIT": .8, "RAMP:RATE": 10., "VOLTAGE:CMD": 0.}, 1, 3, plateau=True),
        ],
    },
    "thermal_response": {
        "id": "thermal_response", "family": "THERMAL",
        "title_en": "Thermal step, cooling disturbance and recovery",
        "title_zh": "温度阶跃、冷却扰动与恢复",
        "purpose_en": "Record temperature, setpoint and heater response, compare cooling disturbance, then lower the setpoint using passive cooling.",
        "purpose_zh": "记录温度、设定值和加热响应，比较冷却扰动，然后通过被动冷却降低温度。",
        "initial_conditions_en": "Restart the simulation before this project: starting temperature must be 21.5..22.5 degC. Explicitly enable outputs before Run experiment.",
        "initial_conditions_zh": "开始前重启模拟：起始温度需为 21.5..22.5 degC。点击运行实验前必须明确启用输出。",
        "initial_gate": {"suffix": "TEMP:RB", "limits": [21.5, 22.5]},
        "expected_en": "FULL holds each response for 60 s: the 40 degC equilibrium uses about 36% heater; -0.3 degC/s cooling needs about 51%; removing it returns toward 36%; 30 degC uses about 16%. QUICK records transient responses and does not claim equilibrium.",
        "expected_zh": "FULL 每段响应保持 60 s：40 degC 平衡约需 36% 加热；-0.3 degC/s 冷却约需 51%；清除扰动后回到约 36%；30 degC 约需 16%。QUICK 记录瞬态，不声称达到平衡。",
        "observables": [_observable("SETPOINT:ACK", "degC", "Accepted setpoint", "已接受设定值"), _observable("TEMP:RB", "degC", "Temperature", "温度"), _observable("HEATER:RB", "%", "Heater output", "加热输出"), _observable("ERROR:RB", "degC", "Temperature error", "温度误差")],
        "plot_kind": "thermal",
        "phases": [
            _phase("baseline", "Record ambient baseline", "记录环境基线", {"SETPOINT:CMD": 22., "DISTURBANCE:CMD": 0., "KP:CMD": 8., "KI:CMD": .6}, 2, 5),
            _phase("heat40", "Step to 40 degC", "阶跃至 40 degC", {"SETPOINT:CMD": 40., "DISTURBANCE:CMD": 0., "KP:CMD": 8., "KI:CMD": .6}, 15, 60),
            _phase("cooling", "Apply cooling disturbance", "施加冷却扰动", {"SETPOINT:CMD": 40., "DISTURBANCE:CMD": -.3, "KP:CMD": 8., "KI:CMD": .6}, 12, 60),
            _phase("recover", "Remove cooling disturbance", "清除冷却扰动", {"SETPOINT:CMD": 40., "DISTURBANCE:CMD": 0., "KP:CMD": 8., "KI:CMD": .6}, 12, 60),
            _phase("cool30", "Lower setpoint to 30 degC", "设定值降至 30 degC", {"SETPOINT:CMD": 30., "DISTURBANCE:CMD": 0., "KP:CMD": 8., "KI:CMD": .6}, 15, 60),
        ],
    },
}

for _definition in PROJECTS.values():
    _definition["profiles"] = {
        name: {"nominal_hold_s": sum(phase["hold_s"][name] for phase in _definition["phases"]),
               "ack_timeout_s": 5. if name == "QUICK" else 10.,
               "settle_timeout_s": 10. if name == "QUICK" else 20.,
               "stop_timeout_s": 5., "max_snapshot_age_s": 3.,
               "quick_note_en": "Shorter observation only; unchanged plant equations and controller gains.",
               "quick_note_zh": "仅缩短观察时间；过程方程与控制器增益保持不变。"}
        for name in ("QUICK", "FULL")}
    _definition["model"] = copy.deepcopy(MODEL_INFO[_definition["family"]])
    _definition["evidence_boundary_en"] = "Synthetic readbacks from Studio's localhost CA worker; no physical device validation. The controller itself receives snapshots and does not create a transport."
    _definition["evidence_boundary_zh"] = "来自 Studio 本机 CA 客户端的合成读回；未验证实物。控制器只接收快照，不创建通信连接。"

class ProjectError(RuntimeError):
    pass

def _finite(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)

class ProjectController:
    """Finite phased controller. submit must enqueue a list of (family, PV, value).

    current_snapshot returns Studio's latest {timestamp: UTC epoch, values: {...}}
    or None. Commands are never enabled here. Terminal states follow a fresh
    STOP:ACK and disabled readback; an unconfirmed stop terminates as FAILED.
    """
    ACTIVE = {"STARTING", "RUNNING", "WAITING", "STOPPING"}

    def __init__(self, submit, current_snapshot, event_callback=None, clock=time.monotonic, wall_clock=time.time):
        self.submit, self.current_snapshot = submit, current_snapshot
        self.event_callback, self.clock, self.wall_clock = event_callback, clock, wall_clock
        self.project_id, self.state, self.stage = None, "IDLE", "idle"
        self.current_phase, self.phase_index, self.progress = None, -1, 0.
        self.results, self.events, self.reason = {}, [], ""
        self._started = None

    def _event(self, kind, message, now, **data):
        event = {"timestamp": self.wall_clock(), "elapsed_s": 0. if self._started is None else max(0., now-self._started),
                 "kind": kind, "state": self.state, "phase_id": (self.current_phase or {}).get("id"), "message": message, **data}
        if len(self.events) < MAX_EVENTS:
            self.events.append(event)
        if self.event_callback:
            try:
                self.event_callback(event)
            except Exception as error:
                if len(self.events) < MAX_EVENTS:
                    self.events.append({**event, "kind": "callback_error", "message": str(error)[:200]})

    def _snapshot(self, now, *, enabled=True):
        snapshot = self.current_snapshot()
        if not isinstance(snapshot, dict) or not _finite(snapshot.get("timestamp")):
            raise ProjectError("No live timestamped snapshot; start simulation first")
        age = self.wall_clock() - snapshot["timestamp"]
        if age < -1 or age > self.settings["max_snapshot_age_s"]:
            raise ProjectError(f"Client snapshot is stale ({age:.2f} s)")
        values = snapshot.get("values", {}).get(self.definition["family"])
        if not isinstance(values, dict):
            raise ProjectError("Selected family is absent from the live snapshot")
        if enabled:
            if values.get("QUALITY") != "GOOD" or values.get("CONNECTED") != 1 or values.get("FAULT:MODE") != 0:
                raise ProjectError("Source quality/fault/connection gate failed")
            if not _finite(values.get("DATA:AGE")) or not 0 <= values["DATA:AGE"] <= self.settings["max_snapshot_age_s"]:
                raise ProjectError("Source sample age is invalid or stale")
            if values.get("OUTPUT:ENABLED") != 1:
                raise ProjectError("Explicitly Enable outputs before running; project never enables them")
            if not _finite(values.get("HEARTBEAT")) or not _finite(values.get("TIMESTAMP")):
                raise ProjectError("Source heartbeat/timestamp is missing")
            for observable in self.definition["observables"]:
                item = values.get(observable["suffix"])
                if SPECS[self.definition["family"]][observable["suffix"]]["type"] != "string" and not _finite(item):
                    raise ProjectError("Nonfinite or missing observable: " + observable["suffix"])
        return snapshot, values

    def start(self, project_id, profile="QUICK"):
        if self.state in self.ACTIVE:
            raise ProjectError("Stop the current experiment before starting another")
        if project_id not in PROJECTS or profile not in ("QUICK", "FULL"):
            raise ProjectError("Choose a known project and QUICK or FULL profile")
        self.definition = copy.deepcopy(PROJECTS[project_id]); self.settings = self.definition["profiles"][profile]
        now = self.clock()
        if not _finite(now):
            raise ProjectError("Clock must be finite")
        snapshot, values = self._snapshot(now)
        gate = self.definition.get("initial_gate")
        if gate and not gate["limits"][0] <= values[gate["suffix"]] <= gate["limits"][1]:
            raise ProjectError("Thermal project needs a fresh model at 21.5..22.5 degC; reset simulation first")
        self.project_id, self.profile = project_id, profile
        self.current_phase = None
        self.state, self.stage, self.phase_index, self.progress = "STARTING", "starting", -1, 0.
        self._started = self._last_tick = self._last_advance = now
        self._source_pair = (values["HEARTBEAT"], values["TIMESTAMP"])
        self._last_recorded_pair = None
        self.events, self.reason = [], ""
        maximum = sum(phase["hold_s"][profile]+self.settings["ack_timeout_s"]+self.settings["settle_timeout_s"]+5 for phase in self.definition["phases"]) + self.settings["stop_timeout_s"] + 5
        self._global_deadline = now + maximum
        self.results = {"schema_version": 1, "project_id": project_id, "family": self.definition["family"], "profile": profile,
            "state": self.state, "started_utc": self.wall_clock(), "maximum_duration_s": maximum,
            "source_evidence_class": snapshot.get("evidence_class", "INJECTED_SNAPSHOT_SOURCE"),
            "initial_values": copy.deepcopy(values), "points": [], "trace": [], "stop_confirmed": False,
            "evidence_boundary": "Controller derives observations from supplied snapshots; transport evidence belongs to Studio and the base recording; no hardware validation."}
        self._event("started", self.definition["title_en"], now, profile=profile)
        self._enter_phase(now)
        return self.state

    def _enter_phase(self, now):
        self.phase_index += 1
        if self.phase_index == len(self.definition["phases"]):
            self._begin_stop("COMPLETED", "All phases recorded", now); return
        self.current_phase = self.definition["phases"][self.phase_index]
        self._phase_started, self._hold_started, self._stable_since = now, None, None
        self._hold_source_started = None
        self._samples = []
        self._ack_deadline = now + self.settings["ack_timeout_s"]
        self._phase_deadline = now + self.current_phase["hold_s"][self.profile] + self.settings["ack_timeout_s"] + self.settings["settle_timeout_s"] + 5
        self.state, self.stage = "WAITING", "awaiting_ack"
        commands = [(self.definition["family"], suffix, value) for suffix, value in self.current_phase["commands"].items()]
        commands.sort(key=lambda item: item[1] == "VOLTAGE:CMD")
        self._event("phase_requested", self.current_phase["title_en"], now, commands=commands)
        try:
            self.submit(commands)
        except Exception as error:
            self._begin_stop("FAILED", "Command queue rejected phase: " + str(error), now)

    def _acked(self, values):
        acknowledgements = {"PUMP:CMD": "PUMP:ACK", "VALVE:CMD": "VALVE:ACK", "FLOW:CMD": "FLOW:ACK", "VOLTAGE:CMD": "VOLTAGE:ACK", "SETPOINT:CMD": "SETPOINT:ACK"}
        for suffix, expected in self.current_phase["commands"].items():
            for key in (suffix, acknowledgements.get(suffix, suffix)):
                actual = values.get(key)
                if not _finite(actual) or not math.isclose(actual, expected, rel_tol=1e-8, abs_tol=1e-8):
                    return False
        return True

    def _stable(self, values):
        if not self.current_phase["plateau"]:
            return True
        command = self.current_phase["commands"]
        target = min(command["VOLTAGE:CMD"], command["CURRENT:LIMIT"] * command["LOAD:OHM"])
        return abs(values["VOLTAGE:RB"]-target) <= .03 and abs(values["CURRENT:RB"]-target/command["LOAD:OHM"]) <= .003

    def _record(self, snapshot, values, now):
        pair = (values["HEARTBEAT"], values["TIMESTAMP"])
        if pair == self._last_recorded_pair:
            return
        if len(self.results["trace"]) >= MAX_TRACE_POINTS:
            raise ProjectError("Trace point bound reached")
        self._last_recorded_pair = pair
        row = {"timestamp": snapshot["timestamp"], "elapsed_s": now-self._started,
               "phase_id": self.current_phase["id"], "stage": self.stage,
               "source_heartbeat": values["HEARTBEAT"], "source_timestamp": values["TIMESTAMP"],
               "quality": values["QUALITY"], "data_age_s": values["DATA:AGE"],
               "requested": dict(self.current_phase["commands"]),
               "values": {item["suffix"]: values[item["suffix"]] for item in self.definition["observables"]}}
        self.results["trace"].append(row)
        if self.stage == "holding":
            self._samples.append(row)

    def _point(self, now):
        means, minima, maxima = {}, {}, {}
        for observable in self.definition["observables"]:
            suffix = observable["suffix"]
            numeric = [row["values"][suffix] for row in self._samples if _finite(row["values"][suffix])]
            if numeric:
                means[suffix] = statistics.fmean(numeric); minima[suffix] = min(numeric); maxima[suffix] = max(numeric)
        self.results["points"].append({"phase_id": self.current_phase["id"], "title_en": self.current_phase["title_en"],
            "title_zh": self.current_phase["title_zh"], "elapsed_s": now-self._started,
            "hold_duration_s": now-self._hold_started, "nominal_hold_s": self.current_phase["hold_s"][self.profile],
            "source_hold_started": self._hold_source_started,
            "source_hold_duration_s": self._samples[-1]["source_timestamp"]-self._hold_source_started,
            "samples": len(self._samples), "means": means, "minima": minima, "maxima": maxima,
            "last_values": copy.deepcopy(self._samples[-1]["values"]), "requested": dict(self.current_phase["commands"]),
            "statistic": "Arithmetic mean of unique source samples during acknowledged hold; supply plateaus require settled readbacks.", "quality": "GOOD"})

    def _begin_stop(self, terminal, reason, now):
        if self.state == "STOPPING":
            if terminal != "COMPLETED":
                self._terminal, self.reason = terminal, reason
            return
        self._terminal, self.reason = terminal, str(reason)[:500]
        self.state, self.stage = "STOPPING", "awaiting_stop_ack"
        self.results["state"] = self.state
        self._stop_deadline = now + self.settings["stop_timeout_s"]
        try:
            snapshot = self.current_snapshot() or {}
            values = snapshot.get("values", {}).get(self.definition["family"], {})
            self._stop_baseline = values.get("STOP:ACK", 0)
            self.submit([(self.definition["family"], "STOP", 1)])
            self._event("stop_requested", self.reason, now, terminal_after_confirmation=terminal)
        except Exception as error:
            self._finish("FAILED", self.reason+"; STOP could not be queued: "+str(error), now, False)

    def _finish(self, state, reason, now, confirmed):
        self.state, self.stage, self.reason = state, "finished", reason
        if state == "COMPLETED":
            self.progress = 1.
        self.results.update(state=state, reason=reason, finished_utc=self.wall_clock(), duration_s=max(0., now-self._started), stop_confirmed=confirmed)
        self._event("finished", reason, now, stop_confirmed=confirmed)

    def cancel(self, reason="operator"):
        if self.state in self.ACTIVE:
            self._begin_stop("CANCELLED", reason, self.clock())
        return self.state

    def tick(self, now=None):
        if self.state not in self.ACTIVE:
            return self.state
        now = self.clock() if now is None else now
        if not _finite(now) or now < self._last_tick:
            self._begin_stop("FAILED", "Invalid or backwards controller clock", self._last_tick); return self.state
        self._last_tick = now
        if self.state == "STOPPING":
            try:
                snapshot, values = self._snapshot(now, enabled=False)
                if values.get("OUTPUT:ENABLED") == 0 and _finite(values.get("STOP:ACK")) and values["STOP:ACK"] > self._stop_baseline:
                    self._finish(self._terminal, self.reason, now, True)
                    return self.state
            except Exception:
                pass
            if now >= self._stop_deadline:
                self._finish("FAILED", self.reason+"; STOP acknowledgement not confirmed before deadline", now, False)
            return self.state
        try:
            if now > self._global_deadline or now > self._phase_deadline:
                raise ProjectError("Finite project/phase deadline exceeded")
            snapshot, values = self._snapshot(now)
            pair = (values["HEARTBEAT"], values["TIMESTAMP"])
            if pair != self._source_pair:
                self._source_pair, self._last_advance = pair, now
            elif now-self._last_advance > self.settings["max_snapshot_age_s"]:
                raise ProjectError("Source heartbeat stopped advancing")
            self._record(snapshot, values, now)
            if self.stage == "awaiting_ack":
                if self._acked(values):
                    self.stage = "settling" if self.current_phase["plateau"] else "holding"
                    self.state = "RUNNING"
                    self._settle_deadline = now+self.settings["settle_timeout_s"]
                    if self.stage == "holding":
                        self._hold_started, self._hold_source_started = now, values["TIMESTAMP"]
                    self._event("phase_acknowledged", self.current_phase["title_en"], now)
                elif now > self._ack_deadline:
                    raise ProjectError("Phase command/readback acknowledgement timed out")
            else:
                if not self._acked(values):
                    raise ProjectError("Accepted phase settings changed during the experiment")
                if self.stage == "settling":
                    if self._stable(values):
                        if self._stable_since is None: self._stable_since = now
                        if now-self._stable_since >= .4:
                            self.stage, self._hold_started = "holding", now
                            self._hold_source_started = values["TIMESTAMP"]
                            self._event("plateau_settled", "Measured voltage/current plateau settled", now)
                    else:
                        self._stable_since = None
                    if now > self._settle_deadline:
                        raise ProjectError("Measured plateau did not settle before deadline")
                elif self.stage == "holding":
                    if self.current_phase["plateau"] and not self._stable(values):
                        raise ProjectError("Measured plateau left its voltage/current tolerance")
                    elapsed = now-self._hold_started
                    source_elapsed = values["TIMESTAMP"]-self._hold_source_started
                    if source_elapsed < 0:
                        raise ProjectError("Source timestamp went backwards during hold")
                    # A cached response cannot stand in for an observed full hold.
                    observed_hold = min(elapsed, source_elapsed)
                    fraction = min(1., observed_hold/self.current_phase["hold_s"][self.profile])
                    self.progress = (self.phase_index+fraction)/len(self.definition["phases"])
                    if observed_hold >= self.current_phase["hold_s"][self.profile] and len(self._samples) >= self.current_phase["minimum_samples"]:
                        self._point(now)
                        self._event("phase_completed", self.current_phase["title_en"], now, samples=len(self._samples))
                        self._enter_phase(now)
            self.results["state"] = self.state
        except Exception as error:
            self._begin_stop("FAILED", str(error), now)
        return self.state

def _digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def _svg_plot(results, definition):
    """Editable SVG from recorded samples and plateau means, never predictions."""
    trace, points = results.get("trace", []), results.get("points", [])
    panels = []
    if definition["plot_kind"] == "iv":
        panels.append(("Measured plateau current versus voltage / 平台电流电压", "Voltage / V", "Current / A", [("Plateaus", [(p["means"]["VOLTAGE:RB"], p["means"]["CURRENT:RB"]) for p in points])], False))
        panels.append(("Recorded voltage response / 记录电压响应", "Elapsed / s", "Voltage / V", [(suffix, [(row["elapsed_s"], row["values"][suffix]) for row in trace]) for suffix in ("VOLTAGE:ACK", "VOLTAGE:RB")], False))
    elif definition["plot_kind"] == "vacuum":
        panels.append(("Recorded pressure / 记录压强 (log10 scale)", "Elapsed / s", "Pressure / mbar", [("PRESSURE:RB", [(row["elapsed_s"], row["values"]["PRESSURE:RB"]) for row in trace])], True))
        panels.append(("Accepted gas flow / 已接受流量", "Elapsed / s", "Flow / sccm", [("FLOW:ACK", [(row["elapsed_s"], row["values"]["FLOW:ACK"]) for row in trace])], False))
    else:
        panels.append(("Recorded temperature response / 记录温度响应", "Elapsed / s", "Temperature / degC", [(suffix, [(row["elapsed_s"], row["values"][suffix]) for row in trace]) for suffix in ("SETPOINT:ACK", "TEMP:RB")], False))
        panels.append(("Recorded heater effort / 记录加热输出", "Elapsed / s", "Heater / %", [("HEATER:RB", [(row["elapsed_s"], row["values"]["HEATER:RB"]) for row in trace])], False))
    pieces = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 720"><rect width="1100" height="720" fill="white"/>']
    colors = ("#087f8c", "#c06833", "#7354a0")
    for panel, (title, xlabel, ylabel, series, logarithmic) in enumerate(panels):
        top = 35+panel*350
        valid = [(name, [(x, math.log10(y) if logarithmic else y) for x,y in rows if _finite(x) and _finite(y) and (not logarithmic or y>0)]) for name,rows in series]
        flat = [pair for _, rows in valid for pair in rows]
        pieces.append(f'<text x="85" y="{top}" font-family="sans-serif" font-size="18">{html.escape(title)}</text>')
        if not flat:
            pieces.append(f'<text x="85" y="{top+60}">No recorded samples / 尚无记录采样</text>'); continue
        xmin,xmax=min(x for x,y in flat),max(x for x,y in flat)
        ymin,ymax=min(y for x,y in flat),max(y for x,y in flat)
        if xmax==xmin: xmax=xmin+1
        if ymax==ymin: ymax=ymin+1
        pieces.append(f'<path d="M85 {top+35}V{top+265}H1050" stroke="#657386" fill="none"/>')
        for step in range(5):
            value=ymin+(ymax-ymin)*step/4; y=top+265-230*step/4
            label=f'{10**value:.3g}' if logarithmic else f'{value:.4g}'
            pieces.append(f'<path d="M85 {y:.2f}H1050" stroke="#e0e8ed"/><text x="10" y="{y+4:.2f}" font-size="12">{label}</text>')
        for index,(name,rows) in enumerate(valid):
            coordinates=" ".join(f'{85+965*(x-xmin)/(xmax-xmin):.2f},{top+265-230*(y-ymin)/(ymax-ymin):.2f}' for x,y in rows)
            pieces.append(f'<polyline points="{coordinates}" stroke="{colors[index%len(colors)]}" stroke-width="2.5" fill="none"/>')
            if definition["plot_kind"]=="iv" and panel==0:
                for x,y in rows:
                    pieces.append(f'<circle cx="{85+965*(x-xmin)/(xmax-xmin):.2f}" cy="{top+265-230*(y-ymin)/(ymax-ymin):.2f}" r="5" fill="{colors[index%len(colors)]}"/>')
            pieces.append(f'<text x="{85+index*330}" y="{top+290}" fill="{colors[index%len(colors)]}" font-size="13">{html.escape(name)}</text>')
        pieces.append(f'<text x="85" y="{top+315}" font-size="13">{html.escape(xlabel)}: {xmin:.3g} .. {xmax:.3g}; {html.escape(ylabel)}</text>')
    return "".join(pieces)+"</svg>"

def export_project(bundle_path, results, events, definition):
    """Add derived artifacts to an already complete immutable raw run bundle.

    Returns project-report.html. No raw file or existing derived output is
    overwritten. project-manifest.json binds base manifest, raw hashes,
    definition, current sources and every derived data/plot/report file.
    """
    from .recording import reopen
    path = Path(bundle_path).resolve()
    if not path.is_relative_to(ROOT.resolve()):
        raise ValueError("Project export must stay inside this release")
    manifest, snapshots = reopen(path)
    if not isinstance(results, dict) or results.get("project_id") != definition.get("id"):
        raise ValueError("Project result/definition mismatch")
    if len(results.get("trace", [])) > MAX_TRACE_POINTS or len(events) > MAX_EVENTS:
        raise ValueError("Project export exceeds bounded sample/event limit")
    encoded_results = json.dumps(results, indent=2, allow_nan=False)
    encoded_events = [json.dumps(event, allow_nan=False) for event in events]
    names = ("project-results.json", "project-events.jsonl", "project-points.csv", "project-trace.csv", "project-trend.svg", "project-report.html", "project-manifest.json")
    if any((path/name).exists() for name in names):
        raise FileExistsError("Project derived files already exist; save a new base bundle")
    suffixes = [item["suffix"] for item in definition["observables"]]
    units = {item["suffix"]:item["unit"] for item in definition["observables"]}
    try:
        (path/"project-results.json").write_text(encoded_results+"\n")
        (path/"project-events.jsonl").write_text("\n".join(encoded_events)+("\n" if encoded_events else ""))
        with (path/"project-points.csv").open("w", newline="") as stream:
            writer=csv.writer(stream)
            writer.writerow(["project_id","profile","phase_id","elapsed_s","hold_s","source_hold_s","samples","quality","requested_json",*[f"mean:{suffix} [{units[suffix]}]" for suffix in suffixes],*[f"last:{suffix}" for suffix in suffixes]])
            for point in results.get("points", []):
                writer.writerow([results["project_id"],results.get("profile"),point["phase_id"],point["elapsed_s"],point["hold_duration_s"],point.get("source_hold_duration_s",""),point["samples"],point["quality"],json.dumps(point["requested"],sort_keys=True),*[point["means"].get(suffix,"") for suffix in suffixes],*[point["last_values"].get(suffix,"") for suffix in suffixes]])
        with (path/"project-trace.csv").open("w", newline="") as stream:
            writer=csv.writer(stream);writer.writerow(["timestamp","elapsed_s","phase_id","stage","source_heartbeat","source_timestamp","quality","data_age_s",*[f"{suffix} [{units[suffix]}]" for suffix in suffixes]])
            for row in results.get("trace", []):
                writer.writerow([row[key] for key in ("timestamp","elapsed_s","phase_id","stage","source_heartbeat","source_timestamp","quality","data_age_s")]+[row["values"].get(suffix,"") for suffix in suffixes])
        (path/"project-trend.svg").write_text(_svg_plot(results,definition))
        title=definition["title_en"]+" / "+definition["title_zh"]
        rows=[]
        for point in results.get("points", []):
            text=" · ".join(f'{suffix}={value:.6g} {units.get(suffix,"")}' for suffix,value in point["means"].items())
            source_hold=point.get("source_hold_duration_s")
            hold=f'{point["hold_duration_s"]:.3f} / {source_hold:.3f}' if source_hold is not None else f'{point["hold_duration_s"]:.3f} / unavailable'
            rows.append(f'<tr><td>{html.escape(point["phase_id"])}</td><td>{point["samples"]}</td><td>{hold}</td><td>{html.escape(text)}</td></tr>')
        state=results.get("state",definition.get("run_state","UNKNOWN"))
        document=f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{html.escape(title)}</title>
<style>body{{font:16px system-ui;max-width:1150px;margin:2rem auto;padding:1rem;color:#17384b}}.card{{background:#e8f3f2;padding:18px;border-radius:12px}}img{{width:100%;height:auto}}td,th{{text-align:left;padding:10px;border-bottom:1px solid #ddd}}table{{width:100%}}code{{overflow-wrap:anywhere}}</style>
<h1>{html.escape(title)}</h1><div class="card"><strong>{html.escape(state)} · {html.escape(str(results.get("profile","")))}</strong><p>STOP confirmed / 停止已确认: {bool(results.get("stop_confirmed"))} · {len(results.get("trace",[]))} unique source samples / 独立源采样</p><p>{html.escape(str(results.get("reason","")))}</p></div>
<p>{html.escape(definition["purpose_en"])}<br>{html.escape(definition["purpose_zh"])}</p><p>{html.escape(definition["expected_en"])}<br>{html.escape(definition["expected_zh"])}</p>
<p><b>QUICK records transient behavior; FULL preserves the same plant and holds longer. / QUICK 记录瞬态；FULL 使用相同过程并延长保持时间。</b></p>
<img src="project-trend.svg" alt="Recorded project response curves"><h2>Phase observations / 分阶段观察</h2><p>Each phase waits for both wall time and observed source time to cover the nominal hold. / 每阶段要求墙钟时间与观察到的源时间均覆盖标称保持时间。</p><table><tr><th>Phase / 阶段</th><th>Samples / 采样</th><th>Wall / source hold (s)<br>墙钟 / 源保持时间</th><th>Means of recorded readbacks / 记录读回均值</th></tr>{''.join(rows)}</table>
<p><a href="project-points.csv">Plateau/phase CSV</a> · <a href="project-trace.csv">Full trace CSV</a> · <a href="project-trend.svg">Editable SVG</a> · <a href="project-results.json">Results JSON</a> · <a href="project-events.jsonl">Project events</a> · <a href="project-manifest.json">Derived integrity manifest</a> · <a href="report.html">Raw bundle report</a></p>
<h2>Model and evidence / 模型与证据</h2><p>{html.escape(definition["model"]["equation"])}</p><p>{html.escape(definition["model"]["assumptions_en"])}<br>{html.escape(definition["model"]["assumptions_zh"])}</p>
<p>{html.escape(definition["evidence_boundary_en"])}<br>{html.escape(definition["evidence_boundary_zh"])}</p><p>Base evidence class: {html.escape(str(manifest.get("evidence_class")))}. Base recording files retain their original hashes. This report sends no commands. / 原始记录哈希保持不变；本报告不发送命令。</p>
<p>Reproduce: <code>../../runtime/py312/bin/python -B -m epics_lab.studio --config examples/lab_sim.json</code>; choose {html.escape(results["project_id"])} / {html.escape(str(results.get("profile")))}; Start simulation → Enable outputs → Run experiment → Save experiment → Open report.</p></html>'''
        (path/"project-report.html").write_text(document)
        derived={name:_digest(path/name) for name in names if name!="project-manifest.json"}
        binding={"schema_version":1,"state":"complete","kind":"derived_project_export","project_id":results["project_id"],"project_state":state,
            "base_manifest_sha256":_digest(path/"manifest.json"),"base_files":manifest["files"],"base_source_hashes":manifest.get("source_hashes",{}),
            "definition":definition,"definition_sha256":hashlib.sha256(json.dumps(definition,sort_keys=True,allow_nan=False).encode()).hexdigest(),
            "source_sha256":{name:_digest(ROOT/name) for name in ("epics_lab/projects.py","epics_lab/lab_models.py","epics_lab/recording.py")},"files":derived,
            "created_utc":datetime.now(timezone.utc).isoformat(),"physical_hardware":"unverified_not_used"}
        binding["source_binding_sha256"] = hashlib.sha256(json.dumps(binding["source_sha256"],sort_keys=True).encode()).hexdigest()
        (path/"project-manifest.json").write_text(json.dumps(binding,indent=2,allow_nan=False)+"\n")
        # Recheck raw integrity after deriving artifacts; raw schema stays intact.
        reopen(path)
        return path/"project-report.html"
    except Exception as error:
        (path/"project-export-FAILED.txt").write_text(f"Derived project export incomplete: {type(error).__name__}: {error}\n")
        raise

def verify_project(bundle_path):
    """Verify raw/derived integrity and return parsed results without replay.

    Recorded source hashes remain historical provenance. They are validated
    as a bound mapping, never compared with this installation's current code.
    """
    from .recording import reopen
    path = Path(bundle_path).resolve()
    if not path.is_relative_to(ROOT.resolve()):
        raise ValueError("Project verification must stay inside this release")
    base, snapshots = reopen(path)
    target = path/"project-manifest.json"
    if target.is_symlink() or (path/"project-export-FAILED.txt").exists():
        raise ValueError("Project export is incomplete or linked")
    manifest=json.loads(target.read_text())
    if manifest.get("schema_version")!=1 or manifest.get("state")!="complete" or manifest.get("kind")!="derived_project_export":
        raise ValueError("Project manifest schema/state mismatch")
    if manifest.get("base_manifest_sha256")!=_digest(path/"manifest.json") or manifest.get("base_files")!=base["files"] or manifest.get("base_source_hashes")!=base.get("source_hashes",{}):
        raise ValueError("Project base/raw/source binding mismatch")
    expected={"project-results.json","project-events.jsonl","project-points.csv","project-trace.csv","project-trend.svg","project-report.html"}
    files=manifest.get("files")
    if not isinstance(files,dict) or set(files)!=expected:
        raise ValueError("Project must declare exactly every derived file")
    for name,digest in files.items():
        candidate=path/name
        if Path(name).is_absolute() or len(Path(name).parts)!=1 or candidate.is_symlink() or candidate.resolve().parent!=path or not isinstance(digest,str) or not re.fullmatch(r"[0-9a-f]{64}",digest):
            raise ValueError("Unsafe project filename or digest")
        if _digest(candidate)!=digest:
            raise ValueError("Project integrity failure: "+name)
    sources=manifest.get("source_sha256")
    source_names={"epics_lab/projects.py","epics_lab/lab_models.py","epics_lab/recording.py"}
    if not isinstance(sources,dict) or set(sources)!=source_names or any(not isinstance(value,str) or not re.fullmatch(r"[0-9a-f]{64}",value) for value in sources.values()):
        raise ValueError("Project source binding is invalid")
    if hashlib.sha256(json.dumps(sources,sort_keys=True).encode()).hexdigest()!=manifest.get("source_binding_sha256"):
        raise ValueError("Project source binding digest mismatch")
    definition=manifest.get("definition")
    if not isinstance(definition,dict) or hashlib.sha256(json.dumps(definition,sort_keys=True,allow_nan=False).encode()).hexdigest()!=manifest.get("definition_sha256"):
        raise ValueError("Project definition digest mismatch")
    results=json.loads((path/"project-results.json").read_text())
    json.dumps(results,allow_nan=False)
    if results.get("schema_version")!=1 or results.get("project_id")!=manifest.get("project_id") or results.get("project_id")!=definition.get("id") or results.get("state")!=manifest.get("project_state"):
        raise ValueError("Project result identity/state mismatch")
    if definition.get("run_state",results["state"])!=results["state"] or results.get("profile") not in definition.get("profiles",{}):
        raise ValueError("Project definition/profile mismatch")
    if not isinstance(results.get("points"),list) or not isinstance(results.get("trace"),list) or len(results["trace"])>MAX_TRACE_POINTS:
        raise ValueError("Project sample schema mismatch")
    return results
