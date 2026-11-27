# -*- coding: utf-8 -*-
"""第 8 章插图：四类用途；数据飞轮。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(6.9, 3.4)
    items = [
        (0.045, 0.55, "规划", "要快要准\n能处理不确定性", BLUE),
        (0.505, 0.55, "合成数据", "要真要多\n分布覆盖长尾", ACCENT),
        (0.045, 0.18, "训练场", "要稳要可控\n任务相关维度准", GREEN),
        (0.505, 0.18, "内容创作", "要好看可编辑\n物理精度次要", PINK),
    ]
    for x, y, name, req, c in items:
        box(ax, x, y, 0.44, 0.26, "", fc="white", ec=c, lw=1.2)
        label(ax, x + 0.028, y + 0.185, name, fs=9.6, color=c, weight="bold", ha="left")
        label(ax, x + 0.028, y + 0.085, req, fs=7.6, color=MUTED, ha="left")
    label(ax, 0.50, 0.925, "同一个模型很难同时满足四组要求", fs=8.4, color=MUTED)
    save(fig, "08", "fig08-01")


def fig02():
    fig, ax = canvas(6.3, 3.5)
    cx, cy, r = 0.50, 0.50, 0.27
    nodes = [(cx, cy + r, "生成场景", ACCENT), (cx + r, cy, "训练策略", GREEN),
             (cx, cy - r, "真实执行", NAVY), (cx - r, cy, "采集数据", BLUE)]
    for x, y, t, c in nodes:
        ax.add_patch(Circle((x, y), 0.075, facecolor="white", edgecolor=c, lw=1.3, zorder=4))
        label(ax, x, y, t, fs=7.8, color=c)
    pts = [(cx, cy + r), (cx + r, cy), (cx, cy - r), (cx - r, cy)]
    for i in range(4):
        p0, p1 = pts[i], pts[(i + 1) % 4]
        arrow(ax, (p0[0] + (p1[0] - p0[0]) * 0.28, p0[1] + (p1[1] - p0[1]) * 0.28),
              (p0[0] + (p1[0] - p0[0]) * 0.72, p0[1] + (p1[1] - p0[1]) * 0.72),
              color=FAINT, lw=1.3, rad=-0.22, ms=9)
    label(ax, cx, cy + 0.02, "数据\n飞轮", fs=9.2, color=MUTED)
    label(ax, 0.50, 0.075, "卡住的地方通常是最后一环", fs=7.8, color=FAINT)
    save(fig, "08", "fig08-02")


def fig03():
    """规划流水线的五个环节与回流。"""
    fig, ax = canvas(7.4, 3.2)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    NL = chr(10)
    names = [("状态估计", 0.10, BLUE, "状态误差" + NL + "延迟"),
             ("候选生成", 0.31, PURPLE, "最优候选回报"),
             ("推演", 0.52, ACCENT, "多步误差"),
             ("打分", 0.71, GREEN, "秩相关"),
             ("执行", 0.89, INK, "成功率" + NL + "抖动")]
    for t, x, c, _ in names:
        box(ax, x - 0.070, 0.60, 0.140, 0.150, t, fc="white", ec=c, fs=8.4)
    for i in range(len(names) - 1):
        arrow(ax, (names[i][1] + 0.072, 0.675), (names[i + 1][1] - 0.072, 0.675),
              color=FAINT, lw=1.1, ms=7)

    for yy in (0.725, 0.675, 0.625):
        ax.plot([0.382, 0.444], [yy, yy], color=PURPLE, lw=0.9, alpha=0.5, zorder=2)
    label(ax, 0.412, 0.775, "若干候选", fs=6.8, color=PURPLE)

    for t, x, c, m in names:
        label(ax, x, 0.560, m, fs=6.9, color=MUTED, va="top")

    curve_arrow(ax, [(0.890, 0.598), (0.890, 0.20), (0.012, 0.20), (0.012, 0.675), (0.026, 0.675)],
                color=ACCENT, lw=1.0, ms=7)
    label(ax, 0.495, 0.238, "执行一步后重新观测", fs=7.2, color=ACCENT)
    label(ax, 0.100, 0.815, "观测", fs=7.4, color=MUTED)
    label(ax, 0.890, 0.815, "动作", fs=7.4, color=MUTED)
    label(ax, 0.50, 0.905, "中间量与最终指标分开看，出问题时才分得清是哪一环", fs=7.6, color=MUTED)
    save(fig, "08", "fig08-03")


def fig04():
    """合成数据流水线与四道闸门。"""
    fig, ax = canvas(7.2, 3.8)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    rows = [("需求参数化", None), ("生成", None),
            ("闸一 物理合法性", "回查生成器"), ("闸二 分布覆盖", "调条件与采样"),
            ("闸三 真实感", "降低混入比例"), ("闸四 下游增益", "整批弃用"),
            ("入库", None)]
    y0, pitch, h = 0.915, 0.127, 0.082
    for i, (t, act) in enumerate(rows):
        y = y0 - i * pitch
        c = ACCENT if 2 <= i <= 5 else (TEAL if i == 6 else INK)
        box(ax, 0.245, y - h / 2, 0.300, h, t, fc="white", ec=c, fs=8.0)
        if act:
            arrow(ax, (0.548, y), (0.632, y), color=PINK, lw=0.9, ms=6, ls="--")
            label(ax, 0.642, y, act, fs=7.2, color=PINK, ha="left")
        if i < len(rows) - 1:
            arrow(ax, (0.395, y - h / 2 - 0.003), (0.395, y - pitch + h / 2 + 0.003),
                  color=FAINT, lw=1.0, ms=7)

    brace_v(ax, 0.232, y0 - 5 * pitch - h / 2, y0 - 2 * pitch + h / 2, "", color=FAINT)
    label(ax, 0.198, (y0 - 2 * pitch + y0 - 5 * pitch) / 2, "越往后越贵", fs=7.2,
          color=MUTED, rot=90, ha="center")
    label(ax, 0.870, 0.985, "每批留生成记录", fs=6.8, color=FAINT, ha="right", va="top")
    label(ax, 0.870, 0.940, "版本 条件 种子", fs=6.8, color=FAINT, ha="right", va="top")
    save(fig, "08", "fig08-04")


def fig05():
    """立项判断的顺序。"""
    fig, ax = canvas(7.0, 3.6)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    qs = ["数据缺口存在吗", "错误可察可补吗", "需求半年内稳吗", "延迟装得下吗"]
    whys = ["边际收益低", "后果不可逆", "训练周期长", "单次前向超预算"]
    centers = [0.905, 0.715, 0.525, 0.335]

    for q, y, why in zip(qs, centers, whys):
        box(ax, 0.045, y - 0.045, 0.300, 0.090, q, fc="white", ec=NAVY, fs=8.4)
        arrow(ax, (0.352, y), (0.470, y), color=PINK, lw=1.0, ms=7)
        label(ax, (0.445 + 0.028) * 0.5 + 0.222, y + 0.035, "否", fs=7.0, color=PINK)
        label(ax, 0.482, y, why, fs=7.4, color=PINK, ha="left")

    for i in range(3):
        arrow(ax, (0.195, centers[i] - 0.048), (0.195, centers[i + 1] + 0.048),
              color=FAINT, lw=1.0, ms=7)
        label(ax, 0.225, (centers[i] + centers[i + 1]) / 2, "是", fs=7.2, color=ACCENT)

    box(ax, 0.045, 0.085, 0.300, 0.085, "四条都通过", fc="#F0FDFA", ec=TEAL, fs=8.2)
    arrow(ax, (0.195, 0.288), (0.195, 0.172), color=FAINT, lw=1.0, ms=7)
    label(ax, 0.225, 0.230, "是", fs=7.2, color=ACCENT)
    box(ax, 0.470, 0.085, 0.290, 0.085, "先做小规模验证", fc="#F0FDFA", ec=TEAL, fs=8.2)
    arrow(ax, (0.352, 0.127), (0.466, 0.127), color=TEAL, lw=1.0, ms=7)

    label(ax, 0.790, 0.850, "先查约束", fs=8.6, color=TEAL, weight="bold")
    label(ax, 0.790, 0.775, "再谈效果", fs=8.6, color=TEAL, weight="bold")
    label(ax, 0.790, 0.640, "约束型问题", fs=7.2, color=MUTED)
    label(ax, 0.790, 0.585, "一旦得到否定", fs=7.2, color=MUTED)
    label(ax, 0.790, 0.530, "后面的评估不必做", fs=7.2, color=MUTED)
    save(fig, "08", "fig08-05")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
