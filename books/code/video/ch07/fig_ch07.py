# -*- coding: utf-8 -*-
"""第 7 章新增插图：压缩率与词元数、后训练四阶段、飞轮与失稳。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa
from matplotlib.patches import Rectangle, Circle


def fig03():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9),
                             gridspec_kw={"width_ratios": [1.0, 1.15]})
    H, W, T = 720, 1280, 24
    cfgs = [("$8\\times8$ / 8", 8 * 8 * 8, ACCENT),
            ("$4\\times4$ / 8", 4 * 4 * 8, BLUE),
            ("$16\\times16$ / 8", 16 * 16 * 8, PURPLE)]
    ax = axes[0]
    xs = np.arange(len(cfgs))
    vals = [H * W * T / c[1] / 1000 for c in cfgs]
    ax.bar(xs, vals, width=0.52, color=[c[2] for c in cfgs], alpha=0.85,
           edgecolor="none", zorder=3)
    for x, v in zip(xs, vals):
        label(ax, x, v + 4.0, f"{v:.1f}k", fs=8.0, color=INK)
    ax.set_xticks(xs)
    ax.set_xticklabels([c[0] for c in cfgs], fontsize=8.2)
    ax.set_ylabel("每秒词元数（千）")
    ax.set_ylim(0, max(vals) * 1.20)
    ax.set_xlabel("空间压缩 / 时间压缩")
    clean(ax, grid=True, spines=("left", "bottom"))
    ax.set_title("每秒词元数", fontsize=8.8, color=MUTED, pad=6)

    ax2 = axes[1]
    Tt = np.linspace(0.5, 30, 150)
    curves = [("8×8 / 8", 8 * 8 * 8, ACCENT),
              ("4×4 / 8", 4 * 4 * 8, BLUE),
              ("16×16 / 8", 16 * 16 * 8, PURPLE)]
    for nm, k, c in curves:
        yv = H * W * Tt * T / k
        ax2.plot(Tt, yv, color=c, lw=1.6)
        ax2.text(30.6, yv[-1], nm, fontsize=7.8, color=c, va="center", ha="left")
    ax2.set_yscale("log")
    ax2.set_xlabel("视频时长（秒）")
    ax2.set_ylabel("累计词元数")
    ax2.set_xlim(0, 34)
    ax2.set_ylim(1.2e4, 1.2e7)
    clean(ax2, grid=True, spines=("left", "bottom"))
    ax2.text(0.5, 1.05e7, "空间 / 时间压缩", fontsize=7.6, color=MUTED, va="top")
    for v, t, xx in [(1.28e5, "128k", 18.0), (1.0e6, "1M", 13.5)]:
        ax2.axhline(v, color=FAINT, lw=0.9, ls=(0, (4, 3)))
        ax2.text(xx, v * 1.16, t, fontsize=7.4, color=MUTED)
    plt.tight_layout(w_pad=1.6)
    save(fig, "07", "fig07-03")


def fig04():
    fig, ax = canvas(7.2, 3.3)
    steps = [("重写标注", "多模态模型改写\n五字段结构化描述", "漏字段", ACCENT, "#FDF2E9"),
             ("监督微调", "目标相机与场景\n保留条件丢弃", "灾难遗忘", BLUE, "#EFF4FF"),
             ("偏好优化", "成对比较\n锚住监督损失", "奖励作弊", PURPLE, "#F5F3FF"),
             ("护栏", "人脸车牌处理\n区域不计损失", "糊区被学", GREEN, "#ECFDF5")]
    w, gap, y = 0.185, 0.048, 0.60
    for i, (t, d, risk, col, fc) in enumerate(steps):
        x = 0.030 + i * (w + gap)
        box(ax, x, y, w, 0.230, "", fc=fc, ec=col)
        label(ax, x + w / 2, y + 0.180, t, fs=9.0, color=col, weight="bold")
        label(ax, x + w / 2, y + 0.090, d, fs=7.6, color=INK)
        if i:
            arrow(ax, (x - gap + 0.004, y + 0.115), (x - 0.004, y + 0.115),
                  color=FAINT, lw=1.1)
        label(ax, x + w / 2, y - 0.042, "失效：" + risk, fs=7.4, color=MUTED)

    x_last = 0.030 + 3 * (w + gap) + w / 2
    x_first = 0.030 + w / 2
    curve_arrow(ax, [(x_last, y - 0.070), (x_last, y - 0.175),
                     (x_first, y - 0.175), (x_first, y - 0.095)],
                color=SLATE, lw=0.9, ls=(0, (3, 2)))
    label(ax, 0.500, 0.300, "任一阶段发现问题，回到上一阶段重做", fs=7.4, color=SLATE)

    label(ax, 0.030, 0.195, "算力占比", fs=7.8, color=MUTED, ha="left")
    ax.add_patch(Rectangle((0.150, 0.163), 0.780, 0.060, facecolor=GRID,
                           edgecolor="none", zorder=2))
    ax.add_patch(Rectangle((0.150, 0.163), 0.700, 0.060, facecolor=SLATE,
                           edgecolor="none", alpha=0.80, zorder=3))
    ax.add_patch(Rectangle((0.850, 0.163), 0.080, 0.060, facecolor=ACCENT,
                           edgecolor="none", alpha=0.85, zorder=3))
    label(ax, 0.420, 0.193, "预训练", fs=7.8, color="white")
    label(ax, 0.890, 0.245, "后训练", fs=7.4, color=ACCENT)
    label(ax, 0.660, 0.110, "比例示意，不代表任何具体模型", fs=7.2, color=FAINT)
    save(fig, "07", "fig07-04")
    plt.close(fig)


def fig05():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.2),
                             gridspec_kw={"width_ratios": [1.25, 1.0]})
    ax = axes[0]
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    nodes = [("生成", 0.500, 0.860), ("四道闸筛选", 0.840, 0.520),
             ("训练", 0.500, 0.200), ("失败挖掘", 0.160, 0.520)]
    for t, x, y in nodes:
        box(ax, x - 0.118, y - 0.075, 0.236, 0.150, t, fc="white", ec=INK, fs=8.6,
            rounded=0.030)
    arrow(ax, (0.620, 0.805), (0.762, 0.600), color=SLATE, lw=1.1, rad=-0.18)
    arrow(ax, (0.782, 0.440), (0.620, 0.268), color=SLATE, lw=1.1, rad=-0.18)
    arrow(ax, (0.380, 0.228), (0.228, 0.440), color=SLATE, lw=1.1, rad=-0.18)
    arrow(ax, (0.258, 0.592), (0.398, 0.790), color=SLATE, lw=1.1, rad=-0.18)
    label(ax, 0.760, 0.815, "通过率 $p$", fs=7.6, color=SLATE, ha="left")
    label(ax, 0.800, 0.330, "$pN$ 条", fs=7.6, color=SLATE, ha="left")
    label(ax, 0.205, 0.330, "真实失败", fs=7.6, color=SLATE, ha="right")

    # 中心的分布变窄
    ax.add_patch(Circle((0.500, 0.520), 0.085, facecolor="white", edgecolor=FAINT,
                        lw=1.0, ls=(0, (3, 2)), zorder=4))
    label(ax, 0.500, 0.520, "分布\n变窄", fs=7.2, color=MUTED, z=6)
    arrow(ax, (0.500, 0.780), (0.500, 0.612), color=ACCENT, lw=1.1)
    label(ax, 0.568, 0.700, "自我强化", fs=7.2, color=ACCENT, ha="center", rot=90)
    arrow(ax, (0.720, 0.520), (0.592, 0.520), color=PURPLE, lw=1.1)
    label(ax, 0.658, 0.606, "误差固化", fs=7.2, color=PURPLE)
    label(ax, 0.500, 0.070, "外圈 正常推进　内圈 两条失稳方向", fs=7.4, color=MUTED)

    ax2 = axes[1]
    k = np.arange(0, 9)
    ax2.plot(k, 1.0 - 0.075 * k, color=ACCENT, lw=1.5, marker="o", ms=3.5, label="有效秩")
    ax2.plot(k, 1.0 + 0.035 * k, color=PURPLE, lw=1.5, marker="s", ms=3.5, label="伪影能量")
    ax2.set_xlabel("轮次 $k$")
    ax2.set_ylabel("相对值（首轮归一）")
    ax2.set_xlim(-0.3, 8.5)
    ax2.set_ylim(0.25, 1.45)
    clean(ax2, grid=True, spines=("left", "bottom"))
    ax2.legend(loc="center right")
    ax2.set_title("两条监测信号（示意）", fontsize=9.0, color=INK, pad=6)
    plt.tight_layout(w_pad=1.4)
    save(fig, "07", "fig07-05")


fig03()
fig04()
fig05()
