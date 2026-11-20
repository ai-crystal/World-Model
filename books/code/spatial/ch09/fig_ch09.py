# -*- coding: utf-8 -*-
"""第 9 章插图：数据金字塔、sim2real 的三类差距。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def trap(ax, cx, y0, h, wtop, wbot, fc, ec, text, fs=8.6, tc=INK):
    ax.add_patch(Polygon([(cx - wbot / 2, y0), (cx + wbot / 2, y0),
                          (cx + wtop / 2, y0 + h), (cx - wtop / 2, y0 + h)],
                         closed=True, facecolor=fc, edgecolor=ec, lw=0.9, zorder=3))
    label(ax, cx, y0 + h * 0.40, text, fs=fs, color=tc)


def fig01():
    fig, ax = canvas(7.0, 4.2)
    layers = [
        ("真机示范", 0.695, 0.165, 0.100, 0.180, "#FDF0E6", ACCENT, "最贵 最可信", 0.775),
        ("遥操作与动捕", 0.530, 0.165, 0.180, 0.260, "#F3F6FB", BLUE, "贵 动作连贯", 0.610),
        ("物理仿真", 0.365, 0.165, 0.260, 0.340, "#EFF7F4", TEAL, "便宜 物理近似", 0.445),
        ("网络视频与生成场景", 0.200, 0.165, 0.340, 0.420, "#F7F4FB", PURPLE, "很便宜 没有动作标签", 0.280),
    ]
    cx = 0.400
    for text, y0, h, wtop, wbot, fc, ec, note, ny in layers:
        trap(ax, cx, y0, h, wtop, wbot, fc, ec, text, fs=8.4)
        label(ax, cx + wbot / 2 + 0.018, ny, note, fs=7.8, color=MUTED, ha="left")

    arrow(ax, (0.075, 0.150), (0.075, 0.870), color=MUTED, lw=1.0, style="-|>", ms=8)
    label(ax, 0.060, 0.510, "保真度", fs=8.4, color=MUTED, rot=90)
    arrow(ax, (0.120, 0.120), (0.790, 0.120), color=MUTED, lw=1.0, style="-|>", ms=8)
    label(ax, 0.455, 0.082, "数量与获取速度", fs=8.4, color=MUTED)
    label(ax, 0.44, 0.930, "越靠上越像真实世界　越靠下越容易大规模获取", fs=8.6, color=INK)
    save(fig, "09", "fig09-01")


def fig02():
    fig, ax = canvas(7.0, 3.8)
    box(ax, 0.030, 0.290, 0.190, 0.500, "", fc="white", ec=NAVY)
    box(ax, 0.780, 0.290, 0.190, 0.500, "", fc="white", ec=TEAL)
    label(ax, 0.125, 0.735, "真实世界", fs=9.4, color=NAVY, weight="bold")
    label(ax, 0.875, 0.735, "仿真世界", fs=9.4, color=TEAL, weight="bold")
    for i, t in enumerate(["纹理与光照", "接触与形变", "噪声与延迟"]):
        label(ax, 0.125, 0.640 - i * 0.130, t, fs=7.6, color=MUTED)
        label(ax, 0.875, 0.640 - i * 0.130, t, fs=7.6, color=MUTED)

    rows = [(0.690, "视觉差距", "域随机化", PINK),
            (0.540, "动力学差距", "系统辨识", GOLD),
            (0.390, "传感与延迟差距", "显式注入噪声", PURPLE)]
    for y, gap, fix, c in rows:
        box(ax, 0.285, y, 0.430, 0.070, gap, fc=SOFT[5], ec=c, fs=8.6)
        label(ax, 0.500, y - 0.052, "对策　" + fix, fs=7.6, color=c)
        arrow(ax, (0.222, y + 0.035), (0.282, y + 0.035), color=FAINT, lw=0.9, style="<|-|>", ms=7)
        arrow(ax, (0.718, y + 0.035), (0.778, y + 0.035), color=FAINT, lw=0.9, style="<|-|>", ms=7)
    label(ax, 0.500, 0.225, "一类差距要配一类对策", fs=8.2, color=FAINT)
    save(fig, "09", "fig09-02")


fig01()
fig02()
