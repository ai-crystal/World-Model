# -*- coding: utf-8 -*-
"""第 10 章插图：能力差距、两条规模化路线。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = plt.subplots(figsize=(6.6, 3.6))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    clean(ax, spines=())
    ax.set_xticks([]); ax.set_yticks([])
    rows = [("单步抓取", 2.9, 2.5), ("指令理解", 3.4, 3.0), ("场景泛化", 4.8, 3.2),
            ("灵巧操作", 6.6, 2.2), ("长时任务", 7.8, 2.0)]
    y0 = 8.4
    for i, (nm, need, now) in enumerate(rows):
        y = y0 - i * 1.55
        label(ax, 0.2, y + 0.05, nm, fs=9.0, color=INK, ha="left")
        ax.barh(y - 0.30, need, height=0.32, color="#E9EDF2", edgecolor="none", zorder=2)
        ax.barh(y - 0.75, now, height=0.32, color=BLUE, alpha=0.55, edgecolor="none", zorder=3)
        ax.plot([need, need], [y - 0.95, y - 0.10], color=NAVY, lw=0.8, ls=(0, (3, 2)), zorder=4)
    ax.text(9.9, 9.55, "浅色是任务要求　深色是当前水平", fontsize=8.4, color=MUTED, ha="right")
    ax.text(9.9, 0.55, "长度只表示相对差距", fontsize=7.8, color=FAINT, ha="right")
    save(fig, "10", "fig10-01")


def fig02():
    fig, ax = canvas(7.0, 3.9)
    box(ax, 0.330, 0.760, 0.340, 0.120, "通用具身智能", fc="white", ec=INK, fs=9.6)
    box(ax, 0.070, 0.520, 0.300, 0.130, "更多数据", fc=SOFT[1], ec=BLUE, fs=9.2)
    box(ax, 0.630, 0.520, 0.300, 0.130, "更好的结构", fc=SOFT[2], ec=GREEN, fs=9.2)
    curve_arrow(ax, [(0.440, 0.755), (0.330, 0.660), (0.220, 0.655)], color=MUTED, lw=1.1, ms=9)
    curve_arrow(ax, [(0.560, 0.755), (0.670, 0.660), (0.780, 0.655)], color=MUTED, lw=1.1, ms=9)

    left = ["低成本硬件", "自治采集", "人类视频", "生成数据"]
    for i, t in enumerate(left):
        box(ax, 0.045, 0.385 - i * 0.085, 0.350, 0.070, t, fc="white", ec=BLUE, fs=8.2, lw=0.9)
    right = ["显式几何", "物理先验", "分层控制", "可微仿真"]
    for i, t in enumerate(right):
        box(ax, 0.605, 0.385 - i * 0.085, 0.350, 0.070, t, fc="white", ec=GREEN, fs=8.2, lw=0.9)
    arrow(ax, (0.220, 0.515), (0.220, 0.460), color=BLUE, lw=1.0, ls="--")
    arrow(ax, (0.780, 0.515), (0.780, 0.460), color=GREEN, lw=1.0, ls="--")

    label(ax, 0.220, 0.075, "样本效率低　但天花板高", fs=8.0, color=BLUE)
    label(ax, 0.780, 0.075, "样本效率高　但容易做窄", fs=8.0, color=GREEN)
    label(ax, 0.500, 0.950, "两条路都在往同一个地方走", fs=8.8, color=INK)
    save(fig, "10", "fig10-02")


fig01()
fig02()
