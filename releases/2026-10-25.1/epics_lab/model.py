import hashlib
import json
import math
from datetime import datetime, timezone

from .catalogue import CASES, specs

DEFAULTS = {
    "SAMPLE:PERIOD": 0.2, "STALE:AFTER": 1.0, "ACQ:ENABLE": 1,
    "PWM:FREQUENCY": 2000.0, "DEBOUNCE": 0.05, "ADC:VREF": 3.3,
    "DEADBAND": 15.0, "HYSTERESIS": 5.0, "THERMISTOR:BETA": 3950.0,
    "THERMISTOR:R0": 10000.0, "THERMISTOR:T0": 25.0, "THRESHOLD": 128.0,
    "RANGE:MAX": 4.0, "NEAR:THRESHOLD": 0.2, "SCROLL:PERIOD": 0.5,
    "SEA_LEVEL_PRESSURE": 1013.25, "RAMP:TIME": 1.0, "WARMUP": 1.0,
    "TIMING:BUDGET": 33.0, "RUN:DURATION": 10.0, "TEMP:LOW": 20.0,
    "TEMP:HIGH": 30.0, "ON:MAX_DURATION": 2.0, "BEEP:DURATION": 0.5,
    "TONE:FREQUENCY": 440.0, "TONE:DURATION": 0.5,
}
LIMITS = {
    "SAMPLE:PERIOD": (0.05, 10), "STALE:AFTER": (0.1, 60),
    "PWM:FREQUENCY": (1, 20000), "DEBOUNCE": (0, 2), "ADC:VREF": (0.1, 5),
    "DEADBAND": (0, 127), "HYSTERESIS": (0, 127), "THERMISTOR:BETA": (100, 10000),
    "THERMISTOR:R0": (1, 1000000), "THERMISTOR:T0": (-100, 200),
    "THRESHOLD": (0, 255), "RANGE:MAX": (0.01, 10), "NEAR:THRESHOLD": (0, 10),
    "SCROLL:PERIOD": (0.05, 10), "SEA_LEVEL_PRESSURE": (800, 1200),
    "RAMP:TIME": (0.05, 60), "WARMUP": (0, 120), "TIMING:BUDGET": (20, 200),
    "RUN:DURATION": (0.1, 60), "ON:MAX_DURATION": (0.05, 10),
    "BEEP:DURATION": (0.05, 10), "TONE:FREQUENCY": (20, 10000),
    "TONE:DURATION": (0.05, 10), "SPEED:SET": (0, 120),
    "MOVE:STEPS": (-10000, 10000), "TEMP:LOW": (-40, 80), "TEMP:HIGH": (-40, 80),
    "BLINK:RATE": (0, 2),
}


def initial(spec):
    suffix = spec["suffix"]
    if suffix in DEFAULTS:
        return DEFAULTS[suffix]
    if spec["type"] == "string":
        return "normal" if suffix == "SIM:FAULT" else ""
    if spec["type"].endswith("array"):
        return [0] * (32 if suffix == "FRAME:SET" else 3 if suffix == "RGB:ACK" else 32)
    return 0.0 if spec["type"] == "float" else 0


def parse_ds18b20(text):
    lines = text.splitlines()
    if len(lines) != 2 or not lines[0].strip().endswith("YES") or "t=" not in lines[1]:
        raise ValueError("Invalid or CRC-failed DS18B20 sample")
    result = int(lines[1].split("t=", 1)[1]) / 1000
    if not -55 <= result <= 125:
        raise ValueError("Temperature outside DS18B20 range")
    return result


def parse_rfid(frame):
    if len(frame) != 12 or frame[0] != 2 or frame[-1] != 3:
        raise ValueError("RFID fixture requires STX, ten ASCII hex characters, ETX")
    identity = frame[1:-1].decode("ascii")
    int(identity, 16)
    return identity.upper()


