# -*- coding: utf-8 -*-
"""第 4 章插图：三种信息通路、因果掩码、复杂度量级。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.1, 3.4)
    panels = [(0.01, "循环 逐步传递"), (0.345, "注意力 两两相连"), (0.675, "状态空间 卷积一次算完")]
    for x0, ttl in panels:
        ax.add_patch(Rectangle((x0, 0.09), 0.315, 0.80, facecolor="white",
                               edgecolor=GRID, lw=0.9, zorder=0))
        label(ax, x0 + 0.155, 0.835, ttl, fs=8.6, color=INK)

    # 左：链
    ys = 0.38
    xs = [0.055 + i * 0.049 for i in range(5)]
    for a, b in zip(xs[:-1], xs[1:]):
        arrow(ax, (a + 0.017, ys), (b - 0.017, ys), color=MUTED, lw=1.0, ms=7, shrinkA=1, shrinkB=1)
    for x in xs:
        ax.add_patch(Circle((x, ys), 0.018, facecolor="white", edgecolor=NAVY, lw=1.0, zorder=3))
    label(ax, xs[0], ys - 0.068, r"$h_1$", fs=8.2, color=NAVY)
    label(ax, xs[-1], ys - 0.068, r"$h_T$", fs=8.2, color=NAVY)
    curve_arrow(ax, [(xs[0], ys + 0.022), (xs[0], ys + 0.24), (xs[-1], ys + 0.24),
                     (xs[-1], ys + 0.026)], color=BLUE, lw=1.0, ms=7, ls=":")
    label(ax, 0.16, ys + 0.275, "压缩 4 次", fs=7.8, color=BLUE)
    label(ax, 0.16, 0.155, "每步只与前一状态相连", fs=7.6, color=MUTED)

    # 中：全连
    xs2 = [0.375 + i * 0.055 for i in range(4)]
    yb, yt = 0.30, 0.50
    for i, xo in enumerate(xs2):
        for j in range(i + 1):
            last = (i == 3)
            ax.plot([xs2[j], xo], [yb, yt], color=(ACCENT if last else "#E5E7EB"),
                    lw=(1.1 if last else 0.6), alpha=(0.9 if last else 1.0), zorder=1)
    for i, x in enumerate(xs2):
        ax.add_patch(Circle((x, yb), 0.016, facecolor="white", edgecolor=NAVY, lw=0.9, zorder=3))
        ax.add_patch(Circle((x, yt), 0.016, facecolor=("white" if i < 3 else "#FDF2F8"),
                            edgecolor=(NAVY if i < 3 else ACCENT), lw=0.9, zorder=3))
    label(ax, xs2[0], yb - 0.065, r"$x_1$", fs=8.0, color=MUTED)
    label(ax, xs2[-1], yb - 0.065, r"$x_T$", fs=8.0, color=MUTED)
    label(ax, xs2[-1] + 0.02, yt + 0.008, r"$y_T$", fs=8.0, color=ACCENT, ha="left")
    label(ax, 0.50, yt + 0.10, "最后一行连到所有列", fs=7.6, color=ACCENT)

    # 右：卷积
    xs3 = [0.700 + i * 0.049 for i in range(5)]
    for x in xs3:
        ax.add_patch(Rectangle((x - 0.014, 0.28), 0.028, 0.030, facecolor="#ECFDF5",
                               edgecolor=GREEN, lw=0.9, zorder=3))
    ax.add_patch(Rectangle((xs3[0] - 0.026, 0.262), 0.148, 0.062,
                           facecolor="none", edgecolor=GREEN, lw=1.1, ls="--", zorder=4))
    label(ax, xs3[1], 0.222, "核窗口", fs=7.6, color=GREEN)
    ax.add_patch(Rectangle((xs3[2] - 0.016, 0.50), 0.032, 0.034, facecolor="white",
                           edgecolor=NAVY, lw=0.9, zorder=3))
    label(ax, xs3[2] + 0.026, 0.517, r"$y_t$", fs=8.4, color=NAVY, ha="left")
    curve_arrow(ax, [(xs3[1], 0.312), (xs3[1], 0.40), (xs3[2], 0.44), (xs3[2], 0.496)],
                color=GREEN, lw=1.0, ms=7)
    label(ax, 0.815, 0.395, "加权求和", fs=7.6, color=GREEN, ha="left")
    label(ax, 0.79, 0.145, "窗口滑动，可一次并行算完", fs=7.4, color=MUTED)
    save(fig, "04", "fig04-01")


def fig02():
    fig, ax = canvas(5.9, 3.3)
    n = 6
    x0, y0, s = 0.15, 0.26, 0.105
    for i in range(n):
        for j in range(n):
            allow = j <= i
            ax.add_patch(Rectangle((x0 + j * s, y0 + (n - 1 - i) * s), s - 0.006, s - 0.006,
                                   facecolor=("#F7C6DD" if allow else "#E5E7EB"),
                                   edgecolor="white", lw=0.8, zorder=2))
    for i in range(n):
        label(ax, x0 - 0.026, y0 + (n - 1 - i) * s + s / 2, str(i + 1), fs=7.4, color=MUTED)
        label(ax, x0 + i * s + s / 2, y0 - 0.045, str(i + 1), fs=7.4, color=MUTED)
    label(ax, x0 - 0.062, y0 + n * s / 2, "查询 i", fs=8.0, color=INK, rot=90)
    label(ax, x0 + n * s / 2, y0 - 0.105, "键 j", fs=8.0, color=INK)
    label(ax, x0 + n * s / 2, y0 + n * s + 0.055, "第 i 行只能看到前 i 个位置", fs=8.4, color=INK)
    ax.add_patch(Rectangle((0.72, 0.135), 0.018, 0.020, facecolor="#F7C6DD",
                           edgecolor="none"))
    label(ax, 0.748, 0.145, "可以看", fs=7.8, color=PINK, ha="left")
    ax.add_patch(Rectangle((0.72, 0.085), 0.018, 0.020, facecolor="#E5E7EB",
                           edgecolor="#D1D5DB", lw=0.6))
    label(ax, 0.748, 0.095, "已封死", fs=7.8, color=FAINT, ha="left")
    save(fig, "04", "fig04-02")


def fig03():
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    T = np.arange(8, 4097)
    ax.plot(T, T / T[0], color=GREEN, lw=1.6, label="状态空间 约线性")
    ax.plot(T, (T * np.log2(T)) / (T[0] * np.log2(T[0])), color=BLUE, lw=1.6,
            ls="--", label="带对数因子")
    ax.plot(T, (T / T[0]) ** 2, color=ACCENT, lw=1.8, label="注意力 平方")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("序列长度 T")
    ax.set_ylabel("相对计算量")
    ax.set_ylim(0.8, 1e5)
    clean(ax, grid=True)
    ax.legend(loc="upper left", fontsize=8.4)
    ax.annotate("长序列上差距拉开", xy=(2000, 6e4), xytext=(60, 2e4), fontsize=8.0,
                color=MUTED, arrowprops=dict(arrowstyle="->", color=FAINT, lw=0.9))
    fig.text(0.99, 0.01, "只画量级，不代表实测速度", ha="right", va="bottom",
             fontsize=7.6, color=FAINT)
    plt.tight_layout()
    save(fig, "04", "fig04-03")


def fig04():
    """4.7 节：谱半径与梯度范数。"""
    fig, ax = plt.subplots(figsize=(6.2, 3.5))
    T = np.arange(0, 201)
    for rho, c, ls in ((0.90, ACCENT, "-"), (0.99, GREEN, "-"), (1.00, MUTED, "--"),
                       (1.01, PINK, "-"), (1.05, PURPLE, ":")):
        ax.semilogy(T, rho ** T, color=c, lw=1.5, ls=ls, label=r"$\rho=%.2f$" % rho)
    ax.axhline(1.0, color=FAINT, lw=0.8, ls=":")
    ax.set_xlabel("回传步数 $T$")
    ax.set_ylabel(r"梯度范数 $\rho^{T}$")
    ax.set_xlim(0, 200)
    ax.set_ylim(1e-6, 1e4)
    clean(ax, grid=True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.28), ncol=5, fontsize=8.0,
              handlelength=1.8, columnspacing=1.0)
    plt.tight_layout()
    save(fig, "04", "fig04-04")


def fig05():
    """4.8 节：式 (4.10) 的两项与总计算量。"""
    fig, ax = plt.subplots(figsize=(6.4, 3.5))
    d = 1024
    T = np.logspace(2, 5.2, 300)
    proj = 4 * T * d ** 2
    attn = 2 * T ** 2 * d
    ax.loglog(T, proj, color=BLUE, lw=1.3, ls="--", label=r"投影 $4Td^{2}$")
    ax.loglog(T, attn, color=ACCENT, lw=1.3, ls=":", label=r"注意力 $2T^{2}d$")
    ax.loglog(T, proj + attn, color=INK, lw=1.8, label="合计")
    ax.axvline(2 * d, color=MUTED, lw=0.9, ls="-.")
    ax.annotate(r"$T=2d=2048$", xy=(2 * d, 4 * 2 * d * d ** 2), xytext=(320, 4e10),
                fontsize=8.2, color=MUTED,
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.8, shrinkA=2,
                                shrinkB=4, mutation_scale=7))
    ax.text(180, 3e9, "投影主导", fontsize=8.2, color=BLUE, ha="left", va="bottom")
    ax.text(2.4e4, 1.4e13, "平方项主导", fontsize=8.2, color=ACCENT, ha="center", va="bottom")
    ax.set_xlabel("序列长度 $T$")
    ax.set_ylabel("每层乘加次数")
    clean(ax, grid=True)
    ax.set_ylim(1e8, 3e14)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.28), ncol=3, fontsize=8.2,
              handlelength=2.0, columnspacing=1.6)
    ax.text(0.015, 0.94, "取 d = 1024", transform=ax.transAxes, fontsize=7.8,
            color=FAINT, ha="left", va="top")
    plt.tight_layout()
    save(fig, "04", "fig04-05")


def fig06():
    """2.9 节：S4 的递推路径与卷积路径，以及核的衰减。"""
    fig = plt.figure(figsize=(7.2, 3.9))
    ax = fig.add_axes([0.04, 0.44, 0.92, 0.50])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    # 上排：两条路径
    label(ax, 0.02, 0.90, "递推路径", fs=8.8, color=PURPLE, ha="left", weight="bold")
    for i in range(4):
        x = 0.06 + i * 0.115
        box(ax, x, 0.50, 0.085, 0.28, r"$h_%d$" % (i + 1), fc="#F5F3FF", ec=PURPLE,
            fs=8.6, lw=0.9)
        if i:
            arrow(ax, (x - 0.028, 0.64), (x - 0.004, 0.64), color=PURPLE, lw=0.9, ms=7)
    label(ax, 0.55, 0.64, "串行，每步 $O(N)$，总 $O(TN)$", fs=8.2, color=MUTED, ha="left")

    label(ax, 0.02, 0.355, "卷积路径", fs=8.8, color=GREEN, ha="left", weight="bold")
    box(ax, 0.06, 0.03, 0.16, 0.22, "核 $\\mathbf{K}$\n式 (4.15)", fc="#ECFDF5", ec=GREEN,
        fs=7.8, lw=0.9)
    box(ax, 0.30, 0.03, 0.16, 0.22, "整段输入", fc="white", ec=GREEN, fs=7.8, lw=0.9)
    box(ax, 0.54, 0.03, 0.16, 0.22, "一次卷积", fc="#ECFDF5", ec=GREEN, fs=7.8, lw=0.9)
    box(ax, 0.78, 0.03, 0.16, 0.22, "整段输出", fc="white", ec=GREEN, fs=7.8, lw=0.9)
    for x in (0.225, 0.465, 0.705):
        arrow(ax, (x, 0.14), (x + 0.07, 0.14), color=FAINT, lw=1.0)
    label(ax, 0.44, 0.355, "可并行，用 FFT，总 $O(T\\log T)$", fs=8.2, color=MUTED, ha="left")

    ax2 = fig.add_axes([0.10, 0.09, 0.40, 0.26])
    j = np.arange(0, 40)
    for rho, c in ((0.6065, ACCENT), (0.95, PURPLE)):
        ax2.plot(j, rho ** j, marker="o", ms=2.6, lw=1.2, color=c, label=r"$\bar{A}=%.4f$" % rho)
    ax2.set_xlabel("步数 $j$", fontsize=8.6)
    ax2.set_ylabel("核 $K_j/K_0$", fontsize=8.6)
    ax2.set_ylim(0, 1.05)
    ax2.tick_params(labelsize=8)
    clean(ax2, grid=True)
    ax2.legend(fontsize=7.8, handlelength=1.4, loc="upper right")
    save(fig, "04", "fig04-06")


fig01()
fig02()
fig03()
fig04()
fig05()
fig06()
