# -*- coding: utf-8 -*-
"""第 9 章插图：两个表征空间差一个旋转 / 定理的适用范围。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig1():
    fig, ax = canvas(7.0, 3.0)
    rng = np.random.default_rng(21)
    bases = np.array([[-1.6, 0.8], [1.2, 1.4], [1.6, -1.0], [-1.0, -1.5]])
    colors = [BLUE, GREEN, ACCENT, PURPLE]
    pts = []
    for b in bases:
        p = b + rng.normal(0, 0.30, (22, 2))
        pts.append(p)

    sx, sy = 0.052, 0.052 * 7.0 / 3.0

    def draw(cx, cy, rot):
        th = np.deg2rad(rot)
        R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
        for p, c in zip(pts, colors):
            q = p @ R.T
            ax.scatter(cx + sx * q[:, 0], cy + sy * q[:, 1], s=9, color=c, alpha=0.75,
                       linewidths=0, zorder=3)

    draw(0.195, 0.520, 0)
    draw(0.720, 0.520, 37)

    label(ax, 0.195, 0.905, "编码器 A 的特征空间", fs=9.0, color=NAVY, weight="bold")
    label(ax, 0.720, 0.905, "编码器 B 的特征空间", fs=9.0, color=NAVY, weight="bold")

    arrow(ax, (0.440, 0.520), (0.510, 0.520), color=FAINT, lw=1.2, shrinkA=1, shrinkB=1)
    label(ax, 0.475, 0.565, "线性映射", fs=8.2, color=MUTED)
    label(ax, 0.475, 0.455, "只剩一个旋转", fs=8.2, color=ACCENT)

    save(fig, "09", "fig09-01")


def fig2():
    fig, ax = canvas(5.6, 5.0)
    center = (0.50, 0.50)
    k = 5.6 / 5.0
    rings = [(0.105, "#EFF4FF", BLUE, "同一模态　同一任务　同分布"),
             (0.195, "#F5F3FF", PURPLE, "同一模态　不同任务"),
             (0.275, "#FDF2E9", GOLD, "跨模态"),
             (0.345, "#F9FAFB", SLATE, "分布外")]
    for r, fc, ec, lab in reversed(rings):
        ax.add_patch(Ellipse(center, 2 * r, 2 * r * k, facecolor=fc, edgecolor=ec,
                             lw=0.9, zorder=2))
    for r, fc, ec, lab in rings:
        label(ax, center[0], center[1] + r * k + 0.035, lab, fs=8.2, color=ec)
    label(ax, center[0], center[1], "定理成立", fs=8.8, color=BLUE, weight="bold")

    ax.annotate("", xy=(0.50, 0.975), xytext=(0.50, 0.905),
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=1.0))
    label(ax, 0.50, 0.030, "越往外，假设越弱，结论越软", fs=8.4, color=MUTED)
    save(fig, "09", "fig09-02")


if __name__ == "__main__":
    fig1()
    fig2()
