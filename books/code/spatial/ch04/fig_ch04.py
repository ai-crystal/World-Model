# -*- coding: utf-8 -*-
"""第 4 章插图：两条生成路线、编辑性与一致性的取舍。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.1, 4.2)
    box(ax, 0.012, 0.445, 0.125, 0.135, "提示或图像", fc="white", ec=NAVY, fs=8.6)

    ax.add_patch(Rectangle((0.175, 0.545), 0.79, 0.365, facecolor="#F8FAFC",
                           edgecolor="#E2E8F0", lw=0.8, zorder=1))
    label(ax, 0.190, 0.885, "显式三维路线", fs=9.0, color=BLUE, weight="bold", ha="left", va="top")
    up = ["布局", "几何与外观", "三维场景"]
    ux = [0.195, 0.425, 0.655]; uw = 0.170
    for x, t in zip(ux, up):
        box(ax, x, 0.630, uw, 0.140, t, fc="white", ec=BLUE, fs=8.8)
    for i in range(2):
        arrow(ax, (ux[i] + uw + 0.010, 0.700), (ux[i + 1] - 0.010, 0.700), color=MUTED, lw=1.2)
    for x, t in zip(ux, ["可干预", "可重生成", "可导出 可漫游"]):
        label(ax, x + uw / 2, 0.585, t, fs=7.6, color=ACCENT)

    ax.add_patch(Rectangle((0.175, 0.075), 0.79, 0.365, facecolor="#FDFBFA",
                           edgecolor="#EDE4E0", lw=0.8, zorder=1))
    label(ax, 0.190, 0.415, "视频生成路线", fs=9.0, color=PINK, weight="bold", ha="left", va="top")
    dn = ["动作或相机位姿", "逐帧生成", "隐状态记忆"]
    dx = [0.195, 0.410, 0.625]; dw = 0.160
    for x, t in zip(dx, dn):
        box(ax, x, 0.170, dw, 0.140, t, fc="white", ec=PINK, fs=8.4)
    for i in range(2):
        arrow(ax, (dx[i] + dw + 0.010, 0.240), (dx[i + 1] - 0.010, 0.240), color=MUTED, lw=1.2)
    curve_arrow(ax, [(0.705, 0.168), (0.705, 0.122), (0.275, 0.122), (0.275, 0.168)],
                color=PINK, lw=1.0, ms=8)
    label(ax, 0.490, 0.098, "把上一帧接回去", fs=7.4, color=PINK)

    arrow(ax, (0.140, 0.520), (0.172, 0.660), color=FAINT, lw=1.0, rad=-0.15)
    arrow(ax, (0.140, 0.490), (0.172, 0.280), color=FAINT, lw=1.0, rad=0.15)
    label(ax, 0.080, 0.395, "同一个输入", fs=7.6, color=MUTED)
    save(fig, "04", "fig04-01")


def fig02():
    fig, ax = plt.subplots(figsize=(6.5, 3.9))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    clean(ax, spines=("left", "bottom"))
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel("可编辑性　越往右越能改", fontsize=9.2, color=MUTED, labelpad=7)
    ax.set_ylabel("一致性　越往上越不容易崩", fontsize=9.2, color=MUTED, labelpad=7)
    items = [(2.0, 8.6, "扫描重建", GREEN), (3.4, 6.6, "生成式场景", BLUE),
             (7.9, 3.0, "视频生成", PINK), (6.2, 5.6, "文生三维对象", GOLD)]
    for x, y, nm, c in items:
        ax.scatter([x], [y], s=340, color=c, alpha=0.13, zorder=2)
        ax.scatter([x], [y], s=44, color=c, zorder=3)
        ax.annotate(nm, (x, y), xytext=(0, -24), textcoords="offset points",
                    ha="center", va="top", fontsize=9.2, color=INK)
    ax.text(8.6, 8.4, "又可控\n又一致", fontsize=8.6, color=FAINT, ha="center")
    ax.plot([8.0, 8.0], [8.1, 8.7], color=GRID, lw=0.9, ls=(0, (3, 2)))
    ax.plot([7.6, 8.6], [8.4, 8.4], color=GRID, lw=0.9, ls=(0, (3, 2)))
    label(ax, 5.0, 0.5, "位置只表示倾向　不是评分", fs=7.8, color=FAINT)
    save(fig, "04", "fig04-02")


fig01()
fig02()
