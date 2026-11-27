# -*- coding: utf-8 -*-
"""第 8 章新增插图：FVD 链条与偏置、样本量与可分辨差异、评测单位下降。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa
from matplotlib.patches import Rectangle

def fig03():
    fig, ax = canvas(7.2, 3.4)
    for y, src in ((0.790, "真实视频"), (0.470, "生成视频")):
        box(ax, 0.030, y - 0.075, 0.200, 0.150, src, fc="white", ec=INK, fs=8.6)
        box(ax, 0.268, y - 0.075, 0.200, 0.150, "特征提取器", fc="white", ec=PURPLE, fs=8.4)
        box(ax, 0.506, y - 0.075, 0.170, 0.150, "高斯拟合", fc="white", ec=PURPLE, fs=8.4)
        arrow(ax, (0.232, y), (0.266, y), color=FAINT, lw=1.0)
        arrow(ax, (0.470, y), (0.504, y), color=FAINT, lw=1.0)
        arrow(ax, (0.678, y), (0.760, y), color=FAINT, lw=1.0)
    box(ax, 0.762, 0.395, 0.196, 0.470, "距离", fc="#FDF2E9", ec=ACCENT, fs=9.0)
    label(ax, 0.368, 0.630, "同一组参数、同一输入规格", fs=7.4, color=MUTED)

    label(ax, 0.500, 0.310, "三个偏置源", fs=8.2, color=INK)
    boxes = [("提取器", "只看得到它学过的特征\n运动细节常被平均", PURPLE, 0.030),
             ("样本量", "协方差估计有偏\n小样本系统性偏高", BLUE, 0.352),
             ("输入规格", "分辨率、帧率、缩放的差异\n会被算进距离", ACCENT, 0.674)]
    for t, d, c, x in boxes:
        box(ax, x, 0.050, 0.296, 0.180, "", fc="white", ec=c)
        label(ax, x + 0.148, 0.190, t, fs=8.2, color=c, weight="bold")
        label(ax, x + 0.148, 0.115, d, fs=7.2, color=INK)
    save(fig, "08", "fig08-03")
    plt.close(fig)


def fig04():
    fig, ax = plt.subplots(figsize=(6.4, 3.1))
    n = np.logspace(np.log10(200), np.log10(20000), 200)
    half = 1.96 * np.sqrt(0.25 / n)
    OFFS = {500: (1.18, 2.4), 2000: (1.12, 2.2), 8000: (0.50, 3.4)}
    ax.plot(n, half * 100, color=ACCENT, lw=1.7)
    for x in (500, 2000, 8000):
        h = 1.96 * np.sqrt(0.25 / x) * 100
        ax.plot([x], [h], "o", color=ACCENT, ms=5, zorder=4)
        fx, fy = OFFS[x]
        ax.annotate(f"{x} 对\n$\\pm${h:.1f}", xy=(x, h), xytext=(x * fx, h * fy),
                    fontsize=7.4, color=MUTED,
                    arrowprops=dict(arrowstyle="-", color=FAINT, lw=0.7,
                                    shrinkA=2, shrinkB=3))
    ax.axhline(3.0, color=GREEN, lw=1.0, ls=(0, (4, 3)))
    ax.text(230, 3.4, "3 个百分点的目标精度", fontsize=7.4, color=GREEN)
    ax.set_xscale("log")
    ax.set_xlabel("成对比较的对局数 $n$（对数轴）")
    ax.set_ylabel("九成五置信半宽（百分点）")
    ax.set_xlim(200, 20000)
    ax.set_ylim(0, 8.5)
    clean(ax, grid=True, spines=("left", "bottom"))
    ax.set_title("样本量决定能分辨多小的差异", fontsize=9.4, color=INK, pad=8)
    plt.tight_layout()
    save(fig, "08", "fig08-04")


def fig05():
    fig, ax = canvas(7.2, 2.5)
    y = 0.600
    ax.plot([0.060, 0.940], [y, y], color=GRID, lw=1.4, zorder=1)
    for xa in (0.330, 0.670):
        arrow(ax, (xa - 0.022, y), (xa + 0.022, y), color=MUTED, lw=1.2, ms=10, z=2)
    stages = [(0.160, "整段视频总分", "一个数，看不出坏在哪", "便宜、覆盖广", ACCENT),
              (0.500, "分维度得分", "能定位到维度", "维度会打架", BLUE),
              (0.840, "单条可判定断言", "对错分明，可诊断", "要人写，盖不全", GREEN)]
    for x, t, d, cost, c in stages:
        ax.scatter([x], [y], s=110, color=c, zorder=4, edgecolor="white", linewidth=1.2)
        label(ax, x, y + 0.140, t, fs=9.2, color=c, weight="bold")
        label(ax, x, y - 0.100, d, fs=7.8, color=INK)
        label(ax, x, y - 0.175, cost, fs=7.4, color=MUTED)
    label(ax, 0.500, 0.925, "评测单位越小，噪声越低，覆盖越窄", fs=8.6, color=INK)
    label(ax, 0.940, 0.320, "现有基准往右移", fs=7.6, color=ACCENT, ha="right")
    frame_note(ax, "评测单位与判据强度的取舍")
    save(fig, "08", "fig08-05")
    plt.close(fig)

fig03()
fig04()
fig05()
