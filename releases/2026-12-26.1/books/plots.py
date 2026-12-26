"""Calculates and draws every plot of the basics book, in English and Chinese.

    python3 books/plots.py            all plots
    python3 books/plots.py trap rfq   only plots whose name contains these words

Each function computes one plot from the formula named in its first line. The numbers behind
each curve are saved in books/data/<name>.csv, the worked numbers of the text in numbers.json.
Change a value at the top of a function and run again: that is the best way to learn from it.
"""
import csv
import json
import math
import re
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

HERE = Path(__file__).parent
FIG, DATA = HERE / "figures", HERE / "data"
LANG = "en"
BLUE, RED, GREEN, AMBER, SOFT, INK = "#1b6fa3", "#c62828", "#2e7d5b", "#c77700", "#5a6975", "#1b2730"
E, U, KB, ME = 1.602176634e-19, 1.66053906660e-27, 1.380649e-23, 5.48579909065e-4     # C, kg, J/K, u
NUM = {}

plt.rcParams.update({"font.family": ["Noto Sans CJK SC", "DejaVu Sans"], "font.size": 11, "axes.edgecolor": SOFT, "axes.labelcolor": INK,
                     "text.color": INK, "xtick.color": SOFT, "ytick.color": SOFT, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e3e9ed", "axes.axisbelow": True, "figure.dpi": 100, "savefig.dpi": 190,
                     "axes.unicode_minus": False, "mathtext.fontset": "dejavusans", "legend.frameon": False})


def t(en, zh):
    return zh if LANG == "zh" else en


def save(fig, name):
    fig.tight_layout()
    fig.savefig(FIG / f"{name}_{LANG}.png")
    plt.close(fig)


def table(name, head, *columns):
    with open(DATA / f"{name}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows([[f"{x:.7g}" if isinstance(x, (float, np.floating)) else x for x in r] for r in zip(*columns)])


def masses():
    """AME2020 table: {(Z, N): (mass excess keV, uncertainty keV, B/A keV, measured?, symbol)}"""
    out = {}
    lines = (DATA / "ame2020_mass_1.mas20.txt").read_text(errors="replace").splitlines()
    for line in lines[36:]:
        try:
            n, z, a = int(line[4:9]), int(line[9:14]), int(line[14:19])
            raw = line[28:42]
            out[z, n] = (float(raw.replace("#", "")), float(line[42:54].replace("#", "")), float(line[54:67].replace("#", "")),
                         "#" not in raw, line[20:22].strip())
        except ValueError:
            continue
    return out


# ------------------------------------------------------------------- nuclei --
def nuclides():
    """Chart of the nuclides coloured by binding energy per nucleon, and B/A against A. Data: AME2020."""
    m = masses()
    known = {k: v for k, v in m.items() if v[3] and k[0] + k[1] > 1}
    NUM["ame_measured"] = len(known)
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 5), width_ratios=[1.25, 1])
    ns, zs, be = (np.array(x) for x in zip(*[(k[1], k[0], v[2] / 1000) for k, v in known.items()]))
    p = a.scatter(ns, zs, c=be, s=5, marker="s", cmap="viridis", vmin=6.8, vmax=8.8, linewidths=0)
    fig.colorbar(p, ax=a, label=t("binding energy per nucleon, MeV", "每核子结合能，MeV"), extend="min")
    for magic in (20, 28, 50, 82, 126):
        a.axvline(magic, color=SOFT, lw=0.6, ls=":")
        if magic < 126:
            a.axhline(magic, color=SOFT, lw=0.6, ls=":")
    a.set(xlabel=t("neutrons N", "中子数 N"), ylabel=t("protons Z", "质子数 Z"), xlim=(0, 165), ylim=(0, 112))
    a.set_title(t("Nuclei with a measured mass", "质量已测量的原子核"), loc="left", fontsize=11)
    best = {}
    for (z, n), v in known.items():
        best[z + n] = max(best.get(z + n, 0), v[2] / 1000)
    x = sorted(best)
    b.plot(x, [best[k] for k in x], color=BLUE, lw=1.6)
    top = max(known.items(), key=lambda kv: kv[1][2])
    NUM["best_bound"] = [f"{top[1][4]}{sum(top[0])}", top[1][2] / 1000]
    b.annotate(f"$^{{{sum(top[0])}}}${top[1][4]}: {top[1][2] / 1000:.3f} MeV", (sum(top[0]), top[1][2] / 1000), (95, 6.2),
               arrowprops={"arrowstyle": "->", "color": SOFT})
    b.set(xlabel=t("mass number A", "质量数 A"), ylabel=t("MeV per nucleon", "MeV / 核子"), ylim=(0, 9.4))
    b.set_title(t("Best bound nucleus of each A", "每个 A 中结合最紧的核"), loc="left", fontsize=11)
    table("nuclides", ["Z", "N", "B_per_A_MeV"], zs, ns, be)
    save(fig, "nuclides")


def survival():
    """Fraction of ions left after the time from production to detection: 2^(-t/T)."""
    fig, a = plt.subplots(figsize=(8, 4.2))
    h = np.logspace(-3, 2, 400)
    for wait, c in ((0.1, BLUE), (0.5, GREEN), (1.0, RED)):
        a.semilogx(h, 100 * 2 ** (-wait / h), color=c, label=t(f"{wait:g} s in the machine", f"在装置中停留 {wait:g} s"))
    a.set(xlabel=t("half-life, s", "半衰期，s"), ylabel=t("ions left, %", "剩余离子，%"), ylim=(0, 102))
    a.legend()
    table("survival", ["half_life_s", "left_0.1s", "left_0.5s", "left_1s"], h, *[2 ** (-w / h) for w in (0.1, 0.5, 1)])
    save(fig, "survival")


