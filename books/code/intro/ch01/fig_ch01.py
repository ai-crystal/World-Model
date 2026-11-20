# -*- coding: utf-8 -*-
"""第 1 章插图：世界模型的最小闭环 + 五条路线的位置。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(6.9, 3.5)

    ax.add_patch(Rectangle((0.015, 0.10), 0.245, 0.80, facecolor="#F7F9FB",
                           edgecolor="#E2E8F0", lw=0.9, zorder=0))
    ax.add_patch(Rectangle((0.295, 0.10), 0.69, 0.80, facecolor="#FDF8F3",
                           edgecolor="#EBDFCF", lw=0.9, zorder=0))
    label(ax, 0.1375, 0.945, "真实世界", fs=10, color=NAVY, weight="bold")
    label(ax, 0.64, 0.945, "模型内部", fs=10, color=ACCENT, weight="bold")

    box(ax, 0.045, 0.695, 0.185, 0.135, "智能体", fc="white", ec=NAVY, fs=9.4)
    box(ax, 0.045, 0.165, 0.185, 0.215, "环境", fc="white", ec=NAVY, fs=9.4)
    arrow(ax, (0.098, 0.690), (0.098, 0.385), color=ACCENT, lw=1.4)
    label(ax, 0.111, 0.545, r"$\mathbf{a}_t$", fs=10, color=ACCENT, ha="left")
    arrow(ax, (0.196, 0.385), (0.196, 0.690), color=BLUE, lw=1.4)
    label(ax, 0.209, 0.520, r"$\mathbf{o}_t$", fs=10, color=BLUE, ha="left")

    box(ax, 0.335, 0.615, 0.105, 0.155, "编码器", fc="white", ec=MUTED, fs=8.8)
    ax.add_patch(Ellipse((0.495, 0.6925), 0.072, 0.135, facecolor="#EEF2FF",
                         edgecolor=PURPLE, lw=1.2, zorder=3))
    label(ax, 0.495, 0.6925, r"$\mathbf{s}_t$", fs=9.6, color=PURPLE)
    arrow(ax, (0.442, 0.6925), (0.456, 0.6925), color=MUTED, lw=1.1)

    box(ax, 0.545, 0.615, 0.135, 0.155, "转移模型", fc="white", ec=ACCENT, fs=8.8)
    arrow(ax, (0.533, 0.6925), (0.542, 0.6925), color=MUTED, lw=1.1)

    ax.add_patch(Ellipse((0.725, 0.6925), 0.072, 0.135, facecolor="#EEF2FF",
                         edgecolor=PURPLE, lw=1.2, zorder=3))
    label(ax, 0.725, 0.6925, r"$\mathbf{s}_{t+1}$", fs=9.6, color=PURPLE)
    arrow(ax, (0.682, 0.6925), (0.686, 0.6925), color=MUTED, lw=1.1)

    box(ax, 0.775, 0.615, 0.105, 0.155, "解码器", fc="white", ec=MUTED, fs=8.8)
    arrow(ax, (0.763, 0.6925), (0.772, 0.6925), color=MUTED, lw=1.1)
    arrow(ax, (0.882, 0.6925), (0.925, 0.6925), color=BLUE, lw=1.3)
    label(ax, 0.930, 0.6925, "预测观测", fs=8.2, color=BLUE, ha="left")

    curve_arrow(ax, [(0.232, 0.255), (0.3875, 0.255), (0.3875, 0.610)],
                color=BLUE, lw=1.2, ms=9)
    curve_arrow(ax, [(0.232, 0.800), (0.6125, 0.800), (0.6125, 0.772)],
                color=ACCENT, lw=1.2, ms=9)
    label(ax, 0.420, 0.828, r"动作 $\mathbf{a}_t$", fs=8.2, color=ACCENT)

    label(ax, 0.645, 0.165, "训练用真实观测校正　·　使用只靠模型往下推", fs=8, color=MUTED)
    save(fig, "01", "fig01-01")


def fig02():
    fig, ax = plt.subplots(figsize=(6.9, 4.3))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    clean(ax, grid=False, spines=("left", "bottom"))
    ax.set_xlabel("状态用什么表示　→　越往右越显式", fontsize=9.5, color=MUTED)
    ax.set_ylabel("预测发生在什么空间　→　越往上越接近像素", fontsize=9.5, color=MUTED)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#9CA3AF")

    ax.add_patch(Rectangle((0.2, 0.2), 9.6, 9.4, facecolor="#FCFCFD", edgecolor="none", zorder=0))
    ax.axhline(5, color="#E5E7EB", lw=0.9, zorder=1)
    ax.axvline(5, color="#E5E7EB", lw=0.9, zorder=1)

    pts = [
        (2.0, 7.6, "视频生成", "Sora · Genie · Cosmos", PINK, "像素 → 像素"),
        (4.6, 4.7, "潜空间动态", "Dreamer · MuZero · TD-MPC", TEAL, "潜向量 → 潜向量"),
        (7.4, 3.1, "表征预测", "I-JEPA · V-JEPA", PURPLE, "特征 → 特征"),
        (8.4, 7.0, "三维世界模型", "占用栅格 · 点云 · 3DGS", BLUE, "几何 → 几何"),
        (6.2, 8.3, "混合路线", "视频 + 几何约束", GOLD, "像素与几何互校"),
    ]
    for x, y, name, sub, c, mode in pts:
        ax.scatter([x], [y], s=260, color=c, alpha=0.16, edgecolor="none", zorder=3)
        ax.scatter([x], [y], s=60, color=c, edgecolor="white", linewidth=1.2, zorder=4)
        label(ax, x, y + 0.55, name, fs=10, color=c, weight="bold")
        label(ax, x, y - 0.62, sub, fs=7.8, color=MUTED)
        label(ax, x, y - 1.25, mode, fs=7.4, color=FAINT)

    label(ax, 0.55, 9.55, "看得见的画面", fs=8, color=FAINT, ha="left")
    label(ax, 0.55, 0.55, "看不见的表征", fs=8, color=FAINT, ha="left")
    frame_note(ax, "位置只表示大致取向，不代表优劣", x=9.4, y=0.35)
    save(fig, "01", "fig01-02")


if __name__ == "__main__":
    fig01()
    fig02()
