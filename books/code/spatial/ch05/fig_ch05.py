# -*- coding: utf-8 -*-
"""第 5 章插图：六类空间关系、合成数据闭环。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def U(x0, y0, w, h):
    return lambda u, v: (x0 + u * w, y0 + v * h)


def panel_frame(ax, x0, y0, w, h, title, note):
    ax.add_patch(Rectangle((x0, y0), w, h, facecolor="#FCFCFD", edgecolor="#E5E7EB", lw=0.8, zorder=1))
    label(ax, x0 + 0.016, y0 + h - 0.030, title, fs=9.0, color=INK, weight="bold", ha="left")
    label(ax, x0 + w / 2, y0 + 0.028, note, fs=7.6, color=MUTED)


def fig01():
    fig, ax = canvas(7.0, 4.3)
    W, H = 0.300, 0.380
    K = W * 7.0 / (H * 4.3)
    xs = [0.020, 0.350, 0.680]
    ys = [0.560, 0.090]

    def R(p, u, v, uw, vh, **kw):
        ax.add_patch(Rectangle(p(u, v), uw * W, vh * H, **kw))

    def C(p, u, v, r, **kw):
        ax.add_patch(Circle(p(u, v), r * W, **kw))

    # 1 方位
    x0, y0 = xs[0], ys[0]
    panel_frame(ax, x0, y0, W, H, "相对方位", "依赖参考系")
    p = U(x0, y0, W, H)
    bx, by = p(0.32, 0.62)
    ax_ = p(0.52, 0.62); ay_ = p(0.32, 0.82)
    arrow(ax, (bx + 0.006, by), ax_, color=FAINT, lw=0.9, ms=6)
    arrow(ax, (bx, by + 0.006), ay_, color=FAINT, lw=0.9, ms=6)
    label(ax, ax_[0] + 0.006, ax_[1], "x", fs=7, color=FAINT, ha="left")
    label(ax, ay_[0], ay_[1] + 0.008, "y", fs=7, color=FAINT, va="bottom")
    ax.scatter([bx], [by], s=42, color=SLATE, zorder=4)
    ax.plot([bx, p(0.72, 0.62)[0]], [by, p(0.72, 0.62)[1]], color=ACCENT, lw=0.7, ls=(0, (3, 2)), zorder=3)
    ax.scatter(*p(0.72, 0.62), s=42, color=ACCENT, zorder=4)
    label(ax, *p(0.78, 0.70), "A", fs=8.4, color=ACCENT, ha="left")
    label(ax, *p(0.32, 0.50), "B", fs=8.4, color=SLATE, va="top")
    label(ax, *p(0.53, 0.545), r"$\theta$", fs=9, color=ACCENT)

    # 2 距离
    x0, y0 = xs[1], ys[0]
    panel_frame(ax, x0, y0, W, H, "距离", "需要真实尺度")
    p = U(x0, y0, W, H)
    ax.scatter(*p(0.30, 0.70), s=42, color=SLATE, zorder=4)
    ax.scatter(*p(0.70, 0.70), s=42, color=BLUE, zorder=4)
    arrow(ax, p(0.34, 0.58), p(0.66, 0.58), color=MUTED, lw=0.9, style="<|-|>", ms=6)
    label(ax, *p(0.50, 0.48), "0.8 m", fs=8.0, color=MUTED)
    for u in (0.30, 0.70):
        ax.plot([p(u, 0.70)[0], p(u, 0.61)[0]], [p(u, 0.70)[1], p(u, 0.61)[1]],
                color=FAINT, lw=0.6, ls=(0, (2, 2)))

    # 3 遮挡
    x0, y0 = xs[2], ys[0]
    panel_frame(ax, x0, y0, W, H, "遮挡", "前后顺序与可见性")
    p = U(x0, y0, W, H)
    R(p, 0.45, 0.62, 0.28, 0.30, facecolor="white", edgecolor=FAINT, lw=0.9, zorder=2)
    R(p, 0.30, 0.48, 0.30, 0.30, facecolor=SOFT[0], edgecolor=ACCENT, lw=1.0, zorder=3)
    label(ax, *p(0.66, 0.78), "后", fs=7.4, color=FAINT)
    label(ax, *p(0.45, 0.54), "前", fs=7.4, color=ACCENT)

    # 4 包含
    x0, y0 = xs[0], ys[1]
    panel_frame(ax, x0, y0, W, H, "包含", "边界常被遮挡")
    p = U(x0, y0, W, H)
    R(p, 0.26, 0.46, 0.34, 0.34, facecolor="white", edgecolor=SLATE, lw=1.0, zorder=2)
    ax.plot([p(0.60, 0.46)[0], p(0.70, 0.62)[0]], [p(0.60, 0.46)[1], p(0.70, 0.62)[1]],
            color=SLATE, lw=1.0, zorder=3)
    C(p, 0.40, 0.59, 0.030, facecolor=SOFT[1], edgecolor=BLUE, lw=0.9, zorder=3)
    label(ax, *p(0.50, 0.72), "柜内", fs=7.4, color=SLATE)

    # 5 支撑
    x0, y0 = xs[1], ys[1]
    panel_frame(ax, x0, y0, W, H, "支撑", "接触与重力")
    p = U(x0, y0, W, H)
    ax.plot([p(0.16, 0.56)[0], p(0.86, 0.56)[0]], [p(0.16, 0.56)[1], p(0.86, 0.56)[1]],
            color=SLATE, lw=1.3, zorder=3)
    R(p, 0.34, 0.56, 0.24, 0.17, facecolor=SOFT[2], edgecolor=GREEN, lw=1.0, zorder=4)
    for u in (0.38, 0.46, 0.54):
        ax.plot([p(u, 0.54)[0], p(u, 0.54)[0]], [p(u, 0.545)[1], p(u, 0.575)[1]],
                color=GREEN, lw=0.8, zorder=5)
    label(ax, *p(0.46, 0.80), "放着", fs=7.4, color=GREEN)
    ax.plot([p(0.62, 0.56)[0], p(0.62, 0.56)[0]], [p(0.62, 0.56)[1], p(0.62, 0.56)[1]],
            color=FAINT, lw=0.6)
    R(p, 0.66, 0.56, 0.12, 0.20, facecolor="none", edgecolor=FAINT, lw=0.8, ls=(0, (2, 2)), zorder=4)
    label(ax, *p(0.72, 0.82), "挨着", fs=7.4, color=FAINT)

    # 6 可达
    x0, y0 = xs[2], ys[1]
    panel_frame(ax, x0, y0, W, H, "可达", "还要知道本体")
    p = U(x0, y0, W, H)
    ax.add_patch(Wedge(p(0.24, 0.48), 0.22 * W, 12, 168, facecolor=SOFT[4],
                       edgecolor=GOLD, lw=0.8, alpha=0.9, zorder=2))
    ax.scatter(*p(0.24, 0.48), s=26, color=INK, zorder=4)
    ax.scatter(*p(0.42, 0.64), s=36, color=GREEN, zorder=4)
    ax.scatter(*p(0.74, 0.74), s=36, color=PINK, zorder=4)
    label(ax, *p(0.50, 0.585), "能", fs=7.4, color=GREEN)
    label(ax, *p(0.78, 0.68), "不能", fs=7.4, color=PINK)
    save(fig, "05", "fig05-01")


def fig02():
    fig, ax = canvas(7.1, 3.9)
    row1 = ["真实照片", "深度与分割", "三维点云", "几何计算", "问答对"]
    cols1 = [NAVY, BLUE, TEAL, GOLD, ACCENT]
    xs = [0.025, 0.225, 0.425, 0.625, 0.825]
    for x, t, c in zip(xs, row1, cols1):
        box(ax, x, 0.66, 0.135, 0.145, t, fc="white", ec=c, fs=8.6)
    for i in range(4):
        arrow(ax, (xs[i] + 0.135 + 0.012, 0.7325), (xs[i + 1] - 0.012, 0.7325), color=MUTED, lw=1.2)
    for x, t in zip(xs[:4], ["尺度未知", "边界糊", "累加误差", "模板单调"]):
        label(ax, x + 0.0675, 0.610, t, fs=7.4, color=PINK)

    row2 = ["视觉语言模型", "空间基准", "分数"]
    xs2 = [0.225, 0.500, 0.760]
    for x, t in zip(xs2, row2):
        box(ax, x, 0.300, 0.155, 0.135, t, fc="white", ec=PURPLE, fs=8.6)
    arrow(ax, (0.8925, 0.655), (0.8925, 0.520), color=MUTED, lw=1.1, ls="-")
    arrow(ax, (0.8925, 0.520), (0.320, 0.520), color=MUTED, lw=1.1)
    arrow(ax, (0.320, 0.520), (0.320, 0.440), color=MUTED, lw=1.1)
    label(ax, 0.56, 0.545, "把问答对当训练信号", fs=7.6, color=MUTED)
    arrow(ax, (0.383, 0.3675), (0.497, 0.3675), color=MUTED, lw=1.2)
    arrow(ax, (0.658, 0.3675), (0.757, 0.3675), color=MUTED, lw=1.2)

    curve_arrow(ax, [(0.838, 0.295), (0.838, 0.190), (0.302, 0.190), (0.302, 0.295)],
                color=PINK, lw=1.0, ls="--", ms=8)
    label(ax, 0.56, 0.160, "分数低的环节回去换数据", fs=7.6, color=PINK)
    label(ax, 0.50, 0.925, "几何既是数据来源　也是评测真值", fs=8.8, color=INK)
    save(fig, "05", "fig05-02")


fig01()
fig02()
