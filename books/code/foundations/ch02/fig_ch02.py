# -*- coding: utf-8 -*-
"""第 2 章插图：损失与假设的对应、异方差拟合、可靠性图。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.0, 4.0)
    heads = [(0.045, "噪声或标签的分布"), (0.345, "负对数似然"), (0.755, "代码里的名字")]
    for x, t in heads:
        label(ax, x, 0.955, t, fs=8.6, color=MUTED, ha="left")
    ax.plot([0.03, 0.97], [0.925, 0.925], color=GRID, lw=0.9)

    rows = [
        ("高斯\n零均值 同方差", "同方差", r"$\frac{1}{2\sigma^2}(y-f)^2$", "均方误差"),
        ("拉普拉斯\n重尾 有离群点", r"重尾", r"$\frac{1}{b}\,|y-f|$", "绝对值误差"),
        ("类别分布\nK 选一", "离散", r"$-\log p_{c}$", "交叉熵"),
        ("伯努利\n0 与 1 标签", "二值", r"$-[y\log p + (1-y)\log(1-p)]$", "二元交叉熵"),
    ]
    ys = [0.755, 0.555, 0.355, 0.155]
    for (a, b, c, d), y in zip(rows, ys):
        box(ax, 0.03, y - 0.075, 0.20, 0.15, a, fc=SOFT[0], ec=ACCENT, fs=8.0)
        box(ax, 0.285, y - 0.075, 0.38, 0.15, c, fc="white", ec=MUTED, fs=9.6)
        box(ax, 0.735, y - 0.075, 0.235, 0.15, d, fc=SOFT[1], ec=BLUE, fs=8.6)
        arrow(ax, (0.232, y), (0.282, y), color=FAINT, lw=1.0)
        arrow(ax, (0.667, y), (0.732, y), color=FAINT, lw=1.0)
    frame_note(ax, "负对数似然取平均后即训练损失", 0.975, 0.015)
    save(fig, "02", "fig02-01")


def fig02():
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.0), sharey=True)
    rng = np.random.default_rng(11)
    x = np.linspace(0, 1, 80)
    sd = 0.015 + 0.105 * x
    mean = 0.30 + 0.48 * x
    y = mean + rng.normal(0, 1, x.size) * sd
    coef = np.polyfit(x, y, 1)
    fit = np.polyval(coef, x)
    for ax, ttl, band in zip(axes, ("方差假设为常数", "方差随输入增大"),
                             (np.full_like(x, 0.055), sd)):
        ax.fill_between(x, fit - band, fit + band, color=BLUE, alpha=0.13, lw=0)
        ax.scatter(x, y, s=10, color=SLATE, alpha=0.55, linewidths=0)
        ax.plot(x, fit, color=ACCENT, lw=1.6, label="预测均值")
        ax.plot([], [], color=BLUE, lw=5, alpha=0.25, label=r"$\pm 1\sigma$")
        ax.set_title(ttl, fontsize=9.4, color=INK, pad=6)
        ax.set_xlabel("输入 x")
        ax.tick_params(length=2.5)
        clean(ax, grid=True)
    axes[0].set_ylabel("输出 y")
    axes[0].legend(loc="upper left", fontsize=8.0, handlelength=1.4)
    axes[0].annotate("右侧的点落在带外", xy=(0.97, 0.575), xytext=(0.58, 0.20),
                     fontsize=8.0, color=PINK,
                     arrowprops=dict(arrowstyle="->", color=PINK, lw=0.9))
    fig.text(0.99, -0.02, "数据为合成，仅示意带宽的含义", ha="right", va="top",
             fontsize=7.8, color=FAINT)
    plt.tight_layout(w_pad=1.4)
    save(fig, "02", "fig02-02")


def fig03():
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    conf = np.array([0.55, 0.65, 0.75, 0.85, 0.95])
    raw = np.array([0.52, 0.58, 0.63, 0.70, 0.78])
    tmp = np.array([0.55, 0.64, 0.73, 0.84, 0.94])
    w = 0.038
    ax.bar(conf - w, raw, width=w, color=ACCENT, alpha=0.9, label="未校准")
    ax.bar(conf + w, tmp, width=w, color=GREEN, alpha=0.85, label="温度缩放后")
    ax.plot([0.5, 1.0], [0.5, 1.0], ls="--", color=MUTED, lw=1.0, label="完美校准")
    for c, r in zip(conf, raw):
        ax.annotate("", xy=(c - w, r), xytext=(c - w, c),
                    arrowprops=dict(arrowstyle="<|-|>", color=PINK, lw=0.8,
                                    shrinkA=2, shrinkB=2, mutation_scale=5))
    ax.set_xlim(0.48, 1.02)
    ax.set_ylim(0.0, 1.06)
    ax.set_xlabel("模型自报置信度")
    ax.set_ylabel("实际正确率")
    clean(ax, grid=True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.28), ncol=3, fontsize=8.4,
              handlelength=1.4, columnspacing=1.6)
    frame_note(ax, "数值为示意", 1.0, 1.015)
    plt.tight_layout()
    save(fig, "02", "fig02-03")


fig01()
fig02()
fig03()
