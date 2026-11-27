# -*- coding: utf-8 -*-
"""第 8 章插图：三种潜变量、一步与多步误差、集成分歧。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.1, 3.2)
    for x0, ttl, col in ((0.01, "确定性向量", BLUE), (0.345, "高斯隐状态", PURPLE),
                         (0.675, "离散隐状态", GREEN)):
        ax.add_patch(Rectangle((x0, 0.09), 0.315, 0.78, facecolor="white",
                               edgecolor=GRID, lw=0.9, zorder=0))
        label(ax, x0 + 0.155, 0.80, ttl, fs=8.8, color=col, weight="bold")

    # 左：一条线
    ax.add_patch(Rectangle((0.045, 0.22), 0.24, 0.48, facecolor="#FAFAFB",
                           edgecolor=GRID, lw=0.7, zorder=0))
    xs = np.linspace(0.07, 0.26, 6)
    ys = [0.32, 0.38, 0.42, 0.47, 0.50, 0.55]
    ax.plot(xs, ys, color=BLUE, lw=1.2, ls="-")
    ax.scatter(xs, ys, s=14, color="white", edgecolor=BLUE, lw=0.8, zorder=3)
    label(ax, 0.165, 0.155, "一条确定的轨迹", fs=7.4, color=MUTED)

    # 中：扇形
    ax.add_patch(Rectangle((0.38, 0.22), 0.24, 0.48, facecolor="#FAFAFB",
                           edgecolor=GRID, lw=0.7, zorder=0))
    ns = np.linspace(0.40, 0.59, 6)
    base = np.linspace(0.33, 0.53, 6)
    spread = np.linspace(0.0, 0.11, 6)
    ax.fill_between(ns, base - spread, base + spread, color=PURPLE, alpha=0.15, lw=0)
    ax.plot(ns, base, color=PURPLE, lw=1.1, ls="-")
    ax.scatter(ns, base, s=10, color="white", edgecolor=PURPLE, lw=0.7, zorder=3)
    label(ax, 0.50, 0.155, "一族可能的轨迹", fs=7.4, color=MUTED)

    # 右：离散网格
    ax.add_patch(Rectangle((0.715, 0.22), 0.24, 0.48, facecolor="#FAFAFB",
                           edgecolor=GRID, lw=0.7, zorder=0))
    for i in range(5):
        for j in range(3):
            cx = 0.745 + i * 0.043
            cy = 0.28 + j * 0.055
            filled = (i, j) in [(0, 0), (1, 1), (2, 1), (3, 2), (4, 2)]
            ax.add_patch(Rectangle((cx - 0.012, cy - 0.014), 0.024, 0.028,
                                   facecolor=(GREEN if filled else "white"),
                                   edgecolor=(GREEN if filled else "#D1D5DB"),
                                   alpha=(0.75 if filled else 1.0), lw=0.8, zorder=3))
    label(ax, 0.835, 0.155, "有限组合里的几个点", fs=7.4, color=MUTED)
    save(fig, "08", "fig08-01")


def fig02():
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    k = np.arange(0, 11)
    one = 0.05 + 0.028 * k ** 1.6
    multi = 0.09 + 0.012 * k ** 1.3
    ax.plot(k, one, color=ACCENT, lw=1.8, marker="o", ms=3.2, label="只训一步")
    ax.plot(k, multi, color=GREEN, lw=1.8, marker="s", ms=3.0, label="训多步")
    ax.set_xlabel("推演步长 k")
    ax.set_ylabel("预测误差")
    ax.set_ylim(0, 0.9)
    clean(ax, grid=True)
    ax.legend(loc="upper left", fontsize=8.4)
    idx = np.argmin(np.abs(one - multi))
    ax.axvline(k[idx], color=FAINT, ls=":", lw=0.9)
    ax.annotate("误差交叉", xy=(k[idx], one[idx]), xytext=(k[idx] + 1.0, 0.16),
                fontsize=8.0, color=MUTED,
                arrowprops=dict(arrowstyle="->", color=FAINT, lw=0.9))
    fig.text(0.99, 0.01, "曲线为示意，不对应具体实验", ha="right", va="bottom",
             fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "08", "fig08-05")


def fig03():
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    k = np.arange(0, 13)
    err = 0.06 + 0.055 * k ** 1.35
    disp = 0.05 + 0.075 * k ** 1.2
    disp = np.where(k <= 7, disp, disp[7] * np.exp(-0.35 * (k - 7)))
    ax.plot(k, err, color=ACCENT, lw=1.8, label="实际误差")
    ax.plot(k, disp, color=BLUE, lw=1.8, ls="--", label="模型间分歧")
    ax.axvspan(7, 12.4, color=PINK, alpha=0.06, lw=0)
    ax.set_xlabel("推演步长 k")
    ax.set_ylabel("相对大小")
    ax.set_ylim(0, 1.2)
    clean(ax, grid=True)
    ax.legend(loc="upper left", fontsize=8.4)
    ax.annotate("分歧下降 误差仍在涨", xy=(10.5, 0.55), xytext=(3.0, 0.95),
                fontsize=8.0, color=PINK,
                arrowprops=dict(arrowstyle="->", color=PINK, lw=0.9))
    fig.text(0.99, 0.01, "曲线为示意", ha="right", va="bottom", fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "08", "fig08-06")


# ---------- 以下为第二轮扩写新增 ----------

def fig_kl():
    """图 8-2 逐维 KL 的三种形状（示意）。"""
    rng = np.random.default_rng(4)
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.6), sharey=True)
    specs = [
        ("塌缩", np.concatenate([rng.gamma(0.35, 0.16, 26), rng.gamma(0.3, 0.05, 6)]), ACCENT),
        ("健康", rng.gamma(2.6, 1.0, 32), GREEN),
        ("过度活跃", np.concatenate([rng.gamma(4.0, 2.2, 30), rng.gamma(2.0, 6.0, 2)]), BLUE),
    ]
    for ax, (ttl, data, col) in zip(axes, specs):
        ax.hist(data, bins=np.linspace(0, 16, 27), color=col, alpha=0.75, edgecolor="white", lw=0.6)
        ax.set_title(ttl, fontsize=9, color=INK, pad=5)
        ax.set_xlim(0, 16)
        ax.set_yticks([])
        clean(ax, grid=False)
    axes[0].set_ylabel("维度个数", fontsize=9, labelpad=2)
    for ax in axes:
        ax.set_xlabel("单维 KL（nat）", fontsize=8.6)
    fig.text(0.99, 0.01, "分布形状为示意，横轴区间相同", ha="right", va="bottom",
             fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "08", "fig08-02")


def fig_lambda():
    """图 8-3 多步预测的几何衰减权重（实算）。"""
    k = np.arange(1, 41)
    fig, ax = plt.subplots(figsize=(6.6, 3.0))
    for lam, col in ((0.8, ACCENT), (0.9, GREEN), (0.99, BLUE)):
        w = lam ** (k - 1)
        ax.semilogy(k, w, color=col, lw=1.7, label=r"$\lambda=%.2f$" % lam)
        h = 1.0 / (1.0 - lam)
        if h <= 40:
            ax.axvline(h, color=col, lw=0.8, ls=":", alpha=0.7)
    ax.set_xlabel("预测步长 $k$", fontsize=9.2)
    ax.set_ylabel("权重（对数）", fontsize=9.2)
    ax.set_xlim(1, 40)
    ax.set_ylim(1e-3, 1.3)
    ax.legend(loc="upper right", fontsize=8.2)
    label(ax, 21.0, 0.0024, "虚线为有效视界", fs=7.6, color=MUTED, ha="left")
    clean(ax, grid=True)
    fig.text(0.99, 0.02, "按式 (8.5) 实算，未归一化", ha="right", va="bottom",
             fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "08", "fig08-03")


def fig_bptt():
    """图 8-4 两条回传路径：全链与停止梯度。"""
    fig, ax = canvas(7.0, 2.45)
    xs = [0.20, 0.385, 0.57, 0.755, 0.925]
    yt, yb = 0.72, 0.34
    h = 0.14
    for x in xs:
        box(ax, x - 0.055, yt - h / 2, 0.11, h, "$\hat{\mathbf{z}}$", fc="white", ec=ACCENT, fs=8.0)
        box(ax, x - 0.055, yb - h / 2, 0.11, h, "$\hat{\mathbf{z}}$", fc="white", ec=GREEN, fs=8.0)
    for i in range(len(xs) - 1):
        arrow(ax, (xs[i] + 0.058, yt), (xs[i + 1] - 0.058, yt), color=ACCENT, lw=1.0)
        arrow(ax, (xs[i] + 0.058, yb), (xs[i + 1] - 0.058, yb), color=GREEN, lw=1.0)
        arrow(ax, (xs[i + 1] - 0.058, yt - 0.105), (xs[i] + 0.058, yt - 0.105),
              color=BLUE, lw=0.9, ls="--", style="-|>", ms=7)
        if i < len(xs) - 2:
            arrow(ax, (xs[i + 1] - 0.058, yb - 0.105), (xs[i] + 0.058, yb - 0.105),
                  color=PURPLE, lw=0.9, ls="--", style="-|>", ms=7)
    cx = (xs[3] + xs[4]) / 2
    ax.plot([cx, cx], [yb - 0.075, yb - 0.135], color=PINK, lw=1.4, zorder=6)
    label(ax, cx - 0.035, yb - 0.185, "梯度在此截断", fs=7.6, color=PINK, ha="right")
    label(ax, 0.02, yt, "全链回传", fs=8.2, color=ACCENT, ha="left")
    label(ax, 0.02, yb, "分段停梯度", fs=8.2, color=GREEN, ha="left")
    label(ax, 0.55, 0.95, "实线为前向，虚线为梯度", fs=8.0, color=INK)
    label(ax, 0.26, yt - 0.185, "梯度一直传回第一步", fs=7.6, color=BLUE)
    save(fig, "08", "fig08-04")


fig01()
fig_kl()
fig_lambda()
fig_bptt()
fig02()
fig03()
