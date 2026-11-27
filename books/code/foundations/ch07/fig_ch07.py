# -*- coding: utf-8 -*-
"""第 7 章插图：对比学习前向、三种防塌缩机制、冻结特征的三种用法。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.0, 3.5)
    box(ax, 0.03, 0.62, 0.11, 0.20, "原图", fc="white", ec=NAVY, fs=9.0)
    box(ax, 0.185, 0.76, 0.13, 0.14, "变换 A", fc=SOFT[1], ec=BLUE, fs=8.0)
    box(ax, 0.185, 0.54, 0.13, 0.14, "变换 B", fc=SOFT[1], ec=BLUE, fs=8.0)
    arrow(ax, (0.145, 0.71), (0.178, 0.82), color=FAINT, lw=1.0)
    arrow(ax, (0.145, 0.71), (0.178, 0.61), color=FAINT, lw=1.0)
    box(ax, 0.355, 0.51, 0.11, 0.39, "编码器\n共享权重", fc="white", ec=MUTED, fs=8.2)
    arrow(ax, (0.318, 0.83), (0.352, 0.76), color=FAINT, lw=1.0)
    arrow(ax, (0.318, 0.61), (0.352, 0.64), color=FAINT, lw=1.0)
    ax.add_patch(Circle((0.525, 0.79), 0.032, facecolor=SOFT[3], edgecolor=PURPLE, lw=1.0, zorder=3))
    label(ax, 0.525, 0.79, r"$\mathbf{z}_i$", fs=8.2, color=PURPLE)
    ax.add_patch(Circle((0.525, 0.55), 0.032, facecolor=SOFT[3], edgecolor=PURPLE, lw=1.0, zorder=3))
    label(ax, 0.525, 0.55, r"$\mathbf{z}_j$", fs=8.2, color=PURPLE)
    arrow(ax, (0.468, 0.74), (0.492, 0.775), color=FAINT, lw=1.0)
    arrow(ax, (0.468, 0.67), (0.492, 0.575), color=FAINT, lw=1.0)

    # 相似度矩阵
    M = np.array([[1.0, 0.86, 0.2, 0.15],
                  [0.82, 1.0, 0.25, 0.1],
                  [0.2, 0.3, 1.0, 0.72],
                  [0.1, 0.22, 0.75, 1.0]])
    heat(ax, 0.62, 0.50, 0.20, 0.34, M, cmap="YlOrBr", vmin=0, vmax=1)
    grid(ax, 0.62, 0.50, 0.20, 0.34, 4, 4, color="white", lw=0.8)
    arrow(ax, (0.56, 0.67), (0.617, 0.67), color=FAINT, lw=1.0)
    label(ax, 0.72, 0.885, "批内相似度", fs=8.2, color=MUTED)
    label(ax, 0.72, 0.44, "对角块 拉近", fs=7.8, color=ACCENT)
    label(ax, 0.72, 0.385, "其余 推开", fs=7.8, color=MUTED)

    label(ax, 0.16, 0.42, "同一张图 两种外观", fs=8.0, color=BLUE)
    label(ax, 0.38, 0.40, "语义不变", fs=7.8, color=MUTED)
    frame_note(ax, "负样本 = 批内其他实例", 0.975, 0.14)
    save(fig, "07", "fig07-01")


def fig02():
    fig, ax = canvas(7.1, 3.0)
    for x0, ttl, col in ((0.01, "负样本", BLUE), (0.345, "预测器与停止梯度", GREEN),
                         (0.675, "统计约束", PURPLE)):
        ax.add_patch(Rectangle((x0, 0.08), 0.315, 0.78, facecolor="white",
                               edgecolor=GRID, lw=0.9, zorder=0))
        label(ax, x0 + 0.155, 0.795, ttl, fs=8.8, color=col, weight="bold")

    ax.add_patch(Circle((0.088, 0.58), 0.025, facecolor=SOFT[1], edgecolor=BLUE, lw=0.9, zorder=3))
    label(ax, 0.088, 0.58, r"$z_i$", fs=7.4, color=BLUE)
    ax.add_patch(Circle((0.183, 0.58), 0.025, facecolor=SOFT[1], edgecolor=BLUE, lw=0.9, zorder=3))
    label(ax, 0.183, 0.58, r"$z_j$", fs=7.4, color=BLUE)
    arrow(ax, (0.116, 0.58), (0.155, 0.58), color=ACCENT, lw=1.1, style="<|-|>", ms=6)
    label(ax, 0.135, 0.645, "拉近", fs=7.4, color=ACCENT)
    ax.add_patch(Circle((0.088, 0.27), 0.025, facecolor="white", edgecolor=FAINT, lw=0.9, zorder=3))
    label(ax, 0.088, 0.27, r"$z_k$", fs=7.4, color=MUTED)
    ax.add_patch(Circle((0.183, 0.27), 0.025, facecolor="white", edgecolor=FAINT, lw=0.9, zorder=3))
    label(ax, 0.183, 0.27, r"$z_l$", fs=7.4, color=MUTED)
    arrow(ax, (0.10, 0.545), (0.082, 0.305), color=PINK, lw=1.0, style="-|>", ms=6)
    arrow(ax, (0.171, 0.545), (0.189, 0.305), color=PINK, lw=1.0, style="-|>", ms=6)
    label(ax, 0.245, 0.42, "推开", fs=7.4, color=PINK, ha="left")
    label(ax, 0.155, 0.165, "负样本越多越稳", fs=7.4, color=MUTED)

    box(ax, 0.375, 0.56, 0.085, 0.13, "在线", fc=SOFT[2], ec=GREEN, fs=7.8)
    box(ax, 0.375, 0.30, 0.085, 0.13, "目标", fc=SOFT[2], ec=MUTED, fs=7.8, ls="--")
    box(ax, 0.495, 0.56, 0.075, 0.13, "预测器", fc="white", ec=GREEN, fs=7.6)
    arrow(ax, (0.462, 0.625), (0.492, 0.625), color=FAINT, lw=1.0)
    curve_arrow(ax, [(0.462, 0.365), (0.60, 0.365), (0.60, 0.48), (0.535, 0.55)],
                color=GREEN, lw=1.0, ms=6)
    label(ax, 0.525, 0.40, "拟合", fs=7.4, color=GREEN, ha="left")
    label(ax, 0.418, 0.245, "梯度到此为止", fs=7.2, color=PINK)
    label(ax, 0.46, 0.165, "不对称是防塌缩的关键", fs=7.2, color=MUTED)

    C = np.array([[1.0, 0.05, 0.1, 0.02],
                  [0.05, 1.0, 0.0, 0.08],
                  [0.1, 0.0, 1.0, 0.04],
                  [0.02, 0.08, 0.04, 1.0]])
    for i in range(4):
        for j in range(4):
            ax.add_patch(Rectangle((0.735 + j * 0.035, 0.33 + (3 - i) * 0.060), 0.035, 0.060,
                                   facecolor=PURPLE, alpha=0.08 + 0.85 * C[i][j],
                                   edgecolor="white", lw=1.2, zorder=3))
    label(ax, 0.805, 0.60, "维度间相关矩阵", fs=7.6, color=PURPLE)
    label(ax, 0.805, 0.265, "对角线撑住方差", fs=7.4, color=PURPLE)
    label(ax, 0.805, 0.205, "非对角压到零", fs=7.4, color=MUTED)
    save(fig, "07", "fig07-03")


def fig03():
    fig, ax = canvas(7.0, 2.8)
    for x0, ttl in ((0.01, "线性探针"), (0.345, "$k$ 近邻"), (0.675, "全量微调")):
        ax.add_patch(Rectangle((x0, 0.08), 0.315, 0.74, facecolor="white",
                               edgecolor=GRID, lw=0.9, zorder=0))
        label(ax, x0 + 0.155, 0.755, ttl, fs=8.8, color=INK, weight="bold")

    # 线性探针
    box(ax, 0.045, 0.36, 0.09, 0.24, "编码器", fc="white", ec=MUTED, fs=7.6, ls="--")
    box(ax, 0.175, 0.36, 0.09, 0.24, "线性头", fc=SOFT[0], ec=ACCENT, fs=7.6)
    arrow(ax, (0.137, 0.48), (0.172, 0.48), color=FAINT, lw=1.0)
    label(ax, 0.09, 0.645, "冻结", fs=7.2, color=MUTED)
    label(ax, 0.22, 0.645, "训练", fs=7.2, color=ACCENT)
    label(ax, 0.155, 0.25, "信息是否线性可读", fs=7.4, color=MUTED)

    # kNN
    box(ax, 0.38, 0.36, 0.09, 0.24, "编码器", fc="white", ec=MUTED, fs=7.6, ls="--")
    box(ax, 0.498, 0.375, 0.095, 0.21, "特征库", fc=SOFT[3], ec=PURPLE, fs=7.6)
    arrow(ax, (0.472, 0.48), (0.50, 0.48), color=FAINT, lw=1.0)
    label(ax, 0.425, 0.645, "冻结", fs=7.2, color=MUTED)
    label(ax, 0.49, 0.30, "按最近邻投票", fs=7.4, color=MUTED, ha="left")
    label(ax, 0.49, 0.24, "不训练任何参数", fs=7.4, color=MUTED, ha="left")

    # 全量微调
    box(ax, 0.71, 0.36, 0.09, 0.24, "编码器", fc=SOFT[3], ec=PURPLE, fs=7.6)
    box(ax, 0.84, 0.36, 0.085, 0.24, "头", fc=SOFT[3], ec=PURPLE, fs=7.6)
    arrow(ax, (0.802, 0.48), (0.837, 0.48), color=FAINT, lw=1.0)
    label(ax, 0.755, 0.645, "训练", fs=7.2, color=PURPLE)
    label(ax, 0.882, 0.645, "训练", fs=7.2, color=PURPLE)
    label(ax, 0.83, 0.25, "整体跟着任务走", fs=7.4, color=MUTED)
    save(fig, "07", "fig07-06")


# ---------- 以下为第二轮扩写新增 ----------

def _mi_bound(rho, Ns, M=40000, seed=0):
    rng = np.random.default_rng(seed)
    c = rng.normal(size=M)
    x = rho * c + np.sqrt(1 - rho ** 2) * rng.normal(size=M)
    logr = (-0.5 * (x - rho * c) ** 2 / (1 - rho ** 2)
            + 0.5 * x ** 2 - 0.5 * np.log(1 - rho ** 2))
    r = np.exp(np.clip(logr, -30, 30))
    I = -0.5 * np.log(1 - rho ** 2)
    out = []
    for N in Ns:
        L = np.mean(np.log1p((N - 1) / r))
        out.append(np.log(N - 1) - L)
    return I, np.array(out)


def fig_bound():
    """图 7-2 InfoNCE 下界随负样本数的变化（高斯变例实算）。"""
    Ns = np.unique(np.round(np.logspace(np.log10(2), np.log10(8192), 70)).astype(int))
    fig, ax = plt.subplots(figsize=(6.6, 3.2))
    for rho, col, nm in ((0.80, ACCENT, r"$\rho=0.8$"), (0.45, BLUE, r"$\rho=0.45$")):
        I, b = _mi_bound(rho, Ns, seed=int(rho * 100))
        ax.plot(Ns, b, color=col, lw=1.6, label=nm + " 的下界")
        ax.axhline(I, color=col, lw=1.0, ls="--", alpha=0.75)
    ax.set_xscale("log")
    ax.set_xlabel("负样本数 $N$（对数轴）", fontsize=9.2)
    ax.set_ylabel("下界估计（nat）", fontsize=9.2)
    ax.set_ylim(-0.95, 0.86)
    ax.axhline(0, color=FAINT, lw=0.7)
    ax.legend(loc="lower right", fontsize=8.2)
    label(ax, 2.3, -0.62, "下界为负", fs=7.6, color=MUTED, ha="left")
    label(ax, 9000, 0.635, "真实互信息（虚线）", fs=7.4, color=ACCENT, ha="right")
    clean(ax, grid=True)
    fig.text(0.99, 0.02, "虚线为真实互信息，闭式最优 critic", ha="right", va="bottom",
             fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "07", "fig07-02")


def fig_mask():
    """图 7-4 掩码比例的两头难处（示意）。"""
    r = np.linspace(0.02, 0.98, 400)
    interp = 1.0 / (1.0 + np.exp((r - 0.34) / 0.09))
    context = 1.0 / (1.0 + np.exp((r - 0.88) / 0.065))
    fig, ax = plt.subplots(figsize=(6.6, 3.0))
    ax.axvspan(0.52, 0.86, color=GRID, alpha=0.65, lw=0, zorder=0)
    ax.plot(r, interp, color=ACCENT, lw=1.7, label="靠邻域插值就能补对")
    ax.plot(r, context, color=BLUE, lw=1.7, label="剩下的上下文够确定内容")
    ax.axvline(0.75, color=GREEN, lw=1.2, ls=":")
    label(ax, 0.755, 0.94, "七成半", fs=8, color=GREEN, ha="left")
    label(ax, 0.69, 0.30, "有效区间", fs=8, color=MUTED)
    ax.annotate("", xy=(0.52, 0.20), xytext=(0.86, 0.20),
                arrowprops=dict(arrowstyle="<->", color=MUTED, lw=0.9))
    ax.set_xlabel("掩码比例", fontsize=9.2)
    ax.set_ylabel("相对程度", fontsize=9.2)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1.14)
    ax.set_yticks([])
    ax.legend(loc="lower left", fontsize=8.2)
    clean(ax, grid=False)
    fig.text(0.99, 0.02, "趋势示意，纵轴无绝对刻度", ha="right", va="bottom",
             fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "07", "fig07-04")


def fig_sigmoid():
    """图 7-5 两种损失对单个负样本的梯度权重（实算）。"""
    sim = np.linspace(-0.5, 1.0, 400)
    tau = 0.07
    fig, ax = plt.subplots(figsize=(6.6, 3.0))
    for N, ls in ((256, "-"), (65536, "--")):
        prob = np.exp(sim / tau) / (np.exp(sim / tau) + N - 1)
        ax.plot(sim, prob, color=ACCENT, lw=1.6, ls=ls, label="softmax  $N=%d$" % N)
    ax.plot(sim, 1.0 / (1.0 + np.exp(-sim / tau)), color=GREEN, lw=1.7,
            label="sigmoid 对判")
    ax.set_xlabel("负样本与锚点的余弦相似度", fontsize=9.2)
    ax.set_ylabel("分到的梯度权重", fontsize=9.2)
    ax.set_yscale("log")
    ax.set_ylim(1e-6, 4)
    ax.set_xlim(-0.5, 1.0)
    ax.legend(loc="lower right", fontsize=8.2)
    label(ax, -0.46, 1.9, "相似度接近零时两者差两个数量级", fs=7.6, color=MUTED, ha="left")
    clean(ax, grid=True)
    fig.text(0.99, 0.02, "温度取 0.07，纵轴取对数", ha="right", va="bottom",
             fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "07", "fig07-05")



fig01()
fig02()
fig_bound()
fig_mask()
fig_sigmoid()
fig03()
