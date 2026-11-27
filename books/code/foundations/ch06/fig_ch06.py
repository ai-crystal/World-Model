# -*- coding: utf-8 -*-
"""第 6 章插图：加噪与去噪、引导强度、路径拉直。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa
from matplotlib.patches import FancyArrowPatch


def _blob(ax, n, scale, seed, color, centers):
    rng = np.random.default_rng(seed)
    k = rng.integers(0, len(centers), n)
    pts = np.array(centers)[k] + rng.normal(0, scale, (n, 2))
    ax.scatter(pts[:, 0], pts[:, 1], s=5, color=color, alpha=0.45, linewidths=0)


def fig01():
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.7))
    centers = [[-0.7, 0.5], [0.6, 0.7], [0.0, -0.7]]
    specs = [(0.10, "数据分布  t=0"), (0.55, r"中间时刻  $t=T/2$"), (1.45, "近似高斯  $t=T$")]
    for ax, (sc, ttl) in zip(axes, specs):
        _blob(ax, 300, sc, 4, ACCENT if sc < 1.4 else SLATE, centers)
        ax.set_title(ttl, fontsize=8.8, color=INK, pad=5)
        ax.set_xlim(-2.6, 2.6)
        ax.set_ylim(-2.3, 2.3)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(False)
    for x0, x1 in ((0.29, 0.39), (0.63, 0.73)):
        fig.add_artist(FancyArrowPatch((x0, 0.80), (x1, 0.80), transform=fig.transFigure,
                                       arrowstyle="-|>", mutation_scale=9, color=ACCENT, lw=1.1))
        fig.add_artist(FancyArrowPatch((x1, 0.17), (x0, 0.17), transform=fig.transFigure,
                                       arrowstyle="-|>", mutation_scale=9, color=BLUE, lw=1.1))
    fig.text(0.035, 0.795, "加噪", ha="left", fontsize=8.4, color=ACCENT)
    fig.text(0.035, 0.155, "去噪", ha="left", fontsize=8.4, color=BLUE)
    plt.tight_layout()
    save(fig, "06", "fig06-02")


def fig02():
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.7))
    centers = np.array([[-1.1, 0.7], [1.0, 0.8], [0.1, -1.0]])
    target = centers[0]
    rng = np.random.default_rng(9)
    titles = [r"$w$ 小  散", r"$w$ 适中  集中", r"$w$ 过大  收缩"]
    scales = [0.55, 0.22, 0.05]
    ps = [0.4, 0.86, 0.99]
    for ax, ttl, sc, pt in zip(axes, titles, scales, ps):
        for m in centers:
            ax.add_patch(Ellipse(m, 0.62, 0.62, fill=False, ec=FAINT, ls="--", lw=0.9))
        ax.add_patch(Ellipse(target, 0.62, 0.62, fill=False, ec=GREEN, ls="-", lw=1.2))
        k = np.where(rng.random(260) < pt, 0, rng.integers(1, 3, 260))
        pts = centers[k] + rng.normal(0, sc, (260, 2))
        ax.scatter(pts[:, 0], pts[:, 1], s=4, color=ACCENT, alpha=0.4, linewidths=0)
        ax.set_title(ttl, fontsize=8.8, color=INK, pad=5)
        ax.set_xlim(-2.5, 2.5)
        ax.set_ylim(-2.2, 2.2)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(False)
    fig.text(0.99, 0.01, "绿圈为目标条件，二维示意", ha="right", va="bottom",
             fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "06", "fig06-05")


def fig03():
    fig, axes = plt.subplots(1, 2, figsize=(6.8, 2.8), sharex=True, sharey=True)
    rng = np.random.default_rng(3)
    src = rng.normal(0, 0.22, (60, 2)) + np.array([-1.4, 0.0])
    dst = rng.normal(0, 0.16, (60, 2)) + np.array([1.5, 0.4])

    ax = axes[0]
    ax.scatter(src[:, 0], src[:, 1], s=6, color=SLATE, alpha=0.5, linewidths=0)
    ax.scatter(dst[:, 0], dst[:, 1], s=6, color=ACCENT, alpha=0.6, linewidths=0)
    t = np.linspace(0, 1, 200)
    cx = -1.4 + 2.9 * t
    cy = 0.9 * np.sin(np.pi * t) - 0.35 * np.sin(2 * np.pi * t) + 0.4 * t
    ax.plot(cx, cy, color=BLUE, lw=1.4)
    for tt in np.linspace(0.15, 0.9, 4):
        i = int(tt * 199)
        ax.add_patch(Circle((cx[i], cy[i]), 0.032, facecolor="white", edgecolor=BLUE, lw=0.9, zorder=4))
    ax.set_title("扩散 路径弯曲", fontsize=8.8, color=INK, pad=5)

    ax = axes[1]
    ax.scatter(src[:, 0], src[:, 1], s=6, color=SLATE, alpha=0.5, linewidths=0)
    ax.scatter(dst[:, 0], dst[:, 1], s=6, color=ACCENT, alpha=0.6, linewidths=0)
    ax.plot([-1.4, 1.5], [0.0, 0.4], color=GREEN, lw=1.4)
    for tt in np.linspace(0.15, 0.9, 4):
        ax.add_patch(Circle((-1.4 + 2.9 * tt, 0.4 * tt), 0.032, facecolor="white",
                            edgecolor=GREEN, lw=0.9, zorder=4))
    ax.set_title("整流后 近似直线", fontsize=8.8, color=INK, pad=5)

    for ax in axes:
        ax.set_xlim(-2.2, 2.4)
        ax.set_ylim(-1.5, 1.8)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(False)
    fig.text(0.02, 0.02, "灰色为噪声，橙色为数据，圆点为采样时刻", ha="left", va="bottom",
             fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "06", "fig06-06")


# ---------- 以下为第二轮扩写新增 ----------

def fig_sched():
    """图 6-1 线性与余弦调度的对比（实算）。"""
    T = 1000
    b = np.linspace(1e-4, 0.02, T)
    ab_lin = np.cumprod(1 - b)
    s = 0.008
    fcos = lambda t: np.cos((t / T + s) / (1 + s) * np.pi / 2) ** 2
    ab_cos = np.array([fcos(t + 1) / fcos(0) for t in range(T)])
    ab_cos = np.clip(ab_cos, 1e-5, None)
    tt = np.arange(1, T + 1)

    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.85))
    ax = axes[0]
    ax.plot(tt, ab_lin, color=ACCENT, lw=1.6, label="线性")
    ax.plot(tt, ab_cos, color=BLUE, lw=1.6, label="余弦")
    ax.axhline(0.5, color=FAINT, lw=0.8, ls=":")
    ax.annotate("", xy=(260, 0.5), xytext=(260, 0.06),
                arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.8, ls="--"))
    ax.annotate("", xy=(497, 0.5), xytext=(497, 0.06),
                arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.8, ls="--"))
    label(ax, 200, 0.74, "$t=260$", fs=7.4, color=ACCENT, ha="right")
    label(ax, 515, 0.72, "$t=497$", fs=7.4, color=BLUE, ha="left")
    ax.set_xlabel("扩散步 $t$", fontsize=9)
    ax.set_ylabel(r"$\bar\alpha_t$", fontsize=9.4)
    ax.set_xlim(0, 1000)
    ax.set_ylim(-0.03, 1.05)
    ax.legend(loc="lower left", fontsize=8.2)
    clean(ax, grid=True)

    ax = axes[1]
    grid = np.logspace(-4, 4, 220)
    for nm, a, col in (("线性", ab_lin, ACCENT), ("余弦", ab_cos, BLUE)):
        snr = agg = a / (1 - a)
        frac = [(snr < g).mean() for g in grid]
        ax.plot(np.log10(grid), frac, color=col, lw=1.6, label=nm)
    ax.axvline(-2, color=FAINT, lw=0.8, ls=":")
    label(ax, -2.55, 0.55, r"SNR $=10^{-2}$", fs=7.2, color=MUTED, ha="center", rot=90)
    label(ax, -1.86, 0.30, "34%", fs=8, color=ACCENT, ha="left")
    label(ax, -1.86, 0.045, "6%", fs=8, color=BLUE, ha="left")
    ax.set_xlabel(r"$\log_{10}\,\mathrm{SNR}$", fontsize=9)
    ax.set_ylabel("步数占比", fontsize=9.4)
    ax.set_xlim(-4, 4)
    ax.set_ylim(-0.03, 1.03)
    ax.legend(loc="upper left", fontsize=8.2)
    clean(ax, grid=True)
    fig.text(0.99, 0.02, "按 $T=1000$ 实算", ha="right", va="bottom", fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "06", "fig06-01")


def fig_weights():
    """图 6-3 三种损失权重（实算，纵轴取对数）。"""
    T = 1000
    b = np.linspace(1e-4, 0.02, T)
    ab = np.cumprod(1 - b)
    w_vlb = b / (2 * (1 - b) * (1 - ab))
    snr = ab / (1 - ab)
    gamma = 5.0
    w_snr = np.minimum(snr, gamma) / snr
    tt = np.arange(1, T + 1)

    fig, ax = plt.subplots(figsize=(6.6, 3.2))
    ax.semilogy(tt, w_vlb, color=ACCENT, lw=1.7, label=r"下界权重（固定方差）")
    ax.semilogy(tt, np.ones(T), color=SLATE, lw=1.4, ls=(0, (6, 4)), label="简化损失的等权", zorder=6)
    ax.semilogy(tt, w_snr, color=GREEN, lw=1.5, ls=":", label=r"按信噪比截断（$\gamma=5$）")
    ax.set_xlabel("扩散步 $t$", fontsize=9.4)
    ax.set_ylabel("相对权重（对数轴）", fontsize=9.4)
    ax.set_xlim(0, 1000)
    ax.set_ylim(3e-5, 3)
    ax.legend(loc="upper center", fontsize=8.2, ncol=1)
    clean(ax, grid=True)
    ax.scatter([1], [0.5], s=26, color=ACCENT, zorder=7)
    ax.annotate(r"$t=1$ 处约 $0.5$", xy=(12, 0.5), xytext=(90, 0.30),
                fontsize=7.8, color=ACCENT,
                arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.7))
    label(ax, 700, 4.2e-3, "中段最小", fs=7.8, color=MUTED)
    fig.text(0.99, 0.02, "按线性调度实算", ha="right", va="bottom", fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "06", "fig06-03")


def fig_ddim():
    """图 6-4 确定性与随机采样、密集与稀疏取样。"""
    tau = np.linspace(0, 1, 300)
    cx = -1.4 + 2.8 * tau
    cy = 0.95 * np.sin(np.pi * tau) - 0.45 * tau

    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.9))
    ax = axes[0]
    rng = np.random.default_rng(7)
    for _ in range(16):
        amp = 0.20 * np.sin(np.pi * tau) * rng.normal(1.0, 0.45)
        w = np.convolve(rng.normal(0, 1, tau.size), np.ones(21) / 21, mode="same")
        ax.plot(cx, cy + amp * w / (np.abs(w).max() + 1e-9),
                color=BLUE, lw=0.8, alpha=0.42, zorder=2)
    ax.plot(cx, cy, color=ACCENT, lw=1.8, zorder=3)
    for tv in np.linspace(0.1, 0.9, 5):
        i = int(tv * (tau.size - 1))
        ax.scatter([cx[i]], [cy[i]], s=15, color="white", edgecolor=ACCENT, lw=0.9, zorder=5)
    ax.scatter([cx[0]], [cy[0]], s=30, color=SLATE, zorder=6)
    ax.scatter([cx[-1]], [cy[-1]], s=30, color=GREEN, zorder=6)
    label(ax, cx[0] - 0.02, cy[0] + 0.20, "噪声", fs=8, color=SLATE)
    label(ax, cx[-1] + 0.05, cy[-1] - 0.18, "数据", fs=8, color=GREEN)
    label(ax, 0.15, 0.93, r"$\eta=1$ 走出一族", fs=7.8, color=BLUE)
    ax.set_title(r"$\eta$ 决定随机性", fontsize=9, color=INK, pad=5)

    ax = axes[1]
    ax.plot(cx, cy, color=SLATE, lw=0.9, ls="--", alpha=0.8, zorder=2)
    idx2 = np.linspace(0, tau.size - 1, 3).astype(int)
    ax.plot(cx[idx2], cy[idx2], color=ACCENT, lw=1.6, marker="o", ms=4.2,
            markerfacecolor="white", zorder=3)
    idx10 = np.linspace(0, tau.size - 1, 11).astype(int)
    ax.plot(cx[idx10], cy[idx10], color=GREEN, lw=1.3, marker="o", ms=3.2,
            markerfacecolor="white", zorder=4)
    k = tau.size // 2
    ax.annotate("", xy=(cx[k], cy[k]), xytext=(cx[k], -0.225),
                arrowprops=dict(arrowstyle="<->", color=PINK, lw=1.1))
    label(ax, cx[k], -0.45, "弦与弧的偏差", fs=7.6, color=PINK)
    label(ax, -1.15, -0.78, "橙 2 段  绿 10 段", fs=7.8, color=MUTED, ha="left")
    ax.set_title("步数决定离散化误差", fontsize=9, color=INK, pad=5)

    for ax in axes:
        ax.set_xlim(-1.85, 1.85)
        ax.set_ylim(-1.05, 1.30)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(False)
    fig.text(0.02, 0.02, "二维示意，轨迹形状不代表真实采样路径", ha="left", va="bottom",
             fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "06", "fig06-04")



fig_sched()
fig01()
fig_weights()
fig_ddim()
fig02()
fig03()
