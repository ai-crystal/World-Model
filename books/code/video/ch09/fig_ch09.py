# -*- coding: utf-8 -*-
"""第 9 章新增插图：帧预算切分与反解、键值缓存、误差随步数。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa
from matplotlib.patches import Rectangle


def fig04():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.0),
                             gridspec_kw={"width_ratios": [1.15, 1.0]})
    ax = axes[0]
    parts = [("编码", 3, PURPLE), ("采样 4 步", 40, ACCENT), ("解码", 5, GREEN),
             ("传输", 2, SLATE)]
    x0 = 0.02
    total = sum(p[1] for p in parts)
    for t, v, c in parts:
        w = 0.96 * v / total
        ax.add_patch(Rectangle((x0, 0.42), w, 0.20, facecolor=c, alpha=0.85,
                               edgecolor="white", lw=1.0, zorder=3))
        if w > 0.06:
            label(ax, x0 + w / 2, 0.52, f"{v} ms", fs=8.0, color="white", z=5)
        x0 += w
    label(ax, 0.02, 0.72, "一帧 50 ms 的切分", fs=8.8, color=INK, ha="left")
    label(ax, 0.02, 0.30, "编码 3 · 采样 4×10 · 解码 5 · 传输 2", fs=7.4, color=MUTED,
          ha="left")
    label(ax, 0.02, 0.16, "采样占八成，是唯一有压缩空间的项", fs=7.4, color=ACCENT,
          ha="left")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax2 = axes[1]
    B = np.logspace(10.7, 13.3, 200)
    for N, d, c, nm in [(3e8, 768, GREEN, "0.3B / d=768"),
                        (5e8, 1024, ACCENT, "0.5B / d=1024")]:
        n = (-2 * N + np.sqrt(4 * N ** 2 + 8 * d * B)) / (4 * d)
        ax2.plot(B, n, color=c, lw=1.7, label=nm)
    ax2.set_xscale("log")
    ax2.set_yscale("log")
    ax2.set_xlabel("每步可用浮点量 $B$")
    ax2.set_ylabel("可容纳词元数 $n_{\\max}$")
    ax2.set_xlim(1e10, 2e13)
    ax2.set_ylim(200, 6e4)
    clean(ax2, grid=True, spines=("left", "bottom"))
    ax2.legend(loc="lower right")
    ax2.plot([7.3e12], [7200], "o", color=ACCENT, ms=6, zorder=5,
             markeredgecolor="white", markeredgewidth=1.0)
    ax2.annotate("正文算例\n7.3e12 → 约 7200", xy=(7.3e12, 7200), xytext=(4.2e11, 3.0e4),
                 fontsize=7.4, color=ACCENT,
                 arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=0.8,
                                 shrinkA=3, shrinkB=4))
    ax2.set_title("预算与上下文（对数轴）", fontsize=8.8, color=MUTED, pad=6)
    plt.tight_layout(w_pad=1.4)
    save(fig, "09", "fig09-04")


def fig05():
    fig, ax = plt.subplots(figsize=(6.4, 3.1))
    n = np.logspace(3, 6, 240)
    L, d, b = 32, 2048, 2
    specs = [(1.0, "全头 $G/H=1$", ACCENT),
             (0.25, "分组 $G/H=1/4$", BLUE),
             (0.125, "分组 $G/H=1/8$", GREEN)]
    for scale, nm, c in specs:
        M = 2 * L * n * d * b * scale / 1e9
        ax.plot(n, M, color=c, lw=1.7, label=nm)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.axhline(80, color=FAINT, lw=1.0, ls=(0, (4, 3)))
    ax.text(2.0e5, 112, "80 GB 容量", fontsize=7.4, color=MUTED, ha="right")
    ax.set_xlabel("保留的词元数 $n$（对数轴）")
    ax.set_ylabel("键值缓存（吉字节，对数轴）")
    ax.set_xlim(1e3, 1e6)
    ax.set_ylim(0.1, 1e3)
    clean(ax, grid=True, spines=("left", "bottom"))
    ax.legend(loc="lower right")
    ax.plot([4e4], [10.5], "o", color=ACCENT, ms=6, zorder=5,
            markeredgecolor="white", markeredgewidth=1.0)
    ax.annotate("$n=4$ 万时 10.5 GB", xy=(4e4, 10.5), xytext=(6.0e3, 24),
                fontsize=7.4, color=ACCENT,
                arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=0.8,
                                shrinkA=3, shrinkB=4))
    ax.set_title("上下文越长，缓存按幂律涨", fontsize=9.2, color=INK, pad=8)
    plt.tight_layout()
    save(fig, "09", "fig09-05")


def fig06():
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    K = np.linspace(1, 20, 200)
    e16 = 100 * (0.035 + 0.55 / K)
    e8 = 100 * (0.065 + 1.05 / K)
    ax.axvspan(0.8, 4.2, color=ACCENT, alpha=0.07, zorder=1)
    ax.plot(K, e16, color=GREEN, lw=1.7, label="全精度")
    ax.plot(K, e8, color=ACCENT, lw=1.7, label="八位量化")
    ax.set_xlabel("去噪步数 $K$")
    ax.set_ylabel("相对误差（百分比）")
    ax.set_xlim(0.8, 20)
    ax.set_ylim(0, 40)
    clean(ax, grid=True, spines=("left", "bottom"))
    ax.legend(loc="upper right")
    ax.text(1.15, 37.0, "少步区", fontsize=7.8, color=ACCENT, ha="left")
    ax.text(5.6, 30.0, "四步时，量化模型的误差接近全精度的两倍", fontsize=7.4, color=MUTED)
    ax.set_title("步数越少，量化误差越关不住（示意）", fontsize=9.2, color=INK, pad=8)
    plt.tight_layout()
    save(fig, "09", "fig09-06")


fig04()
fig05()
fig06()
