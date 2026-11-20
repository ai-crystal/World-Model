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
    save(fig, "04", "fig04-02")


if __name__ == "__main__":
    fig01()
    fig02()
