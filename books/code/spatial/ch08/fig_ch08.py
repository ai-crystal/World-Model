# -*- coding: utf-8 -*-
"""第 8 章插图：世界模型在驾驶栈里的位置、三条路线的分工。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.1, 4.1)
    main = ["传感器", "感知", "占用预测", "规划", "控制"]
    xs = [0.020, 0.215, 0.410, 0.620, 0.820]
    ws = [0.150, 0.150, 0.160, 0.150, 0.150]
    cols = [NAVY, BLUE, TEAL, GOLD, ACCENT]
    for x, w, t, c in zip(xs, ws, main, cols):
        box(ax, x, 0.560, w, 0.140, t, fc="white", ec=c, fs=8.6)
    for i in range(4):
        arrow(ax, (xs[i] + ws[i] + 0.006, 0.630), (xs[i + 1] - 0.006, 0.630), color=MUTED, lw=1.2)

    label(ax, 0.490, 0.525, "接在感知后面", fs=7.4, color=TEAL)

    box(ax, 0.180, 0.790, 0.230, 0.120, "生成式世界模型", fc=SOFT[4], ec=PINK, fs=8.6)
    arrow(ax, (0.295, 0.787), (0.295, 0.705), color=PINK, lw=1.1, ls="--")
    label(ax, 0.307, 0.735, "造数据 训感知", fs=7.4, color=PINK, ha="left")

    box(ax, 0.560, 0.150, 0.250, 0.120, "隐空间推演　候选轨迹打分", fc=SOFT[4], ec=GOLD, fs=8.0)
    arrow(ax, (0.685, 0.273), (0.685, 0.557), color=GOLD, lw=1.1, ls="--")
    label(ax, 0.716, 0.395, "嵌进规划", fs=7.4, color=GOLD, ha="center", rot=90)

    box(ax, 0.180, 0.150, 0.250, 0.120, "闭环仿真　重放与造场景", fc=SOFT[0], ec=BLUE, fs=8.0)
    curve_arrow(ax, [(0.430, 0.210), (0.520, 0.210)], color=BLUE, lw=1.0, ls="--")
    label(ax, 0.180, 0.095, "生成的数据灌回训练", fs=7.4, color=BLUE)
    save(fig, "08", "fig08-01")


def fig02():
    fig, ax = canvas(7.1, 4.3)
    cards = [
        (0.020, "占用预测", TEAL, ["体素占据", "未来的体素", "几何精度", "小物体被格子吃掉"]),
        (0.350, "视频生成", PINK, ["多视角图像", "未来的画面", "感知质量", "物理一致性弱"]),
        (0.680, "生成式规划", GOLD, ["图像与历史", "轨迹与得分", "驾驶表现", "说不清为什么"]),
    ]
    rows = ["输入", "输出", "评价看什么", "短板"]
    for x, name, c, vals in cards:
        ax.add_patch(Rectangle((x, 0.060), 0.300, 0.760, facecolor="#FCFCFD",
                               edgecolor="#E8EAED", lw=0.8, zorder=1))
        label(ax, x + 0.150, 0.775, name, fs=9.6, color=c, weight="bold")
        for i, (r, v) in enumerate(zip(rows, vals)):
            y = 0.640 - i * 0.155
            label(ax, x + 0.150, y + 0.052, r, fs=7.6, color=FAINT)
            label(ax, x + 0.150, y, v, fs=8.4, color=INK)
            if i < 3:
                ax.plot([x + 0.035, x + 0.265], [y - 0.062, y - 0.062],
                        color="#EEF0F2", lw=0.8, zorder=2)
    label(ax, 0.500, 0.905, "锚点不同　不能跨着比", fs=8.6, color=INK)
    save(fig, "08", "fig08-02")


fig01()
fig02()
