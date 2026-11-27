# -*- coding: utf-8 -*-
"""第 3 章插图：想象推演、λ-回报的权重、重参数化。"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *


def fig01():
    fig, ax = canvas(7.2, 3.1)

    xs = [0.115, 0.325, 0.535, 0.700, 0.885]
    labels = [r"$\mathbf{h}_0,\mathbf{z}_0$", r"$\mathbf{h}_1,\mathbf{z}_1$",
              r"$\mathbf{h}_2,\mathbf{z}_2$", r"$\cdots$", r"$\mathbf{h}_{15},\mathbf{z}_{15}$"]
    for x, t in zip(xs, labels):
        if t == r"$\cdots$":
            label(ax, x, 0.680, t, fs=12, color=MUTED)
            continue
        box(ax, x - 0.078, 0.615, 0.156, 0.135, t, fc="white", ec=INK, fs=8.0)

    for x0, x1, a in ((0.196, 0.244, r"$\mathbf{a}_0$"), (0.406, 0.452, r"$\mathbf{a}_1$"),
                      (0.616, 0.652, r"$\mathbf{a}_2$"), (0.758, 0.803, r"$\mathbf{a}_{14}$")):
        arrow(ax, (x0, 0.682), (x1, 0.682), color=GREEN, lw=1.2, ms=8)
        label(ax, (x0 + x1) / 2, 0.770, a, fs=8.4, color=GREEN)

    for x in xs[:3] + [xs[4]]:
        ax.plot([x, x], [0.612, 0.500], color=FAINT, lw=0.9, ls=(0, (3, 3)), zorder=2)
        box(ax, x - 0.086, 0.375, 0.172, 0.105, r"$\hat r_t\ \ \hat c_t\ \ \hat v_t$",
            fc="#FCFCFD", ec=MUTED, fs=8.0)
    label(ax, 0.700, 0.556, "同构", fs=7.4, color=FAINT)

    label(ax, 0.500, 0.945, "第一步来自真实观测　之后每一步都不再看画面", fs=8.6, color=MUTED)
    label(ax, 0.030, 0.230, r"$\hat r$ 奖励　$\hat c$ 继续　$\hat v$ 价值　　"
                            r"动作由 $\pi(\mathbf{a}\mid\mathbf{h},\mathbf{z})$ 采样",
          fs=8.2, color=MUTED, ha="left")
    label(ax, 0.030, 0.140, "推演链上没有任何编解码操作　只有循环、先验与三个预测头",
          fs=8.2, color=MUTED, ha="left")
    frame_note(ax, "推演长度 $H=15$", y=0.035)
    save(fig, "03", "fig03-01")


def fig02():
    fig, ax = plt.subplots(figsize=(6.8, 2.8))
    clean(ax, grid=True, spines=("left", "bottom"))
    H = 15
    gam = 0.99
    ks = np.arange(1, H + 1)

    def weights(lam):
        w = (1 - lam) * lam ** (ks - 1) * gam ** ks
        b = lam ** H * gam ** H
        tot = w.sum() + b
        return w / tot, b / tot

    w95, b95 = weights(0.95)
    w50, b50 = weights(0.5)

    ax.bar(ks - 0.19, w95, width=0.36, color=PURPLE, alpha=0.92, label=r"$\lambda=0.95$")
    ax.bar(ks + 0.19, w50, width=0.36, color=ACCENT, alpha=0.92, label=r"$\lambda=0.50$")
    ax.bar([H + 1 - 0.19], [b95], width=0.36, color=PURPLE, alpha=0.42)
    ax.bar([H + 1 + 0.19], [b50], width=0.36, color=ACCENT, alpha=0.42)
    ax.set_xticks(list(range(1, H + 1, 2)) + [H + 1])
    ax.set_xticklabels([str(k) for k in range(1, H + 1, 2)] + ["自举"], fontsize=8.2)
    ax.set_xlabel("推演步长 $k$", fontsize=8.6, color=MUTED)
    ax.set_ylabel("归一化后的权重", fontsize=8.6, color=MUTED)
    ax.set_ylim(0, 0.60)
    ax.legend(loc="upper right", fontsize=8.4, bbox_to_anchor=(0.99, 1.0))
    ax.text(0.015, 0.93, r"$w_k=(1-\lambda)\lambda^{k-1}\gamma^{k}$　$\gamma=0.99$",
            transform=ax.transAxes, fontsize=7.6, color=FAINT, ha="left", va="top")
    save(fig, "03", "fig03-02")


def fig03():
    fig, ax = canvas(7.2, 3.3)

    ax.plot([0.495, 0.495], [0.08, 0.92], color="#E5E7EB", lw=1.0)

    # 左：直接采样
    label(ax, 0.245, 0.960, "直接采样", fs=9.4, color=INK, weight="bold")
    ax.add_patch(Ellipse((0.115, 0.660), 0.130, 0.140, facecolor="#F3F4F6",
                         edgecolor=MUTED, lw=1.0, zorder=3))
    label(ax, 0.115, 0.660, r"$p(\mathbf{z}\mid\mathbf{h})$", fs=7.6)
    ax.add_patch(Polygon([[0.245, 0.715], [0.310, 0.660], [0.245, 0.605], [0.180, 0.660]],
                         closed=True, facecolor="white", edgecolor=ACCENT, lw=1.1, zorder=3))
    label(ax, 0.245, 0.660, "采样", fs=7.6, color=ACCENT)
    box(ax, 0.360, 0.595, 0.105, 0.130, "损失", fc="white", ec=INK, fs=7.8)
    arrow(ax, (0.140, 0.660), (0.175, 0.660), color=MUTED, lw=1.0)
    arrow(ax, (0.313, 0.660), (0.357, 0.660), color=MUTED, lw=1.0)
    label(ax, 0.335, 0.712, "×", fs=11, color=PINK)
    label(ax, 0.245, 0.420, "随机性挡住了梯度", fs=8.0, color=PINK)
    label(ax, 0.245, 0.330, "只能靠打分估计", fs=8.0, color=MUTED)
    label(ax, 0.245, 0.240, "方差大　需要更多样本", fs=8.0, color=MUTED)

    # 右：重参数化
    label(ax, 0.745, 0.960, "重参数化", fs=9.4, color=INK, weight="bold")
    box(ax, 0.545, 0.720, 0.100, 0.100, r"$\boldsymbol{\epsilon}$", fc="white", ec=MUTED, fs=8.0)
    box(ax, 0.545, 0.510, 0.100, 0.100, r"$\boldsymbol{\mu},\boldsymbol{\sigma}$",
        fc="white", ec=PURPLE, fs=7.4)
    ax.add_patch(Ellipse((0.762, 0.640), 0.160, 0.135, facecolor="#F5F3FF",
                         edgecolor=PURPLE, lw=1.1, zorder=3))
    label(ax, 0.762, 0.640, r"$\mathbf{z}=\boldsymbol{\mu}+\boldsymbol{\sigma}\odot\boldsymbol{\epsilon}$", fs=6.8)
    box(ax, 0.885, 0.575, 0.100, 0.130, "损失", fc="white", ec=INK, fs=7.8)
    arrow(ax, (0.648, 0.755), (0.698, 0.694), color=MUTED, lw=1.0)
    arrow(ax, (0.648, 0.560), (0.690, 0.596), color=PURPLE, lw=1.0)
    arrow(ax, (0.843, 0.640), (0.882, 0.640), color=MUTED, lw=1.0)

    curve_arrow(ax, [(0.935, 0.570), (0.935, 0.300), (0.595, 0.300), (0.595, 0.505)],
                color=GREEN, lw=1.2, ms=8)
    label(ax, 0.762, 0.350, r"梯度沿 $\boldsymbol{\mu},\boldsymbol{\sigma}$ 回传", fs=7.8, color=GREEN)
    label(ax, 0.745, 0.200, r"随机性挪到 $\boldsymbol{\epsilon}$ 上　采样点成为参数的函数",
          fs=7.6, color=MUTED)
    label(ax, 0.745, 0.130, "代价　只适用于连续分布", fs=7.6, color=MUTED)
    frame_note(ax, "两边的损失都是同一条推演链上的回报目标", y=0.02)
    save(fig, "03", "fig03-04")


def fig04():
    """想象梯度能走到哪里，三处必须截断的边。"""
    fig, ax = canvas(7.2, 3.5)

    rows = [
        (r"$\lambda$-回报 $V^{\lambda}_t$", "价值头的目标",
         "截断目标　否则网络\n自己吞自己的输出", True),
        ("价值损失的回传", "循环单元与先验",
         "冻结模型参数　否则\n策略会改写世界模型", True),
        (r"优势 $A_t$", "策略参数的梯度",
         "截断优势　否则策略\n去推基线而不是改动作", True),
        ("想象里的奖励", "世界模型的参数",
         "这条路根本不存在\n模型只从真实数据里学", False),
    ]

    ys = [0.795, 0.605, 0.415, 0.225]
    for (src, dst, note, blocked), y in zip(rows, ys):
        box(ax, 0.030, y - 0.070, 0.205, 0.140, src, fc="white", ec=NAVY, fs=8.4)
        box(ax, 0.305, y - 0.070, 0.205, 0.140, dst, fc="white", ec=GREEN, fs=8.4)
        if blocked:
            arrow(ax, (0.238, y), (0.300, y), color=MUTED, lw=1.1)
            ax.plot([0.269], [y], marker="x", ms=9, mew=2.2, color=PINK, zorder=9)
        else:
            ax.plot([0.238, 0.300], [y, y], color=FAINT, lw=1.0,
                    ls=(0, (3, 3)), zorder=2)
            ax.plot([0.269], [y], marker="x", ms=9, mew=2.2, color=FAINT, zorder=9)
        label(ax, 0.535, y, note, fs=8.2, color=PINK if blocked else MUTED, ha="left")

    ax.plot([0.022, 0.022], [0.545, 0.865], color=NAVY, lw=1.0, zorder=1)
    ax.plot([0.022, 0.030], [0.865, 0.865], color=NAVY, lw=1.0, zorder=1)
    ax.plot([0.022, 0.030], [0.545, 0.545], color=NAVY, lw=1.0, zorder=1)
    label(ax, 0.014, 0.705, "行为", fs=8.2, color=NAVY, rot=90, ha="center")
    ax.plot([0.022, 0.022], [0.185, 0.295], color=MUTED, lw=1.0, zorder=1)
    label(ax, 0.014, 0.240, "模型", fs=8.2, color=MUTED, rot=90, ha="center")

    label(ax, 0.500, 0.955, "想象梯度只更新策略与价值　世界模型只从真实序列里学",
          fs=8.8, color=INK)
    frame_note(ax, "红叉为必须存在的停止梯度　灰叉为本来就不该有的边", y=0.030)
    save(fig, "03", "fig03-05")


def fig05():
    """λ 两端的偏差与方差。"""
    import numpy as np
    fig, ax = new(6.5, 3.2)
    clean(ax, grid=True)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1.08)

    lam = np.linspace(0.001, 1.0, 300)
    var = 1.55 * lam ** 1.6
    bias = 0.95 * (1 - lam) ** 2.2
    ax.plot(lam, var, color=BLUE, lw=1.7, label="方差")
    ax.plot(lam, bias, color=ACCENT, lw=1.7, ls=(0, (5, 3)), label="偏差")

    ax.axvline(0.95, color=FAINT, lw=0.9, ls=(0, (2, 3)), zorder=1)
    ax.text(0.93, 1.03, r"$\lambda=0.95$", fontsize=9, color=MUTED,
            ha="right", va="top")
    ax.plot([0.95], [1.55 * 0.95 ** 1.6], marker="o", ms=4.4, color=BLUE, zorder=6)
    ax.plot([0.95], [0.95 * 0.05 ** 2.2], marker="o", ms=4.4, color=ACCENT, zorder=6)

    ax.text(0.05, 0.12, "只看一步自举\n方差小而偏差大", fontsize=7.9, color=MUTED,
            ha="left", va="bottom")
    ax.text(0.44, 0.70, r"$\lambda=0.95$ 偏在长回报一侧" + "\n" + "用更大的方差换更小的偏差",
            fontsize=8.2, color=INK, ha="center", va="center")

    ax.set_xlabel(r"$\lambda$", fontsize=9.8)
    ax.set_ylabel("相对大小", fontsize=9.6)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_yticks([])
    ax.set_axisbelow(True)
    ax.legend(loc="upper left", fontsize=8.8, handlelength=1.6,
              bbox_to_anchor=(0.02, 1.02))
    ax.text(0.30, 0.02, "示意　曲线仅表示趋势", fontsize=8.0, color=FAINT,
            ha="left", va="bottom", transform=ax.transAxes)
    save(fig, "03", "fig03-03")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
