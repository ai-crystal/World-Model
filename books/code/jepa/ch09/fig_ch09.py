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
    save(fig, "09", "fig09-04")


def fig3():
    """保距映射与维度不足时的压扁。"""
    fig, ax = canvas(7.2, 4.2)

    def tri(cx, cy, s, rot, squash=1.0, shear=0.0):
        pts = np.array([[0.0, 0.0], [1.0, 0.0], [0.35, 0.85]])
        pts = pts - pts.mean(axis=0)
        th = np.deg2rad(rot)
        R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
        pts = pts @ R.T
        pts[:, 1] = pts[:, 1] * squash
        pts[:, 0] = pts[:, 0] + shear * pts[:, 1]
        return np.stack([cx + s * pts[:, 0], cy + s * pts[:, 1]], axis=1)

    top = 0.735
    label(ax, 0.155, 0.945, "潜空间里的三个状态", fs=8.6, color=NAVY, weight="bold")
    label(ax, 0.475, 0.945, "编码器 A 的嵌入", fs=8.6, color=NAVY, weight="bold")
    label(ax, 0.795, 0.945, "编码器 B 的嵌入", fs=8.6, color=NAVY, weight="bold")

    for cx, rot, c in [(0.155, 0, INK), (0.475, 34, BLUE), (0.795, -21, PURPLE)]:
        P = tri(cx, top, 0.115, rot)
        ax.add_patch(Polygon(P, closed=True, facecolor="none", edgecolor=c, lw=1.4, zorder=3))
        ax.scatter(P[:, 0], P[:, 1], s=16, color=c, zorder=4)

    arrow(ax, (0.255, top), (0.375, top), color=FAINT, lw=1.0, shrinkA=2, shrinkB=2)
    arrow(ax, (0.575, top), (0.695, top), color=FAINT, lw=1.0, shrinkA=2, shrinkB=2)
    label(ax, 0.315, top - 0.055, "保距", fs=7.6, color=MUTED)
    label(ax, 0.635, top - 0.055, "保距", fs=7.6, color=MUTED)

    # 边长标注
    P0 = tri(0.155, top, 0.125, 0)
    cen = P0.mean(axis=0)
    for (i, j), t in [((0, 1), "1.00"), ((1, 2), "1.21"), ((2, 0), "1.03")]:
        mx, my = (P0[i] + P0[j]) / 2
        dx, dy = P0[j] - P0[i]
        n = np.array([-dy, dx]) / (np.hypot(dx, dy) + 1e-9)
        if np.dot(np.array([mx, my]) - cen, n) < 0:
            n = -n
        ax.text(mx + 0.034 * n[0], my + 0.034 * n[1], t, fontsize=7.2, color=MUTED,
                ha="center", va="center")

    # 下半：维度不足
    bot = 0.245
    label(ax, 0.155, 0.455, "维度不足时被压进不同子空间", fs=8.6, color=NAVY, weight="bold")
    for cx, rot, sq, sh, c in [(0.155, 0, 1.0, 0.0, INK),
                               (0.475, 34, 0.26, 0.10, BLUE),
                               (0.795, -21, 0.30, -0.18, PURPLE)]:
        P = tri(cx, bot, 0.115, rot, squash=sq, shear=sh)
        ax.add_patch(Polygon(P, closed=True, facecolor="none", edgecolor=c, lw=1.3,
                             zorder=3, alpha=0.9))
        ax.scatter(P[:, 0], P[:, 1], s=14, color=c, zorder=4)

    P1 = tri(0.475, bot, 0.115, 34, squash=0.26, shear=0.10)
    P2 = tri(0.795, bot, 0.115, -21, squash=0.30, shear=-0.18)
    ax.text(0.475, 0.115, "边长 1.21 被压成 0.94", fontsize=7.4, color=BLUE, ha="center")
    ax.text(0.795, 0.115, "边长 1.21 被压成 0.88", fontsize=7.4, color=PURPLE, ha="center")
    ax.plot([0.045, 0.945], [0.500, 0.500], color=GRID, lw=0.8)
    save(fig, "09", "fig09-02")


def fig4():
    """假设逐条放松之后的结论谱。"""
    fig, ax = canvas(7.2, 4.0)

    rows = [("观测映射可逆", "唯一到正交变换", "#1D4ED8"),
            ("动态近似线性", "数据流形上近似保距", "#3B82F6"),
            ("容量与样本充足", "误差按 $\\sigma\\sqrt{d/n}$ 衰减", "#93B4F5"),
            ("目标恰为预测误差", "只存在一个线性映射", "#C7D7F5")]

    y0 = 0.845
    dy = 0.205
    label(ax, 0.030, 0.955, "逐条放松的假设", fs=8.6, color=NAVY, weight="bold", ha="left")
    label(ax, 0.470, 0.955, "剩下的结论", fs=8.6, color=NAVY, weight="bold", ha="left")

    for i, (a, b, c) in enumerate(rows):
        y = y0 - i * dy
        box(ax, 0.030, y - 0.070, 0.330, 0.140, a, fc="white", ec=MUTED, fs=8.0, lw=1.0)
        box(ax, 0.470, y - 0.070, 0.375, 0.140, b, fc=c, ec="none", tc="white" if i < 2 else INK,
            fs=8.0)
        arrow(ax, (0.366, y), (0.464, y), color=FAINT, lw=1.0, shrinkA=2, shrinkB=2)
        if i:
            arrow(ax, (0.195, y + 0.128), (0.195, y + 0.075), color=FAINT, lw=0.9,
                  shrinkA=1, shrinkB=1)

    ax.text(0.958, 0.175, "结论逐级变软", fontsize=7.6, color=MUTED, ha="center", rotation=-90)
    save(fig, "09", "fig09-03")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
