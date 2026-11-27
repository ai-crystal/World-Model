# -*- coding: utf-8 -*-
"""第 10 章插图：两种模型利用、误差的增长形态、集成分歧。"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *


def fig01():
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.8))
    rng = np.random.default_rng(5)

    for k, ax in enumerate(axs):
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
        for sp in ("left", "bottom"):
            ax.spines[sp].set_color("#9CA3AF")
        ax.set_title(["向高估区域聚集", "绕开不确定区域"][k], fontsize=9.4, color=INK, pad=6)

    # 左：真实数据区域 + 高估区
    ax = axs[0]
    ax.add_patch(Ellipse((3.4, 5.0), 5.0, 4.4, facecolor="#EFF4FF", edgecolor=BLUE,
                         lw=1.0, ls=(0, (4, 3)), alpha=0.7))
    label(ax, 3.4, 7.6, "数据覆盖", fs=7.4, color=BLUE)
    ax.add_patch(Ellipse((7.6, 6.6), 2.6, 2.2, facecolor="#FDF2F8", edgecolor=PINK, lw=1.0))
    label(ax, 7.6, 6.6, "高估", fs=7.6, color=PINK)
    pts = rng.normal((3.4, 5.0), (1.1, 0.9), (26, 2))
    ax.scatter(pts[:, 0], pts[:, 1], s=12, color=BLUE, alpha=0.55, linewidths=0, zorder=3)
    ax.scatter([7.1, 8.0, 7.7], [6.4, 6.9, 6.2], s=26, color=PINK, zorder=4,
               edgecolor="white", lw=0.6)
    ax.annotate("", xy=(6.9, 6.4), xytext=(4.9, 5.4),
                arrowprops=dict(arrowstyle="-|>", color=PINK, lw=1.2))
    label(ax, 5.4, 4.4, "策略被拉过去", fs=7.4, color=PINK)

    # 右：不确定带
    ax = axs[1]
    ax.add_patch(Ellipse((2.6, 3.2), 3.4, 3.0, facecolor="#EFF4FF", edgecolor=BLUE,
                         lw=1.0, ls=(0, (4, 3)), alpha=0.7))
    label(ax, 2.6, 5.1, "起点", fs=7.4, color=BLUE)
    ax.add_patch(Ellipse((5.2, 6.4), 2.6, 5.6, facecolor="#F5F3FF", edgecolor=PURPLE,
                         lw=1.0, ls=(0, (2, 2)), alpha=0.6))
    label(ax, 6.6, 8.6, "不确定", fs=7.4, color=PURPLE)
    ax.add_patch(Ellipse((8.4, 8.4), 1.5, 1.3, facecolor="#ECFDF5", edgecolor=GREEN, lw=1.0))
    label(ax, 8.4, 8.4, "目标", fs=7.4, color=GREEN)
    ax.annotate("", xy=(8.2, 8.0), xytext=(4.6, 4.4),
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=1.0, linestyle=(0, (3, 3))))
    label(ax, 7.2, 4.7, "本该穿过", fs=7.2, color=FAINT)
    pts = np.array([[4.4, 2.0], [5.0, 2.6], [6.4, 3.0]])
    ax.plot([3.6, 4.4, 5.0, 6.4], [3.0, 2.0, 2.6, 3.0], color=ACCENT, lw=1.4, zorder=4)
    ax.scatter(pts[:, 0], pts[:, 1], s=18, color=ACCENT, zorder=5)
    label(ax, 5.0, 1.4, "实际绕开", fs=7.4, color=ACCENT)

    fig.subplots_adjust(wspace=0.10, top=0.84, bottom=0.06)
    save(fig, "10", "fig10-01")


def fig02():
    fig, ax = plt.subplots(figsize=(6.4, 2.8))
    clean(ax, grid=True, spines=("left", "bottom"))
    h = np.arange(0, 21)
    linear = 0.13 * h
    accel = 0.06 * h + 0.018 * h ** 2
    plateau = 0.10 * h.copy()
    plateau[9:] = 0.90 + 0.035 * (h[9:] - 9)
    ax.plot(h, linear, color=FAINT, lw=1.2, ls=(0, (4, 3)), label="线性上界")
    ax.plot(h, accel, color=ACCENT, lw=1.6, label="加速增长")
    ax.plot(h, plateau, color=BLUE, lw=1.4, label="带平台期")
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 6.2)
    ax.set_xlabel("推演步长 $H$", fontsize=8.6, color=MUTED)
    ax.set_ylabel("与真实轨迹的偏离（示意）", fontsize=8.6, color=MUTED)
    ax.legend(loc="upper left", fontsize=8.2)
    ax.text(0.98, 0.06, "三种形态对应不同质量的模型", transform=ax.transAxes,
            fontsize=7.6, color=FAINT, ha="right")
    save(fig, "10", "fig10-02")


def fig03():
    fig, ax = plt.subplots(figsize=(6.2, 2.8))
    clean(ax, grid=False, spines=("left", "bottom"))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("状态空间中的位置　→", fontsize=8.6, color=MUTED)
    ax.set_ylabel("集成分歧　→", fontsize=8.6, color=MUTED)

    x = np.linspace(0.2, 9.8, 300)
    y = 0.9 + 3.6 * (1 - np.exp(-((x - 5.2) / 1.5) ** 2)) ** -1 if False else \
        0.9 + 3.2 / (1 + np.exp(-(np.abs(x - 5.2) - 1.6) * 2.2))
    ax.plot(x, y, color=PURPLE, lw=1.8)
    ax.fill_between(x, 0, y, color=PURPLE, alpha=0.10)
    ax.axvspan(3.6, 6.8, color=BLUE, alpha=0.07)
    label(ax, 5.2, 0.30, "数据密集处　分歧小", fs=7.6, color=BLUE)
    label(ax, 1.6, 3.4, "离开分布", fs=7.6, color=MUTED)
    label(ax, 8.9, 3.4, "离开分布", fs=7.6, color=MUTED)
    ax.plot([5.2, 5.2], [0, 0.9], color=FAINT, lw=0.9, ls=(0, (2, 2)))
    save(fig, "10", "fig10-03")


def fig04():
    fig, ax = plt.subplots(figsize=(6.4, 2.9))
    clean(ax, grid=True, spines=("left", "bottom"))

    H = np.linspace(0.2, 50, 400)
    lin = H
    sq = np.sqrt(H)
    ex = (1.05 ** H - 1) / 0.05

    ax.plot(H, lin, color=BLUE, lw=1.7)
    ax.plot(H, sq, color=GREEN, lw=1.7)
    ax.plot(H, ex, color=ACCENT, lw=1.7)
    ax.set_yscale("log")
    ax.set_xlabel("推演步数 $H$", fontsize=8.6, color=MUTED)
    ax.set_ylabel("误差放大倍数（对数轴）", fontsize=8.6, color=MUTED)
    ax.set_xlim(0, 50)
    ax.set_ylim(0.8, 900)
    ax.legend([Line2D([], [], color=ACCENT, lw=1.7), Line2D([], [], color=BLUE, lw=1.7),
               Line2D([], [], color=GREEN, lw=1.7)],
              ["指数放大 $L=1.05$", "线性上界", "平方根上界"],
              loc="upper left", fontsize=8.0)

    ax.text(38.5, 22.0, "线性", fontsize=7.6, color=BLUE, ha="right")
    ax.text(46.0, 9.4, "平方根", fontsize=7.6, color=GREEN, ha="right")
    ax.text(47.5, 400.0, "五十步约 209 倍", fontsize=7.6, color=ACCENT, ha="right")
    save(fig, "10", "fig10-04")


def fig05():
    fig, ax = plt.subplots(figsize=(6.0, 3.2))
    clean(ax, grid=False, spines=("left", "bottom"))

    xs = np.linspace(-3, 3, 240)
    ys = np.linspace(-2, 2, 200)
    X, Y = np.meshgrid(xs, ys)
    base = -0.45 * ((X + 1.0) ** 2 / 5.0 + (Y - 0.5) ** 2 / 2.0)
    spike = 1.6 * np.exp(-(((X - 1.2) ** 2) / 0.14 + ((Y + 0.75) ** 2) / 0.12))
    V = base + spike
    lv = np.linspace(V.min(), V.max(), 16)
    ax.contourf(X, Y, V, levels=lv, cmap="YlOrBr", alpha=0.85)
    ax.contour(X, Y, V, levels=lv, colors="white", linewidths=0.5, alpha=0.55)

    rng = np.random.default_rng(5)
    px = 1.2 + rng.normal(0, 0.11, 200)
    py = -0.75 + rng.normal(0, 0.09, 200)
    ax.scatter(px, py, s=6, color=PURPLE, alpha=0.55, linewidths=0, zorder=5)

    ax.annotate("模型价值面的尖峰", xy=(0.95, -0.95), xytext=(-1.9, -1.55),
                fontsize=7.8, color=INK,
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=0.9,
                                shrinkA=3, shrinkB=5))
    ax.annotate("策略密度堆在这里", xy=(1.45, -0.55), xytext=(1.55, 0.95),
                fontsize=7.8, color=PURPLE,
                arrowprops=dict(arrowstyle="-|>", color=PURPLE, lw=0.9,
                                shrinkA=3, shrinkB=5))
    ax.text(-2.9, 1.75, "颜色越深表示模型估值越高", fontsize=7.2, color=INK)
    ax.set_xlim(-3, 3)
    ax.set_ylim(-2, 2)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("状态空间中的位置　→", fontsize=8.4, color=MUTED)
    ax.set_ylabel("模型价值", fontsize=8.4, color=MUTED)
    save(fig, "10", "fig10-05")


def fig06():
    fig, ax = canvas(7.6, 3.0)

    labels = ["离线数据集", "世界模型", "潜空间推演", "策略"]
    xs = [0.030, 0.230, 0.430, 0.630]
    for x, t in zip(xs, labels):
        box(ax, x, 0.560, 0.150, 0.150, t, fc="white", ec=INK, fs=8.2)
    for i in range(3):
        arrow(ax, (xs[i] + 0.153, 0.635), (xs[i + 1] - 0.004, 0.635), color=MUTED, lw=1.2)

    box(ax, 0.630, 0.200, 0.150, 0.130, "回报评估", fc="#F5F3FF", ec=PURPLE, fs=7.8)
    arrow(ax, (0.675, 0.557), (0.675, 0.333), color=PURPLE, lw=1.1)
    label(ax, 0.662, 0.445, "动作", fs=7.2, color=PURPLE, ha="right")
    arrow(ax, (0.745, 0.333), (0.745, 0.557), color=PURPLE, lw=1.1, ls=(0, (4, 2)))
    label(ax, 0.758, 0.445, "梯度", fs=7.2, color=PURPLE, ha="left")
    label(ax, 0.600, 0.275, "只在模型里算", fs=7.4, color=PURPLE, ha="right")
    label(ax, 0.600, 0.225, "不回真实环境", fs=7.4, color=PURPLE, ha="right")

    box(ax, 0.845, 0.560, 0.130, 0.150, "真实环境", fc="white", ec=FAINT, fs=7.8, ls=(0, (3, 3)))
    ax.plot([0.800, 0.830], [0.680, 0.590], color=PINK, lw=1.8, zorder=6)
    ax.plot([0.800, 0.830], [0.590, 0.680], color=PINK, lw=1.8, zorder=6)

    label(ax, 0.470, 0.900, "整条链上没有一次真实交互", fs=8.6, color=MUTED)
    label(ax, 0.910, 0.470, "训练时不连", fs=7.4, color=PINK)
    label(ax, 0.105, 0.470, "固定不变", fs=7.4, color=FAINT)
    frame_note(ax, "示意　离线路线与在线路线的差别在右侧", y=0.02)
    save(fig, "10", "fig10-06")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
    fig06()
