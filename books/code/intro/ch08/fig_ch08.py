# -*- coding: utf-8 -*-
"""第 8 章插图：四类用途；数据飞轮。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(6.9, 3.4)
    items = [
        (0.045, 0.55, "规划", "要快要准\n能处理不确定性", BLUE),
        (0.505, 0.55, "合成数据", "要真要多\n分布覆盖长尾", ACCENT),
        (0.045, 0.18, "训练场", "要稳要可控\n任务相关维度准", GREEN),
        (0.505, 0.18, "内容创作", "要好看可编辑\n物理精度次要", PINK),
    ]
    for x, y, name, req, c in items:
        box(ax, x, y, 0.44, 0.26, "", fc="white", ec=c, lw=1.2)
        label(ax, x + 0.028, y + 0.185, name, fs=9.6, color=c, weight="bold", ha="left")
        label(ax, x + 0.028, y + 0.085, req, fs=7.6, color=MUTED, ha="left")
    label(ax, 0.50, 0.925, "同一个模型很难同时满足四组要求", fs=8.4, color=MUTED)
    save(fig, "08", "fig08-01")


def fig02():
    fig, ax = canvas(6.3, 3.5)
    cx, cy, r = 0.50, 0.50, 0.27
    nodes = [(cx, cy + r, "生成场景", ACCENT), (cx + r, cy, "训练策略", GREEN),
             (cx, cy - r, "真实执行", NAVY), (cx - r, cy, "采集数据", BLUE)]
    for x, y, t, c in nodes:
        ax.add_patch(Circle((x, y), 0.075, facecolor="white", edgecolor=c, lw=1.3, zorder=4))
        label(ax, x, y, t, fs=7.8, color=c)
    pts = [(cx, cy + r), (cx + r, cy), (cx, cy - r), (cx - r, cy)]
    for i in range(4):
        p0, p1 = pts[i], pts[(i + 1) % 4]
        arrow(ax, (p0[0] + (p1[0] - p0[0]) * 0.28, p0[1] + (p1[1] - p0[1]) * 0.28),
              (p0[0] + (p1[0] - p0[0]) * 0.72, p0[1] + (p1[1] - p0[1]) * 0.72),
              color=FAINT, lw=1.3, rad=-0.22, ms=9)
    label(ax, cx, cy + 0.02, "数据\n飞轮", fs=9.2, color=MUTED)
    label(ax, 0.50, 0.075, "卡住的地方通常是最后一环", fs=7.8, color=FAINT)
    save(fig, "08", "fig08-02")


if __name__ == "__main__":
    fig01()
    fig02()
