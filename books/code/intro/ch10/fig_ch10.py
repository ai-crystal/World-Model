# -*- coding: utf-8 -*-
"""第 10 章插图：加码顺序；最小实验闭环。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(6.7, 3.0)
    steps = [(0.04, 0.16, "最小三段式", "重建与单步预测跑通", BLUE),
             (0.27, 0.30, "换成 VAE", "潜空间连续、可采样", TEAL),
             (0.50, 0.44, "加随机项", "能表达不确定性", ACCENT),
             (0.73, 0.58, "接规划或策略", "端到端跑一次", PURPLE)]
    for x, y, name, sub, c in steps:
        ax.add_patch(Rectangle((x, y), 0.22, 0.13, facecolor="white", edgecolor=c, lw=1.2,
                               zorder=3))
        ax.plot([x, x + 0.22], [y, y], color=c, lw=2.4, zorder=4)
        label(ax, x + 0.11, y + 0.088, name, fs=8.4, color=c, weight="bold")
        label(ax, x + 0.11, y + 0.038, sub, fs=7.0, color=MUTED)
    for i in range(3):
        x0 = steps[i][0] + 0.22
        y0 = steps[i][1] + 0.10
        x1 = steps[i + 1][0]
        y1 = steps[i + 1][1] + 0.10
        arrow(ax, (x0 + 0.008, y0), (x1 - 0.008, y1), color=FAINT, lw=1.0, ms=8)
    label(ax, 0.50, 0.87, "每步只改一个部件，改完立刻评测", fs=8.2, color=MUTED)
    label(ax, 0.50, 0.07, "跳步是初学者最常见的错误", fs=7.6, color=FAINT)
    save(fig, "10", "fig10-01")


def fig02():
    fig, ax = canvas(6.2, 3.4)
    cx, cy, r = 0.48, 0.50, 0.26
    nodes = [(cx, cy + r, "采集数据", BLUE), (cx + r, cy, "训练模型", TEAL),
             (cx, cy - r, "分阶段评测", ACCENT), (cx - r, cy, "构造反例", PINK)]
    for x, y, t, c in nodes:
        ax.add_patch(Circle((x, y), 0.078, facecolor="white", edgecolor=c, lw=1.3, zorder=4))
        label(ax, x, y, t, fs=7.6, color=c)
    pts = [(cx, cy + r), (cx + r, cy), (cx, cy - r), (cx - r, cy)]
    for i in range(4):
        p0, p1 = pts[i], pts[(i + 1) % 4]
        arrow(ax, (p0[0] + (p1[0] - p0[0]) * 0.30, p0[1] + (p1[1] - p0[1]) * 0.30),
              (p0[0] + (p1[0] - p0[0]) * 0.70, p0[1] + (p1[1] - p0[1]) * 0.70),
              color=FAINT, lw=1.3, rad=-0.22, ms=9)
    label(ax, cx, cy + 0.02, "每轮\n只改一个变量", fs=8.2, color=MUTED)
    label(ax, 0.50, 0.045, "跑十轮，比读十篇论文更能建立直觉", fs=7.6, color=FAINT)
    save(fig, "10", "fig10-02")


if __name__ == "__main__":
    fig01()
    fig02()
