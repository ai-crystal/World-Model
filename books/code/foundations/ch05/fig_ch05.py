# -*- coding: utf-8 -*-
"""第 5 章插图：教师强制与自由运行、模式崩塌、三种模型的覆盖差异。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.0, 3.2)
    for x0, ttl, col in ((0.02, "训练 教师强制", BLUE), (0.51, "推理 自由运行", ACCENT)):
        ax.add_patch(Rectangle((x0, 0.09), 0.47, 0.80, facecolor="white",
                               edgecolor=GRID, lw=0.9, zorder=0))
        label(ax, x0 + 0.025, 0.835, ttl, fs=9.0, color=col, weight="bold", ha="left")

    # 左
    lab = [r"$x_1$", r"$x_2$", r"$x_3$"]
    for i, t in enumerate(lab):
        box(ax, 0.042 + i * 0.058, 0.52, 0.044, 0.13, t, fc=SOFT[1], ec=BLUE, fs=8.2)
    box(ax, 0.228, 0.50, 0.10, 0.17, "模型", fc="white", ec=MUTED, fs=8.4)
    box(ax, 0.378, 0.52, 0.05, 0.13, r"$\hat{y}_4$", fc="white", ec=ACCENT, fs=8.2)
    arrow(ax, (0.210, 0.585), (0.225, 0.585), color=FAINT, lw=1.0)
    arrow(ax, (0.330, 0.585), (0.375, 0.585), color=FAINT, lw=1.0)
    arrow(ax, (0.403, 0.735), (0.403, 0.655), color=GREEN, lw=1.0, ls="--", ms=6)
    label(ax, 0.393, 0.752, r"对齐 $x_4$", fs=8.0, color=GREEN, ha="right")
    label(ax, 0.245, 0.40, "前缀全部可信", fs=7.6, color=BLUE)
    label(ax, 0.245, 0.335, "损失只算一次", fs=7.6, color=MUTED)
    label(ax, 0.245, 0.22, "所有位置可并行", fs=7.6, color=MUTED)

    # 右
    lab2 = [r"$\hat{y}_1$", r"$\hat{y}_2$", r"$\hat{y}_3$"]
    for i, t in enumerate(lab2):
        box(ax, 0.532 + i * 0.058, 0.52, 0.044, 0.13, t, fc="#FDF2F8", ec=ACCENT, fs=8.0)
    box(ax, 0.718, 0.50, 0.10, 0.17, "模型", fc="white", ec=MUTED, fs=8.4)
    box(ax, 0.868, 0.52, 0.05, 0.13, r"$\hat{y}_4$", fc="white", ec=ACCENT, fs=8.2)
    arrow(ax, (0.700, 0.585), (0.715, 0.585), color=FAINT, lw=1.0)
    arrow(ax, (0.820, 0.585), (0.865, 0.585), color=FAINT, lw=1.0)
    label(ax, 0.645, 0.44, "前缀是自己上一刻的输出", fs=7.6, color=ACCENT)
    label(ax, 0.725, 0.335, "一步偏，步步偏", fs=7.6, color=MUTED)
    label(ax, 0.725, 0.22, "训练时没见过这种输入", fs=7.6, color=MUTED)
    save(fig, "05", "fig05-01")


def fig02():
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    x = np.linspace(-5.5, 5.5, 800)
    peaks = [(-3.2, 0.9), (0.0, 0.9), (3.0, 0.9)]
    p = sum(np.exp(-(x - m) ** 2 / (2 * s ** 2)) / (s * np.sqrt(2 * np.pi)) for m, s in peaks) / 3
    q = (np.exp(-(x + 3.2) ** 2 / (2 * 0.8 ** 2)) + np.exp(-x ** 2 / (2 * 0.8 ** 2))) / 2
    ax.fill_between(x, 0, p, color=SLATE, alpha=0.16)
    ax.plot(x, p, color=SLATE, lw=1.4, ls="--", label="数据分布")
    ax.plot(x, q, color=ACCENT, lw=1.8, label="生成分布")
    ax.set_xlabel("样本空间")
    ax.set_ylabel("密度")
    ax.set_ylim(0, 0.52)
    clean(ax, grid=True)
    ax.legend(loc="upper left", fontsize=8.4)
    ax.annotate("整块丢失", xy=(3.0, 0.03), xytext=(2.1, 0.20), fontsize=8.0, color=PINK,
                arrowprops=dict(arrowstyle="->", color=PINK, lw=0.9))
    fig.text(0.99, 0.01, "曲线为示意，非实测", ha="right", va="bottom", fontsize=7.6,
             color=FAINT)
    plt.tight_layout()
    save(fig, "05", "fig05-02")


def fig03():
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.8))
    rng = np.random.default_rng(21)
    centers = np.array([[-1.2, 0.6], [1.1, 0.9], [0.1, -1.0]])
    titles = ["自回归 覆盖广但有漂移", "对抗 锐利但漏峰", "变分 全但有模糊"]
    cols = [BLUE, ACCENT, PURPLE]

    def blobs(n, scale, shift=(0, 0)):
        k = rng.integers(0, 3, n)
        return centers[k] + rng.normal(0, scale, (n, 2)) + np.array(shift), k

    a, _ = blobs(340, 0.24, (0.06, -0.10))
    b, kb = blobs(340, 0.09)
    c, _ = blobs(340, 0.36)
    sets = [a, b[kb != 2], c]
    for ax, ttl, col, pts in zip(axes, titles, cols, sets):
        for m in centers:
            ax.add_patch(Ellipse(m, 0.58, 0.58, fill=False, ec=FAINT, ls="--", lw=0.9))
        ax.scatter(pts[:, 0], pts[:, 1], s=5, color=col, alpha=0.45, linewidths=0)
        ax.set_title(ttl, fontsize=8.6, color=INK, pad=5)
        ax.set_xlim(-2.3, 2.3)
        ax.set_ylim(-2.1, 2.0)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(False)
    fig.text(0.99, 0.01, "二维合成数据，虚线为真实分布的范围", ha="right", va="bottom",
             fontsize=7.4, color=FAINT)
    plt.tight_layout(w_pad=0.6)
    save(fig, "05", "fig05-03")


def fig04():
    """5.4 节：最优判别器是密度比。"""
    fig, axes = plt.subplots(2, 1, figsize=(6.3, 3.9), sharex=True,
                             gridspec_kw={"height_ratios": [1.25, 1.0]})
    x = np.linspace(-2.6, 3.2, 600)
    pd = np.exp(-0.5 * (x / 0.5) ** 2) / (0.5 * np.sqrt(2 * np.pi))
    pg = np.exp(-0.5 * ((x - 0.6) / 0.5) ** 2) / (0.5 * np.sqrt(2 * np.pi))
    ax = axes[0]
    ax.plot(x, pd, color=BLUE, lw=1.6, label=r"数据 $p_{\mathrm{data}}$")
    ax.plot(x, pg, color=PINK, lw=1.6, label=r"生成 $p_g$")
    ax.fill_between(x, pg, color=PINK, alpha=0.07)
    ax.axvline(0.3, color=MUTED, lw=0.9, ls=":")
    ax.annotate("两密度交点", xy=(0.30, 0.62), xytext=(1.45, 0.60), fontsize=8.0,
                color=MUTED, ha="left", va="center",
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.8, shrinkA=2,
                                shrinkB=4, mutation_scale=7))
    ax.set_ylabel("密度", fontsize=9)
    ax.set_ylim(0, 0.85)
    clean(ax, grid=True)
    ax.legend(fontsize=8.4, handlelength=1.6, loc="upper left")

    ax = axes[1]
    D = pd / (pd + pg)
    ax.plot(x, D, color=ACCENT, lw=1.7)
    ax.axhline(0.5, color=FAINT, lw=0.9, ls="--")
    for xv in (0.0, 0.6):
        ax.scatter([xv], [pd[np.argmin(abs(x - xv))] / (pd[np.argmin(abs(x - xv))] + pg[np.argmin(abs(x - xv))])],
                   s=24, color="#7C3F06", zorder=6)
    ax.text(0.03, 0.60, r"$D^\star(0)=0.673$", fontsize=8.2, color="#7C3F06",
            transform=ax.transAxes, ha="left", va="bottom")
    ax.text(0.97, 0.32, r"$D^\star(0.6)=0.327$", fontsize=8.2, color="#7C3F06",
            transform=ax.transAxes, ha="right", va="bottom")
    ax.set_ylabel(r"$D^\star(\mathbf{x})$", fontsize=10)
    ax.set_xlabel("样本空间", fontsize=9)
    ax.set_ylim(0, 1.05)
    ax.set_xlim(-2.6, 3.2)
    clean(ax, grid=True)
    plt.tight_layout()
    save(fig, "05", "fig05-04")


def fig05():
    """5.5 节：两个 KL 方向的最优单峰高斯。"""
    fig, ax = plt.subplots(figsize=(6.4, 3.5))
    x = np.linspace(-5.5, 5.5, 800)
    s = 0.6
    p = 0.5 * np.exp(-0.5 * ((x + 3) / s) ** 2) / (s * np.sqrt(2 * np.pi)) \
        + 0.5 * np.exp(-0.5 * ((x - 3) / s) ** 2) / (s * np.sqrt(2 * np.pi))
    qf = np.exp(-0.5 * (x / 3.06) ** 2) / (3.06 * np.sqrt(2 * np.pi))
    qr = np.exp(-0.5 * ((x - 3) / 0.6) ** 2) / (0.6 * np.sqrt(2 * np.pi))
    ax.fill_between(x, p, color="#D1D5DB", alpha=0.85, label="数据（双峰）")
    ax.plot(x, qf, color=ACCENT, lw=1.8, label=r"$\mathrm{KL}(p\|q)$ 的解")
    ax.plot(x, qr, color=PURPLE, lw=1.8, label=r"$\mathrm{KL}(q\|p)$ 的解")
    ax.annotate("两峰之间被填平", xy=(0.0, 0.09), xytext=(-1.9, 0.46), fontsize=8.2,
                color=ACCENT, ha="center",
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.8, shrinkA=2,
                                shrinkB=4, mutation_scale=7))
    ax.annotate("左峰完全没覆盖", xy=(-3.0, 0.30), xytext=(-4.9, 0.60), fontsize=8.2,
                color=PURPLE, ha="left",
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.8, shrinkA=2,
                                shrinkB=4, mutation_scale=7))
    ax.set_xlabel("样本空间", fontsize=9)
    ax.set_ylabel("密度", fontsize=9)
    ax.set_xlim(-5.5, 5.5)
    ax.set_ylim(0, 0.75)
    clean(ax, grid=True)
    ax.legend(fontsize=8.2, handlelength=1.8, loc="upper right")
    ax.text(0.30, 0.90, "KL 数值：橙色 3.71 奈特，紫色 0.69 奈特", transform=ax.transAxes,
            fontsize=7.8, color=FAINT, ha="left", va="bottom")
    plt.tight_layout()
    save(fig, "05", "fig05-05")


fig01()
fig02()
fig03()
fig04()
fig05()
