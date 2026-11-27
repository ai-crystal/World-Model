# -*- coding: utf-8 -*-
"""第 10 章插图：加码顺序；最小实验闭环。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(6.7, 3.0)
    steps = [(0.04, 0.16, "最小三段式", "重建与单步预测跑通", BLUE),
             (0.27, 0.30, "换成 VAE", "潜空间连续、可采样", TEAL),
             (0.50, 0.44, "加随机项", "能表达不确定性", ACCENT),
             (0.73, 0.58, "接规划或策略", "端到端跑一次", PURPLE)]
    for x, y, name, sub, c in steps:
        ax.add_patch(Rectangle((x, y), 0.22, 0.13, facecolor="white", edgecolor=c, lw=1.2,
                               zorder=3))
        ax.plot([x, x + 0.22], [y, y], color=c, lw=2.4, zorder=4)
        label(ax, x + 0.11, y + 0.088, name, fs=8.4, color=c, weight="bold")
        label(ax, x + 0.11, y + 0.038, sub, fs=7.0, color=MUTED)
    for i in range(3):
        x0 = steps[i][0] + 0.22
        y0 = steps[i][1] + 0.10
        x1 = steps[i + 1][0]
        y1 = steps[i + 1][1] + 0.10
        arrow(ax, (x0 + 0.008, y0), (x1 - 0.008, y1), color=FAINT, lw=1.0, ms=8)
    label(ax, 0.50, 0.87, "每步只改一个部件，改完立刻评测", fs=8.2, color=MUTED)
    label(ax, 0.50, 0.07, "跳步是初学者最常见的错误", fs=7.6, color=FAINT)
    save(fig, "10", "fig10-01")


def fig02():
    fig, ax = canvas(6.2, 3.4)
    cx, cy, r = 0.48, 0.50, 0.26
    nodes = [(cx, cy + r, "采集数据", BLUE), (cx + r, cy, "训练模型", TEAL),
             (cx, cy - r, "分阶段评测", ACCENT), (cx - r, cy, "构造反例", PINK)]
    for x, y, t, c in nodes:
        ax.add_patch(Circle((x, y), 0.078, facecolor="white", edgecolor=c, lw=1.3, zorder=4))
        label(ax, x, y, t, fs=7.6, color=c)
    pts = [(cx, cy + r), (cx + r, cy), (cx, cy - r), (cx - r, cy)]
    for i in range(4):
        p0, p1 = pts[i], pts[(i + 1) % 4]
        arrow(ax, (p0[0] + (p1[0] - p0[0]) * 0.30, p0[1] + (p1[1] - p0[1]) * 0.30),
              (p0[0] + (p1[0] - p0[0]) * 0.70, p0[1] + (p1[1] - p0[1]) * 0.70),
              color=FAINT, lw=1.3, rad=-0.22, ms=9)
    label(ax, cx, cy + 0.02, "每轮\n只改一个变量", fs=8.2, color=MUTED)
    label(ax, 0.50, 0.045, "跑十轮，比读十篇论文更能建立直觉", fs=7.6, color=FAINT)
    save(fig, "10", "fig10-02")


def fig03():
    """六周计划的甘特图。"""
    fig, ax = canvas(7.4, 3.4)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    label(ax, 0.020, 0.955, "六周计划的四条工作线", fs=7.6, color=MUTED, ha="left")

    rows = ["数据与环境", "建模", "评测", "报告与反例"]
    yb = [0.74, 0.55, 0.36, 0.17]
    bars = {
        "数据与环境": [(1, 0.28, BLUE), (2, 0.18, BLUE), (3, 0.09, BLUE), (4, 0.09, BLUE), (5, 0.09, BLUE), (6, 0.09, BLUE)],
        "建模": [(2, 0.20, PURPLE), (3, 0.20, PURPLE), (4, 0.22, PURPLE), (5, 0.16, PURPLE)],
        "评测": [(2, 0.10, GREEN), (3, 0.18, GREEN), (4, 0.20, GREEN), (5, 0.22, GREEN), (6, 0.16, GREEN)],
        "报告与反例": [(1, 0.10, ACCENT), (6, 0.34, ACCENT)],
    }
    x0, w = 0.115, 0.126
    for name, y in zip(rows, yb):
        label(ax, 0.105, y, name, fs=8.0, ha="right")
        ax.plot([x0, x0 + 6 * w], [y - 0.075, y - 0.075], color=GRID, lw=0.8)
    for name, segs in bars.items():
        y = yb[rows.index(name)]
        for wk, frac, c in segs:
            ax.add_patch(Rectangle((x0 + (wk - 1) * w + 0.004, y - 0.030), w * frac, 0.060,
                                   facecolor=c, edgecolor="none", alpha=0.55, zorder=3))
    for wk in range(1, 7):
        label(ax, x0 + (wk - 0.5) * w, 0.865, f"第 {wk} 周", fs=7.4, color=MUTED)
        if wk > 1:
            ax.plot([x0 + (wk - 1) * w, x0 + (wk - 1) * w], [0.115, 0.845], color="#F3F4F6", lw=0.8)
    label(ax, 0.020, 0.055, "色块长度表示当周投入的相对比例，不代表工时绝对值。", fs=7.0, color=FAINT, ha="left")
    save(fig, "10", "fig10-03")


def fig04():
    """一次实验的产物结构。"""
    fig, ax = canvas(7.2, 3.3)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    NL = chr(10)

    box(ax, 0.035, 0.640, 0.165, 0.090, "configs/", fc="#EFF4FF", ec=BLUE, fs=8.2)
    box(ax, 0.035, 0.470, 0.165, 0.090, "data/", fc="#F0FDFA", ec=TEAL, fs=8.2)
    box(ax, 0.035, 0.300, 0.165, 0.090, "src/", fc="white", ec=INK, fs=8.2)
    label(ax, 0.035, 0.780, "输入只读", fs=7.2, color=MUTED, ha="left")

    # runs 容器
    ax.add_patch(Rectangle((0.265, 0.165), 0.320, 0.640, facecolor="#FDF7F1",
                           edgecolor=ACCENT, lw=1.0, zorder=2))
    label(ax, 0.425, 0.772, "runs/", fs=8.2, color=ACCENT)
    runs = [("2026-04-11-a", 0.598), ("2026-04-12-b", 0.418), ("2026-04-13-c", 0.238)]
    for name, y in runs:
        box(ax, 0.285, y, 0.280, 0.135, "", fc="white", ec="#E5E7EB", fs=7.2)
        label(ax, 0.300, y + 0.102, name, fs=7.4, color=INK, ha="left")
        label(ax, 0.300, y + 0.062, "配置快照 · 代码版本", fs=6.3, color=MUTED, ha="left")
        label(ax, 0.300, y + 0.028, "指标 · 图 · 权重", fs=6.3, color=MUTED, ha="left")

    box(ax, 0.660, 0.560, 0.210, 0.110, "报告卡", fc="#F5F3FF", ec=PURPLE, fs=8.2)
    box(ax, 0.660, 0.330, 0.210, 0.110, "对比与归档", fc="white", ec=INK, fs=8.0)
    label(ax, 0.765, 0.720, "从产物汇总", fs=7.2, color=PURPLE)

    arrow(ax, (0.202, 0.685), (0.262, 0.660), color=FAINT, lw=1.0, ms=7, rad=-0.05)
    arrow(ax, (0.202, 0.515), (0.262, 0.540), color=FAINT, lw=1.0, ms=7)
    arrow(ax, (0.202, 0.345), (0.262, 0.400), color=FAINT, lw=1.0, ms=7, rad=0.06)
    arrow(ax, (0.588, 0.615), (0.656, 0.615), color=PURPLE, lw=1.0, ms=7)
    arrow(ax, (0.588, 0.420), (0.656, 0.400), color=FAINT, lw=1.0, ms=7)
    arrow(ax, (0.765, 0.556), (0.765, 0.444), color=FAINT, lw=1.0, ms=7)

    label(ax, 0.030, 0.955, "只读的输入与可追的产物", fs=7.6, color=MUTED, ha="left")
    label(ax, 0.030, 0.090, "编号里带日期与后缀，便于排序与区分并行的多次运行。", fs=7.0, color=FAINT, ha="left")
    save(fig, "10", "fig10-04")


def fig05():
    """报告卡的版式。"""
    fig, ax = canvas(7.0, 3.5)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    ax.add_patch(Rectangle((0.030, 0.050), 0.940, 0.860, facecolor="white",
                           edgecolor="#D1D5DB", lw=0.9, zorder=1))
    label(ax, 0.050, 0.880, "实验报告卡", fs=8.6, color=INK, ha="left", weight="bold")
    ax.plot([0.030, 0.970], [0.855, 0.855], color=GRID, lw=0.9)

    # 配置
    box(ax, 0.050, 0.660, 0.400, 0.170, "", fc="#F9FAFB", ec="#D1D5DB", fs=7.2)
    label(ax, 0.066, 0.800, "配置与版本", fs=7.4, color=MUTED, ha="left")
    label(ax, 0.066, 0.748, "骨干 层数 潜维度 种子", fs=7.4, ha="left")
    label(ax, 0.066, 0.700, "数据版本 训练步数", fs=7.4, ha="left")

    # 对比
    box(ax, 0.520, 0.660, 0.430, 0.170, "", fc="#FFFBEB", ec="#D1D5DB", fs=7.2)
    label(ax, 0.536, 0.800, "与上一版对比", fs=7.4, color=MUTED, ha="left")
    label(ax, 0.536, 0.748, "单步 −3%　　十步 −1%", fs=7.4, ha="left")
    label(ax, 0.536, 0.700, "五十步 +6%　成功率 +2", fs=7.4, ha="left")

    # 分桶
    box(ax, 0.050, 0.360, 0.400, 0.260, "", fc="#F9FAFB", ec="#D1D5DB", fs=7.2)
    label(ax, 0.066, 0.585, "分桶指标", fs=7.4, color=MUTED, ha="left")
    buckets = [("简单", 0.82, 0.520), ("中等", 0.61, 0.455), ("困难", 0.24, 0.390)]
    for name, v, y in buckets:
        label(ax, 0.066, y, name, fs=7.2, ha="left")
        ax.add_patch(Rectangle((0.135, y - 0.016), 0.230 * v / 0.82, 0.032, facecolor=TEAL,
                               alpha=0.35, edgecolor="none", zorder=3))
        label(ax, 0.135 + 0.230 * v / 0.82 + 0.012, y, f"{v:.2f}", fs=7.0, ha="left", color=MUTED)

    # 曲线
    box(ax, 0.520, 0.360, 0.430, 0.260, "", fc="#F9FAFB", ec="#D1D5DB", fs=7.2)
    label(ax, 0.536, 0.585, "误差曲线与探针", fs=7.4, color=MUTED, ha="left")
    xs = np.linspace(0.560, 0.900, 40)
    ax.plot(xs, 0.420 + 0.090 * (xs - 0.560) / 0.340, color=GREEN, lw=1.1, zorder=3)
    ax.plot(xs, 0.400 + 0.145 * ((xs - 0.560) / 0.340) ** 1.8, color=ACCENT, lw=1.1, ls="--", zorder=3)
    ax.plot([0.560, 0.900], [0.395, 0.395], color=GRID, lw=0.8, zorder=2)
    label(ax, 0.900, 0.372, "步长", fs=6.4, color=FAINT, ha="right")

    # 探针
    box(ax, 0.050, 0.090, 0.900, 0.230, "", fc="#F5F3FF", ec="#D1D5DB", fs=7.2)
    label(ax, 0.066, 0.280, "探针结果", fs=7.4, color=MUTED, ha="left")
    label(ax, 0.066, 0.220, "动作敏感 通过　背景不变 通过　尺度外推 未通过", fs=7.4, ha="left")
    label(ax, 0.066, 0.155, "倒放测试 未通过　计数守恒 通过", fs=7.4, ha="left")

    label(ax, 0.030, 0.950, "版式固定，内容自动填", fs=7.4, color=MUTED, ha="left")
    save(fig, "10", "fig10-05")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