# ------------------------------------------------------------------- vacuum --
def vacuum():
    """Mean free path kT/(sqrt2 pi d^2 p) and monolayer time n_s/(n v/4) for N2 at 20 C."""
    T, d, m = 293.15, 3.7e-10, 28.0134 * U
    p = np.logspace(-11, 3, 200)                     # mbar
    n = p * 100 / (KB * T)
    path = 1 / (math.sqrt(2) * math.pi * d ** 2 * n)
    v = math.sqrt(8 * KB * T / (math.pi * m))
    layer = 1e19 / (n * v / 4)
    at = lambda y, q: float(np.exp(np.interp(np.log(q), np.log(p), np.log(y))))
    NUM["n2_speed"] = v
    NUM["path_m"] = {f"{q:g}": at(path, q) for q in (1000, 1, 1e-3, 1e-6, 1e-8)}
    NUM["layer_s"] = {f"{q:g}": at(layer, q) for q in (1e-6, 1e-9, 1e-10)}
    NUM["density_cm3"] = {f"{q:g}": q * 100 / (KB * T) / 1e6 for q in (1000, 1e-6, 1e-10)}
    fig, a = plt.subplots(figsize=(9, 4.6))
    a.loglog(p, path, color=BLUE, lw=2, label=t("mean free path, m", "平均自由程，m"))
    a.loglog(p, layer, color=AMBER, lw=2, label=t("time to cover a clean surface, s", "清洁表面被覆盖的时间，s"))
    for lo, hi, name in ((1, 1e3, t("rough", "粗真空")), (1e-3, 1, t("fine", "中真空")), (1e-8, 1e-3, t("high", "高真空")), (1e-11, 1e-8, t("ultra-high", "超高真空"))):
        a.axvspan(lo, hi, color=BLUE, alpha={1: 0.02, 1e-3: 0.06, 1e-8: 0.1, 1e-11: 0.15}[lo], lw=0)
        a.text(math.sqrt(lo * hi), 3e7, name, ha="center", fontsize=10.5)
    a.set(xlabel=t("pressure, mbar", "压强，mbar"), xlim=(1e-11, 1e3), ylim=(1e-8, 3e8), ylabel=t("m or s", "m 或 s"))
    a.legend(loc="lower left")
    table("vacuum", ["pressure_mbar", "mean_free_path_m", "monolayer_time_s"], p, path, layer)
    save(fig, "vacuum")


def pumpdown():
    """V dp/dt = -S p + Q(t): 100 litres, first 10 l/s roughing, then a 300 l/s turbo; wall gas Q = q A / t[h]."""
    V, rough, turbo, area = 100.0, 10.0, 300.0, 1.5e4                              # litres, l/s, l/s, cm2
    def run(q1, cap):
        f = lambda s, y: [math.log(10) ** -1 * (-(rough if 10 ** y[0] > 0.1 else turbo) / V + q1 * area / max(s / 3600, 0.02) / V / 10 ** y[0])]
        ts = np.clip(np.logspace(0, math.log10(72 * 3600), 500), 1, 72 * 3600)
        r = solve_ivp(f, (1, 72 * 3600), [3.0], t_eval=ts, method="LSODA", rtol=1e-7, max_step=600)
        return ts, 10 ** r.y[0]
    ts, clean = run(1e-9, 0)
    _, wet = run(2e-8, 0)
    NUM["pump_1h"], NUM["pump_24h"] = [float(np.interp(x, ts, clean)) for x in (3600, 86400)]
    fig, a = plt.subplots(figsize=(8.6, 4.3))
    a.loglog(ts / 3600, clean, color=BLUE, lw=2, label=t("clean, dry steel", "清洁干燥的不锈钢"))
    a.loglog(ts / 3600, wet, color=RED, lw=2, label=t("wet or dirty: 20 times more gas from the walls", "潮湿或不洁：壁面放气多 20 倍"))
    a.set(xlabel=t("time, h", "时间，h"), ylabel=t("pressure, mbar", "压强，mbar"))
    a.annotate(t("turbo pump starts", "涡轮泵启动"), (92 / 3600, 0.1), (0.1, 5), arrowprops={"arrowstyle": "->", "color": SOFT})
    a.annotate(t("from here only the walls give gas", "此后只有壁面放气"), (0.3, float(np.interp(0.3 * 3600, ts, clean))), (0.8, 1e-3), arrowprops={"arrowstyle": "->", "color": SOFT})
    a.legend(loc="lower left")
    table("pumpdown", ["time_s", "clean_mbar", "wet_mbar"], ts, clean, wet)
    save(fig, "pumpdown")


