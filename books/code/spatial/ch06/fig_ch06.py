# -*- coding: utf-8 -*-
"""第 6 章插图：三种输出结构、动作表示的取舍、双系统。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.1, 4.4)
    bands = [
        (0.700, "RT-2", PINK, ["图像 指令", "共享词表", "动作词元"], "离散 每维 256 格"),
        (0.400, "OpenVLA", BLUE, ["双视觉编码器", "Llama 2 骨干", "词元头"], "离散 每维 256 格"),
        (0.100, "π0", GREEN, ["视觉语言骨干", "动作专家", "连续动作块"], "流匹配 十步一输出"),
    ]
    for y0, name, c, boxes, tail in bands:
        ax.add_patch(Rectangle((0.015, y0), 0.97, 0.215, facecolor="#FCFCFD",
                               edgecolor="#EDEFF2", lw=0.8, zorder=1))
        label(ax, 0.030, y0 + 0.190, name, fs=9.4, color=c, weight="bold", ha="left")
        xs = [0.120, 0.350, 0.580]
        for x, t in zip(xs, boxes):
            box(ax, x, y0 + 0.045, 0.180, 0.115, t, fc="white", ec=c, fs=8.6)
        for i in range(2):
            arrow(ax, (xs[i] + 0.183, y0 + 0.1025), (xs[i + 1] - 0.003, y0 + 0.1025),
                  color=MUTED, lw=1.1)
        arrow(ax, (0.763, y0 + 0.1025), (0.790, y0 + 0.1025), color=c, lw=1.2)
        label(ax, 0.797, y0 + 0.1025, tail, fs=7.8, color=MUTED, ha="left")
    save(fig, "06", "fig06-01")


def fig02():
    fig, ax = plt.subplots(figsize=(6.5, 3.9))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    clean(ax, spines=("left", "bottom"))
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel("控制频率　越往右越快", fontsize=9.2, color=MUTED, labelpad=7)
    ax.set_ylabel("动作的精细与多模态　越往上越强", fontsize=9.2, color=MUTED, labelpad=7)
    items = [(2.6, 5.4, "离散词元", PINK), (6.4, 3.2, "连续回归", GOLD),
             (6.9, 8.2, "扩散与流匹配", GREEN)]
    for x, y, nm, c in items:
        ax.scatter([x], [y], s=360, color=c, alpha=0.14, zorder=2)
        ax.scatter([x], [y], s=46, color=c, zorder=3)
        ax.annotate(nm, (x, y), xytext=(0, -24), textcoords="offset points",
                    ha="center", va="top", fontsize=9.2, color=INK)
    ax.annotate("回归在这里吃亏\n平均出来的动作不可行", xy=(6.4, 3.2), xytext=(2.4, 1.8),
                fontsize=8.0, color=MUTED,
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.9,
                                connectionstyle="arc3,rad=0.2"))
    label(ax, 5.0, 9.5, "位置只表示倾向　不是评分", fs=8.0, color=FAINT)
    save(fig, "06", "fig06-02")


def fig03():
    fig, ax = canvas(7.1, 4.0)
    ax.add_patch(Rectangle((0.150, 0.620), 0.810, 0.300, facecolor="#F8FAFC",
                           edgecolor="#E2E8F0", lw=0.8, zorder=1))
    label(ax, 0.165, 0.895, "系统二　慢　低频", fs=9.2, color=BLUE, weight="bold", ha="left", va="top")
    for x, t in ((0.185, "图像与指令"), (0.400, "视觉语言模型"), (0.640, "子任务与条件")):
        box(ax, x, 0.680, 0.170, 0.130, t, fc="white", ec=BLUE, fs=8.4)
    for x0, x1 in ((0.358, 0.397), (0.573, 0.637)):
        arrow(ax, (x0, 0.745), (x1, 0.745), color=MUTED, lw=1.1)

    ax.add_patch(Rectangle((0.150, 0.120), 0.810, 0.300, facecolor="#FDFBF8",
                           edgecolor="#EFE6DA", lw=0.8, zorder=1))
    label(ax, 0.940, 0.395, "系统一　快　高频", fs=9.2, color=ACCENT, weight="bold", ha="right", va="top")
    for x, t in ((0.185, "条件向量"), (0.400, "扩散动作头"), (0.640, "动作块")):
        box(ax, x, 0.180, 0.170, 0.130, t, fc="white", ec=ACCENT, fs=8.4)
    for x0, x1 in ((0.358, 0.397), (0.573, 0.637)):
        arrow(ax, (x0, 0.245), (x1, 0.245), color=MUTED, lw=1.1)

    curve_arrow(ax, [(0.725, 0.672), (0.725, 0.520), (0.270, 0.520), (0.270, 0.318)],
                color=GOLD, lw=1.2, ms=9)
    label(ax, 0.500, 0.480, "子任务变成条件向量", fs=7.8, color=GOLD)

    curve_arrow(ax, [(0.812, 0.245), (0.905, 0.245), (0.905, 0.745), (0.812, 0.745)],
                color=NAVY, lw=1.0, ls=":", ms=8)
    label(ax, 0.918, 0.480, "结果回送", fs=7.8, color=NAVY, rot=90)
    label(ax, 0.50, 0.052, "两层用不同的时钟　接口只传结果不传细节", fs=8.4, color=MUTED)
    save(fig, "06", "fig06-03")


fig01()
fig02()
fig03()
