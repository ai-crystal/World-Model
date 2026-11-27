# -*- coding: utf-8 -*-
"""第 10 章插图：能力差距、两条规模化路线。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = plt.subplots(figsize=(6.6, 3.6))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    clean(ax, spines=())
    ax.set_xticks([]); ax.set_yticks([])
    rows = [("单步抓取", 2.9, 2.5), ("指令理解", 3.4, 3.0), ("场景泛化", 4.8, 3.2),
            ("灵巧操作", 6.6, 2.2), ("长时任务", 7.8, 2.0)]
    y0 = 8.4
    for i, (nm, need, now) in enumerate(rows):
        y = y0 - i * 1.55
        label(ax, 0.2, y + 0.05, nm, fs=9.0, color=INK, ha="left")
        ax.barh(y - 0.30, need, height=0.32, color="#E9EDF2", edgecolor="none", zorder=2)
        ax.barh(y - 0.75, now, height=0.32, color=BLUE, alpha=0.55, edgecolor="none", zorder=3)
        ax.plot([need, need], [y - 0.95, y - 0.10], color=NAVY, lw=0.8, ls=(0, (3, 2)), zorder=4)
    ax.text(9.9, 9.55, "浅色是任务要求　深色是当前水平", fontsize=8.4, color=MUTED, ha="right")
    ax.text(9.9, 0.55, "长度只表示相对差距", fontsize=7.8, color=FAINT, ha="right")
    save(fig, "10", "fig10-01")


def fig02():
    fig, ax = canvas(7.0, 3.9)
    box(ax, 0.330, 0.760, 0.340, 0.120, "通用具身智能", fc="white", ec=INK, fs=9.6)
    box(ax, 0.070, 0.520, 0.300, 0.130, "更多数据", fc=SOFT[1], ec=BLUE, fs=9.2)
    box(ax, 0.630, 0.520, 0.300, 0.130, "更好的结构", fc=SOFT[2], ec=GREEN, fs=9.2)
    curve_arrow(ax, [(0.440, 0.755), (0.330, 0.660), (0.220, 0.655)], color=MUTED, lw=1.1, ms=9)
    curve_arrow(ax, [(0.560, 0.755), (0.670, 0.660), (0.780, 0.655)], color=MUTED, lw=1.1, ms=9)

    left = ["低成本硬件", "自治采集", "人类视频", "生成数据"]
    for i, t in enumerate(left):
        box(ax, 0.045, 0.385 - i * 0.085, 0.350, 0.070, t, fc="white", ec=BLUE, fs=8.2, lw=0.9)
    right = ["显式几何", "物理先验", "分层控制", "可微仿真"]
    for i, t in enumerate(right):
        box(ax, 0.605, 0.385 - i * 0.085, 0.350, 0.070, t, fc="white", ec=GREEN, fs=8.2, lw=0.9)
    arrow(ax, (0.220, 0.515), (0.220, 0.460), color=BLUE, lw=1.0, ls="--")
    arrow(ax, (0.780, 0.515), (0.780, 0.460), color=GREEN, lw=1.0, ls="--")

    label(ax, 0.220, 0.075, "样本效率低　但天花板高", fs=8.0, color=BLUE)
    label(ax, 0.780, 0.075, "样本效率高　但容易做窄", fs=8.0, color=GREEN)
    label(ax, 0.500, 0.950, "两条路都在往同一个地方走", fs=8.8, color=INK)
    save(fig, "10", "fig10-03")




def fig03():
    """复合成功率随步数的衰减。"""
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    clean(ax, spines=("left", "bottom"))
    n = np.arange(1, 101)
    for p, c, ls in [(0.90, PINK, "-"), (0.95, ACCENT, "-"),
                     (0.98, BLUE, "-"), (0.99, GREEN, "-")]:
        ax.plot(n, p ** n, color=c, lw=1.7, ls=ls, label="单步 %.2f" % p)
    ax.set_yscale("log")
    ax.set_xlim(1, 100); ax.set_ylim(1e-3, 1.05)
    ax.set_xlabel("任务步数", fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_ylabel("整体成功率", fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_yticks([1e-3, 1e-2, 1e-1, 1])
    ax.set_yticklabels(["0.1%", "1%", "10%", "100%"])
    ax.tick_params(length=3, width=0.7)
    ax.grid(True, color=GRID, lw=0.6, zorder=0)
    ax.set_axisbelow(True)
    ax.legend(loc="lower left", fontsize=8.0, handlelength=1.8)
    ax.axhline(0.5, color=FAINT, lw=0.8, ls=":")
    ax.text(98, 0.545, "一半", fontsize=7.4, color=FAINT, ha="right")
    save(fig, "10", "fig10-02")


def fig04():
    """两条路线的累计支出随规模的变化。"""
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    clean(ax, spines=("left", "bottom"))
    x = np.linspace(0, 400, 400)
    data = 0.15 * x
    struct = 20.0 * (1 - np.exp(-x / 26.0)) + 0.010 * x
    ax.plot(x, data, color=ACCENT, lw=1.8)
    ax.plot(x, struct, color=BLUE, lw=1.8)
    ax.text(296, 0.15 * 300 + 4.5, "数据路线", fontsize=8.4, color=ACCENT, ha="right")
    ax.text(296, 26.8, "结构路线", fontsize=8.4, color=BLUE, ha="right")
    ax.plot([133], [20.0], "o", ms=5, color=INK, zorder=5)
    ax.annotate("交叉点\n十万条量级", xy=(133, 20), xytext=(150, 8),
                fontsize=7.6, color=MUTED,
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.8,
                                connectionstyle="arc3,rad=0.2"))
    ax.set_xlim(0, 400); ax.set_ylim(0, 62)
    ax.set_xlabel("数据规模（千条轨迹）", fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_ylabel("累计支出（相对）", fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_xticks([0, 100, 200, 300, 400])
    ax.tick_params(length=3, width=0.7)
    ax.fill_between(x, data, struct, where=(data > struct), color=BLUE, alpha=0.05)
    ax.fill_between(x, data, struct, where=(data < struct), color=ACCENT, alpha=0.05)
    ax.text(30, 46, "买结构划算", fontsize=7.6, color=BLUE)
    ax.text(320, 34, "买数据划算", fontsize=7.6, color=ACCENT, ha="right")
    ax.text(0.015, 0.955, "量级示意", transform=ax.transAxes, fontsize=7.4,
            color=FAINT, ha="left", va="top")
    save(fig, "10", "fig10-04")


def fig05():
    """带判据的路线图。"""
    fig, ax = canvas(7.4, 4.2)
    cards = [
        (0.030, "近期　一到两年", GREEN,
         ["单步成功率超过 0.95", "十步复合超过 0.6", "换房间下降不超过一半"], "投在数据上"),
        (0.360, "中期　三到五年", BLUE,
         ["任务长度过五十步", "恢复率超过 0.5", "干预低于每任务一次"], "投在结构上"),
        (0.690, "远期　五年以上", ACCENT,
         ["连续工作数小时", "意外能自己处理", "安全约束独立于模型"], "投在长周期部署上"),
    ]
    w = 0.280
    for x, name, c, items, foot in cards:
        ax.add_patch(Rectangle((x, 0.360), w, 0.480, facecolor="#FCFCFD",
                               edgecolor="#EDEFF2", lw=0.9, zorder=1))
        label(ax, x + 0.012, 0.800, name, fs=8.8, color=c, weight="bold", ha="left")
        for i, it in enumerate(items):
            y = 0.690 - i * 0.088
            ax.add_patch(Circle((x + 0.022, y), 0.006, facecolor=c, edgecolor="none",
                                alpha=0.55, zorder=4))
            label(ax, x + 0.036, y, it, fs=7.6, color=INK, ha="left")
        label(ax, x + 0.012, 0.412, foot, fs=7.4, color=MUTED, ha="left")
    for x in (0.312, 0.642):
        arrow(ax, (x - 0.002, 0.600), (x + 0.046, 0.600), color=FAINT, lw=1.1, ms=9)

    curve_arrow(ax, [(0.440, 0.350), (0.440, 0.292), (0.170, 0.292), (0.170, 0.352)],
                color=PINK, lw=1.0, ls="--", ms=8)
    label(ax, 0.452, 0.264, "样本效率提高一个数量级　两段合并", fs=7.4, color=PINK, ha="left")

    curve_arrow(ax, [(0.790, 0.350), (0.790, 0.208), (0.962, 0.208), (0.962, 0.352)],
                color=SLATE, lw=1.0, ls="--", ms=8)
    label(ax, 0.452, 0.180, "灵巧操作必须靠触觉　全线等硬件", fs=7.4, color=SLATE, ha="left")

    label(ax, 0.030, 0.075, "推进的条件都是可测的数字　测不到就不推进", fs=8.0, color=FAINT, ha="left")
    save(fig, "10", "fig10-05")


fig03()
fig04()
fig05()

fig01()
fig02()
