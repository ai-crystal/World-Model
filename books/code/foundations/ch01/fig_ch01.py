# -*- coding: utf-8 -*-
"""第 1 章插图：POMDP 交互图 + 三种状态粒度。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(6.9, 3.9)
    band(ax, 0.02, 0.58, 0.96, 0.38, "真实世界", fc="#F7F9FB",
         ec="#E2E8F0", tc=NAVY, fs=9.0)
    band(ax, 0.02, 0.05, 0.96, 0.40, "智能体内部", fc="#FDF8F3",
         ec="#EBDFCF", tc=ACCENT, fs=9.0)
    label(ax, 0.30, 0.925, "隐状态不可见，只能通过观测推断", fs=8.0, color=MUTED, ha="left")

    for x, name in ((0.17, r"$\mathbf{s}_t$"), (0.55, r"$\mathbf{s}_{t+1}$")):
        ax.add_patch(Ellipse((x, 0.755), 0.135, 0.15, facecolor="white",
                             edgecolor=NAVY, lw=1.2, zorder=3))
        label(ax, x, 0.755, name, fs=10.5, color=NAVY)
    arrow(ax, (0.242, 0.755), (0.478, 0.755), color=ACCENT, lw=1.4)
    label(ax, 0.36, 0.805, r"$\mathbf{a}_t$", fs=10, color=ACCENT)
    label(ax, 0.72, 0.755, r"$\cdots$", fs=14, color=FAINT)

    for x, name in ((0.17, r"$\mathbf{b}_t$"), (0.55, r"$\mathbf{b}_{t+1}$")):
        ax.add_patch(Ellipse((x, 0.245), 0.135, 0.15, facecolor="#EEF2FF",
                             edgecolor=PURPLE, lw=1.2, zorder=3))
        label(ax, x, 0.245, name, fs=10.5, color=PURPLE)
    arrow(ax, (0.242, 0.245), (0.478, 0.245), color=MUTED, lw=1.2)
    label(ax, 0.36, 0.185, "先预测", fs=8.2, color=MUTED)
    label(ax, 0.36, 0.125, "再校正", fs=8.2, color=MUTED)
    label(ax, 0.72, 0.245, r"$\cdots$", fs=14, color=FAINT)

    arrow(ax, (0.17, 0.678), (0.17, 0.325), color=BLUE, lw=1.3)
    label(ax, 0.152, 0.505, r"$\mathbf{o}_t$", fs=10, color=BLUE, ha="right")
    arrow(ax, (0.55, 0.678), (0.55, 0.325), color=BLUE, lw=1.3)
    label(ax, 0.568, 0.585, r"$\mathbf{o}_{t+1}$", fs=10, color=BLUE, ha="left")

    curve_arrow(ax, [(0.243, 0.295), (0.30, 0.295), (0.30, 0.60), (0.345, 0.695)],
                color=GREEN, lw=1.25, ms=9)
    label(ax, 0.318, 0.50, r"策略 $\pi(\mathbf{a}_t \mid \mathbf{b}_t)$", fs=8.6,
          color=GREEN, ha="left")

    frame_note(ax, "信念的递推只用到上一刻信念、动作与新观测", 0.975, 0.075)
    save(fig, "01", "fig01-01")


def fig02():
    fig, ax = canvas(7.0, 3.4)

    band(ax, 0.015, 0.09, 0.305, 0.84, "", fc="#FFFFFF", ec=GRID)
    label(ax, 0.1675, 0.865, "状态是画面", fs=9.6, color=NAVY, weight="bold")
    label(ax, 0.1675, 0.795, "信息最全，速度藏在帧差里", fs=7.8, color=MUTED)
    grid(ax, 0.055, 0.235, 0.225, 0.485, 6, 4, color="#E8EAED")
    patch_cells(ax, 0.055, 0.235, 0.225, 0.485, 6, 4, [(3, 1), (4, 1), (3, 2), (4, 2)],
                color=ACCENT, alpha=0.55)
    patch_cells(ax, 0.055, 0.235, 0.225, 0.485, 6, 4, [(2, 1), (3, 1), (2, 2), (3, 2)],
                color=BLUE, alpha=0.15)
    label(ax, 0.1675, 0.185, "橙为当前，蓝为上一帧", fs=7.6, color=MUTED)
    label(ax, 0.1675, 0.135, "再往前就没有了", fs=7.6, color=MUTED)

    band(ax, 0.345, 0.09, 0.30, 0.84, "", fc="#FFFFFF", ec=GRID)
    label(ax, 0.495, 0.865, "状态是潜向量", fs=9.6, color=PURPLE, weight="bold")
    label(ax, 0.495, 0.795, "维度固定，丢什么由训练决定", fs=7.8, color=MUTED)
    vals = [0.8, 0.3, 0.62, 0.15, 0.55, 0.72, 0.28, 0.45]
    for i, v in enumerate(vals):
        ax.add_patch(Rectangle((0.378 + i * 0.031, 0.36), 0.026, 0.30,
                               facecolor=PURPLE, alpha=0.22 + 0.68 * v,
                               edgecolor="white", lw=0.6, zorder=3))
    label(ax, 0.495, 0.295, r"$\mathbf{z}_t$", fs=10, color=PURPLE)
    label(ax, 0.495, 0.185, "同一套编码器复用在所有任务上", fs=7.6, color=MUTED)
    label(ax, 0.495, 0.135, "与决策无关的细节被压掉", fs=7.6, color=MUTED)

    band(ax, 0.675, 0.09, 0.31, 0.84, "", fc="#FFFFFF", ec=GRID)
    label(ax, 0.83, 0.865, "状态是物体与速度", fs=9.6, color=GREEN, weight="bold")
    label(ax, 0.83, 0.795, "物理量显式，样本效率高", fs=7.8, color=MUTED)
    box(ax, 0.695, 0.28, 0.27, 0.42, "", fc="#FAFAFA", ec="#D1D5DB")
    rows = [("方块", "位置 速度"), ("杯子", "位置 静止"), ("夹爪", "开合 位姿")]
    for i, (a, b) in enumerate(rows):
        yy = 0.605 - i * 0.13
        label(ax, 0.712, yy, a, fs=8.2, color=INK, ha="left")
        label(ax, 0.762, yy, b, fs=7.8, color=MUTED, ha="left")
    label(ax, 0.83, 0.185, "依赖感知先切对物体", fs=7.6, color=MUTED)
    label(ax, 0.83, 0.135, "漏检一个就全盘错", fs=7.6, color=MUTED)

    frame_note(ax, "三种粒度的信息量不同，够用的程度也不同", 0.985, 0.015)
    save(fig, "01", "fig01-02")


fig01()
fig02()
