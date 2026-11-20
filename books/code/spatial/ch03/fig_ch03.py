# -*- coding: utf-8 -*-
"""第 3 章插图：单目深度的两条路线、前馈重建流程、深度误差随距离增长。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def img_icon(ax, x, y, w, h, label_text="", tint="#E8EFF7", edge="#9DB0C6"):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=tint, edgecolor=edge, lw=0.8, zorder=3))
    ax.plot([x, x + w], [y, y + h], color=edge, lw=0.5, alpha=0.6, zorder=4)
    ax.plot([x, x + w], [y + h, y], color=edge, lw=0.5, alpha=0.6, zorder=4)
    if label_text:
        label(ax, x + w / 2, y - 0.045, label_text, fs=8.0, color=MUTED)


def fig01():
    fig, ax = canvas(7.1, 4.0)
    img_icon(ax, 0.020, 0.44, 0.095, 0.125, "输入图像")
    label(ax, 0.068, 0.615, "同一张", fs=8.6, color=INK)
    arrow(ax, (0.120, 0.535), (0.170, 0.700), color=FAINT, lw=1.0, rad=-0.18)
    arrow(ax, (0.120, 0.470), (0.170, 0.305), color=FAINT, lw=1.0, rad=0.18)

    panels = [(0.545, 0.355, "判别式回归", BLUE, "#F8FAFC", "#E2E8F0",
               ["视觉骨干", "深度头", "伪标签自训练"], SOFT[1], "快 边界软"),
              (0.105, 0.355, "生成式先验", GREEN, "#FBFCFA", "#E2E8E4",
               ["扩散模型", "条件注入", "合成深度微调"], SOFT[2], "慢 边界稳")]
    for y0, h, title, c, fc, ec, boxes, bfc, note in panels:
        ax.add_patch(Rectangle((0.170, y0), 0.80, h, facecolor=fc, edgecolor=ec, lw=0.8, zorder=1))
        label(ax, 0.185, y0 + h - 0.022, title, fs=9.0, color=c, weight="bold", ha="left", va="top")
        by = y0 + 0.075
        bw = [0.120, 0.100, 0.140]
        bx = 0.195
        for k, (nm, w) in enumerate(zip(boxes, bw)):
            box(ax, bx, by, w, 0.135, nm, fc="white" if k < 2 else bfc, ec=c, fs=8.4)
            if k:
                arrow(ax, (bx - 0.030, by + 0.067), (bx - 0.006, by + 0.067), color=FAINT, lw=1.0)
            bx += w + 0.033
        img_icon(ax, bx + 0.005, by + 0.012, 0.062, 0.095, "", tint="#E4ECF5" if c == BLUE else "#E4F1E9", edge=c)
        label(ax, bx + 0.036, by - 0.028, "相对深度", fs=7.6, color=MUTED)
        label(ax, 0.930, by + 0.067, note, fs=7.8, color=MUTED, ha="left")
    label(ax, 0.50, 0.040, "两条路的输出都是相对深度　要外部尺度才能当米用", fs=8.4, color=ACCENT)
    save(fig, "03", "fig03-01")


def fig02():
    fig, ax = canvas(7.1, 4.0)
    names = ["多视图图像", "共享主干", "逐视图输出", "全局对齐", "场景点云"]
    cols = [NAVY, BLUE, TEAL, GOLD, ACCENT]
    xs = [0.03, 0.235, 0.44, 0.645, 0.845]
    for x, nm, c in zip(xs, names, cols):
        box(ax, x, 0.60, 0.13, 0.155, nm, fc="white", ec=c, fs=8.8)
    for i in range(4):
        arrow(ax, (xs[i] + 0.132, 0.678), (xs[i + 1] - 0.002, 0.678), color=MUTED, lw=1.2)

    subs = [
        (0.30, ["相机内参未知", "滚动快门"]),
        (0.505, ["深度 位姿 点图", "一次前向给出"]),
        (0.71, ["成对解互不一致", "置信度低的点拖歪"]),
    ]
    for x, lines in subs:
        for k, t in enumerate(lines):
            label(ax, x, 0.545 - k * 0.045, t, fs=7.6, color=MUTED)

    for x0, x1 in ((0.36, 0.40), (0.53, 0.50), (0.70, 0.60)):
        arrow(ax, (x0, 0.425), (x1, 0.325), color=PINK, lw=1.0, ms=8, alpha=0.85)
    box(ax, 0.30, 0.165, 0.40, 0.145, "点云的三种病" + chr(10) + "尺度错　厚度　漂移", fc=SOFT[5], ec=PINK, fs=8.8)
    label(ax, 0.50, 0.105, "越晚发现 代价越大", fs=8.0, color=FAINT)
    save(fig, "03", "fig03-02")


def fig03():
    fig, ax = plt.subplots(figsize=(6.4, 3.7))
    clean(ax, spines=("left", "bottom"))
    z = np.linspace(0.5, 8, 300)
    f = 500.0
    for b, c, ls in ((0.06, BLUE, "-"), (0.12, ACCENT, "--")):
        rel = (z / (f * b)) * 1.0
        ax.plot(z, 100 * rel, color=c, lw=1.6, ls=ls, label="基线 %.0f 厘米" % (b * 100))
    ax.set_xlabel("距离　米", fontsize=9.2, color=MUTED)
    ax.set_ylabel("相对深度误差　%", fontsize=9.2, color=MUTED)
    ax.set_xlim(0.5, 8)
    ax.set_ylim(0, 28)
    ax.grid(True, color=GRID, lw=0.7)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="upper left", fontsize=8.6, handlelength=2.2)
    ax.annotate("相对误差随距离线性增长", xy=(5.2, 17.4), xytext=(1.9, 22),
                fontsize=8.4, color=INK,
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.9))
    label(ax, 7.9, -1.9, "视差误差取 1 像素", fs=7.6, color=FAINT, ha="right")
    save(fig, "03", "fig03-03")


fig01()
fig02()
fig03()
