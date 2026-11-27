# -*- coding: utf-8 -*-
"""第 2 章插图：JEPA 结构与梯度走向 / 两种能量面。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig1():
    fig, ax = canvas(7.0, 3.6)

    # 上下文一路
    box(ax, 0.020, 0.740, 0.080, 0.075, r"$\mathbf{x}$", fc="white", ec=SLATE, fs=10)
    arrow(ax, (0.102, 0.7775), (0.123, 0.7775), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    box(ax, 0.125, 0.720, 0.115, 0.115, "", fc="white", ec=MUTED)
    label(ax, 0.1825, 0.798, "编码器", fs=8.6, color=INK)
    label(ax, 0.1825, 0.752, r"$f_\theta$", fs=8.0, color=MUTED)
    arrow(ax, (0.242, 0.7775), (0.307, 0.7775), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    ax.add_patch(Ellipse((0.340, 0.7775), 0.062, 0.088, facecolor="#EEF2FF",
                         edgecolor=BLUE, lw=1.1, zorder=3))
    label(ax, 0.340, 0.7775, r"$\mathbf{s}_x$", fs=9.2, color=BLUE)
    arrow(ax, (0.373, 0.7775), (0.408, 0.7775), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    box(ax, 0.410, 0.720, 0.125, 0.115, "", fc="white", ec=ACCENT)
    label(ax, 0.4725, 0.798, "预测器", fs=8.6, color=INK)
    label(ax, 0.4725, 0.752, r"$g_\phi$", fs=8.0, color=ACCENT)
    arrow(ax, (0.537, 0.7775), (0.563, 0.7775), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    ax.add_patch(Ellipse((0.600, 0.7775), 0.070, 0.088, facecolor="#EEF2FF",
                         edgecolor=BLUE, lw=1.1, zorder=3))
    label(ax, 0.600, 0.7775, r"$\hat{\mathbf{s}}_y$", fs=9.2, color=BLUE)


    # 目标一路
    box(ax, 0.020, 0.260, 0.080, 0.075, r"$\mathbf{y}$", fc="white", ec=SLATE, fs=10)
    arrow(ax, (0.102, 0.2975), (0.123, 0.2975), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    box(ax, 0.125, 0.240, 0.115, 0.115, "", fc="#F5F3FF", ec=PURPLE)
    label(ax, 0.1825, 0.316, "目标编码器", fs=7.4, color=INK)
    label(ax, 0.1825, 0.272, r"$f_\xi$", fs=8.0, color=PURPLE)
    arrow(ax, (0.242, 0.2975), (0.307, 0.2975), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    ax.add_patch(Ellipse((0.340, 0.2975), 0.062, 0.088, facecolor="#F5F3FF",
                         edgecolor=PURPLE, lw=1.1, zorder=3))
    label(ax, 0.340, 0.2975, r"$\mathbf{s}_y$", fs=9.2, color=PURPLE)


    # 动量拷贝
    arrow(ax, (0.1825, 0.716), (0.1825, 0.362), color=PURPLE, lw=1.0, ls=(0, (1, 2.2)),
          shrinkA=1, shrinkB=1, ms=6)
    label(ax, 0.170, 0.545, "动量拷贝", fs=7.4, color=PURPLE, ha="right")

    # 损失
    box(ax, 0.450, 0.452, 0.135, 0.124, "", fc="white", ec=INK)
    label(ax, 0.5175, 0.540, "损失", fs=9, color=INK)
    label(ax, 0.5175, 0.492, r"$\|\hat{\mathbf{s}}_y-\mathbf{s}_y\|^2$", fs=8.2, color=MUTED)
    arrow(ax, (0.600, 0.733), (0.572, 0.574), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    arrow(ax, (0.373, 0.325), (0.457, 0.468), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)

    # 停止梯度标记
    ax.add_patch(Circle((0.412, 0.398), 0.012, facecolor="white", edgecolor=ACCENT,
                        lw=1.0, zorder=6))
    ax.plot([0.404, 0.420], [0.390, 0.406], color=ACCENT, lw=1.0, zorder=7)
    label(ax, 0.428, 0.383, "停止梯度", fs=7.6, color=ACCENT, ha="left")

    # 梯度
    arrow(ax, (0.500, 0.580), (0.474, 0.714), color=ACCENT, lw=1.1, ls=(0, (3, 2)),
          shrinkA=1, shrinkB=1)

    # 图例
    items = [(INK, "-", "前向计算"), (ACCENT, (0, (3, 2)), "梯度"),
             (PURPLE, (0, (1, 2.2)), "参数拷贝")]
    for i, (c, ls, t) in enumerate(items):
        yy = 0.185 - i * 0.058
        ax.plot([0.660, 0.712], [yy, yy], color=c, lw=1.3, ls=ls, solid_capstyle="round")
        label(ax, 0.724, yy, t, fs=7.8, color=INK, ha="left")
    save(fig, "02", "fig02-01")


def _gauss(x, mu, s):
    return np.exp(-0.5 * ((x - mu) / s) ** 2)


def fig2():
    fig, axes = new(6.9, 2.9, ncols=2)
    xs = np.linspace(0, 10, 800)

    ax = axes[0]
    e_con = 0.92 - 0.80 * _gauss(xs, 5.4, 0.45) + 0.42 * _gauss(xs, 2.1, 0.55) \
        + 0.42 * _gauss(xs, 8.6, 0.55)
    ax.plot(xs, e_con, color=INK, lw=1.8)
    ax.scatter([5.4], [0.12], s=42, color=BLUE, zorder=5, edgecolor="white", linewidth=0.9)
    ax.annotate("正样本压低", xy=(5.4, 0.20), xytext=(5.4, 1.26), fontsize=8.2,
                color=BLUE, ha="center",
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=0.9))
    ax.annotate("负样本顶高", xy=(8.6, 1.32), xytext=(8.6, 1.62), fontsize=8.2,
                color=ACCENT, ha="center",
                arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=0.9))
    ax.annotate("负样本顶高", xy=(2.1, 1.32), xytext=(2.1, 1.62), fontsize=8.2,
                color=ACCENT, ha="center",
                arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=0.9))
    ax.set_title("对比式能量", fontsize=9.6, color=NAVY, pad=8)
    ax.text(0.02, 0.95, "(a)", transform=ax.transAxes, fontsize=9, color=MUTED)

    ax = axes[1]
    e_non = 0.62 - 0.50 * _gauss(xs, 5.4, 0.45)
    ax.plot(xs, e_non, color=INK, lw=1.8)
    ax.axhline(0.0, color=ACCENT, lw=1.0, ls=(0, (4, 3)))
    ax.text(9.9, 0.045, "常数解", fontsize=8.0, color=ACCENT, ha="right", va="bottom")
    ax.scatter([5.4], [0.12], s=42, color=BLUE, zorder=5, edgecolor="white", linewidth=0.9)
    ax.annotate("正样本处挖一个坑", xy=(5.4, 0.22), xytext=(5.0, 1.44), fontsize=8.2,
                color=BLUE, ha="center", va="center",
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=0.9))
    ax.annotate("其余地方是平的\n整片塌下去也不受罚", xy=(8.4, 0.68), xytext=(8.4, 1.22),
                fontsize=8.2, color=ACCENT, ha="center",
                arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=0.9))
    ax.set_title("非对比式能量", fontsize=9.6, color=NAVY, pad=8)
    ax.text(0.02, 0.95, "(b)", transform=ax.transAxes, fontsize=9, color=MUTED)

    for ax in axes:
        ax.set_xlim(0, 10)
        ax.set_ylim(-0.12, 1.86)
        ax.set_xticks([])
        ax.set_yticks([])
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.set_xlabel("目标空间里的位置", fontsize=8.8)
    axes[0].set_ylabel("能量", fontsize=8.8)

    fig.subplots_adjust(wspace=0.10)
    save(fig, "02", "fig02-02")


def fig3():
    fig, ax = canvas(7.2, 3.5)
    rows = ["SimCLR", "MoCo", "BYOL", "SimSiam", "VICReg", "I-JEPA"]
    cols = ["负样本", "目标编码器", "停止梯度", "额外正则", "预测器", "解码器"]
    # 0 = 无，1 = 有，0.5 = 部分
    M = [
        [1, 0, 0, 0, 0, 0],
        [1, 1, 1, 0, 0, 0],
        [0, 1, 1, 0, 1, 0],
        [0, 0, 1, 0, 1, 0],
        [0, 0, 1, 1, 1, 0],
        [0, 1, 1, 0, 1, 0],
    ]
    x0, y0 = 0.215, 0.115
    cw, ch = 0.125, 0.108
    for j, c in enumerate(cols):
        label(ax, x0 + cw * (j + 0.5), y0 + ch * len(rows) + 0.045, c, fs=8.4,
              color=MUTED, rot=0)
    for i, r in enumerate(rows):
        yy = y0 + ch * (len(rows) - 1 - i)
        label(ax, x0 - 0.018, yy + ch / 2, r, fs=8.8, color=INK, ha="right")
        for j in range(len(cols)):
            v = M[i][j]
            fc = "#E8EDF7" if v == 1 else ("#F5F3EF" if v == 0 else "#EFEAF7")
            ec = BLUE if v == 1 else (GRID if v == 0 else PURPLE)
            ax.add_patch(Rectangle((x0 + cw * j, yy), cw * 0.88, ch * 0.82,
                                   facecolor=fc, edgecolor=ec, lw=0.9, zorder=2))
            if v == 1:
                label(ax, x0 + cw * (j + 0.44), yy + ch * 0.41, "有", fs=8.0, color=BLUE)
            else:
                label(ax, x0 + cw * (j + 0.44), yy + ch * 0.41, "无", fs=8.0, color=FAINT)
    frame_note(ax, "表中的“有”指该结构性元件存在，与具体实现细节无关", x=0.985, y=0.015)
    save(fig, "02", "fig02-03")


def fig4():
    fig, ax = new(6.6, 3.3)
    taus = np.linspace(0.95, 0.9995, 500)
    lag = taus / (1 - taus)
    ax.set_xlim(0.95, 0.9995)
    ax.set_ylim(0, 1150)
    clean(ax, grid=True, spines=("left", "bottom"))
    ax.plot(taus, lag, color=BLUE, lw=1.9, zorder=3)
    marks = [(0.99, "0.99", 99, ACCENT, -0.0018, 175, "right"),
             (0.996, "0.996", 249, ACCENT, -0.0008, 120, "right"),
             (0.999, "0.999", 999, ACCENT, -0.0016, 90, "right")]
    for t, sx, v, c, dx, dy, ha in marks:
        ax.plot([t], [v], "o", color=c, ms=5, zorder=5, mec="white", mew=0.8)
        ax.plot([t, t], [0, v], color=c, lw=0.6, ls=(0, (3, 3)), alpha=0.7, zorder=2)
        ax.plot([0.95, t], [v, v], color=c, lw=0.6, ls=(0, (3, 3)), alpha=0.7, zorder=2)
        ax.text(t + dx, v + dy, "τ = %s　约 %d 步" % (sx, v), fontsize=8.4, color=c,
                ha=ha, va="bottom", zorder=6)
    ax.set_xlabel("动量系数 τ")
    ax.set_ylabel("有效滞后步数  τ/(1-τ)")
    ax.set_xticks([0.95, 0.96, 0.97, 0.98, 0.99, 0.995, 0.999])
    ax.set_yticks([0, 250, 500, 750, 1000])
    label(ax, 0.9508, 1105, "纵轴为历史权重的重心，非训练总步数", fs=7.8, color=FAINT, ha="left")
    save(fig, "02", "fig02-04")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
