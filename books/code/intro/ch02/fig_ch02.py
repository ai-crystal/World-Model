# -*- coding: utf-8 -*-
"""第 2 章插图：观察与干预；三种角色的输入输出。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(6.8, 2.9)

    label(ax, 0.245, 0.93, "只观察数据里的相关", fs=9.6, color=MUTED)
    ax.add_patch(Rectangle((0.02, 0.10), 0.44, 0.74, facecolor="#F8FAFC",
                           edgecolor="#E2E8F0", lw=0.8, zorder=0))
    ax.add_patch(Ellipse((0.10, 0.62), 0.10, 0.16, facecolor="white", edgecolor=INK, lw=1.1, zorder=3))
    label(ax, 0.10, 0.62, "手", fs=9)
    ax.add_patch(Ellipse((0.38, 0.62), 0.10, 0.16, facecolor="white", edgecolor=INK, lw=1.1, zorder=3))
    label(ax, 0.38, 0.62, "杯子", fs=9)
    ax.add_patch(Ellipse((0.24, 0.28), 0.12, 0.16, facecolor="white", edgecolor=FAINT, lw=1.0,
                         ls="--", zorder=3))
    label(ax, 0.24, 0.28, "背景", fs=8.6, color=MUTED)
    arrow(ax, (0.152, 0.62), (0.322, 0.62), color=MUTED, lw=1.2)
    label(ax, 0.24, 0.70, "总是同时出现", fs=8, color=MUTED)
    arrow(ax, (0.20, 0.365), (0.148, 0.545), color=FAINT, lw=0.9, ls="--")
    arrow(ax, (0.28, 0.365), (0.352, 0.545), color=FAINT, lw=0.9, ls="--")
    label(ax, 0.245, 0.145, "换个动作，关系就失效", fs=7.8, color=FAINT)

    label(ax, 0.745, 0.93, "把动作显式建模", fs=9.6, color=ACCENT)
    ax.add_patch(Rectangle((0.52, 0.10), 0.44, 0.74, facecolor="#FDF8F3",
                           edgecolor="#EBDFCF", lw=0.8, zorder=0))
    box(ax, 0.540, 0.545, 0.110, 0.15, r"动作 $\mathbf{a}_t$", fc="white", ec=ACCENT, fs=8.6)
    ax.add_patch(Ellipse((0.895, 0.62), 0.10, 0.16, facecolor="white", edgecolor=INK, lw=1.1, zorder=3))
    label(ax, 0.895, 0.62, "杯子", fs=9)
    ax.add_patch(Ellipse((0.740, 0.62), 0.10, 0.16, facecolor="white", edgecolor=PURPLE, lw=1.1, zorder=3))
    label(ax, 0.740, 0.62, "状态", fs=9)
    arrow(ax, (0.652, 0.62), (0.688, 0.62), color=ACCENT, lw=1.3)
    arrow(ax, (0.792, 0.62), (0.843, 0.62), color=INK, lw=1.3)
    ax.add_patch(Ellipse((0.740, 0.28), 0.12, 0.16, facecolor="white", edgecolor=FAINT, lw=1.0,
                         ls="--", zorder=3))
    label(ax, 0.740, 0.28, "背景", fs=8.6, color=MUTED)
    arrow(ax, (0.740, 0.365), (0.740, 0.537), color=FAINT, lw=0.9, ls="--")
    label(ax, 0.745, 0.145, "改动作，问结果会怎样", fs=7.8, color=ACCENT)

    label(ax, 0.5, 0.015, "虚线表示与决策无关、但会污染相关性的因素", fs=7.6, color=FAINT)
    save(fig, "02", "fig02-01")


def fig02():
    fig, ax = canvas(6.9, 4.2)
    rows = [
        (0.855, "预测器", "只接观测，预测一步", BLUE),
        (0.560, "模拟器", "接观测与动作，可滚动", ACCENT),
        (0.245, "想象器", "再加奖励与策略", PURPLE),
    ]
    for y, t, s, c in rows:
        label(ax, 0.030, y + 0.045, t, fs=9.8, color=c, weight="bold", ha="left")
        label(ax, 0.030, y - 0.058, s, fs=7.2, color=MUTED, ha="left")

    y = 0.855
    box(ax, 0.318, y - 0.052, 0.115, 0.104, r"$\mathbf{o}_t$", fc="white", ec=BLUE, fs=9)
    box(ax, 0.505, y - 0.052, 0.155, 0.104, "预测网络", fc="white", ec=BLUE, fs=8.6)
    box(ax, 0.742, y - 0.052, 0.125, 0.104, r"$\hat{\mathbf{o}}_{t+1}$", fc="white", ec=BLUE, fs=9)
    arrow(ax, (0.434, y), (0.501, y), color=BLUE, lw=1.1)
    arrow(ax, (0.661, y), (0.738, y), color=BLUE, lw=1.1)
    
    y = 0.560
    box(ax, 0.318, y - 0.052, 0.115, 0.104, r"$\mathbf{o}_t$", fc="white", ec=ACCENT, fs=9)
    box(ax, 0.505, y - 0.052, 0.155, 0.104, "转移模型", fc="white", ec=ACCENT, fs=8.6)
    box(ax, 0.742, y - 0.052, 0.125, 0.104, r"$\hat{\mathbf{o}}_{t+1}$", fc="white", ec=ACCENT, fs=9)
    arrow(ax, (0.434, y), (0.501, y), color=ACCENT, lw=1.1)
    arrow(ax, (0.661, y), (0.738, y), color=ACCENT, lw=1.1)
    arrow(ax, (0.582, 0.430), (0.582, 0.505), color=ACCENT, lw=1.1)
    label(ax, 0.594, 0.462, r"$\mathbf{a}_t$", fs=9, color=ACCENT, ha="left")
        
    y = 0.245
    box(ax, 0.318, y - 0.052, 0.100, 0.104, r"$\mathbf{o}_t$", fc="white", ec=PURPLE, fs=9)
    box(ax, 0.455, y - 0.052, 0.145, 0.104, "世界模型", fc="white", ec=PURPLE, fs=8.6)
    box(ax, 0.638, y - 0.052, 0.105, 0.104, "策略", fc="#F5F3FF", ec=PURPLE, fs=8.6)
    box(ax, 0.780, y - 0.052, 0.080, 0.104, "回报", fc="white", ec=PURPLE, fs=8.6)
    arrow(ax, (0.419, y), (0.451, y), color=PURPLE, lw=1.1)
    arrow(ax, (0.601, y), (0.634, y), color=PURPLE, lw=1.1)
    arrow(ax, (0.744, y), (0.776, y), color=PURPLE, lw=1.1)
    arrow(ax, (0.527, 0.120), (0.527, 0.190), color=PURPLE, lw=1.1)
    label(ax, 0.539, 0.150, r"$\mathbf{a}_t$", fs=9, color=PURPLE, ha="left")
        
    save(fig, "02", "fig02-03")


def fig03():
    fig, ax = plt.subplots(figsize=(6.4, 3.3))
    k = np.linspace(0, 1, 11)
    real = 1.00 - 0.62 * k ** 1.2
    leak = 1.02 - 0.06 * k
    ax.plot(k, real, color=TEAL, lw=1.9, marker="o", ms=3.6, label="动作真正进入的模型")
    ax.plot(k, leak, color=PINK, lw=1.9, marker="s", ms=3.2, label="动作泄漏的模型")
    ax.axhline(1.0, color=FAINT, lw=0.8, ls=":")
    ax.set_xlabel("打乱程度　0 = 动作完全对应，1 = 动作全部置零", fontsize=9, color=MUTED)
    ax.set_ylabel("输出相对未打乱时的变化量（示意）", fontsize=9, color=MUTED)
    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(0, 1.15)
    ax.set_xticks([0, 0.5, 1.0])
    ax.set_xticklabels(["0", "0.5", "1.0"])
    clean(ax, grid=True)
    ax.legend(loc="lower left")
    ax.annotate("几乎不随打乱变化", xy=(0.80, 0.955), xytext=(0.50, 0.845),
                fontsize=7.8, color=PINK,
                arrowprops=dict(arrowstyle="-|>", color=PINK, lw=0.9,
                                shrinkA=4, shrinkB=4))
    ax.annotate("随打乱明显下降", xy=(0.150, 0.888), xytext=(0.070, 0.620),
                fontsize=7.8, color=TEAL, ha="left",
                arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=0.9,
                                shrinkA=4, shrinkB=4))
    save(fig, "02", "fig02-02")


def fig04():
    fig, ax = canvas(7.0, 4.0)

    tiers = [
        (0.665, "策略迁移", "真机交互次数、成功率、失败分类", "最贵，最难作弊", GREEN),
        (0.395, "干预一致性", "置零、打乱、跨序列、单维扫描", "中等成本，抓得住泄漏", ACCENT),
        (0.125, "误差曲线", "分布内与分布外，步长 1 到 100", "最便宜，最容易自证", BLUE),
    ]
    for yb, t, sub, note, c in tiers:
        box(ax, 0.095, yb, 0.525, 0.175, "", fc="white", ec=c, lw=1.4)
        label(ax, 0.357, yb + 0.126, t, fs=9.8, color=c, weight="bold")
        label(ax, 0.357, yb + 0.062, sub, fs=7.8, color=MUTED)
        label(ax, 0.645, yb + 0.088, note, fs=7.6, color=FAINT, ha="left")

    for y0, y1 in ((0.663, 0.572), (0.393, 0.302)):
        arrow(ax, (0.357, y0), (0.357, y1), color=FAINT, lw=1.1, style="<|-|>", ms=7)

    label(ax, 0.048, 0.442, "越往下越接近真实用途", fs=7.8, color=FAINT, rot=90)
    save(fig, "02", "fig02-04")


def fig05():
    fig, ax = canvas(6.8, 3.1)

    stages = [
        (0.030, "脚本与分镜", "人写", MUTED),
        (0.228, "关键帧", "预测器", BLUE),
        (0.426, "镜头运动", "模拟器", ACCENT),
        (0.624, "补间与合成", "模拟器", ACCENT),
        (0.822, "调色与交付", "人做", MUTED),
    ]
    for x, t, role, c in stages:
        box(ax, x, 0.500, 0.150, 0.160, "", fc="white", ec=c, lw=1.1)
        label(ax, x + 0.075, 0.598, t, fs=8.6, color=INK)
        label(ax, x + 0.075, 0.540, role, fs=7.6, color=c)
    for x in (0.183, 0.381, 0.579, 0.777):
        arrow(ax, (x + 0.003, 0.580), (x + 0.042, 0.580), color=FAINT, lw=1.0)

    label(ax, 0.030, 0.790, "对时空一致性的要求", fs=8, color=SLATE, ha="left")
    arrow(ax, (0.030, 0.748), (0.960, 0.748), color=SLATE, lw=1.0)
    label(ax, 0.960, 0.790, "越来越高", fs=7.6, color=SLATE, ha="right")

    box(ax, 0.426, 0.235, 0.348, 0.135,
        "卡在这里：缺乏局部状态", fc="#FEF3EC", ec=ACCENT, fs=7.8, tc=ACCENT)
    arrow(ax, (0.600, 0.498), (0.600, 0.378), color=ACCENT, lw=1.0, ls="--")
    label(ax, 0.030, 0.300, "改一个物体要重跑整个镜头，", fs=7.6, color=MUTED, ha="left")
    label(ax, 0.030, 0.250, "于是镜头被切碎，长镜头消失", fs=7.6, color=MUTED, ha="left")
    save(fig, "02", "fig02-05")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