def paschen():
    """Breakdown voltage B pd / (ln(A pd) - ln(ln(1 + 1/g))); air: A = 15 /cm/Torr, B = 365 V/cm/Torr, g = 0.01."""
    A, B, g = 15.0, 365.0, 0.01
    pd = np.logspace(-0.6, 3, 600)                                                  # Torr cm
    low = np.log(A * pd) - math.log(math.log(1 + 1 / g))
    V = np.where(low > 0.02, B * pd / np.where(low > 0.02, low, 1), np.nan)
    V[V > 5e4] = np.nan
    i = np.nanargmin(V)
    NUM["paschen_min"] = [float(V[i]), float(pd[i] * 1.33322)]
    fig, a = plt.subplots(figsize=(8, 4.3))
    a.loglog(pd * 1.33322, V, color=RED, lw=2)
    a.plot(pd[i] * 1.33322, V[i], "o", color=RED)
    a.annotate(t(f"minimum: about {V[i]:.0f} V", f"最低点：约 {V[i]:.0f} V"), (pd[i] * 1.33322, V[i]), (0.9, 1700), arrowprops={"arrowstyle": "->", "color": SOFT})
    a.text(0.42, 2.2e4, t("vacuum side:\ntoo few atoms", "真空一侧：\n原子太少"), color=SOFT)
    a.text(60, 1200, t("gas side:\nelectrons lose energy\nbefore the next hit", "气体一侧：\n电子在下次碰撞前\n损失能量"), color=SOFT)
    a.set(xlabel=t("pressure × gap, mbar cm", "压强 × 间隙，mbar cm"), ylabel=t("breakdown voltage, V", "击穿电压，V"), ylim=(200, 6e4))
    table("paschen", ["pd_mbar_cm", "V"], pd * 1.33322, V)
    save(fig, "paschen")


def gauges():
    """Voltage of two gauges against pressure: PKR 10^(1.667U-11.33), TPR 10^(1.286U-... ) as used in mylab.yaml."""
    p = np.logspace(-9, 3, 300)
    pkr = (np.log10(p) + 11.33) / 1.667
    tpr = (np.log10(p) + 5.5)                                                       # TPR 280: p = 10^(U - 5.5)
    fig, a = plt.subplots(figsize=(8, 4.2))
    a.semilogx(p, pkr, color=BLUE, lw=2, label="PKR 251 / 361")
    ok = (p >= 5e-4) & (p <= 1e3)
    a.semilogx(p[ok], tpr[ok], color=GREEN, lw=2, label="TPR 280")
    a.axhspan(0, 0.5, color=RED, alpha=0.12, lw=0)
    a.text(2e-9, 0.12, t("broken cable or switched off", "断线或关闭"), color=RED, fontsize=10)
    a.set(xlabel=t("pressure, mbar", "压强，mbar"), ylabel=t("signal, V", "信号，V"), ylim=(0, 10.5))
    a.legend(loc="upper left")
    NUM["pkr_volts"] = {f"{q:g}": (math.log10(q) + 11.33) / 1.667 for q in (1000, 1e-3, 1e-6, 1e-8)}
    table("gauges", ["pressure_mbar", "pkr_V", "tpr_V"], p, pkr, np.where(ok, tpr, np.nan))
    save(fig, "gauges")


