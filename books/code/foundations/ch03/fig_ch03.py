# -*- coding: utf-8 -*-
"""第 3 章插图：ELBO 的回路、重参数化、后验塌缩。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.0, 3.6)
    ax.add_patch(Rectangle((0.015, 0.06), 0.97, 0.88, facecolor="#FCFCFD",
                           edgecolor=GRID, lw=0.9, zorder=0))
    label(ax, 0.035, 0.90, "一次前向：编码、采样、解码", fs=8.4, color=MUTED, ha="left")

    box(ax, 0.04, 0.58, 0.085, 0.15, r"$\mathbf{x}$", fc="white", ec=NAVY, fs=11)
    box(ax, 0.155, 0.56, 0.10, 0.19, "编码器", fc="white", ec=MUTED, fs=8.8)
    box(ax, 0.285, 0.56, 0.115, 0.19, r"$\boldsymbol{\mu},\ \boldsymbol{\sigma}$",
        fc=SOFT[3], ec=PURPLE, fs=9.6)
    ax.add_patch(Circle((0.475, 0.655), 0.042, facecolor="#EEF2FF", edgecolor=PURPLE,
                        lw=1.2, zorder=3))
    label(ax, 0.475, 0.655, r"$\mathbf{z}$", fs=10, color=PURPLE)
    box(ax, 0.555, 0.56, 0.10, 0.19, "解码器", fc="white", ec=MUTED, fs=8.8)
    box(ax, 0.685, 0.58, 0.09, 0.15, r"$\hat{\mathbf{x}}$", fc="white", ec=NAVY, fs=11)

    for a, b in (((0.127, 0.655), (0.152, 0.655)), ((0.257, 0.655), (0.282, 0.655)),
                 ((0.402, 0.655), (0.431, 0.655)), ((0.519, 0.655), (0.552, 0.655)),
                 ((0.657, 0.655), (0.682, 0.655))):
        arrow(ax, a, b, color=FAINT, lw=1.1)

    box(ax, 0.285, 0.13, 0.115, 0.17, "先验 $p(\\mathbf{z})$", fc="white", ec="#9CA3AF",
        fs=8.6, ls="--")
    arrow(ax, (0.3425, 0.545), (0.3425, 0.308), color=PINK, lw=1.2, style="<|-|>", ms=7)
    label(ax, 0.365, 0.425, "正则项", fs=8.4, color=PINK, ha="left")

    bracket(ax, 0.455, 0.795, 0.45, "", color=GREEN)
    label(ax, 0.625, 0.395, "重构项", fs=8.4, color=GREEN)

    label(ax, 0.83, 0.655, "重建的观测", fs=8.0, color=MUTED, ha="left")
    label(ax, 0.62, 0.20, "ELBO = 重构项 − 正则项", fs=9.0, color=INK)
    label(ax, 0.62, 0.14, "两项一推一拉，最优点上谁也不占上风", fs=7.6, color=MUTED)
    save(fig, "03", "fig03-01")


def fig02():
    fig, ax = canvas(7.0, 3.2)
    for x0, ttl, col in ((0.02, "直接采样", PINK), (0.51, "重参数化", GREEN)):
        ax.add_patch(Rectangle((x0, 0.08), 0.47, 0.84, facecolor="white",
                               edgecolor=GRID, lw=0.9, zorder=0))
        label(ax, x0 + 0.025, 0.855, ttl, fs=9.2, color=col, weight="bold", ha="left")

    box(ax, 0.05, 0.52, 0.09, 0.16, r"$\boldsymbol{\mu},\boldsymbol{\sigma}$", fc=SOFT[3],
        ec=PURPLE, fs=8.2)
    box(ax, 0.195, 0.50, 0.12, 0.20, "采样\n$z\sim q$", fc="#FDF2F8", ec=PINK, fs=8.2)
    box(ax, 0.375, 0.52, 0.085, 0.16, "解码", fc="white", ec=MUTED, fs=8.4)
    arrow(ax, (0.142, 0.60), (0.192, 0.60), color=FAINT, lw=1.1, style="-|>", ls="--")
    arrow(ax, (0.317, 0.60), (0.372, 0.60), color=FAINT, lw=1.1)
    label(ax, 0.255, 0.435, "梯度断开", fs=7.8, color=PINK)
    cx, cy = 0.166, 0.60
    ax.plot([cx - 0.013, cx + 0.013], [cy - 0.013, cy + 0.013], color=PINK, lw=1.8, zorder=6)
    ax.plot([cx - 0.013, cx + 0.013], [cy + 0.013, cy - 0.013], color=PINK, lw=1.8, zorder=6)
    label(ax, 0.255, 0.235, "只能靠打分估计", fs=7.6, color=MUTED)
    label(ax, 0.255, 0.18, "方差大 训练不稳", fs=7.6, color=MUTED)

    box(ax, 0.545, 0.50, 0.085, 0.16, r"$\boldsymbol{\mu},\boldsymbol{\sigma}$", fc=SOFT[3],
        ec=PURPLE, fs=8.2)
    box(ax, 0.545, 0.20, 0.085, 0.13, r"$\boldsymbol{\epsilon}$", fc="#ECFDF5",
        ec=GREEN, fs=8.8, ls="--")
    box(ax, 0.685, 0.40, 0.115, 0.21, "", fc="#ECFDF5", ec=GREEN)
    label(ax, 0.7425, 0.535, r"$\mathbf{z}=\boldsymbol{\mu}+$", fs=7.4, color=INK)
    label(ax, 0.7425, 0.475, r"$\boldsymbol{\sigma}\odot\boldsymbol{\epsilon}$", fs=7.4, color=INK)
    box(ax, 0.845, 0.52, 0.085, 0.16, "解码", fc="white", ec=MUTED, fs=8.4)
    arrow(ax, (0.635, 0.58), (0.682, 0.54), color=FAINT, lw=1.1)
    arrow(ax, (0.635, 0.27), (0.682, 0.45), color=FAINT, lw=1.1)
    arrow(ax, (0.805, 0.52), (0.842, 0.58), color=FAINT, lw=1.1)
    label(ax, 0.68, 0.245, "梯度可回传", fs=7.8, color=GREEN, ha="left")
    label(ax, 0.68, 0.19, "噪声不依赖参数", fs=7.6, color=MUTED, ha="left")
    label(ax, 0.68, 0.135, "同一分布 不同的计算图", fs=7.6, color=MUTED, ha="left")
    save(fig, "03", "fig03-02")


def fig03():
    fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.1))
    rng = np.random.default_rng(5)

    ax = axes[0]
    ax.add_patch(Circle((0, 0), 1.0, fill=False, ec=FAINT, ls="--", lw=1.0))
    label(ax, 0.0, 1.12, "先验 $p(z)$", fs=8.0, color=MUTED)
    cents = [(-0.95, 0.42), (-0.55, -0.62), (0.62, 0.55), (0.95, -0.28), (0.05, -0.15)]
    for i, (cx, cy) in enumerate(cents):
        ax.add_patch(Ellipse((cx, cy), 0.30, 0.22, angle=20 * i - 30,
                             facecolor=PALETTE[i % 7], alpha=0.5, edgecolor=PALETTE[i % 7],
                             lw=0.9))
        ax.plot([cx], [cy], marker="+", color=INK, ms=5, mew=0.9)
    ax.set_title("健康 后验各占一处", fontsize=9.4, color=INK, pad=6)

    ax = axes[1]
    ax.add_patch(Circle((0, 0), 1.0, fill=False, ec=FAINT, ls="--", lw=1.0))
    label(ax, 0.0, 1.12, "先验 $p(z)$", fs=8.0, color=MUTED)
    for i in range(5):
        ax.add_patch(Ellipse((rng.normal(0, 0.05), rng.normal(0, 0.05)), 0.22, 0.18,
                             angle=rng.uniform(0, 180), facecolor=PALETTE[i % 7],
                             alpha=0.5, edgecolor=PALETTE[i % 7], lw=0.9))
    ax.set_title("塌缩 所有后验堆在原点", fontsize=9.4, color=INK, pad=6)

    for ax in axes:
        ax.set_xlim(-1.9, 1.9)
        ax.set_ylim(-1.5, 1.35)
        ax.set_aspect("equal")
        ax.axis("off")
    fig.text(0.99, 0.01, "五个不同输入的后验分布，颜色与输入一一对应", ha="right",
             va="bottom", fontsize=7.6, color=FAINT)
    plt.tight_layout(w_pad=1.0)
    save(fig, "03", "fig03-03")


fig01()
fig02()
fig03()
