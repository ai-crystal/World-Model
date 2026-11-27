# -*- coding: utf-8 -*-
"""第 7 章插图：一致性损失、模拟次数与样本效率、价值前缀。"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *


def fig01():
    fig, ax = canvas(7.2, 3.0)

    # 上排
    box(ax, 0.015, 0.630, 0.100, 0.130, "观测\n$\mathbf{o}_t$", fc="white", ec=NAVY, fs=7.6)
    box(ax, 0.140, 0.630, 0.100, 0.130, "编码器\n" + r"$h_\theta$", fc="white", ec=BLUE, fs=7.4)
    ax.add_patch(Ellipse((0.310, 0.695), 0.085, 0.120, facecolor="#EFF4FF",
                         edgecolor=BLUE, lw=1.1, zorder=3))
    label(ax, 0.310, 0.695, r"$\mathbf{s}^t$", fs=8.6, color=BLUE)
    box(ax, 0.385, 0.630, 0.100, 0.130, "动态\n" + r"$g_\theta$", fc="white", ec=PURPLE, fs=7.4)
    ax.add_patch(Ellipse((0.560, 0.695), 0.100, 0.120, facecolor="#F5F3FF",
                         edgecolor=PURPLE, lw=1.1, zorder=3))
    label(ax, 0.560, 0.695, r"$\hat{\mathbf{s}}^{t+1}$", fs=8.2, color=PURPLE)
    box(ax, 0.645, 0.635, 0.085, 0.120, "投影\n" + r"$u_\phi$", fc="#FCFCFD", ec=MUTED, fs=7.2)

    # 下排
    box(ax, 0.015, 0.190, 0.100, 0.130, "下一帧\n$\mathbf{o}_{t+1}$", fc="white", ec=NAVY, fs=7.2)
    box(ax, 0.140, 0.190, 0.100, 0.130, "编码器\n" + r"$h_\theta$", fc="white", ec=BLUE, fs=7.4)
    ax.add_patch(Ellipse((0.310, 0.255), 0.085, 0.120, facecolor="#EFF4FF",
                         edgecolor=BLUE, lw=1.1, zorder=3))
    label(ax, 0.310, 0.255, r"$\mathbf{s}^{t+1}$", fs=8.2, color=BLUE)
    box(ax, 0.645, 0.195, 0.085, 0.120, "投影\n" + r"$u_\phi$", fc="#FCFCFD", ec=MUTED, fs=7.2)

    ax.add_patch(Ellipse((0.860, 0.455), 0.110, 0.150, facecolor="#FFFBEB",
                         edgecolor=ACCENT, lw=1.1, zorder=3))
    label(ax, 0.860, 0.455, "余弦\n相似度", fs=7.2, color=ACCENT)

    arrow(ax, (0.117, 0.695), (0.137, 0.695), color=NAVY, lw=1.0)
    arrow(ax, (0.242, 0.695), (0.265, 0.695), color=BLUE, lw=1.0)
    arrow(ax, (0.354, 0.695), (0.382, 0.695), color=BLUE, lw=1.0)
    arrow(ax, (0.487, 0.695), (0.508, 0.695), color=PURPLE, lw=1.0)
    arrow(ax, (0.612, 0.695), (0.642, 0.695), color=PURPLE, lw=1.0)
    arrow(ax, (0.117, 0.255), (0.137, 0.255), color=NAVY, lw=1.0)
    arrow(ax, (0.242, 0.255), (0.265, 0.255), color=BLUE, lw=1.0)
    arrow(ax, (0.354, 0.255), (0.642, 0.243), color=BLUE, lw=1.0)

    arrow(ax, (0.732, 0.715), (0.808, 0.510), color=MUTED, lw=1.0)
    arrow(ax, (0.732, 0.235), (0.808, 0.400), color=MUTED, lw=1.0)

    label(ax, 0.310, 0.160, "不传梯度", fs=7.4, color=FAINT)
    label(ax, 0.500, 0.900, "两个向量方向对齐即可　不要求像素一致", fs=8.4, color=MUTED)
    label(ax, 0.500, 0.085, "损失只回传到上排　下排作为固定目标", fs=7.8, color=MUTED)
    frame_note(ax, "一致性损失", y=0.02)
    save(fig, "07", "fig07-01")


def fig02():
    fig, ax = plt.subplots(figsize=(6.4, 2.8))
    clean(ax, grid=True, spines=("left", "bottom"))
    n = np.linspace(6, 200, 400)
    y = 0.62 * (1 - np.exp(-(n - 6) / 26)) - 0.0016 * np.maximum(n - 90, 0) ** 1.25
    ax.plot(n, y, color=PURPLE, lw=1.8)
    ax.set_xlabel("每次决策的模拟次数", fontsize=8.8, color=MUTED)
    ax.set_ylabel("样本效率（示意）", fontsize=8.8, color=MUTED)
    ax.set_xlim(0, 205)
    ax.set_ylim(0, 0.72)
    ax.set_yticks([])
    ax.set_xticks([0, 50, 100, 150, 200])
    imax = int(np.argmax(y))
    ax.plot([n[imax], n[imax]], [0, y[imax]], color=ACCENT, lw=0.9, ls=(0, (3, 3)))
    ax.scatter([n[imax]], [y[imax]], s=40, color=ACCENT, zorder=5, edgecolor="white", lw=0.8)
    ax.text(n[imax] + 8, y[imax] + 0.045, "平衡点", fontsize=8.0, color=ACCENT)
    ax.text(6, 0.62, "次数太少\n搜索只是重复先验", fontsize=7.6, color=MUTED, ha="left")
    ax.text(202, 0.62, "次数过多\n模型误差被放大", fontsize=7.6, color=MUTED, ha="right")
    save(fig, "07", "fig07-02")


def fig03():
    fig, ax = canvas(7.0, 3.0)

    xs = [0.045, 0.225, 0.405, 0.585, 0.765]
    ys = 0.760
    for i, x in enumerate(xs):
        ax.scatter([x], [ys], s=140, facecolor="white", edgecolor=INK, lw=1.0, zorder=4)
        label(ax, x, ys, r"$\mathbf{s}^{%d}$" % i, fs=7.6)
        if i:
            arrow(ax, (xs[i - 1] + 0.018, ys), (x - 0.018, ys), color=MUTED, lw=1.0, ms=7)
            label(ax, (xs[i - 1] + x) / 2, ys + 0.080, r"$r_{%d}$" % (i - 1), fs=7.8, color=ACCENT)

    bracket(ax, 0.045, 0.405, 0.590, "从 $\mathbf{s}^0$ 起的 $k$ 步奖励和", color=ACCENT, fs=7.6, dy=0.055)
    bracket(ax, 0.225, 0.585, 0.480, "从 $\mathbf{s}^1$ 起", color=ACCENT, fs=7.6, dy=0.055)
    bracket(ax, 0.405, 0.765, 0.370, "从 $\mathbf{s}^2$ 起", color=ACCENT, fs=7.6, dy=0.055)

    box(ax, 0.150, 0.100, 0.500, 0.110, "每个位置都多一个前缀预测头", fc="#FFFBEB",
        ec=ACCENT, fs=8.2)
    label(ax, 0.500, 0.045, "监督来自真实奖励　不需要搜索　也不需要自举", fs=7.8, color=MUTED)

    label(ax, 0.500, 0.930, "同一条展开轨迹上的多个奖励窗口", fs=8.6, color=MUTED)
    frame_note(ax, "示意　$k$ 通常取三到五", y=0.02)
    save(fig, "07", "fig07-03")


def fig04():
    fig, ax = plt.subplots(figsize=(6.6, 2.9))
    clean(ax, grid=True, spines=("left", "bottom"))

    vals = [0.42, 0.88, 1.15, 0.60, 1.32, 0.95, 0.35, 1.05,
            0.74, 0.52, 7.60, 1.20, 0.68, 0.91]
    xs = np.arange(len(vals))
    for x, v in zip(xs, vals):
        c = PINK if v > 4 else BLUE
        ax.bar(x, v, width=0.62, color=c, alpha=0.30 if v > 4 else 0.22,
               edgecolor=c, lw=0.9, zorder=3)

    mean = np.mean(vals)
    med = np.median(vals)
    ax.axhline(mean, color=ACCENT, lw=1.4, ls=(0, (5, 3)), zorder=4)
    ax.axhline(med, color=GREEN, lw=1.4, zorder=4)
    ax.legend([Line2D([], [], color=ACCENT, lw=1.4, ls=(0, (5, 3))),
               Line2D([], [], color=GREEN, lw=1.4)],
              ["算术平均 %.2f" % mean, "中位数 %.2f" % med],
              loc="upper right", fontsize=8.0, handlelength=2.2,
              bbox_to_anchor=(1.0, 1.02))

    ax.annotate("人类分数很低的游戏\n比值被放大", xy=(10, 7.4), xytext=(7.2, 5.6),
                fontsize=7.6, color=PINK,
                arrowprops=dict(arrowstyle="-|>", color=PINK, lw=0.9,
                                shrinkA=2, shrinkB=6))
    ax.set_xticks(xs)
    ax.set_xticklabels(["游戏 %d" % (i + 1) for i in xs], fontsize=6.6, rotation=0)
    ax.set_ylabel("人类归一化分数", fontsize=8.8, color=MUTED)
    ax.set_ylim(0, 8.6)
    ax.set_xlim(-0.8, 13.8)
    ax.set_yticks([0, 1, 2, 4, 6, 8])
    ax.tick_params(axis="x", length=0)
    save(fig, "07", "fig07-04")


def fig05():
    fig, ax = plt.subplots(figsize=(6.4, 2.9))
    clean(ax, grid=True, spines=("left", "bottom"))

    items = [("模拟次数", 9.5), ("状态归一化", 7.8), ("数据增强方式", 6.4),
             ("学习率与批次", 5.2), ("评估用 EMA", 3.6), ("树的重用", 3.0)]
    ys = np.arange(len(items))[::-1]
    for y, (name, v) in zip(ys, items):
        ax.barh(y, v, height=0.56, color=PURPLE, alpha=0.20, edgecolor=PURPLE, lw=0.9, zorder=3)

    ax.set_yticks(ys)
    ax.set_yticklabels([it[0] for it in items], fontsize=8.2)
    ax.set_xlabel("相对影响幅度（示意）", fontsize=8.8, color=MUTED)
    ax.set_xlim(0, 11.6)
    ax.set_xticks([])
    ax.tick_params(axis="y", length=0)
    ax.text(11.4, -1.0, "叠在一起足以解释两份复现的数字差异", fontsize=7.6,
            color=MUTED, ha="right")
    ax.set_ylim(-1.35, len(items) - 0.4)
    save(fig, "07", "fig07-05")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