# ----------------------------------------------------------------- ion optics --
def einzel():
    """Einzel lens: potential of three tubes from Laplace's equation (relaxation), then ion paths by Newton's law."""
    h, R, L = 0.5e-3, 10e-3, 110e-3
    nr, nz = int(R / h) + 1, int(L / h) + 1
    r, z = np.arange(nr) * h, np.arange(nz) * h
    wall = np.zeros(nz)
    mid = (z > 40e-3) & (z < 70e-3)
    wall[mid] = 1.0
    for z0, z1, a0, a1 in ((37e-3, 40e-3, 0, 1), (70e-3, 73e-3, 1, 0)):             # gaps: linear along the wall
        g = (z >= z0) & (z <= z1)
        wall[g] = a0 + (a1 - a0) * (z[g] - z0) / (z1 - z0)
    V = np.zeros((nr, nz))
    V[-1] = wall
    red = (np.add.outer(np.arange(nr), np.arange(nz)) % 2).astype(bool)
    with np.errstate(divide="ignore"):
        k = np.where(np.arange(nr) > 0, 1 / (2 * np.maximum(np.arange(nr), 1)), 0)[:, None]
    for _ in range(4000):
        for colour in (red, ~red):
            new = V.copy()
            new[1:-1, 1:-1] = (V[2:, 1:-1] * (1 + k[1:-1]) + V[:-2, 1:-1] * (1 - k[1:-1]) + V[1:-1, 2:] + V[1:-1, :-2]) / 4
            new[0, 1:-1] = (4 * V[1, 1:-1] + V[0, 2:] + V[0, :-2]) / 6
            V[colour] += 1.85 * (new - V)[colour]
            V[-1], V[:, 0], V[:, -1] = wall, 0, 0
    Er, Ez = (-g for g in np.gradient(V, h, h))
    from scipy.interpolate import RegularGridInterpolator
    fr, fz = (RegularGridInterpolator((r, z), f, bounds_error=False, fill_value=0) for f in (Er, Ez))
    energy, m = 1000.0, 133 * U                                                      # eV; the mass cancels
    fig, axes = plt.subplots(2, 1, figsize=(9, 5.8), sharex=True)
    focus = []
    for a, U0 in zip(axes, (600.0, 800.0)):
        cs = a.contourf(z * 1e3, np.concatenate([-r[::-1], r]) * 1e3, np.concatenate([V[::-1], V]) * U0, 20, cmap="Blues", alpha=0.75)
        fig.colorbar(cs, ax=a, label="V", ticks=[0, 200, 400, 600, 800])
        crossing = []
        for r0 in np.linspace(-4e-3, 4e-3, 9):
            v0 = math.sqrt(2 * energy * E / m)
            def rhs(_, y):
                q = [[abs(y[0]), y[1]]]
                return [y[2], y[3], E / m * U0 * fr(q)[0] * math.copysign(1, y[0]), E / m * U0 * fz(q)[0]]
            s = solve_ivp(rhs, (0, 1.6 * L / v0), [r0, 0, 0, v0], max_step=L / v0 / 250, rtol=1e-7, atol=1e-10)
            a.plot(s.y[1] * 1e3, s.y[0] * 1e3, color=RED, lw=1)
            if r0 > 1e-4:
                j = np.where((s.y[0][:-1] > 0) & (s.y[0][1:] <= 0))[0]
                if len(j):
                    crossing.append(s.y[1][j[0]] * 1e3)
        focus.append([U0, float(crossing[0]) if crossing else None, float(crossing[-1]) if crossing else None])
        for z0, z1 in ((0, 37), (40, 70), (73, 110)):
            a.plot([z0, z1], [10.4, 10.4], color=INK, lw=4, solid_capstyle="butt")
            a.plot([z0, z1], [-10.4, -10.4], color=INK, lw=4, solid_capstyle="butt")
        a.set(ylabel="r, mm", ylim=(-11.2, 11.2), xlim=(0, 110))
        a.grid(False)
        a.set_title(t(f"middle tube at +{U0:.0f} V, ions of 1000 eV", f"中间圆筒 +{U0:.0f} V，离子能量 1000 eV"), loc="left", fontsize=11)
    axes[1].set_xlabel("z, mm")
    NUM["einzel_focus_mm"] = focus
    NUM["einzel_centre"] = float(V[0, nz // 2])
    table("einzel_axis", ["z_mm", "potential_per_volt"], z * 1e3, V[0])
    save(fig, "einzel")


def mathieu():
    """Stability of the ideal linear quadrupole, x'' = -(a - 2q cos 2s) x, from the trace of the one-period matrix."""
    q, a = np.linspace(0, 1, 260), np.linspace(0, 0.3, 200)
    Q, A = np.meshgrid(q, a)
    def stable(sign):
        n, x = 400, None
        h = math.pi / n
        x1, v1, x2, v2 = np.ones_like(Q), np.zeros_like(Q), np.zeros_like(Q), np.ones_like(Q)
        for i in range(n):                                                         # leapfrog, exact enough for a map
            f = sign * (A - 2 * Q * np.cos(2 * (i + 0.5) * h))
            x1 = x1 + v1 * h / 2; v1 = v1 - f * x1 * h; x1 = x1 + v1 * h / 2
            x2 = x2 + v2 * h / 2; v2 = v2 - f * x2 * h; x2 = x2 + v2 * h / 2
        return np.abs(x1 + v2) < 2
    good = stable(1) & stable(-1)
    ok0 = good[0]
    NUM["mathieu_qmax"] = float(q[np.where(ok0)[0].max()])
    i, j = np.unravel_index(np.argmax(np.where(good, A, 0)), good.shape)
    NUM["mathieu_tip"] = [float(q[j]), float(a[i])]
    fig, (l, m, n) = plt.subplots(1, 3, figsize=(12, 3.9), width_ratios=[1.2, 1, 1])
    l.contourf(q, a, good, levels=[0.5, 1.5], colors=["#cfe3f1"])
    l.contour(q, a, good, levels=[0.5], colors=[BLUE])
    l.text(0.42, 0.05, t("both directions\nstable", "两个方向\n都稳定"), color=BLUE)
    l.set(xlabel="q", ylabel="a", xlim=(0, 1), ylim=(0, 0.28))
    for ax, qq, c, name in ((m, 0.4, GREEN, t("q = 0.4: trapped", "q = 0.4：被约束")), (n, 0.95, RED, t("q = 0.95: lost", "q = 0.95：丢失"))):
        l.plot(qq, 0.004, "o", color=c, ms=8, clip_on=False)
        s = solve_ivp(lambda s, y: [y[1], 2 * qq * math.cos(2 * s) * y[0]], (0, 60 if qq < 0.9 else 30), [1, 0], max_step=0.02)
        ax.plot(s.t / math.pi, s.y[0], color=c, lw=1.4)
        ax.set(xlabel=t("RF periods", "射频周期数"), ylabel="x")
        ax.set_title(name, loc="left", fontsize=11)
    save(fig, "mathieu")


def rfq():
    """Cooling in an RFQ: average friction m v'= -(e/K) v with the reduced mobility K0 = 18 cm2/Vs (heavy ion in helium), plus the RF well."""
    p, K0, m, r0, f, V = 0.05, 18e-4, 133 * U, 10e-3, 1.0e6, 200.0                     # mbar, m2/Vs, kg, m, Hz, V (0-peak, one pair)
    K = K0 * (1013.25 / p) * (293.15 / 273.15)
    tau = m * K / E
    w = 2 * math.pi * f
    q = 4 * E * V / (m * r0 ** 2 * w ** 2)
    NUM["rfq"] = {"q": q, "tau_us": tau * 1e6, "secular_kHz": q / math.sqrt(8) * f / 1e3, "p_mbar": p, "well_eV": q * V / 4}
    def rhs(s, y):
        g = 2 * V / r0 ** 2 * math.cos(w * s) * E / m
        return [y[2], y[3], -g * y[0] - y[2] / tau, g * y[1] - y[3] / tau]
    s = solve_ivp(rhs, (0, 1.2e-3), [3e-3, 2e-3, 1500, -900], max_step=1 / f / 25, rtol=1e-7)
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4), width_ratios=[1.6, 1])
    a.plot(s.t * 1e3, s.y[0] * 1e3, color=BLUE, lw=0.7)
    a.set(xlabel=t("time, ms", "时间，ms"), ylabel="x, mm")
    a.set_title(t(f"133 u ion in {p:g} mbar helium", f"133 u 离子，{p:g} mbar 氦气"), loc="left", fontsize=11)
    pp = np.logspace(-3, 0, 100)
    b.loglog(pp, m * K0 * (1013.25 / pp) * (293.15 / 273.15) / E * 1e3, color=GREEN, lw=2)
    b.set(xlabel=t("helium pressure, mbar", "氦气压强，mbar"), ylabel=t("time to lose 63 % of the speed, ms", "速度损失 63 % 的时间，ms"))
    table("rfq", ["time_s", "x_m", "y_m"], s.t[::10], s.y[0][::10], s.y[1][::10])
    save(fig, "rfq")


