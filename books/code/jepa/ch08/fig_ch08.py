# -*- coding: utf-8 -*-
"""第 8 章插图：信息量与决策相关性 / 三段成本的相对关系。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig1():
    fig, ax = new(6.4, 3.4)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    clean(ax, grid=False, spines=("left", "bottom"))

    ax.add_patch(Rectangle((0.04, 0.45), 0.44, 0.50, facecolor="#EFF4FF",
                           edgecolor=BLUE, lw=0.9, ls=(0, (4, 3)), zorder=1, alpha=0.55))
    ax.text(0.06, 0.925, "表征式保留的区域", fontsize=8.2, color=BLUE, va="top")

    pts = [(0.78, 0.16, "树叶纹理", ACCENT),
           (0.90, 0.30, "背景文字", ACCENT),
           (0.66, 0.38, "光照变化", ACCENT),
           (0.52, 0.62, "物体类别", GREEN),
           (0.30, 0.80, "位置与速度", GREEN),
           (0.20, 0.60, "接触状态", GREEN),
           (0.44, 0.86, "动作方向", GREEN)]
    for x, y, t, c in pts:
        ax.scatter([x], [y], s=36, color=c, zorder=5, edgecolor="white", linewidth=0.9)
        ax.text(x + 0.022, y, t, fontsize=8.2, color=c, va="center")

    ax.set_xlabel("每个样本保留的信息量", fontsize=9)
    ax.set_ylabel("对决策的相关性", fontsize=9)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.text(0.97, 0.965, "生成式覆盖整个平面", fontsize=8.2, color=MUTED, ha="right", va="top")
    save(fig, "08", "fig08-01")


def fig2():
    fig, ax = new(6.6, 2.9)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    clean(ax, grid=False, spines=())
    ax.set_xticks([])
    ax.set_yticks([])

    rows = [("生成式", [(0.22, ACCENT, "预训练"), (0.38, GOLD, "推演"), (0.16, PINK, "解码")]),
            ("表征式", [(0.22, ACCENT, "预训练"), (0.10, GOLD, "推演"), (0.00, PINK, "解码")])]
    for i, (name, segs) in enumerate(rows):
        y = 0.60 - i * 0.30
        ax.text(0.02, y + 0.055, name, fontsize=9.4, color=INK, va="center")
        x = 0.16
        for w, c, lab in segs:
            if w <= 0:
                continue
            ax.add_patch(Rectangle((x, y), w, 0.16, facecolor=c, edgecolor="white",
                                   lw=1.0, alpha=0.85, zorder=3))
            if w > 0.09:
                ax.text(x + w / 2, y + 0.08, lab, fontsize=8.2, color="white",
                        ha="center", va="center", zorder=4)
            x += w

    ax.add_patch(Rectangle((0.16, 0.145), 0.74, 0.075, facecolor="#F3F4F6",
                           edgecolor="none", zorder=2))
    ax.text(0.17, 0.182, "解码为零，但代价是特征不可视", fontsize=8.0, color=MUTED,
            va="center")

    ax.annotate("", xy=(0.90, 0.845), xytext=(0.70, 0.845),
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.9))
    ax.text(0.905, 0.845, "总成本", fontsize=8.2, color=MUTED, va="center")
    ax.text(0.16, 0.045, "示意，只表示相对长短，不代表具体倍数", fontsize=8.0, color=FAINT)
    save(fig, "08", "fig08-02")


if __name__ == "__main__":
    fig1()
    fig2()
