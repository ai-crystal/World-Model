# -*- coding: utf-8 -*-
"""第 1 章新增插图：压缩账、注意力分解代价、自适应层归一化位置。

跑法：python books/code/video/ch01/fig_ch01.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *


# ---------------------------------------------------------------- fig01-04
def fig04():
    """压缩账：四组配置的像素数与潜变量数，对数纵轴。"""
    names = ["256² / 24 帧\n8×4×16", "720p / 96 帧\n8×4×16",
             "720p / 96 帧\n8×8×16", "1080p / 240 帧\n8×8×32"]
    pix = [4.72e6, 2.65e8, 2.65e8, 1.49e9]
    lat = [9.83e4, 5.53e6, 2.76e6, 3.11e7]
    ratio = [p / l for p, l in zip(pix, lat)]

    fig, ax = plt.subplots(figsize=(6.8, 3.7))
    x = np.arange(len(names))
    w = 0.34
    ax.bar(x - w / 2 - 0.01, pix, w, color=SLATE, label="原始像素元素数", zorder=3)
    ax.bar(x + w / 2 + 0.01, lat, w, color=ACCENT, label="潜变量元素数", zorder=3)
    ax.set_yscale("log")
    ax.set_ylim(3e4, 6e9)
    ax.set_xticks(x)
    ax.set_xticklabels(names, fontsize=8.2)
    ax.set_ylabel("元素个数（对数轴）")
    clean(ax, grid=True)
    ax.yaxis.grid(True, which="major", color=GRID, lw=0.7)

    for xi, p, l, r in zip(x, pix, lat, ratio):
        ax.text(xi, max(p, l) * 3.2, "压缩比 %.0f×" % r, ha="center", fontsize=8.4,
                color=INK, weight="bold")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.17), fontsize=8.6, ncol=2)
    ax.text(0.015, 0.975, "按式 (1.6) 计算，标注为元素数之比", transform=ax.transAxes,
            ha="left", va="top", fontsize=7.6, color=FAINT)
    save(fig, "01", "fig01-04")


# ---------------------------------------------------------------- fig01-05
def fig05():
    """三种注意力分解的代价随序列长度变化，双对数。"""
    d = 1152
    per = 3600.0
    n = np.logspace(3, 5.2, 260)
    full = 2 * n ** 2 * d
    fact = 2 * d * (n * per + per * (n / per) ** 2)
    win = 2 * n * 128 * d

    fig, ax = plt.subplots(figsize=(6.8, 3.6))
    for arr, cc, tt in [(full, ACCENT, "全时空注意力"), (fact, BLUE, "帧内加帧间"),
                       (win, GREEN, "局部窗口 2×8×8")]:
        ax.loglog(n, arr, color=cc, lw=1.7)
        ax.annotate(tt, xy=(n[-1], arr[-1]), xytext=(7, 0), textcoords="offset points",
                    fontsize=8.2, color=cc, ha="left", va="center")
    ax.set_xlabel("词元数 n（对数轴）")
    ax.set_ylabel("一层乘加数（对数轴）")
    ax.set_xlim(1e3, 6.0e5)
    ax.set_ylim(3e8, 3e14)
    clean(ax, grid=True)
    ax.grid(True, which="major", color=GRID, lw=0.7)

    n0 = 43200
    ax.axvline(n0, color=FAINT, lw=0.9, ls=(0, (3, 3)), zorder=1)
    ax.annotate("720p 四秒　n = 43200", xy=(n0, 6e12), xytext=(1.05e4, 4.2e13),
                fontsize=8.0, color=MUTED, ha="center",
                arrowprops=dict(arrowstyle="-", color=FAINT, lw=0.8,
                                connectionstyle="angle3,angleA=0,angleB=90"))

    ax.plot([1e3, 2.6e4], [1e12, 1e12], color=PINK, lw=0.9, ls=(0, (5, 2)), zorder=1)
    ax.text(1.1e3, 1.35e12, "单卡一步可承受的量级（粗估）", fontsize=7.8, color=PINK,
            ha="left", va="bottom")

    ns = 2.0e4
    marks = [(2 * ns ** 2 * d, ACCENT, "斜率 2", 9, "bottom"),
             (2 * d * (ns * per + per * (ns / per) ** 2), BLUE, "斜率 1", -9, "top"),
             (2 * ns * 128 * d, GREEN, "斜率 1", -9, "top")]
    for yy, cc, tt, dy, va in marks:
        ax.annotate(tt, xy=(ns, yy), xytext=(-4, dy), textcoords="offset points",
                    fontsize=8.2, color=cc, ha="right", va=va)
    save(fig, "01", "fig01-05")


# ---------------------------------------------------------------- fig01-06
def elbow_down_then_left(ax, x0, x1, ytop, y, color):
    """从 (x0, ytop) 竖直到 y，再横到 x1 画箭头。"""
    ax.plot([x0, x0], [ytop, y], color=color, lw=1.0, ls=(0, (4, 2)), zorder=2)
    arrow(ax, (x0, y), (x1, y), color=color, lw=1.0, ls=(0, (4, 2)), shrinkA=0, shrinkB=1)


def fig06():
    """自适应层归一化的位置（左）与门控从零增长（右，示意）。"""
    fig = plt.figure(figsize=(7.4, 3.9))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.62, 1.0], wspace=0.07)
    ax = fig.add_subplot(gs[0, 0])
    ax.set_xlim(0, 1.12)
    ax.set_ylim(0, 1)
    ax.axis("off")
    bx = fig.add_subplot(gs[0, 1])

    # 条件塔
    box(ax, 0.030, 0.880, 0.230, 0.076, "条件向量 c", fc=SOFT[1], ec=BLUE, fs=8.2)
    box(ax, 0.325, 0.880, 0.180, 0.076, "SiLU MLP", fc="white", ec=BLUE, fs=8.2)
    arrow(ax, (0.263, 0.918), (0.322, 0.918), color=BLUE)
    box(ax, 0.570, 0.880, 0.400, 0.076,
        r"$\gamma_1,\ \beta_1,\ \alpha_1$　$\gamma_2,\ \beta_2,\ \alpha_2$",
        fc="white", ec=BLUE, fs=7.8)
    arrow(ax, (0.508, 0.918), (0.567, 0.918), color=BLUE)
    label(ax, 0.620, 0.842, "六个 $d$ 维向量", fs=7.4, color=MUTED, ha="right")

    # 主链
    box(ax, 0.030, 0.680, 0.240, 0.072, "输入 $h$", fc="#FAFAFA", ec=INK, fs=8.4)
    box(ax, 0.030, 0.536, 0.240, 0.086, "层归一化\n无仿射参数", fc="white", ec=INK, fs=7.6)
    box(ax, 0.030, 0.410, 0.240, 0.074, "自注意力", fc="white", ec=PURPLE, fs=8.4)
    box(ax, 0.030, 0.290, 0.240, 0.058, r"$\times\ \alpha_1$", fc=SOFT[4], ec=ACCENT, fs=8.4)
    arrow(ax, (0.150, 0.678), (0.150, 0.622))
    arrow(ax, (0.150, 0.543), (0.150, 0.487))
    arrow(ax, (0.150, 0.408), (0.150, 0.351))

    ax.add_patch(Circle((0.150, 0.212), 0.026, facecolor="white", edgecolor=INK,
                        lw=1.0, zorder=6))
    label(ax, 0.150, 0.212, "+", fs=13, color=INK)
    arrow(ax, (0.150, 0.288), (0.150, 0.241))
    arrow(ax, (0.150, 0.184), (0.150, 0.115))
    label(ax, 0.150, 0.078, "输出 $h'$", fs=8.4, color=INK)

    # 残差旁路
    curve_arrow(ax, [(0.028, 0.716), (-0.002, 0.716), (-0.002, 0.212), (0.121, 0.212)],
                color=FAINT, lw=1.0)
    label(ax, -0.012, 0.470, "残差", fs=7.2, color=FAINT, ha="center", rot=90)

    # 调制与门控：折线注入
    elbow_down_then_left(ax, 0.760, 0.272, 0.878, 0.582, ACCENT)
    elbow_down_then_left(ax, 0.900, 0.272, 0.878, 0.319, ACCENT)
    label(ax, 0.300, 0.612, r"$(1+\gamma_1)\odot\mathrm{LN}(h)+\beta_1$", fs=7.8,
          color=ACCENT, ha="left")
    label(ax, 0.300, 0.345, "残差门控", fs=7.6, color=ACCENT, ha="left")
    label(ax, 0.030, 0.800, "MLP 支路结构相同，略", fs=7.4, color=MUTED, ha="left")

    # 右：门控增长（示意）
    st = np.linspace(0, 100, 200)
    for k, c, lb in [(1.0, ACCENT, "早层"), (2.4, BLUE, "深层")]:
        v = 1 - np.exp(-(st / (26 * k)) ** 1.3)
        bx.plot(st, v, color=c, lw=1.6, label=lb + "门控")
    bx.set_xlabel("训练进度（%）")
    bx.set_ylabel(r"门控幅值 $|\alpha|$（示意）")
    bx.set_xlim(0, 100)
    bx.set_ylim(0, 1.15)
    clean(bx, grid=True)
    bx.legend(loc="lower right", fontsize=8.0)
    bx.text(0.04, 0.96, "从零出发", transform=bx.transAxes, fontsize=7.6,
            color=MUTED, va="top")
    save(fig, "01", "fig01-06")


if __name__ == "__main__":
    fig04()
    fig05()
    fig06()