# -------------------------------------------------------------------- traps --
def penning():
    """Eigenfrequencies in an ideal Penning trap (Brown and Gabrielse) and the path of an ion."""
    B, U0, d2, m = 7.0, 100.0, 1.0e-3, 133 * U                                          # T, V, d^2 in m2 (d = 31.6 mm)
    wc = E * B / m
    wz = math.sqrt(E * U0 / (m * d2))
    root = math.sqrt(wc ** 2 / 4 - wz ** 2 / 2)
    wp, wm = wc / 2 + root, wc / 2 - root
    f = {k: v / 2 / math.pi for k, v in (("c", wc), ("plus", wp), ("z", wz), ("minus", wm))}
    NUM["penning"] = {**f, "invariance": math.sqrt(f["plus"] ** 2 + f["z"] ** 2 + f["minus"] ** 2) - f["c"], "sum": f["plus"] + f["minus"] - f["c"]}
    # An exaggerated case (light field) so that all three motions can be seen
    wc2, wz2 = 12.0, 3.0
    r2 = math.sqrt(wc2 ** 2 / 4 - wz2 ** 2 / 2)
    a1, a2 = wc2 / 2 + r2, wc2 / 2 - r2
    s = np.linspace(0, 2 * math.pi / a2, 6000)
    x, y, z = 1.0 * np.cos(a2 * s) + 0.25 * np.cos(a1 * s), -np.sin(a2 * s) - 0.25 * np.sin(a1 * s), 0.5 * np.cos(wz2 * s)
    fig = plt.figure(figsize=(11.4, 4.4))
    a = fig.add_subplot(1, 3, 1, projection="3d")
    a.plot(x, y, z, color=BLUE, lw=0.9)
    a.set(xlabel="x", ylabel="y", zlabel="z", xticks=[], yticks=[], zticks=[])
    a.set_title(t("all three motions", "三种运动叠加"), fontsize=11)
    b = fig.add_subplot(1, 3, 2)
    b.plot(x, y, color=BLUE, lw=0.8)
    b.plot(np.cos(a2 * s), -np.sin(a2 * s), color=RED, lw=1.4, ls="--")
    b.set(aspect="equal", xticks=[], yticks=[])
    b.axis("off")
    b.set_title(t("seen along the field:\nred = magnetron motion", "沿磁场方向看：\n红色为磁控运动"), fontsize=11)
    c = fig.add_subplot(1, 3, 3)
    names = [r"$\nu_-$", r"$\nu_z$", r"$\nu_+$"]
    vals = [f["minus"], f["z"], f["plus"]]
    c.bar(names, vals, color=[RED, GREEN, BLUE], width=0.55)
    c.set_yscale("log")
    c.set(ylabel="Hz", ylim=(100, 5e6))
    for i, v in enumerate(vals):
        c.text(i, v * 1.25, f"{v:,.0f}" if v < 1e5 else f"{v / 1e3:,.1f} k", ha="center", fontsize=10)
    c.set_title(t("A = 133, 7 T, 100 V, d² = 10 cm²", "A = 133，7 T，100 V，d² = 10 cm²"), fontsize=11)
    save(fig, "penning")


def toficr():
    """Conversion of magnetron to cyclotron motion by a quadrupole pulse, no damping: g^2/W^2 sin^2(W T/2), W^2 = (2 pi dv)^2 + g^2, g = pi/T."""
    dv = np.linspace(-6, 6, 1201)
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4))
    cols = []
    for T, c in ((0.4, BLUE), (1.6, RED)):
        g = math.pi / T
        W = np.sqrt((2 * math.pi * dv) ** 2 + g ** 2)
        F = g ** 2 / W ** 2 * np.sin(W * T / 2) ** 2
        cols.append(F)
        a.plot(dv, 100 * F, color=c, label=t(f"pulse {T:g} s", f"脉冲 {T:g} s"))
        half = dv[F > 0.5]
        NUM[f"toficr_fwhm_{T:g}"] = float(half.max() - half.min())
    a.set(xlabel=r"$\nu_{RF}-\nu_c$, Hz", ylabel=t("energy gained, %", "获得的能量，%"))
    a.legend()
    a.set_title(t("a longer pulse gives a narrower line", "脉冲越长，谱线越窄"), loc="left", fontsize=11)
    T = np.logspace(-1, 1, 50)
    for A, c in ((50, GREEN), (100, BLUE), (200, RED)):
        nu = E * 7 / (A * U) / 2 / math.pi
        b.loglog(T, nu * T / 0.8, color=c, label=f"A = {A}")
    b.set(xlabel=t("excitation time, s", "激发时间，s"), ylabel=r"$\nu_c/\Delta\nu$")
    b.set_title(t("resolving power at 7 T", "7 T 时的分辨本领"), loc="left", fontsize=11)
    b.legend()
    table("toficr", ["dnu_Hz", "conversion_0.4s", "conversion_1.6s"], dv, *cols)
    save(fig, "toficr")


