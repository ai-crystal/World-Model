# -*- coding: utf-8 -*-
"""第 4 章插图：V-M-C 三段式；像素与潜空间的误差累积对比。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(6.8, 3.7)

    # 中心：潜状态
    ax.add_patch(Ellipse((0.50, 0.50), 0.105, 0.19, facecolor="#EEF2FF",
                         edgecolor=PURPLE, lw=1.3, zorder=4))
    label(ax, 0.50, 0.50, r"$\mathbf{z}_t$", fs=11, color=PURPLE)

    box(ax, 0.415, 0.775, 0.17, 0.11, "编码器 V", fc="white", ec=NAVY, fs=8.8)
    box(ax, 0.415, 0.115, 0.17, 0.11, "解码器", fc="white", ec=NAVY, fs=8.8)
    box(ax, 0.735, 0.445, 0.175, 0.11, "动态模型 M", fc="white", ec=ACCENT, fs=8.8)
    box(ax, 0.735, 0.745, 0.175, 0.105, "控制器 C", fc="white", ec=GREEN, fs=8.8)

    # 观测进出
    arrow(ax, (0.245, 0.830), (0.413, 0.830), color=NAVY, lw=1.2)
    label(ax, 0.315, 0.868, r"$\mathbf{x}_t$  画面", fs=8.6, color=INK)
    arrow(ax, (0.500, 0.772), (0.500, 0.598), color=NAVY, lw=1.2)
    label(ax, 0.512, 0.690, r"$\mathbf{z}_t$", fs=9, color=NAVY, ha="left")

    arrow(ax, (0.500, 0.402), (0.500, 0.228), color=NAVY, lw=1.2)
    arrow(ax, (0.588, 0.170), (0.672, 0.170), color=NAVY, lw=1.2)
    label(ax, 0.684, 0.170, r"$\hat{\mathbf{x}}_t$", fs=9.5, color=NAVY, ha="left")

    # 动态
    arrow(ax, (0.554, 0.500), (0.733, 0.500), color=ACCENT, lw=1.3)
    ax.add_patch(Ellipse((0.952, 0.50), 0.062, 0.115, facecolor="#FEF3EC",
                         edgecolor=ACCENT, lw=1.1, zorder=4))
    label(ax, 0.952, 0.395, r"$\mathbf{z}_{t+1}$", fs=8.6, color=ACCENT)
    arrow(ax, (0.911, 0.500), (0.919, 0.500), color=ACCENT, lw=1.1)

    # 控制器
    arrow(ax, (0.552, 0.535), (0.733, 0.760), color=GREEN, lw=1.2, rad=-0.18)
    arrow(ax, (0.822, 0.740), (0.822, 0.560), color=GREEN, lw=1.2)
    label(ax, 0.832, 0.640, r"$\mathbf{a}_t$", fs=9, color=GREEN, ha="left")

    label(ax, 0.50, 0.955, "三个网络分开训练：重建误差教编码器，预测误差教动态，想象回报教控制器", fs=8, color=MUTED)
    save(fig, "04", "fig04-01")


def fig02():
    fig, ax = plt.subplots(figsize=(6.6, 3.3))
    k = np.arange(0, 101)
    pix = 1.0 + 0.045 * k + 0.00035 * k ** 2
    lat = 1.0 + 0.012 * k + 0.00006 * k ** 2
    ax.plot(k, pix, color=PINK, lw=1.8, label="像素空间推演")
    ax.plot(k, lat, color=TEAL, lw=1.8, label="潜空间推演")
    ax.set_xlabel("推演步数 $k$", fontsize=9)
    ax.set_ylabel("相对预测误差（示意）", fontsize=9)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 12)
    clean(ax, grid=True)
    ax.legend(loc="upper left")
    save(fig, "04", "fig04-05")


def fig03():
    fig, ax = canvas(6.9, 3.7)

    box(ax, 0.030, 0.760, 0.170, 0.135, "上一步\nh, z 与动作 a", fc="white", ec=SLATE, fs=7.4)
    arrow(ax, (0.204, 0.828), (0.272, 0.828), color=SLATE, lw=1.1)

    ax.add_patch(Ellipse((0.325, 0.828), 0.105, 0.125, facecolor="#EEF2FF",
                         edgecolor=PURPLE, lw=1.3, zorder=4))
    label(ax, 0.325, 0.828, r"$\mathbf{h}_t$", fs=10.5, color=PURPLE)
    label(ax, 0.325, 0.738, "确定性", fs=7.2, color=MUTED)

    arrow(ax, (0.380, 0.800), (0.500, 0.752), color=ACCENT, lw=1.1)
    arrow(ax, (0.372, 0.760), (0.500, 0.505), color=ACCENT, lw=1.1)

    box(ax, 0.505, 0.665, 0.170, 0.120, "先验\n" + r"$p(\mathbf{z}_t\mid\mathbf{h}_t)$",
        fc="white", ec=ACCENT, fs=7.8)
    box(ax, 0.505, 0.415, 0.170, 0.120, "后验\n" + r"$q(\mathbf{z}_t\mid\mathbf{h}_t,\mathbf{o}_t)$",
        fc="white", ec=ACCENT, fs=7.4)

    box(ax, 0.300, 0.255, 0.120, 0.115, r"$\mathbf{o}_t$", fc="white", ec=NAVY, fs=9.4)
    arrow(ax, (0.424, 0.318), (0.502, 0.432), color=NAVY, lw=1.1)

    for cy, sub in ((0.725, "推演时用"), (0.475, "训练时用")):
        ax.add_patch(Ellipse((0.775, cy), 0.115, 0.120, facecolor="#FEF3EC",
                             edgecolor=ACCENT, lw=1.3, zorder=4))
        label(ax, 0.775, cy, r"$\mathbf{z}_t$", fs=10.5, color=ACCENT)
        label(ax, 0.845, cy, sub, fs=7.2, color=MUTED, ha="left")
    arrow(ax, (0.678, 0.725), (0.712, 0.725), color=ACCENT, lw=1.1)
    arrow(ax, (0.678, 0.475), (0.712, 0.475), color=ACCENT, lw=1.1)

    arrow(ax, (0.775, 0.660), (0.775, 0.545), color=INK, lw=1.2, style="<|-|>", ms=7)
    label(ax, 0.742, 0.596, "KL 项把它们拉近", fs=7.4, color=INK, ha="right")

    label(ax, 0.030, 0.120, "推演时没有观测，后验这条路断开，只能用先验；两者差太远，推演一开始就跑偏",
          fs=7.4, color=FAINT, ha="left")
    save(fig, "04", "fig04-02")


def fig04():
    fig, ax = plt.subplots(figsize=(6.4, 3.3))
    h = np.arange(1, 61)
    bias = 0.62 * np.exp(-h / 25.0)
    var = 0.0136 * h
    cost = 0.010 * h
    ax.plot(h, bias, color=BLUE, lw=1.7, label="回报估计的偏差")
    ax.plot(h, var, color=PINK, lw=1.7, label="回报估计的方差")
    ax.plot(h, bias + var, color=INK, lw=1.9, label="两者之和")
    ax.plot(h, cost, color=FAINT, lw=1.4, ls="--", label="计算成本")
    ax.set_xlabel("想象推演的步数 $H$", fontsize=9, color=MUTED)
    ax.set_ylabel("相对量（示意）", fontsize=9, color=MUTED)
    ax.set_xlim(1, 60)
    ax.set_ylim(0, 1.05)
    clean(ax, grid=True)
    ax.axvline(15, color=FAINT, lw=0.9, ls=":")
    ax.text(16, 0.97, "常见的取值", fontsize=7.4, color=FAINT, va="top")
    ax.legend(loc="upper left", fontsize=7.6)
    save(fig, "04", "fig04-03")


def fig05():
    fig, ax = canvas(6.8, 3.4)

    row1 = [("徒手打树", "木头"), ("工作台", "木板"), ("木镐", "木板 + 木棍"),
            ("采石头", "圆石"), ("石镐", "圆石 + 木棍")]
    row2 = [("挖铁矿", "需要石镐"), ("烧炼", "需要燃料"), ("铁镐", "铁 + 木棍"),
            ("钻石", "奖励只有一次")]
    w, gap = 0.155, 0.028
    y1, y2, hh = 0.700, 0.395, 0.140

    for i, (t, sub) in enumerate(row1):
        x = 0.030 + i * (w + gap)
        box(ax, x, y1, w, hh, "", fc="white", ec=INK, lw=1.1)
        label(ax, x + w / 2, y1 + 0.094, t, fs=8.2, color=INK)
        label(ax, x + w / 2, y1 + 0.038, sub, fs=7.0, color=MUTED)
        if i:
            arrow(ax, (x - gap, y1 + 0.070), (x - 0.004, y1 + 0.070), color=FAINT, lw=1.0)

    xs = [0.822, 0.624, 0.426, 0.228]
    for i, (t, sub) in enumerate(row2):
        x = xs[i]
        last = (t == "钻石")
        box(ax, x, y2, w, hh, "", fc="#FDF2F8" if last else "#EFF4FF",
            ec=PINK if last else BLUE, lw=1.3 if last else 1.1)
        label(ax, x + w / 2, y2 + 0.094, t, fs=8.2,
              color=PINK if last else BLUE, weight="bold" if last else "normal")
        label(ax, x + w / 2, y2 + 0.038, sub, fs=7.0, color=MUTED)
        if i:
            x_prev = xs[i - 1]
            arrow(ax, (x_prev - 0.004, y2 + 0.070), (x + w + 0.004, y2 + 0.070),
                  color=FAINT, lw=1.0)

    arrow(ax, (0.822 + w / 2, y1 - 0.004), (0.822 + w / 2, y2 + hh + 0.004),
          color=FAINT, lw=1.0)

    label(ax, 0.030, 0.930, "每一格都是一次资源转换，箭头表示前置条件", fs=7.6,
          color=MUTED, ha="left")
    label(ax, 0.030, 0.560, "第二行从右往左读", fs=7.2, color=FAINT, ha="left")
    label(ax, 0.030, 0.290, "中间任何一步预测错，后面的全部作废", fs=7.6, color=MUTED, ha="left")
    label(ax, 0.030, 0.220, "奖励只在最右端出现一次，其余全部是零", fs=7.6, color=MUTED, ha="left")
    save(fig, "04", "fig04-04")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
