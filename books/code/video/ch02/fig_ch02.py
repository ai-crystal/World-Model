# -*- coding: utf-8 -*-
"""第 2 章新增插图：词元预算、两种解释的分歧、训练算力等值线。

跑法：python books/code/video/ch02/fig_ch02.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *


# ---------------------------------------------------------------- fig02-02
def fig03():
    """五个时长下三种规格的词元数，附两条单卡门槛。"""
    secs = [1, 4, 15, 30, 60]
    names = ["1 秒", "4 秒", "15 秒", "30 秒", "60 秒"]
    sets = [("720p，时压 8", 10800, BLUE),
            ("1080p，时压 16", 12150, GREEN),
            ("1080p，时压 8", 24300, ACCENT)]

    fig, ax = plt.subplots(figsize=(6.8, 3.7))
    x = np.arange(len(secs))
    w = 0.26
    for i, (name, f, c) in enumerate(sets):
        vals = [f * s for s in secs]
        ax.bar(x + (i - 1) * w, vals, w * 0.92, color=c, label=name, zorder=3)

    for yy, lab, va, dy in [(8e4, "全注意力一步能跑完", "bottom", 1.08),
                            (6.2e5, "自回归缓存 80 GB 能装下", "top", 0.93)]:
        ax.plot([-0.55, len(secs) - 0.45], [yy, yy], color=PINK, lw=0.9,
                ls=(0, (5, 2)), zorder=4)
        ax.text(-0.48, yy * dy, lab, fontsize=7.8, color=PINK, ha="left", va=va, zorder=6)

    ax.set_yscale("log")
    ax.set_ylim(1e3, 8e6)
    ax.set_xticks(x)
    ax.set_xticklabels(names)
    ax.set_xlim(-0.6, len(secs) - 0.4)
    ax.set_xlabel("片段时长")
    ax.set_ylabel("词元数（对数轴）")
    clean(ax, grid=True)
    ax.grid(True, which="major", color=GRID, lw=0.7)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.16), fontsize=8.4, ncol=3)
    save(fig, "02", "fig02-02")


# ---------------------------------------------------------------- fig02-04
def fig04():
    """两种解释在不同分布偏移下的表现（示意）。"""
    x = np.linspace(0, 1, 300)
    memo = 0.92 - 0.80 / (1 + np.exp(-(x - 0.42) * 18))
    rule = 0.90 - 0.42 * x ** 1.35
    partial = 0.90 - 0.62 * x ** 1.05

    fig, ax = plt.subplots(figsize=(6.6, 3.5))
    ax.axvspan(0, 0.35, color=SOFT[0], zorder=0)
    ax.plot(x, memo, color=ACCENT, lw=1.8)
    ax.plot(x, rule, color=BLUE, lw=1.8)
    ax.plot(x, partial, color=GREEN, lw=1.4, ls=(0, (5, 2)))

    ax.annotate("记忆型解释", xy=(0.78, memo[234]), xytext=(0, 16),
                textcoords="offset points", fontsize=8.4, color=ACCENT, ha="center")
    ax.annotate("规则型解释", xy=(0.78, rule[234]), xytext=(0, 14),
                textcoords="offset points", fontsize=8.4, color=BLUE, ha="center")
    ax.annotate("混合", xy=(0.58, partial[174]), xytext=(-6, -14),
                textcoords="offset points", fontsize=8.2, color=GREEN, ha="right")

    ax.text(0.03, 0.05, "阴影区是训练分布内，现有演示与基准几乎都落在这里", fontsize=7.8,
            color=MUTED, transform=ax.transAxes, va="bottom")
    ax.set_xlabel("与训练分布的偏离程度")
    ax.set_ylabel("干预下的正确率（示意）")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    clean(ax, grid=True)
    ax.grid(True, which="major", color=GRID, lw=0.7)
    ax.text(0.985, 0.04, "曲线形状是示意的，不是实测", transform=ax.transAxes,
            fontsize=7.4, color=FAINT, ha="right", va="bottom")
    save(fig, "02", "fig02-04")


# ---------------------------------------------------------------- fig02-03
def fig05():
    """训练算力 6ND 的等值线。"""
    N = np.logspace(8, 12.3, 400)
    D = np.logspace(9, 14, 400)
    NN, DD = np.meshgrid(N, D)
    C = 6 * NN * DD

    fig, ax = plt.subplots(figsize=(6.6, 3.9))
    levels = [1e21, 1e23]
    cs = ax.contour(NN, DD, C, levels=levels, colors=[FAINT], linewidths=0.9, zorder=1)
    ax.clabel(cs, fmt=lambda v: "$10^{%d}$" % round(np.log10(v)), fontsize=7.4,
              inline=True, inline_spacing=5,
              manual=[(3e9, 5.6e10), (3e10, 5.6e11)])

    budget = 4e18 * 30 * 86400
    xb = np.array([1e8, 1e12])
    ax.plot(xb, budget / (6 * xb), color=ACCENT, lw=1.5, ls=(0, (6, 2)), zorder=4)
    ax.annotate("一万张卡跑三十天",
                xy=(1.5e10, budget / (6 * 1.5e10)), xytext=(2.2e9, 2.6e13),
                textcoords="data", fontsize=8.0, color=ACCENT,
                ha="left", va="bottom",
                arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.8))

    ax.axvline(1e12, color=MUTED, lw=0.9, ls=(0, (3, 3)), zorder=2)
    ax.text(8.2e11, 6.0e9, "三年视频折算的词元数", fontsize=7.8, color=MUTED,
            va="bottom", ha="right")

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(1e8, 8e12)
    ax.set_ylim(1e9, 2e14)
    ax.set_xlabel("参数量 $N$（对数轴）")
    ax.set_ylabel("训练词元数 $D$（对数轴）")
    clean(ax, grid=True)

    ax.plot([3e10], [1e12], marker="o", ms=5, color=INK, zorder=6)
    ax.annotate("30B 参数、$10^{12}$ 词元", xy=(3e10, 1e12), xytext=(10, -16),
                textcoords="offset points", fontsize=8.0, color=INK, ha="left")
    save(fig, "02", "fig02-03")


if __name__ == "__main__":
    fig03()
    fig04()
    fig05()