def piicr():
    """PI-ICR: phase after a time t is 360 deg x frequency x t. Two states 100 keV apart at A = 100 separate on the detector."""
    B, A, dE = 7.0, 100, 100.0                                                       # T, u, keV
    nu = E * B / (A * U) / 2 / math.pi
    dnu = nu * dE / (A * 931494.10242)
    ts = np.array([0.01, 0.1, 0.3])
    rng = np.random.default_rng(1)
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.9))
    NUM["piicr"] = {"nu": nu, "dnu": dnu, "deg": [float(360 * dnu * s) for s in ts]}
    for a, s in zip(axes, ts):
        for phase, c in ((0, BLUE), (360 * dnu * s, RED)):
            ang = np.radians(90 - phase)
            a.scatter(10 * math.cos(ang) + rng.normal(0, 0.7, 250), 10 * math.sin(ang) + rng.normal(0, 0.7, 250), s=5, color=c, alpha=0.5, linewidths=0)
        a.add_patch(plt.Circle((0, 0), 10, fill=False, color=SOFT, ls=":"))
        a.plot(0, 0, "+", color=INK, ms=10)
        a.set(xlim=(-14, 14), ylim=(-14, 14), aspect="equal", xlabel="mm")
        a.set_title(t(f"after {s * 1000:g} ms: {360 * dnu * s:.0f}° apart", f"{s * 1000:g} ms 后：相差 {360 * dnu * s:.0f}°"), fontsize=11)
    save(fig, "piicr")


def isobars():
    """Resolving power m/dm needed to separate neighbours of the same A, from AME2020; and time-of-flight peaks of A = 100."""
    m = masses()
    out = []
    for (z, n), v in m.items():
        w = m.get((z + 1, n - 1))
        if w and v[3] and w[3]:
            out.append((z + n, (z + n) * 931494.10242 / max(abs(v[0] - w[0]), 1)))
    a_, r_ = np.array(out).T
    NUM["isobar_median"] = float(np.median(r_[(a_ > 60) & (a_ < 200)]))
    NUM["isobar_below_1e5"] = float(np.mean(r_[(a_ > 60) & (a_ < 200)] < 1e5))
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.4, 4.2))
    a.scatter(a_, r_, s=4, color=BLUE, alpha=0.45, linewidths=0)
    a.axhline(1e5, color=RED, lw=1.4)
    a.text(4, 1.25e5, t("a good MR-TOF: 100 000", "性能良好的 MR-TOF：100 000"), color=RED, fontsize=10)
    a.axhline(500, color=AMBER, lw=1.4)
    a.text(150, 330, t("dipole magnet: 500", "二极磁铁：500"), color=AMBER, fontsize=10)
    a.set(yscale="log", ylim=(100, 1e8), xlabel="A", ylabel=t("needed m/Δm", "所需 m/Δm"))
    a.set_title(t("neighbours of the same mass number", "同质量数的相邻核素"), loc="left", fontsize=11)
    # A = 100 ions: t = t0 sqrt(m/m0), 10 ms flight, R = 100000 = t / (2 dt)
    chain = [(z, 100 - z) for z in range(38, 45)]
    t0, R = 10e-3, 1e5
    ref = 100 * 931494.10242 + m[42, 58][0]
    fwhm = t0 / (2 * R)
    x = np.linspace(-1.5e-6, 3.5e-6 / 1.0, 4000)
    y = np.zeros_like(x)
    rows = []
    for z, n in chain:
        mass = 100 * 931494.10242 + m[z, n][0]
        dt = t0 * (math.sqrt(mass / ref) - 1)
        rows.append((f"{m[z, n][4]}-100", dt * 1e9))
        peak = np.exp(-4 * math.log(2) * ((x - dt) / fwhm) ** 2)
        y += peak
    order = sorted(rows, key=lambda q: q[1])
    b.plot(x * 1e9, y, color=BLUE, lw=1.4)
    for i, (name, dt) in enumerate(order):
        if name.startswith("Tc"):                                                   # 9 ns after Mo: one peak
            continue
        b.text(dt, 2.06 if name.startswith("Mo") else 1.06, "Mo + Tc" if name.startswith("Mo") else name.split("-")[0], ha="center", fontsize=10)
    NUM["a100_dt_ns"], NUM["mrtof_fwhm_ns"] = dict(order), fwhm * 1e9
    lo, hi = order[0][1], order[-1][1]
    b.set(xlim=(lo - 150, hi + 150), ylim=(0, 2.4), xlabel=t("arrival after ¹⁰⁰Mo, ns", "相对 ¹⁰⁰Mo 的到达时间，ns"), ylabel=t("signal", "信号"))
    b.set_title(t("A = 100 after 10 ms, m/Δm = 100 000", "A = 100，飞行 10 ms，m/Δm = 100 000"), loc="left", fontsize=11)
    table("isobars", ["A", "needed_m_over_dm"], a_, r_)
    save(fig, "isobars")


