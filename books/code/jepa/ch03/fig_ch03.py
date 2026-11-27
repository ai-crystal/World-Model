# -*- coding: utf-8 -*-
"""第 3 章插图：健康与塌缩的投影 / 诊断曲线 / 四类防塌手段的位置。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig1():
    fig, axes = new(6.8, 2.9, ncols=2)
    rng = np.random.default_rng(11)

    # 健康：五团
    ax = axes[0]
    centers = [(-2.4, 1.4), (0.4, 2.2), (2.6, 1.1), (-1.6, -1.5), (1.9, -1.8)]
    colors = [BLUE, GREEN, ACCENT, PURPLE, PINK]
    for (cx, cy), c in zip(centers, colors):
        pts = rng.normal(0, 0.42, (45, 2))
        ax.scatter(cx + pts[:, 0], cy + pts[:, 1], s=9, color=c, alpha=0.7,
                   linewidths=0, zorder=3)
    ax.set_title("健康表征", fontsize=9.6, color=NAVY, pad=8)

    # 塌缩：全部挤在原点
    ax = axes[1]
    for c in colors:
        pts = rng.normal(0, 0.075, (45, 2))
        ax.scatter(pts[:, 0], pts[:, 1], s=26, color=c, alpha=0.55, linewidths=0, zorder=3)
    ax.set_title("塌缩表征", fontsize=9.6, color=NAVY, pad=8)
    ax.annotate("五类样本全部重叠在原点", xy=(0.10, 0.06), xytext=(0.52, 0.42),
                arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=0.9))


    for ax in axes:
        ax.set_xlim(-3.4, 3.6)
        ax.set_ylim(-2.9, 3.2)
        ax.set_xticks([])
        ax.set_yticks([])
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.set_xlabel("投影维度 1", fontsize=8.6)
    axes[0].set_ylabel("投影维度 2", fontsize=8.6)

    fig.subplots_adjust(wspace=0.08)
    save(fig, "03", "fig03-01")


def fig2():
    fig, axes = new(6.9, 2.6, ncols=3)
    steps = np.linspace(0, 1200, 300)

    def rise(k, a):
        return a * (1 - np.exp(-steps / k))

    rank_h = 6 + 92 * (1 - np.exp(-steps / 260))
    rank_c = np.where(steps < 620, 6 + 26 * (1 - np.exp(-steps / 200)),
                      32 * np.exp(-(steps - 620) / 180) + 1.2)
    axes[0].plot(steps, rank_h, color=BLUE, lw=1.7, label="健康")
    axes[0].plot(steps, rank_c, color=ACCENT, lw=1.7, label="塌缩")
    axes[0].set_title("有效秩", fontsize=9.4, color=NAVY, pad=6)

    std_h = 0.30 * (1 - np.exp(-steps / 120)) + 0.02
    std_c = np.where(steps < 620, 0.30 * (1 - np.exp(-steps / 120)) + 0.02,
                     0.33 * np.exp(-(steps - 620) / 200) + 0.002)
    axes[1].plot(steps, std_h, color=BLUE, lw=1.7)
    axes[1].plot(steps, std_c, color=ACCENT, lw=1.7)
    axes[1].set_yscale("log")
    axes[1].set_ylim(0.004, 0.6)
    axes[1].set_yticks([0.01, 0.03, 0.1, 0.3])
    axes[1].set_yticklabels(["0.01", "0.03", "0.1", "0.3"])
    axes[1].set_title("每维标准差", fontsize=9.4, color=NAVY, pad=6)

    knn_h = 0.02 + 0.66 * (1 - np.exp(-steps / 320))
    knn_c = np.where(steps < 620, 0.02 + 0.30 * (1 - np.exp(-steps / 200)),
                     0.32 * np.exp(-(steps - 620) / 170) + 0.02)
    axes[2].plot(steps, knn_h, color=BLUE, lw=1.7)
    axes[2].plot(steps, knn_c, color=ACCENT, lw=1.7)
    axes[2].set_title("kNN 精度", fontsize=9.4, color=NAVY, pad=6)
    axes[2].set_ylim(0, 0.78)

    for ax in axes:
        ax.set_xlim(0, 1200)
        ax.set_xticks([0, 600, 1200])
        ax.axvline(620, color=FAINT, lw=0.9, ls=(0, (3, 3)), zorder=1)
        ax.tick_params(labelsize=8)
        clean(ax, grid=True, spines=("left", "bottom"))
        ax.set_xlabel("训练步", fontsize=8.4)
    axes[0].text(645, 6, "拐点", fontsize=8.0, color=FAINT)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=2,
               fontsize=8.4, frameon=False, bbox_to_anchor=(0.5, -0.19), handlelength=1.6)
    fig.subplots_adjust(wspace=0.42)
    save(fig, "03", "fig03-02")


def fig3():
    fig, ax = canvas(7.0, 4.0)

    # 主链
    box(ax, 0.030, 0.430, 0.095, 0.100, r"观测 $\mathbf{x}$", fc="white", ec=SLATE, fs=8.4)
    box(ax, 0.160, 0.430, 0.110, 0.100, "编码器", fc="white", ec=MUTED, fs=8.8)
    box(ax, 0.305, 0.430, 0.110, 0.100, r"嵌入 $\mathbf{s}$", fc="#EEF2FF", ec=BLUE, fs=8.6)
    box(ax, 0.450, 0.430, 0.115, 0.100, "预测器", fc="white", ec=ACCENT, fs=8.8)
    box(ax, 0.605, 0.430, 0.105, 0.100, "损失", fc="white", ec=INK, fs=8.8)

    for a, b in [((0.127, 0.480), (0.157, 0.480)), ((0.272, 0.480), (0.302, 0.480)),
                 ((0.417, 0.480), (0.447, 0.480)), ((0.567, 0.480), (0.602, 0.480))]:
        arrow(ax, a, b, color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)

    # ① 结构不对称
    box(ax, 0.400, 0.640, 0.230, 0.145, "① 结构不对称\n预测器只加在一侧", fc="#FFFCF6",
        ec=ACCENT, fs=8.4)
    curve_arrow(ax, [(0.515, 0.636), (0.515, 0.560), (0.508, 0.534)], color=ACCENT,
                lw=1.0, ms=7)

    # ② 停止梯度
    box(ax, 0.700, 0.640, 0.245, 0.145, "② 停止梯度\n目标一侧不回传", fc="#F5F3FF",
        ec=PURPLE, fs=8.4)
    curve_arrow(ax, [(0.760, 0.636), (0.760, 0.560), (0.690, 0.534)], color=PURPLE,
                lw=1.0, ms=7)

    # ③ 白化 去相关
    box(ax, 0.145, 0.100, 0.235, 0.145, "③ 白化与去相关\n方差与协方差项", fc="#EFF4FF",
        ec=BLUE, fs=8.4)
    curve_arrow(ax, [(0.300, 0.248), (0.330, 0.330), (0.348, 0.426)], color=BLUE,
                lw=1.0, ms=7)

    # ④ 分布正则
    box(ax, 0.490, 0.100, 0.235, 0.145, "④ 分布正则\n逼近各向同性", fc="#ECFDF5",
        ec=GREEN, fs=8.4)
    curve_arrow(ax, [(0.560, 0.248), (0.450, 0.330), (0.386, 0.426)], color=GREEN,
                lw=1.0, ms=7)

    label(ax, 0.500, 0.030, "上面两类改连接方式，下面两类改嵌入的统计性质", fs=8.2,
          color=MUTED)
    save(fig, "03", "fig03-03")


def fig4():
    fig, ax = new(6.6, 3.4)
    ax.set_xlim(0, 400)
    ax.set_ylim(0.5, 1.05e4)
    ax.set_yscale("log")
    clean(ax, grid=True, spines=("left", "bottom"))

    d = np.arange(1, 385)
    healthy = 900.0 * d ** -0.55
    partial = np.where(d <= 6, 900.0 * d ** -0.55, 4.0)
    collapse = np.where(d == 1, 900.0, 0.6)

    ax.plot(d, healthy, color=BLUE, lw=1.7, zorder=3, label="健康　有效秩约 120")
    ax.plot(d, partial, color=ACCENT, lw=1.7, zorder=3, label="部分塌缩　有效秩约 4")
    ax.plot(d, collapse, color=MUTED, lw=1.7, zorder=3, label="完全塌缩　有效秩约 1")

    ax.axhline(1.0, color=FAINT, lw=0.7, ls=(0, (2, 3)), zorder=1)
    ax.annotate("", xy=(150, 4.0), xytext=(150, 900.0 * 150 ** -0.55),
                arrowprops=dict(arrowstyle="<|-|>", color=ACCENT, lw=0.8))
    ax.text(160, 15, "同一序号处差一个量级", fontsize=8.2, color=ACCENT, ha="left", va="center")

    ax.set_xlabel("奇异值序号（按大小排）")
    ax.set_ylabel("奇异值（对数尺度）")
    ax.set_xticks([1, 50, 100, 200, 300, 400])
    ax.legend(loc="upper right", bbox_to_anchor=(0.995, 0.90), handlelength=1.8)
    ax.text(2, 8200, "示意，纵轴为归一化后的相对值", fontsize=7.8, color=FAINT,
            ha="left", va="top")
    save(fig, "03", "fig03-04")


def fig5():
    fig, ax = canvas(7.4, 3.9)
    W, H, n = 0.190, 0.360, 6
    y0 = 0.275
    x1, x2, x3 = 0.055, 0.370, 0.685

    # ---- VICReg：对角线下限 + 全部非对角协方差
    label(ax, x1 + W / 2, 0.885, "VICReg", fs=9.6, color=ACCENT, weight="bold")
    label(ax, x1 + W / 2, 0.820, "二阶矩：方差下限与协方差", fs=7.9, color=MUTED)
    grid(ax, x1, y0, W, H, n, n, color=GRID, lw=0.6)
    for i in range(n):
        for j in range(n):
            cx, cy = x1 + W * i / n, y0 + H * j / n
            if i == j:
                ax.add_patch(Rectangle((cx + 0.002, cy + 0.003), W / n - 0.004, H / n - 0.006,
                                       facecolor=ACCENT, alpha=0.38, edgecolor="none", zorder=2))
            else:
                ax.add_patch(Rectangle((cx + 0.003, cy + 0.004), W / n - 0.006, H / n - 0.008,
                                       facecolor=ACCENT, alpha=0.09, edgecolor="none", zorder=2))
    ax.add_patch(Rectangle((x1, y0), W, H, facecolor="none", edgecolor=ACCENT, lw=1.1, zorder=4))
    ax.annotate("方差 ≥ γ", xy=(x1 + W * 4.5 / n, y0 + H * 4.5 / n),
                xytext=(x1 + W * 0.15, y0 + H + 0.075), fontsize=8.0, color=ACCENT,
                ha="left", arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=0.8,
                                           shrinkA=2, shrinkB=4))
    ax.annotate("协方差 → 0", xy=(x1 + W * 4.5 / n, y0 + H * 2.5 / n),
                xytext=(x1 + W * 1.05, y0 - 0.085), fontsize=8.0, color=ACCENT,
                ha="left", arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=0.8,
                                           shrinkA=2, shrinkB=4))

    # ---- Barlow：目标为单位阵
    label(ax, x2 + W / 2, 0.885, "Barlow Twins", fs=9.6, color=BLUE, weight="bold")
    label(ax, x2 + W / 2, 0.820, "目标是单位阵，非对角全部归零", fs=7.9, color=MUTED)
    grid(ax, x2, y0, W, H, n, n, color=GRID, lw=0.6)
    for i in range(n):
        cx, cy = x2 + W * i / n, y0 + H * i / n
        ax.add_patch(Rectangle((cx + 0.002, cy + 0.003), W / n - 0.004, H / n - 0.006,
                               facecolor=BLUE, alpha=0.38, edgecolor="none", zorder=2))
    ax.add_patch(Rectangle((x2, y0), W, H, facecolor="none", edgecolor=BLUE, lw=1.1, zorder=4))
    ax.annotate("对角拉向 1", xy=(x2 + W * 1.5 / n, y0 + H * 1.5 / n),
                xytext=(x2 + W * 0.30, y0 + H + 0.075), fontsize=8.0, color=BLUE,
                ha="left", arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=0.8,
                                           shrinkA=2, shrinkB=4))
    ax.annotate("非对角压向 0", xy=(x2 + W * 4.5 / n, y0 + H * 1.5 / n),
                xytext=(x2 + W * 0.52, y0 - 0.078), fontsize=8.0, color=BLUE,
                ha="left", arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=0.8,
                                           shrinkA=2, shrinkB=4))

    # ---- SIGReg：一维投影的分布
    label(ax, x3 + W / 2, 0.885, "SIGReg", fs=9.6, color=GREEN, weight="bold")
    label(ax, x3 + W / 2, 0.820, "直方图越接近钟形，惩罚越小", fs=7.9, color=MUTED)
    axh = fig.add_axes([x3, y0, W, H])
    rng = np.random.default_rng(7)
    samp = rng.normal(0, 1, 900)
    samp[:120] = rng.normal(1.1, 0.55, 120)
    axh.hist(samp, bins=34, density=True, color=GREEN, alpha=0.22, edgecolor=GREEN, lw=0.5)
    xs = np.linspace(-3.2, 3.2, 200)
    axh.plot(xs, np.exp(-xs ** 2 / 2) / np.sqrt(2 * np.pi), color=GREEN, lw=1.3)
    axh.set_xlim(-3.4, 3.6)
    axh.set_ylim(0, 0.52)
    axh.set_yticks([])
    axh.tick_params(axis="x", labelsize=7, colors=MUTED)
    for sp in ("top", "right", "left"):
        axh.spines[sp].set_visible(False)
    axh.spines["bottom"].set_color(FAINT)
    label(ax, x3 + W * 0.50, y0 + H + 0.075, "随机投影取几百到上千个方向", fs=8.0, color=MUTED)

    label(ax, 0.055, 0.085, "颜色越深表示约束越强", fs=8.2, color=INK, ha="left")
    frame_note(ax, "三图均为约束对象的示意，不是实测矩阵", x=0.985, y=0.015)
    save(fig, "03", "fig03-05")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
