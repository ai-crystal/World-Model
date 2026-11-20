# -*- coding: utf-8 -*-
"""第 9 章插图：MPC 闭环、CEM 迭代、搜索树。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.0, 2.9)
    box(ax, 0.06, 0.44, 0.13, 0.18, "当前状态", fc=SOFT[2], ec=GREEN, fs=8.4)
    box(ax, 0.255, 0.62, 0.16, 0.16, "采样候选\n动作序列", fc="white", ec=MUTED, fs=7.8)
    box(ax, 0.255, 0.38, 0.16, 0.16, "模型推演\n$H$ 步", fc="white", ec=ACCENT, fs=7.8)
    box(ax, 0.485, 0.50, 0.14, 0.16, "算累积回报\n排序", fc="white", ec=MUTED, fs=7.8)
    box(ax, 0.685, 0.50, 0.13, 0.16, "取第一条\n动作", fc=SOFT[0], ec=ACCENT, fs=7.8)
    box(ax, 0.865, 0.50, 0.10, 0.16, "环境", fc="white", ec=NAVY, fs=8.4)

    arrow(ax, (0.192, 0.53), (0.252, 0.68), color=FAINT, lw=1.0)
    arrow(ax, (0.192, 0.53), (0.252, 0.46), color=FAINT, lw=1.0)
    arrow(ax, (0.417, 0.70), (0.482, 0.60), color=FAINT, lw=1.0)
    arrow(ax, (0.417, 0.46), (0.482, 0.55), color=FAINT, lw=1.0)
    arrow(ax, (0.627, 0.58), (0.682, 0.58), color=FAINT, lw=1.0)
    arrow(ax, (0.817, 0.58), (0.862, 0.58), color=ACCENT, lw=1.2)
    label(ax, 0.838, 0.655, r"$\mathbf{a}_t$", fs=8.4, color=ACCENT)

    curve_arrow(ax, [(0.915, 0.495), (0.915, 0.20), (0.125, 0.20), (0.125, 0.435)],
                color=BLUE, lw=1.2, ms=9, ls="--")
    label(ax, 0.52, 0.155, r"新观测 $\mathbf{o}_{t+1}$，整轮重算", fs=7.8, color=BLUE)

    label(ax, 0.335, 0.86, r"$M$ 条候选", fs=7.6, color=MUTED)
    label(ax, 0.335, 0.29, "只用模型，不碰环境", fs=7.6, color=ACCENT)
    save(fig, "09", "fig09-01")


def fig02():
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.9))
    rng = np.random.default_rng(13)
    best = np.array([0.85, 0.72])
    X, Y = np.meshgrid(np.linspace(-1.4, 1.4, 160), np.linspace(-1.2, 1.2, 160))
    R = np.exp(-(((X - best[0]) ** 2) / 0.55 + ((Y - best[1]) ** 2) / 0.38))
    mu = np.array([-0.55, -0.35])
    sd = np.array([0.55, 0.50])
    titles = ["第 1 轮 分布很宽", "第 3 轮 开始集中", "第 6 轮 锁在一处"]
    for k, ax in enumerate(axes):
        ax.contourf(X, Y, R, levels=8, cmap="YlOrBr", alpha=0.55)
        pts = rng.normal(mu, sd, (60, 2))
        ax.scatter(pts[:, 0], pts[:, 1], s=9, color=INK, alpha=0.45, linewidths=0)
        thr = np.percentile(R[np.clip(((pts[:, 0] + 1.4) / 2.8 * 159).astype(int), 0, 159),
                              np.clip(((pts[:, 1] + 1.2) / 2.4 * 159).astype(int), 0, 159)], 80)
        ax.add_patch(Ellipse(mu, 2 * sd[0], 2 * sd[1], fill=False, ec=BLUE, lw=1.3))
        ax.set_title(titles[k], fontsize=8.4, color=INK, pad=4)
        ax.set_xlim(-1.4, 1.4)
        ax.set_ylim(-1.2, 1.2)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(False)
        mu = mu + 0.42 * (best - mu) if k < 2 else best + rng.normal(0, 0.02, 2)
        sd = sd * 0.55
    fig.text(0.5, 0.02, "底色为回报，点为采样，蓝圈为当前分布的 1σ", ha="center",
             fontsize=7.6, color=MUTED)
    plt.tight_layout(w_pad=0.6)
    save(fig, "09", "fig09-02")


def fig03():
    fig, ax = canvas(7.1, 3.3)
    pos = {
        "r": (0.50, 0.86),
        "a": (0.26, 0.62), "b": (0.50, 0.62), "c": (0.74, 0.62),
        "a1": (0.14, 0.36), "a2": (0.36, 0.36),
        "b1": (0.50, 0.36), "b2": (0.66, 0.36),
        "b1a": (0.44, 0.12), "b1b": (0.58, 0.12),
    }
    edges = [("r", "a"), ("r", "b"), ("r", "c"), ("a", "a1"), ("a", "a2"),
             ("b", "b1"), ("b", "b2"), ("b1", "b1a"), ("b1", "b1b")]
    vis = {"r": "48/0.62", "a": "9/0.55", "b": "31/0.78", "c": "8/0.41",
           "a1": "5/0.60", "a2": "4/0.48", "b1": "19/0.82", "b2": "12/0.70",
           "b1a": "11/0.88", "b1b": "8/0.76"}
    for p, q in edges:
        hot = p in ("r", "b", "b1") and q in ("b", "b1", "b1a", "b1b")
        arrow(ax, (pos[p][0], pos[p][1] - 0.045), (pos[q][0], pos[q][1] + 0.045),
              color=(ACCENT if hot else FAINT), lw=(1.5 if hot else 0.9),
              ms=(9 if hot else 6), z=2 if hot else 1)
    for k, (x, y) in pos.items():
        hot = k in ("r", "b", "b1", "b1a")
        ax.add_patch(Circle((x, y), 0.045, facecolor=("white" if not hot else SOFT[0]),
                            edgecolor=(ACCENT if hot else MUTED), lw=1.2, zorder=4))
        label(ax, x, y + 0.004, vis[k], fs=6.8, color=(ACCENT if hot else MUTED))
    label(ax, 0.50, 0.955, "根", fs=7.6, color=MUTED)
    label(ax, 0.03, 0.975, "叶子由模型推演得到，不是真实交互", fs=7.6, color=MUTED, ha="left")
    label(ax, 0.82, 0.905, "访问次数 / 估计价值", fs=7.4, color=MUTED, ha="left")
    save(fig, "09", "fig09-03")


fig01()
fig02()
fig03()
