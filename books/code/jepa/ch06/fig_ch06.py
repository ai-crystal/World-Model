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


def fig3():
    """三种间隔采样方式的密度：均匀与对数均匀。"""
    fig, ax = new(6.6, 3.0)
    ax.set_xlim(0, 62)
    ax.set_ylim(0, 0.32)
    clean(ax, grid=False, spines=("left", "bottom"))

    dmax = 60.0
    d = np.linspace(1.0, dmax, 600)
    uni = np.full_like(d, 1.0 / (dmax - 1.0))
    logu = 1.0 / (d * np.log(dmax))

    ax.plot(d, uni, color=BLUE, lw=1.8, label="均匀采样", zorder=3)
    ax.plot(d, logu, color=ACCENT, lw=1.8, label="对数均匀采样", zorder=3)

    for val, c in [(0.5 * (1 + dmax), BLUE), ((dmax - 1) / np.log(dmax), ACCENT)]:
        ax.plot([val, val], [0, 0.245], color=c, lw=0.9, ls=(0, (4, 3)), zorder=2)
        ax.scatter([val], [0.245], s=18, color=c, zorder=5, edgecolor="white", linewidth=0.7)

    ax.text(33.4, 0.052, "均匀　平均间隔 30.5 秒", fontsize=8.2, color=BLUE, va="center")
    ax.text(15.6, 0.088, "对数均匀　平均间隔 14.4 秒", fontsize=8.2, color=ACCENT, va="center")

    ax.set_xlabel("片段间隔 Δ（秒，取 Δmax = 60）", fontsize=9)
    ax.set_ylabel("概率密度", fontsize=9)
    ax.set_yticks([0, 0.1, 0.2])
    ax.set_xticks([1, 10, 20, 30, 40, 50, 60])
    ax.legend(loc="upper left", bbox_to_anchor=(0.62, 0.99), fontsize=8.4,
              handlelength=1.6, borderaxespad=0.2)
    ax.text(0.015, 0.955, "按定义计算，非实测", transform=ax.transAxes, fontsize=7.8,
            color=FAINT, va="top")
    save(fig, "06", "fig06-03")


def fig4():
    """批大小与相关系数估计标准误。"""
    fig, ax = new(6.4, 3.0)
    ax.set_xscale("log")
    ax.set_yscale("log")
    clean(ax, grid=True, spines=("left", "bottom"))

    n = np.logspace(np.log10(64), np.log10(65536), 400)
    se = 1.0 / np.sqrt(n - 3)
    ax.plot(n, se, color=INK, lw=1.8, zorder=3)

    marks = [(256, "256", (0.40, 3.4)), (2048, "2048", (0.34, 3.4)), (8192, "8192", (0.30, 3.4))]
    for nn, lab, off in marks:
        ss = 1.0 / np.sqrt(nn - 3.0)
        ax.scatter([nn], [ss], s=34, color=ACCENT, zorder=5, edgecolor="white", linewidth=0.8)
        ax.annotate("%s  SE≈%.3f" % (lab, ss), xy=(nn, ss),
                    xytext=(nn * off[0], ss * off[1]), fontsize=8.0, color=ACCENT,
                    ha="center", va="center",
                    arrowprops=dict(arrowstyle="-", color=FAINT, lw=0.7,
                                    shrinkA=3, shrinkB=3))

    ax.set_xlabel("批大小 n", fontsize=9)
    ax.set_ylabel("相关系数估计标准误", fontsize=9)
    ax.set_xlim(64, 65536)
    ax.set_ylim(0.004, 0.40)
    ax.text(0.02, 0.06, "按 1/√(n−3) 计算，非实测", transform=ax.transAxes,
            fontsize=7.8, color=FAINT, ha="left")
    save(fig, "06", "fig06-04")


def fig5():
    """训练异常的分支判断。"""
    fig, ax = canvas(7.2, 3.05)

    rows = [(0.80, "第一层\n看曲线"), (0.55, "第二层\n看秩与直方图"), (0.28, "第三层\n动旋钮")]
    for y, t_ in rows:
        label(ax, 0.015, y, t_, fs=8.2, color=NAVY, weight="bold", ha="left", va="center")

    cols = [0.350, 0.600, 0.850]
    top = ["几百步内损失接近零", "损失长期平台", "损失大幅震荡"]
    mid = ["目标分支有梯度\n或掩码未生效", "有效秩停在个位数", "投影直方图双峰"]
    bot = ["切断目标梯度\n确认掩码生效", "降掩码比例\n检查 warmup", "加大批\n或降协方差项"]
    ct = [PINK, GOLD, BLUE]

    for x, t_, m_, b_, c_ in zip(cols, top, mid, bot, ct):
        box(ax, x - 0.107, 0.752, 0.214, 0.102, t_, fc="white", ec=c_, fs=7.6, lw=1.0)
        arrow(ax, (x, 0.748), (x, 0.640), color=FAINT, lw=1.0, shrinkA=2, shrinkB=2)
        box(ax, x - 0.104, 0.505, 0.208, 0.098, m_, fc="#F9FAFB", ec=MUTED, fs=7.8)
        arrow(ax, (x, 0.498), (x, 0.372), color=FAINT, lw=1.0, shrinkA=2, shrinkB=2)
        box(ax, x - 0.104, 0.238, 0.208, 0.098, b_, fc="white", ec=c_, fs=7.8)

    ax.plot([0.015, 0.965], [0.880, 0.880], color=GRID, lw=0.8)
    ax.plot([0.015, 0.965], [0.628, 0.628], color=GRID, lw=0.8)
    ax.plot([0.015, 0.965], [0.360, 0.360], color=GRID, lw=0.8)

    save(fig, "06", "fig06-05")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
