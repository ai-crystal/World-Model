# -*- coding: utf-8 -*-
"""第 7 章插图：五种三维表示；前馈重建流程；具身系统的分层。"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, axes = plt.subplots(1, 5, figsize=(7.2, 2.3))
    rng = np.random.default_rng(5)
    for a in axes:
        a.set_xlim(0, 1)
        a.set_ylim(0, 1)
        a.set_aspect("equal")
        a.axis("off")

    # 点云
    a = axes[0]
    th = rng.uniform(0, 2 * np.pi, 320)
    ph = np.arccos(rng.uniform(-1, 1, 320))
    x = 0.5 + 0.28 * np.sin(ph) * np.cos(th)
    y = 0.5 + 0.28 * np.cos(ph)
    a.scatter(x, y, s=4, color=SLATE, alpha=0.75, linewidths=0)
    label(a, 0.5, 0.06, "点云", fs=8.4, color=NAVY)

    # 体素
    a = axes[1]
    n = 7
    for i in range(n):
        for j in range(n):
            cx, cy = 0.5 + (i - 3) * 0.075, 0.5 + (j - 3) * 0.075
            if (i - 3) ** 2 + (j - 3) ** 2 <= 8:
                a.add_patch(Rectangle((cx - 0.034, cy - 0.034), 0.068, 0.068,
                                      facecolor=BLUE, alpha=0.28, edgecolor=BLUE, lw=0.5))
            else:
                a.add_patch(Rectangle((cx - 0.034, cy - 0.034), 0.068, 0.068,
                                      facecolor="none", edgecolor="#E5E7EB", lw=0.4))
    label(a, 0.5, 0.06, "体素", fs=8.4, color=NAVY)

    # 网格
    a = axes[2]
    tt = np.linspace(0, 2 * np.pi, 15)[:-1]
    pts = [(0.5, 0.5)] + [(0.5 + 0.3 * np.cos(t), 0.5 + 0.3 * np.sin(t)) for t in tt]
    for i in range(len(pts) - 1):
        p0, p1 = pts[i], pts[i + 1]
        a.plot([p0[0], p1[0]], [p0[1], p1[1]], color="#9CA3AF", lw=0.6)
        a.plot([0.5, p0[0]], [0.5, p0[1]], color="#9CA3AF", lw=0.6)
    a.scatter([p[0] for p in pts], [p[1] for p in pts], s=5, color=BLUE, zorder=3)
    label(a, 0.5, 0.06, "网格", fs=8.4, color=NAVY)

    # 隐式场
    a = axes[3]
    a.add_patch(Circle((0.62, 0.58), 0.17, fill=False, edgecolor=PURPLE, lw=1.1, ls="--"))
    a.scatter([0.14], [0.34], s=26, color=PURPLE, zorder=4)
    ends = [(0.90, 0.22), (0.92, 0.44), (0.84, 0.80)]
    for ex, ey in ends:
        a.plot([0.14, ex], [0.34, ey], color=PURPLE, lw=0.6, alpha=0.45)
        for t in np.linspace(0.25, 0.82, 7):
            a.scatter([0.14 + t * (ex - 0.14)], [0.34 + t * (ey - 0.34)], s=4,
                      color=PURPLE, alpha=0.55, zorder=3)
    label(a, 0.5, 0.06, "隐式场", fs=8.4, color=NAVY)

    # 高斯溅射
    a = axes[4]
    for _ in range(46):
        cx, cy = rng.normal(0.5, 0.13), rng.normal(0.5, 0.13)
        if (cx - 0.5) ** 2 + (cy - 0.5) ** 2 > 0.08:
            continue
        a.add_patch(Ellipse((cx, cy), rng.uniform(0.06, 0.16), rng.uniform(0.04, 0.10),
                            angle=rng.uniform(0, 180), facecolor=GREEN, alpha=0.22,
                            edgecolor="none"))
    label(a, 0.5, 0.06, "高斯溅射", fs=8.4, color=NAVY)

    for a in axes:
        a.set_xlim(0, 1)
        a.set_ylim(0, 1)
    fig.subplots_adjust(wspace=0.08)
    save(fig, "07", "fig07-01")


def fig02():
    fig, ax = canvas(6.9, 3.0)

    # 输入图像栈
    for i in range(3):
        x = 0.045 + i * 0.020
        y = 0.42 + i * 0.026
        ax.add_patch(Rectangle((x, y), 0.11, 0.24, facecolor="#F7F9FB", edgecolor="#CBD5E1",
                               lw=0.8, zorder=2 + i))
    label(ax, 0.095, 0.35, "多视图图像", fs=7.4, color=MUTED)

    box(ax, 0.245, 0.440, 0.150, 0.150, "前馈网络", fc="white", ec=ACCENT, fs=8.6)
    arrow(ax, (0.180, 0.515), (0.241, 0.515), color=MUTED, lw=1.1)

    box(ax, 0.455, 0.630, 0.125, 0.085, "深度图", fc="white", ec=BLUE, fs=8.0)
    box(ax, 0.455, 0.465, 0.125, 0.085, "相机位姿", fc="white", ec=BLUE, fs=8.0)
    box(ax, 0.455, 0.300, 0.125, 0.085, "三维点图", fc="white", ec=BLUE, fs=8.0)
    for yy in (0.672, 0.507, 0.342):
        arrow(ax, (0.398, 0.515), (0.451, yy), color=BLUE, lw=0.9, ms=7)

    box(ax, 0.655, 0.440, 0.130, 0.130, "融合", fc="white", ec=GREEN, fs=8.4)
    for yy in (0.672, 0.507, 0.342):
        arrow(ax, (0.582, yy), (0.652, 0.505), color=BLUE, lw=0.9, ms=7)
    arrow(ax, (0.787, 0.505), (0.845, 0.505), color=MUTED, lw=1.1)
    label(ax, 0.880, 0.505, "三维\n场景", fs=8.2, color=GREEN)

    label(ax, 0.50, 0.155, "省掉特征匹配与光束法平差，代价是依赖训练数据覆盖", fs=7.6, color=MUTED)
    save(fig, "07", "fig07-02")


def fig03():
    fig, ax = canvas(6.3, 3.2)
    layers = [("决策与行动", "策略 · 规划 · 控制", PINK, 0.735),
              ("动态推演", "潜空间模型 · 视频模型", ACCENT, 0.545),
              ("语义表征", "预训练特征 · 开放词表", PURPLE, 0.355),
              ("三维几何", "点图 · 占用 · 高斯溅射", BLUE, 0.165)]
    for name, sub, c, y in layers:
        box(ax, 0.08, y, 0.56, 0.125, "", fc="white", ec=c, fs=9, lw=1.2)
        label(ax, 0.36, y + 0.082, name, fs=9.0, color=c, weight="bold")
        label(ax, 0.36, y + 0.033, sub, fs=7.4, color=MUTED)
    for y0, y1 in ((0.292, 0.353), (0.482, 0.543), (0.672, 0.733)):
        arrow(ax, (0.36, y0), (0.36, y1), color=FAINT, lw=1.0, style="<|-|>", ms=7,
              shrinkA=0, shrinkB=0)
    label(ax, 0.675, 0.560, "层间接口", fs=7.6, color=FAINT, ha="left")
    label(ax, 0.675, 0.515, "最难的部分", fs=7.6, color=FAINT, ha="left")
    ax.plot([0.645, 0.645], [0.165, 0.860], color="#E5E7EB", lw=0.8)
    save(fig, "07", "fig07-03")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
