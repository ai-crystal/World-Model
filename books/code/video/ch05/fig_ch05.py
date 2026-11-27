# -*- coding: utf-8 -*-
"""第 5 章新增插图：跨视图几何、轨迹级可控性测法、条件强度权衡。

跑法：python books/code/video/ch05/fig_ch05.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *


# ---------------------------------------------------------------- fig05-03
def fig03():
    """两路相机的极线约束。"""
    fig, ax = canvas(7.2, 3.5)

    # 左：俯视几何
    ax.add_patch(Rectangle((0.03, 0.10), 0.44, 0.80, facecolor="#FCFCFD", edgecolor=GRID, lw=0.8))
    label(ax, 0.25, 0.865, "俯视", fs=8.4, color=MUTED)
    # 自车
    box(ax, 0.055, 0.16, 0.075, 0.11, "", fc=SOFT[0], ec=INK, fs=8)
    label(ax, 0.0925, 0.120, "自车", fs=7.4, color=INK)
    # 两路相机锥
    ax.add_patch(Polygon([(0.13, 0.215), (0.42, 0.42), (0.42, 0.10)], closed=True,
                         facecolor=BLUE, alpha=0.13, edgecolor=BLUE, lw=0.9))
    ax.add_patch(Polygon([(0.13, 0.215), (0.40, 0.60), (0.44, 0.30)], closed=True,
                         facecolor=GREEN, alpha=0.13, edgecolor=GREEN, lw=0.9))
    label(ax, 0.375, 0.30, "前视", fs=7.6, color=BLUE)
    label(ax, 0.385, 0.505, "侧视", fs=7.6, color=GREEN)
    # 点 P
    ax.plot([0.30], [0.30], marker="o", ms=6, color=ACCENT, zorder=6)
    label(ax, 0.312, 0.325, "$P$", fs=9, color=ACCENT, ha="left")
    ax.plot([0.13, 0.30], [0.215, 0.30], color=FAINT, lw=0.8, ls=(0, (3, 2)))
    ax.plot([0.13, 0.30], [0.215, 0.30], color=FAINT, lw=0.8, ls=(0, (3, 2)))

    # 右：两张像平面
    ax.add_patch(Rectangle((0.52, 0.55), 0.44, 0.30, facecolor="white", edgecolor=BLUE, lw=1.0))
    ax.add_patch(Rectangle((0.52, 0.12), 0.44, 0.30, facecolor="white", edgecolor=GREEN, lw=1.0))
    label(ax, 0.545, 0.815, "前视图像", fs=7.8, color=BLUE, ha="left")
    label(ax, 0.545, 0.385, "侧视图像", fs=7.8, color=GREEN, ha="left")

    # 前视中的投影点与极线在侧视中的体现
    ax.plot([0.680], [0.700], marker="o", ms=5, color=ACCENT, zorder=6)
    ax.plot([0.680, 0.735], [0.700, 0.640], color=FAINT, lw=0.7, ls=(0, (2, 2)))
    label(ax, 0.700, 0.730, "$p_i$", fs=8.4, color=ACCENT)

    ax.plot([0.560, 0.930], [0.185, 0.330], color=ACCENT, lw=1.2)
    label(ax, 0.920, 0.345, "极线", fs=8.0, color=ACCENT, ha="right")
    ax.plot([0.780], [0.281], marker="o", ms=5, color=ACCENT, zorder=6)
    label(ax, 0.640, 0.140, "$p_j$ 应当落在极线上", fs=7.6, color=ACCENT, ha="left")
    ax.annotate("", xy=(0.830, 0.330), xytext=(0.878, 0.226),
                arrowprops=dict(arrowstyle="<|-|>", color=MUTED, lw=0.8, mutation_scale=7))
    label(ax, 0.848, 0.222, "偏离即误差", fs=7.2, color=MUTED, ha="left")

    label(ax, 0.52, 0.045, "深度已知时对应点唯一；深度未知时只能落在极线上", fs=7.6,
          color=MUTED, ha="left")
    save(fig, "05", "fig05-03")


# ---------------------------------------------------------------- fig05-04
def fig04():
    """轨迹级可控性的测法。"""
    fig, ax = canvas(7.2, 3.3)

    box(ax, 0.03, 0.50, 0.13, 0.16, "起始帧", fc="#FAFAFA", ec=INK, fs=8.4)
    rows = [(0.80, GREEN, "直行"), (0.66, BLUE, "左偏 2 度"), (0.52, ACCENT, "左偏 5 度")]
    for yy, cc, tt in rows:
        box(ax, 0.21, yy - 0.055, 0.14, 0.105, tt, fc="white", ec=cc, fs=8.0)
        arrow(ax, (0.162, 0.58), (0.208, yy), color=cc, lw=0.9, rad=0.04)
        box(ax, 0.40, yy - 0.055, 0.14, 0.105, "生成未来", fc=SOFT[1], ec=cc, fs=8.0)
        arrow(ax, (0.352, yy), (0.398, yy), color=cc, lw=0.9)
        arrow(ax, (0.542, yy), (0.598, yy), color=cc, lw=0.9)

    box(ax, 0.60, 0.485, 0.14, 0.33, "反推位姿", fc="white", ec=SLATE, fs=7.6)
    box(ax, 0.60, 0.20, 0.14, 0.13, "与给定轨迹比", fc=SOFT[4], ec=ACCENT, fs=7.8)
    box(ax, 0.78, 0.20, 0.19, 0.13, "终点与航向偏差", fc=SOFT[4], ec=ACCENT, fs=7.6)
    arrow(ax, (0.670, 0.482), (0.670, 0.333))
    arrow(ax, (0.742, 0.265), (0.776, 0.265))
    label(ax, 0.875, 0.375, "三条都要过且单调", fs=7.6, color=GREEN, ha="center")
    arrow(ax, (0.885, 0.335), (0.885, 0.338), color=GREEN, lw=0.6)

    label(ax, 0.03, 0.40, "三条候选只差角度", fs=7.6, color=MUTED, ha="left", va="top")
    label(ax, 0.03, 0.34, "位移场应当随之单调", fs=7.6, color=MUTED, ha="left", va="top")
    save(fig, "05", "fig05-04")


# ---------------------------------------------------------------- fig05-05
def fig05():
    """条件强度对保真度与自然度的影响（示意）。"""
    s = np.linspace(1, 14, 300)
    fid = 1 - np.exp(-(s - 1) / 2.6)
    nat = 0.95 - 0.052 * np.clip(s - 6.5, 0, None) ** 1.45
    nat = np.clip(nat, 0.05, 1.0)

    fig, ax = plt.subplots(figsize=(6.4, 3.3))
    ax.plot(s, fid, color=BLUE, lw=1.7)
    ax.plot(s, nat, color=ACCENT, lw=1.7)
    ax.annotate("轨迹保真度", xy=(9.0, 1 - np.exp(-8 / 2.6)), xytext=(0, 12),
                textcoords="offset points", fontsize=8.4, color=BLUE, ha="center")
    ax.annotate("自然度", xy=(11.0, 0.95 - 0.052 * 4.5 ** 1.45), xytext=(-6, -16),
                textcoords="offset points", fontsize=8.4, color=ACCENT, ha="right")

    lo, hi = 4.8, 8.6
    ax.axvspan(lo, hi, color=SOFT[4], zorder=0)
    label(ax, (lo + hi) / 2, 0.10, "可用区间", fs=8.0, color=GOLD)

    ax.set_xlabel("条件强度 $s$")
    ax.set_ylabel("指标（示意）")
    ax.set_xlim(1, 14)
    ax.set_ylim(0, 1.08)
    clean(ax, grid=True)
    ax.grid(True, which="major", color=GRID, lw=0.7)
    save(fig, "05", "fig05-05")


if __name__ == "__main__":
    fig03()
    fig04()
    fig05()
