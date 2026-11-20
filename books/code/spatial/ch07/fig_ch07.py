# -*- coding: utf-8 -*-
"""第 7 章插图：三种接线方式、推演与打分循环。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.1, 3.2)
    W, H = 0.300, 0.68
    xs = [0.015, 0.350, 0.685]
    ys = 0.170
    titles = ["在环　每一拍都用", "在旁　只在训练时用", "在里　当成训练场"]
    cols = [ACCENT, TEAL, PURPLE]
    for x, t, c in zip(xs, titles, cols):
        ax.add_patch(Rectangle((x, ys), W, H, facecolor="#FCFCFD", edgecolor="#E5E7EB", lw=0.8, zorder=1))
        label(ax, x + 0.014, ys + H - 0.018, t, fs=8.2, color=c, weight="bold", ha="left", va="top")

    # A 在环
    x = xs[0]
    box(ax, x + 0.012, 0.575, 0.095, 0.105, "策略", fc="white", ec=ACCENT, fs=8.2)
    box(ax, x + 0.185, 0.575, 0.100, 0.105, "世界模型", fc="white", ec=ACCENT, fs=7.6)
    box(ax, x + 0.095, 0.330, 0.105, 0.105, "环境", fc="white", ec=NAVY, fs=8.2)
    arrow(ax, (x + 0.109, 0.648), (x + 0.182, 0.648), color=MUTED, lw=1.0)
    arrow(ax, (x + 0.182, 0.608), (x + 0.109, 0.608), color=MUTED, lw=1.0)
    arrow(ax, (x + 0.062, 0.572), (x + 0.062, 0.440), color=ACCENT, lw=1.0)
    arrow(ax, (x + 0.198, 0.440), (x + 0.198, 0.572), color=NAVY, lw=1.0, ls=":")
    label(ax, x + 0.212, 0.505, "观测", fs=6.8, color=NAVY, ha="left")
    label(ax, x + 0.150, 0.265, "每一拍都要算", fs=7.2, color=FAINT)

    # B 在旁
    x = xs[1]
    box(ax, x + 0.088, 0.650, 0.125, 0.095, "世界模型", fc="white", ec=TEAL, fs=7.6)
    box(ax, x + 0.088, 0.450, 0.125, 0.095, "策略", fc="white", ec=TEAL, fs=8.2)
    box(ax, x + 0.088, 0.320, 0.125, 0.080, "合成数据", fc=SOFT[2], ec=TEAL, fs=7.4)
    arrow(ax, (x + 0.150, 0.647), (x + 0.150, 0.548), color=TEAL, lw=1.0, ls="--")
    label(ax, x + 0.162, 0.600, "生成", fs=6.8, color=TEAL, ha="left")
    arrow(ax, (x + 0.150, 0.447), (x + 0.150, 0.403), color=TEAL, lw=1.0, ls="--")
    label(ax, x + 0.162, 0.425, "训练", fs=6.8, color=TEAL, ha="left")
    label(ax, x + 0.150, 0.265, "不参与实时决策", fs=7.2, color=FAINT)

    # C 在里
    x = xs[2]
    ax.add_patch(Rectangle((x + 0.018, 0.408), 0.200, 0.330, facecolor=SOFT[3],
                           edgecolor=PURPLE, lw=0.9, zorder=2))
    box(ax, x + 0.030, 0.570, 0.085, 0.090, "想象", fc="white", ec=PURPLE, fs=7.4)
    box(ax, x + 0.125, 0.570, 0.082, 0.090, "策略", fc="white", ec=PURPLE, fs=7.4)
    box(ax, x + 0.030, 0.435, 0.085, 0.085, "试错", fc="white", ec=PURPLE, fs=7.4)
    arrow(ax, (x + 0.117, 0.615), (x + 0.123, 0.615), color=MUTED, lw=0.9)
    arrow(ax, (x + 0.073, 0.567), (x + 0.073, 0.523), color=MUTED, lw=0.9)
    arrow(ax, (x + 0.152, 0.523), (x + 0.152, 0.567), color=MUTED, lw=0.9, ls=":")
    box(ax, x + 0.092, 0.300, 0.110, 0.075, "真机", fc="white", ec=NAVY, fs=7.6)
    arrow(ax, (x + 0.147, 0.404), (x + 0.147, 0.380), color=PURPLE, lw=1.0)
    label(ax, x + 0.150, 0.248, "学好再搬出去", fs=7.2, color=FAINT)
    save(fig, "07", "fig07-01")


def fig02():
    fig, ax = canvas(7.1, 3.8)
    box(ax, 0.020, 0.480, 0.115, 0.130, "当前观测", fc="white", ec=NAVY, fs=8.4)
    box(ax, 0.020, 0.100, 0.115, 0.130, "执行第一步", fc="white", ec=ACCENT, fs=8.2)

    ys = [0.700, 0.430, 0.160]
    names = ["候选一", "候选二", "候选三"]
    scores = ["0.81", "0.64", "0.22"]
    for i, (y, nm, sc) in enumerate(zip(ys, names, scores)):
        arrow(ax, (0.140, 0.545), (0.190, y + 0.065), color=MUTED, lw=1.0)
        box(ax, 0.195, y, 0.100, 0.130, nm, fc="white", ec=MUTED, fs=8.0)
        box(ax, 0.330, y, 0.175, 0.130, "", fc="#FBFCFD", ec="#E2E8F0", fs=8.0)
        for k in range(5):
            ax.add_patch(Rectangle((0.340 + k * 0.032, y + 0.032), 0.024, 0.066,
                                   facecolor=SOFT[1] if k < 4 else SOFT[4],
                                   edgecolor=BLUE if k < 4 else GOLD, lw=0.5, zorder=4))
        arrow(ax, (0.298, y + 0.065), (0.327, y + 0.065), color=FAINT, lw=1.0)
        arrow(ax, (0.508, y + 0.065), (0.545, y + 0.065), color=FAINT, lw=1.0)
        box(ax, 0.550, y + 0.025, 0.070, 0.080, sc, fc="white", ec=GOLD, fs=8.4)
    label(ax, 0.4175, 0.865, "每条候选往下想五步", fs=8.4, color=INK)
    label(ax, 0.585, 0.865, "打分", fs=8.4, color=GOLD)

    box(ax, 0.680, 0.430, 0.165, 0.170, "取最小" + chr(10) + "只执行一步", fc=SOFT[2], ec=GREEN, fs=8.4)
    arrow(ax, (0.622, 0.735), (0.700, 0.605), color=GREEN, lw=1.2)
    curve_arrow(ax, [(0.7625, 0.425), (0.7625, 0.045), (0.0775, 0.045), (0.0775, 0.098)],
                color=GREEN, lw=1.1, ms=9)
    label(ax, 0.470, 0.072, "丢掉其余　下一拍重新采样", fs=7.6, color=GREEN)
    save(fig, "07", "fig07-02")


fig01()
fig02()
