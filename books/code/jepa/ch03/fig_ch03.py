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


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
