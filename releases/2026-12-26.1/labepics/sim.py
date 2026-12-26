"""Pretend hardware, so the whole system runs with nothing connected.

The IOCs cannot tell the difference: they use the same Modbus, SCPI and VACOM
messages over the network as with real boxes. What it does NOT prove is that your
wiring, channel numbers, ranges and instrument commands are right.

Control port (used by "./lab simulate ..." and the tests), one command per line:
  set NAME VALUE     hold a measured value, e.g. set Pressure:Trap 1e-3
  off NAME           gauge switched off / wire broken (0 V)
  free NAME          back to normal behaviour
  unplug DEVICE      network cable out          plug DEVICE   back in
  reboot DEVICE      power cycle: all its outputs go to 0
  peek DEVICE        raw outputs and number of writes received
  poke DEVICE X V    change it "on the front panel", e.g. poke HVPS1 VOLT 500, poke WAGO2 ao0 100
  garble DEVICE      VACOM gauge sends wrong checksums (until plug)
"""
import json
import math
import random
import re
import socketserver
import struct
import threading
import time


STEP = 0.05
VOLTS = {"pkr251": lambda p: (math.log10(p) + 11.33) / 1.667,
         "pkr361": lambda p: (math.log10(p) + 11.33) / 1.667, "tpr280": lambda p: math.log10(p) + 5.5}


class Box:
    """State of one device."""

    def __init__(self, dev):
        self.dev = dev
        self.ai, self.ao = [0] * 512, [0] * 512
        self.di, self.do = [0] * 512, [0] * 512
        self.text = {}              # SCPI memory: "VOLT" -> 0.0
        self.pressure = 1e-3
        self.gauge = {}             # TPG channel -> pressure, 0 = sensor off
        self.plugged, self.garbled = True, False
        self.connections = set()
        self.writes = 0

    def cut(self):
        for c in list(self.connections):
            try:
                c.shutdown(2)
            except OSError:
                pass