class Device:
    def __init__(self, case_id, now=0.0, sample_period=0.2):
        self.case_id = case_id
        self.specs = specs(case_id)
        self.values = {key: initial(spec) for key, spec in self.specs.items()}
        self.values.update(MODE="SIM", CONNECTED=1, QUALITY="GOOD")
        self.values["SAMPLE:PERIOD"] = sample_period
        if "READBACK:KIND" in self.values:
            self.values["READBACK:KIND"] = "SIMULATED_DRIVER_ACK"
        self.last_sample = now
        self.started = now
        self.acquisition_started = now
        self.last_edge = -100.0
        self.last_tick = now
        self.sample_quality = "GOOD"
        self.pending = []
        self.motion_remaining = 0
        self.active_until = 0
        self.input_set = False
        self.muted = False
        self.generation = 0
        self.sequences = {}
        self.ramp_target = 0.0
        self.events = []

    def _event(self, now, kind, **fields):
        self.events.append({"time": now, "kind": kind, "case_id": self.case_id, **fields})

    def _validate(self, suffix, value):
        spec = self.specs[suffix]
        if spec["type"] == "string":
            if not isinstance(value, str) or len(value) > 39 or not value.isascii():
                raise ValueError("Channel Access text must be ASCII and at most 39 characters")
            if suffix.startswith("TEXT:ROW") and len(value) > 16:
                raise ValueError("LCD rows allow at most 16 ASCII characters")
            if suffix == "SIM:FAULT" and value not in ("normal", "disconnect", "freeze", "malformed"):
                raise ValueError("Fault must be normal, disconnect, freeze or malformed")
            if suffix == "RTC:SET:UTC" and value:
                parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
                if parsed.tzinfo is None or parsed.utcoffset().total_seconds() != 0:
                    raise ValueError("RTC timestamp must include UTC timezone")
            if suffix == "KEY:MAP:LOAD" and value:
                parsed = json.loads(value)
                if not isinstance(parsed, dict):
                    raise ValueError("Key map must be a JSON object")
            return value
        if spec["type"].endswith("array"):
            if not isinstance(value, (list, tuple)) or len(value) != 32 or any(type(item) is not int or not 0 <= item <= 255 for item in value):
                raise ValueError("Matrix fixture requires exactly 32 bytes")
            return list(value)
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise ValueError("A finite numeric value is required")
        if spec["type"] in ("enum", "integer") and int(value) != value:
            raise ValueError("An integer value is required")
        limits = spec.get("proposed_limits")
        if not isinstance(limits, list):
            limits = LIMITS.get(suffix, (0, 1) if spec["type"] == "enum" else (-1e6, 1e6))
        if not limits[0] <= value <= limits[1]:
            raise ValueError(f"{suffix} must be in {tuple(limits)}")
        if suffix == "TEMP:LOW" and value >= self.values["TEMP:HIGH"] or suffix == "TEMP:HIGH" and value <= self.values["TEMP:LOW"]:
            raise ValueError("TEMP:LOW must be below TEMP:HIGH")
        return int(value) if spec["type"] in ("enum", "integer") else float(value)

    def stop(self, now):
        self.generation += 1
        self.pending.clear()
        self.motion_remaining = 0
        self.active_until = 0
        self.ramp_target = 0.0
        for suffix in self.values:
            spec = self.specs[suffix]
            if suffix in ("ENABLED", "PLAYING", "BUSY", "READER:ENABLE:ACK") or spec.get("readback_kind") == "driver_ack":
                self.values[suffix] = initial(spec)
            if suffix.endswith(":SET") or suffix in ("MOVE:STEPS", "TEXT:ROW1", "TEXT:ROW2"):
                self.values[suffix] = initial(spec)
        if "STOP:ACK" in self.values:
            self.values["STOP:ACK"] = 1
        self._event(now, "stop")

    def write(self, suffix, value, now):
        if suffix not in self.specs or self.specs[suffix]["access"] == "ro":
            raise ValueError(f"{suffix} is read only or unknown")
        value = self._validate(suffix, value)
        if suffix == "SIM:FAULT":
            if value == "disconnect":
                self.stop(now)
                self.values["CONNECTED"] = 0
            elif self.values["SIM:FAULT"] == "disconnect":
                self.values["CONNECTED"] = 1
                self.stop(now)
            self.values[suffix] = value
            self._event(now, "fault", value=value)
            return value
        if suffix == "STOP" and value:
            self.stop(now)
            return 0
        if not self.values["CONNECTED"] and not suffix.startswith("SIM:"):
            raise ValueError("Device disconnected; restore SIM:FAULT to normal")
        if suffix == "SIM:PRESS":
            self.input_set = True
            self.values["SIM:INPUT"] = value
        if suffix == "SIM:INPUT":
            self.input_set = True
        if suffix == "ENABLE":
            if value:
                self.values["ENABLED"] = 1
                self.values["STOP:ACK"] = 0
            else:
                self.stop(now)
            self._event(now, "enable", value=value)
            return 0
        if suffix == "COUNT:RESET" and value:
            self.values["COUNT"] = 0
        if suffix == "BUZZER:MUTE":
            self.muted = bool(value)
            if value:
                self.values["BUZZER:ACK"] = 0
        if suffix == "READER:ENABLE" and not value:
            self.values["READER:ENABLE:ACK"] = 0
            self.sequences[suffix] = self.sequences.get(suffix, 0) + 1
        if suffix == "ACQ:ENABLE" and value and not self.values["ACQ:ENABLE"]:
            self.acquisition_started = now
        if suffix == "ACQ:STOP" and value:
            self.values["ACQ:ENABLE"] = 0
        if suffix in ("PLAY", "MOVE:START", "RTC:APPLY", "CLEAR", "READER:ENABLE") and value:
            if not self.values.get("ENABLED", 0):
                raise ValueError("Explicit ENABLE is required before output commands")
            self.sequences[suffix] = self.sequences.get(suffix, 0) + 1
            self.pending.append((now + self.values["SIM:DELAY"], self.generation, suffix, value, self.sequences[suffix]))
        if suffix.endswith(":SET") or suffix.startswith("TEXT:ROW"):
            if not self.values.get("ENABLED", 0):
                raise ValueError("Explicit ENABLE is required before output requests")
            self.sequences[suffix] = self.sequences.get(suffix, 0) + 1
            self.pending.append((now + self.values["SIM:DELAY"], self.generation, suffix, value, self.sequences[suffix]))
        self.values[suffix] = value if self.specs[suffix]["access"] == "rw" else 0
        self._event(now, "write", suffix=suffix, value=value)
        return self.values[suffix]

    def _apply(self, suffix, value, now):
        ack = suffix.removesuffix(":SET") + ":ACK"
        if ack in self.values:
            if self.case_id == "35" and suffix == "SPEED:SET":
                self.ramp_target = value
            else:
                self.values[ack] = value
        if suffix.startswith("TEXT:ROW"):
            self.values["TEXT:ACK"] = self.values["TEXT:ROW1"] + "|" + self.values["TEXT:ROW2"]
        if suffix == "FRAME:SET":
            self.values["FRAME:ACK"] = hashlib.sha256(bytes(value)).hexdigest()[:32]
        if suffix == "CLEAR":
            if "TEXT:ACK" in self.values:
                self.values["TEXT:ROW1"] = self.values["TEXT:ROW2"] = self.values["TEXT:ACK"] = ""
            if "FRAME:SET" in self.values:
                self.values["FRAME:SET"] = [0] * 32
                self.values["FRAME:ACK"] = "clear"
        if suffix == "RTC:APPLY":
            if not self.values["RTC:SET:UTC"]:
                raise ValueError("Set a UTC timestamp before RTC:APPLY")
            self.values["RTC:SET:ACK"] = self.values["RTC:SET:UTC"]
            self.values["RTC:OFFSET"] = datetime.fromisoformat(self.values["RTC:SET:UTC"].replace("Z", "+00:00")).timestamp() - now
        if suffix == "READER:ENABLE":
            self.values["READER:ENABLE:ACK"] = value
        if suffix == "PLAY":
            self.values["PLAYING"] = 1
            self.active_until = now + self.values["TONE:DURATION"]
        if suffix == "STATE:SET" and value and self.case_id in ("5", "9-1"):
            self.active_until = now + self.values["ON:MAX_DURATION" if self.case_id == "5" else "BEEP:DURATION"]
        if suffix == "MOVE:START":
            self.motion_remaining = self.values["MOVE:STEPS"]
            self.values["BUSY"] = int(bool(self.motion_remaining))

    def tick(self, now):
        elapsed = max(0.0, now - self.last_sample)
        self.last_tick = now
        if self.active_until and now >= self.active_until:
            self.stop(now)
        self.values["AGE"] = max(0.0, now - self.last_sample)
        fault = self.values["SIM:FAULT"]
        self.values["QUALITY"] = "DISCONNECTED" if fault == "disconnect" else "INVALID" if fault == "malformed" else "STALE" if self.values["AGE"] > self.values["STALE:AFTER"] else self.sample_quality
        if fault != "normal" or not self.values["ACQ:ENABLE"]:
            if fault == "malformed":
                self.values["ERROR:CODE"] = 2
                self.values["ERROR:TEXT"] = "Malformed synthetic sample"
                if "CRC:OK" in self.values:
                    self.values["CRC:OK"] = 0
            return
        if now - self.last_sample < self.values["SAMPLE:PERIOD"]:
            return
        self.last_sample = now
        self.values.update(AGE=0.0, QUALITY="GOOD", TIMESTAMP=datetime.fromtimestamp(now, timezone.utc).isoformat(timespec="milliseconds"))
        self.values["HEARTBEAT"] += 1
        self.values["ERROR:CODE"] = 0
        self.values["ERROR:TEXT"] = ""
        ready = [entry for entry in self.pending if entry[0] <= now]
        self.pending = [entry for entry in self.pending if entry[0] > now]
        for _, generation, suffix, value, sequence in ready:
            if generation == self.generation and sequence == self.sequences[suffix] and self.values.get("ENABLED", 0):
                try:
                    self._apply(suffix, value, now)
                except ValueError as error:
                    self.values["ERROR:CODE"] = 3
                    self.values["ERROR:TEXT"] = str(error)[:39]
        phase = now - self.started
        if self.input_set:
            fixture = self.values["SIM:INPUT"]
        elif self.case_id == "6":
            # A beginner's button changes only when explicitly pressed/released.
            fixture = 0
        else:
            fixture = 127.5 * (1 + math.sin(phase))
        raw = round(max(0, min(255, fixture)))
        norm = raw / 255
        state = int(fixture > 127.5) if not self.input_set else int(fixture > 0)
        for suffix in ("ADC:RAW", "X:RAW", "Z:RAW"):
            if suffix in self.values:
                self.values[suffix] = raw
        if "Y:RAW" in self.values:
            self.values["Y:RAW"] = 255 - raw
        if "ADC:NORM" in self.values:
            self.values["ADC:NORM"] = norm
        if "LED:DUTY:ACK" in self.values:
            self.values["LED:DUTY:ACK"] = norm * 100 if self.values.get("ENABLED", 0) else 0
        digital_keys = [key for key in self.values if key in ("BUTTON:STATE", "TILT:STATE", "VIBRATION:STATE", "REED:STATE", "BLOCKED:STATE", "TOUCH:STATE", "OBSTACLE", "LINE:STATE", "RAW:STATE", "RAIN:DIGITAL", "THERMISTOR:DIGITAL", "FLAME:DIGITAL", "GAS:DIGITAL", "MOTION")]
        if self.case_id == "37" and phase < self.values["WARMUP"]:
            state = 0
        if digital_keys:
            previous = self.values[digital_keys[0]]
            if previous != state and now - self.last_edge >= self.values.get("DEBOUNCE", 0):
                self.last_edge = now
                for key in digital_keys:
                    self.values[key] = state
                if state and "EVENT:COUNT" in self.values:
                    self.values["EVENT:COUNT"] += 1
            for color, active in (("RED", self.values[digital_keys[0]]), ("GREEN", 1 - self.values[digital_keys[0]])):
                if f"IND:{color}:ACK" in self.values:
                    self.values[f"IND:{color}:ACK"] = active * 100 if self.values.get("ENABLED", 0) else 0
        if self.case_id == "21":
            self.values["BUZZER:ACK"] = int(bool(self.values["GAS:DIGITAL"] and self.values.get("ENABLED", 0) and not self.muted))
        if self.case_id == "37":
            self.values["RGB:ACK"] = ([100, 0, 0] if self.values["MOTION"] else [0, 100, 0]) if self.values.get("ENABLED", 0) else [0, 0, 0]
        if "TEMP" in self.values:
            self.values["TEMP"] = 25 + 5 * math.sin(phase / 10) if not self.input_set else fixture
        if self.case_id == "17":
            if raw in (0, 255):
                self.values["QUALITY"] = "INVALID"
                self.values["ERROR:TEXT"] = "Thermistor ADC endpoint"
            else:
                ratio = norm / (1 - norm)
                self.values["TEMP"] = 1 / (1 / (self.values["THERMISTOR:T0"] + 273.15) + math.log(ratio) / self.values["THERMISTOR:BETA"]) - 273.15
        if self.case_id == "14":
            self.values["DIRECTION"] = 0 if abs(raw - 127.5) <= self.values["DEADBAND"] else 1 if raw > 127.5 else 2
        if self.case_id == "16":
            if raw > 127.5 + self.values["HYSTERESIS"]:
                self.values["POLE:RELATIVE"] = 1
            elif raw < 127.5 - self.values["HYSTERESIS"]:
                self.values["POLE:RELATIVE"] = 2
            else:
                self.values["POLE:RELATIVE"] = 0
        if self.case_id == "18" and raw > self.values["THRESHOLD"] and now - self.last_edge > 0.5:
            self.values["EVENT:COUNT"] += 1
            self.last_edge = now
        if self.case_id == "24":
            self.values["DISTANCE"] = max(0, min(self.values["RANGE:MAX"], fixture / 100))
            self.values["ECHO:TIME"] = 2 * self.values["DISTANCE"] / 343
        if self.case_id == "25":
            self.values["SENSOR:ID"] = "SIM-28-000001"
            self.values["CRC:OK"] = 1
        if self.case_id == "27":
            self.values["HUMIDITY"] = 50 + 10 * math.sin(phase / 5)
        if self.case_id == "30":
            self.values["PRESSURE"] = 1000 + 5 * math.sin(phase / 10)
            self.values["ALTITUDE:DERIVED"] = 44330 * (1 - (self.values["PRESSURE"] / self.values["SEA_LEVEL_PRESSURE"]) ** 0.1903)
        if self.case_id == "31":
            for axis in ("X", "Y", "Z"):
                self.values[f"ACCEL:{axis}"] = 9.80665 if axis == "Z" else math.sin(phase) * 0.1
                self.values[f"GYRO:{axis}"] = math.sin(phase / 2)
        if self.case_id == "32":
            self.values["RTC:UTC"] = datetime.fromtimestamp(now + self.values["RTC:OFFSET"], timezone.utc).isoformat(timespec="seconds")
        if self.case_id == "26":
            self.values["COUNT"] += int(fixture) if self.input_set else 1
            self.values["DIRECTION"] = int(fixture >= 0)
        if self.case_id == "22":
            self.values["KEY"] = "SIM-KEY-1"
            self.values["RGB:ACK"] = [100, 0, 0] if self.values.get("ENABLED", 0) else [0, 0, 0]
        if self.case_id == "34" and self.values["READER:ENABLE:ACK"]:
            self.values["CARD:ID"] = parse_rfid(b"\x020123456789\x03")
            self.values["FRAME:VALID"] = 1
            self.values["READ:COUNT"] += 1
        if self.case_id == "35":
            difference = self.ramp_target - self.values["SPEED:ACK"]
            increment = 100 / self.values["RAMP:TIME"] * elapsed
            self.values["SPEED:ACK"] += max(-increment, min(increment, difference))
            self.values["DIRECTION"] = int(self.values["SPEED:ACK"] >= 0)
        if self.case_id == "36" and self.motion_remaining:
            steps = max(1, int(self.values["SPEED:SET"] * 2048 / 60 * elapsed)) if self.values["SPEED:SET"] else 0
            moved = min(abs(self.motion_remaining), steps) * (1 if self.motion_remaining > 0 else -1)
            self.motion_remaining -= moved
            self.values["STEPS:COMMANDED"] += moved
            self.values["BUSY"] = int(bool(self.motion_remaining))
        if self.case_id == "38":
            self.values["PPG:RED"] = [int(50000 + 1000 * math.sin(phase + index / 8)) for index in range(32)]
            self.values["PPG:IR"] = [int(60000 + 1500 * math.sin(phase + index / 8)) for index in range(32)]
            self.values["HEART_RATE:DEMO"] = 72.0
            self.values["SPO2:DEMO"] = 98.0
            self.values["HR:VALID"] = self.values["SPO2:VALID"] = 0
            if now - self.acquisition_started >= self.values["RUN:DURATION"]:
                self.values["ACQ:ENABLE"] = 0
        if self.case_id == "39":
            self.values["DISTANCE"] = max(0, fixture * 4)
            self.values["RANGE:STATUS"] = 0
        if self.case_id == "41":
            temperature = self.values["TEMP"]
            band = 1 if temperature < self.values["TEMP:LOW"] else 2 if temperature > self.values["TEMP:HIGH"] else 0
            self.values["BAND:STATE"] = band
            self.values["JOYSTICK:STATE"] = state
            active = self.values.get("ENABLED", 0)
            self.values["RGB:ACK"] = ([0, 0, 100] if band == 1 else [100, 0, 0] if band == 2 else [0, 100, 0]) if active else [0, 0, 0]
            self.values["BUZZER:ACK"] = int(bool(band and active and not self.muted))
        if self.active_until and now >= self.active_until:
            self.stop(now)

        self.sample_quality = self.values["QUALITY"]


class Laboratory:
    def __init__(self, config, now=0.0):
        self.config = config
        self.devices = {case_id: Device(case_id, now, config["sample_period"]) for case_id in config["cases"]}

    def tick(self, now):
        for device in self.devices.values():
            device.tick(now)

    def snapshot(self):
        return {case_id: dict(device.values) for case_id, device in self.devices.items()}
