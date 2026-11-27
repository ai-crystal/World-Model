# -*- coding: utf-8 -*-
"""第 4 章插图：掩码方式对比 / I-JEPA 的两条路径。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa

N = 14


def _grid(ax, x0, y0, w, h, cells_target, color=ACCENT, ctx_color="#F3F4F6"):
    cw, ch = w / N, h / N
    ax.add_patch(Rectangle((x0, y0), w, h, facecolor=ctx_color, edgecolor="#D1D5DB",
                           lw=0.6, zorder=1))
    for (i, j) in cells_target:
        ax.add_patch(Rectangle((x0 + i * cw, y0 + j * ch), cw, ch, facecolor=color,
                               edgecolor="none", alpha=0.85, zorder=2))
    grid(ax, x0, y0, w, h, N, N, color="#D1D5DB", lw=0.5)


def fig1():
    fig, ax = canvas(7.0, 3.5)

    # 左：四块
    blocks = [(1, 2, 4, 5), (8, 1, 4, 4), (4, 9, 5, 3), (10, 9, 3, 4)]
    cells = []
    for (i0, j0, wi, hi) in blocks:
        for i in range(i0, i0 + wi):
            for j in range(j0, j0 + hi):
                if i < N and j < N:
                    cells.append((i, j))
    _grid(ax, 0.045, 0.180, 0.260, 0.640, cells)
    label(ax, 0.175, 0.105, "目标块 ×4　占一半以上", fs=8.6, color=ACCENT)
    ax.annotate("上下文", xy=(0.070, 0.760), xytext=(0.075, 0.865), fontsize=8.2,
                color=MUTED, ha="left",
                arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=0.8))
    label(ax, 0.175, 0.045, "多块掩码", fs=9.4, color=NAVY, weight="bold")

    # 右：单块
    cells2 = []
    for i in range(4, 10):
        for j in range(4, 10):
            cells2.append((i, j))
    _grid(ax, 0.560, 0.180, 0.260, 0.640, cells2, color="#C7CBD1")
    label(ax, 0.690, 0.105, "目标块 ×1　被上下文完全包围", fs=8.6, color=SLATE)
    label(ax, 0.690, 0.045, "单块掩码", fs=9.4, color=NAVY, weight="bold")

    # 中间说明
    ax.annotate("", xy=(0.545, 0.500), xytext=(0.330, 0.500),
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=1.2))
    label(ax, 0.437, 0.535, "换一种挖法", fs=8.2, color=MUTED)
    label(ax, 0.437, 0.330, "每块都被邻居包围", fs=8.0, color=MUTED)
    label(ax, 0.437, 0.275, "靠插值可解", fs=8.0, color=MUTED)

    save(fig, "04", "fig04-01")


def fig2():
    fig, ax = canvas(7.0, 3.9)

    # 上下文一路
    box(ax, 0.020, 0.700, 0.110, 0.110, "上下文块", fc="#F3F4F6", ec=SLATE, fs=7.8)
    arrow(ax, (0.132, 0.755), (0.168, 0.755), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    box(ax, 0.170, 0.700, 0.125, 0.110, "编码器 ViT", fc="white", ec=MUTED, fs=8.4)
    arrow(ax, (0.297, 0.755), (0.333, 0.755), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    ax.add_patch(Rectangle((0.335, 0.706), 0.115, 0.098, facecolor="#EEF2FF",
                           edgecolor=BLUE, lw=1.0, zorder=3))
    label(ax, 0.3925, 0.755, "上下文\n表征", fs=7.8, color=BLUE)
    arrow(ax, (0.452, 0.755), (0.492, 0.755), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    box(ax, 0.495, 0.700, 0.135, 0.110, "预测器\n（窄 ViT）", fc="white", ec=ACCENT, fs=8.0)
    arrow(ax, (0.632, 0.755), (0.672, 0.755), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    ax.add_patch(Rectangle((0.675, 0.706), 0.130, 0.098, facecolor="#EEF2FF",
                           edgecolor=BLUE, lw=1.0, zorder=3))
    label(ax, 0.740, 0.755, "预测的\n目标表征", fs=7.8, color=BLUE)

    # 目标位置编码
    box(ax, 0.495, 0.545, 0.135, 0.085, "目标位置编码", fc="#FFFBEB", ec=GOLD, fs=7.6)
    arrow(ax, (0.5625, 0.632), (0.5625, 0.696), color=GOLD, lw=1.0, shrinkA=1, shrinkB=1)

    # 目标一路
    box(ax, 0.020, 0.230, 0.110, 0.110, "完整图像", fc="#F3F4F6", ec=SLATE, fs=7.8)
    arrow(ax, (0.132, 0.285), (0.168, 0.285), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    box(ax, 0.170, 0.230, 0.125, 0.110, "目标编码器", fc="#F5F3FF", ec=PURPLE, fs=7.8)
    arrow(ax, (0.297, 0.285), (0.333, 0.285), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    ax.add_patch(Rectangle((0.335, 0.236), 0.115, 0.098, facecolor="#F5F3FF",
                           edgecolor=PURPLE, lw=1.0, zorder=3))
    label(ax, 0.3925, 0.285, "目标块的\n真实表征", fs=7.4, color=PURPLE)

    # 动量
    arrow(ax, (0.2325, 0.696), (0.2325, 0.344), color=PURPLE, lw=1.0, ls=(0, (1, 2.2)),
          shrinkA=1, shrinkB=1, ms=6)
    label(ax, 0.2205, 0.520, "动量拷贝", fs=7.4, color=PURPLE, ha="right")

    # 损失
    box(ax, 0.700, 0.400, 0.115, 0.100, "损失", fc="white", ec=INK, fs=8.8)
    arrow(ax, (0.740, 0.702), (0.752, 0.504), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    arrow(ax, (0.452, 0.262), (0.697, 0.432), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)

    ax.add_patch(Circle((0.610, 0.360), 0.012, facecolor="white", edgecolor=ACCENT,
                        lw=1.0, zorder=6))
    ax.plot([0.602, 0.618], [0.352, 0.368], color=ACCENT, lw=1.0, zorder=7)
    label(ax, 0.600, 0.308, "停止梯度", fs=7.4, color=ACCENT)

    arrow(ax, (0.735, 0.504), (0.655, 0.700), color=ACCENT, lw=1.1, ls=(0, (3, 2)),
          shrinkA=1, shrinkB=1)
    label(ax, 0.755, 0.610, "梯度", fs=7.4, color=ACCENT, ha="left")
    save(fig, "04", "fig04-02")


def fig3():
    fig, ax = new(6.6, 3.4)
    s = np.linspace(0.05, 0.30, 400)
    ax.set_xlim(0.05, 0.30)
    ax.set_ylim(-0.02, 1.05)
    clean(ax, grid=True, spines=("left", "bottom"))
    specs = [(1, MUTED, (0, (2, 2)), "k = 1", 0.992),
             (4, ACCENT, "-", "k = 4", 0.842),
             (8, BLUE, (0, (5, 2)), "k = 8", 0.642)]
    for k, c, ls, lab, ly in specs:
        ctx = np.clip(1 - k * s, 0, 1)
        ax.plot(s, ctx, color=c, lw=1.8, ls=ls, zorder=3)
        ax.text(0.056, ly, lab, fontsize=8.6, color=c, ha="left", va="center")

    ax.axvline(0.175, color=FAINT, lw=0.8, ls=(0, (3, 3)), zorder=1)
    ax.plot([0.175], [0.30], "o", color=ACCENT, ms=6, mec="white", mew=1.0, zorder=5)
    ax.annotate("I-JEPA 的取值\n每块 0.175，四块\n上下文剩 0.30",
                xy=(0.175, 0.30), xytext=(0.198, 0.50), fontsize=8.2, color=ACCENT,
                ha="left", va="center",
                arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=0.9, shrinkA=3, shrinkB=5))
    ax.set_xlabel("每个目标块占全图的比例")
    ax.set_ylabel("进入编码器的上下文比例")
    ax.set_xticks([0.05, 0.10, 0.15, 0.20, 0.25, 0.30])
    ax.set_yticks([0, 0.25, 0.50, 0.75, 1.0])
    save(fig, "04", "fig04-03")


def fig4():
    fig, ax = canvas(7.2, 3.8)

    # 第一行：上下文一路
    box(ax, 0.020, 0.720, 0.150, 0.150, "", fc="white", ec=SLATE)
    label(ax, 0.095, 0.815, "图像", fs=8.6)
    label(ax, 0.095, 0.762, "196 个块", fs=7.6, color=MUTED)

    box(ax, 0.205, 0.720, 0.215, 0.150, "", fc="#F5F8FF", ec=BLUE)
    label(ax, 0.3125, 0.845, "编码器 1280 维", fs=8.2, color=BLUE)
    label(ax, 0.3125, 0.800, "32 层 632M 参数", fs=7.4, color=MUTED)
    label(ax, 0.3125, 0.764, "只看上下文 59 块", fs=7.4, color=MUTED)

    box(ax, 0.455, 0.720, 0.215, 0.150, "", fc="#FDF2E9", ec=ACCENT)
    label(ax, 0.5625, 0.845, "预测器 384 维", fs=8.2, color=ACCENT)
    label(ax, 0.5625, 0.800, "12 层 21M 参数", fs=7.4, color=MUTED)
    label(ax, 0.5625, 0.764, "上下文加目标占位", fs=7.4, color=MUTED)

    box(ax, 0.705, 0.720, 0.275, 0.150, "", fc="white", ec=ACCENT)
    label(ax, 0.8425, 0.845, "线性投影到 1280 维", fs=8.2)
    label(ax, 0.8425, 0.790, "输出 137 个位置", fs=7.6, color=MUTED)

    arrow(ax, (0.172, 0.795), (0.203, 0.795), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    arrow(ax, (0.422, 0.795), (0.453, 0.795), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    arrow(ax, (0.672, 0.795), (0.703, 0.795), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)

    # 第二行：目标一路
    box(ax, 0.020, 0.450, 0.400, 0.135, "", fc="white", ec=SLATE)
    label(ax, 0.220, 0.540, "目标编码器（动量跟随）", fs=8.2, color=SLATE)
    label(ax, 0.220, 0.487, "看完整图，取目标位置的输出", fs=7.6, color=MUTED)

    ax.add_patch(Ellipse((0.640, 0.330), 0.150, 0.115, facecolor="#FDF2E9",
                         edgecolor=ACCENT, lw=1.1, zorder=3))
    label(ax, 0.640, 0.330, "平方距离", fs=8.4, color=ACCENT)

    arrow(ax, (0.860, 0.717), (0.700, 0.372), color=ACCENT, lw=1.0, rad=0.16,
          shrinkA=3, shrinkB=4)
    label(ax, 0.800, 0.505, "预测", fs=7.8, color=ACCENT, ha="left")
    arrow(ax, (0.422, 0.500), (0.592, 0.352), color=SLATE, lw=1.0, rad=-0.12,
          shrinkA=3, shrinkB=4)
    label(ax, 0.420, 0.410, "标准答案", fs=7.8, color=SLATE, ha="left")

    # 梯度回传（虚线）
    curve_arrow(ax, [(0.605, 0.245), (0.3125, 0.245), (0.3125, 0.712)],
                color=BLUE, lw=1.0, ls=(0, (4, 2)), ms=7)
    label(ax, 0.340, 0.205, "梯度只回到预测器与编码器", fs=7.8, color=BLUE, ha="left")

    box(ax, 0.020, 0.090, 0.960, 0.070, "", fc="#F9FAFB", ec="#E5E7EB")
    label(ax, 0.500, 0.125, "位置编码只加在目标占位上，编码器不知道被挖掉的内容", fs=8.0,
          color=MUTED)

    frame_note(ax, "维度与层数取自公开配置，参数量按每层 12d² 估算", x=0.985, y=0.015)
    save(fig, "04", "fig04-04")


def fig5():
    fig, ax = new(6.8, 3.5)
    ep = np.linspace(0, 300, 600)
    ax.set_xlim(0, 300)
    ax.set_ylim(0, 1.34)
    clean(ax, grid=True, spines=("left", "bottom"))

    warm = 40.0
    lr = np.where(ep < warm, ep / warm, 0.5 * (1 + np.cos(np.pi * (ep - warm) / (300 - warm))))
    wd = 0.06 + 0.34 * (ep / 300)
    mom = 0.996 + 0.004 * (1 - (1 - ep / 300) ** 2)

    ax.plot(ep, lr, color=BLUE, lw=1.8, label="学习率（相对峰值）", zorder=3)
    ax.plot(ep, (wd - 0.04) / 0.40, color=GREEN, lw=1.8, label="权重衰减（归一化）", zorder=3)
    ax.plot(ep, (mom - 0.9955) / 0.0045, color=ACCENT, lw=1.8, label="目标动量（归一化）", zorder=3)

    ax.plot([warm, warm], [0, 1.03], color=FAINT, lw=0.8, ls=(0, (3, 3)), zorder=1)
    ax.text(warm + 6, 1.05, "预热结束", fontsize=8.0, color=FAINT)

    ax.set_xlabel("训练 epoch")
    ax.set_ylabel("归一化取值")
    ax.set_xticks([0, 50, 100, 150, 200, 250, 300])
    ax.set_yticks([0, 0.25, 0.50, 0.75, 1.0])
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0.995), ncol=3,
              handlelength=1.8, fontsize=8.4, columnspacing=1.6, handletextpad=0.6)
    ax.text(105, 0.04, "示意，三条曲线各自归一化后叠画", fontsize=7.8, color=FAINT, va="bottom")
    save(fig, "04", "fig04-05")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
