# -*- coding: utf-8 -*-
"""第 6 章插图：掩码比例的取舍 / 三类正则各约束什么。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig1():
    fig, ax = new(6.6, 3.1)
    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 1.0)
    clean(ax, grid=False, spines=("left", "bottom"))

    x = np.linspace(0.02, 0.97, 400)
    y = 0.17 + 0.50 * np.exp(-((x - 0.62) ** 2) / (2 * 0.17 ** 2))

    ax.axvspan(0.0, 0.30, color="#F3F4F6", zorder=0)
    ax.axvspan(0.44, 0.80, color="#ECFDF5", zorder=0)
    ax.axvspan(0.88, 1.0, color="#FDF2F8", zorder=0)
    ax.plot(x, y, color=INK, lw=1.9, zorder=3)

    ax.text(0.15, 0.90, "太容易", fontsize=8.8, color=MUTED, ha="center")
    ax.text(0.15, 0.82, "靠插值即可", fontsize=7.8, color=MUTED, ha="center")
    ax.text(0.62, 0.90, "有效区间", fontsize=8.8, color=GREEN, ha="center")
    ax.text(0.62, 0.82, "必须推断", fontsize=7.8, color=GREEN, ha="center")
    ax.text(0.93, 0.90, "太难", fontsize=8.8, color=PINK, ha="center")
    ax.text(0.93, 0.82, "梯度成噪声", fontsize=7.8, color=PINK, ha="center")


    ax.set_xlabel("被掩掉的比例", fontsize=9)
    ax.set_ylabel("下游精度", fontsize=9)
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_xticklabels(["0", "20%", "40%", "60%", "80%", "100%"])
    ax.set_yticks([])
    ax.text(0.015, 0.03, "示意，不是实测曲线", transform=ax.transAxes, fontsize=8.0,
            color=FAINT)
    save(fig, "06", "fig06-01")


def fig2():
    fig, axes = new(7.0, 2.6, ncols=3)
    rng = np.random.default_rng(5)

    # (a) 逐维方差
    ax = axes[0]
    d = 12
    stds = np.array([0.92, 0.85, 0.78, 0.35, 0.88, 0.12, 0.80, 0.74, 0.30, 0.86, 0.68, 0.05])
    cols = [BLUE if s > 0.5 else PINK for s in stds]
    ax.bar(np.arange(d), stds, color=cols, width=0.62, zorder=3)
    ax.axhline(0.5, color=ACCENT, lw=1.0, ls=(0, (4, 3)), zorder=4)
    ax.text(9.0, 0.565, "阈值", fontsize=7.6, color=ACCENT, ha="center")
    ax.set_ylim(0, 1.12)
    ax.set_title("逐维方差与协方差", fontsize=9.2, color=NAVY, pad=6)
    ax.set_xticks([])
    ax.set_yticks([0, 0.5, 1.0])
    ax.tick_params(labelsize=8)

    # (b) 互相关矩阵
    ax = axes[1]
    n = 6
    M = np.eye(n) * 0.92 + rng.normal(0, 0.06, (n, n)) * (1 - np.eye(n))
    heat(ax, 0, 0, 1, 1, M, cmap="Blues", vmin=-0.2, vmax=1.0)
    for i in range(n + 1):
        ax.plot([0, 1], [i / n, i / n], color="white", lw=0.8)
        ax.plot([i / n, i / n], [0, 1], color="white", lw=0.8)
    ax.set_title("互相关矩阵逼近单位阵", fontsize=9.2, color=NAVY, pad=6)
    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(-0.02, 1.02)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(False)

    # (c) 分布形状
    ax = axes[2]
    pts = rng.normal(0, 1, (160, 2))
    ax.scatter(0.08 + 0.14 * pts[:, 0], 0.5 + 0.06 * pts[:, 1], s=7, color=PINK,
               alpha=0.6, linewidths=0)
    pts2 = rng.normal(0, 1, (160, 2))
    ax.scatter(0.62 + 0.08 * pts2[:, 0], 0.5 + 0.08 * pts2[:, 1], s=7, color=GREEN,
               alpha=0.6, linewidths=0)
    ax.add_patch(Ellipse((0.62, 0.5), 0.30, 0.30, fill=False, edgecolor=GREEN, lw=1.0,
                         ls=(0, (3, 2)), zorder=4))
    ax.annotate("", xy=(0.44, 0.5), xytext=(0.28, 0.5),
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=1.0))
    ax.text(0.18, 0.80, "塌缩方向", fontsize=7.8, color=PINK, ha="center")
    ax.text(0.70, 0.80, "各向同性", fontsize=7.8, color=GREEN, ha="center")
    ax.set_title("分布逼近各向同性高斯", fontsize=9.2, color=NAVY, pad=6)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(False)

    fig.subplots_adjust(wspace=0.22)
    save(fig, "06", "fig06-02")


if __name__ == "__main__":
    fig1()
    fig2()
