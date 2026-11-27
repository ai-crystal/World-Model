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


def fig04():
    """3.8 节：ELBO 两条推导路径。"""
    fig, ax = canvas(7.2, 4.1)
    left = ["起点 $\\mathrm{KL}(q\\,\\|\\,p(\\mathbf{z}\\mid\\mathbf{x}))$",
            "按贝叶斯展开\n后验 $=$ 联合 $-$ 边际",
            "把 $\\log p(\\mathbf{x})$ 提出来",
            "得到等式\n$\\log p(\\mathbf{x}) = \\mathrm{ELBO} + \\mathrm{KL}$"]
    right = ["起点 $\\log\\int p(\\mathbf{x},\\mathbf{z})\\,\\mathrm{d}\\mathbf{z}$",
             "乘 $q/q$ 写成期望",
             "对凹函数用\nJensen 不等式",
             "得到不等式\n$\\log p(\\mathbf{x}) \\geq \\mathrm{ELBO}$"]
    for i, (l, r) in enumerate(zip(left, right)):
        y = 0.80 - i * 0.205
        box(ax, 0.03, y - 0.072, 0.37, 0.144, l, fc="#FDF2E9" if i < 3 else "#FBE3C8",
            ec=ACCENT, fs=7.8, lw=1.0)
        box(ax, 0.60, y - 0.072, 0.37, 0.144, r, fc="#EFF4FF" if i < 3 else "#DBE4FB",
            ec=BLUE, fs=7.8, lw=1.0)
        if i:
            arrow(ax, (0.215, y + 0.148), (0.215, y + 0.078), color=FAINT, lw=1.0)
            arrow(ax, (0.785, y + 0.148), (0.785, y + 0.078), color=FAINT, lw=1.0)
    label(ax, 0.215, 0.955, "路径一  等式分解", fs=9.0, color=ACCENT, weight="bold")
    label(ax, 0.785, 0.955, "路径二  不等式", fs=9.0, color=BLUE, weight="bold")
    arrow(ax, (0.205, 0.015), (0.60, 0.015), color=MUTED, lw=1.0, style="<|-|>")
    label(ax, 0.402, -0.035, "同一个 ELBO", fs=8.2, color=MUTED)
    frame_note(ax, "左路给出差距项，右路给出取等条件", 0.99, -0.085)
    save(fig, "03", "fig03-04")


def fig05():
    """3.9 节：两种梯度估计的方差随后验宽度变化。"""
    fig, ax = plt.subplots(figsize=(6.2, 3.5))
    s = np.linspace(0.05, 1.0, 300)
    mu = 1.0
    v_mu = (mu ** 2 + 3) / s ** 2 - 1
    v_sd = (2 * mu ** 2 + 10 * s ** 2) / s ** 2
    ax.semilogy(s, v_mu, color=ACCENT, lw=1.7, label="打号估计 均值方向")
    ax.semilogy(s, v_sd, color=PINK, lw=1.7, ls="--", label="打号估计 方差方向")
    ax.axhline(1.0, color=GREEN, lw=1.5, label="重参数化 方差方向")
    ax.scatter([0.1], [(1 + 3) / 0.01 - 1], s=26, color=ACCENT, zorder=6)
    ax.annotate("$\\sigma=0.1$ 时方差 399", xy=(0.1, 399), xytext=(0.20, 700),
                fontsize=8.2, color=ACCENT,
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.8, shrinkA=2,
                                shrinkB=4, mutation_scale=7))
    ax.text(0.03, 0.06, "重参数化在均值方向方差为 0\n在方差方向为 1", transform=ax.transAxes,
            fontsize=8.0, color=GREEN, ha="left", va="bottom")
    ax.text(0.97, 0.94, "按式 (3.19) 与式 (3.20) 计算，取 μ = 1", transform=ax.transAxes,
            fontsize=7.8, color=FAINT, ha="right", va="top")
    ax.set_xlabel(r"后验标准差 $\sigma$")
    ax.set_ylabel("梯度估计的方差")
    ax.set_xlim(0.04, 1.02)
    ax.set_ylim(0.6, 2000)
    clean(ax, grid=True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.27), ncol=3, fontsize=8.2,
              handlelength=1.6, columnspacing=1.4)
    plt.tight_layout()
    save(fig, "03", "fig03-05")


def fig06():
    """3.10 节：β 对最优后验的收缩作用。"""
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.1))
    b = np.logspace(-1.5, 1.7, 300)
    ax = axes[0]
    ax.semilogx(b, 1 / (1 + b), color=ACCENT, lw=1.7)
    ax.axvline(1.0, color=MUTED, lw=0.9, ls=":")
    ax.text(1.12, 0.82, r"$\beta=1$", fontsize=8.2, color=MUTED, ha="left")
    ax.set_xlabel(r"$\beta$")
    ax.set_ylabel(r"收缩系数 $1/(1+\beta)$")
    ax.set_ylim(0, 1.02)
    ax.text(0.03, 0.12, r"$\mu^\star=x/(1+\beta)$", transform=ax.transAxes, fontsize=9,
            color=ACCENT, ha="left", va="bottom")
    clean(ax, grid=True)

    ax = axes[1]
    ax.semilogx(b, b / (1 + b), color=PURPLE, lw=1.7)
    ax.axvline(1.0, color=MUTED, lw=0.9, ls=":")
    ax.axhline(1.0, color=FAINT, lw=0.9, ls="--")
    ax.set_xlabel(r"$\beta$")
    ax.set_ylabel(r"后验方差 $\sigma^{2\star}$")
    ax.set_ylim(0, 1.06)
    ax.text(0.03, 0.80, r"$\sigma^{2\star}=\beta/(1+\beta)$", transform=ax.transAxes,
            fontsize=9, color=PURPLE, ha="left", va="top")
    ax.text(0.97, 0.04, "上界为先验方差 1", transform=ax.transAxes, fontsize=7.8,
            color=MUTED, ha="right", va="bottom")
    clean(ax, grid=True)
    plt.tight_layout()
    save(fig, "03", "fig03-06")


fig01()
fig02()
fig03()
fig04()
fig05()
fig06()
