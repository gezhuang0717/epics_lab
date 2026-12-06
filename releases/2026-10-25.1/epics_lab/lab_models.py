"""Deterministic, bounded laboratory teaching models. No physical drivers.

Vacuum reuses adapters.SimulatedProcessIO (its addresses are virtual only).
Supply is a generic resistive DC source, not a model-specific SCPI instrument.
Thermal is a lumped first-order plant with bounded conditional-integration PI.
MODEL_INFO, SPECS and EXAMPLES are the documentation/API source of truth.
All actuators start disabled. Fault, reconnect, STOP and restart clear requests.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from .adapters import SimulatedProcessIO

FAMILIES = ("VACUUM", "SUPPLY", "THERMAL")
PREFIX = "TRAIN:SIM:LAB:"
DEFAULT_CONFIG = {"schema_version": 1, "mode": "SIM", "platform": "LAB",
                  "interfaces": ["127.0.0.1"], "port": 6074, "repeater_port": 6075,
                  "sample_period": 0.1, "stale_after": 0.5}

MODEL_INFO = {
    "VACUUM": {
        "title_en": "Vacuum and gas", "title_zh": "真空与气体", "readback": "PRESSURE:RB", "unit": "mbar",
        "equation": "Pbase(n+1)=Ptarget+(Pbase(n)-Ptarget)*exp(-dt/1 s); Ptarget=(1e-6 if pump else 0.001)+0.001*flow*valve mbar; Pleak(n+1)=leak+(Pleak(n)-leak)*exp(-dt/1 s); P=Pbase+Pleak.",
        "assumptions_en": "Synthetic 1 s time constant; flow 0..10 sccm; leak 0..0.01 mbar is an added equilibrium-pressure disturbance. No chamber volume, real pumping speed or WAGO register map is inferred.",
        "assumptions_zh": "合成时间常数为 1 s；流量范围 0..10 sccm；漏气 0..0.01 mbar 表示附加的平衡压强扰动。不推断实际容积、抽速或 WAGO 寄存器映射。",
        "reuse": "adapters.SimulatedProcessIO connect/write/step; added independent first-order leak component",
        "controls": ["PUMP:CMD", "VALVE:CMD", "FLOW:CMD", "LEAK:CMD"],
    },
    "SUPPLY": {
        "title_en": "DC supply and current limit", "title_zh": "直流电源与限流", "readback": "VOLTAGE:RB", "unit": "V",
        "equation": "Vtarget=min(Vset,Ilimit*R); Vnext=V+clip(Vtarget-V,-ramp*dt,+ramp*dt); Vnext=min(Vnext,Ilimit*R); I=Vnext/R; power=Vnext*I.",
        "assumptions_en": "Ideal resistive load 1..1000 ohm, 0..30 V, 0.01..3 A; slew 0.05..30 V/s. Lower current limits clamp immediately. CV/CC are calculated model states. No high voltage, inductance, SCPI model or hardware readback is represented.",
        "assumptions_zh": "理想电阻负载 1..1000 ohm、电压 0..30 V、限流 0.01..3 A、斜率 0.05..30 V/s；降低限流立即钳位。CV/CC 是计算状态，不代表高压、电感、具体 SCPI 型号或实测反馈。",
        "reuse": "Owned-session semantics and finite/range checks follow adapters; generic DC model authored separately because existing SimulatedSCPI is a function generator",
        "controls": ["VOLTAGE:CMD", "CURRENT:LIMIT", "LOAD:OHM", "RAMP:RATE"],
    },
    "THERMAL": {
        "title_en": "Temperature controller", "title_zh": "温度控制器", "readback": "TEMP:RB", "unit": "degC",
        "equation": "e=SP-T; u=clip(Kp*e+integral,0,100) percent; integral+=Ki*e*dt only when unsaturated or error drives inward, bounded 0..100; Tnext=22+(T-22)*exp(-dt/25)+(2*u/100+disturbance)*25*(1-exp(-dt/25)).",
        "assumptions_en": "Ambient 22 degC, time constant 25 s, full-heater gain 2 degC/s, heater only (no active cooling), setpoint 22..65 degC; disturbance -0.5..0.5 degC/s. Temperature is clipped to -20..90 degC as a simulation bound. PI defaults Kp=8 percent/degC, Ki=0.6 percent/(degC*s). No tuning or safety claim applies to hardware.",
        "assumptions_zh": "环境 22 degC、时间常数 25 s、满功率升温项 2 degC/s、仅加热无主动制冷；设定值 22..65 degC，扰动 -0.5..0.5 degC/s。模拟温度界限 -20..90 degC。PI 默认 Kp=8 percent/degC，Ki=0.6 percent/(degC*s)。不作为实物整定或安全结论。",
        "reuse": "New deterministic teaching plant; existing kit temperature model remains unchanged",
        "controls": ["SETPOINT:CMD", "DISTURBANCE:CMD", "KP:CMD", "KI:CMD"],
    },
}
MODEL_INFO["VACUUM"]["readbacks"] = ["PRESSURE:RB", "PUMP:ACK", "VALVE:ACK", "FLOW:ACK"]
MODEL_INFO["SUPPLY"]["readbacks"] = ["VOLTAGE:ACK", "VOLTAGE:RB", "CURRENT:RB", "POWER:RB", "REGULATION"]
MODEL_INFO["THERMAL"]["readbacks"] = ["SETPOINT:ACK", "TEMP:RB", "HEATER:RB", "ERROR:RB", "INTEGRAL:RB"]

def spec(access="ro", unit="", limits=None, kind="float", label_en="", label_zh="", ca_unit=None, ca_unit_definition=""):
    result = {"access": access, "unit": unit, "type": kind, "label_en": label_en, "label_zh": label_zh}
    if limits is not None:
        result["limits"] = list(limits)
    if ca_unit is not None:
        result.update(ca_unit=ca_unit, ca_unit_scale_to_display=1.0,
                      ca_unit_definition=ca_unit_definition)
    return result

COMMON = {
    "MODE": spec(kind="string"), "CONNECTED": spec(kind="int"),
    "OUTPUT:ENABLE": spec("rw", limits=(0, 1), kind="int", label_en="Enable outputs", label_zh="启用输出"),
    "OUTPUT:ENABLED": spec(kind="int"), "STOP": spec("rw", limits=(0, 1), kind="int"), "STOP:ACK": spec(kind="int"),
    "FAULT:MODE": spec("rw", limits=(0, 2), kind="int", label_en="Fault: normal / freeze / disconnect", label_zh="故障：正常 / 冻结 / 断连"),
    "QUALITY": spec(kind="string"), "DATA:AGE": spec(unit="s"), "TIMESTAMP": spec(unit="s"),
    "HEARTBEAT": spec(kind="int"), "ERROR:TEXT": spec(kind="string"),
}
SPECS = {
    "VACUUM": {**COMMON,
        "PUMP:CMD": spec("rw", limits=(0, 1), kind="int", label_en="Pump", label_zh="泵"),
        "VALVE:CMD": spec("rw", limits=(0, 1), kind="int", label_en="Gas valve", label_zh="进气阀"),
        "FLOW:CMD": spec("rw", "sccm", (0, 10), label_en="Gas flow", label_zh="气体流量"),
        "LEAK:CMD": spec("rw", "mbar", (0, .01), label_en="Leak disturbance", label_zh="漏气扰动"),
        "PUMP:ACK": spec(kind="int"), "VALVE:ACK": spec(kind="int"), "FLOW:ACK": spec(unit="sccm"), "PRESSURE:RB": spec(unit="mbar")},
    "SUPPLY": {**COMMON,
        "VOLTAGE:CMD": spec("rw", "V", (0, 30), label_en="Voltage request", label_zh="电压请求"),
        "CURRENT:LIMIT": spec("rw", "A", (.01, 3), label_en="Current limit", label_zh="电流限制"),
        "LOAD:OHM": spec("rw", "ohm", (1, 1000), label_en="Resistive load", label_zh="电阻负载"),
        "RAMP:RATE": spec("rw", "V/s", (.05, 30), label_en="Voltage ramp", label_zh="电压斜率"),
        "VOLTAGE:ACK": spec(unit="V"), "VOLTAGE:RB": spec(unit="V"), "CURRENT:RB": spec(unit="A"), "POWER:RB": spec(unit="W"), "REGULATION": spec(kind="string")},
    "THERMAL": {**COMMON,
        "SETPOINT:CMD": spec("rw", "degC", (22, 65), label_en="Temperature setpoint", label_zh="温度设定值"),
        "DISTURBANCE:CMD": spec("rw", "degC/s", (-.5, .5), label_en="Thermal disturbance", label_zh="热扰动"),
        "KP:CMD": spec("rw", "%/degC", (1, 30), label_en="Proportional gain Kp", label_zh="比例增益 Kp"),
        "KI:CMD": spec("rw", "%/(degC*s)", (0, 5), label_en="Integral gain Ki", label_zh="积分增益 Ki",
                       ca_unit="%/C/s", ca_unit_definition="C denotes one degC temperature difference; %/C/s equals %/(degC*s), with no numeric scaling."),
        "SETPOINT:ACK": spec(unit="degC"), "TEMP:RB": spec(unit="degC"), "HEATER:RB": spec(unit="%"), "ERROR:RB": spec(unit="degC"), "INTEGRAL:RB": spec(unit="%")},
}

EXAMPLES = [
    {"id": "V1", "family": "VACUUM", "title_en": "Pump down", "title_zh": "抽真空", "settings": {"PUMP:CMD": 1, "VALVE:CMD": 0, "FLOW:CMD": 0, "LEAK:CMD": 0}, "observe_s": 5, "expected_en": "Pressure falls from about 0.001 to 7.73e-6 mbar after 5 s from a fresh model.", "expected_zh": "从新模型开始，5 s 后压强由约 0.001 降至 7.73e-6 mbar。"},
    {"id": "V2", "family": "VACUUM", "title_en": "Find a leak", "title_zh": "观察漏气", "settings": {"PUMP:CMD": 1, "VALVE:CMD": 0, "FLOW:CMD": 0, "LEAK:CMD": .003}, "observe_s": 5, "expected_en": "Pumping remains on; added leak raises the equilibrium toward 0.003001 mbar.", "expected_zh": "泵保持开启，漏气使平衡压强趋近 0.003001 mbar。"},
    {"id": "V3", "family": "VACUUM", "title_en": "Admit gas", "title_zh": "通入气体", "settings": {"PUMP:CMD": 1, "VALVE:CMD": 1, "FLOW:CMD": 2, "LEAK:CMD": 0}, "observe_s": 5, "expected_en": "At 2 sccm with valve and pump on, pressure approaches 0.002001 mbar; close the valve to recover.", "expected_zh": "泵和阀开启、流量 2 sccm 时压强趋近 0.002001 mbar；关闭阀后恢复。"},
    {"id": "S1", "family": "SUPPLY", "title_en": "Set 5 V", "title_zh": "设为 5 V", "settings": {"VOLTAGE:CMD": 5, "CURRENT:LIMIT": 1, "LOAD:OHM": 10, "RAMP:RATE": 5}, "observe_s": 2, "expected_en": "At 10 ohm, voltage reaches 5 V and current 0.5 A; regulation becomes CV.", "expected_zh": "10 ohm 负载时电压达 5 V、电流为 0.5 A，状态为 CV。"},
    {"id": "S2", "family": "SUPPLY", "title_en": "Current limit", "title_zh": "限流", "settings": {"VOLTAGE:CMD": 12, "CURRENT:LIMIT": .2, "LOAD:OHM": 10, "RAMP:RATE": 5}, "observe_s": 2, "expected_en": "A 12 V request is limited to 2 V and 0.2 A on 10 ohm; regulation is CC.", "expected_zh": "10 ohm 负载下，请求 12 V 被限制为 2 V、0.2 A，状态为 CC。"},
    {"id": "S3", "family": "SUPPLY", "title_en": "Slow voltage ramp", "title_zh": "缓慢电压斜坡", "settings": {"VOLTAGE:CMD": 10, "CURRENT:LIMIT": 2, "LOAD:OHM": 10, "RAMP:RATE": 1}, "observe_s": 10, "expected_en": "From zero, voltage rises 1 V/s toward 10 V; current rises toward 1 A.", "expected_zh": "从零开始电压按 1 V/s 升至 10 V，电流趋近 1 A。"},
    {"id": "T1", "family": "THERMAL", "title_en": "Temperature step to 40", "title_zh": "阶跃至 40 度", "settings": {"SETPOINT:CMD": 40, "DISTURBANCE:CMD": 0, "KP:CMD": 8, "KI:CMD": .6}, "observe_s": 60, "expected_en": "Heater initially saturates at 100%, then falls; temperature approaches 40 degC over about 60 s.", "expected_zh": "加热器最初饱和至 100%，随后下降；约 60 s 内温度趋近 40 degC。"},
    {"id": "T2", "family": "THERMAL", "title_en": "Change setpoint to 30", "title_zh": "设定值改为 30 度", "settings": {"SETPOINT:CMD": 30, "DISTURBANCE:CMD": 0, "KP:CMD": 8, "KI:CMD": .6}, "observe_s": 60, "expected_en": "From 40 degC, heater drops and passive cooling approaches 30 degC; there is no active cooling.", "expected_zh": "从 40 degC 开始，加热减弱并经被动冷却趋近 30 degC；无主动制冷。"},
    {"id": "T3", "family": "THERMAL", "title_en": "Cooling disturbance", "title_zh": "冷却扰动", "settings": {"SETPOINT:CMD": 40, "DISTURBANCE:CMD": -.3, "KP:CMD": 8, "KI:CMD": .6}, "observe_s": 60, "expected_en": "At the same setpoint, cooling requires about 15 percentage points more heater at equilibrium.", "expected_zh": "相同设定值下，平衡时冷却扰动需要额外约 15 个百分点的加热功率。"},
]

def load_config(path):
    data = json.loads(Path(path).read_text())
    if set(data) != set(DEFAULT_CONFIG):
        raise ValueError("LAB config must contain exactly the documented SIM keys")
    for key in ("schema_version", "mode", "platform", "interfaces", "port", "repeater_port"):
        if data[key] != DEFAULT_CONFIG[key] or type(data[key]) is not type(DEFAULT_CONFIG[key]):
            raise ValueError(f"LAB {key} must be {DEFAULT_CONFIG[key]!r}; localhost SIM only")
    finite(data["sample_period"], .05, .5, "sample_period")
    finite(data["stale_after"], .2, 10, "stale_after")
    return data

def finite(value, lower, upper, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)) or not lower <= float(value) <= upper:
        raise ValueError(f"{label}: finite {lower}..{upper} required")
    return float(value)

class LabDevice:
    def __init__(self, family, origin=0., stale_after=.5, resource=None):
        if family not in FAMILIES:
            raise ValueError("Unknown LAB family")
        self.family, self.elapsed, self.origin, self.stale_after = family, 0., origin, stale_after
        self.values = {key: "" if item["type"] == "string" else 0 for key, item in SPECS[family].items()}
        self.values.update({"MODE": "SIM", "CONNECTED": 1, "QUALITY": "GOOD", "TIMESTAMP": origin})
        self.integral = self.leak_pressure = 0.
        self.process = SimulatedProcessIO(resource or f"SIM:LAB:VACUUM:{id(self)}") if family == "VACUUM" else None
        if self.process:
            self.process.connect()
            self.values["PRESSURE:RB"] = .001
        elif family == "THERMAL":
            self.values["TEMP:RB"] = 22.
        self._safe()

    def _safe(self):
        v = self.values
        v.update({"OUTPUT:ENABLE": 0, "OUTPUT:ENABLED": 0, "STOP": 0})
        if self.family == "VACUUM":
            v.update({"PUMP:CMD": 0, "VALVE:CMD": 0, "FLOW:CMD": 0., "LEAK:CMD": 0., "PUMP:ACK": 0, "VALVE:ACK": 0, "FLOW:ACK": 0.})
            if self.process and self.process.session.connected:
                self.process.write("PUMP", False); self.process.write("VALVE", False); self.process.write("FLOW", 0.)
        elif self.family == "SUPPLY":
            v.update({"VOLTAGE:CMD": 0., "CURRENT:LIMIT": 1., "LOAD:OHM": 10., "RAMP:RATE": 5., "VOLTAGE:ACK": 0., "VOLTAGE:RB": 0., "CURRENT:RB": 0., "POWER:RB": 0., "REGULATION": "OFF"})
        else:
            self.integral = 0.
            v.update({"SETPOINT:CMD": 22., "DISTURBANCE:CMD": 0., "KP:CMD": 8., "KI:CMD": .6, "SETPOINT:ACK": 22., "HEATER:RB": 0., "INTEGRAL:RB": 0., "ERROR:RB": 22. - v["TEMP:RB"]})

    def write(self, suffix, value):
        try:
            item = SPECS[self.family].get(suffix)
            if item is None or item["access"] != "rw":
                raise ValueError("PV is read only or unknown")
            accepted = finite(value, *item["limits"], suffix)
            if item["type"] == "int":
                if accepted != int(accepted):
                    raise ValueError("Integer command required")
                accepted = int(accepted)
            v = self.values
            if suffix == "STOP":
                if accepted:
                    self._safe(); v["STOP:ACK"] += 1
                return 0
            if suffix == "FAULT:MODE":
                if accepted != v[suffix]:
                    self._safe()
                    v[suffix] = accepted
                    v["CONNECTED"] = int(accepted != 2)
                    if self.process:
                        self.process.disconnect()
                        if accepted != 2:
                            self.process.connect()
                    v["QUALITY"] = ("GOOD", "FROZEN", "DISCONNECTED")[accepted]
                return accepted
            if suffix == "OUTPUT:ENABLE":
                if not accepted:
                    self._safe()
                else:
                    if v["FAULT:MODE"]:
                        raise ValueError("Clear fault before enabling")
                    v["OUTPUT:ENABLE"] = v["OUTPUT:ENABLED"] = 1
                return accepted
            if not v["OUTPUT:ENABLED"] or v["FAULT:MODE"]:
                raise ValueError("Enable healthy outputs first")
            v[suffix] = accepted
            if self.process and suffix in ("PUMP:CMD", "VALVE:CMD", "FLOW:CMD"):
                key = suffix.split(":")[0]
                self.process.write(key, bool(accepted) if key != "FLOW" else float(accepted))
                v[key + ":ACK"] = accepted
            elif suffix == "VOLTAGE:CMD":
                v["VOLTAGE:ACK"] = accepted
            elif suffix == "SETPOINT:CMD":
                v["SETPOINT:ACK"] = accepted
            v["ERROR:TEXT"] = ""
            return accepted
        except ValueError as error:
            self.values["ERROR:TEXT"] = str(error)[:39]
            raise

    def tick(self, dt):
        dt = finite(dt, .00001, 1., "dt seconds")
        self.elapsed += dt
        v = self.values
        if v["FAULT:MODE"]:
            v["DATA:AGE"] += dt
            if v["FAULT:MODE"] == 1 and v["DATA:AGE"] >= self.stale_after:
                v["QUALITY"] = "STALE"
            return dict(v)
        if self.process:
            base = self.process.step(dt)
            self.leak_pressure = v["LEAK:CMD"] + (self.leak_pressure - v["LEAK:CMD"]) * math.exp(-dt)
            v["PRESSURE:RB"] = float(base["PRESSURE"]) + self.leak_pressure
        elif self.family == "SUPPLY":
            if v["OUTPUT:ENABLED"]:
                target = min(v["VOLTAGE:CMD"], v["CURRENT:LIMIT"] * v["LOAD:OHM"])
                change = max(-v["RAMP:RATE"] * dt, min(v["RAMP:RATE"] * dt, target - v["VOLTAGE:RB"]))
                v["VOLTAGE:RB"] = min(v["VOLTAGE:RB"] + change, v["CURRENT:LIMIT"] * v["LOAD:OHM"])
                v["CURRENT:RB"] = v["VOLTAGE:RB"] / v["LOAD:OHM"]
                v["POWER:RB"] = v["VOLTAGE:RB"] * v["CURRENT:RB"]
                v["REGULATION"] = "CC" if v["VOLTAGE:CMD"] > v["CURRENT:LIMIT"] * v["LOAD:OHM"] else "CV"
        else:
            error = v["SETPOINT:CMD"] - v["TEMP:RB"]
            heater = 0.
            if v["OUTPUT:ENABLED"]:
                raw = v["KP:CMD"] * error + self.integral
                if 0 <= raw <= 100 or (raw > 100 and error < 0) or (raw < 0 and error > 0):
                    self.integral = max(0., min(100., self.integral + v["KI:CMD"] * error * dt))
                heater = max(0., min(100., v["KP:CMD"] * error + self.integral))
            factor = math.exp(-dt / 25.)
            v["TEMP:RB"] = max(-20., min(90., 22. + (v["TEMP:RB"] - 22.) * factor + (2. * heater / 100. + v["DISTURBANCE:CMD"]) * 25. * (1. - factor)))
            v.update({"HEATER:RB": heater, "ERROR:RB": v["SETPOINT:CMD"] - v["TEMP:RB"], "INTEGRAL:RB": self.integral})
        v.update({"QUALITY": "GOOD", "DATA:AGE": 0., "TIMESTAMP": self.origin + self.elapsed, "HEARTBEAT": v["HEARTBEAT"] + 1})
        return dict(v)

    def close(self):
        self._safe()
        if self.process:
            self.process.disconnect()

class LabSimulation:
    def __init__(self, config=None, origin=0.):
        self.config = dict(DEFAULT_CONFIG if config is None else config)
        self.devices = {family: LabDevice(family, origin, self.config["stale_after"]) for family in FAMILIES}

    def tick(self, dt=None):
        return {family: device.tick(self.config["sample_period"] if dt is None else dt) for family, device in self.devices.items()}

    def close(self):
        for device in self.devices.values():
            device.close()
