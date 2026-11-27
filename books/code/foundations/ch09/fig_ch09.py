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
    save(fig, "09", "fig09-04")


# ---------- 以下为第二轮扩写新增 ----------

def _cost(A):
    """二维代价地形：一个偏斜的椭球谷，真最优在 (0.9, 0.6)。"""
    return -(((A[:, 0] - 0.9) ** 2) / 0.9 + ((A[:, 1] - 0.6) ** 2) / 0.35
             + 0.35 * (A[:, 0] - 0.9) * (A[:, 1] - 0.6))


def fig_cem_mppi():
    """图 9-3 硬截断与指数加权两种更新（实算）。"""
    rng = np.random.default_rng(11)
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.9), sharex=True, sharey=True)
    best = np.array([0.9, 0.6])
    for ax, mode, ttl in ((axes[0], "cem", "交叉熵 硬截断"),
                          (axes[1], "mppi", "指数加权平均")):
        mu, sg = np.array([-0.55, -0.35]), np.array([0.52, 0.42])
        ax.scatter([mu[0]], [mu[1]], s=14, color=SLATE, zorder=4)
        for it in range(3):
            A = mu + sg * rng.normal(size=(220, 2))
            R = _cost(A)
            if mode == "cem":
                idx = np.argsort(R)[-30:]
                ax.scatter(A[idx, 0], A[idx, 1], s=6, color=ACCENT, alpha=0.45, linewidths=0)
                mu, sg = A[idx].mean(0), A[idx].std(0) + 0.02
            else:
                w = np.exp((R - R.max()) / 0.28)
                w = w / w.sum()
                ax.scatter(A[:, 0], A[:, 1], s=5, color=GREEN, alpha=0.30, linewidths=0)
                mu = (w[:, None] * A).sum(0)
            ax.add_patch(Ellipse(mu, 2 * sg[0], 2 * sg[1], fill=False,
                                 ec=(ACCENT if mode == "cem" else GREEN), lw=1.2, zorder=5))
            ax.annotate("", xy=(mu[0], mu[1]), xytext=(mu[0] - sg[0] * 0.6, mu[1] - sg[1] * 0.6),
                        arrowprops=dict(arrowstyle="-|>", color=(ACCENT if mode == "cem" else GREEN),
                                        lw=0.9))
        ax.scatter([best[0]], [best[1]], marker="*", s=80, color=BLUE, zorder=6)
        ax.set_title(ttl, fontsize=8.8, color=INK, pad=5)
        ax.set_xlim(-1.4, 1.5)
        ax.set_ylim(-1.3, 1.4)
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(False)
    fig.text(0.02, 0.02, "蓝星为最优点，椭圆为当前分布，灰点为初始均值", ha="left", va="bottom",
             fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "09", "fig09-03")


def fig_puct():
    """图 9-5 无先验与有先验两种搜索的访问分布（小树实算）。"""
    rng = np.random.default_rng(5)
    n_arm = 5
    q_true = np.array([0.30, 0.55, 0.85, 0.50, 0.20])
    prior = np.array([0.10, 0.20, 0.55, 0.10, 0.05])

    def run(use_prior, n_sim=200, c=1.2):
        N = np.zeros(n_arm)
        Q = np.zeros(n_arm)
        for t in range(n_sim):
            if use_prior:
                score = Q + c * prior * np.sqrt(N.sum() + 1) / (1 + N)
            else:
                score = Q + c * np.sqrt(np.log(t + 1) / (N + 1e-9))
            a = int(np.argmax(score))
            N[a] += 1
            Q[a] += (q_true[a] + rng.normal(0, 0.12) - Q[a]) / N[a]
        return N

    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.7), sharey=True)
    for ax, up, ttl in ((axes[0], False, "只有计数，无先验"),
                        (axes[1], True, "带策略先验")):
        N = run(up)
        ax.bar(np.arange(n_arm), N, color=(ACCENT if not up else GREEN),
               alpha=0.8, width=0.62)
        for i, v in enumerate(N):
            ax.text(i, v + 6, "%d" % v, ha="center", fontsize=7.4, color=MUTED)
        ax.set_xticks(np.arange(n_arm))
        ax.set_xticklabels(["$a_1$", "$a_2$", "$a_3$", "$a_4$", "$a_5$"], fontsize=8.4)
        ax.set_title(ttl, fontsize=8.8, color=INK, pad=5)
        ax.set_ylim(0, 215)
        clean(ax, grid=False)
    axes[0].set_ylabel("根节点访问次数", fontsize=8.8)
    plt.tight_layout()
    save(fig, "09", "fig09-05")


def fig_budget():
    """图 9-6 固定预算下候选数与时域的取舍。"""
    H = np.linspace(5, 100, 200)
    fig, ax = plt.subplots(figsize=(6.6, 3.0))
    for B, col in ((1e4, ACCENT), (3e4, GREEN), (1e5, BLUE)):
        ax.plot(H, B / H, color=col, lw=1.6, label="%d 次前向" % int(B))
    ax.set_yscale("log")
    ax.set_xlabel("规划时域 $H$（步）", fontsize=9.2)
    ax.set_ylabel("可用的候选序列数 $M$（对数）", fontsize=9.2)
    ax.set_xlim(5, 100)
    ax.set_ylim(60, 6000)
    ax.legend(loc="upper right", fontsize=8.2)
    label(ax, 88, 300, "看得远 但粗", fs=7.8, color=MUTED, ha="center")
    label(ax, 12, 4000, "看得细 但近", fs=7.8, color=MUTED, ha="center")
    clean(ax, grid=True)
    fig.text(0.99, 0.02, r"$M \approx B/H$，未计重规划开销", ha="right", va="bottom",
             fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "09", "fig09-06")


fig01()
fig02()
fig_cem_mppi()
fig03()
fig_puct()
fig_budget()
