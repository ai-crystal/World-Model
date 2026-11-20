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


fig01()
fig02()
fig03()
