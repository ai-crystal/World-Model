# -*- coding: utf-8 -*-
"""第 5 章插图：视频世界模型流水线；相机与物体运动混淆；三种一致性手段。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.0, 3.0)

    box(ax, 0.025, 0.64, 0.110, 0.13, "视频片段", fc="#F7F9FB", ec=MUTED, fs=8.2)
    box(ax, 0.170, 0.64, 0.135, 0.13, "时空分词器", fc="white", ec=NAVY, fs=8.2)
    box(ax, 0.350, 0.64, 0.180, 0.13, "扩散 Transformer", fc="white", ec=ACCENT, fs=8.0)
    box(ax, 0.575, 0.64, 0.100, 0.13, "解码器", fc="white", ec=NAVY, fs=8.2)
    box(ax, 0.715, 0.64, 0.110, 0.13, "生成视频", fc="#F7F9FB", ec=MUTED, fs=8.2)

    arrow(ax, (0.137, 0.705), (0.167, 0.705), color=MUTED, lw=1.0, ms=7)
    arrow(ax, (0.307, 0.705), (0.347, 0.705), color=MUTED, lw=1.0, ms=7)
    arrow(ax, (0.532, 0.705), (0.572, 0.705), color=MUTED, lw=1.0, ms=7)
    arrow(ax, (0.677, 0.705), (0.712, 0.705), color=MUTED, lw=1.0, ms=7)

    grid(ax, 0.380, 0.820, 0.070, 0.065, 4, 4, color="#BFD3E6")
    label(ax, 0.415, 0.905, "潜变量 patch", fs=7.0, color=MUTED)

    # 条件总线
    ax.plot([0.095, 0.445], [0.495, 0.495], color=PURPLE, lw=1.1, zorder=2)
    arrow(ax, (0.440, 0.495), (0.440, 0.635), color=PURPLE, lw=1.2)
    label(ax, 0.452, 0.560, "条件注入", fs=7.4, color=PURPLE, ha="left")

    box(ax, 0.055, 0.32, 0.090, 0.10, "文本", fc="white", ec=PURPLE, fs=8.0)
    box(ax, 0.170, 0.32, 0.090, 0.10, "首帧", fc="white", ec=PURPLE, fs=8.0)
    box(ax, 0.285, 0.32, 0.090, 0.10, "相机", fc="white", ec=PURPLE, fs=8.0)
    box(ax, 0.400, 0.32, 0.090, 0.10, "动作", fc="white", ec=PURPLE, fs=8.0)
    for x in (0.100, 0.215, 0.330, 0.445):
        ax.plot([x, x], [0.422, 0.493], color=PURPLE, lw=0.9, alpha=0.75, zorder=2)
    label(ax, 0.290, 0.255, "条件越强，模型越接近可操控的模拟器", fs=7.4, color=PURPLE)
    save(fig, "05", "fig05-01")


def fig02():
    fig, ax = canvas(7.0, 2.8)
    rows = [("画面：物体相对左移", BLUE, "解释 A：相机右移，物体没动"),
            ("画面：物体相对左移", PINK, "解释 B：相机没动，物体左移")]
    for r, (title, color, expl) in enumerate(rows):
        y = 0.60 - r * 0.36
        label(ax, 0.03, y + 0.155, title, fs=7.8, color=color, ha="left")
        for i in range(2):
            x = 0.06 + i * 0.245
            ax.add_patch(Rectangle((x, y), 0.175, 0.115, facecolor="white",
                                   edgecolor="#CBD5E1", lw=0.9, zorder=2))
            ax.add_patch(Rectangle((x + 0.018, y + 0.028), 0.020, 0.070,
                                   facecolor="#E5E7EB", edgecolor="none", zorder=3))
            ox = x + 0.115 - i * 0.042
            ax.add_patch(Circle((ox, y + 0.060), 0.019, facecolor=color, alpha=0.55,
                                edgecolor=color, lw=1.0, zorder=4))
            if i == 0:
                arrow(ax, (x + 0.182, y + 0.058), (x + 0.240, y + 0.058),
                      color=FAINT, lw=0.9, ms=7)
        box(ax, 0.520, y + 0.015, 0.420, 0.085, expl, fc="#F8FAFC", ec=color, fs=7.8, lw=0.9)

    label(ax, 0.06, 0.075, "两行画面几乎一样，三维里的原因却完全相反", fs=7.6, color=FAINT,
          ha="left")
    save(fig, "05", "fig05-02")


def fig03():
    fig, ax = canvas(7.0, 2.6)

    # (a) 相机注入
    x = 0.06
    label(ax, x + 0.10, 0.90, "注入相机参数", fs=8.2, color=NAVY, weight="bold")
    ax.add_patch(Polygon([[x + 0.03, 0.55], [x + 0.11, 0.45], [x + 0.11, 0.65]],
                         closed=True, facecolor="#EFF4FF", edgecolor=NAVY, lw=1.0, zorder=3))
    for dy in (-0.06, 0.0, 0.06):
        ax.plot([x + 0.115, x + 0.215], [0.55 + dy, 0.55 + 3 * dy], color=NAVY, lw=0.7,
                alpha=0.55, zorder=2)
    label(ax, x + 0.13, 0.33, "每个像素对应一条射线", fs=7.2, color=MUTED)

    # (b) 记忆
    x = 0.37
    label(ax, x + 0.10, 0.90, "保留长上下文", fs=8.2, color=ACCENT, weight="bold")
    for i in range(4):
        ax.add_patch(Rectangle((x + 0.02 + i * 0.045, 0.46), 0.035, 0.10,
                               facecolor="#FEF3EC", edgecolor=ACCENT, lw=0.9,
                               alpha=1 - 0.18 * i, zorder=3))
    arrow(ax, (x + 0.085, 0.43), (x + 0.20, 0.43), color=ACCENT, lw=1.0, ms=7)
    label(ax, x + 0.13, 0.33, "回看之前的帧与状态", fs=7.2, color=MUTED)

    # (c) 几何绑定
    x = 0.68
    label(ax, x + 0.12, 0.90, "绑到三维表示", fs=8.2, color=GREEN, weight="bold")
    point_cloud(ax, x + 0.02, 0.40, 0.20, 0.18, n=90, color=GREEN, size=5, alpha=0.55, seed=7)
    ellipse = Ellipse((x + 0.12, 0.49), 0.16, 0.14, fill=False, edgecolor=GREEN, lw=1.0,
                      linestyle="--", zorder=4)
    ax.add_patch(ellipse)
    label(ax, x + 0.13, 0.33, "用几何约束校正画面", fs=7.2, color=MUTED)

    label(ax, 0.50, 0.10, "三条路可以叠加使用，代价分别是标注、显存与工程复杂度", fs=7.4,
          color=FAINT)
    save(fig, "05", "fig05-03")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
