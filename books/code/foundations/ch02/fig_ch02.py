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


def fig04():
    """2.8 节：最小二乘的正交投影几何。"""
    fig, ax = plt.subplots(figsize=(5.4, 4.1))
    ax.set_xlim(-0.4, 3.6)
    ax.set_ylim(-0.4, 3.4)
    # 模型平面（斜的平行四边形）
    poly = Polygon([[0.2, 0.15], [3.2, 0.75], [3.45, 2.55], [0.45, 1.95]],
                   closed=True, facecolor="#EFF6FF", edgecolor=BLUE, lw=1.1, zorder=1)
    ax.add_patch(poly)
    ax.text(0.95, 1.02, r"列空间 $\mathrm{col}(\mathbf{X})$", fontsize=9.2, color=BLUE,
            ha="center", va="center", rotation=10)
    # 观测 y 与投影
    y = np.array([1.75, 2.55])
    ph = np.array([1.72, 1.48])
    ax.scatter(*y, s=34, color=ACCENT, zorder=6)
    ax.scatter(*ph, s=34, color="#7C3F06", zorder=6)
    ax.annotate("", xy=(y[0] + 0.04, y[1] + 0.06), xytext=(y[0] + 0.04, y[1] + 0.06))
    ax.plot([ph[0], y[0]], [ph[1], y[1]], color=INK, lw=1.3, ls="-", zorder=5)
    ax.plot([ph[0], ph[0] + 0.30], [ph[1], ph[1] - 0.14], color=GREEN, lw=1.0,
            ls="--", zorder=5)
    ax.plot([ph[0], ph[0] - 0.34], [ph[1], ph[1] - 0.16], color=GREEN, lw=1.0,
            ls="--", zorder=5)
    ax.text(y[0] + 0.09, y[1] + 0.05, r"$\mathbf{y}$", fontsize=11, color=ACCENT,
            ha="left", va="bottom")
    ax.text(ph[0] - 0.10, ph[1] - 0.10, r"$\hat{\mathbf{y}}=\mathbf{X}\hat{\theta}$",
            fontsize=10, color="#7C3F06", ha="right", va="top")
    ax.text(1.60, 2.34, "残差与平面垂直", fontsize=8.4, color=INK, ha="right", va="center")
    ax.text(0.55, 2.95, "投影把残差压到与模型空间正交", fontsize=8.8, color=MUTED,
            ha="left", va="center")
    ax.set_xlabel(r"样本 1", fontsize=9)
    ax.set_ylabel(r"样本 2", fontsize=9)
    ax.set_xticks([])
    ax.set_yticks([])
    clean(ax, spines=("left", "bottom"))
    frame_note(ax, "三维以上同理，只是画不出来", 1.0, -0.13)
    plt.tight_layout()
    save(fig, "02", "fig02-04")


def fig05():
    """2.9 节：交叉熵与 KL 随模型置信度的变化。"""
    p1 = 0.9
    q = np.linspace(0.02, 0.995, 400)
    ce = -(p1 * np.log2(q) + (1 - p1) * np.log2(1 - q))
    H = -(p1 * np.log2(p1) + (1 - p1) * np.log2(1 - p1))
    kl = ce - H
    fig, ax = plt.subplots(figsize=(5.9, 3.5))
    ax.plot(q, ce, color=ACCENT, lw=1.7, label="交叉熵")
    ax.plot(q, kl, color=BLUE, lw=1.7, label="KL 散度")
    ax.axhline(H, color=GREEN, lw=1.0, ls="--")
    ax.text(0.06, H + 0.10, r"$H(p)=0.469$ 比特", fontsize=8.6, color=GREEN,
            ha="left", va="bottom")
    ax.axvline(p1, color=MUTED, lw=0.9, ls=":")
    ax.scatter([p1], [0.0], s=26, color=BLUE, zorder=6)
    ax.annotate("最优点在\n$q_1=p_1$", xy=(p1, 0.012), xytext=(0.845, 0.26), fontsize=8.4,
                color=MUTED, ha="right", va="center",
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.8,
                                shrinkA=2, shrinkB=4, mutation_scale=7))
    ax.text(0.955, 1.28, "过度自信侧\n上升更陡", fontsize=8.2, color=ACCENT,
            ha="right", va="bottom")
    ax.set_xlim(0, 1.0)
    ax.set_ylim(-0.02, 1.55)
    ax.set_xlabel(r"模型给正确类别的概率 $q_1$")
    ax.set_ylabel("比特")
    clean(ax, grid=True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.28), ncol=2, fontsize=8.8,
              handlelength=1.6, columnspacing=2.0)
    plt.tight_layout()
    save(fig, "02", "fig02-05")


def fig06():
    """2.10 节：温度缩放前后的可靠性图，以及 NLL 随温度的变化。"""
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.2))
    ax = axes[0]
    conf = np.array([0.55, 0.65, 0.75, 0.85, 0.95])
    raw = np.array([0.52, 0.58, 0.64, 0.70, 0.76])
    sca = np.array([0.54, 0.63, 0.72, 0.80, 0.88])
    dx = 0.022
    ax.plot([0.5, 1.0], [0.5, 1.0], ls="--", color=MUTED, lw=1.0, label="完美校准")
    ax.plot(conf, raw, marker="o", ms=4.2, lw=1.3, color=PINK, label="温度缩放前")
    ax.plot(conf, sca, marker="s", ms=3.8, lw=1.3, color=GREEN, label="温度缩放后")
    ax.fill_between(conf, sca, raw, color=PINK, alpha=0.10)
    ax.set_xlim(0.5, 1.0)
    ax.set_ylim(0.45, 1.0)
    ax.set_xlabel("模型自报置信度", fontsize=9)
    ax.set_ylabel("实际正确率", fontsize=9)
    ax.text(0.58, 0.90, "间距就是\n校准误差", fontsize=8.0, color=PINK, ha="left",
            va="top")
    clean(ax, grid=True)

    ax = axes[1]
    T = np.linspace(0.6, 3.4, 200)
    nll = 0.62 + 0.11 * (T - 1.75) ** 2 + 0.012 * (T - 1.75) ** 3
    ax.plot(T, nll, color=BLUE, lw=1.6)
    Tstar = 1.75
    ax.scatter([Tstar], [0.62], s=26, color=ACCENT, zorder=6)
    ax.annotate(r"$T^\star=1.75$", xy=(Tstar, 0.63), xytext=(2.05, 0.78), fontsize=8.6,
                color=ACCENT,
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.8, shrinkA=2,
                                shrinkB=3, mutation_scale=7))
    ax.set_xlabel(r"温度 $T$", fontsize=9)
    ax.set_ylabel("验证集负对数似然", fontsize=9)
    ax.text(0.97, 0.95, "曲线为示意", transform=ax.transAxes, fontsize=7.6,
            color=FAINT, ha="right", va="top")
    clean(ax, grid=True)

    axes[0].legend(loc="upper center", bbox_to_anchor=(0.5, -0.34), ncol=3, fontsize=7.8,
                   handlelength=1.4, columnspacing=1.2)
    plt.tight_layout()
    save(fig, "02", "fig02-06")


fig01()
fig02()
fig03()
fig04()
fig05()
fig06()
