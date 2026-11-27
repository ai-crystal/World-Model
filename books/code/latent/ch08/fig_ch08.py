# -*- coding: utf-8 -*-
"""第 8 章插图：两个循环、MPPI 的加权、视野末端的价值。"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *


def fig01():
    fig, ax = canvas(7.2, 3.2)

    # 左：训练循环
    label(ax, 0.235, 0.945, "训练循环", fs=9.2, color=INK, weight="bold")
    box(ax, 0.090, 0.740, 0.290, 0.110, "回放池里的真实序列", fc="white", ec=NAVY, fs=8.0)
    box(ax, 0.090, 0.545, 0.290, 0.110, "编码器与动力学模型", fc="white", ec=BLUE, fs=8.0)
    box(ax, 0.090, 0.350, 0.290, 0.110, "奖励　一致性　TD 三项损失", fc="white", ec=ACCENT, fs=8.0)
    box(ax, 0.090, 0.155, 0.290, 0.110, "更新参数　目标网络滑动", fc="white", ec=INK, fs=8.0)
    for y0, y1 in ((0.738, 0.658), (0.543, 0.463), (0.348, 0.268)):
        arrow(ax, (0.235, y0), (0.235, y1), color=MUTED, lw=1.1)
    curve_arrow(ax, [(0.088, 0.210), (0.035, 0.210), (0.035, 0.795), (0.088, 0.795)],
                color=ACCENT, lw=1.1, ms=8)

    # 右：规划循环
    label(ax, 0.735, 0.945, "规划循环", fs=9.2, color=INK, weight="bold")
    box(ax, 0.590, 0.740, 0.290, 0.110, "当前潜状态", fc="white", ec=NAVY, fs=8.0)
    box(ax, 0.590, 0.545, 0.290, 0.110, "按策略先验采样动作序列", fc="white", ec=GREEN, fs=7.8)
    box(ax, 0.590, 0.350, 0.290, 0.110, "模型推演 $H$ 步　末端接 $Q$", fc="white", ec=PURPLE, fs=8.0)
    box(ax, 0.590, 0.155, 0.290, 0.110, "指数加权得到新均值", fc="white", ec=ACCENT, fs=8.0)
    for y0, y1 in ((0.738, 0.658), (0.543, 0.463), (0.348, 0.268)):
        arrow(ax, (0.735, y0), (0.735, y1), color=MUTED, lw=1.1)
    curve_arrow(ax, [(0.588, 0.210), (0.545, 0.210), (0.545, 0.600), (0.588, 0.600)],
                color=ACCENT, lw=1.1, ms=8)
    label(ax, 0.512, 0.400, "多轮", fs=7.4, color=ACCENT)

    ax.plot([0.470, 0.470], [0.080, 0.890], color="#E5E7EB", lw=1.0)
    label(ax, 0.235, 0.055, "离线　用真实数据更新", fs=8.0, color=MUTED)
    label(ax, 0.735, 0.055, "在线　每步重算　只执行第一步", fs=8.0, color=MUTED)
    save(fig, "08", "fig08-01")


def fig02():
    rng = np.random.default_rng(11)
    fig, ax = plt.subplots(figsize=(6.6, 2.9))
    clean(ax, grid=True, spines=("left", "bottom"))
    n, H = 80, 5
    paths = np.zeros((n, H + 1))
    for i in range(n):
        paths[i, 1:] = np.cumsum(rng.normal(0.10, 0.30, H))
    R = paths[:, -1]
    w = np.exp(1.6 * (R - R.max()))
    w = w / w.sum()
    for i in range(n):
        col = ACCENT if w[i] > 2.6 / n else "#CBD5E1"
        ax.plot(range(H + 1), paths[i], color=col, lw=1.0, alpha=min(1.0, 0.22 + 6 * w[i]), zorder=3)
    mean = w @ paths
    ax.plot(range(H + 1), mean, color=NAVY, lw=2.2, zorder=5, marker="o", ms=3.5,
            markerfacecolor="white")
    ax.set_xlabel("推演步长", fontsize=8.6, color=MUTED)
    ax.set_ylabel("累计预测回报（示意）", fontsize=8.6, color=MUTED)
    ax.set_xticks(range(H + 1))
    ax.set_yticks([])
    ax.set_ylim(-1.9, 2.3)
    ax.text(0.02, 0.95, "每轮采几十条序列　权重由回报的指数决定", transform=ax.transAxes,
            fontsize=7.8, color=MUTED, ha="left", va="top")
    ax.text(3.05, mean[3] + 0.30, "加权平均", fontsize=7.8, color=NAVY)
    ax.text(3.7, -1.55, "橙色为高权重样本", fontsize=7.6, color=ACCENT)
    save(fig, "08", "fig08-02")


def fig03():
    fig, ax = canvas(7.0, 3.0)

    # 上：TD-MPC
    ys = 0.700
    xs = [0.070, 0.230, 0.390, 0.550, 0.710]
    for i, x in enumerate(xs):
        ax.scatter([x], [ys], s=330, facecolor="white", edgecolor=INK, lw=1.0, zorder=4)
        label(ax, x, ys, r"$\mathbf{z}_{t+%d}$" % i, fs=6.6)
        if i:
            arrow(ax, (xs[i - 1] + 0.020, ys), (x - 0.020, ys), color=MUTED, lw=1.0, ms=7)
            label(ax, (xs[i - 1] + x) / 2, ys + 0.075, r"$\hat r$", fs=7.4, color=ACCENT)
    box(ax, 0.775, ys - 0.075, 0.180, 0.150, "价值 $Q$", fc="#F5F3FF", ec=PURPLE, fs=8.2)
    arrow(ax, (0.735, ys), (0.772, ys), color=PURPLE, lw=1.2)

    # 下：无价值
    ys2 = 0.330
    for i, x in enumerate(xs):
        ax.scatter([x], [ys2], s=330, facecolor="white", edgecolor=FAINT, lw=1.0, zorder=4)
        label(ax, x, ys2, r"$\mathbf{z}_{t+%d}$" % i, fs=6.6)
        if i:
            arrow(ax, (xs[i - 1] + 0.020, ys2), (x - 0.020, ys2), color=FAINT, lw=1.0, ms=7)
            label(ax, (xs[i - 1] + x) / 2, ys2 + 0.075, r"$\hat r$", fs=7.4, color=ACCENT)
    box(ax, 0.775, ys2 - 0.075, 0.180, 0.150, "记为零", fc="white", ec=FAINT, fs=8.2, ls=(0, (3, 2)))
    arrow(ax, (0.735, ys2), (0.772, ys2), color=FAINT, lw=1.0)
    label(ax, 0.500, 0.190, "视野外全部丢弃　等价于世界在第 $H$ 步结束", fs=8.2, color=MUTED)
    label(ax, 0.500, 0.855, "模型的步数到此为止　剩下的交给价值函数", fs=8.2, color=MUTED)

    label(ax, 0.500, 0.955, "末端条件不同　同样五步的规划含义也不同", fs=8.6, color=MUTED)
    frame_note(ax, "示意　两排的模型与步数完全相同", y=0.02)
    save(fig, "08", "fig08-03")


def fig04():
    fig, ax = canvas(7.6, 3.2)
    rng = np.random.default_rng(7)

    label(ax, 0.160, 0.955, "① 在均值周围采样", fs=8.4, color=MUTED)
    ax.add_patch(Rectangle((0.030, 0.230), 0.265, 0.640, facecolor="#FCFCFD",
                           edgecolor=GRID, lw=0.9, zorder=1))
    tt = np.linspace(0, 1, 6)
    for i in range(7):
        base = 0.540 + rng.normal(0, 0.010)
        ax.plot(0.048 + 0.230 * tt, base + 0.085 * tt + rng.normal(0, 0.030, 6),
                color=BLUE, lw=0.8, alpha=0.45, zorder=3)
    ax.plot(0.048 + 0.230 * tt, 0.540 + 0.085 * tt, color=NAVY, lw=1.9, zorder=4)
    label(ax, 0.160, 0.805, "均值来自策略", fs=7.4, color=NAVY)
    label(ax, 0.160, 0.185, "时间步 →", fs=7.2, color=FAINT)

    label(ax, 0.500, 0.955, "② 按回报的指数加权", fs=8.4, color=MUTED)
    ws = np.array([0.04, 0.06, 0.09, 0.05, 0.26, 0.08, 0.32, 0.10])
    ws = ws / ws.sum()
    for i, w in enumerate(ws):
        h = 0.52 * w / ws.max()
        ax.add_patch(Rectangle((0.402 + i * 0.026, 0.330), 0.018, h,
                               facecolor=ACCENT if w > 0.2 else FAINT,
                               edgecolor="none", alpha=0.75, zorder=3))
    ax.plot([0.395, 0.618], [0.330, 0.330], color=MUTED, lw=0.8, zorder=4)
    label(ax, 0.500, 0.270, "候选按回报排序", fs=7.4, color=MUTED)
    label(ax, 0.500, 0.140, r"$w_i\propto e^{J_i/\tau}$", fs=9.0, color=ACCENT)

    label(ax, 0.830, 0.955, "③ 均值更新并收缩", fs=8.4, color=MUTED)
    nn = np.linspace(0, 1, 40)
    for k, al in enumerate([0.150, 0.085, 0.028]):
        m = 0.520 + 0.120 * nn
        ax.fill_between(0.735 + 0.195 * nn, m - al, m + al, color=PURPLE,
                        alpha=0.10 + 0.05 * k, linewidth=0, zorder=2)
        ax.plot(0.735 + 0.195 * nn, m, color=PURPLE, lw=1.0, alpha=0.55, zorder=3)
    label(ax, 0.830, 0.395, "方差逐轮变小", fs=7.6, color=PURPLE)
    label(ax, 0.830, 0.330, "候选收拢到一条窄带", fs=7.4, color=FAINT)

    arrow(ax, (0.305, 0.540), (0.372, 0.540), color=FAINT, lw=1.1)
    arrow(ax, (0.632, 0.540), (0.700, 0.540), color=FAINT, lw=1.1)
    frame_note(ax, "示意　候选数与时间步都缩成七条", y=0.02)
    save(fig, "08", "fig08-04")


def fig05():
    fig, ax = plt.subplots(figsize=(6.4, 2.9))
    clean(ax, grid=True, spines=("left", "bottom"))

    H = np.arange(0, 22)
    gamma, delta = 0.9, 1.0
    for eps, c in [(0.040, BLUE), (0.050, ACCENT)]:
        e = H * eps + gamma ** H * delta
        ax.plot(H, e, color=c, lw=1.8, zorder=3)
        k = int(np.argmin(e))
        ax.scatter([H[k]], [e[k]], s=44, color=c, edgecolor="white", lw=1.0, zorder=5)
        ax.text(0.4, 0.0, "", fontsize=7.8)

    ax.text(6.0, 0.905, r"$\varepsilon=0.050$", fontsize=7.8, color=ACCENT, ha="left")
    ax.text(10.2, 0.665, r"$\varepsilon=0.040$", fontsize=7.8, color=BLUE, ha="left")

    e0 = H * 0.040 + gamma ** H * delta
    k0 = int(np.argmin(e0))
    ax.annotate(r"$H\star=%d$" % H[k0], xy=(H[k0], e0[k0]),
                xytext=(9.6, 0.545), fontsize=8.2, color=BLUE,
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=0.9,
                                shrinkA=3, shrinkB=5))

    ax.plot(H, gamma ** H * delta, color=FAINT, lw=1.0, ls=(0, (4, 3)), zorder=2)
    ax.plot(H, H * 0.040, color=FAINT, lw=1.0, ls=(0, (1, 2)), zorder=2)
    ax.text(4.2, 0.52, r"$\gamma^H\delta$", fontsize=7.8, color=FAINT)
    ax.text(14.0, 0.115, r"$H\varepsilon$", fontsize=7.8, color=FAINT)

    ax.set_xlabel(r"规划视野 $H$", fontsize=8.6, color=MUTED)
    ax.set_ylabel("总误差（示意）", fontsize=8.6, color=MUTED)
    ax.set_xlim(0, 21)
    ax.set_ylim(0, 1.10)
    save(fig, "08", "fig08-05")


def fig06():
    fig, ax = plt.subplots(figsize=(6.2, 2.9))
    clean(ax, grid=True, spines=("left", "bottom"))

    params = np.array([1, 5, 19, 48, 317])
    withp = 0.55 + 0.090 * np.log10(params + 1)
    nop = 0.20 + 0.200 * np.log10(params + 1)
    ax.plot(params, withp, color=PURPLE, lw=1.8, marker="o", ms=4.2, zorder=4)
    ax.plot(params, nop, color=ACCENT, lw=1.8, marker="s", ms=4.2, zorder=4)
    ax.set_xscale("log")
    ax.set_xlabel("参数量（百万）", fontsize=8.6, color=MUTED)
    ax.set_ylabel("归一化回报（示意）", fontsize=8.6, color=MUTED)
    ax.set_xticks(params)
    ax.set_xticklabels(["%d" % p for p in params])
    ax.set_yticks([])
    ax.set_ylim(0, 0.90)
    ax.set_xlim(0.75, 620)
    ax.legend([Line2D([], [], color=PURPLE, lw=1.8, marker="o", ms=4),
               Line2D([], [], color=ACCENT, lw=1.8, marker="s", ms=4)],
              ["带规划", "不带规划"], loc="lower right", fontsize=8.0)

    ax.annotate("", xy=(1.0, withp[0] - 0.015), xytext=(1.0, nop[0] + 0.015),
                arrowprops=dict(arrowstyle="<|-|>", color=MUTED, lw=0.9))
    ax.text(1.12, 0.415, "差距大", fontsize=7.6, color=MUTED, ha="left")

    ax.annotate("", xy=(317, withp[-1] - 0.012), xytext=(317, nop[-1] + 0.012),
                arrowprops=dict(arrowstyle="<|-|>", color=GREEN, lw=0.9))
    ax.text(285, 0.700, "差距收窄", fontsize=7.6, color=GREEN, ha="right")
    save(fig, "08", "fig08-06")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
    fig06()