def stability():
    """Drift of time and mass when one mirror or drift voltage changes: dt/t = -s dU/U, dm/m = 2 dt/t; s <= 1/2."""
    ppm = np.logspace(-1, 3, 100)
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4))
    for s, c, name in ((0.5, RED, t("all voltages move together", "所有电压一起变化")), (0.05, BLUE, t("one mirror, sensitivity 0.05", "单个反射镜，灵敏度 0.05"))):
        a.loglog(ppm, 2 * s * ppm, color=c, label=name)
    a.axhline(10, color=SOFT, ls=":")
    a.text(0.12, 13, t("10 ppm: line width\nat m/Δm = 100 000", "10 ppm：m/Δm = 100 000\n时的线宽"), fontsize=9.5, color=SOFT)
    a.set(xlabel=t("voltage change, ppm", "电压变化，ppm"), ylabel=t("mass shift, ppm", "质量偏移，ppm"))
    a.legend(loc="lower right")
    R1, meter = np.array([10, 20, 50, 100, 200]), 10.0                               # total Mohm, meter Mohm; ratio 1000:1
    low = R1 * 1e6 / 1000
    err = (low * meter * 1e6 / (low + meter * 1e6) / (R1 * 1e6 - low + low * meter * 1e6 / (low + meter * 1e6))) / (low / (R1 * 1e6)) - 1
    NUM["divider_error_pct"] = {f"{r:g}": float(100 * e) for r, e in zip(R1, err)}
    b.bar([f"{r:g}" for r in R1], -100 * err, color=AMBER, width=0.6)
    for i, e in enumerate(err):
        b.text(i, -100 * e + 0.03, f"{-100 * e:.2f} %", ha="center", fontsize=10)
    b.set(xlabel=t("divider 1000:1, total resistance in MΩ", "1000:1 分压器总电阻，MΩ"), ylabel=t("reading too low by, %", "读数偏低，%"), ylim=(0, 2.3))
    b.set_title(t("meter with 10 MΩ input", "输入电阻 10 MΩ 的电压表"), loc="left", fontsize=11)
    save(fig, "stability")


