"""Draws the schematic pictures of the basics book:  python3 books/drawings.py

Original drawings, not to scale. They use the small Fig class of manual/figures.py.
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "manual"))
import figures as base                                                              # noqa: E402
from figures import AMBER, BLUE, DARK, GREEN, GREY, INK, LINE, PALE, PAPER, RED, SOFT, Fig, t   # noqa: E402

base.OUT = HERE / "figures"


def labmap():
    f = Fig(1200, 520)
    f.text(20, 34, t("The way of an ion, from production to detector", "离子之路：从产生到探测"), 21, INK, True, "start")
    parts = [(t("Gas cell", "气体靶室"), t("nuclei are made\nand stopped", "产生并停止\n原子核"), "~10² mbar", "~0", AMBER),
             (t("Extraction", "引出"), t("RF guide, then\naccelerated", "射频导引，\n然后加速"), "10⁻⁴…10⁻⁶", "30 keV", RED),
             (t("Dipole magnet", "二极磁铁"), t("chooses one\nmass number A", "选择一个\n质量数 A"), "10⁻⁶…10⁻⁷", "30 keV", BLUE),
             (t("RFQ cooler", "RFQ 冷却器"), t("cools and makes\nshort bunches", "冷却并形成\n短束团"), "~10⁻² He", "~10 eV", GREEN),
             ("MR-TOF", t("separates by\ntime of flight", "按飞行时间\n分离"), "10⁻⁷…10⁻⁸", "~1–2 keV", BLUE),
             (t("Penning traps", "彭宁阱"), t("measures the\nfrequency", "测量频率"), "10⁻⁷…10⁻⁸", "~eV", BLUE),
             (t("Detector", "探测器"), t("MCP: one ion,\none pulse", "MCP：一个离子\n一个脉冲"), "10⁻⁷…10⁻⁸", "~keV", INK)]
    for i, (a, b, p, e, c) in enumerate(parts):
        x = 20 + i * 168
        f.rect(x, 70, 150, 150, PALE if c != AMBER else "#fdf1dd", c, 8, 2.2)
        f.text(x + 75, 104, a, 18, c, True)
        f.text(x + 75, 136, b, 15, SOFT)
        if i < 6:
            f.line(x + 151, 180, x + 166, 180, line=RED, width=3, arrow=False)
        f.text(x + 75, 290, p, 16, INK, True)
        f.text(x + 75, 370, e, 16, INK, True)
        f.text(x + 75, 450, [t("ms", "毫秒"), "µs", "µs", t("1–100 ms", "1–100 毫秒"), t("~10 ms", "~10 毫秒"), t("0.1–1 s", "0.1–1 秒"), "ns"][i], 16, INK, True)
    for y, s in ((262, t("pressure, mbar (typical order)", "压强，mbar（典型量级）")), (342, t("energy of the ion", "离子能量")), (422, t("time spent there", "停留时间"))):
        f.text(20, y, s, 14, SOFT, at="start")
        f.line(20, y + 8, 1180, y + 8, line=LINE, width=1)
    f.text(20, 500, t("EPICS watches and sets everything on this line. The numbers differ from lab to lab: look yours up.", "EPICS 监视并设置这条线上的一切。各实验室数值不同，请以您的装置为准。"), 15, SOFT, at="start")
    f.save("labmap")


def ionguide():
    f = Fig(1100, 440)
    f.rect(80, 130, 230, 180, "#fdf1dd", INK, 8, 4)
    f.text(80, 118, t("gas cell", "气体靶室"), 16, INK, True, "start")
    f.line(20, 260, 150, 200, line=RED, width=4, arrow=True)
    f.text(20, 292, t("beam", "束流"), 15, RED, at="start")
    f.rect(150, 170, 10, 70, DARK, INK, 1)
    f.text(155, 262, t("target", "靶"), 14, SOFT)
    f.line(195, 60, 195, 128, line=GREEN, width=3, arrow=True)
    f.text(205, 76, t("clean helium in", "通入纯净氦气"), 15, GREEN, at="start")
    for x, y in ((190, 180), (215, 235), (240, 205), (262, 222), (285, 219)):
        f.circle(x, y, 5, BLUE, BLUE)
    f.rect(304, 208, 14, 24, PAPER, PAPER, 0, 0)
    f.text(318, 340, t("hole, about 1 mm", "小孔，约 1 mm"), 14, SOFT)
    f.line(311, 322, 311, 238, line=SOFT, arrow=True)
    for y in (180, 248):
        f.rect(345, y, 210, 14, BLUE, INK, 3)
    f.text(450, 166, t("six rods with RF (SPIG)", "六根射频杆（SPIG）"), 15, BLUE)
    f.line(290, 220, 1050, 220, line=RED, width=2.4, arrow=True, dash="9 5")
    for x, v in ((610, t("extraction\nelectrode", "引出电极")), (760, t("acceleration", "加速"))):
        f.path(f"M{x} 130 L{x + 16} 130 L{x + 34} 206 L{x} 206Z", INK, 1.5, DARK)
        f.path(f"M{x} 310 L{x + 16} 310 L{x + 34} 234 L{x} 234Z", INK, 1.5, DARK)
        f.text(x + 14, 340, v, 15, SOFT)
    f.text(960, 200, t("30 keV beam", "30 keV 离子束"), 16, RED, True)
    for x, s in ((450, t("helium is pumped away here", "氦气在此被抽走")),):
        for k in (-60, 0, 60):
            f.line(x + k, 270, x + k, 372, line=GREEN, arrow=True)
        f.text(x, 398, s, 15, GREEN)
    f.save("ionguide")


def pumping():
    f = Fig(1100, 400)
    for i, (p, s, c) in enumerate((("100 mbar", t("gas cell", "气体靶室"), "#9cc3df"), ("10⁻² mbar", t("stage 1", "第一级"), "#c3dcee"), ("10⁻⁴ mbar", t("stage 2", "第二级"), "#dfecf6"), ("10⁻⁶ mbar", t("beam line", "束流线"), "#f6fafd"))):
        x = 40 + i * 260
        f.rect(x, 80, 240, 150, c, INK, 3, 3)
        f.text(x + 120, 118, p, 22, INK, True)
        f.text(x + 120, 208, s, 16, SOFT)
        if i:
            f.rect(x - 24, 144, 28, 22, "#ffffff", PAPER, 0, 0)
            f.text(x - 10, 66, t("small hole", "小孔"), 14, SOFT)
            f.circle(x + 120, 300, 34, PALE, BLUE, 2.4)
            f.line(x + 120, 230, x + 120, 264, line=BLUE, width=5)
            f.text(x + 120, 306, t("pump", "泵"), 16, BLUE, True)
    f.line(60, 155, 1050, 155, line=RED, width=3, arrow=True)
    f.text(300, 372, t("Each hole lets the ions pass but only a little gas. Each pump removes that gas before the next hole.",
                       "每个小孔让离子通过，只漏过少量气体；每台泵在下一个小孔之前把这些气体抽走。"), 15, SOFT, at="start")
    f.save("pumping")


def ranges():
    f = Fig(1100, 560)
    X = lambda e: 300 + (e + 11) * 54
    f.text(20, 34, t("Which pump and which gauge works at which pressure (typical)", "各种泵与真空规的工作范围（典型值）"), 20, INK, True, "start")
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    for e in range(-11, 4):
        f.line(X(e), 60, X(e), 500, line=LINE, width=1)
        if e % 2:
            f.text(X(e), 526, "10" + str(e).translate(sup), 15, SOFT)
    f.text(1040, 552, "mbar", 15, SOFT)
    rows = [(t("Scroll or diaphragm pump", "涡旋泵、隔膜泵"), -2, 3, BLUE), (t("Turbo pump (needs a backing pump)", "涡轮分子泵（需前级泵）"), -10, -2, BLUE), (t("Ion pump", "离子泵"), -11, -5, BLUE), (t("Getter (NEG) pump", "吸气剂（NEG）泵"), -11, -4, BLUE),
            (t("Diaphragm (capacitance) gauge", "电容薄膜规"), -4, 3, GREEN), (t("Pirani gauge", "皮拉尼规"), -4, 3, GREEN), (t("Cold cathode gauge", "冷阴极规"), -9, -2, GREEN), (t("Hot cathode (ion) gauge", "热阴极（电离）规"), -11, -2, GREEN), (t("Full range: Pirani + cold cathode", "全量程：皮拉尼 + 冷阴极"), -9, 3, GREEN)]
    for i, (s, a, b, c) in enumerate(rows):
        y = 74 + i * 46 + (12 if c == GREEN else 0)
        f.text(286, y + 19, s, 14.5, INK, at="end")
        f.rect(X(a), y, X(b) - X(a), 26, c, c, 13)
    f.save("ranges")


def platform():
    f = Fig(1100, 470)
    f.rect(330, 60, 480, 250, "#fbe9e9", RED, 10, 3, "10 6")
    f.text(570, 90, t("platform at +30 000 V", "平台：+30 000 V"), 19, RED, True)
    f.box(370, 120, 170, 70, t("Supply", "电源"), "0 … 500 V", PAPER)
    f.box(600, 120, 170, 70, t("Electrode", "电极"), t("30 000 + 0…500 V", "30 000 + 0…500 V"), PAPER)
    f.line(540, 155, 596, 155, line=RED, width=3, arrow=True)
    f.box(370, 215, 170, 70, "WAGO", t("measures and sets", "测量与设定"), PAPER)
    f.box(600, 215, 170, 70, t("Fibre converter", "光纤转换器"), "", PAPER)
    f.line(540, 250, 596, 250, line=BLUE, width=3)
    for x in (380, 740):
        f.path(f"M{x} 310 l0 14 l-14 10 l28 12 l-28 12 l28 12 l-14 10 l0 16", INK, 3)
    f.text(570, 360, t("insulators", "绝缘子"), 15, SOFT)
    f.line(330, 398, 810, 398, line=INK, width=5)
    f.text(570, 428, t("ground: people, computer, building", "地电位：人员、电脑、建筑"), 16, INK, True)
    f.box(30, 120, 200, 80, t("30 kV supply", "30 kV 电源"), t("lifts the whole platform", "抬高整个平台"), PALE, RED)
    f.line(230, 160, 328, 160, line=RED, width=4, arrow=True)
    f.box(30, 250, 200, 80, t("Isolation transformer", "隔离变压器"), t("230 V for the platform", "为平台供 230 V"), PALE, BLUE)
    f.line(230, 285, 328, 285, line=BLUE, width=4, arrow=True)
    f.box(890, 215, 180, 80, t("Control PC", "控制电脑"), "EPICS", PALE, BLUE)
    f.line(770, 250, 888, 250, line=GREEN, width=5)
    f.text(980, 330, t("glass fibre:\nlight, no copper", "光纤：\n只有光，没有铜线"), 15, GREEN)
    f.save("platform")


def rfqdraw():
    f = Fig(1100, 520)
    f.text(20, 32, t("Side view", "侧视"), 17, INK, True, "start")
    for i in range(11):
        for y in (90, 180):
            f.rect(110 + i * 46, y, 42, 24, BLUE if i < 9 else AMBER, INK, 2)
    f.line(20, 148, 640, 148, line=RED, width=2.5, arrow=True, dash="8 5")
    f.text(60, 134, t("ions in", "离子进入"), 14, RED)
    f.circle(546, 148, 9, RED, RED)
    f.text(330, 76, t("helium, about 10⁻² mbar; rods cut into segments", "氦气，约 10⁻² mbar；杆被分成小段"), 15, SOFT)
    f.text(20, 268, t("DC potential on the axis", "轴线上的直流电位"), 17, INK, True, "start")
    f.path("M110 300 L500 380 L520 430 L560 430 L580 310 L620 310", BLUE, 3)
    f.path("M580 310 L590 442 L620 460", GREEN, 3, dash="7 5")
    f.circle(540, 422, 8, RED, RED)
    f.text(360, 452, t("trap: ions collect here", "势阱：离子在此聚集"), 15, RED)
    f.text(632, 316, t("closed", "关闭"), 15, BLUE, at="start")
    f.text(632, 464, t("open: the bunch leaves", "打开：束团射出"), 15, GREEN, at="start")
    f.text(200, 352, t("slope pulls ions forward", "斜坡推动离子向前"), 15, SOFT)
    f.text(910, 32, t("View along the axis", "沿轴线看"), 17, INK, True)
    for x, y, s, c in ((910, 80, "+", RED), (910, 240, "+", RED), (830, 160, "−", BLUE), (990, 160, "−", BLUE)):
        f.circle(x, y, 38, PALE if c == BLUE else "#fbe9e9", c, 2.5)
        f.text(x, y + 9, s, 28, c, True)
    f.circle(910, 160, 8, INK, INK)
    f.text(910, 312, t("+ and − change places\nabout a million times per second", "+ 与 − 每秒交换\n约一百万次"), 15, SOFT)
    f.save("rfq_drawing")


def penningdraw():
    f = Fig(1100, 460)
    f.text(20, 32, t("Cut through a cylindrical trap", "圆筒形彭宁阱剖面"), 17, INK, True, "start")
    names = [(t("end cap", "端盖"), 110, RED), (t("correction", "修正"), 52, AMBER), (t("ring", "环"), 80, BLUE), (t("correction", "修正"), 52, AMBER), (t("end cap", "端盖"), 110, RED)]
    x = 60
    for n, w, c in names:
        for y in (90, 210):
            f.rect(x, y, w, 26, c, INK, 2)
        f.text(x + w / 2, 80 if c != AMBER else 262, n, 14, c, True)
        x += w + 6
    f.line(20, 163, 540, 163, line=SOFT, dash="6 5")
    f.circle(270, 163, 9, RED, RED)
    for y in (130, 196):
        f.line(470, y, 560, y, line=GREEN, width=3, arrow=True)
    f.text(580, 170, "B = 7 T", 17, GREEN, True)
    f.text(20, 312, t("Potential on the axis", "轴线电位"), 17, INK, True, "start")
    f.path("M60 330 L150 330 C210 330 230 420 270 420 C310 420 330 330 390 330 L480 330", BLUE, 3)
    f.circle(270, 412, 8, RED, RED)
    f.text(270, 446, t("voltage stops the ion along the axis", "电压沿轴线约束离子"), 15, SOFT)
    f.text(840, 32, t("Ring cut into parts, seen along B", "沿 B 方向看：分瓣的环电极"), 17, INK, True)
    import math
    for k in range(4):
        a0, a1 = math.radians(90 * k + 4), math.radians(90 * k + 86)
        p = lambda r, a: f"{840 + r * math.cos(a):.1f} {190 + r * math.sin(a):.1f}"
        f.path(f"M{p(110, a0)} A110 110 0 0 1 {p(110, a1)} L{p(84, a1)} A84 84 0 0 0 {p(84, a0)}Z", INK, 1.5, BLUE if k % 2 else "#8fb9d6")
    f.circle(840, 190, 42, "none", RED, 2)
    f.circle(882, 190, 14, "none", BLUE, 2)
    f.text(840, 338, t("RF on the parts drives the motion:\ntwo opposite halves = dipole, quarters = quadrupole",
                       "在各瓣上加射频以驱动运动：\n两半反相为偶极，四分之一交替为四极"), 15, SOFT)
    f.text(840, 408, t("the magnetic field stops the ion sideways", "磁场在径向约束离子"), 15, GREEN)
    f.save("penning_drawing")


def mrtofdraw():
    f = Fig(1100, 450)
    f.text(20, 32, t("Two mirrors and a tube", "两个反射镜与一个漂移管"), 17, INK, True, "start")
    for side in (0, 1):
        for i in range(6):
            x = 60 + i * 38 if side == 0 else 1010 - i * 38
            for y in (80, 190):
                f.rect(x, y, 32, 24, RED if i < 3 else (AMBER if i < 5 else BLUE), INK, 2)
    f.rect(330, 80, 440, 24, "#8fb9d6", INK, 2)
    f.rect(330, 190, 440, 24, "#8fb9d6", INK, 2)
    f.text(550, 72, t("drift tube, also used as the in-trap lift", "漂移管，兼作阱内升降电极"), 15, SOFT)
    f.path("M130 132 L960 132 C990 132 990 162 960 162 L130 162 C100 162 100 132 130 132", RED, 2.5)
    f.circle(560, 132, 7, RED, RED)
    f.text(550, 152, t("hundreds of turns", "数百圈"), 14, RED)
    f.text(20, 262, t("Potential on the axis", "轴线电位"), 17, INK, True, "start")
    f.path("M60 290 L110 290 C190 300 220 420 262 420 C290 420 296 385 330 385 L770 385 C804 385 810 420 838 420 C880 420 910 300 990 290 L1040 290", BLUE, 3)
    f.line(120, 318, 980, 318, line=RED, dash="7 5")
    f.text(550, 310, t("energy of the ion", "离子能量"), 14, RED)
    f.text(550, 434, t("fast ions go deeper into the mirror and take the longer way: all arrive together", "较快的离子进入反射镜更深、路程更长：最后同时到达"), 15, SOFT)
    f.save("mrtof_drawing")


def mcpdraw():
    f = Fig(1100, 430)
    f.line(170, 30, 170, 92, line=RED, width=3, arrow=True)
    f.text(184, 56, t("one ion", "一个离子"), 15, RED, at="start")
    for y, sl in ((100, 12), (160, -12)):
        f.rect(60, y, 380, 44, "#8a969f", INK, 2)
        for x in range(76, 430, 16):
            f.line(x - sl / 2, y, x + sl / 2, y + 44, line="#ffffff", width=5)
    f.path("M168 122 L160 160 L190 204 L140 262 L230 262 L190 204Z", AMBER, 1, "#f7d9a3")
    f.text(456, 128, t("plate 1", "第一片"), 15, SOFT, at="start")
    f.text(456, 188, t("plate 2, holes tilted the other way", "第二片，孔反向倾斜"), 15, SOFT, at="start")
    f.text(250, 236, t("about 10⁷ electrons", "约 10⁷ 个电子"), 15, AMBER, at="start")
    f.rect(60, 266, 380, 12, "#c98b3a", INK, 2)
    f.text(456, 278, t("anode or delay line", "阳极或延迟线"), 15, SOFT, at="start")
    for y, s in ((104, "−2000 V"), (210, "−100 V"), (278, "0 V")):
        f.text(50, y, s, 14, BLUE, at="end")
    f.text(60, 330, t("Example voltages for positive ions. Only below 10⁻⁶ mbar.", "正离子的示例电压。仅在低于 10⁻⁶ mbar 时加压。"), 15, RED, at="start")
    f.text(890, 40, t("Delay line: where did it hit?", "延迟线：击中何处？"), 17, INK, True)
    f.path("M760 80 " + " ".join(f"L{1010 if k % 2 == 0 else 760} {80 + k * 20} L{1010 if k % 2 == 0 else 760} {100 + k * 20}" for k in range(8)), BLUE, 2)
    f.circle(900, 160, 9, RED, RED)
    f.text(748, 84, "t₁", 18, INK, True, "end")
    f.text(748, 246, "t₂", 18, INK, True, "end")
    f.text(890, 296, "x = k · (t₁ − t₂)", 19, INK, True)
    f.text(890, 326, t("t₁ + t₂ is always the same:\nuse it to throw away wrong events", "t₁ + t₂ 总是不变：\n可用来剔除错误事件"), 15, SOFT)
    f.save("mcp_drawing")


def cup():
    f = Fig(1100, 330)
    f.line(40, 150, 396, 150, line=RED, width=4, arrow=True)
    f.text(130, 134, t("ion beam", "离子束"), 16, RED)
    f.rect(250, 70, 16, 56, DARK, INK, 1)
    f.rect(250, 174, 16, 56, DARK, INK, 1)
    f.text(258, 56, t("aperture", "光阑"), 15, SOFT)
    f.rect(312, 70, 16, 56, BLUE, INK, 1)
    f.rect(312, 174, 16, 56, BLUE, INK, 1)
    f.text(330, 262, t("ring at −100 V\nsends electrons back", "−100 V 环\n把电子推回"), 15, BLUE)
    f.path("M370 90 L560 90 L560 210 L370 210 L370 194 L542 194 L542 106 L370 106Z", INK, 2, "#8a969f")
    f.text(462, 76, t("metal cup", "金属杯"), 15, SOFT)
    f.path("M540 150 C470 140 450 120 410 124", AMBER, 2.4, arrow=True)
    f.text(462, 178, "e⁻", 17, AMBER, True)
    f.line(560, 150, 690, 150, line=INK, width=3)
    f.box(692, 110, 190, 80, t("Picoammeter", "皮安表"), "1 pA … 1 µA", PALE, BLUE)
    f.line(882, 150, 930, 150, 930, 200, line=INK, width=3)
    for k, w in enumerate((40, 26, 12)):
        f.line(930 - w / 2, 200 + 8 * k, 930 + w / 2, 200 + 8 * k, line=INK, width=3)
    f.text(790, 230, t("1 pA = 6.24 million\nions per second", "1 pA = 每秒\n624 万个离子"), 17, INK, True)
    f.save("cup")


def cycle():
    f = Fig(1100, 430)
    f.text(20, 32, t("One measurement cycle (example)", "一个测量周期（示例）"), 18, INK, True, "start")
    rows = [(t("beam gate", "束流门"), [(0, 100)], AMBER), (t("RFQ: collect and cool", "RFQ：聚集并冷却"), [(0, 130)], BLUE), (t("RFQ: open", "RFQ：打开"), [(130, 136)], RED), (t("purification trap", "纯化阱"), [(140, 330)], GREEN),
            (t("precision trap: excite", "精密阱：激发"), [(345, 700)], BLUE), (t("TDC start and eject", "TDC 开始并引出"), [(710, 716)], RED), (t("TDC counts", "TDC 计数"), [(716, 760)], INK)]
    for i, (s, blocks, c) in enumerate(rows):
        y = 62 + i * 44
        f.text(268, y + 22, s, 15, INK, at="end")
        f.line(290, y + 30, 1070, y + 30, line=LINE, width=1.5)
        for a, b in blocks:
            f.rect(290 + a, y + 4, b - a, 26, c, c, 1)
    for k in range(9):
        f.text(290 + k * 95, 400, f"{k * 100}", 14, SOFT)
        f.line(290 + k * 95, 370, 290 + k * 95, 380, line=SOFT, width=1.5)
    f.text(1090, 422, "ms", 15, SOFT, at="end")
    f.save("cycle")


def chain():
    f = Fig(1100, 360)
    items = [("MCP", t("pulse of 5 mV,\n1 ns", "5 mV、1 ns\n的脉冲")), (t("Amplifier", "放大器"), t("× 100, next to\nthe detector", "× 100，\n靠近探测器")), (t("Discriminator", "甄别器"), t("pulse high enough?\nthen a clean one", "够高则输出\n标准脉冲")), ("TDC", t("time since start,\nin steps of ps", "距开始的时间，\n以 ps 为步长")), (t("Computer", "电脑"), t("list of times,\nspectrum", "时间列表，\n能谱"))]
    for i, (a, b) in enumerate(items):
        x = 20 + i * 218
        f.box(x, 60, 180, 110, a, b, PALE if i % 2 else PAPER, BLUE)
        if i < 4:
            f.line(x + 180, 115, x + 216, 115, line=INK, width=3, arrow=True)
    f.path("M40 250 L80 250 L92 300 L104 246 L140 250", RED, 2.4)
    f.path("M255 230 L295 230 L308 320 L322 226 L355 230", RED, 2.4)
    f.path("M470 240 L510 240 L510 300 L545 300 L545 240 L580 240", BLUE, 2.4)
    for x in (690, 706, 712, 716, 720, 726, 748, 800):
        f.line(x, 300, x, 250, line=BLUE, width=2)
    f.path("M900 300 L940 298 L955 280 L965 236 L975 280 L990 298 L1050 300", BLUE, 2.4)
    f.box(660, 196, 190, 34, t("start: from the timing box", "开始信号：来自时序仪"), "", GREY, LINE, 13)
    f.line(755, 194, 755, 172, line=SOFT, arrow=True)
    f.save("chain")


def loop():
    f = Fig(1100, 360)
    for x0, good in ((20, False), (570, True)):
        c = GREEN if good else RED
        f.text(x0, 30, t("Good: one ground point", "正确：单点接地") if good else t("Bad: ground loop", "错误：接地环路"), 18, c, True, "start")
        f.box(x0 + 10, 70, 170, 80, t("Detector", "探测器"), "", PAPER)
        f.box(x0 + 330, 70, 170, 80, t("Rack", "机柜"), "", PAPER)
        f.line(x0 + 180, 100, x0 + 330, 100, line=BLUE, width=3)
        f.text(x0 + 255, 90, t("signal cable", "信号电缆"), 14, BLUE)
        f.line(x0 + 415, 150, x0 + 415, 270, line=INK, width=4)
        if not good:
            f.line(x0 + 95, 150, x0 + 95, 270, line=INK, width=4)
            f.path(f"M{x0 + 130} 235 A 120 55 0 1 0 {x0 + 255} 165", RED, 3, arrow=True)
            f.text(x0 + 255, 215, t("50 Hz current\nflows around", "50 Hz 电流\n在环路中流动"), 15, RED)
        else:
            f.line(x0 + 180, 125, x0 + 330, 125, line=GREEN, width=8)
            f.text(x0 + 215, 185, t("detector grounded through\none thick braid only", "探测器只通过\n一条粗编织带接地"), 15, GREEN)
        f.line(x0 + 10, 272, x0 + 500, 272, line=INK, width=5)
        f.text(x0 + 255, 300, t("ground bar", "接地排"), 15, SOFT)
    f.text(20, 344, t("Never remove the safety earth of a mains device to cure noise.", "绝不可为消除噪声而拆除市电设备的保护接地。"), 16, RED, True, "start")
    f.save("loop")


def flanges():
    f = Fig(1100, 380)
    f.text(250, 32, t("KF (ISO-KF): rubber ring, by hand", "KF（ISO-KF）：橡胶圈，手拧"), 17, INK, True)
    f.path("M60 90 L220 90 L220 60 L240 60 L240 110 L60 110Z", INK, 1.6, "#b9c5ce")
    f.path("M440 90 L280 90 L280 60 L260 60 L260 110 L440 110Z", INK, 1.6, "#b9c5ce")
    f.path("M60 230 L220 230 L220 260 L240 260 L240 210 L60 210Z", INK, 1.6, "#b9c5ce")
    f.path("M440 230 L280 230 L280 260 L260 260 L260 210 L440 210Z", INK, 1.6, "#b9c5ce")
    for y in (98, 222):
        f.circle(250, y, 10, DARK, INK)
    for y0, y1 in ((44, 70), (276, 250)):
        f.path(f"M206 {y1} L222 {y0} L278 {y0} L294 {y1}", BLUE, 6)
    f.text(250, 312, t("clamp, one wing nut; to about 10⁻⁸ mbar;\nopen it a hundred times", "卡箍，一个蝶形螺母；可达约 10⁻⁸ mbar；\n可反复拆装"), 15, SOFT)
    f.text(810, 32, t("CF: copper ring, many bolts", "CF：铜垫圈，多颗螺栓"), 17, INK, True)
    for s in (-1, 1):
        x = 810 + s * 14
        f.path(f"M{x} 60 L{x + s * 46} 60 L{x + s * 46} 100 L{x + s * 190} 100 L{x + s * 190} 116 L{x} 116 L{x} 96 L{x - s * 9} 88 L{x} 80Z", INK, 1.6, "#b9c5ce")
        f.path(f"M{x} 270 L{x + s * 46} 270 L{x + s * 46} 230 L{x + s * 190} 230 L{x + s * 190} 214 L{x} 214 L{x} 234 L{x - s * 9} 242 L{x} 250Z", INK, 1.6, "#b9c5ce")
    f.rect(804, 78, 12, 24, "#c98b3a", INK, 1)
    f.rect(804, 228, 12, 24, "#c98b3a", INK, 1)
    f.line(730, 68, 890, 68, line=DARK, width=7)
    f.line(730, 262, 890, 262, line=DARK, width=7)
    f.text(810, 312, t("knife edges cut into copper; to 10⁻¹² mbar, can be baked;\nnew copper ring every time", "刀口切入铜垫；可达 10⁻¹² mbar，可烘烤；\n每次换新铜垫"), 15, SOFT)
    f.save("flanges")


def tests():
    f = Fig(1100, 516)
    f.text(20, 32, t("Automatic tests that passed, project by project", "各项目已通过的自动测试数"), 19, INK, True, "start")
    rows = [("higisol-platform-control v3", 127), ("NucLab", 73), (t("lab-epics (this one)", "lab-epics（本项目）"), 71), ("IONLAB", 63), ("QC Goddess 2", 57), ("picolab 2", 56), ("igisol-suite", 53), ("raptor-control", 23), ("traplab-control", 22)]
    for i, (n, v) in enumerate(rows):
        y = 60 + i * 46
        f.text(330, y + 22, n, 16, INK, at="end")
        f.rect(345, y + 3, v * 4.9, 28, GREEN if "lab-epics" in n else BLUE, PAPER, 3, 0)
        f.text(355 + v * 4.9, y + 23, str(v), 16, INK, True, "start")
    f.text(20, 498, t("With simulated devices. No chat reports a test with real hardware.", "均使用模拟设备。没有任何对话报告过真实硬件测试。"), 15, RED, True, "start")
    f.save("report_tests")


def merge():
    f = Fig(1100, 540)
    f.box(400, 200, 300, 130, "lab-epics", t("one mylab.yaml, servers, screen,\nrecorder, alarms, simulator", "一个 mylab.yaml：服务器、界面、\n记录、报警、模拟器"), PALE, BLUE, 24)
    items = [(20, 30, "QC Goddess 2", t("pulse generator", "脉冲发生器")), (285, 30, "tt4daq", t("time tagger", "时间标记器")), (550, 30, "picolab 2", t("picoammeter", "皮安表")), (815, 30, "raptor-control", t("RAPTOR beamline", "RAPTOR 束线")),
             (20, 215, "platform-control v3", t("motors, Arduino", "电机、Arduino")), (815, 215, "labbridge", t("Telegram, ELOG", "Telegram、ELOG")),
             (20, 400, "Traplab", t("trap sequencer, FPGA", "阱时序、FPGA")), (285, 400, "igisol-suite", t("IGISOL tools", "IGISOL 工具")), (550, 400, "Viewer kit", t("IGISOL viewer", "IGISOL 查看器")), (815, 400, "IONLAB, NucLab", t("ideas and drivers", "思路与驱动"))]
    for x, y, a, b in items:
        f.box(x, y, 250, 100, a, b, PAPER, SOFT)
    for x, y, x2, y2 in ((145, 130, 420, 198), (410, 130, 480, 198), (675, 130, 610, 198), (940, 130, 690, 198), (270, 265, 396, 265), (815, 265, 704, 265), (145, 400, 420, 332), (410, 400, 480, 332), (675, 400, 610, 332), (940, 400, 690, 332)):
        f.line(x, y, x2, y2, line=GREEN, width=2.6, arrow=True)
    f.text(20, 530, t("Special projects keep their own server. They join by PV names, not by copying code.", "专用项目保留自己的服务器，靠 PV 名称接入，而不是复制代码。"), 15, SOFT, at="start")
    f.save("report_merge")


if __name__ == "__main__":
    base.OUT.mkdir(exist_ok=True)
    for base.LANG in ("en", "zh"):
        for draw in (labmap, ionguide, pumping, ranges, platform, rfqdraw, penningdraw, mrtofdraw, mcpdraw, cup, cycle, chain, loop, flanges, tests, merge):
            draw()
