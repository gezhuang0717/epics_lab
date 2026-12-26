"""Draws every figure of the manual, in English and Chinese:  python3 manual/figures.py

Original drawings, not to scale. Each figure is one function; t("English", "中文") gives a
label in both languages. Output: manual/figures/<name>_<en|zh>.svg and .png
"""
import html
import subprocess
from pathlib import Path

OUT = Path(__file__).parent / "figures"
INK, SOFT, LINE, PAPER = "#1b2730", "#5a6975", "#b9c5ce", "#ffffff"
BLUE, PALE, RED, AMBER, GREEN, GREY, DARK = "#1b6fa3", "#dcebf5", "#c62828", "#e08a00", "#2e7d5b", "#eef2f4", "#46545f"
LANG = "en"


def t(en, zh):
    return zh if LANG == "zh" else en


class Fig:
    def __init__(self, w, h):
        self.w, self.h, self.s = w, h, []

    def rect(self, x, y, w, h, fill=PAPER, line=INK, r=4, width=1.6, dash=""):
        self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{line}" '
                      f'stroke-width="{width}"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>')

    def circle(self, x, y, r, fill=PAPER, line=INK, width=1.6):
        self.s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{line}" stroke-width="{width}"/>')

    def path(self, d, line=INK, width=2, fill="none", arrow=False, dash=""):
        self.s.append(f'<path d="{d}" fill="{fill}" stroke="{line}" stroke-width="{width}" stroke-linejoin="round"'
                      + (f' marker-end="url(#a{line[1:]})"' if arrow else "") + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")

    def line(self, *p, **k):
        """Points as x1, y1, x2, y2, ..."""
        self.path("M" + " L".join(f"{p[i]} {p[i + 1]}" for i in range(0, len(p), 2)), **k)

    def text(self, x, y, s, size=16, color=INK, bold=False, at="middle", mono=False):
        for i, part in enumerate(s.split("\n")):
            family = "DejaVu Sans Mono, Noto Sans CJK SC" if mono else "Noto Sans CJK SC"
            self.s.append(f'<text x="{x}" y="{y + i * size * 1.32:.1f}" font-family="{family}" font-size="{size}" fill="{color}" '
                          f'text-anchor="{at}" font-weight="{700 if bold else 400}">{html.escape(part)}</text>')

    def box(self, x, y, w, h, title, sub="", fill=PAPER, line=INK, size=17, color=INK, r=6):
        """Rectangle with a centred title and optional smaller lines below it."""
        self.rect(x, y, w, h, fill, line, r)
        n = sub.count("\n") + 1 if sub else 0
        titles = title.count("\n") + 1
        top = y + h / 2 - (titles * size * 1.32 + n * 14 * 1.32) / 2 + size
        self.text(x + w / 2, top, title, size, color, True)
        if sub:
            self.text(x + w / 2, top + titles * size * 1.32 - 1, sub, 14, color if color != INK else SOFT)

    def rj45(self, x, y, label=""):
        self.rect(x, y, 30, 26, DARK, INK, 2)
        self.rect(x + 6, y + 8, 18, 14, "#1f272d", INK, 1, 1)
        for i in range(5):
            self.line(x + 9 + i * 3, y + 9, x + 9 + i * 3, y + 14, line="#d9b44a", width=1)
        if label:
            self.text(x + 15, y + 42, label, 12, SOFT)

    def save(self, name):
        colours = {INK, SOFT, BLUE, RED, AMBER, GREEN, LINE}
        marks = "".join(f'<marker id="a{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                        f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for c in colours)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}">'
               f'<defs>{marks}</defs><rect width="{self.w}" height="{self.h}" fill="{PAPER}"/>{"".join(self.s)}</svg>')
        p = OUT / f"{name}_{LANG}.svg"
        p.write_text(svg, encoding="utf-8")
        subprocess.run(["rsvg-convert", "-w", str(self.w * 2), "-o", str(p.with_suffix(".png")), str(p)], check=True)


def system():
    f = Fig(1100, 640)
    rows = [(30, t("What you use", "您使用的部分")), (190, t("EPICS servers (IOCs)", "EPICS 服务器（IOC）")),
            (350, t("Boxes with an address", "带地址的设备")), (500, t("Things in the lab", "实验室中的实物"))]
    for y, s in rows:
        f.rect(20, y, 1060, 118, GREY, LINE, 8, 1)
        f.text(34, y + 24, s, 15, SOFT, True, "start")
    for x, a, b in ((250, t("Screen", "操作界面"), "PyQt6"), (450, t("Logger", "数据记录"), "SQLite"),
                    (650, t("Web page", "网页"), t("read only", "只读")), (850, t("Your scripts", "您的脚本"), "Python, caget")):
        f.box(x, 58, 170, 72, a, b, PALE, BLUE)
    for x, a, b in ((250, "vacuum", t("gauges, pumps, valve", "真空规、泵、阀")), (520, "hv", t("high voltage", "高压")),
                    (790, "rf", t("generator, counter", "信号源、计数器"))):
        f.box(x, 218, 230, 72, a, b, PALE, BLUE)
    xs = [(200, "WAGO1"), (360, "GAUGE1"), (520, "WAGO2"), (680, "ISEG1"), (840, "RFGEN1")]
    for x, a in xs:
        f.box(x, 378, 140, 70, a, {"WAGO1": "Modbus TCP", "WAGO2": "Modbus TCP", "GAUGE1": t("serial to LAN", "串口转网口"),
                                   "ISEG1": "SCPI", "RFGEN1": "SCPI"}[a])
    for x, a in ((200, t("pump, valve,\nPirani gauge", "泵、阀、\n皮拉尼规")), (360, t("vacuum\ngauge", "真空规")),
                 (520, t("mirror and\nlens supplies", "反射镜与\n透镜电源")), (680, t("source, MCP", "离子源、MCP")),
                 (840, t("RFQ rods", "RFQ 杆"))):
        f.box(x, 528, 140, 70, a, size=15)
    f.line(635, 130, 635, 214, line=BLUE, width=3, arrow=True)
    f.text(650, 176, t("Channel Access: one language for every value", "Channel Access：所有数值用同一种语言"), 15, BLUE, True, "start")
    for a, b in ((330, 270), (390, 430), (600, 590), (670, 750), (900, 910)):
        f.line(a, 290, b, 374, line=SOFT, arrow=True)
    for x, _ in xs:
        f.line(x + 70, 448, x + 70, 524, line=SOFT, arrow=True)
    f.save("system")


def network():
    f = Fig(1100, 560)
    f.box(40, 210, 200, 130, t("Control PC", "控制电脑"), "192.168.50.2\n" + t("Linux, EPICS", "Linux，EPICS"), PALE, BLUE)
    f.box(40, 40, 200, 80, t("Institute network", "单位网络"), t("internet, email", "互联网、邮件"), GREY, LINE)
    f.line(140, 120, 140, 206, line=SOFT)
    f.text(152, 170, t("network card 1", "网卡 1"), 14, SOFT, at="start")
    f.rect(360, 238, 420, 74, DARK, INK, 6)
    f.text(570, 262, t("Network switch, for the lab only", "网络交换机，仅供实验室使用"), 16, "#ffffff", True)
    for i in range(10):
        f.rj45(376 + i * 39, 276)
    f.line(240, 275, 356, 275, line=BLUE, width=3)
    f.text(298, 262, t("card 2", "网卡 2"), 14, BLUE)
    top = [("WAGO1", "192.168.50.11", "port 502"), ("WAGO2", "192.168.50.12", "port 502"), (t("Serial servers", "串口服务器"), "192.168.50.21, .22", "port 4001")]
    bottom = [(t("HV supply", "高压电源"), "192.168.50.31", "port 5025"), ("iseg", "192.168.50.32", "port 10001"), (t("Generator", "信号发生器"), "192.168.50.41", "port 5025"), (t("Counter", "计数器"), "192.168.50.42", "port 5025")]
    for i, (a, b, c) in enumerate(top):
        x = 330 + i * 250
        f.box(x, 50, 220, 96, a, f"{b}\n{c}")
        f.line(x + 110, 146, x + 110 if 360 < x + 110 < 780 else 740, 236, line=BLUE, width=2.4)
    for i, (a, b, c) in enumerate(bottom):
        x = 300 + i * 200
        f.box(x, 410, 180, 100, a, f"{b}\n{c}")
        f.line(x + 90, 410, min(max(x + 90, 390), 760), 314, line=BLUE, width=2.4)
    f.line(140, 340, 140, 420, line=SOFT, dash="6 5")
    f.box(40, 422, 200, 88, t("Second screen PC", "第二台显示电脑"), "192.168.50.3\n" + t("connects to the switch", "接到交换机"), GREY, LINE, 15)
    f.save("network")


def wago():
    f = Fig(1100, 520)
    f.rect(20, 250, 1060, 26, "#cfd6db", SOFT, 2)
    f.text(1080, 442, t("35 mm DIN rail", "35 mm DIN 导轨"), 13, SOFT, at="end")
    y, h = 90, 330
    f.rect(50, y, 170, h, "#dfe4e8", INK, 6)
    f.text(135, y + 26, "WAGO", 18, INK, True)
    f.text(135, y + 46, "750-362", 15, SOFT)
    f.rj45(74, y + 66, "X1")
    f.rj45(124, y + 66, "X2")
    f.rect(74, y + 130, 26, 104, DARK, INK, 2)
    for i in range(8):
        f.rect(80, y + 135 + i * 12, 14, 8, "#ffffff" if i not in (7, 6, 4) else AMBER, INK, 1, 1)
    f.text(112, y + 176, t("address\nswitch", "地址\n开关"), 13, SOFT, at="start")
    for i, s in enumerate(("+", "+", "–", "–")):
        f.circle(78 + i * 32, y + 274, 11, PAPER, INK)
        f.text(78 + i * 32, y + 279, s, 14, RED if s == "+" else INK, True)
    f.text(135, y + 308, t("24 V for the system", "系统 24 V"), 13, SOFT)
    mods = [("750-602", t("24 V\nfeed", "24 V\n馈电"), "#e4e4e4"), ("750-430", t("8 digital\ninputs", "8 路\n数字输入"), "#f4e58a"),
            ("750-530", t("8 digital\noutputs", "8 路\n数字输出"), "#f0a9a0"), ("750-457", t("4 analog\ninputs", "4 路\n模拟输入"), "#a9d6b5"),
            ("750-457", t("4 analog\ninputs", "4 路\n模拟输入"), "#a9d6b5"), ("750-559", t("4 analog\noutputs", "4 路\n模拟输出"), "#a8c8e8"),
            ("750-559", t("4 analog\noutputs", "4 路\n模拟输出"), "#a8c8e8"), ("750-600", t("end", "末端"), "#e4e4e4")]
    for i, (no, what, c) in enumerate(mods):
        x = 224 + i * 104
        f.rect(x, y, 98, h, "#eef1f3", INK, 5)
        f.rect(x, y, 98, 34, c, INK, 5)
        f.text(x + 49, y + 23, no, 15, INK, True)
        f.text(x + 49, y + 56, what, 14)
        if no != "750-600":
            for k in range(8):
                cx, cy = x + 32 + (k // 4) * 34, y + 112 + (k % 4) * 42
                f.circle(cx, cy, 11, PAPER, INK)
                f.text(cx, cy + 5, str(k + 1), 12, SOFT)
    f.text(550, 40, t("One WAGO station. The PC sees it as one device with one IP address.", "一个 WAGO 站。电脑把它看作一台设备，只有一个 IP 地址。"), 17, INK, True)
    f.text(550, 66, t("Module colours in this drawing: yellow DI, red DO, green AI, blue AO. Terminals are numbered as printed on the module.",
                      "图中模块颜色：黄 DI，红 DO，绿 AI，蓝 AO。端子编号以模块上的印字为准。"), 14, SOFT)
    f.text(550, 462, t("The order on the rail decides the channel numbers: the first AI module is ai 0 to 3, the second is ai 4 to 7.",
                       "导轨上的顺序决定通道编号：第一块 AI 模块为 ai 0 至 3，第二块为 ai 4 至 7。"), 15, INK)
    f.save("wago")


def power():
    f = Fig(1100, 470)
    f.box(30, 170, 150, 110, t("Mains", "市电"), t("230 V AC\nby an electrician", "230 V AC\n由电工接线"), "#fbe9e7", RED)
    f.line(180, 225, 226, 225, line=RED, width=4)
    f.box(230, 160, 170, 130, t("Power supply\n24 V DC", "24 V 直流\n电源"), "WAGO 787-722\n5 A", GREY)
    outs = [(60, "F1  2 A", t("WAGO system\n(coupler + and –)", "WAGO 系统\n（耦合器 + 和 –）")), (170, "F2  2 A", t("WAGO field\n(750-602)", "WAGO 现场侧\n（750-602）")),
            (280, "F3  1 A", t("Vacuum gauges", "真空规")), (390, "F4  2 A", t("Valve coils, relays", "阀门线圈、继电器"))]
    f.line(400, 200, 450, 200, line=RED, width=3)
    f.line(450, 85, 450, 415, line=RED, width=3)
    f.line(400, 250, 430, 250, line=INK, width=3)
    for y, fuse, what in outs:
        f.line(450, y + 25, 510, y + 25, line=RED, width=2.4)
        f.rect(510, y + 12, 96, 26, PAPER, INK, 3)
        f.text(558, y + 31, fuse, 14, INK, True)
        f.line(606, y + 25, 706, y + 25, line=RED, width=2.4, arrow=True)
        f.box(712, y - 10, 260, 70, what, size=15)
        f.line(972, y + 25, 1030, y + 25, line=INK, width=2.4)
    f.line(1030, 85, 1030, 452, 430, 452, 430, 250, line=INK, width=2.4)
    f.text(560, 36, t("Red = +24 V, black = 0 V. One fuse per branch: a fault in one valve does not switch off the gauges.",
                      "红 = +24 V，黑 = 0 V。每路一只保险丝：一个阀门故障不会让真空规断电。"), 15, INK)
    f.save("power")


def gauge():
    f = Fig(1100, 500)
    f.rect(70, 330, 120, 26, "#cfd6db", INK, 2)
    f.rect(100, 296, 60, 34, "#e3e8eb", INK, 2)
    f.rect(76, 130, 108, 168, "#dfe6ea", INK, 8)
    f.text(130, 190, "PKR 361", 17, INK, True)
    f.text(130, 212, t("vacuum gauge", "真空规"), 14, SOFT)
    f.circle(130, 260, 6, GREEN)
    f.rect(112, 100, 36, 30, DARK, INK, 3)
    f.text(130, 384, t("flange DN 25 ISO-KF", "法兰 DN 25 ISO-KF"), 14, SOFT)
    f.circle(330, 200, 84, "#f7f9fa", INK, 2)
    import math
    names = {1: "ID", 2: t("signal +", "信号 +"), 3: t("signal –", "信号 –"), 4: "+24 V", 5: "0 V", 6: t("screen", "屏蔽")}
    for n in range(1, 7):
        a = math.radians(-60 + n * 60)
        x, y = 330 + 50 * math.cos(a), 200 + 50 * math.sin(a)
        f.circle(x, y, 15, PALE, BLUE)
        f.text(x, y + 6, str(n), 16, INK, True)
    f.text(330, 312, t("6-pin plug (pin numbers are printed\non the plug; layout here is schematic)", "6 芯插头（针号印在插头上，\n此处仅为示意布局）"), 13, SOFT)
    f.rect(730, 60, 160, 210, "#a9d6b5", INK, 6)
    f.text(810, 86, "750-457", 17, INK, True)
    f.text(810, 106, t("analog input", "模拟输入"), 14)
    for i, s in enumerate(("1  AI 1", t("2  ground", "2  地"))):
        f.rect(746, 124 + i * 56, 128, 40, PAPER, INK, 4)
        f.text(810, 150 + i * 56, s, 16, INK, True)
    f.box(730, 330, 160, 100, t("24 V supply", "24 V 电源"), t("branch F3", "F3 支路"), GREY)
    rows = [(2, 144, BLUE), (3, 200, INK), (4, 352, RED), (5, 408, INK), (6, 460, SOFT)]
    for n, y, c in rows:
        f.text(470, y + 5, f"{n}", 17, INK, True)
        f.text(490, y + 5, names[n], 15, INK, at="start")
        f.line(580, y, 742 if n in (2, 3) else 726 if n in (4, 5) else 640, y, line=c, width=2.6, dash="6 4" if n == 6 else "")
    f.text(650, 465, t("to earth, at the cabinet end only", "接地，仅在机柜一端"), 14, SOFT, at="start")
    f.text(550, 34, t("Vacuum gauge with 0 to 10 V output, wired to a WAGO analog input", "0 至 10 V 输出的真空规接到 WAGO 模拟输入"), 17, INK, True)
    f.text(910, 150, t("0 to 10 V", "0 至 10 V"), 14, SOFT, at="start")
    f.text(910, 206, t("measured against\npin 3, not pin 5", "以 3 脚为参考，\n不是 5 脚"), 14, SOFT, at="start")
    f.save("gauge")


def serial():
    f = Fig(1100, 480)
    f.rect(40, 130, 250, 130, "#e9edf0", INK, 6)
    f.rect(60, 150, 110, 50, "#17303f", INK, 3)
    f.text(115, 183, "8.1E-8", 20, "#8fe3ff", True, mono=True)
    f.text(230, 180, "TPG 361", 16, INK, True)
    f.text(165, 236, t("gauge controller", "真空规控制器"), 14, SOFT)
    f.rect(470, 120, 170, 150, "#3f8f5f", INK, 8)
    f.text(555, 154, "MOXA", 18, "#ffffff", True)
    f.text(555, 176, "NPort 5150", 15, "#ffffff")
    f.text(555, 200, t("serial server", "串口服务器"), 14, "#ffffff")
    f.rj45(600, 222)
    f.rect(484, 218, 84, 36, DARK, INK, 10)
    for i in range(5):
        f.circle(498 + i * 14, 230, 3, "#d9b44a", "#d9b44a")
    for i in range(4):
        f.circle(505 + i * 14, 242, 3, "#d9b44a", "#d9b44a")
    f.line(290, 236, 480, 236, line=INK, width=4)
    f.text(382, 222, t("serial cable", "串口线"), 15, INK)
    f.line(630, 236, 830, 236, line=BLUE, width=4)
    f.text(730, 222, t("network cable", "网线"), 15, BLUE)
    f.box(830, 190, 220, 90, t("Switch and PC", "交换机和电脑"), t("address 192.168.50.22:4001", "地址 192.168.50.22:4001"), PALE, BLUE)
    f.text(550, 44, t("A serial instrument on the network", "把串口仪器接入网络"), 17, INK, True)
    f.text(550, 70, t("Set the serial server to TCP Server mode, data port 4001, and to the instrument's speed (e.g. 9600, 8, none, 1).",
                      "把串口服务器设为 TCP Server 模式，数据端口 4001，并设为仪器的通信参数（如 9600, 8, 无校验, 1）。"), 14, SOFT)
    f.text(60, 332, t("RS-232, 9-pin plug of the NPort:", "RS-232，NPort 的 9 针插头："), 16, INK, True, "start")
    for i, (p, n, w) in enumerate((("2", "RxD", t("receives", "接收")), ("3", "TxD", t("sends", "发送")), ("5", "GND", t("ground", "地")))):
        f.box(60 + i * 170, 350, 150, 60, f"{p}  {n}", w, size=16)
    f.text(600, 362, t("The TxD of one side must reach the RxD of the other.\nNo answer at all? Swap wires 2 and 3 (null-modem cable).",
                       "一侧的 TxD 必须接到另一侧的 RxD。\n完全没有回应时，对调 2、3 线（零调制解调器线）。"), 15, INK, at="start")
    f.text(600, 428, t("RS-485 uses other pins. Follow the label of your model.", "RS-485 使用其他针脚，请按您的型号标签接线。"), 14, SOFT, at="start")
    f.save("serial")


def supply():
    f = Fig(1100, 520)
    f.text(550, 32, t("Two ways to control a high-voltage supply", "控制高压电源的两种方式"), 17, INK, True)
    f.text(60, 66, t("A. Analog: 0 to 10 V means 0 to full voltage", "A. 模拟：0 至 10 V 对应 0 至满电压"), 16, BLUE, True, "start")
    f.rect(60, 84, 170, 150, "#a8c8e8", INK, 6)
    f.text(145, 108, "WAGO", 16, INK, True)
    for i, s in enumerate((t("AO  set", "AO 设定"), t("AI  monitor", "AI 监测"), t("ground", "地"))):
        f.rect(76, 118 + i * 38, 138, 30, PAPER, INK, 3)
        f.text(145, 138 + i * 38, s, 14)
    f.rect(470, 84, 190, 150, "#e3e8eb", INK, 6)
    f.text(565, 108, t("HV module", "高压模块"), 16, INK, True)
    for i, s in enumerate(("V set", "V mon", "GND")):
        f.rect(486, 118 + i * 38, 90, 30, PAPER, INK, 3)
        f.text(531, 138 + i * 38, s, 14)
        f.line(214, 133 + i * 38, 482, 133 + i * 38, line=(BLUE, GREEN, INK)[i], width=2.6, arrow=i == 0)
    f.text(345, 126, "0–10 V", 13, BLUE)
    f.text(345, 164, "0–10 V", 13, GREEN)
    f.text(60, 290, t("B. Network: the supply has its own computer", "B. 网络：电源自带处理器"), 16, BLUE, True, "start")
    f.box(60, 308, 170, 110, t("Switch", "交换机"), "SCPI text\nport 10001", PALE, BLUE)
    f.rect(470, 300, 190, 130, "#e3e8eb", INK, 6)
    f.text(565, 326, "iseg SHR / NHR", 16, INK, True)
    f.rect(486, 338, 90, 34, "#17303f", INK, 3)
    f.text(531, 361, "2000 V", 15, "#8fe3ff", True, mono=True)
    f.rj45(500, 384)
    f.line(230, 397, 498, 397, line=BLUE, width=3)
    f.text(360, 384, ":VOLT 2000,(@0)", 14, BLUE, mono=True)
    for y in (160, 360):
        f.rect(644, y - 16, 40, 32, "#d9b44a", INK, 6)
        f.line(684, y, 800, y, line=RED, width=6)
    f.line(800, 160, 800, 360, line=LINE, width=1)
    f.text(742, 146, "SHV", 15, RED, True)
    f.text(742, 346, "SHV", 15, RED, True)
    f.rect(830, 90, 220, 340, GREY, INK, 10)
    f.text(940, 118, t("Vacuum chamber", "真空室"), 16, INK, True)
    for y in (160, 360):
        f.rect(806, y - 20, 34, 40, "#cfd6db", INK, 3)
        f.line(840, y, 900, y, line=RED, width=4)
        f.rect(900, y - 34, 20, 68, PALE, BLUE, 2)
    f.text(960, 238, t("electrodes", "电极"), 15, SOFT)
    f.text(940, 262, t("feedthroughs on flanges", "法兰上的馈通"), 14, SOFT)
    f.line(940, 430, 940, 456, line=GREEN, width=4)
    for i in range(3):
        f.line(916 + i * 8, 456 + i * 8, 964 - i * 8, 456 + i * 8, line=GREEN, width=3)
    f.text(980, 470, t("protective earth", "保护接地"), 14, GREEN, at="start")
    f.text(60, 470, t("Chamber, supply and cabinet share one solid earth connection. Fit it first and remove it last.",
                      "真空室、电源和机柜共用可靠的接地。最先接上，最后拆除。"), 15, RED, True, "start")
    f.save("supply")


def valve():
    f = Fig(1100, 480)
    f.text(550, 32, t("Pneumatic gate valve with solenoid and two end switches", "带电磁阀和两个到位开关的气动闸阀"), 17, INK, True)
    f.rect(50, 80, 170, 300, "#f0a9a0", INK, 6)
    f.text(135, 106, "750-530", 16, INK, True)
    f.rect(66, 124, 138, 36, PAPER, INK, 3)
    f.text(135, 148, t("do 2  output", "do 2 输出"), 15)
    f.rect(50, 226, 170, 154, "#f4e58a", INK, 6)
    f.text(135, 250, "750-430", 16, INK, True)
    for i, s in enumerate((t("di 0  opened", "di 0 已开"), t("di 1  closed", "di 1 已关"))):
        f.rect(66, 264 + i * 52, 138, 36, PAPER, INK, 3)
        f.text(135, 288 + i * 52, s, 15)
    f.box(430, 90, 150, 104, t("Solenoid\nvalve", "电磁阀"), "24 V DC", GREY)
    f.line(204, 142, 426, 142, line=RED, width=2.6, arrow=True)
    f.text(312, 130, t("24 V from the output", "输出端 24 V"), 14, RED)
    f.line(505, 194, 505, 216, line=INK, width=2.4)
    f.text(516, 214, "0 V", 14, INK, at="start")
    f.path("M400 142 L400 204 L505 204", line=INK, width=1.6)
    f.path("M390 182 L410 182 L400 164 Z M390 164 L410 164", line=INK, width=1.8, fill=INK)
    f.text(384, 178, t("diode", "二极管"), 13, SOFT, at="end")
    f.path("M580 142 L730 142 L730 126", line=BLUE, width=7)
    f.text(640, 130, t("compressed air", "压缩空气"), 14, BLUE)
    f.rect(700, 60, 60, 66, "#dfe6ea", INK, 4)
    f.rect(722, 126, 16, 70, SOFT, INK, 1)
    f.rect(680, 190, 100, 170, "#e3e8eb", INK, 6)
    f.rect(600, 250, 260, 50, PAPER, INK, 2)
    f.rect(722, 226, 16, 98, BLUE, INK, 2)
    f.text(880, 280, t("beam pipe", "束流管"), 14, SOFT, at="start")
    f.text(880, 220, t("gate", "闸板"), 14, BLUE, at="start")
    f.line(876, 216, 742, 236, line=BLUE, width=1.4)
    for y, yy, s in ((80, 282, t("switch: open", "开到位")), (112, 334, t("switch: closed", "关到位"))):
        f.rect(764, y - 10, 26, 20, AMBER, INK, 2)
        f.text(800, y - 7, s, 14, INK, at="start")
    f.path("M790 80 L1020 80 L1020 410 L236 410 L236 282 L208 282", line=GREEN, width=2.2, arrow=True)
    f.path("M790 112 L1000 112 L1000 392 L252 392 L252 334 L208 334", line=GREEN, width=2.2, arrow=True)
    f.text(600, 432, t("each switch connects +24 V to its input when the valve is there", "到位时，开关把 +24 V 接到对应输入"), 14, GREEN)
    f.text(550, 464, t("Choose a valve that closes when power or air is lost.", "请选用断电或断气时自动关闭的阀门。"), 15, RED, True)
    f.save("valve")


def safety():
    f = Fig(1100, 500)
    f.text(550, 32, t("The protection of people is wired, not programmed", "人身保护靠接线，不靠程序"), 17, INK, True)
    f.box(40, 80, 180, 80, t("Emergency stop", "急停按钮"), t("two contacts", "双触点"), "#fbe9e7", RED)
    f.box(40, 190, 180, 80, t("Cage door", "高压笼门"), t("two contacts", "双触点"), "#fbe9e7", RED)
    f.rect(400, 80, 200, 260, "#f6d64a", INK, 6)
    f.text(500, 112, t("Safety relay", "安全继电器"), 17, INK, True)
    f.text(500, 132, "Pilz PNOZ s4", 14)
    for i, s in enumerate(("S11  S12", "S21  S22")):
        f.rect(414, 150 + i * 44, 90, 32, PAPER, INK, 3)
        f.text(459, 171 + i * 44, s, 14)
    f.rect(414, 244, 90, 32, PAPER, INK, 3)
    f.text(459, 265, "S34", 14)
    for i, s in enumerate(("13 – 14", "23 – 24", "33 – 34")):
        f.rect(514, 150 + i * 44, 74, 32, PAPER, INK, 3)
        f.text(551, 171 + i * 44, s, 14)
    f.path("M220 108 L330 108 L330 166 L410 166", line=RED, width=2.6)
    f.path("M220 134 L300 134 L300 210 L410 210", line=RED, width=2.6)
    f.path("M130 160 L130 190", line=RED, width=2.6)
    f.text(236, 98, t("channel 1", "通道 1"), 13, RED, at="start")
    f.text(236, 152, t("channel 2", "通道 2"), 13, RED, at="start")
    f.box(230, 238, 130, 50, t("Reset button", "复位按钮"), size=14)
    f.line(360, 262, 410, 262, line=INK, width=2)
    f.box(730, 90, 200, 80, t("Contactor", "接触器"), t("mains of the HV rack", "高压机架市电"), GREY)
    f.box(730, 200, 200, 74, t("HV supplies", "高压电源"), t("interlock input", "联锁输入"), GREY)
    f.line(588, 166, 726, 130, line=RED, width=3, arrow=True)
    f.line(588, 210, 726, 236, line=RED, width=3, arrow=True)
    f.box(730, 320, 200, 74, "WAGO DI", t("Cage:Closed", "Cage:Closed"), "#f4e58a")
    f.path("M588 254 L650 254 L650 356 L726 356", line=GREEN, width=2.4, arrow=True)
    f.text(660, 300, t("only information", "仅供显示"), 14, GREEN, at="start")
    f.box(40, 380, 560, 80, t("Works without PC, network or program", "没有电脑、网络或程序也能工作"),
          t("A broken wire or a lost supply also switches the high voltage off.", "断线或失电同样会切断高压。"), PALE, BLUE)
    f.text(940, 140, t("cuts power", "切断电源"), 14, RED, at="start")
    f.text(940, 242, t("blocks output", "禁止输出"), 14, RED, at="start")
    f.save("safety")


def pump():
    f = Fig(1100, 470)
    f.text(550, 32, t("Pumping system and its signals", "抽气系统及其信号"), 17, INK, True)
    f.rect(60, 70, 260, 110, GREY, INK, 10)
    f.text(190, 130, t("Vacuum chamber", "真空室"), 16, INK, True)
    f.rect(140, 180, 100, 18, "#cfd6db", INK, 2)
    f.rect(130, 198, 120, 120, "#dfe6ea", INK, 6)
    for i in range(5):
        f.line(146, 216 + i * 16, 234, 210 + i * 16, line=SOFT, width=3)
    f.text(190, 340, t("turbo pump", "涡轮分子泵"), 15, INK, True)
    f.rect(130, 294, 120, 24, DARK, INK, 3)
    f.text(190, 311, "TC 110", 13, "#ffffff")
    f.path("M250 270 L390 270 L390 300", line=SOFT, width=10)
    f.box(320, 304, 150, 80, t("Backing pump", "前级泵"), t("1 to 1e-2 mbar", "1 至 1e-2 mbar"), GREY, size=15)
    f.rect(330, 218, 60, 34, "#dfe6ea", INK, 4)
    f.text(360, 240, "TPR", 13)
    f.line(360, 252, 360, 266, line=SOFT, width=4)
    f.text(400, 252, t("foreline gauge", "前级真空规"), 13, SOFT, at="start")
    f.rect(270, 40, 60, 34, "#dfe6ea", INK, 4)
    f.text(300, 62, "PKR", 13)
    f.text(340, 62, t("chamber gauge", "真空室真空规"), 13, SOFT, at="start")
    f.box(700, 90, 170, 60, "750-530", t("start / stop", "启动 / 停止"), "#f0a9a0", size=16)
    f.box(700, 170, 170, 60, "750-430", t("speed reached", "已达转速"), "#f4e58a", size=16)
    f.box(700, 250, 170, 60, "750-457", t("two gauges", "两只真空规"), "#a9d6b5", size=16)
    f.path("M700 120 L560 120 L560 402 L290 402 L290 306 L252 306", line=RED, width=2.2, arrow=True)
    f.path("M250 312 L278 312 L278 416 L590 416 L590 200 L696 200", line=GREEN, width=2.2, arrow=True)
    f.path("M390 226 L520 226 L520 280 L696 280", line=BLUE, width=2.2, arrow=True)
    f.path("M330 48 L520 48 L520 226", line=BLUE, width=2.2)
    f.box(700, 340, 340, 90, t("Order", "顺序"), t("1 backing pump  2 wait for foreline < 0.5 mbar\n3 cooling on  4 turbo pump",
                                              "1 前级泵  2 等前级压强 < 0.5 mbar\n3 开冷却  4 涡轮泵"), PALE, BLUE)
    f.save("pump")


def generator():
    f = Fig(1100, 440)
    f.text(550, 32, t("Function generator, amplifier and RFQ", "函数发生器、放大器与 RFQ"), 17, INK, True)
    f.rect(50, 90, 310, 170, "#e3e8eb", INK, 8)
    f.rect(70, 108, 170, 92, "#17303f", INK, 4)
    f.text(155, 140, "650.000 kHz", 18, "#8fe3ff", True, mono=True)
    f.path("M84 176 q10 -26 20 0 t20 0 t20 0 t20 0 t20 0 t20 0 t20 0", line="#f2c063", width=2)
    f.circle(300, 138, 24, PAPER, INK)
    for i in range(3):
        f.rect(258 + i * 30, 176, 22, 16, PAPER, INK, 2)
    f.circle(270, 232, 11, "#d9b44a", INK)
    f.text(240, 238, "OUT 1", 13, SOFT, at="end")
    f.rj45(80, 216)
    f.text(116, 236, "LAN", 13, SOFT, at="start")
    f.line(95, 242, 95, 330, line=BLUE, width=3)
    f.box(50, 330, 200, 60, t("Switch", "交换机"), "SOUR1:FREQ 650000", PALE, BLUE, 15)
    f.line(281, 232, 440, 232, 440, 175, 486, 175, line=INK, width=3, arrow=True)
    f.text(380, 222, "BNC", 13, SOFT)
    f.box(490, 130, 170, 90, t("RF amplifier", "射频放大器"), t("tuned circuit", "谐振电路"), GREY)
    f.line(660, 160, 760, 160, line=RED, width=4)
    f.line(660, 195, 740, 195, 740, 290, 760, 290, line=BLUE, width=4)
    f.rect(740, 100, 300, 250, "none", LINE, 10)
    f.rect(770, 145, 240, 30, "#f0a9a0", INK, 14)
    f.rect(770, 275, 240, 30, "#a8c8e8", INK, 14)
    f.line(750, 225, 1030, 225, line=BLUE, width=2, dash="7 5")
    f.text(890, 130, t("rod pair 1", "杆对 1"), 14)
    f.text(890, 326, t("rod pair 2, opposite phase", "杆对 2，相位相反"), 14)
    f.text(890, 246, t("ions", "离子"), 14, BLUE)
    f.text(600, 400, t("EPICS sets the generator. The voltage on the rods is higher: measure it, do not assume it.",
                       "EPICS 设定的是信号发生器。杆上的电压更高：请实测，不要假定。"), 15, INK, True)
    f.save("generator")


def arduino():
    f = Fig(1100, 460)
    f.text(550, 32, t("A home-made thermometer for EPICS", "为 EPICS 自制的温度计"), 17, INK, True)
    f.rect(80, 90, 380, 240, "#1c7c8c", INK, 12)
    f.rect(60, 130, 54, 50, "#cfd6db", INK, 3)
    f.text(87, 160, "USB-C", 12)
    f.rect(240, 170, 96, 76, "#20272c", INK, 3)
    f.text(288, 214, "UNO R4\nWiFi", 13, "#ffffff")
    f.text(170, 116, "ARDUINO", 17, "#ffffff", True)
    f.rect(360, 180, 74, 54, "#aeb8bf", INK, 3)
    f.text(397, 212, "Wi-Fi", 13)
    pins = ["5V", "GND", "A0"]
    f.rect(180, 296, 220, 24, "#20272c", INK, 2)
    for i, p in enumerate(pins):
        f.rect(204 + i * 70, 302, 12, 12, "#d9b44a", INK, 1, 1)
        f.text(210 + i * 70, 290, p, 14, "#ffffff", True)
    f.path("M640 200 a40 40 0 0 1 80 0 l0 50 l-80 0 Z", line=INK, width=2, fill="#2b3338")
    f.text(680, 232, "TMP36", 14, "#ffffff", True)
    for i, (c, x) in enumerate(((RED, 652), (BLUE, 680), (INK, 708))):
        f.line(x, 250, x, 300, line="#aeb8bf", width=4)
    f.path("M210 316 L210 400 L652 400 L652 300", line=RED, width=3)
    f.path("M350 316 L350 380 L680 380 L680 300", line=BLUE, width=3)
    f.path("M280 316 L280 420 L708 420 L708 300", line=INK, width=3)
    f.text(735, 310, t("flat side towards you", "平面朝向您"), 13, SOFT, at="start")
    f.text(735, 285, t("left: 5 V,  middle: signal,  right: GND", "左：5 V，中：信号，右：GND"), 14, INK, at="start")
    f.box(770, 90, 280, 110, t("It answers two questions", "它回答两个问题"), "*IDN?  >  ARDUINO,TEMP,1,1.0\nTEMP?  >  23.4", PALE, BLUE, 16)
    f.path("M434 200 C 560 110, 640 110, 766 140", line=BLUE, width=2.4, dash="6 5")
    f.text(590, 110, t("Wi-Fi, port 5025", "Wi-Fi，端口 5025"), 14, BLUE)
    f.save("arduino")


def pv():
    f = Fig(1100, 420)
    f.text(550, 32, t("The central idea of EPICS: every value has a name", "EPICS 的核心思想：每个数值都有一个名字"), 17, INK, True)
    f.rect(300, 70, 500, 250, PALE, BLUE, 10)
    f.text(550, 100, t("IOC: a small program that never stops", "IOC：一个持续运行的小程序"), 16, BLUE, True)
    f.rect(330, 120, 440, 180, PAPER, INK, 6)
    f.text(550, 146, "record(ai, \"LAB:HV:Mirror1:VMon\")", 16, INK, True, mono=True)
    for i, (a, b) in enumerate((("VAL", "1000.2"), ("EGU", "V"), ("SEVR", "NO_ALARM"), ("TIME", "03:42:10.482"))):
        f.text(400, 180 + i * 28, a, 15, SOFT, at="start", mono=True)
        f.text(500, 180 + i * 28, b, 15, INK, True, "start", mono=True)
        f.text(650, 180 + i * 28, (t("value", "数值"), t("unit", "单位"), t("alarm state", "报警状态"), t("when measured", "测量时刻"))[i], 14, SOFT, at="start")
    f.box(40, 150, 180, 90, t("Hardware", "硬件"), t("WAGO, supply ...", "WAGO、电源……"), GREY)
    f.line(220, 195, 326, 195, line=SOFT, width=2.6, arrow=True)
    f.text(272, 184, "Modbus", 14, SOFT)
    for i, s in enumerate((t("screen", "界面"), t("logger", "记录"), t("other IOC", "其他 IOC"), "caget")):
        f.box(890, 70 + i * 66, 170, 50, s, size=15)
        f.line(800, 195, 886, 95 + i * 66, line=BLUE, width=2, arrow=True)
    f.text(550, 360, t("Nobody needs to know where the value lives. Any program asks for the name, and the right IOC answers.",
                       "无需知道数值在哪里。任何程序只要询问名字，对应的 IOC 就会回答。"), 15)
    f.save("pv")


def modbus():
    f = Fig(1100, 420)
    f.text(550, 32, t("One Modbus TCP question and its answer", "一次 Modbus TCP 提问与回答"), 17, INK, True)

    def frame(y, title, cells):
        f.text(40, y - 12, title, 15, BLUE, True, "start")
        x = 40
        for value, what, w, c in cells:
            f.rect(x, y, w, 46, c, INK, 2)
            f.text(x + w / 2, y + 30, value, 17, INK, True, mono=True)
            f.text(x + w / 2, y + 66, what, 13, SOFT)
            x += w + 6
    head = [("00 01", t("number", "编号"), 110, GREY), ("00 00", "Modbus", 110, GREY)]
    frame(90, t("PC to WAGO:  read 2 analog inputs, starting with ai 0", "电脑到 WAGO：从 ai 0 起读 2 路模拟输入"),
          head + [("00 06", t("6 bytes follow", "后续 6 字节"), 130, GREY), ("00", t("unit", "单元"), 70, GREY), ("04", t("read inputs", "读输入"), 100, PALE),
                  ("00 00", t("first channel", "起始通道"), 120, PALE), ("00 02", t("how many", "数量"), 120, PALE)])
    frame(220, t("WAGO to PC", "WAGO 到电脑"),
          head + [("00 07", t("7 bytes follow", "后续 7 字节"), 130, GREY), ("00", t("unit", "单元"), 70, GREY), ("04", t("read inputs", "读输入"), 100, PALE),
                  ("04", t("4 data bytes", "4 字节数据"), 110, PALE), ("40 00", "ai 0", 120, "#a9d6b5"), ("21 48", "ai 1", 120, "#a9d6b5")])
    f.text(40, 336, t("40 00 (hexadecimal) = 16384 counts.   16384 / 32767 x 10 V = 5.00 V.", "40 00（十六进制）= 16384 计数。 16384 / 32767 × 10 V = 5.00 V。"), 17, INK, True, "start")
    f.text(40, 366, t("With range: 5000 in mylab.yaml the same count means 2500 V.", "若 mylab.yaml 中 range 为 5000，同样的计数表示 2500 V。"), 16, INK, at="start")
    f.save("modbus")


def states():
    f = Fig(1100, 500)
    f.text(550, 32, t("The life of one output", "一个输出的各种状态"), 17, INK, True)
    pos = {"Offline": (60, 200), "Off": (330, 200), "Ramping": (600, 90), "On": (870, 200), "Tripped": (600, 340)}
    look = {"Offline": ("#f0e2f4", "#8e24aa"), "Off": (GREY, INK), "Ramping": (PALE, BLUE), "On": (BLUE, INK), "Tripped": ("#fbe9e7", RED)}
    say = {"Offline": t("no contact to\nthe hardware", "与硬件\n无联系"), "Off": t("output 0", "输出为 0"), "Ramping": t("moving", "正在变化"),
           "On": t("at set value", "已到设定值"), "Tripped": t("0 at once,\nstays off", "立即归零，\n保持关闭")}
    for k, (x, y) in pos.items():
        f.box(x, y, 170, 90, k, say[k], *look[k], color="#ffffff" if k == "On" else INK)
    f.line(230, 235, 326, 235, line=SOFT, arrow=True)
    f.text(278, 222, t("found: off", "发现为关"), 13, SOFT)
    f.path("M145 200 C 200 20, 900 20, 960 196", line=SOFT, arrow=True)
    f.text(410, 118, t("found: already on. Nothing is changed.", "发现已开：不做任何改变"), 14, SOFT)
    f.line(470, 200, 596, 150, line=BLUE, arrow=True)
    f.text(500, 168, t("On", "点 On"), 14, BLUE, at="end")
    f.line(770, 150, 900, 196, line=BLUE, arrow=True)
    f.line(870, 262, 504, 262, line=BLUE, arrow=True)
    f.text(590, 252, t("Off: ramps down", "点 Off：缓降"), 14, BLUE)
    f.path("M940 290 L940 385 L774 385", line=RED, width=2.6, arrow=True)
    f.line(685, 180, 685, 336, line=RED, width=2.6, arrow=True)
    f.text(950, 370, t("interlock lost\nor STOP", "联锁失效\n或 STOP"), 14, RED, at="start")
    f.path("M600 400 L415 400 L415 294", line=INK, arrow=True)
    f.text(420, 424, t("interlock good again, and a person clicks On or Off", "联锁恢复，且由人点 On 或 Off"), 14, INK)
    f.text(550, 474, t("From every state: contact lost leads to Offline. When contact returns, the program follows the hardware.",
                       "任何状态下失去联系都会变为 Offline；恢复联系后，程序以硬件的实际状态为准。"), 14, SOFT)
    f.save("states")


def rack():
    f = Fig(1100, 620)
    f.text(550, 32, t("A sensible cabinet layout", "合理的机柜布局"), 17, INK, True)
    f.rect(330, 60, 330, 520, "#f7f9fa", INK, 4, 3)
    items = [(76, 44, t("Network switch", "网络交换机"), PALE), (126, 54, t("Control PC", "控制电脑"), PALE), (186, 70, t("Function generator, counter", "函数发生器、计数器"), GREY),
             (262, 84, t("WAGO, 24 V supply, fuses, terminals", "WAGO、24 V 电源、保险丝、端子"), "#a9d6b5"), (352, 40, t("free space, metal plate", "空位、金属隔板"), PAPER),
             (398, 70, t("High-voltage supplies", "高压电源"), "#fbe9e7"), (474, 46, t("Safety relay, contactor", "安全继电器、接触器"), "#f6d64a"), (526, 40, t("Mains distribution, UPS", "市电分配、UPS"), GREY)]
    for y, h, s, c in items:
        f.rect(344, y, 302, h, c, INK, 3)
        f.text(495, y + h / 2 + 6, s, 15, INK, True)
    f.text(310, 170, t("signals above", "信号在上部"), 15, BLUE, True, "end")
    f.text(310, 440, t("high voltage below", "高压在下部"), 15, RED, True, "end")
    f.line(690, 90, 690, 340, line=BLUE, width=5)
    f.text(706, 180, t("signal and network cables\non one side", "信号线和网线\n走一侧"), 15, BLUE, at="start")
    f.line(690, 400, 690, 520, line=RED, width=6)
    f.text(706, 450, t("high-voltage cables\non the other side,\n10 cm apart or more", "高压电缆走另一侧，\n相距 10 cm 以上"), 15, RED, at="start")
    f.line(495, 580, 495, 600, 60, 600, line=GREEN, width=4)
    f.line(130, 600, 130, 540, line=GREEN, width=4)
    f.box(50, 450, 160, 90, t("Vacuum\nchamber", "真空室"), fill=GREY)
    f.text(142, 588, t("one earth point", "同一接地点，粗短编织带"), 14, GREEN, True, "start")
    f.save("rack")


def watch():
    """What the watcher and the logger do, with or without a screen."""
    f = Fig(1100, 400)
    f.text(550, 32, t("The watcher works even when no screen is open", "不开界面，监视程序也在工作"), 19, INK, True)
    f.box(40, 130, 210, 120, t("EPICS servers", "EPICS 服务器"), t("all channels,\nonce a second", "全部通道，\n每秒一次"), fill=PALE, line=BLUE)
    f.box(360, 70, 210, 100, t("Watcher", "监视程序"), t("finds changes\nand lasting alarms", "发现状态变化\n和持续的报警"), fill=PALE, line=BLUE)
    f.box(360, 230, 210, 100, t("Logger", "数据记录"), t("measured values", "测量值"), fill=PALE, line=BLUE)
    f.line(250, 170, 300, 170, 300, 120, 356, 120, line=BLUE, arrow=True)
    f.line(250, 210, 300, 210, 300, 280, 356, 280, line=BLUE, arrow=True)
    f.box(690, 60, 180, 64, t("Logbook", "日志"), fill=GREY)
    f.box(690, 150, 180, 64, t("Alert", "通知"), t("after 10 s", "持续 10 秒后"), fill="#fbe9e7", line=RED)
    f.box(690, 248, 180, 64, t("Database", "数据库"), fill=GREY)
    f.line(570, 100, 686, 92, line=INK, arrow=True)
    f.line(570, 140, 686, 180, line=RED, arrow=True)
    f.line(570, 280, 686, 280, line=INK, arrow=True)
    f.box(940, 150, 130, 64, t("Phone,\ne-mail", "手机、\n邮件"), fill=PAPER, line=RED)
    f.line(870, 182, 936, 182, line=RED, arrow=True)
    f.line(780, 60, 780, 48, 1005, 48, line=SOFT, dash="5 4")
    f.text(1012, 53, t("your notes", "您的笔记"), 14, SOFT, at="start")
    f.text(780, 350, t("older than 60 days: only the extremes of each minute", "60 天以前：只保留每分钟的极值"), 14, SOFT)
    f.save("watch")


def turbo():
    """Turbo pump drive on RS-485 through a serial server."""
    f = Fig(1100, 420)
    f.text(550, 32, t("Turbo pump on the network", "涡轮泵接入网络"), 19, INK, True)
    f.box(40, 120, 200, 130, t("Pump drive", "泵驱动单元"), t("e.g. TC 110\naddress 1", "例如 TC 110\n地址 1"), fill=GREY)
    f.box(450, 110, 200, 150, t("Serial server", "串口服务器"), t("set to RS-485,\n2 wires", "设为 RS-485，\n两线制"), fill="#dff0e4", line=GREEN)
    f.box(860, 120, 200, 130, t("Switch and PC", "交换机与电脑"), "192.168.50.23:4001", fill=PALE, line=BLUE)
    f.line(240, 160, 450, 160, line=BLUE, width=3)
    f.line(240, 205, 450, 205, line=AMBER, width=3)
    f.text(345, 150, "D+", 15, BLUE, True)
    f.text(345, 226, "D\u2212", 15, AMBER, True)
    f.line(650, 185, 860, 185, line=GREEN, width=3)
    f.text(755, 175, t("network cable", "网线"), 14, GREEN)
    f.rect(120, 300, 860, 92, GREY, LINE)
    f.text(550, 326, t("Question: speed of address 1. The last three digits are the checksum.", "提问：地址 1 的转速。最后三位是校验和。"), 14, SOFT)
    f.text(340, 364, "001 00 309 02 =? 107", 18, INK, True, mono=True)
    f.text(760, 364, "001 10 309 06 001500 026", 18, INK, True, mono=True)
    f.save("turbo")


FIGURES = [system, network, wago, power, gauge, serial, supply, valve, safety, pump, generator, arduino, pv, modbus, states, rack, watch, turbo]

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for LANG in ("en", "zh"):
        for figure in FIGURES:
            figure()
    print(f"{2 * len(FIGURES)} figures in {OUT}")
