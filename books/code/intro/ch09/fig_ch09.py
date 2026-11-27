# -*- coding: utf-8 -*-
"""第 9 章插图：失败模式地图；相关与因果；分布内外误差。"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    clean(ax, spines=("left", "bottom"))
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("错误显现的时间尺度　→　从单帧到分钟级", fontsize=8.6, color=MUTED)
    ax.set_ylabel("错误所在的层级　→　从外观到机制", fontsize=8.6, color=MUTED)

    pts = [(0.16, 0.20, "外观不一致", "材质 · 光照", GOLD),
           (0.40, 0.40, "运动学错误", "轨迹 · 碰撞", ACCENT),
           (0.80, 0.40, "长时漂移", "结构崩坏", PINK),
           (0.72, 0.85, "守恒被破坏", "质量 · 能量", NAVY),
           (0.52, 0.66, "因果缺失", "相关当因果", PURPLE),
           (0.30, 0.66, "组合泛化失败", "没见过的组合", TEAL)]
    for x, y, name, sub, c in pts:
        ax.scatter([x], [y], s=150, color=c, alpha=0.18, edgecolor="none", zorder=3)
        ax.scatter([x], [y], s=46, color=c, edgecolor="white", linewidth=1.1, zorder=4)
        label(ax, x, y + 0.062, name, fs=8.6, color=c)
        label(ax, x, y - 0.058, sub, fs=7.2, color=MUTED)
    label(ax, 0.79, 0.13, "越往右上，越难修，越难测", fs=7.6, color=FAINT)
    save(fig, "09", "fig09-01")


def fig02():
    fig, ax = canvas(6.9, 3.2)
    # 左：只喂观测
    label(ax, 0.245, 0.92, "只喂观测：学到相关", fs=8.8, color=MUTED)
    ax.add_patch(Rectangle((0.02, 0.14), 0.45, 0.70, facecolor="#F8FAFC",
                           edgecolor="#E2E8F0", lw=0.8, zorder=0))
    ax.add_patch(Ellipse((0.11, 0.62), 0.10, 0.15, facecolor="white", edgecolor=INK, lw=1.0, zorder=3))
    label(ax, 0.11, 0.62, "手", fs=8.8)
    ax.add_patch(Ellipse((0.38, 0.62), 0.10, 0.15, facecolor="white", edgecolor=INK, lw=1.0, zorder=3))
    label(ax, 0.38, 0.62, "杯子", fs=8.8)
    arrow(ax, (0.162, 0.62), (0.326, 0.62), color=MUTED, lw=1.2)
    label(ax, 0.245, 0.695, "总是一起出现", fs=7.6, color=MUTED)
    label(ax, 0.245, 0.26, "换一个动作，预测不变", fs=7.6, color=FAINT)

    # 右：动作作为变量
    label(ax, 0.745, 0.92, "把动作当变量：可以问反事实", fs=8.8, color=ACCENT)
    ax.add_patch(Rectangle((0.52, 0.14), 0.45, 0.70, facecolor="#FDF8F3",
                           edgecolor="#EBDFCF", lw=0.8, zorder=0))
    box(ax, 0.545, 0.575, 0.105, 0.115, r"$a$", fc="white", ec=ACCENT, fs=9.4)
    ax.add_patch(Ellipse((0.760, 0.630), 0.095, 0.135, facecolor="#EEF2FF",
                         edgecolor=PURPLE, lw=1.0, zorder=3))
    label(ax, 0.760, 0.630, "状态", fs=8.4, color=PURPLE)
    arrow(ax, (0.653, 0.630), (0.710, 0.630), color=ACCENT, lw=1.2)
    ax.add_patch(Ellipse((0.905, 0.630), 0.080, 0.135, facecolor="white",
                         edgecolor=INK, lw=1.0, zorder=3))
    label(ax, 0.905, 0.630, "结果", fs=8.0)
    arrow(ax, (0.810, 0.630), (0.863, 0.630), color=INK, lw=1.2)
    ax.add_patch(Ellipse((0.905, 0.320), 0.080, 0.135, facecolor="white",
                         edgecolor=FAINT, lw=1.0, ls="--", zorder=3))
    label(ax, 0.905, 0.320, "结果", fs=8.0, color=MUTED)
    curve_arrow(ax, [(0.598, 0.570), (0.598, 0.300), (0.858, 0.300)],
                color=FAINT, lw=1.0, ls="--", ms=7)
    label(ax, 0.618, 0.335, r"换成 $a'$ 再推一次", fs=7.6, color=FAINT, ha="left")
    label(ax, 0.745, 0.185, "两组结果都预测得出，才叫因果", fs=7.6, color=ACCENT)
    save(fig, "09", "fig09-02")


def fig03():
    fig, ax = plt.subplots(figsize=(6.2, 2.9))
    k = np.arange(0, 121)
    ind = 1.0 + 0.010 * k + 0.00004 * k ** 2
    ood = 1.0 + 0.016 * k + 0.00022 * k ** 2
    ax.plot(k, ind, color=TEAL, lw=1.7, label="训练分布内")
    ax.plot(k, ood, color=ACCENT, lw=1.7, ls="--", label="分布外")
    ax.set_xlabel("推演步数", fontsize=8.8)
    ax.set_ylabel("相对误差（示意）", fontsize=8.8)
    ax.set_xlim(0, 120)
    ax.set_ylim(0.9, 9)
    clean(ax, grid=True)
    ax.legend(loc="upper left")
    ax.axvline(40, color=FAINT, lw=0.8, ls=":")
    label(ax, 42, 8.4, "几十步之后开始分开", fs=7.4, color=FAINT, ha="left")
    save(fig, "09", "fig09-05")


def fig04():
    """检查项与失败模式的覆盖矩阵。"""
    fig, ax = canvas(7.4, 3.8)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    cols = ["外观", "运动学", "守恒", "因果", "长时", "组合"]
    rows = ["计数守恒", "守恒量", "接触响应", "方向性", "状态更新", "长时结构", "组合泛化", "尺度外推"]
    M = [[0, 1, 3, 0, 2, 1],
         [0, 1, 3, 0, 1, 0],
         [0, 2, 1, 2, 1, 1],
         [0, 2, 1, 2, 1, 0],
         [1, 2, 1, 3, 2, 1],
         [1, 1, 1, 1, 3, 1],
         [0, 0, 0, 1, 1, 3],
         [1, 2, 0, 0, 2, 2]]

    x0, y0, cw, chh = 0.235, 0.105, 0.086, 0.082
    shades = {0: "#F7F7F7", 1: "#FCE7C8", 2: "#E7B27A", 3: "#B45309"}
    for i, r in enumerate(rows):
        label(ax, 0.225, y0 + (len(rows) - 1 - i + 0.5) * chh, r, fs=7.8, ha="right")
        for j, c in enumerate(cols):
            v = M[i][j]
            ax.add_patch(Rectangle((x0 + j * cw, y0 + (len(rows) - 1 - i) * chh), cw * 0.94, chh * 0.90,
                                   facecolor=shades[v], edgecolor="white", lw=1.0, zorder=2))
            if v:
                ax.scatter([x0 + j * cw + cw * 0.47], [y0 + (len(rows) - 1 - i) * chh + chh * 0.45],
                           s=[0, 9, 26, 52][v], color="white" if v == 3 else "#7C4A16",
                           edgecolor="none", zorder=4)
    for j, c in enumerate(cols):
        label(ax, x0 + j * cw + cw * 0.47, y0 + len(rows) * chh + 0.035, c, fs=7.8, color=MUTED)

    label(ax, 0.235, 0.965, "失败模式", fs=7.6, color=MUTED, ha="left")
    label(ax, 0.030, 0.880, "检查项", fs=7.6, color=MUTED, ha="left")

    for k, (v, t) in enumerate([(3, "直接暴露"), (2, "间接暴露"), (1, "弱相关"), (0, "测不到")]):
        yy = 0.845 - k * 0.055
        ax.add_patch(Rectangle((0.760, yy - 0.014), 0.030, 0.028, facecolor=shades[v],
                               edgecolor="white", lw=0.8, zorder=2))
        label(ax, 0.800, yy, t, fs=7.2, color=MUTED, ha="left")
    label(ax, 0.760, 0.630, "空白越多", fs=7.2, color=ACCENT, ha="left")
    label(ax, 0.760, 0.575, "评测漏洞越大", fs=7.2, color=ACCENT, ha="left")
    save(fig, "09", "fig09-03")


def fig05():
    """探针实验的四步与三种判读。"""
    fig, ax = canvas(7.2, 3.3)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    steps = [("取真实样本", 0.86), ("只改一个因素", 0.66), ("两版各跑一次", 0.46), ("比较输出差", 0.26)]
    for i, (t, y) in enumerate(steps):
        box(ax, 0.035, y - 0.055, 0.230, 0.110, t, fc="white", ec=NAVY, fs=8.0)
        if i:
            arrow(ax, (0.150, steps[i - 1][1] - 0.058), (0.150, y + 0.058), color=FAINT, lw=1.0, ms=7)

    label(ax, 0.150, 0.955, "构造", fs=7.8, color=MUTED)
    ax.plot([0.300, 0.300], [0.10, 0.92], color=GRID, lw=0.9)
    label(ax, 0.640, 0.955, "判读", fs=7.8, color=MUTED)

    cases = [("预测跟着改动走", 0.80, GREEN, "学到了因果", 1),
             ("预测完全不动", 0.50, ACCENT, "没学到因素", 2),
             ("预测无规律变化", 0.20, PINK, "模型本身不稳", 3)]
    rng = np.random.default_rng(7)
    for t, y, c, note, kind in cases:
        box(ax, 0.330, y - 0.105, 0.400, 0.210, "", fc="white", ec=c, fs=8.0)
        label(ax, 0.345, y + 0.072, t, fs=7.8, color=c, ha="left", weight="bold")
        label(ax, 0.345, y - 0.075, note, fs=7.0, color=MUTED, ha="left")
        xs = np.linspace(0.560, 0.710, 40)
        if kind == 1:
            y1 = y + 0.045 - 0.55 * (xs - 0.560)
            y2 = y + 0.045 - 0.10 * (xs - 0.560)
        elif kind == 2:
            y1 = y + 0.030 + 0.004 * np.sin(20 * xs)
            y2 = y1 + 0.001
        else:
            y1 = y + 0.030 + 0.004 * np.sin(20 * xs)
            y2 = y + 0.030 + 0.020 * rng.standard_normal(len(xs))
        ax.plot(xs, y1, color=FAINT, lw=1.0, zorder=3)
        ax.plot(xs, y2, color=c, lw=1.2, zorder=3)
    label(ax, 0.750, 0.860, "灰线是原样本", fs=6.8, color=FAINT, ha="left")
    label(ax, 0.750, 0.815, "彩线是改动后", fs=6.8, color=FAINT, ha="left")
    save(fig, "09", "fig09-04")



if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
