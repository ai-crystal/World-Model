# -*- coding: utf-8 -*-
"""第 9 章插图：数据金字塔、sim2real 的三类差距。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def trap(ax, cx, y0, h, wtop, wbot, fc, ec, text, fs=8.6, tc=INK):
    ax.add_patch(Polygon([(cx - wbot / 2, y0), (cx + wbot / 2, y0),
                          (cx + wtop / 2, y0 + h), (cx - wtop / 2, y0 + h)],
                         closed=True, facecolor=fc, edgecolor=ec, lw=0.9, zorder=3))
    label(ax, cx, y0 + h * 0.40, text, fs=fs, color=tc)


def fig01():
    fig, ax = canvas(7.0, 4.2)
    layers = [
        ("真机示范", 0.695, 0.165, 0.100, 0.180, "#FDF0E6", ACCENT, "最贵 最可信", 0.775),
        ("遥操作与动捕", 0.530, 0.165, 0.180, 0.260, "#F3F6FB", BLUE, "贵 动作连贯", 0.610),
        ("物理仿真", 0.365, 0.165, 0.260, 0.340, "#EFF7F4", TEAL, "便宜 物理近似", 0.445),
        ("网络视频与生成场景", 0.200, 0.165, 0.340, 0.420, "#F7F4FB", PURPLE, "很便宜 没有动作标签", 0.280),
    ]
    cx = 0.400
    for text, y0, h, wtop, wbot, fc, ec, note, ny in layers:
        trap(ax, cx, y0, h, wtop, wbot, fc, ec, text, fs=8.4)
        label(ax, cx + wbot / 2 + 0.018, ny, note, fs=7.8, color=MUTED, ha="left")

    arrow(ax, (0.075, 0.150), (0.075, 0.870), color=MUTED, lw=1.0, style="-|>", ms=8)
    label(ax, 0.060, 0.510, "保真度", fs=8.4, color=MUTED, rot=90)
    arrow(ax, (0.120, 0.120), (0.790, 0.120), color=MUTED, lw=1.0, style="-|>", ms=8)
    label(ax, 0.455, 0.082, "数量与获取速度", fs=8.4, color=MUTED)
    label(ax, 0.44, 0.930, "越靠上越像真实世界　越靠下越容易大规模获取", fs=8.6, color=INK)
    save(fig, "09", "fig09-03")


def fig02():
    fig, ax = canvas(7.0, 3.8)
    box(ax, 0.030, 0.290, 0.190, 0.500, "", fc="white", ec=NAVY)
    box(ax, 0.780, 0.290, 0.190, 0.500, "", fc="white", ec=TEAL)
    label(ax, 0.125, 0.735, "真实世界", fs=9.4, color=NAVY, weight="bold")
    label(ax, 0.875, 0.735, "仿真世界", fs=9.4, color=TEAL, weight="bold")
    for i, t in enumerate(["纹理与光照", "接触与形变", "噪声与延迟"]):
        label(ax, 0.125, 0.640 - i * 0.130, t, fs=7.6, color=MUTED)
        label(ax, 0.875, 0.640 - i * 0.130, t, fs=7.6, color=MUTED)

    rows = [(0.690, "视觉差距", "域随机化", PINK),
            (0.540, "动力学差距", "系统辨识", GOLD),
            (0.390, "传感与延迟差距", "显式注入噪声", PURPLE)]
    for y, gap, fix, c in rows:
        box(ax, 0.285, y, 0.430, 0.070, gap, fc=SOFT[5], ec=c, fs=8.6)
        label(ax, 0.500, y - 0.052, "对策　" + fix, fs=7.6, color=c)
        arrow(ax, (0.222, y + 0.035), (0.282, y + 0.035), color=FAINT, lw=0.9, style="<|-|>", ms=7)
        arrow(ax, (0.718, y + 0.035), (0.778, y + 0.035), color=FAINT, lw=0.9, style="<|-|>", ms=7)
    label(ax, 0.500, 0.225, "一类差距要配一类对策", fs=8.2, color=FAINT)
    save(fig, "09", "fig09-04")




def fig03():
    """公开数据集的轨迹量级。"""
    fig, ax = plt.subplots(figsize=(6.6, 3.6))
    clean(ax, spines=("left", "bottom"))
    names = ["BridgeData V2", "DROID", "Open X-Embodiment", "AgiBot World"]
    vals = [60000, 76000, 1000000, 1000000]
    labels = ["约 6 万", "约 7.6 万", "100 万以上", "100 万以上"]
    cols = [SLATE, SLATE, GREEN, GREEN]
    ys = np.arange(len(names))
    ax.barh(ys, vals, height=0.46, color=cols, alpha=0.30, edgecolor=cols, lw=1.0, zorder=3)
    for y, v, t, c in zip(ys, vals, labels, cols):
        ax.text(v * 1.10, y, t, va="center", ha="left", fontsize=8.2, color=c,
                bbox=dict(facecolor="white", edgecolor="none", pad=1.2))
    ax.set_yticks(ys); ax.set_yticklabels(names, fontsize=8.4)
    ax.set_xscale("log")
    ax.xaxis.set_minor_formatter(plt.NullFormatter())
    ax.set_xlim(30000, 6000000)
    ax.set_ylim(-0.55, 3.55)
    ax.set_xticks([1e5, 1e6])
    ax.set_xticklabels(["10 万", "100 万"])
    ax.text(3.2e4, 3.36, "十万量级：够微调", fontsize=7.4, color=FAINT, ha="left")
    ax.text(3.2e4, -0.46, "百万量级：才谈得上跨本体预训练", fontsize=7.4, color=FAINT, ha="left")
    ax.set_xlabel("轨迹数量", fontsize=8.8, color=MUTED, labelpad=6)
    ax.tick_params(length=3, width=0.7)
    save(fig, "09", "fig09-01")


def fig04():
    """仿真保真度与能维持的场景数。"""
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    clean(ax, spines=("left", "bottom"))
    pts = [(1.0, 1000, "几何层", SLATE, "看规划逻辑"),
           (5.0, 200, "物理层", BLUE, "看接触与堆叠"),
           (30.0, 40, "传感层", TEAL, "测感知"),
           (200.0, 5, "渲染层", ACCENT, "训视觉模型")]
    xs = np.array([p[0] for p in pts]); ys = np.array([p[1] for p in pts])
    ax.plot(xs, ys, color=GRID, lw=1.2, ls="--", zorder=1)
    for x, y, nm, c, note in pts:
        ax.scatter([x], [y], s=90, color=c, alpha=0.22, zorder=3)
        ax.scatter([x], [y], s=26, color=c, zorder=4)
        ax.annotate(nm, (x, y), xytext=(0, 13), textcoords="offset points",
                    ha="center", va="bottom", fontsize=8.4, color=c)
    ax.annotate("场景数少\n每个都做得更细", xy=(200, 5), xytext=(23, 3.2),
                fontsize=7.4, color=MUTED, ha="left")
    ax.annotate("场景多\n但每个都粗", xy=(1.0, 1000), xytext=(1.25, 160),
                fontsize=7.4, color=MUTED, ha="left")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(0.7, 600); ax.set_ylim(2, 2500)
    ax.set_xlabel("单个场景的制作成本　相对", fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_ylabel("能维持的场景数", fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_xticks([1, 10, 100]); ax.set_xticklabels(["1", "10", "100"])
    ax.set_yticks([5, 50, 500]); ax.set_yticklabels(["5", "50", "500"])
    ax.tick_params(length=3, width=0.7)
    ax.text(0.985, 0.955, "量级示意", transform=ax.transAxes, fontsize=7.4,
            color=FAINT, ha="right", va="top")
    save(fig, "09", "fig09-02")


def fig05():
    """置信区间半宽随试验次数的变化。"""
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    clean(ax, spines=("left", "bottom"))
    n = np.logspace(np.log10(10), np.log10(600), 200)
    hw = 1.96 * np.sqrt(0.8 * 0.2 / n)
    ax.plot(n, hw, color=BLUE, lw=1.8, zorder=3)
    ax.axhline(0.05, color=PINK, lw=1.0, ls=":")
    ax.text(11, 0.057, "半宽五个百分点", fontsize=7.4, color=PINK, ha="left")
    for x in (20, 100, 400):
        y = 1.96 * np.sqrt(0.16 / x)
        ax.scatter([x], [y], s=26, color=BLUE, zorder=5, edgecolor="white", linewidth=0.7)
        ax.annotate("%d 次　半宽 %.0f" % (x, y * 100), (x, y), xytext=(5, 11),
                    textcoords="offset points", fontsize=7.6, color=MUTED)
    ax.set_xscale("log")
    ax.set_xlim(10, 620); ax.set_ylim(0, 0.26)
    ax.set_xticks([10, 20, 50, 100, 200, 400])
    ax.set_xticklabels(["10", "20", "50", "100", "200", "400"])
    ax.set_xlabel("试验次数", fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_ylabel("区间半宽", fontsize=8.8, color=MUTED, labelpad=6)
    ax.tick_params(length=3, width=0.7)
    save(fig, "09", "fig09-05")


fig03()
fig04()
fig05()

fig01()
fig02()
