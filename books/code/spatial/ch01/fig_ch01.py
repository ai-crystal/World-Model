# -*- coding: utf-8 -*-
"""第 1 章插图：三项能力与技术栈、观测到动作的四段路径。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.0, 3.75)
    rows = [
        (0.715, "感知", "看懂三维结构", "位置 朝向 尺寸 遮挡 可通行", ["单目深度", "前馈重建"], BLUE),
        (0.445, "生成", "造出可探索的世界", "走得进去 回头一致 光影随行", ["场景生成", "高斯溅射"], TEAL),
        (0.175, "行动", "在空间里做成事", "目标变成真实世界里的动作序列", ["视觉语言动作", "世界模型规划"], ACCENT),
    ]
    for y, tag, title, desc, chips, c in rows:
        box(ax, 0.02, y, 0.075, 0.155, tag, fc="white", ec=c, tc=c, fs=9.4, weight="bold")
        label(ax, 0.115, y + 0.108, title, fs=10.2, color=INK, ha="left", weight="bold")
        label(ax, 0.115, y + 0.048, desc, fs=8.6, color=MUTED, ha="left")
        x = 0.50
        for ch in chips:
            box(ax, x, y + 0.030, 0.155, 0.098, ch, fc=SOFT[1], ec=c, tc=INK, fs=8.4, lw=0.9)
            x += 0.172
    for y0, y1 in ((0.71, 0.605), (0.44, 0.335)):
        arrow(ax, (0.53, y0), (0.53, y1), color=FAINT, lw=1.1)
    curve_arrow(ax, [(0.82, 0.170), (0.82, 0.075), (0.058, 0.075), (0.058, 0.168)],
                color=ACCENT, lw=1.1, ms=9)
    label(ax, 0.46, 0.108, "行动暴露的几何误差 反过来要求更准的重建", fs=8.0, color=ACCENT)
    label(ax, 0.10, 0.955, "越往下 越靠近闭环", fs=8.4, color=FAINT, ha="left")
    save(fig, "01", "fig01-01")


def fig02():
    fig, ax = canvas(7.0, 3.6)
    y, h = 0.58, 0.20
    xs = [0.03, 0.25, 0.48, 0.74]
    ws = [0.14, 0.15, 0.18, 0.14]
    names = ["观测", "三维几何", "可推演的世界", "动作"]
    cols = [NAVY, BLUE, TEAL, ACCENT]
    for x, w, nm, c in zip(xs, ws, names, cols):
        box(ax, x, y, w, h, nm, fc="white", ec=c, fs=9.2)
    mids = [0.21, 0.44, 0.70]
    for i, xm in enumerate(mids):
        arrow(ax, (xs[i] + ws[i] + 0.002, y + h / 2), (xs[i + 1] - 0.002, y + h / 2),
              color=MUTED, lw=1.2)
        ax.plot([xm, xm], [y - 0.012, y - 0.048], color=FAINT, lw=0.7, ls=(0, (2, 2)))
    fails = [(0.21, "深度歧义 遮挡"), (0.44, "接触 动力学"), (0.70, "本体 延迟")]
    for xm, t in fails:
        label(ax, xm, 0.462, t, fs=7.8, color=MUTED, va="top")

    curve_arrow(ax, [(0.81, y + h + 0.005), (0.81, 0.868), (0.10, 0.868), (0.10, y + h + 0.007)],
                color=NAVY, lw=1.0, ls=":", ms=9)
    label(ax, 0.455, 0.906, "执行之后重新观测", fs=8.0, color=NAVY)

    box(ax, 0.30, 0.135, 0.17, 0.12, "语言目标", fc=SOFT[4], ec=GOLD, fs=8.8)
    curve_arrow(ax, [(0.472, 0.195), (0.552, 0.195), (0.552, y - 0.022)],
                color=GOLD, lw=1.1, ls="--", ms=9)
    label(ax, 0.575, 0.155, "只给目标 不碰几何", fs=7.8, color=GOLD, ha="left")
    save(fig, "01", "fig01-02")


fig01()
fig02()
