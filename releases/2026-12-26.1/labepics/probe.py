"""./lab probe - can this PC talk to each box? Only reads; never changes an output.

Use it while commissioning, before the IOCs run. Some boxes accept a single connection,
so stop the IOCs first if a box reports "refused" or stays silent.
"""
import socket
import struct

from .sim import crc16


def _modbus(sock, function, address, count):
    sock.sendall(struct.pack(">HHHBBHH", 1, 0, 6, 0, function, address, count))
    head = _exactly(sock, 9)
    if head[7] & 0x80:
        raise ValueError(f"Modbus error {head[8]} at address {address}")
    return _exactly(sock, head[8])


def _exactly(sock, n):
    data = b""
    while len(data) < n:
        part = sock.recv(n - len(data))
        if not part:
            raise OSError("connection closed")
        data += part
    return data


def _line(sock, question, end=b"\n"):
    sock.sendall(question)
    data = b""
    while not data.endswith(end):
        part = sock.recv(200)
        if not part:
            break
        data += part
    return data.decode("ascii", "replace").strip()


def _wago(sock, d):
    word = lambda a: struct.unpack(">H", _modbus(sock, 3, a, 1))[0]
    found = {"ao": word(0x1022) // 16, "ai": word(0x1023) // 16, "do": word(0x1024), "di": word(0x1025)}
    text = f"coupler 750-{word(0x2012)}, fitted: " + ", ".join(f"{n} {k}" for k, n in found.items())
    wrong = [f"{k} is {d.count[k]} in mylab.yaml but {found[k]} on the rail" for k in found if found[k] != d.count[k]]
    return not wrong, text + ("" if not wrong else ". CHECK: " + "; ".join(wrong))


def _vacom(sock, d):
    ask = bytes.fromhex("a55000002008") + bytes(16)
    sock.sendall(ask + crc16(ask))
    r = _exactly(sock, 24)
    good = r[22:] == crc16(r[:22]) and r[:6] == bytes.fromhex("a57000002008")
    return good, f"pressure {struct.unpack('<f', r[6:10])[0]:.2e} mbar" if good else f"unexpected reply {r.hex(' ')}"


def _tpg(sock, d):
    answer = _line(sock, b"PR1\r")
    if "\x06" not in answer:
        return False, f"no acknowledge, got '{answer}'"
    return True, f"gauge 1 answers '{_line(sock, chr(5).encode())}' (first digit 0 = good)"


def _pfeiffer(sock, d):
    """Asks address 1 for its speed. Other addresses on the same line are not tried."""
    ask = b"0010030902=?"
    sock.sendall(ask + b"%03d\r" % (sum(ask) % 256))
    data = b""
    while not data.endswith(b"\r"):
        part = sock.recv(100)
        if not part:
            break
        data += part
    text = data.decode("ascii", "replace").strip()
    good = len(text) > 13 and f"{sum(text[:-3].encode()) % 256:03d}" == text[-3:]
    return good, f"address 1 answers '{text}'" if good else f"no valid telegram, got '{text}'"


def device(d, address, serial):
    """(ok, one line of text)"""
    if serial:
        return None, "serial port of this PC: check it with the IOC running"
    host, port = address.rsplit(":", 1)
    try:
        with socket.create_connection((host, int(port)), 2) as s:
            s.settimeout(2)
            if d.type == "wago":
                return _wago(s, d)
            if d.type == "vacom":
                return _vacom(s, d)
            if d.type == "tpg":
                return _tpg(s, d)
            if d.type == "pfeiffer":
                return _pfeiffer(s, d)
            end = {"lf": b"\n", "cr": b"\r", "crlf": b"\r\n"}["crlf" if d.type == "iseg" else d.ending]
            answer = _line(s, b"*IDN?" + end, end[-1:])
            return bool(answer), f"it says '{answer}'" if answer else "connected, but no answer to *IDN?"
    except socket.timeout:
        return False, "no answer in 2 s. Wrong address, box off, cable, or already in use by an IOC?"
    except ConnectionRefusedError:
        return False, "the address exists but refuses this port. Wrong port, or already in use?"
    except (OSError, ValueError, struct.error) as e:
        return False, f"problem: {e}"