class World:
    def __init__(self, lab):
        self.lab = lab
        self.box = {n: Box(d) for n, d in lab.devices.items()}
        self.forced = {}
        self.value = {}             # slowly moving quantities, by channel name
        self.volts = {}             # present output of every supply
        self.lock = threading.RLock()
        for c in lab.channels.values():
            if c.kind == "setting":
                self.box[c.device].text[(c.opt.get("set") or "OWN " + c.name).upper()] = float(c.opt.get("sim", c.opt["min"]))
        threading.Thread(target=self._run, daemon=True).start()

    def _run(self):
        while True:
            with self.lock:
                for c in self.lab.channels.values():
                    self._move(c)
            time.sleep(STEP)

    def _lag(self, name, target, seconds, start=0.0):
        v = self.value.get(name, start)
        v += (target - v) * min(1, STEP / seconds)
        self.value[name] = v
        return v

    def _move(self, c):
        b, o, force = self.box[c.device], c.opt, self.forced.get(c.name)
        if c.kind == "pressure":
            # Pumps down from 1e-3 mbar (foreline 1 mbar) in about 20 s.
            goal = math.log10(o.get("sim", 1e-7))
            p = 10 ** self._lag(c.name, goal, 4.0, start=min(0, goal + 4)) * random.gauss(1, 0.01)
            if isinstance(force, float):
                p = force
            b.pressure = b.gauge[o.get("channel", 1)] = 0.0 if force == "off" else p
            if "ai" in o:
                b.ai[o["ai"]] = 0 if force == "off" else round(VOLTS[o["gauge"]](p) / 10 * b.dev.counts)
        elif c.kind == "analog":
            sim = o.get("sim", 0)
            v = force if isinstance(force, float) else self._peak(sim) if isinstance(sim, dict) else sim * random.gauss(1, 0.003)
            if b.dev.type == "pfeiffer":
                k = o["channel"]                                  # speed up to 1500 Hz in about 15 s
                v = force if isinstance(force, float) else self._lag(f"{b.dev.name}{k}", 1500.0 * b.text.get(f"PUMP{k}", 0.0), 5.0) \
                    * {"speed": 1, "current": 0.0004, "power": 0.02, "temperature": 0.01}[o["read"]]
                b.text[f"{o['read']}{k}"] = v
            elif "ai" in o:
                slope = o["scale"] if "scale" in o else (o["to"] - o["from"]) / b.dev.counts
                b.ai[o["ai"]] = 0 if force == "off" else round((v - o.get("from", 0) - o.get("offset", 0)) / slope)
            else:
                b.text[(o["read"].rstrip("?") if "read" in o else "OWN " + c.name).upper()] = v
        elif c.kind == "digital":
            b.di[o["di"]] = int(force) if isinstance(force, float) else 0 if force == "off" else int(o.get("sim", 0))
        elif c.kind == "valve" and "opened" in o:
            x = self.value.get(c.name, 0.0)                       # 0 closed .. 1 open, 1.5 s travel
            if force != "off":                                    # "off" = stuck
                x += (1 if b.do[o["do"]] else -1) * STEP / 1.5
            x = self.value[c.name] = min(1.0, max(0.0, x))
            b.di[o["opened"]], b.di[o["closed"]] = int(x == 1), int(x == 0)
        elif c.kind == "supply":
            sign = -1 if o.get("polarity") == "negative" else 1
            if "ao" in o:
                v = self._lag(c.name, b.ao[o["ao"]], 0.3)
                if "ai" in o:
                    b.ai[o["ai"]] = round(force / o["range"] * b.dev.counts if isinstance(force, float)
                                          else v + random.gauss(0, 2) * (v > 5))
                self.volts[c.name] = v / b.dev.counts * o["range"]
            elif b.dev.type == "iseg":
                k = o["channel"]
                v = self._lag(c.name, b.text.get(f"SET{k}", 0.0) * b.text.get(f"ON{k}", 0.0), 0.3)
                b.text[f"MON{k}"] = sign * force if isinstance(force, float) else v
                self.volts[c.name] = abs(v)
            else:
                on = b.text.get(o["output"].upper(), 0) if "output" in o else 1
                v = self._lag(c.name, b.text.get(o["set"].upper(), 0.0) * on, 0.3)
                b.text[o["read"].rstrip("?").upper()] = sign * force if isinstance(force, float) else v
                if "current" in o:
                    b.text[o["current"].rstrip("?").upper()] = v / 1e6
                self.volts[c.name] = abs(v)

    def _peak(self, k):
        """A signal that is highest when one supply is at the right voltage, so scans show something:
        sim: {follows: HV:Einzel, best: 850, width: 60, height: 5000}"""
        x = self.volts.get(k["follows"], 0.0) - k["best"]
        rate = k["height"] * math.exp(-0.5 * (x / k["width"]) ** 2) + 5
        for name, (best, width) in k.get("also", {}).items():             # weaker influence of other electrodes
            rate *= 0.4 + 0.6 * math.exp(-0.5 * ((self.volts.get(name, 0.0) - best) / width) ** 2)
        return max(0, round(random.gauss(rate, math.sqrt(rate))))       # counting noise

    def command(self, line):
        word, name, *rest = line.split() + [""]
        with self.lock:
            if word in ("set", "off", "free"):
                if name not in self.lab.channels:
                    return f"error: no channel {name}"
                if word == "free":
                    self.forced.pop(name, None)
                else:
                    self.forced[name] = "off" if word == "off" else float(rest[0])
                return "ok"
            if name not in self.box:
                return f"error: no device {name}"
            b = self.box[name]
            if word == "peek":
                return json.dumps({"ao": b.ao[:16], "do": b.do[:16], "text": b.text, "writes": b.writes})
            if word == "poke":
                key, v = rest[0], float(rest[1])
                if key[:2] in ("ao", "do") and key[2:].isdigit():
                    getattr(b, key[:2])[int(key[2:])] = int(v)
                else:
                    b.text[key.upper()] = v
                return "ok"
            if word in ("unplug", "plug", "garble"):
                b.plugged, b.garbled = word != "unplug", word == "garble"
            if word == "reboot":
                b.ao, b.do = [0] * 512, [0] * 512
                b.text = {k: 0.0 for k in b.text}
            if word in ("unplug", "reboot"):
                b.cut()
            return "ok" if word in ("unplug", "plug", "reboot", "garble") else f"error: unknown command {word}"


class _Handler(socketserver.BaseRequestHandler):
    def handle(self):
        box = self.server.box
        if not box.plugged:
            return
        box.connections.add(self.request)
        try:
            self.talk(box, self.server.world)
        except OSError:
            pass
        finally:
            box.connections.discard(self.request)

    def lines(self, end):
        data = b""
        while True:
            part = self.request.recv(4096)
            if not part:
                return
            data += part
            *done, data = data.split(end)
            yield from done

    def exactly(self, n):
        data = b""
        while len(data) < n:
            part = self.request.recv(n - len(data))
            if not part:
                raise OSError("closed")
            data += part
        return data


