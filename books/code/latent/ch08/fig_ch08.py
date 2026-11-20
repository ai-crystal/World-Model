# -*- coding: utf-8 -*-
"""第 8 章插图：两个循环、MPPI 的加权、视野末端的价值。"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *


def fig01():
    fig, ax = canvas(7.2, 3.2)

    # 左：训练循环
    label(ax, 0.235, 0.945, "训练循环", fs=9.2, color=INK, weight="bold")
    box(ax, 0.090, 0.740, 0.290, 0.110, "回放池里的真实序列", fc="white", ec=NAVY, fs=8.0)
    box(ax, 0.090, 0.545, 0.290, 0.110, "编码器与动力学模型", fc="white", ec=BLUE, fs=8.0)
    box(ax, 0.090, 0.350, 0.290, 0.110, "奖励　一致性　TD 三项损失", fc="white", ec=ACCENT, fs=8.0)
    box(ax, 0.090, 0.155, 0.290, 0.110, "更新参数　目标网络滑动", fc="white", ec=INK, fs=8.0)
    for y0, y1 in ((0.738, 0.658), (0.543, 0.463), (0.348, 0.268)):
        arrow(ax, (0.235, y0), (0.235, y1), color=MUTED, lw=1.1)
    curve_arrow(ax, [(0.088, 0.210), (0.035, 0.210), (0.035, 0.795), (0.088, 0.795)],
                color=ACCENT, lw=1.1, ms=8)

    # 右：规划循环
    label(ax, 0.735, 0.945, "规划循环", fs=9.2, color=INK, weight="bold")
    box(ax, 0.590, 0.740, 0.290, 0.110, "当前潜状态", fc="white", ec=NAVY, fs=8.0)
    box(ax, 0.590, 0.545, 0.290, 0.110, "按策略先验采样动作序列", fc="white", ec=GREEN, fs=7.8)
    box(ax, 0.590, 0.350, 0.290, 0.110, "模型推演 $H$ 步　末端接 $Q$", fc="white", ec=PURPLE, fs=8.0)
    box(ax, 0.590, 0.155, 0.290, 0.110, "指数加权得到新均值", fc="white", ec=ACCENT, fs=8.0)
    for y0, y1 in ((0.738, 0.658), (0.543, 0.463), (0.348, 0.268)):
        arrow(ax, (0.735, y0), (0.735, y1), color=MUTED, lw=1.1)
    curve_arrow(ax, [(0.588, 0.210), (0.545, 0.210), (0.545, 0.600), (0.588, 0.600)],
                color=ACCENT, lw=1.1, ms=8)
    label(ax, 0.512, 0.400, "多轮", fs=7.4, color=ACCENT)

    ax.plot([0.470, 0.470], [0.080, 0.890], color="#E5E7EB", lw=1.0)
    label(ax, 0.235, 0.055, "离线　用真实数据更新", fs=8.0, color=MUTED)
    label(ax, 0.735, 0.055, "在线　每步重算　只执行第一步", fs=8.0, color=MUTED)
    save(fig, "08", "fig08-01")


def fig02():
    rng = np.random.default_rng(11)
    fig, ax = plt.subplots(figsize=(6.6, 2.9))
    clean(ax, grid=True, spines=("left", "bottom"))
    n, H = 80, 5
    paths = np.zeros((n, H + 1))
    for i in range(n):
        paths[i, 1:] = np.cumsum(rng.normal(0.10, 0.30, H))
    R = paths[:, -1]
    w = np.exp(1.6 * (R - R.max()))
    w = w / w.sum()
    for i in range(n):
        col = ACCENT if w[i] > 2.6 / n else "#CBD5E1"
        ax.plot(range(H + 1), paths[i], color=col, lw=1.0, alpha=min(1.0, 0.22 + 6 * w[i]), zorder=3)
    mean = w @ paths
    ax.plot(range(H + 1), mean, color=NAVY, lw=2.2, zorder=5, marker="o", ms=3.5,
            markerfacecolor="white")
    ax.set_xlabel("推演步长", fontsize=8.6, color=MUTED)
    ax.set_ylabel("累计预测回报（示意）", fontsize=8.6, color=MUTED)
    ax.set_xticks(range(H + 1))
    ax.set_yticks([])
    ax.set_ylim(-1.9, 2.3)
    ax.text(0.02, 0.95, "每轮采几十条序列　权重由回报的指数决定", transform=ax.transAxes,
            fontsize=7.8, color=MUTED, ha="left", va="top")
    ax.text(3.05, mean[3] + 0.30, "加权平均", fontsize=7.8, color=NAVY)
    ax.text(3.7, -1.55, "橙色为高权重样本", fontsize=7.6, color=ACCENT)
    save(fig, "08", "fig08-02")


def fig03():
    fig, ax = canvas(7.0, 3.0)

    # 上：TD-MPC
    ys = 0.700
    xs = [0.070, 0.230, 0.390, 0.550, 0.710]
    for i, x in enumerate(xs):
        ax.scatter([x], [ys], s=330, facecolor="white", edgecolor=INK, lw=1.0, zorder=4)
        label(ax, x, ys, r"$\mathbf{z}_{t+%d}$" % i, fs=6.6)
        if i:
            arrow(ax, (xs[i - 1] + 0.020, ys), (x - 0.020, ys), color=MUTED, lw=1.0, ms=7)
            label(ax, (xs[i - 1] + x) / 2, ys + 0.075, r"$\hat r$", fs=7.4, color=ACCENT)
    box(ax, 0.775, ys - 0.075, 0.180, 0.150, "价值 $Q$", fc="#F5F3FF", ec=PURPLE, fs=8.2)
    arrow(ax, (0.735, ys), (0.772, ys), color=PURPLE, lw=1.2)

    # 下：无价值
    ys2 = 0.330
    for i, x in enumerate(xs):
        ax.scatter([x], [ys2], s=330, facecolor="white", edgecolor=FAINT, lw=1.0, zorder=4)
        label(ax, x, ys2, r"$\mathbf{z}_{t+%d}$" % i, fs=6.6)
        if i:
            arrow(ax, (xs[i - 1] + 0.020, ys2), (x - 0.020, ys2), color=FAINT, lw=1.0, ms=7)
            label(ax, (xs[i - 1] + x) / 2, ys2 + 0.075, r"$\hat r$", fs=7.4, color=ACCENT)
    box(ax, 0.775, ys2 - 0.075, 0.180, 0.150, "记为零", fc="white", ec=FAINT, fs=8.2, ls=(0, (3, 2)))
    arrow(ax, (0.735, ys2), (0.772, ys2), color=FAINT, lw=1.0)
    label(ax, 0.500, 0.190, "视野外全部丢弃　等价于世界在第 $H$ 步结束", fs=8.2, color=MUTED)
    label(ax, 0.500, 0.855, "模型的步数到此为止　剩下的交给价值函数", fs=8.2, color=MUTED)

    label(ax, 0.500, 0.955, "末端条件不同　同样五步的规划含义也不同", fs=8.6, color=MUTED)
    frame_note(ax, "示意　两排的模型与步数完全相同", y=0.02)
    save(fig, "08", "fig08-03")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
