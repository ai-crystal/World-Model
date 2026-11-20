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
    save(fig, "06", "fig06-01")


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
    save(fig, "06", "fig06-02")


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
    save(fig, "06", "fig06-03")


fig01()
fig02()
fig03()
