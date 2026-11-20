# -*- coding: utf-8 -*-
"""第 4 章插图：连续与离散潜变量、KL 平衡的两条梯度、symlog 变换。"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *


def fig01():
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.7))

    # 左：高斯
    ax = axs[0]
    x = np.linspace(-3.6, 3.6, 500)

    def gauss(mu, sd):
        return np.exp(-0.5 * ((x - mu) / sd) ** 2) / (sd * np.sqrt(2 * np.pi))

    p_true = 0.5 * gauss(-1.25, 0.32) + 0.5 * gauss(1.25, 0.32)
    p_fit = gauss(0.0, 1.28)
    ax.fill_between(x, p_fit, color=PURPLE, alpha=0.18)
    ax.plot(x, p_fit, color=PURPLE, lw=1.5)
    ax.plot(x, p_true, color=ACCENT, lw=1.4, ls=(0, (4, 3)))
    ax.set_xlim(-3.4, 3.4)
    ax.set_ylim(0, 0.78)
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color("#9CA3AF")
    ax.set_title("连续潜变量", fontsize=9.6, color=INK, pad=8)
    ax.text(0.5, 0.94, "虚线为真实分布　实线为一个高斯的拟合", transform=ax.transAxes,
            fontsize=7.4, color=MUTED, ha="center")
    ax.text(0, 0.09, "只能摊宽　峰值被压低", fontsize=7.8, color=PURPLE, ha="center")
    ax.text(-1.55, 0.62, "峰 A", fontsize=7.4, color=ACCENT, ha="center")
    ax.text(1.55, 0.62, "峰 B", fontsize=7.4, color=ACCENT, ha="center")

    # 右：离散
    ax = axs[1]
    vals = np.zeros(24)
    for c, h in ((5, 0.90), (18, 0.80), (11, 0.16), (13, 0.09)):
        vals[c] = h
    cols = [PURPLE if v > 0.5 else "#C4B5FD" for v in vals]
    ax.bar(range(24), vals, color=cols, width=0.72)
    ax.set_xlim(-0.8, 23.8)
    ax.set_ylim(0, 1.05)
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color("#9CA3AF")
    ax.set_title("离散潜变量", fontsize=9.6, color=INK, pad=8)
    ax.text(0.5, 0.94, "每个槽位在 32 个类别里选一个", transform=ax.transAxes,
            fontsize=7.4, color=MUTED, ha="center")
    ax.text(5, 0.93, "A", fontsize=7.6, color=PURPLE, ha="center")
    ax.text(18, 0.83, "B", fontsize=7.6, color=PURPLE, ha="center")
    ax.text(11.5, 0.42, "两个峰\n各自占一格", fontsize=7.4, color=MUTED, ha="center")

    fig.subplots_adjust(wspace=0.14, top=0.76, bottom=0.06)
    save(fig, "04", "fig04-01")


def fig02():
    fig, ax = canvas(7.0, 3.1)

    ax.add_patch(Ellipse((0.190, 0.560), 0.145, 0.150, facecolor="#EFF4FF",
                         edgecolor=BLUE, lw=1.1, zorder=3))
    label(ax, 0.190, 0.560, r"$q(\mathbf{z}\mid\mathbf{h},\mathbf{o})$", fs=7.6, color=BLUE)
    ax.add_patch(Ellipse((0.810, 0.560), 0.145, 0.150, facecolor="#F5F3FF",
                         edgecolor=PURPLE, lw=1.1, zorder=3))
    label(ax, 0.810, 0.560, r"$p(\mathbf{z}\mid\mathbf{h})$", fs=7.8, color=PURPLE)
    label(ax, 0.190, 0.700, "后验　看得到观测", fs=8.0, color=BLUE)
    label(ax, 0.810, 0.700, "先验　想象时用", fs=8.0, color=PURPLE)

    arrow(ax, (0.268, 0.620), (0.730, 0.620), color=PURPLE, lw=1.4, rad=-0.26)
    label(ax, 0.500, 0.930, r"$\mathcal{L}_{\mathrm{dyn}}=0.8\cdot\mathrm{KL}(\mathrm{sg}(q)\,\|\,p)$",
          fs=8.4, color=PURPLE)
    label(ax, 0.500, 0.855, "只更新先验", fs=8.0, color=MUTED)
    arrow(ax, (0.730, 0.500), (0.268, 0.500), color=BLUE, lw=1.4, rad=-0.26)
    label(ax, 0.500, 0.300, r"$\mathcal{L}_{\mathrm{rep}}=0.2\cdot\mathrm{KL}(q\,\|\,\mathrm{sg}(p))$",
          fs=8.4, color=BLUE)
    label(ax, 0.500, 0.225, "只更新后验", fs=8.0, color=MUTED)

    label(ax, 0.500, 0.110, "停止梯度让两侧互不可见　避免互相拉扯", fs=8.2, color=INK)
    label(ax, 0.500, 0.045, "两个系数之和为 1　压力不等才是重点", fs=7.8, color=MUTED)
    save(fig, "04", "fig04-02")


def fig03():
    fig, ax = plt.subplots(figsize=(6.4, 2.8))
    clean(ax, grid=True, spines=("left", "bottom"))
    x = np.linspace(-30, 30, 800)
    ax.plot(x, x, color=FAINT, lw=1.1, ls=(0, (4, 3)), label="线性（不压缩）")
    ax.plot(x, np.sign(x) * np.log(1 + np.abs(x)), color=PURPLE, lw=1.7, label="symlog")
    ax.axhline(0, color="#E5E7EB", lw=0.8)
    ax.axvline(0, color="#E5E7EB", lw=0.8)
    ax.set_xlim(-30, 30)
    ax.set_ylim(-32, 6.4)
    ax.set_xlabel("原始数值 $x$", fontsize=8.6, color=MUTED)
    ax.set_ylabel(r"$\mathrm{symlog}(x)$", fontsize=8.8, color=MUTED)
    ax.legend(loc="lower right", fontsize=8.2)
    ax.text(0.02, 0.96, r"$\mathrm{symlog}(x)=\mathrm{sign}(x)\ln(1+|x|)$",
            transform=ax.transAxes, fontsize=8.4, color=INK, ha="left", va="top")
    ax.text(0.02, 0.815, "$|x|$ 小时几乎与线性重合，$|x|$ 大时增长被压到对数速度",
            transform=ax.transAxes, fontsize=7.6, color=MUTED, ha="left", va="top")
    save(fig, "04", "fig04-03")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
