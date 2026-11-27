# -*- coding: utf-8 -*-
"""第 2 章插图：RSSM 的两条通路、潜空间超越、CEM 的收缩。"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *


def fig01():
    fig, ax = canvas(7.0, 3.5)

    # 上：先验链路
    box(ax, 0.03, 0.62, 0.185, 0.16, "上一步的\n$\\mathbf{h}_{t-1},\\mathbf{z}_{t-1}$", fc="white", ec=MUTED, fs=8.2)
    box(ax, 0.245, 0.62, 0.105, 0.16, "循环\n$f_\\theta$", fc="white", ec=INK, fs=8.2)
    ax.add_patch(Ellipse((0.435, 0.70), 0.085, 0.13, facecolor="#F3F4F6",
                         edgecolor=INK, lw=1.1, zorder=3))
    label(ax, 0.435, 0.70, r"$\mathbf{h}_t$", fs=9.4)
    box(ax, 0.520, 0.62, 0.165, 0.16, "先验\n$p(\\mathbf{z}_t\\mid\\mathbf{h}_t)$", fc="white", ec=PURPLE, fs=8.0)
    ax.add_patch(Ellipse((0.775, 0.70), 0.095, 0.13, facecolor="#F5F3FF",
                         edgecolor=PURPLE, lw=1.1, zorder=3))
    label(ax, 0.775, 0.70, r"$\hat{\mathbf{z}}_t$", fs=9.4, color=PURPLE)

    arrow(ax, (0.218, 0.70), (0.242, 0.70), color=MUTED, lw=1.1)
    arrow(ax, (0.352, 0.70), (0.390, 0.70), color=MUTED, lw=1.1)
    arrow(ax, (0.480, 0.70), (0.517, 0.70), color=MUTED, lw=1.1)
    arrow(ax, (0.688, 0.70), (0.725, 0.70), color=PURPLE, lw=1.1)

    # 下：后验链路
    box(ax, 0.03, 0.18, 0.135, 0.16, "当前帧\n$\\mathbf{o}_t$", fc="white", ec=NAVY, fs=8.2)
    box(ax, 0.195, 0.18, 0.115, 0.16, "编码器", fc="white", ec=BLUE, fs=8.2)
    box(ax, 0.340, 0.18, 0.215, 0.16, "后验\n$q(\\mathbf{z}_t\\mid\\mathbf{h}_t,\\mathbf{o}_t)$", fc="white", ec=BLUE, fs=8.0)
    ax.add_patch(Ellipse((0.775, 0.26), 0.095, 0.13, facecolor="#EFF4FF",
                         edgecolor=BLUE, lw=1.1, zorder=3))
    label(ax, 0.775, 0.26, r"$\mathbf{z}_t$", fs=9.4, color=BLUE)
    box(ax, 0.880, 0.18, 0.115, 0.16, "解码器", fc="white", ec=FAINT, fs=7.4, ls=(0, (3, 2)))

    arrow(ax, (0.168, 0.26), (0.192, 0.26), color=NAVY, lw=1.1)
    arrow(ax, (0.313, 0.26), (0.337, 0.26), color=BLUE, lw=1.1)
    arrow(ax, (0.558, 0.26), (0.725, 0.26), color=BLUE, lw=1.1)
    arrow(ax, (0.825, 0.26), (0.877, 0.26), color=FAINT, lw=1.0)

    # h_t 也进后验
    curve_arrow(ax, [(0.435, 0.632), (0.435, 0.345)], color=INK, lw=1.0, ms=8, ls=(0, (3, 2)))
    label(ax, 0.455, 0.400, "$\\mathbf{h}_t$", fs=8.2, ha="left")

    # KL
    arrow(ax, (0.775, 0.328), (0.775, 0.630), color=ACCENT, lw=1.2, style="<|-|>", ms=8)
    label(ax, 0.792, 0.478, "KL", fs=8.6, color=ACCENT, ha="left")

    label(ax, 0.700, 0.960, "想象时只走上排　训练时才有下排", fs=8.4, color=MUTED)
    label(ax, 0.937, 0.135, "仅训练时用", fs=7.2, color=FAINT)
    frame_note(ax, "实线为可微路径　虚线表示条件输入", y=0.02)
    save(fig, "02", "fig02-01")


def fig02():
    fig, ax = canvas(7.0, 2.6)

    # 后验轨迹（上）
    ys, yp = 0.70, 0.26
    xs = [0.08, 0.28, 0.48, 0.68]
    for x in xs:
        ax.scatter([x], [ys], s=95, facecolor="#EFF4FF", edgecolor=BLUE, lw=1.1, zorder=4)
        ax.scatter([x], [yp], s=95, facecolor="#F5F3FF", edgecolor=PURPLE, lw=1.1, zorder=4)
    ax.plot([0.08, 0.68], [ys, ys], color=BLUE, lw=1.0, ls=(0, (4, 3)), zorder=2)
    ax.plot([0.08, 0.68], [yp, yp], color=PURPLE, lw=1.0, ls=(0, (4, 3)), zorder=2)
    label(ax, 0.02, ys, r"$\mathbf{z}$", fs=8.6, color=BLUE, ha="right")
    label(ax, 0.02, yp, r"$\hat{\mathbf{z}}$", fs=8.6, color=PURPLE, ha="right")
    label(ax, 0.840, 0.850, "后验轨迹　用观测", fs=8.2, color=BLUE, ha="left")
    label(ax, 0.840, 0.150, "先验推演　不用观测", fs=8.2, color=PURPLE, ha="left")

    # 一步匹配与多步匹配
    arrow(ax, (0.28, ys - 0.030), (0.28, yp + 0.030), color=ACCENT, lw=1.1, style="<|-|>", ms=7)
    label(ax, 0.295, 0.480, "$d=1$", fs=8.0, color=ACCENT, ha="left")

    for d, x in ((2, 0.48), (3, 0.68)):
        pass
    arrow(ax, (0.48, ys - 0.030), (0.48, yp + 0.030), color=ACCENT, lw=1.1, style="<|-|>", ms=7, ls=(0, (4, 3)))
    label(ax, 0.495, 0.480, "$d=2$", fs=8.0, color=ACCENT, ha="left")
    arrow(ax, (0.68, ys - 0.030), (0.68, yp + 0.030), color=ACCENT, lw=1.1, style="<|-|>", ms=7, ls=(0, (2, 2)))
    label(ax, 0.695, 0.480, "$d=3$", fs=8.0, color=ACCENT, ha="left")

    # 多步推演的箭头
    for x0, x1 in ((0.08, 0.28), (0.28, 0.48), (0.48, 0.68)):
        arrow(ax, (x0 + 0.022, yp), (x1 - 0.022, yp), color=FAINT, lw=1.0, ms=7)
        arrow(ax, (x0 + 0.022, ys), (x1 - 0.022, ys), color=FAINT, lw=1.0, ms=7)

    label(ax, 0.840, 0.500, "每个步长 $d$\n各算一次 KL", fs=8.2, color=MUTED, ha="left")
    frame_note(ax, "示意图　$d$ 取 1 到十几步", x=0.62, y=0.03)
    save(fig, "02", "fig02-02")


def fig03():
    rng = np.random.default_rng(7)
    fig, axs = plt.subplots(1, 3, figsize=(7.0, 2.4))
    titles = ["第 1 轮", "第 3 轮", "第 6 轮"]
    sig = [0.32, 0.14, 0.06]
    for ax, t, s in zip(axs, titles, sig):
        ax.set_xlim(-1.05, 1.05)
        ax.set_ylim(-1.05, 1.05)
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
        for sp in ("left", "bottom"):
            ax.spines[sp].set_color("#9CA3AF")
            ax.spines[sp].set_linewidth(0.8)
        pts = rng.normal(0, s, (55, 2))
        ax.scatter(pts[:, 0], pts[:, 1], s=10, color="#CBD5E1", zorder=3, linewidths=0)
        r = (pts ** 2).sum(1)
        idx = np.argsort(r)[:6]
        ax.scatter(pts[idx, 0], pts[idx, 1], s=24, color=ACCENT, zorder=4,
                   edgecolor="white", linewidth=0.6)
        ax.add_patch(Ellipse((0, 0), 4 * s, 4 * s, fill=False, edgecolor=PURPLE,
                             lw=1.1, ls=(0, (4, 3)), zorder=5))
        ax.plot([0], [0], marker="+", color=PURPLE, ms=9, mew=1.2, zorder=6)
        ax.text(0, 0.88, t, fontsize=9.0, color=INK, ha="center", va="center")
        ax.set_xlabel("动作第 1 维", fontsize=7.8, color=MUTED, labelpad=2)
        ax.set_ylabel("动作第 2 维", fontsize=7.8, color=MUTED, labelpad=3)
        ax.tick_params(length=0)
    fig.subplots_adjust(wspace=0.45, top=0.88, bottom=0.20, left=0.07, right=0.985)
    fig.text(0.01, 0.965, "灰点为候选序列　橙点为精英　虚线为当前分布",
             fontsize=7.8, color=MUTED, ha="left", va="center")
    fig.text(0.5, 0.015, "示意　三轮里搜索范围单调收缩", fontsize=7.4,
             color=FAINT, ha="center", va="center")
    save(fig, "02", "fig02-03")


def fig05():
    """折扣质量随视野的累积。"""
    import numpy as np
    fig, ax = new(6.6, 3.3)
    clean(ax, grid=True)
    ax.set_xlim(0, 50); ax.set_ylim(0, 1.02)

    H = np.arange(0, 51)
    for g, c, ls in [(0.90, BLUE, (0, (5, 3))), (0.95, TEAL, (0, (3, 2))),
                     (0.99, ACCENT, "-")]:
        ax.plot(H, 1 - g ** H, color=c, lw=1.6, ls=ls, zorder=3)
        y12 = 1 - g ** 12
        ax.plot([12], [y12], marker="o", ms=4.2, color=c, zorder=5)
        tx, ty, ha = (14.0, 0.015, "left") if g == 0.99 else (10.4, y12 + 0.075, "right")
        ax.text(tx, ty if g == 0.99 else y12 + 0.075,
                r"$\gamma=%.2f$　%.0f%%" % (g, 100 * y12),
                fontsize=8.6, color=c, va="bottom", ha=ha)

    ax.axvline(12, color=FAINT, lw=0.9, ls=(0, (2, 3)), zorder=1)
    ax.text(11.3, 1.0, r"$H=12$", fontsize=9, color=MUTED, ha="right", va="top")
    ax.set_xlabel(r"规划视野 $H$", fontsize=9.6)
    ax.set_ylabel(r"覆盖的折扣质量 $1-\gamma^{H}$", fontsize=9.6)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xticks([0, 12, 25, 38, 50])
    ax.set_axisbelow(True)
    ax.text(49, 0.06, "示意　按式 (2.10) 计算", fontsize=8.2, color=FAINT,
            ha="right", va="bottom")
    save(fig, "02", "fig02-05")


def fig04():
    """CEM 在潜空间里的一次决策循环。"""
    fig, ax = canvas(7.1, 3.9)
    band(ax, 0.02, 0.02, 0.96, 0.94, "", fc="#FCFCFD", ec="#E5E7EB")

    box(ax, 0.035, 0.685, 0.175, 0.135, "当前状态\n" + r"$\mathbf{h}_t,\ \mathbf{z}_t$",
        fc="white", ec=NAVY, fs=8.6)
    box(ax, 0.035, 0.465, 0.175, 0.135, "上一时刻的解\n右移一格作初值",
        fc="white", ec=NAVY, fs=8.3)
    box(ax, 0.265, 0.615, 0.225, 0.135, "从对角高斯采样\n" + r"$N$ 条动作序列",
        fc="white", ec=PURPLE, fs=8.5)
    box(ax, 0.265, 0.395, 0.225, 0.135, "在模型里推演\n" + r"$H$ 步逐帧累加",
        fc="white", ec=PURPLE, fs=8.5)
    box(ax, 0.265, 0.175, 0.225, 0.135, "按累计奖励排序\n保留前 " + r"$K$ 条",
        fc="white", ec=ACCENT, fs=8.5)
    box(ax, 0.575, 0.365, 0.215, 0.135, "重估均值与方差\n方差设下限",
        fc="white", ec=ACCENT, fs=8.5)
    box(ax, 0.575, 0.055, 0.215, 0.170, "执行均值序列的\n第一个动作\n得到新观测",
        fc="#ECFDF5", ec=GREEN, fs=8.4)

    arrow(ax, (0.214, 0.752), (0.260, 0.706), color=NAVY, lw=1.1)
    arrow(ax, (0.214, 0.532), (0.260, 0.648), color=NAVY, lw=1.1)
    arrow(ax, (0.377, 0.611), (0.377, 0.536), color=PURPLE, lw=1.1)
    arrow(ax, (0.377, 0.391), (0.377, 0.316), color=PURPLE, lw=1.1)
    arrow(ax, (0.494, 0.252), (0.570, 0.398), color=ACCENT, lw=1.1)
    arrow(ax, (0.682, 0.361), (0.682, 0.232), color=GREEN, lw=1.1)
    curve_arrow(ax, [(0.682, 0.505), (0.682, 0.845), (0.377, 0.845), (0.377, 0.757)],
                color=GREEN, lw=1.1, ms=9)

    label(ax, 0.530, 0.885, "未到轮数上限就带着新分布回到采样", fs=8.2, color=GREEN)
    label(ax, 0.700, 0.295, "轮数到上限", fs=8.2, color=GREEN, ha="left")
    frame_note(ax, "单次决策推演 $N\\times$轮数$\\times H$ 步　每轮没有可复用的缓存",
               x=0.50, y=0.045)
    save(fig, "02", "fig02-04")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