class Wago(_Handler):
    """Modbus TCP: inputs at address 0, read-back of outputs at 512, writes at 0."""

    def talk(self, box, world):
        while True:
            tid, _, length, unit = struct.unpack(">HHHB", self.exactly(7))
            pdu = self.exactly(length - 1)
            with world.lock:
                reply = self.answer(box, pdu)
            self.request.sendall(struct.pack(">HHHB", tid, 0, len(reply) + 1, unit) + reply)

    @staticmethod
    def answer(box, pdu):
        fn, addr, arg = struct.unpack(">BHH", pdu[:5])
        if fn == 3 and addr in (0x1022, 0x1023, 0x1024, 0x1025, 0x2012) and arg == 1:
            n = box.dev.count                              # size of the process image, in bits
            v = {0x1022: 16 * n["ao"], 0x1023: 16 * n["ai"], 0x1024: n["do"], 0x1025: n["di"], 0x2012: 362}[addr]
            return bytes([fn, 2]) + struct.pack(">H", v)
        c, area, a = box.dev.count, addr >= 512, addr % 512
        words = (box.ao, c["ao"]) if area else (box.ai, c["ai"])
        bits = (box.do, c["do"]) if area else (box.di, c["di"])
        if fn in (1, 2):
            if a + arg > bits[1]:
                return bytes([fn | 0x80, 2])                       # "no such address"
            raw = bytearray((arg + 7) // 8)
            for i, bit in enumerate(bits[0][a:a + arg]):
                raw[i // 8] |= bit << (i % 8)
            return bytes([fn, len(raw)]) + bytes(raw)
        if fn in (3, 4):
            if a + arg > words[1]:
                return bytes([fn | 0x80, 2])
            return bytes([fn, 2 * arg]) + b"".join(
                struct.pack(">h", max(-32768, min(32767, w))) for w in words[0][a:a + arg])
        if fn == 5 and addr < c["do"]:
            box.do[addr] = int(arg == 0xFF00)
        elif fn == 6 and addr < c["ao"]:
            box.ao[addr] = arg - 65536 if arg > 32767 else arg
        else:
            return bytes([fn | 0x80, 2 if fn in (5, 6) else 1])
        box.writes += 1
        return pdu[:5]


class Scpi(_Handler):
    """Remembers "NAME value" and answers "NAME?"."""

    def talk(self, box, world):
        end = {"lf": b"\n", "cr": b"\r", "crlf": b"\r\n"}[box.dev.ending]
        own = [c for c in world.lab.channels.values() if c.device == box.dev.name and "ask" in c.opt]
        for line in self.lines(end):
            text = line.decode("ascii", "replace").strip().upper()
            with world.lock:
                hit = next((c for c in own if text == c.opt["ask"].upper()), None)
                put = [(c, m) for c in own if "send" in c.opt for m in
                       [re.fullmatch(re.escape(c.opt["send"].upper()).replace(r"\{\}", "([-+0-9.E]+)"), text)] if m]
                if hit:
                    v = f"{box.text.get(('OWN ' + hit.name).upper(), 0.0):+.6E}"
                    self.request.sendall(hit.opt.get("answer", "{}").replace("{}", v).encode() + end)
                elif put:
                    box.text[("OWN " + put[0][0].name).upper()] = float(put[0][1][1])
                    box.writes += 1
                elif text.endswith("?"):
                    if text == "*IDN?":
                        reply = "SIMULATED,INSTRUMENT,0,1.0"
                    else:
                        v = box.text.get(text[:-1], 0.0)
                        reply = str(int(v)) if text.startswith("OUTP") else f"{v:+.6E}"
                    self.request.sendall(reply.encode() + end)
                else:
                    m = re.fullmatch(r"(\S+)\s+([-+0-9.E]+)", text)
                    if m:
                        box.text[m[1]] = float(m[2])
                        box.writes += 1


class Pfeiffer(_Handler):
    """Telegrams of pfeiffer.proto. A telegram with a wrong checksum gets no answer, as on a real bus."""

    def talk(self, box, world):
        parameters = {"309": ("speed", 1), "310": ("current", 100), "316": ("power", 1), "326": ("temperature", 1)}
        for line in self.lines(b"\r"):
            t = line.decode("ascii", "replace").strip()
            if len(t) < 13 or f"{sum(t[:-3].encode()) % 256:03d}" != t[-3:]:
                continue
            address, action, number, data = t[:3], t[3:5], t[5:8], t[10:-3]
            unit = int(address)
            with world.lock:
                if number == "010":
                    if action == "10":
                        box.text[f"PUMP{unit}"], box.writes = float(data == "111111"), box.writes + 1
                    data = "111111" if box.text.get(f"PUMP{unit}") else "000000"
                elif number in parameters:
                    name, factor = parameters[number]
                    data = f"{max(0, round(box.text.get(f'{name}{unit}', 0) * factor)):06d}"
                else:
                    data = "NO_DEF"
            reply = f"{address}10{number}{len(data):02d}{data}"
            if box.garbled:
                reply = reply[:-1] + "9" if reply[-1] != "9" else reply[:-1] + "8"
                check = 0
            else:
                check = sum(reply.encode()) % 256
            self.request.sendall(f"{reply}{check:03d}\r".encode())


class Iseg(_Handler):
    """The six commands of iseg.proto, with the reply style of the iseg manual."""

    def talk(self, box, world):
        def number(v, unit):
            mantissa, exponent = f"{v:.5E}".split("E")
            return f"{mantissa}E{int(exponent)}{unit}"
        for line in self.request.makefile("rb"):
            text = line.decode("ascii", "replace").strip().upper()
            with world.lock:
                t, reply = box.text, None
                if m := re.fullmatch(r":READ:VOLT\? \(@(\d+)\)", text):
                    reply = number(t.get("SET" + m[1], 0.0), "V")
                elif m := re.fullmatch(r":MEAS:VOLT\? \(@(\d+)\)", text):
                    reply = number(t.get("MON" + m[1], 0.0), "V")
                elif m := re.fullmatch(r":MEAS:CURR\? \(@(\d+)\)", text):
                    reply = number(t.get("MON" + m[1], 0.0) / 1e9, "A")
                elif m := re.fullmatch(r":READ:CHAN:STATUS\? \(@(\d+)\)", text):
                    reply = str(128 + 8 * int(t.get("ON" + m[1], 0)))
                elif m := re.fullmatch(r":VOLT (ON|OFF),\(@(\d+)\)", text):
                    t["ON" + m[2]], box.writes = float(m[1] == "ON"), box.writes + 1
                elif m := re.fullmatch(r":VOLT ([-+0-9.E]+),\(@(\d+)\)", text):
                    t["SET" + m[2]], box.writes = float(m[1]), box.writes + 1
                elif text == "*IDN?":
                    reply = "iseg Spezialelektronik GmbH,SIMULATED,000000,0.00"
            if reply:
                self.request.sendall(reply.encode() + b"\r\n")


class Tpg(_Handler):
    """PR1 / ACK / ENQ / "0,+1.2300E-07"."""

    def talk(self, box, world):
        channel, text = 1, b""
        while True:
            byte = self.exactly(1)
            if byte == b"\x05":
                p = box.gauge.get(channel, 0.0)
                reply = f"0,{p:+.4E}" if p else "4,+2.0000E-02"         # 4 = sensor off
                self.request.sendall(reply.encode() + b"\r\n")
            elif byte == b"\r":
                known = text in (b"PR1", b"PR2")
                channel = int(text[2:]) if known else channel
                self.request.sendall((b"\x06" if known else b"\x15") + b"\r\n")
                text = b""
            elif byte != b"\n":
                text += byte


def crc16(data):
    """VACOM manual A.9: polynomial 0xA001, start value 0xFFFF."""
    crc = 0xFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            crc = (crc >> 1) ^ 0xA001 if crc & 1 else crc >> 1
    return struct.pack("<H", crc)


class Vacom(_Handler):
    def talk(self, box, world):
        while True:
            frame = self.exactly(24)
            if frame[22:] != crc16(frame[:22]) or frame[4:6] != b"\x20\x08":
                continue                                            # a real gauge stays silent too
            body = b"\xa5\x70\x00\x00\x20\x08" + struct.pack("<f", box.pressure) + bytes(12)
            self.request.sendall(body + (b"\0\0" if box.garbled else crc16(body)))


class Control(socketserver.StreamRequestHandler):
    def handle(self):
        for line in self.rfile:
            try:
                answer = self.server.world.command(line.decode())
            except (ValueError, IndexError) as e:
                answer = f"error: {e}"
            self.wfile.write(answer.encode() + b"\n")


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def serve(lab, plan):
    """Start every simulated box and block."""
    world = World(lab)
    handlers = {"wago": Wago, "scpi": Scpi, "vacom": Vacom, "iseg": Iseg, "tpg": Tpg, "pfeiffer": Pfeiffer}
    ports = [(plan.sim_port[n], handlers[d.type], world.box[n]) for n, d in lab.devices.items()]
    for port, handler, box in ports + [(plan.sim_control, Control, None)]:
        s = Server(("127.0.0.1", port), handler)
        s.world, s.box = world, box
        threading.Thread(target=s.serve_forever, daemon=True).start()
    while True:
        time.sleep(3600)
