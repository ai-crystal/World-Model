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
    save(fig, "08", "fig08-02")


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
    save(fig, "08", "fig08-03")


fig01()
fig02()
fig03()
