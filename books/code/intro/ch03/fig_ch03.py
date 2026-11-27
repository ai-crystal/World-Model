# -*- coding: utf-8 -*-
"""第 3 章插图：模型预测控制循环；两段时间线。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(6.7, 3.2)

    box(ax, 0.08, 0.62, 0.20, 0.16, "状态估计", fc="white", ec=NAVY, fs=9)
    box(ax, 0.40, 0.62, 0.22, 0.16, "模型预测", fc="white", ec=ACCENT, fs=9)
    box(ax, 0.72, 0.62, 0.20, 0.16, "滚动优化", fc="white", ec=GREEN, fs=9)
    box(ax, 0.40, 0.18, 0.22, 0.14, "真实系统", fc="#F7F9FB", ec=NAVY, fs=9)

    arrow(ax, (0.283, 0.70), (0.396, 0.70), color=MUTED, lw=1.2)
    arrow(ax, (0.623, 0.70), (0.716, 0.70), color=MUTED, lw=1.2)
    curve_arrow(ax, [(0.82, 0.615), (0.82, 0.25), (0.625, 0.25)], color=GREEN, lw=1.2)
    label(ax, 0.862, 0.42, "只执行第一步", fs=7.6, color=GREEN, ha="left")
    curve_arrow(ax, [(0.396, 0.25), (0.20, 0.25), (0.18, 0.615)], color=NAVY, lw=1.2)
    label(ax, 0.158, 0.42, "新观测", fs=7.6, color=NAVY, ha="right")

    label(ax, 0.51, 0.90, "每一步都重新估计、重新预测、重新优化", fs=8.2, color=MUTED)
    for i in range(7):
        x = 0.30 + i * 0.055
        ax.plot([x, x], [0.44, 0.475], color=FAINT, lw=0.8, zorder=2)
    ax.plot([0.30, 0.635], [0.44, 0.44], color=FAINT, lw=0.9, zorder=2)
    label(ax, 0.468, 0.405, "预测时域 $H$ 步", fs=7.5, color=FAINT)
    save(fig, "03", "fig03-01")


def fig02():
    """1960–2011：控制与早期强化学习，事件稀疏，横轴可读。"""
    fig, ax = canvas(6.9, 2.4)
    lo, hi = 1955, 2015
    x0, x1, y = 0.075, 0.97, 0.46
    label(ax, 0.02, 0.94, "控制与强化学习：从写方程到学模型", fs=9.2, color=NAVY,
          ha="left", weight="bold")

    for yr in range(1960, 2016, 10):
        x = x0 + (x1 - x0) * (yr - lo) / (hi - lo)
        ax.plot([x, x], [y - 0.022, y + 0.022], color="#D1D5DB", lw=0.8, zorder=1)
        label(ax, x, y - 0.10, str(yr), fs=7.4, color=MUTED)
    ax.plot([x0, x1], [y, y], color="#9CA3AF", lw=1.0, zorder=2)

    items = [(1960, "卡尔曼滤波", NAVY, 1), (1970, "好的调节器必须是模型", NAVY, -1),
             (1982, "模型预测控制走向工业", NAVY, 1), (1991, "Dyna 虚拟经验", TEAL, -1),
             (2011, "PILCO 概率动力学", TEAL, 1)]
    for yr, txt, c, side in items:
        x = x0 + (x1 - x0) * (yr - lo) / (hi - lo)
        yy = y + side * 0.13
        ax.plot([x, x], [y, yy], color=c, lw=0.9, alpha=0.6, zorder=2)
        ax.scatter([x], [y], s=42, color=c, edgecolor="white", linewidth=1.0, zorder=4)
        label(ax, x, yy + (0.03 if side > 0 else -0.03), "%d\n%s" % (yr, txt), fs=7.5,
              color=INK, va="bottom" if side > 0 else "top")
    save(fig, "03", "fig03-05")


def fig03():
    """2013–2026：事件密集，改成竖排时间线，每行一条。"""
    fig, ax = canvas(6.9, 4.3)
    label(ax, 0.03, 0.96, "生成与表征：从像素到潜空间，再到表征", fs=9.4, color=PINK,
          ha="left", weight="bold")

    items = [
        (2014, "VAE 与 GAN 把生成变成可训练的问题", PINK),
        (2018, "World Models 用潜空间做控制", TEAL),
        (2019, "PlaNet 直接在潜空间里规划", TEAL),
        (2020, "Dreamer 与 MuZero 把学习与搜索接上", TEAL),
        (2022, "扩散进入视频；JEPA 路线图提出", PINK),
        (2024, "Sora 与 Genie 把视频生成推上台面", PINK),
        (2025, "V-JEPA 2 与可交互世界生成", PURPLE),
        (2026, "空间智能从概念走向基准与产品", GOLD),
    ]
    axis_x = 0.215
    top, bot = 0.86, 0.14
    ax.plot([axis_x, axis_x], [bot - 0.02, top + 0.03], color="#D1D5DB", lw=1.1, zorder=1)
    n = len(items)
    for i, (yr, txt, c) in enumerate(items):
        yy = top - i * (top - bot) / (n - 1)
        ax.scatter([axis_x], [yy], s=52, color=c, edgecolor="white", linewidth=1.1, zorder=4)
        label(ax, axis_x - 0.018, yy, str(yr), fs=8.4, color=c, ha="right", weight="bold")
        label(ax, axis_x + 0.022, yy, txt, fs=7.8, color=INK, ha="left")
    label(ax, 0.03, 0.055, "各条之间按年份排列，间距不代表时间比例", fs=7.2, color=FAINT,
          ha="left")
    save(fig, "03", "fig03-06")


def fig04():
    fig = plt.figure(figsize=(6.9, 3.9))
    ax = fig.add_axes([0.02, 0.360, 0.96, 0.740])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    stages = [
        (0.035, "观测", "卫星、探空、地面站", BLUE),
        (0.265, "数据同化", "背景 + 增益 × 新息", NAVY),
        (0.520, "模式积分", "方程往前推", ACCENT),
        (0.775, "预报场", "未来若干天的场", GREEN),
    ]
    for x, t, sub, c in stages:
        box(ax, x, 0.560, 0.190, 0.230, "", fc="white", ec=c, lw=1.2)
        label(ax, x + 0.095, 0.712, t, fs=9.0, color=c)
        label(ax, x + 0.095, 0.625, sub, fs=6.9, color=MUTED)
    for x in (0.228, 0.458, 0.713):
        arrow(ax, (x + 0.002, 0.675), (x + 0.034, 0.675), color=FAINT, lw=1.0)
    curve_arrow(ax, [(0.870, 0.556), (0.870, 0.430), (0.130, 0.430), (0.130, 0.556)],
                color=BLUE, lw=1.1, ls="--", ms=8)
    label(ax, 0.500, 0.362, "下一时刻的新观测再进来，循环重来", fs=7.4, color=BLUE)

    ax2 = fig.add_axes([0.105, 0.085, 0.860, 0.420])
    t = np.linspace(0, 14, 240)
    e1 = 0.02 * np.exp(t / 1.60)
    e2 = 0.08 * np.exp(t / 1.60)
    ax2.plot(t, e1, color=TEAL, lw=1.8, label="初始误差小")
    ax2.plot(t, e2, color=PINK, lw=1.8, label="初始误差大")
    ax2.axhline(1.0, color=FAINT, lw=0.9, ls=":")
    ax2.text(13.8, 1.09, "可用阈值", fontsize=7.2, color=FAINT, ha="right", va="bottom")
    for e, c in ((e1, TEAL), (e2, PINK)):
        idx = np.argmax(e > 1.0)
        if 0 < idx < len(t):
            ax2.plot([t[idx]] * 2, [0.012, 1.0], color=c, lw=0.8, ls="--")
    ax2.set_xlabel("预报时长（天）", fontsize=8.6, color=MUTED)
    ax2.set_ylabel("误差（对数尺度）", fontsize=8.6, color=MUTED)
    ax2.set_xlim(0, 14)
    ax2.set_yscale("log")
    ax2.set_ylim(0.012, 6.0)
    ax2.set_yticks([0.02, 0.1, 1.0])
    ax2.set_yticklabels(["0.02", "0.1", "1"], fontsize=7.6)
    clean(ax2, grid=False)
    ax2.legend(loc="upper left", fontsize=7.6)
    save(fig, "03", "fig03-02")


def fig05():
    fig, ax = plt.subplots(figsize=(6.3, 3.3))
    p = np.linspace(0, 1, 300)
    saved = 0.85 * (1 - np.exp(-3.2 * p))
    loss = 0.80 * np.exp(-3.0 * p) + 0.02
    ax.plot(p, saved, color=BLUE, lw=1.9, label="模型省下的真实交互成本")
    ax.plot(p, loss, color=PINK, lw=1.9, label="模型误差带来的决策损失")
    idx = np.argmin(np.abs(saved - loss))
    xc = p[idx]
    ax.plot([xc], [saved[idx]], "o", color=INK, ms=5.5, zorder=5)
    ax.axvline(xc, color=FAINT, lw=0.9, ls="--")
    ax.annotate("交叉点左侧：用模型不划算\n交叉点右侧：用模型才划算",
                xy=(xc, saved[idx]), xytext=(xc + 0.16, 0.30),
                fontsize=7.6, color=MUTED,
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.9,
                                shrinkA=6, shrinkB=6))
    ax.set_xlabel("模型精度　→", fontsize=9, color=MUTED)
    ax.set_ylabel("成本（示意）", fontsize=9, color=MUTED)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1.02)
    ax.set_xticks([])
    ax.set_yticks([])
    clean(ax, grid=False)
    ax.legend(loc="upper center", fontsize=8)
    save(fig, "03", "fig03-03")


def fig06():
    fig, ax = canvas(7.0, 3.3)

    cols = [
        (0.030, "要不要显式建模型", "奖励足够就够", "样本效率太低，必须有显式模型",
         "无模型能否追平样本效率"),
        (0.355, "规模还是结构", "苦涩的教训", "结构是数据的替代品",
         "数据无限与数据稀缺要分开看"),
        (0.680, "预测像素还是表征", "像素不丢信息", "大部分细节与任务无关",
         "同一下游任务上的样本与泛化"),
    ]
    for x, title, a, b, ev in cols:
        label(ax, x + 0.145, 0.905, title, fs=9.0, color=INK, weight="bold")
        box(ax, x, 0.680, 0.290, 0.145, a, fc="#FDF8F3", ec=ACCENT, fs=7.8)
        box(ax, x, 0.470, 0.290, 0.145, b, fc="#EFF4FF", ec=BLUE, fs=7.8)
        ax.plot([x + 0.020, x + 0.270], [0.420, 0.420], color=GRID, lw=1.0)
        label(ax, x + 0.145, 0.370, "判据", fs=7.4, color=MUTED)
        label(ax, x + 0.145, 0.300, ev, fs=7.4, color=INK)
    label(ax, 0.030, 0.170, "三列的共同点：看起来是理念之争，拆开都是资源约束之争", fs=7.6,
          color=MUTED, ha="left")
    save(fig, "03", "fig03-04")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
    fig06()
