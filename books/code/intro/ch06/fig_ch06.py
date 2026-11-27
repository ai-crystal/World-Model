# -*- coding: utf-8 -*-
"""第 6 章插图：JEPA 架构；塌缩；三种掩码。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.0, 3.5)

    # 输入图像（带掩码）
    ax.add_patch(Rectangle((0.030, 0.400), 0.125, 0.200, facecolor="white",
                           edgecolor="#CBD5E1", lw=0.9, zorder=2))
    grid(ax, 0.030, 0.400, 0.125, 0.200, 3, 3, color="#CBD5E1", lw=0.7)
    patch_cells(ax, 0.030, 0.400, 0.125, 0.200, 3, 3,
                [(0, 2), (2, 2), (1, 0)], color=ACCENT, alpha=0.30)
    label(ax, 0.0925, 0.345, "被遮住的图", fs=7.4, color=MUTED)

    # 上支：上下文
    box(ax, 0.205, 0.610, 0.135, 0.105, "上下文编码器", fc="white", ec=NAVY, fs=7.8)
    box(ax, 0.385, 0.610, 0.105, 0.105, "预测器", fc="white", ec=ACCENT, fs=8.2)
    box(ax, 0.545, 0.620, 0.095, 0.085, r"$\hat{\mathbf{s}}$", fc="#FEF3EC", ec=ACCENT, fs=10)
    arrow(ax, (0.157, 0.560), (0.203, 0.640), color=NAVY, lw=1.0, ms=7)
    arrow(ax, (0.342, 0.662), (0.383, 0.662), color=NAVY, lw=1.0, ms=7)
    arrow(ax, (0.492, 0.662), (0.543, 0.662), color=ACCENT, lw=1.0, ms=7)

    # 下支：目标
    box(ax, 0.205, 0.300, 0.135, 0.105, "目标编码器", fc="white", ec=PURPLE, fs=7.8)
    box(ax, 0.545, 0.310, 0.095, 0.085, r"$\mathbf{s}$", fc="#F3F1FF", ec=PURPLE, fs=10)
    arrow(ax, (0.157, 0.440), (0.203, 0.360), color=PURPLE, lw=1.0, ms=7)
    arrow(ax, (0.342, 0.352), (0.543, 0.352), color=PURPLE, lw=1.0, ms=7)

    # 损失
    ax.add_patch(Circle((0.760, 0.470), 0.030, facecolor="white", edgecolor=INK, lw=1.0, zorder=4))
    label(ax, 0.760, 0.470, r"$L$", fs=9)
    arrow(ax, (0.642, 0.640), (0.737, 0.500), color=ACCENT, lw=1.0, ms=7)
    arrow(ax, (0.642, 0.350), (0.737, 0.443), color=PURPLE, lw=1.0, ms=7)

    # 停止梯度与动量
    label(ax, 0.545, 0.272, "停止梯度", fs=7.2, color=PURPLE, ha="left")
    arrow(ax, (0.272, 0.598), (0.272, 0.410), color=FAINT, lw=0.9, ls="--", ms=7)
    label(ax, 0.282, 0.505, "动量更新", fs=7.2, color=FAINT, ha="left")

    label(ax, 0.44, 0.925, "梯度只走上面一路，下面一路靠动量慢慢跟随", fs=8.0, color=MUTED)
    label(ax, 0.44, 0.205, "目标不是像素，而是另一块图像的表征", fs=8.0, color=MUTED)
    save(fig, "06", "fig06-01")


def fig02():
    fig, ax = plt.subplots(1, 2, figsize=(6.8, 2.7))
    rng = np.random.default_rng(3)
    colors = [BLUE, ACCENT, GREEN]
    for a, mode in zip(ax, ("healthy", "collapsed")):
        for i, c in enumerate(colors):
            if mode == "healthy":
                cx, cy = 0.25 + 0.25 * i, 0.5 + 0.18 * (i % 2)
                pts = rng.normal([cx, cy], [0.055, 0.045], size=(60, 2))
            else:
                pts = rng.normal([0.5, 0.5], [0.012, 0.012], size=(60, 2))
            a.scatter(pts[:, 0], pts[:, 1], s=10, color=c, alpha=0.65, linewidths=0)
        a.set_xlim(0, 1)
        a.set_ylim(0, 1)
        a.set_xticks([])
        a.set_yticks([])
        for s in ("top", "right", "left", "bottom"):
            a.spines[s].set_visible(False)
        a.set_title("健康表征" if mode == "healthy" else "塌缩表征",
                    fontsize=9, color=TEAL if mode == "healthy" else ACCENT)
    label(ax[0], 0.5, -0.13, "类别分开，方差铺得开", fs=7.6, color=MUTED)
    label(ax[1], 0.5, -0.13, "全部挤到一点，损失更低", fs=7.6, color=MUTED)
    save(fig, "06", "fig06-02")


def fig03():
    fig, ax = canvas(7.0, 2.7)

    # 图像多块掩码
    label(ax, 0.155, 0.90, "图像：多块掩码", fs=8.0, color=NAVY)
    ax.add_patch(Rectangle((0.055, 0.30), 0.20, 0.45, facecolor="#F7F9FB",
                           edgecolor="#CBD5E1", lw=0.9, zorder=2))
    grid(ax, 0.055, 0.30, 0.20, 0.45, 4, 6, color="#CBD5E1", lw=0.6)
    patch_cells(ax, 0.055, 0.30, 0.20, 0.45, 4, 6,
                [(0, 4), (3, 4), (0, 1), (3, 1)], color=ACCENT, alpha=0.32)
    label(ax, 0.155, 0.21, "一次遮四块，位置告诉预测器", fs=7.0, color=MUTED)

    # 视频管状掩码：同一空间位置跨越四帧
    label(ax, 0.480, 0.90, "视频：时空管", fs=8.0, color=TEAL)
    for i in range(4):
        x = 0.375 + i * 0.052
        ax.add_patch(Rectangle((x, 0.28), 0.046, 0.46, facecolor="#F8FDFB",
                               edgecolor="#CBD5E1", lw=0.7, zorder=2))
        ax.add_patch(Rectangle((x + 0.010, 0.38), 0.026, 0.16, facecolor=TEAL,
                               alpha=0.30, edgecolor=TEAL, lw=0.8, zorder=3))
        if i < 3:
            arrow(ax, (x + 0.047, 0.51), (x + 0.050, 0.51), color=FAINT, lw=0.8, ms=5)
    ax.plot([0.385, 0.560], [0.625, 0.625], color=TEAL, lw=0.9, ls="--", zorder=4)
    ax.plot([0.385, 0.560], [0.295, 0.295], color=TEAL, lw=0.9, ls="--", zorder=4)
    label(ax, 0.480, 0.21, "同一位置跨四帧，不能靠邻帧抄", fs=7.0, color=MUTED)

    # 动作条件
    label(ax, 0.800, 0.90, "动作条件", fs=8.0, color=PURPLE)
    ax.add_patch(Ellipse((0.705, 0.46), 0.070, 0.095, facecolor="#F3F1FF",
                         edgecolor=PURPLE, lw=1.0, zorder=3))
    label(ax, 0.705, 0.46, r"$\mathbf{s}_t$", fs=9, color=PURPLE)
    ax.add_patch(Ellipse((0.880, 0.46), 0.070, 0.095, facecolor="#F3F1FF",
                         edgecolor=PURPLE, lw=1.0, zorder=3))
    label(ax, 0.880, 0.46, r"$\mathbf{s}_{t+1}$", fs=8.6, color=PURPLE)
    box(ax, 0.745, 0.655, 0.090, 0.075, "动作", fc="white", ec=PURPLE, fs=7.6)
    arrow(ax, (0.790, 0.650), (0.790, 0.500), color=PURPLE, lw=1.0, ms=7)
    arrow(ax, (0.742, 0.460), (0.840, 0.460), color=PURPLE, lw=1.0, ms=7)
    label(ax, 0.800, 0.21, "给定动作，预测下一步表征", fs=7.0, color=MUTED)
    save(fig, "06", "fig06-03")

def fig04():
    """塌缩的四个可观察信号。数据为示意。"""
    fig, axs = new(7.2, 3.8, ncols=2, nrows=2)
    fig.subplots_adjust(wspace=0.34, hspace=0.68)

    # A 特征值谱
    ax = axs[0][0]
    dims = np.arange(1, 9)
    healthy = np.array([1.00, 0.86, 0.72, 0.61, 0.52, 0.42, 0.35, 0.28])
    collapsed = np.array([1.00, 0.07, 0.045, 0.03, 0.022, 0.016, 0.012, 0.009])
    ax.bar(dims - 0.19, healthy, 0.36, color=GREEN, alpha=0.85, label="健康")
    ax.bar(dims + 0.19, collapsed, 0.36, color=ACCENT, alpha=0.85, label="塌缩")
    ax.set_xticks([1, 4, 8])
    ax.set_xlabel("主成分序号")
    ax.set_ylabel("归一化特征值")
    ax.set_ylim(0, 1.12)
    clean(ax, grid=True)
    ax.legend(loc="center right", fontsize=7.6)
    ax.set_title("A　特征值谱", fontsize=7.8, color=MUTED, loc="left", pad=4)

    # B 有效秩
    ax = axs[0][1]
    ep = np.arange(0, 61, 2)
    r_ok = 6 + 26 * (1 - np.exp(-ep / 14.0))
    r_bad = 32 * np.exp(-ep / 11.0) + 1.2
    ax.plot(ep, r_ok, color=GREEN, lw=1.3, label="健康")
    ax.plot(ep, r_bad, color=ACCENT, lw=1.3, ls="--", label="塌缩")
    ax.axhline(3.2, color=FAINT, lw=0.8, ls=":")
    ax.set_xlabel("训练轮次")
    ax.set_ylabel("有效秩")
    ax.set_ylim(0, 38)
    clean(ax, grid=True)
    ax.legend(loc="center right", fontsize=7.6)
    ax.set_title("B　有效秩随时间", fontsize=7.8, color=MUTED, loc="left", pad=4)

    # C 最近邻一致率
    ax = axs[1][0]
    ax.plot(ep, 0.18 + 0.55 * (1 - np.exp(-ep / 18.0)), color=GREEN, lw=1.3, label="健康")
    ax.plot(ep, 0.02 + 0.16 * np.exp(-ep / 9.0), color=ACCENT, lw=1.3, ls="--", label="塌缩")
    ax.axhline(0.01, color=FAINT, lw=0.8, ls=":")
    ax.set_xlabel("训练轮次")
    ax.set_ylabel("最近邻一致率")
    ax.set_ylim(0, 0.90)
    clean(ax, grid=True)
    ax.legend(loc="center right", fontsize=7.6)
    ax.set_title("C　最近邻一致率", fontsize=7.8, color=MUTED, loc="left", pad=4)

    # D 损失
    ax = axs[1][1]
    ax.plot(ep, 0.62 * np.exp(-ep / 12.0) + 0.22, color=GREEN, lw=1.3, label="健康")
    ax.plot(ep, 0.55 * np.exp(-ep / 5.0) + 0.004, color=ACCENT, lw=1.3, ls="--", label="塌缩")
    ax.set_xlabel("训练轮次")
    ax.set_ylabel("训练损失")
    ax.set_ylim(0, 1.0)
    clean(ax, grid=True)
    ax.legend(loc="upper right", fontsize=7.6)
    label(ax, 26, 0.60, "损失更低\n表征无用", fs=7.0, color=ACCENT, ha="left")
    ax.set_title("D　训练损失", fontsize=7.8, color=MUTED, loc="left", pad=4)

    save(fig, "06", "fig06-04")


def fig05():
    """一次规划决策的成本构成。比例量级为示意。"""
    fig, (ax, ax2) = new(7.4, 2.9, ncols=2, gridspec_kw={"width_ratios": [2.05, 1.0]})
    fig.subplots_adjust(wspace=0.42)
    for a in (ax, ax2):
        a.axis("off")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)

    rows = [
        (0.72, "生成式", [("编码", 3.0, BLUE), ("解码", 36.0, ACCENT), ("打分", 2.0, SLATE)], "≈ 41 ms"),
        (0.34, "表征式", [("编码", 3.0, BLUE), ("预测", 2.0, PURPLE), ("打分", 2.0, SLATE)], "≈ 7 ms"),
    ]
    x0, span = 0.18, 0.60
    for y, name, parts, tot in rows:
        label(ax, 0.165, y, name, fs=8.4, ha="right")
        x = x0
        for pname, v, c in parts:
            w = span * v / 41.0
            ax.add_patch(Rectangle((x, y - 0.06), w, 0.12, facecolor=c, edgecolor="white",
                                   lw=0.8, alpha=0.88, zorder=3))
            x += w
        label(ax, x + 0.015, y, tot, fs=8.0, ha="left", weight="bold")

    # 图例
    lg = [(BLUE, "编码"), (ACCENT, "解码"), (PURPLE, "预测"), (SLATE, "打分")]
    lx = 0.18
    for c, t in lg:
        ax.add_patch(Rectangle((lx, 0.10), 0.022, 0.035, facecolor=c, edgecolor="none",
                               alpha=0.88, zorder=3))
        label(ax, lx + 0.032, 0.118, t, fs=7.4, ha="left")
        lx += 0.135
    label(ax, 0.02, 0.98, "单次前向的耗时构成（示意）", fs=7.6, color=MUTED, ha="left", va="top")

    # 右侧：候选数
    label(ax2, 0.0, 0.90, "100 ms 内可评估的候选数", fs=7.6, color=MUTED, ha="left")
    for y, n, c, t in ((0.72, 2, ACCENT, "2"), (0.34, 14, PURPLE, "14")):
        ax2.add_patch(Rectangle((0.02, y - 0.055), 0.86 * n / 14.0, 0.11, facecolor=c,
                                edgecolor="none", alpha=0.85, zorder=3))
        label(ax2, 0.02 + 0.86 * n / 14.0 + 0.02, y, f"{t} 条", fs=8.0, ha="left", color=c)
    label(ax2, 0.02, 0.14, "按 10 Hz 决策、单步评估折算", fs=7.0, color=FAINT, ha="left")
    label(ax2, 0.02, 0.05, "具体数值随实现变化", fs=7.0, color=FAINT, ha="left")
    save(fig, "06", "fig06-05")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
