# -*- coding: utf-8 -*-
"""第 4 章插图：掩码方式对比 / I-JEPA 的两条路径。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa

N = 14


def _grid(ax, x0, y0, w, h, cells_target, color=ACCENT, ctx_color="#F3F4F6"):
    cw, ch = w / N, h / N
    ax.add_patch(Rectangle((x0, y0), w, h, facecolor=ctx_color, edgecolor="#D1D5DB",
                           lw=0.6, zorder=1))
    for (i, j) in cells_target:
        ax.add_patch(Rectangle((x0 + i * cw, y0 + j * ch), cw, ch, facecolor=color,
                               edgecolor="none", alpha=0.85, zorder=2))
    grid(ax, x0, y0, w, h, N, N, color="#D1D5DB", lw=0.5)


def fig1():
    fig, ax = canvas(7.0, 3.5)

    # 左：四块
    blocks = [(1, 2, 4, 5), (8, 1, 4, 4), (4, 9, 5, 3), (10, 9, 3, 4)]
    cells = []
    for (i0, j0, wi, hi) in blocks:
        for i in range(i0, i0 + wi):
            for j in range(j0, j0 + hi):
                if i < N and j < N:
                    cells.append((i, j))
    _grid(ax, 0.045, 0.180, 0.260, 0.640, cells)
    label(ax, 0.175, 0.105, "目标块 ×4　占一半以上", fs=8.6, color=ACCENT)
    ax.annotate("上下文", xy=(0.070, 0.760), xytext=(0.075, 0.865), fontsize=8.2,
                color=MUTED, ha="left",
                arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=0.8))
    label(ax, 0.175, 0.045, "多块掩码", fs=9.4, color=NAVY, weight="bold")

    # 右：单块
    cells2 = []
    for i in range(4, 10):
        for j in range(4, 10):
            cells2.append((i, j))
    _grid(ax, 0.560, 0.180, 0.260, 0.640, cells2, color="#C7CBD1")
    label(ax, 0.690, 0.105, "目标块 ×1　被上下文完全包围", fs=8.6, color=SLATE)
    label(ax, 0.690, 0.045, "单块掩码", fs=9.4, color=NAVY, weight="bold")

    # 中间说明
    ax.annotate("", xy=(0.545, 0.500), xytext=(0.330, 0.500),
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=1.2))
    label(ax, 0.437, 0.535, "换一种挖法", fs=8.2, color=MUTED)
    label(ax, 0.437, 0.330, "每块都被邻居包围", fs=8.0, color=MUTED)
    label(ax, 0.437, 0.275, "靠插值可解", fs=8.0, color=MUTED)

    save(fig, "04", "fig04-01")


def fig2():
    fig, ax = canvas(7.0, 3.9)

    # 上下文一路
    box(ax, 0.020, 0.700, 0.110, 0.110, "上下文块", fc="#F3F4F6", ec=SLATE, fs=7.8)
    arrow(ax, (0.132, 0.755), (0.168, 0.755), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    box(ax, 0.170, 0.700, 0.125, 0.110, "编码器 ViT", fc="white", ec=MUTED, fs=8.4)
    arrow(ax, (0.297, 0.755), (0.333, 0.755), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    ax.add_patch(Rectangle((0.335, 0.706), 0.115, 0.098, facecolor="#EEF2FF",
                           edgecolor=BLUE, lw=1.0, zorder=3))
    label(ax, 0.3925, 0.755, "上下文\n表征", fs=7.8, color=BLUE)
    arrow(ax, (0.452, 0.755), (0.492, 0.755), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    box(ax, 0.495, 0.700, 0.135, 0.110, "预测器\n（窄 ViT）", fc="white", ec=ACCENT, fs=8.0)
    arrow(ax, (0.632, 0.755), (0.672, 0.755), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    ax.add_patch(Rectangle((0.675, 0.706), 0.130, 0.098, facecolor="#EEF2FF",
                           edgecolor=BLUE, lw=1.0, zorder=3))
    label(ax, 0.740, 0.755, "预测的\n目标表征", fs=7.8, color=BLUE)

    # 目标位置编码
    box(ax, 0.495, 0.545, 0.135, 0.085, "目标位置编码", fc="#FFFBEB", ec=GOLD, fs=7.6)
    arrow(ax, (0.5625, 0.632), (0.5625, 0.696), color=GOLD, lw=1.0, shrinkA=1, shrinkB=1)

    # 目标一路
    box(ax, 0.020, 0.230, 0.110, 0.110, "完整图像", fc="#F3F4F6", ec=SLATE, fs=7.8)
    arrow(ax, (0.132, 0.285), (0.168, 0.285), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    box(ax, 0.170, 0.230, 0.125, 0.110, "目标编码器", fc="#F5F3FF", ec=PURPLE, fs=7.8)
    arrow(ax, (0.297, 0.285), (0.333, 0.285), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    ax.add_patch(Rectangle((0.335, 0.236), 0.115, 0.098, facecolor="#F5F3FF",
                           edgecolor=PURPLE, lw=1.0, zorder=3))
    label(ax, 0.3925, 0.285, "目标块的\n真实表征", fs=7.4, color=PURPLE)

    # 动量
    arrow(ax, (0.2325, 0.696), (0.2325, 0.344), color=PURPLE, lw=1.0, ls=(0, (1, 2.2)),
          shrinkA=1, shrinkB=1, ms=6)
    label(ax, 0.2205, 0.520, "动量拷贝", fs=7.4, color=PURPLE, ha="right")

    # 损失
    box(ax, 0.700, 0.400, 0.115, 0.100, "损失", fc="white", ec=INK, fs=8.8)
    arrow(ax, (0.740, 0.702), (0.752, 0.504), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    arrow(ax, (0.452, 0.262), (0.697, 0.432), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)

    ax.add_patch(Circle((0.610, 0.360), 0.012, facecolor="white", edgecolor=ACCENT,
                        lw=1.0, zorder=6))
    ax.plot([0.602, 0.618], [0.352, 0.368], color=ACCENT, lw=1.0, zorder=7)
    label(ax, 0.600, 0.308, "停止梯度", fs=7.4, color=ACCENT)

    arrow(ax, (0.735, 0.504), (0.655, 0.700), color=ACCENT, lw=1.1, ls=(0, (3, 2)),
          shrinkA=1, shrinkB=1)
    label(ax, 0.755, 0.610, "梯度", fs=7.4, color=ACCENT, ha="left")
    save(fig, "04", "fig04-02")


if __name__ == "__main__":
    fig1()
    fig2()
