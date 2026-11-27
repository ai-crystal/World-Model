# -*- coding: utf-8 -*-
"""第 7 章插图：三种接线方式、推演与打分循环。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.1, 3.2)
    W, H = 0.300, 0.68
    xs = [0.015, 0.350, 0.685]
    ys = 0.170
    titles = ["在环　每一拍都用", "在旁　只在训练时用", "在里　当成训练场"]
    cols = [ACCENT, TEAL, PURPLE]
    for x, t, c in zip(xs, titles, cols):
        ax.add_patch(Rectangle((x, ys), W, H, facecolor="#FCFCFD", edgecolor="#E5E7EB", lw=0.8, zorder=1))
        label(ax, x + 0.014, ys + H - 0.018, t, fs=8.2, color=c, weight="bold", ha="left", va="top")

    # A 在环
    x = xs[0]
    box(ax, x + 0.012, 0.575, 0.095, 0.105, "策略", fc="white", ec=ACCENT, fs=8.2)
    box(ax, x + 0.185, 0.575, 0.100, 0.105, "世界模型", fc="white", ec=ACCENT, fs=7.6)
    box(ax, x + 0.095, 0.330, 0.105, 0.105, "环境", fc="white", ec=NAVY, fs=8.2)
    arrow(ax, (x + 0.109, 0.648), (x + 0.182, 0.648), color=MUTED, lw=1.0)
    arrow(ax, (x + 0.182, 0.608), (x + 0.109, 0.608), color=MUTED, lw=1.0)
    arrow(ax, (x + 0.062, 0.572), (x + 0.062, 0.440), color=ACCENT, lw=1.0)
    arrow(ax, (x + 0.198, 0.440), (x + 0.198, 0.572), color=NAVY, lw=1.0, ls=":")
    label(ax, x + 0.212, 0.505, "观测", fs=6.8, color=NAVY, ha="left")
    label(ax, x + 0.150, 0.265, "每一拍都要算", fs=7.2, color=FAINT)

    # B 在旁
    x = xs[1]
    box(ax, x + 0.088, 0.650, 0.125, 0.095, "世界模型", fc="white", ec=TEAL, fs=7.6)
    box(ax, x + 0.088, 0.450, 0.125, 0.095, "策略", fc="white", ec=TEAL, fs=8.2)
    box(ax, x + 0.088, 0.320, 0.125, 0.080, "合成数据", fc=SOFT[2], ec=TEAL, fs=7.4)
    arrow(ax, (x + 0.150, 0.647), (x + 0.150, 0.548), color=TEAL, lw=1.0, ls="--")
    label(ax, x + 0.162, 0.600, "生成", fs=6.8, color=TEAL, ha="left")
    arrow(ax, (x + 0.150, 0.447), (x + 0.150, 0.403), color=TEAL, lw=1.0, ls="--")
    label(ax, x + 0.162, 0.425, "训练", fs=6.8, color=TEAL, ha="left")
    label(ax, x + 0.150, 0.265, "不参与实时决策", fs=7.2, color=FAINT)

    # C 在里
    x = xs[2]
    ax.add_patch(Rectangle((x + 0.018, 0.408), 0.200, 0.330, facecolor=SOFT[3],
                           edgecolor=PURPLE, lw=0.9, zorder=2))
    box(ax, x + 0.030, 0.570, 0.085, 0.090, "想象", fc="white", ec=PURPLE, fs=7.4)
    box(ax, x + 0.125, 0.570, 0.082, 0.090, "策略", fc="white", ec=PURPLE, fs=7.4)
    box(ax, x + 0.030, 0.435, 0.085, 0.085, "试错", fc="white", ec=PURPLE, fs=7.4)
    arrow(ax, (x + 0.117, 0.615), (x + 0.123, 0.615), color=MUTED, lw=0.9)
    arrow(ax, (x + 0.073, 0.567), (x + 0.073, 0.523), color=MUTED, lw=0.9)
    arrow(ax, (x + 0.152, 0.523), (x + 0.152, 0.567), color=MUTED, lw=0.9, ls=":")
    box(ax, x + 0.092, 0.300, 0.110, 0.075, "真机", fc="white", ec=NAVY, fs=7.6)
    arrow(ax, (x + 0.147, 0.404), (x + 0.147, 0.380), color=PURPLE, lw=1.0)
    label(ax, x + 0.150, 0.248, "学好再搬出去", fs=7.2, color=FAINT)
    save(fig, "07", "fig07-01")


def fig02():
    fig, ax = canvas(7.1, 3.8)
    box(ax, 0.020, 0.480, 0.115, 0.130, "当前观测", fc="white", ec=NAVY, fs=8.4)
    box(ax, 0.020, 0.100, 0.115, 0.130, "执行第一步", fc="white", ec=ACCENT, fs=8.2)

    ys = [0.700, 0.430, 0.160]
    names = ["候选一", "候选二", "候选三"]
    scores = ["0.81", "0.64", "0.22"]
    for i, (y, nm, sc) in enumerate(zip(ys, names, scores)):
        arrow(ax, (0.140, 0.545), (0.190, y + 0.065), color=MUTED, lw=1.0)
        box(ax, 0.195, y, 0.100, 0.130, nm, fc="white", ec=MUTED, fs=8.0)
        box(ax, 0.330, y, 0.175, 0.130, "", fc="#FBFCFD", ec="#E2E8F0", fs=8.0)
        for k in range(5):
            ax.add_patch(Rectangle((0.340 + k * 0.032, y + 0.032), 0.024, 0.066,
                                   facecolor=SOFT[1] if k < 4 else SOFT[4],
                                   edgecolor=BLUE if k < 4 else GOLD, lw=0.5, zorder=4))
        arrow(ax, (0.298, y + 0.065), (0.327, y + 0.065), color=FAINT, lw=1.0)
        arrow(ax, (0.508, y + 0.065), (0.545, y + 0.065), color=FAINT, lw=1.0)
        box(ax, 0.550, y + 0.025, 0.070, 0.080, sc, fc="white", ec=GOLD, fs=8.4)
    label(ax, 0.4175, 0.865, "每条候选往下想五步", fs=8.4, color=INK)
    label(ax, 0.585, 0.865, "打分", fs=8.4, color=GOLD)

    box(ax, 0.680, 0.430, 0.165, 0.170, "取最小" + chr(10) + "只执行一步", fc=SOFT[2], ec=GREEN, fs=8.4)
    arrow(ax, (0.622, 0.735), (0.700, 0.605), color=GREEN, lw=1.2)
    curve_arrow(ax, [(0.7625, 0.425), (0.7625, 0.045), (0.0775, 0.045), (0.0775, 0.098)],
                color=GREEN, lw=1.1, ms=9)
    label(ax, 0.470, 0.072, "丢掉其余　下一拍重新采样", fs=7.6, color=GREEN)
    save(fig, "07", "fig07-04")



def fig03():
    """三段任务的两种接法：只吃末帧 与 段间插真实观测。"""
    fig, axes = plt.subplots(2, 1, figsize=(7.2, 4.1), sharex=True)
    caps = ["每段只吃上一段的末帧", "段间插入一次真实观测"]
    for ax, cap, mode in zip(axes, caps, ("drift", "anchor")):
        clean(ax, spines=())
        ax.set_xlim(0, 3.16); ax.set_ylim(0, 1.0)
        ax.set_yticks([]); ax.set_xticks([])
        for k in range(3):
            box(ax, 0.04 + k, 0.62, 0.92, 0.26, "第 %d 段生成" % (k + 1),
                fc="#FCFCFD", ec=PINK, fs=8.4)
            if k:
                arrow(ax, (0.04 + k - 0.02, 0.75), (0.04 + k + 0.02, 0.75),
                      color=MUTED, lw=0.9, ms=6)
        label(ax, 0.02, 0.95, cap, fs=8.8, color=INK, ha="left", weight="bold")

        ts = np.linspace(0.04, 3.04, 400)
        if mode == "drift":
            dev = 0.08 + 0.160 * ts
        else:
            dev = 0.08 + 0.090 * ((ts - 0.04) % 1.0)
        ax.plot(ts, dev, color=(PINK if mode == "drift" else GREEN), lw=1.6, zorder=4)
        ax.axhline(0.36, color=FAINT, lw=0.8, ls="--", zorder=2)
        if mode == "drift":
            label(ax, 0.06, 0.438, "可见偏差阈值", fs=7.2, color=FAINT, ha="left")
            ax.annotate("越过阈值\n后面的段全在错的状态上", xy=(2.85, 0.43), xytext=(1.55, 0.16),
                        fontsize=7.2, color=PINK,
                        arrowprops=dict(arrowstyle="-|>", color=PINK, lw=0.8,
                                        connectionstyle="arc3,rad=0.18"))
        else:
            for k in (1, 2):
                ax.axvline(0.04 + k, color=SLATE, lw=0.9, ls=":", zorder=3)
                ax.scatter([0.04 + k], [0.10], s=26, color=SLATE, zorder=5,
                           edgecolor="white", linewidth=0.7)
            label(ax, 1.54, 0.30, "每次观测把偏差截断", fs=7.2, color=GREEN)
            label(ax, 1.54, 0.05, "灰点是真实观测，要停下来等它", fs=7.0, color=MUTED)
    label(axes[0], 3.12, 0.14, "偏离", fs=7.4, color=MUTED, ha="right")
    axes[1].set_xlabel("时间　三段拼接", fontsize=8.4, color=MUTED, labelpad=6)
    fig.tight_layout(h_pad=1.0)
    save(fig, "07", "fig07-02")


def fig04():
    """体素数随格子边长的三次方增长，以及稀疏化省下的部分。"""
    fig, ax = plt.subplots(figsize=(6.6, 3.9))
    clean(ax, spines=("left", "bottom"))
    d = np.logspace(np.log10(0.05), np.log10(0.8), 200)
    total = 6400.0 / d ** 3
    ax.plot(d, total, color=SLATE, lw=1.7, zorder=3)
    ax.plot(d, total * 0.02, color=GREEN, lw=1.6, ls="--", zorder=3)
    ax.fill_between(d, total * 0.02, total, color=SLATE, alpha=0.07, zorder=1)

    pts = [(0.4, "0.4 米\n10 万"), (0.2, "0.2 米\n80 万"),
           (0.1, "0.1 米\n640 万"), (0.05, "0.05 米\n5100 万")]
    for x, t in pts:
        ax.scatter([x], [6400.0 / x ** 3], s=34, color=SLATE, zorder=5,
                   edgecolor="white", linewidth=0.8)
        ax.annotate(t, (x, 6400.0 / x ** 3), xytext=(0, 12), textcoords="offset points",
                    ha="center", va="bottom", fontsize=7.4, color=MUTED)

    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(0.045, 0.95); ax.set_ylim(1e4, 8e8)
    ax.set_xticks([0.05, 0.1, 0.2, 0.4, 0.8])
    ax.set_xticklabels(["0.05", "0.1", "0.2", "0.4", "0.8"])
    from matplotlib.ticker import NullFormatter, NullLocator
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xlabel("格子边长（米）", fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_ylabel("体素数", fontsize=8.8, color=MUTED, labelpad=6)
    ax.tick_params(length=3, width=0.7)
    ax.text(0.150, 6.0e6, "全部体素", fontsize=8.2, color=SLATE)
    ax.text(0.062, 1.6e4, "实际占据的约百分之二", fontsize=8.2, color=GREEN)
    ax.annotate("", xy=(0.115, 1.2e6), xytext=(0.115, 5.0e7),
                arrowprops=dict(arrowstyle="<|-|>", color=FAINT, lw=0.9))
    label(ax, 0.125, 6.0e6, "稀疏卷积\n省下的部分", fs=7.4, color=FAINT, ha="left")
    save(fig, "07", "fig07-03")


def fig05():
    """在环与在旁两条数据流。"""
    fig, ax = canvas(7.2, 4.2)

    label(ax, 0.020, 0.955, "在环　每一拍都要转一圈", fs=8.8, color=GREEN,
          weight="bold", ha="left")
    xs = [0.045, 0.265, 0.485, 0.705]
    names = ["当前观测", "采样候选", "逐条推演", "打分选一"]
    for x, t in zip(xs, names):
        box(ax, x, 0.760, 0.170, 0.130, t, fc="white", ec=GREEN, fs=8.2)
    for i in range(3):
        arrow(ax, (xs[i] + 0.174, 0.825), (xs[i + 1] - 0.004, 0.825),
              color=MUTED, lw=1.0, ms=7)
    box(ax, 0.905, 0.760, 0.080, 0.130, "执行\n一步", fc="#F2FBF7", ec=GREEN, fs=7.8)
    arrow(ax, (0.879, 0.825), (0.901, 0.825), color=GREEN, lw=1.1, ms=7)
    curve_arrow(ax, [(0.945, 0.756), (0.945, 0.705), (0.130, 0.705), (0.130, 0.756)],
                color=GREEN, lw=1.0, ls=":", ms=8)
    label(ax, 0.540, 0.678, "下一拍重新观测　预算一百毫秒", fs=7.4, color=MUTED)

    ax.axhline(0.640, color=GRID, lw=0.8)

    label(ax, 0.020, 0.585, "在旁　离线跑一遍流水线", fs=8.8, color=BLUE,
          weight="bold", ha="left")
    steps = ["真实数据", "训练\n世界模型", "定向\n生成", "筛选", "混合\n训练"]
    w2, g2 = 0.150, 0.032
    x2 = [0.028 + i * (w2 + g2) for i in range(5)]
    for x, t in zip(x2, steps):
        box(ax, x, 0.380, w2, 0.140, t, fc="white", ec=BLUE, fs=8.0)
    for i in range(4):
        arrow(ax, (x2[i] + w2 + 0.004, 0.450), (x2[i + 1] - 0.004, 0.450),
              color=MUTED, lw=1.0, ms=7)
    label(ax, x2[3] + w2 / 2, 0.325, "通过率 百分之五\n成本按可用条数算", fs=7.2, color=ACCENT)
    label(ax, x2[1] + w2 / 2, 0.330, "可以用大模型\n可以反复采样", fs=7.2, color=MUTED)

    box(ax, 0.300, 0.155, 0.400, 0.100, "部署后的失败回传", fc="#F8FAFF", ec=BLUE, fs=8.0)
    curve_arrow(ax, [(0.900, 0.376), (0.900, 0.205), (0.704, 0.205)], color=BLUE, lw=1.0,
                ls="--", ms=7)
    curve_arrow(ax, [(0.300, 0.205), (0.100, 0.205), (0.100, 0.376)], color=BLUE, lw=1.0,
                ls="--", ms=7)
    save(fig, "07", "fig07-05")


fig03()
fig04()
fig05()

fig01()
fig02()
