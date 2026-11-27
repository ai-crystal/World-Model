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
    save(fig, "01", "fig01-04")


def fig03():
    fig, ax = canvas(6.9, 4.4)

    cols = ["像素\n64×64×3", "潜向量\n32 维", "预训练特征\n1024 维", "点云与占用"]
    rows = ["杯子会不会掉", "手爪会不碰积木", "杯子什么颜色",
            "绕到另一侧看", "5 N 推力的后果"]
    cells = [
        [("靠学到的规则", 2), ("看编码目标", 2), ("通常不行", 0), ("可以算几何", 3)],
        [("深度易错", 1), ("看编码目标", 2), ("弱", 1), ("可以算距离", 3)],
        [("可以", 3), ("生成式可以", 2), ("弱", 1), ("不行", 0)],
        [("不行", 0), ("不行", 0), ("不行", 0), ("可以", 3)],
        [("不行", 0), ("不行", 0), ("不行", 0), ("不行", 0)],
    ]
    fills = {0: "#F3F4F6", 1: "#FBE3CE", 2: "#F3C892", 3: "#CFE3D4"}
    tcol = {0: FAINT, 1: INK, 2: INK, 3: "#14532D"}
    note = {0: "读不出来", 1: "很弱", 2: "取决于训练目标", 3: "能直接读"}

    x0, w = 0.315, 0.160
    ytop, hh, step = 0.880, 0.100, 0.128
    for j, c in enumerate(cols):
        label(ax, x0 + w * j + w / 2, 0.945, c, fs=8.2, color=INK, weight="bold")
    for i, r in enumerate(rows):
        y = ytop - hh - i * step
        label(ax, 0.295, y + hh / 2, r, fs=8.4, color=INK, ha="right")
        for j in range(4):
            txt, lv = cells[i][j]
            ax.add_patch(Rectangle((x0 + w * j + 0.004, y), w - 0.008, hh,
                                   facecolor=fills[lv], edgecolor="white", lw=1.4, zorder=2))
            label(ax, x0 + w * j + w / 2, y + hh / 2, txt, fs=7.8, color=tcol[lv])

    xs = [0.04, 0.20, 0.30, 0.40]
    label(ax, 0.040, 0.115, "色块", fs=8, color=MUTED, ha="left")
    for k, (lv, x) in enumerate(zip([0, 1, 2, 3], [0.115, 0.245, 0.415, 0.600])):
        ax.add_patch(Rectangle((x, 0.100), 0.034, 0.032, facecolor=fills[lv],
                               edgecolor="white", lw=1.0, zorder=3))
        label(ax, x + 0.042, 0.115, note[lv], fs=7.6, color=MUTED, ha="left")
    label(ax, 0.040, 0.045, "纵向对比四列，横向对比五行；最后一整行全灰，说明它超出了这四种状态的表达能力",
          fs=7.4, color=FAINT, ha="left")
    save(fig, "01", "fig01-02")