# ---------------------------------------------------------------- detection --
def counting():
    """Relative error 1/sqrt(N); lost counts for a dead time: measured = n / (1 + n tau)."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4))
    n = np.logspace(0, 6, 100)
    a.loglog(n, 100 / np.sqrt(n), color=BLUE, lw=2)
    for k in (100, 10000):
        a.plot(k, 100 / math.sqrt(k), "o", color=BLUE)
        a.annotate(f"{k}: {100 / math.sqrt(k):g} %", (k, 100 / math.sqrt(k)), (k * 1.6, 160 / math.sqrt(k)))
    a.set(xlabel=t("counts N", "计数 N"), ylabel=t("statistical error, %", "统计误差，%"))
    r = np.logspace(3, 8, 200)
    for tau, c in ((10e-9, GREEN), (100e-9, BLUE), (1e-6, RED)):
        b.loglog(r, r / (1 + r * tau), color=c, label=t(f"dead time {tau * 1e9:g} ns", f"死时间 {tau * 1e9:g} ns"))
    b.loglog(r, r, color=SOFT, ls=":")
    b.set(xlabel=t("real rate, 1/s", "真实计数率，1/s"), ylabel=t("counted rate, 1/s", "测得计数率，1/s"))
    b.legend()
    NUM["dead_100ns_1MHz_pct"] = 100 * (1 - 1 / (1 + 1e6 * 100e-9))
    save(fig, "counting")


def cable():
    """Pulse in a 50 ohm cable (5 ns per metre): right end closed with 50 ohm or left open (reflection +1), source matched."""
    x = np.linspace(0, 160, 4000)
    pulse = lambda s: np.where((s > 0), (s / 4) * np.exp(1 - s / 4), 0) * (s < 40)
    fig, a = plt.subplots(figsize=(8.6, 3.9))
    a.plot(x, pulse(x - 10), color=BLUE, lw=2, label=t("50 Ω at the end", "末端接 50 Ω"))
    a.plot(x, pulse(x - 10) + pulse(x - 10 - 100) - 1.6, color=RED, lw=2, label=t("open end, 10 m cable", "末端开路，10 m 电缆"))
    a.annotate(t("echo after 2 × 10 m × 5 ns", "回波：2 × 10 m × 5 ns"), (114, -0.62), (52, -0.4), arrowprops={"arrowstyle": "->", "color": SOFT})
    a.set(xlabel="ns", yticks=[], ylabel=t("voltage at the source", "信号源处电压"))
    a.legend(loc="upper right")
    save(fig, "cable")


def digital():
    """What an analog-to-digital converter does: steps (4 bit) and wrong slow signals when sampled too rarely."""
    s = np.linspace(0, 1, 2000)
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 3.8))
    v = 5 + 4 * np.sin(2 * math.pi * s)
    a.plot(s, v, color=SOFT, lw=1.2)
    a.step(s, np.round(v / 10 * 15) * 10 / 15, color=BLUE, lw=1.6, where="mid")
    a.set(xlabel="s", ylabel="V")
    a.set_title(t("4 bit: only 16 levels", "4 位：只有 16 个台阶"), loc="left", fontsize=11)
    k = np.arange(0, 1.0001, 1 / 9)
    b.plot(s, np.sin(2 * math.pi * 10 * s), color="#b9c5ce", lw=1.2)
    b.plot(k, np.sin(2 * math.pi * 10 * k), "o-", color=RED, lw=1.6)
    b.set(xlabel="s")
    b.set_title(t("10 Hz read 9 times per second looks like 1 Hz", "10 Hz 信号每秒读 9 次，看起来像 1 Hz"), loc="left", fontsize=11)
    NUM["wago_step_V"] = {"10V": 10 / 32767, "5000V": 5000 / 32767}
    save(fig, "digital")


def pid():
    """Temperature control of a box: C dT/dt = P - (T - T0)/R with a 5 s sensor delay; P-only, PI, and too much gain."""
    C, R, T0, goal, dt, delay = 200.0, 2.0, 22.0, 30.0, 0.5, 10                          # J/K, K/W, C, C, s, steps
    fig, a = plt.subplots(figsize=(8.8, 4.2))
    cols = []
    for kp, ki, c, name in ((3, 0, AMBER, t("P only: never arrives", "仅 P：达不到设定值")), (3, 0.012, GREEN, t("P and I: arrives", "P + I：到达设定值")),
                            (75, 0.25, RED, t("too much gain: swings", "增益过大：振荡"))):
        T, I, hist = T0, 0.0, []
        for i in range(3600):
            seen = hist[-delay] if len(hist) >= delay else T0
            err = goal - seen
            P = kp * err + ki * I
            if 0 < P < 40:                                                          # do not wind up at the limits
                I += err * dt
            P = min(40, max(0, P))
            T += dt * (P - (T - T0) / R) / C
            hist.append(T)
        cols.append(hist)
        a.plot(np.arange(3600) * dt / 60, hist, color=c, lw=1.8, label=name)
    NUM["pid_P_only_end"] = cols[0][-1]
    a.axhline(goal, color=SOFT, ls=":")
    a.set(xlabel=t("time, min", "时间，min"), ylabel="°C")
    a.legend(loc="lower right")
    table("pid", ["time_s", "P", "PI", "too_much"], np.arange(3600) * dt, *cols)
    save(fig, "pid")


def magnet():
    """Radius p/(qB) of singly charged ions of 30 keV; radio frequencies of trapped ions."""
    A = np.linspace(1, 250, 250)
    p = np.sqrt(2 * A * U * 30e3 * E)
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 3.9))
    for B, c in ((0.2, AMBER), (0.5, BLUE), (1.0, GREEN)):
        a.plot(A, p / (E * B), color=c, label=f"{B:g} T")
    a.set(xlabel="A", ylabel=t("bending radius, m", "偏转半径，m"))
    a.set_title(t("30 keV, charge 1", "30 keV，电荷数 1"), loc="left", fontsize=11)
    a.legend()
    for B, c in ((1, AMBER), (7, BLUE)):
        b.semilogy(A, E * B / (A * U) / 2 / math.pi, color=c, label=f"{B:g} T")
    b.set(xlabel="A", ylabel=t("cyclotron frequency, Hz", "回旋频率，Hz"))
    b.legend()
    NUM["speed_30keV_A100"] = math.sqrt(2 * 30e3 * E / (100 * U))
    NUM["radius_30keV_A100_0.5T"] = math.sqrt(2 * 100 * U * 30e3 * E) / (E * 0.5)
    NUM["nu_A100_7T"] = E * 7 / (100 * U) / 2 / math.pi
    save(fig, "magnet")


def flight():
    """Time focus: ions start at different places in an extraction field; faster ones catch up at one distance (Wiley and McLaren, one stage: 2s)."""
    s0, field, m = 5e-3, 2e4, 133 * U
    fig, a = plt.subplots(figsize=(8.8, 4))
    acc = E * field / m
    for ds, c in ((-1e-3, BLUE), (0, INK), (1e-3, RED)):
        s = s0 + ds
        t1 = math.sqrt(2 * s / acc)
        v = acc * t1
        tt = np.linspace(0, 2.6e-6, 400)
        x = np.where(tt < t1, 0.5 * acc * tt ** 2 - s, v * (tt - t1))
        a.plot(tt * 1e6, x * 1e3, color=c, label=t(f"start {ds * 1e3:+g} mm", f"起点 {ds * 1e3:+g} mm"))
    v0 = math.sqrt(2 * acc * s0)
    tf = v0 / acc + 2 * s0 / v0
    a.plot(tf * 1e6, 2 * s0 * 1e3, "o", color=GREEN, ms=9)
    a.annotate(t("time focus at 2 × 5 mm", "时间焦点：2 × 5 mm"), (tf * 1e6, 10), (1.5, 26), arrowprops={"arrowstyle": "->", "color": SOFT})
    a.axhline(0, color=SOFT, lw=1)
    a.text(0.02, 1, t("end of the field", "电场边界"), fontsize=9.5, color=SOFT)
    a.set(xlabel="µs", ylabel=t("position, mm", "位置，mm"), ylim=(-7, 45))
    a.legend(loc="upper left")
    save(fig, "flight")


ALL = [nuclides, survival, vacuum, pumpdown, paschen, gauges, einzel, mathieu, rfq, penning, toficr, piicr, isobars, stability, counting,
       cable, digital, pid, magnet, flight]
if __name__ == "__main__":
    FIG.mkdir(exist_ok=True), DATA.mkdir(exist_ok=True)
    old = json.loads((DATA / "numbers.json").read_text()) if (DATA / "numbers.json").exists() else {}
    for LANG in ("en", "zh"):
        for f in ALL:
            if len(sys.argv) < 2 or any(w in f.__name__ for w in sys.argv[1:]):
                f()
    (DATA / "numbers.json").write_text(json.dumps({**old, **NUM}, indent=1, ensure_ascii=False))
    print(json.dumps(NUM, indent=1, ensure_ascii=False))
