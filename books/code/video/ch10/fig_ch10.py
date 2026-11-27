# -*- coding: utf-8 -*-
"""第 10 章新增插图：六类失败的探针、配对干预实验。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa
from matplotlib.patches import Rectangle, Circle


def fig03():
    fig, ax = canvas(7.2, 3.2)
    cards = [
        ("恒存", "遮挡 $k$ 帧后移开", "重现位置偏差\n随 $k$ 抬头的位置", ACCENT),
        ("遮挡", "两人交错", "边界像素错误\n穿透帧数", BLUE),
        ("因果", "只改动作方向", "变化方向一致率\n随机为五成", PURPLE),
        ("计数", "要求 $1\\!-\\!10$ 个物体", "数量误差\n位置分散度", GREEN),
        ("长时", "走长路再返回", "返回后物体\n数量与属性", TEAL),
        ("符号", "指定招牌文字", "字符级准确率\n已知短板", PINK),
    ]
    w, h = 0.300, 0.225
    xs = [0.028, 0.350, 0.672]
    ys = [0.690, 0.420, 0.150]
    for i, (t, act, obs, c) in enumerate(cards):
        x, y = xs[i % 3], ys[i // 3]
        box(ax, x, y, w, h, "", fc="white", ec=c)
        ax.add_patch(Rectangle((x, y + h - 0.052), w, 0.052, facecolor=c, edgecolor="none",
                               alpha=0.13, zorder=4))
        label(ax, x + 0.016, y + h - 0.026, t, fs=9.0, color=c, ha="left", weight="bold")
        label(ax, x + w / 2, y + 0.132, act, fs=7.6, color=INK)
        label(ax, x + w / 2, y + 0.052, obs, fs=7.2, color=MUTED)
    label(ax, 0.500, 0.960, "六类失败与各自的探针", fs=9.2, color=INK)
    fig.subplots_adjust(left=0.008, right=0.992, bottom=0.008, top=0.992)
    ax.set_ylim(0.395, 0.985)
    ax.set_xlim(0.010, 0.990)
    save(fig, "10", "fig10-03")
    plt.close(fig)


def fig04():
    fig, ax = canvas(7.2, 3.2)
    box(ax, 0.330, 0.800, 0.340, 0.130, "初始状态（首帧 + 同一种子）", fc="#F9FAFB", ec=INK, fs=8.2)
    box(ax, 0.075, 0.545, 0.255, 0.125, "动作 $a_0$：轻推", fc="white", ec=BLUE, fs=8.2)
    box(ax, 0.670, 0.545, 0.255, 0.125, "动作 $a_1$：重推", fc="white", ec=ACCENT, fs=8.2)
    arrow(ax, (0.420, 0.796), (0.258, 0.674), color=FAINT, lw=1.0)
    arrow(ax, (0.580, 0.796), (0.742, 0.674), color=FAINT, lw=1.0)

    for x0, c in ((0.075, BLUE), (0.670, ACCENT)):
        for i in range(3):
            x = x0 + 0.014 + i * 0.082
            ax.add_patch(Rectangle((x, 0.330), 0.064, 0.110, facecolor=c, alpha=0.14,
                                   edgecolor=c, lw=0.8, zorder=3))
            arrow(ax, (x + 0.032, 0.541), (x + 0.032, 0.444), color=FAINT, lw=0.8, ms=6)

    bracket(ax, 0.080, 0.330, 0.292, "", color=BLUE, fs=7.6, dy=-0.044)
    label(ax, 0.080, 0.252, "分布 $P_0$", fs=7.6, color=BLUE, ha="left")
    bracket(ax, 0.670, 0.920, 0.292, "", color=ACCENT, fs=7.6, dy=-0.044)
    label(ax, 0.920, 0.252, "分布 $P_1$", fs=7.6, color=ACCENT, ha="right")

    box(ax, 0.075, 0.045, 0.842, 0.095, "$\\tau$ = 两个分布之差，就是干预效应", fc="#FFFBEB",
        ec=GOLD, fs=8.6)
    arrow(ax, (0.205, 0.288), (0.205, 0.146), color=BLUE, lw=1.0)
    arrow(ax, (0.795, 0.288), (0.795, 0.146), color=ACCENT, lw=1.0)
    label(ax, 0.500, 0.720, "只改一个动作参数，其余全部固定", fs=7.8, color=MUTED)
    save(fig, "10", "fig10-04")
    plt.close(fig)


fig03()
fig04()
