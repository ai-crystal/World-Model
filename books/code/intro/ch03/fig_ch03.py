# -*- coding: utf-8 -*-
"""第 3 章插图：模型预测控制循环；两段时间线。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(6.7, 3.2)

    box(ax, 0.08, 0.62, 0.20, 0.16, "状态估计", fc="white", ec=NAVY, fs=9)
    box(ax, 0.40, 0.62, 0.22, 0.16, "模型预测", fc="white", ec=ACCENT, fs=9)
    box(ax, 0.72, 0.62, 0.20, 0.16, "滚动优化", fc="white", ec=GREEN, fs=9)
    box(ax, 0.40, 0.18, 0.22, 0.14, "真实系统", fc="#F7F9FB", ec=NAVY, fs=9)

    arrow(ax, (0.283, 0.70), (0.396, 0.70), color=MUTED, lw=1.2)
    arrow(ax, (0.623, 0.70), (0.716, 0.70), color=MUTED, lw=1.2)
    curve_arrow(ax, [(0.82, 0.615), (0.82, 0.25), (0.625, 0.25)], color=GREEN, lw=1.2)
    label(ax, 0.862, 0.42, "只执行第一步", fs=7.6, color=GREEN, ha="left")
    curve_arrow(ax, [(0.396, 0.25), (0.20, 0.25), (0.18, 0.615)], color=NAVY, lw=1.2)
    label(ax, 0.158, 0.42, "新观测", fs=7.6, color=NAVY, ha="right")

    label(ax, 0.51, 0.90, "每一步都重新估计、重新预测、重新优化", fs=8.2, color=MUTED)
    for i in range(7):
        x = 0.30 + i * 0.055
        ax.plot([x, x], [0.44, 0.475], color=FAINT, lw=0.8, zorder=2)
    ax.plot([0.30, 0.635], [0.44, 0.44], color=FAINT, lw=0.9, zorder=2)
    label(ax, 0.468, 0.405, "预测时域 $H$ 步", fs=7.5, color=FAINT)
    save(fig, "03", "fig03-01")


def fig02():
    """1960–2011：控制与早期强化学习，事件稀疏，横轴可读。"""
    fig, ax = canvas(6.9, 2.4)
    lo, hi = 1955, 2015
    x0, x1, y = 0.075, 0.97, 0.46
    label(ax, 0.02, 0.94, "控制与强化学习：从写方程到学模型", fs=9.2, color=NAVY,
          ha="left", weight="bold")

    for yr in range(1960, 2016, 10):
        x = x0 + (x1 - x0) * (yr - lo) / (hi - lo)
        ax.plot([x, x], [y - 0.022, y + 0.022], color="#D1D5DB", lw=0.8, zorder=1)
        label(ax, x, y - 0.10, str(yr), fs=7.4, color=MUTED)
    ax.plot([x0, x1], [y, y], color="#9CA3AF", lw=1.0, zorder=2)

    items = [(1960, "卡尔曼滤波", NAVY, 1), (1970, "好的调节器必须是模型", NAVY, -1),
             (1982, "模型预测控制走向工业", NAVY, 1), (1991, "Dyna 虚拟经验", TEAL, -1),
             (2011, "PILCO 概率动力学", TEAL, 1)]
    for yr, txt, c, side in items:
        x = x0 + (x1 - x0) * (yr - lo) / (hi - lo)
        yy = y + side * 0.13
        ax.plot([x, x], [y, yy], color=c, lw=0.9, alpha=0.6, zorder=2)
        ax.scatter([x], [y], s=42, color=c, edgecolor="white", linewidth=1.0, zorder=4)
        label(ax, x, yy + (0.03 if side > 0 else -0.03), "%d\n%s" % (yr, txt), fs=7.5,
              color=INK, va="bottom" if side > 0 else "top")
    save(fig, "03", "fig03-02")


def fig03():
    """2013–2026：事件密集，改成竖排时间线，每行一条。"""
    fig, ax = canvas(6.9, 4.3)
    label(ax, 0.03, 0.96, "生成与表征：从像素到潜空间，再到表征", fs=9.4, color=PINK,
          ha="left", weight="bold")

    items = [
        (2014, "VAE 与 GAN 把生成变成可训练的问题", PINK),
        (2018, "World Models 用潜空间做控制", TEAL),
        (2019, "PlaNet 直接在潜空间里规划", TEAL),
        (2020, "Dreamer 与 MuZero 把学习与搜索接上", TEAL),
        (2022, "扩散进入视频；JEPA 路线图提出", PINK),
        (2024, "Sora 与 Genie 把视频生成推上台面", PINK),
        (2025, "V-JEPA 2 与可交互世界生成", PURPLE),
        (2026, "空间智能从概念走向基准与产品", GOLD),
    ]
    axis_x = 0.215
    top, bot = 0.86, 0.14
    ax.plot([axis_x, axis_x], [bot - 0.02, top + 0.03], color="#D1D5DB", lw=1.1, zorder=1)
    n = len(items)
    for i, (yr, txt, c) in enumerate(items):
        yy = top - i * (top - bot) / (n - 1)
        ax.scatter([axis_x], [yy], s=52, color=c, edgecolor="white", linewidth=1.1, zorder=4)
        label(ax, axis_x - 0.018, yy, str(yr), fs=8.4, color=c, ha="right", weight="bold")
        label(ax, axis_x + 0.022, yy, txt, fs=7.8, color=INK, ha="left")
    label(ax, 0.03, 0.055, "各条之间按年份排列，间距不代表时间比例", fs=7.2, color=FAINT,
          ha="left")
    save(fig, "03", "fig03-03")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