def fig04():
    fig, ax = canvas(6.9, 4.1)

    ax.add_patch(Rectangle((0.290, 0.640), 0.680, 0.258, facecolor="#FDF8F3",
                           edgecolor="#EBDFCF", lw=0.8, ls="--", zorder=0))
    label(ax, 0.292, 0.912, "数据覆盖到的分支", fs=7.8, color=ACCENT, ha="left")
    ax.add_patch(Rectangle((0.290, 0.170), 0.680, 0.330, facecolor="#F8FAFC",
                           edgecolor="#E2E8F0", lw=0.8, ls="--", zorder=0))
    label(ax, 0.292, 0.512, "数据里没有的分支", fs=7.8, color=SLATE, ha="left")

    ax.add_patch(Ellipse((0.112, 0.560), 0.090, 0.140, facecolor="#EEF2FF",
                         edgecolor=PURPLE, lw=1.2, zorder=4))
    label(ax, 0.112, 0.560, r"$\mathbf{s}_t$", fs=10, color=PURPLE)
    label(ax, 0.112, 0.452, "当前状态", fs=7.6, color=MUTED)

    box(ax, 0.320, 0.700, 0.150, 0.095, r"动作 $\mathbf{a}$", fc="white", ec=ACCENT, fs=8.4)
    box(ax, 0.320, 0.245, 0.150, 0.095, r"动作 $\mathbf{a}'$", fc="white", ec=SLATE, fs=8.4, ls="--")
    arrow(ax, (0.160, 0.600), (0.316, 0.740), color=ACCENT, lw=1.2)
    arrow(ax, (0.152, 0.518), (0.316, 0.292), color=SLATE, lw=1.1, ls="--")

    box(ax, 0.780, 0.700, 0.150, 0.095, "箱子继续晃", fc="white", ec=INK, fs=8.4)
    box(ax, 0.780, 0.245, 0.150, 0.095, "结果未知", fc="#F8FAFC", ec=SLATE, fs=8.4, ls="--", tc=SLATE)
    arrow(ax, (0.475, 0.7475), (0.776, 0.7475), color=INK, lw=1.2)
    arrow(ax, (0.475, 0.2925), (0.776, 0.2925), color=SLATE, lw=1.1, ls="--")

    box(ax, 0.500, 0.930, 0.210, 0.062, r"混淆因子 $\mathbf{c}$  箱子歪",
        fc="#FEF3EC", ec=ACCENT, fs=7.4)
    curve_arrow(ax, [(0.560, 0.928), (0.560, 0.870), (0.452, 0.830), (0.452, 0.800)],
                color=ACCENT, lw=0.9, ls="--", ms=7)
    curve_arrow(ax, [(0.650, 0.928), (0.650, 0.870), (0.800, 0.830), (0.800, 0.800)],
                color=ACCENT, lw=0.9, ls="--", ms=7)

    label(ax, 0.040, 0.100, "数据里“伸手”九成出现在歪箱子上，条件预测把“歪”的后果一并学进去",
          fs=7.6, color=MUTED, ha="left")
    label(ax, 0.040, 0.040, "干预要问的是：箱子正的时候去推它，会怎样", fs=7.6, color=SLATE, ha="left")
    save(fig, "01", "fig01-03")


def fig05():
    fig, ax = canvas(6.6, 4.0)

    steps = [
        (0.790, "能复现吗", "换一个种子，换一段输入"),
        (0.545, "动作起作用吗", "固定首帧，只改动作"),
        (0.300, "物理量守恒吗", "数物体个数，看长时漂移"),
    ]
    for yb, t, sub in steps:
        box(ax, 0.045, yb, 0.430, 0.145, "", fc="white", ec=INK, lw=1.3)
        label(ax, 0.260, yb + 0.098, t, fs=9.4, color=INK, weight="bold")
        label(ax, 0.260, yb + 0.040, sub, fs=7.4, color=MUTED)

    for ytop, ybot in ((0.788, 0.692), (0.543, 0.447)):
        arrow(ax, (0.200, ytop), (0.200, ybot), color=GREEN, lw=1.3)
        label(ax, 0.180, (ytop + ybot) / 2, "过", fs=7.8, color=GREEN, ha="right")

    box(ax, 0.590, 0.300, 0.375, 0.635, "", fc="#F8FAFC", ec=SLATE, lw=1.0, ls="--")
    label(ax, 0.610, 0.878, "当作生成工具的演示", fs=8.8, color=SLATE, ha="left")
    note_lines = ["样片是品质证据，不是能力证据",
                  "要问成功率与失败模式",
                  "先读作者自己写的局限",
                  "三步都不过，就先不进选型"]
    for i, t in enumerate(note_lines):
        label(ax, 0.620, 0.790 - i * 0.105, t, fs=7.4, color=MUTED, ha="left")

    for yb in (0.790, 0.545, 0.300):
        arrow(ax, (0.477, yb + 0.0725), (0.586, yb + 0.0725), color=SLATE, lw=0.9, ls="--", ms=7)
    label(ax, 0.533, 0.352, "不过", fs=7.4, color=SLATE)

    box(ax, 0.045, 0.045, 0.430, 0.170, "", fc="#ECFDF5", ec=GREEN, lw=1.3)
    label(ax, 0.260, 0.155, "值得研究它的内部机制", fs=9.0, color="#14532D", weight="bold")
    label(ax, 0.260, 0.090, "这时再问状态、动作、证据三件事", fs=7.4, color="#14532D")
    arrow(ax, (0.200, 0.298), (0.200, 0.220), color=GREEN, lw=1.3)
    save(fig, "01", "fig01-05")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
