# -*- coding: utf-8 -*-
"""第 5 章插图：三级归一化、一套配置跨域、技巧与失效模式。"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *


def fig01():
    fig, ax = canvas(7.2, 3.0)

    xs = [0.015, 0.211, 0.407, 0.603, 0.799]
    w = 0.158
    names = ["原始奖励\n$r_t$", "symlog\n压缩", "除以回报\n尺度", "双热\n编码", "损失"]
    ecs = [NAVY, PURPLE, BLUE, TEAL, INK]
    for x, n, c in zip(xs, names, ecs):
        box(ax, x, 0.500, w, 0.230, n, fc="white", ec=c, fs=8.2)
    for i in range(4):
        arrow(ax, (xs[i] + w + 0.002, 0.615), (xs[i + 1] - 0.004, 0.615), color=FAINT, lw=1.1)

    label(ax, 0.290, 0.810, "把量级差压掉", fs=8.2, color=MUTED)
    label(ax, 0.486, 0.810, "拉到单位尺度", fs=8.2, color=MUTED)
    label(ax, 0.682, 0.810, "变成分类目标", fs=8.2, color=MUTED)

    box(ax, 0.215, 0.115, 0.560, 0.170,
        "滑动统计　第 5 与第 95 百分位之差　下限取 1",
        fc="#FFFBEB", ec=ACCENT, fs=8.2)
    arrow(ax, (0.495, 0.290), (0.495, 0.495), color=ACCENT, lw=1.1, style="-|>", ls=(0, (4, 3)))
    label(ax, 0.520, 0.355, "同一把尺子", fs=7.8, color=ACCENT, ha="left")

    label(ax, 0.500, 0.930, "奖励、回报、价值都走同一条通路", fs=8.6, color=MUTED)
    frame_note(ax, "示意　三个量各自归一化后共享主干", y=0.02)
    save(fig, "05", "fig05-01")


def fig02():
    fig, ax = canvas(7.0, 3.2)

    box(ax, 0.330, 0.400, 0.340, 0.240,
        "同一套超参数\n推演长度　KL 目标\n熵比例　学习率",
        fc="#F0FDFA", ec=TEAL, fs=8.4)
    label(ax, 0.500, 0.720, "不做任务特定调整", fs=8.6, color=TEAL)

    doms = [
        (0.075, 0.720, "Atari\n离散按键"),
        (0.735, 0.720, "连续控制\n六维力矩"),
        (0.075, 0.140, "程序生成\n关卡布局"),
        (0.735, 0.140, "开放世界\n长链依赖"),
    ]
    for x, y, t in doms:
        box(ax, x, y, 0.190, 0.185, t, fc="white", ec=MUTED, fs=8.2)
    curve_arrow(ax, [(0.330, 0.600), (0.210, 0.600), (0.210, 0.760), (0.268, 0.800)],
                color=TEAL, lw=1.1, ms=8)
    curve_arrow(ax, [(0.670, 0.600), (0.790, 0.600), (0.790, 0.760), (0.732, 0.800)],
                color=TEAL, lw=1.1, ms=8)
    curve_arrow(ax, [(0.330, 0.440), (0.210, 0.440), (0.210, 0.290), (0.268, 0.250)],
                color=TEAL, lw=1.1, ms=8)
    curve_arrow(ax, [(0.670, 0.440), (0.790, 0.440), (0.790, 0.290), (0.732, 0.250)],
                color=TEAL, lw=1.1, ms=8)

    label(ax, 0.500, 0.075, "代价是每个域都接受一点让步　换来不再逐域调参", fs=8.2, color=MUTED)
    frame_note(ax, "示意　四个域只是举例", y=0.02)
    save(fig, "05", "fig05-02")


def fig03():
    fig, ax = canvas(7.2, 3.1)

    label(ax, 0.145, 0.930, "出现的故障", fs=8.6, color=MUTED, weight="bold")
    label(ax, 0.560, 0.930, "对应的处理", fs=8.6, color=MUTED, weight="bold")
    ax.plot([0.03, 0.97], [0.895, 0.895], color="#D1D5DB", lw=0.9)

    rows = [
        ("奖励量级跨几个数量级", "symlog + 双热编码"),
        ("回报随时间漂移", "百分位归一化"),
        ("先验与后验互相拉扯", "KL 平衡 + 自由比特"),
        ("KL 目标随域变化", "反馈控制调系数"),
        ("策略过早确定", "百分之一的熵正则"),
        ("深层梯度不稳", "层归一化与 RMS 归一化"),
    ]
    ys = np.linspace(0.780, 0.170, len(rows))
    for i, ((a, b), y) in enumerate(zip(rows, ys)):
        if i % 2 == 0:
            band(ax, 0.03, y - 0.052, 0.94, 0.104, "", fc="#FCFCFD")
        label(ax, 0.045, y, a, fs=8.2, ha="left")
        arrow(ax, (0.345, y), (0.395, y), color=FAINT, lw=1.0, ms=7)
        label(ax, 0.420, y, b, fs=8.2, ha="left", color=INK)

    label(ax, 0.500, 0.075, "每一项都对应一个具体故障　没有一项是新结构", fs=8.2, color=MUTED)
    frame_note(ax, "技巧与问题的对应关系", y=0.02)
    save(fig, "05", "fig05-05")


def fig04():
    """回报分位带随训练移动，归一化尺度跟着走。"""
    import numpy as np
    rng = np.random.default_rng(5)
    fig, ax = new(6.6, 3.2)
    clean(ax, grid=True)
    steps = np.linspace(0, 1, 400)
    level = 1.0 - np.exp(-3.2 * steps)
    center = 42 * level
    width = 7.0 + 46 * level
    lo = center - 0.42 * width
    hi = center + 0.58 * width
    ax.fill_between(steps, lo, hi, color=BLUE, alpha=0.14, zorder=2)
    ax.plot(steps, center, color=BLUE, lw=1.5, zorder=4)
    ax.plot(steps, hi - lo, color=ACCENT, lw=1.6, ls=(0, (5, 3)), zorder=4)

    ax.text(0.62, 78, r"$\mathrm{Per}_{95}-\mathrm{Per}_{5}$", fontsize=8.8,
            color=ACCENT, va="bottom")
    ax.text(0.63, 24, "中位回报", fontsize=8.6, color=BLUE)
    ax.annotate("早期尺度小\n梯度被放大", xy=(0.07, 6), xytext=(0.30, 13),
                fontsize=8.2, color=MUTED, va="bottom",
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.8, shrinkA=2,
                                shrinkB=3))

    ax.set_xlim(0, 1); ax.set_ylim(0, 100)
    ax.set_xlabel("训练进度（归一化）", fontsize=9.4)
    ax.set_ylabel("回报", fontsize=9.4)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xticklabels(["0", "0.25", "0.5", "0.75", "1"])
    ax.set_axisbelow(True)
    ax.text(0.99, 0.03, "示意　阴影为 $5$ 到 $95$ 百分位区间", fontsize=8.0,
            color=FAINT, ha="right", va="bottom", transform=ax.transAxes)
    save(fig, "05", "fig05-03")


def fig05():
    """三种聚合方式在一组偏态分数上的差别。"""
    import numpy as np
    fig, ax = new(6.6, 3.2)
    clean(ax, grid=True)
    scores = np.array([0.21, 0.24, 0.28, 0.31, 0.33, 0.36, 0.38, 0.42,
                       1.55, 1.92])
    mean = scores.mean()
    med = np.median(scores)
    iqm = np.sort(scores)[2:-2].mean()

    ax.hist(scores, bins=np.arange(0, 2.1, 0.15), color=SLATE, alpha=0.35,
            edgecolor="white", zorder=2)
    for x, c, ls, name, yy in [(mean, ACCENT, "-", "均值", 0.93),
                               (iqm, TEAL, (0, (5, 3)), "截尾均值", 0.78),
                               (med, BLUE, (0, (3, 2)), "中位数", 0.63)]:
        ax.axvline(x, color=c, lw=1.5, ls=ls, zorder=3)
        ax.text(x + 0.03, yy * 8.6, "%s %.2f" % (name, x), fontsize=8.6, color=c,
                va="center")
    ax.set_xlim(0, 2.05); ax.set_ylim(0, 9.2)
    ax.set_xlabel("人类归一化分数", fontsize=9.4)
    ax.set_ylabel("任务数", fontsize=9.4)
    ax.set_xticks([0, 0.5, 1.0, 1.5, 2.0])
    ax.set_axisbelow(True)
    ax.text(0.98, 0.97, "示意　十个任务，两个落在右尾", fontsize=8.0,
            color=FAINT, ha="right", va="top", transform=ax.transAxes)
    save(fig, "05", "fig05-04")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
