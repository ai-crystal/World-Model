# -*- coding: utf-8 -*-
"""第 1 章插图：POMDP 交互图 + 三种状态粒度。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(6.9, 3.9)
    band(ax, 0.02, 0.58, 0.96, 0.38, "真实世界", fc="#F7F9FB",
         ec="#E2E8F0", tc=NAVY, fs=9.0)
    band(ax, 0.02, 0.05, 0.96, 0.40, "智能体内部", fc="#FDF8F3",
         ec="#EBDFCF", tc=ACCENT, fs=9.0)
    label(ax, 0.30, 0.925, "隐状态不可见，只能通过观测推断", fs=8.0, color=MUTED, ha="left")

    for x, name in ((0.17, r"$\mathbf{s}_t$"), (0.55, r"$\mathbf{s}_{t+1}$")):
        ax.add_patch(Ellipse((x, 0.755), 0.135, 0.15, facecolor="white",
                             edgecolor=NAVY, lw=1.2, zorder=3))
        label(ax, x, 0.755, name, fs=10.5, color=NAVY)
    arrow(ax, (0.242, 0.755), (0.478, 0.755), color=ACCENT, lw=1.4)
    label(ax, 0.36, 0.805, r"$\mathbf{a}_t$", fs=10, color=ACCENT)
    label(ax, 0.72, 0.755, r"$\cdots$", fs=14, color=FAINT)

    for x, name in ((0.17, r"$\mathbf{b}_t$"), (0.55, r"$\mathbf{b}_{t+1}$")):
        ax.add_patch(Ellipse((x, 0.245), 0.135, 0.15, facecolor="#EEF2FF",
                             edgecolor=PURPLE, lw=1.2, zorder=3))
        label(ax, x, 0.245, name, fs=10.5, color=PURPLE)
    arrow(ax, (0.242, 0.245), (0.478, 0.245), color=MUTED, lw=1.2)
    label(ax, 0.36, 0.185, "先预测", fs=8.2, color=MUTED)
    label(ax, 0.36, 0.125, "再校正", fs=8.2, color=MUTED)
    label(ax, 0.72, 0.245, r"$\cdots$", fs=14, color=FAINT)

    arrow(ax, (0.17, 0.678), (0.17, 0.325), color=BLUE, lw=1.3)
    label(ax, 0.152, 0.505, r"$\mathbf{o}_t$", fs=10, color=BLUE, ha="right")
    arrow(ax, (0.55, 0.678), (0.55, 0.325), color=BLUE, lw=1.3)
    label(ax, 0.568, 0.585, r"$\mathbf{o}_{t+1}$", fs=10, color=BLUE, ha="left")

    curve_arrow(ax, [(0.243, 0.295), (0.30, 0.295), (0.30, 0.60), (0.345, 0.695)],
                color=GREEN, lw=1.25, ms=9)
    label(ax, 0.318, 0.50, r"策略 $\pi(\mathbf{a}_t \mid \mathbf{b}_t)$", fs=8.6,
          color=GREEN, ha="left")

    frame_note(ax, "信念的递推只用到上一刻信念、动作与新观测", 0.975, 0.075)
    save(fig, "01", "fig01-01")


def fig02():
    fig, ax = canvas(7.0, 3.4)

    band(ax, 0.015, 0.09, 0.305, 0.84, "", fc="#FFFFFF", ec=GRID)
    label(ax, 0.1675, 0.865, "状态是画面", fs=9.6, color=NAVY, weight="bold")
    label(ax, 0.1675, 0.795, "信息最全，速度藏在帧差里", fs=7.8, color=MUTED)
    grid(ax, 0.055, 0.235, 0.225, 0.485, 6, 4, color="#E8EAED")
    patch_cells(ax, 0.055, 0.235, 0.225, 0.485, 6, 4, [(3, 1), (4, 1), (3, 2), (4, 2)],
                color=ACCENT, alpha=0.55)
    patch_cells(ax, 0.055, 0.235, 0.225, 0.485, 6, 4, [(2, 1), (3, 1), (2, 2), (3, 2)],
                color=BLUE, alpha=0.15)
    label(ax, 0.1675, 0.185, "橙为当前，蓝为上一帧", fs=7.6, color=MUTED)
    label(ax, 0.1675, 0.135, "再往前就没有了", fs=7.6, color=MUTED)

    band(ax, 0.345, 0.09, 0.30, 0.84, "", fc="#FFFFFF", ec=GRID)
    label(ax, 0.495, 0.865, "状态是潜向量", fs=9.6, color=PURPLE, weight="bold")
    label(ax, 0.495, 0.795, "维度固定，丢什么由训练决定", fs=7.8, color=MUTED)
    vals = [0.8, 0.3, 0.62, 0.15, 0.55, 0.72, 0.28, 0.45]
    for i, v in enumerate(vals):
        ax.add_patch(Rectangle((0.378 + i * 0.031, 0.36), 0.026, 0.30,
                               facecolor=PURPLE, alpha=0.22 + 0.68 * v,
                               edgecolor="white", lw=0.6, zorder=3))
    label(ax, 0.495, 0.295, r"$\mathbf{z}_t$", fs=10, color=PURPLE)
    label(ax, 0.495, 0.185, "同一套编码器复用在所有任务上", fs=7.6, color=MUTED)
    label(ax, 0.495, 0.135, "与决策无关的细节被压掉", fs=7.6, color=MUTED)

    band(ax, 0.675, 0.09, 0.31, 0.84, "", fc="#FFFFFF", ec=GRID)
    label(ax, 0.83, 0.865, "状态是物体与速度", fs=9.6, color=GREEN, weight="bold")
    label(ax, 0.83, 0.795, "物理量显式，样本效率高", fs=7.8, color=MUTED)
    box(ax, 0.695, 0.28, 0.27, 0.42, "", fc="#FAFAFA", ec="#D1D5DB")
    rows = [("方块", "位置 速度"), ("杯子", "位置 静止"), ("夹爪", "开合 位姿")]
    for i, (a, b) in enumerate(rows):
        yy = 0.605 - i * 0.13
        label(ax, 0.712, yy, a, fs=8.2, color=INK, ha="left")
        label(ax, 0.762, yy, b, fs=7.8, color=MUTED, ha="left")
    label(ax, 0.83, 0.185, "依赖感知先切对物体", fs=7.6, color=MUTED)
    label(ax, 0.83, 0.135, "漏检一个就全盘错", fs=7.6, color=MUTED)

    frame_note(ax, "三种粒度的信息量不同，够用的程度也不同", 0.985, 0.015)
    save(fig, "01", "fig01-02")


def fig03():
    """1.9 节信念递推的三步数值：先验与后验。"""
    fig, ax = plt.subplots(figsize=(6.2, 3.4))
    steps = ["第 1 帧\n观测 大", "第 2 帧\n观测 大", "第 3 帧\n观测 小"]
    prior = [0.450, 0.650, 0.726]
    post = [0.786, 0.893, 0.248]
    x = np.arange(3)
    w = 0.30
    ax.bar(x - w / 2 - 0.02, prior, width=w, color="#FBE3C8", edgecolor=ACCENT,
           linewidth=0.9, label="先验（预测之后）", zorder=3)
    ax.bar(x + w / 2 + 0.02, post, width=w, color="#C97B3C", edgecolor="#6B3410",
           linewidth=0.9, label="后验（校正之后）", zorder=3)
    for xi, pv, qv in zip(x, prior, post):
        ax.text(xi - w / 2 - 0.02, pv - 0.024, f"{pv:.3f}", ha="center", va="top",
                fontsize=8.4, color="#7A3E0C")
        ax.text(xi + w / 2 + 0.02, qv + 0.022, f"{qv:.3f}", ha="center", va="bottom",
                fontsize=8.4, color="#6B3410")
    ax.axhline(0.5, color=MUTED, lw=1.0, ls="--", zorder=2)
    ax.axhline(1 / 3, color=BLUE, lw=1.0, ls=":", zorder=2)
    ax.text(-0.75, 0.512, "初始 0.5", fontsize=8.0, color=MUTED, va="bottom", ha="left")
    ax.text(-0.75, 0.318, "不动点 1/3", fontsize=8.0, color=BLUE, va="top", ha="left")
    ax.set_xticks(x)
    ax.set_xticklabels(steps)
    ax.set_ylim(0, 1.0)
    ax.set_xlim(-0.80, 2.55)
    ax.set_ylabel("后验概率 P(在动)")
    clean(ax, grid=True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.30), ncol=2, fontsize=8.6,
              handlelength=1.3, columnspacing=1.8)
    plt.tight_layout()
    save(fig, "01", "fig01-03")


def fig04():
    """1.10 节式 (1.12)：速度估计精度随堆叠帧数变化。"""
    fig, ax = plt.subplots(figsize=(6.4, 3.5))
    k = np.arange(2, 17)
    delta = 0.033
    for sig, c, lab in ((0.001, GREEN, r"$\sigma=1$ 毫米"),
                        (0.002, ACCENT, r"$\sigma=2$ 毫米"),
                        (0.004, PINK, r"$\sigma=4$ 毫米")):
        sv = np.sqrt(2) * sig / ((k - 1) * delta)
        ax.semilogy(k, sv, marker="o", ms=3.4, lw=1.4, color=c, label=lab)
    ax.axhline(0.02, color=MUTED, lw=1.0, ls="--")
    ax.text(16.3, 0.021, "目标精度 0.02", fontsize=8.2, color=MUTED, ha="right", va="bottom")
    ax.axhline(0.2, color=SLATE, lw=1.0, ls=":")
    ax.text(16.3, 0.212, "方块运动速度 0.2", fontsize=8.2, color=SLATE, ha="right", va="bottom")
    ax.set_xlabel("堆叠帧数 $k$")
    ax.set_ylabel(r"速度估计标准差 $\sigma_v$ （米每秒）")
    ax.set_xlim(1.6, 16.4)
    ax.set_xticks([2, 4, 6, 8, 10, 12, 14, 16])
    clean(ax, grid=True)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.30), ncol=3, fontsize=8.6,
              handlelength=1.6, columnspacing=1.6)
    ax.text(0.015, 0.035, "按式 (1.12) 计算，帧间隔 33 毫秒", transform=ax.transAxes,
            fontsize=7.8, color=FAINT, ha="left", va="bottom")
    plt.tight_layout()
    save(fig, "01", "fig01-04")


def fig05():
    """1.10 节末尾：有限窗与指数衰减两种记忆权重。"""
    fig, axes = plt.subplots(2, 1, figsize=(6.4, 3.7), sharex=True)
    n = 16
    j = np.arange(n)
    w_rect = np.where(j < 4, 0.25, 0.0)
    axes[0].bar(j, w_rect, width=0.62, color="#F3D4B4", edgecolor=ACCENT, linewidth=0.8)
    axes[0].text(0.4, 0.30, r"堆叠 $k=4$ 帧：窗内等权，窗外直接断掉", fontsize=8.8,
                 color=ACCENT, ha="left", va="bottom")
    axes[0].set_ylim(0, 0.40)
    axes[0].set_ylabel("权重", fontsize=9)

    f = 0.9
    w_exp = (1 - f) * f ** j
    axes[1].bar(j, w_exp, width=0.62, color="#C7D2FE", edgecolor=PURPLE, linewidth=0.7)
    axes[1].text(6.6, 0.088, r"遗忘门 $f=0.9$：越旧越轻，但尾巴不断", fontsize=8.8,
                 color=PURPLE, ha="left", va="top")
    axes[1].set_ylim(0, 0.115)
    axes[1].set_ylabel("权重", fontsize=9)
    axes[1].set_xlabel("往回看的步数")

    for ax in axes:
        clean(ax, grid=True)
    axes[1].set_xticks(range(0, 16, 2))
    plt.tight_layout()
    save(fig, "01", "fig01-05")


fig01()
fig02()
fig03()
fig04()
fig05()

