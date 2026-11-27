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


def fig04():
    """一次完整的投影链与三类参数的误差形状。"""
    fig, ax = canvas(7.2, 3.8)
    xs = [0.030, 0.285, 0.540, 0.795]
    names = ["世界坐标", "相机坐标", "归一化平面", "像素"]
    units = ["米", "米", "无量纲", "像素"]
    cols = [NAVY, BLUE, TEAL, ACCENT]
    for x, nm, un, c in zip(xs, names, units, cols):
        box(ax, x, 0.560, 0.175, 0.132, nm, fc="white", ec=c, fs=9.0)
        label(ax, x + 0.0875, 0.533, un, fs=7.8, color=MUTED)
    steps = [(0.210, "R 与 t"), (0.465, "除以 Z"), (0.720, "K 与畸变")]
    for x, t in steps:
        arrow(ax, (x - 0.038, 0.626), (x + 0.030, 0.626), color=MUTED, lw=1.2, ms=9)
        label(ax, x, 0.755, t, fs=8.0, color=ACCENT)

    ax.plot([0.030, 0.970], [0.498, 0.498], color=GRID, lw=0.9)
    label(ax, 0.030, 0.462, "三类参数错了，错的形状不一样", fs=8.4, color=MUTED, ha="left")

    panels = [
        (0.055, "内参错", "整体弯曲", 1),
        (0.375, "外参错", "整体平移", 2),
        (0.695, "畸变错", "边缘拉伸", 3),
    ]
    for x, t1, t2, kind in panels:
        ax.add_patch(Rectangle((x, 0.150), 0.250, 0.245, facecolor="#FCFCFD",
                               edgecolor="#E5E7EB", lw=0.8, zorder=1))
        label(ax, x + 0.012, 0.378, t1, fs=8.4, color=PINK, ha="left", weight="bold")
        label(ax, x + 0.012, 0.332, t2, fs=7.6, color=MUTED, ha="left")
        tt = np.linspace(0, 1, 60)
        base_x = x + 0.030 + 0.190 * tt
        base_y = 0.215 + 0.0 * tt
        ax.plot(base_x, base_y, color=FAINT, lw=0.8, ls=(0, (3, 2)), zorder=2)
        if kind == 1:
            ax.plot(base_x, 0.215 - 0.030 * np.sin(np.pi * tt), color=BLUE, lw=1.3, zorder=3)
        elif kind == 2:
            ax.plot(base_x + 0.014, base_y + 0.004, color=BLUE, lw=1.3, zorder=3)
        else:
            ax.plot(base_x, 0.215 - 0.024 * (2 * tt - 1) ** 2, color=BLUE, lw=1.3, zorder=3)
    label(ax, 0.055, 0.095, "虚线是正确位置　实线是重建出来的形状", fs=7.8, color=FAINT, ha="left")
    save(fig, "03", "fig03-04")


def fig05():
    """三角化的几何与深度不确定度随视差角的变化。"""
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.4))
    ax = axes[0]
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")

    b = 0.34
    c1 = (0.5 - b / 2, 0.14)
    c2 = (0.5 + b / 2, 0.14)
    P = (0.585, 0.86)
    for c, nm in ((c1, "相机 1"), (c2, "相机 2")):
        ax.add_patch(Rectangle((c[0] - 0.028, c[1] - 0.030), 0.056, 0.048,
                               facecolor=SOFT[1], edgecolor=NAVY, lw=0.9, zorder=3))
        ax.scatter([c[0]], [c[1]], s=14, color=NAVY, zorder=4)
        label(ax, c[0], c[1] - 0.062, nm, fs=7.8, color=NAVY)
    ax.plot([c1[0], P[0]], [c1[1], P[1]], color=MUTED, lw=1.0)
    ax.plot([c2[0], P[0]], [c2[1], P[1]], color=MUTED, lw=1.0)
    ax.scatter([P[0]], [P[1]], s=26, color=ACCENT, zorder=4)
    label(ax, P[0] + 0.022, P[1], "P", fs=9, color=ACCENT, ha="left")
    ax.annotate("", xy=(c1[0], c1[1] - 0.094), xytext=(c2[0], c2[1] - 0.094),
                arrowprops=dict(arrowstyle="<|-|>", color=MUTED, lw=0.9))
    label(ax, 0.5, 0.008, "基线 b", fs=8.0, color=MUTED)

    ax.add_patch(Wedge(P, 0.115, 232, 252, facecolor=SOFT[5], edgecolor=PINK,
                       lw=0.8, alpha=0.9, zorder=2))
    label(ax, P[0] - 0.115, P[1] - 0.130, r"$\beta$", fs=9.2, color=PINK)
    ax.add_patch(Wedge(c1, 0.230, 62, 71, facecolor=PINK, edgecolor="none", alpha=0.16, zorder=1))
    label(ax, 0.290, 0.430, "误差锥", fs=8.0, color=PINK, rot=74)
    label(ax, 0.030, 0.960, "夹角越大　交点越硬", fs=8.4, color=INK, ha="left")

    ax2 = axes[1]
    clean(ax2, spines=("left", "bottom"))
    beta = np.linspace(0.6, 30, 400)
    rel = 1.0 / np.sin(np.deg2rad(beta))
    ax2.plot(beta, rel, color=ACCENT, lw=1.6)
    ax2.set_yscale("log")
    ax2.set_xlabel("视差角　度", fontsize=9.0, color=MUTED)
    ax2.set_ylabel("相对深度误差　按射线误差归一", fontsize=8.6, color=MUTED)
    ax2.set_xlim(0, 30)
    ax2.grid(True, color=GRID, lw=0.7)
    ax2.set_axisbelow(True)
    for s in ("top", "right"):
        ax2.spines[s].set_visible(False)
    ax2.annotate("1 度附近放大快六十倍", xy=(1.5, 38), xytext=(7.0, 60),
                 fontsize=8.2, color=INK,
                 arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.9))
    ax2.text(0.03, 0.06, "按式 (3.9) 推算　只表示趋势", transform=ax2.transAxes,
             fontsize=7.6, color=FAINT, ha="left")
    save(fig, "03", "fig03-05")


def fig06():
    """成对回归与一次前向多视图两条路线。"""
    fig, ax = canvas(7.2, 3.9)
    ax.add_patch(Rectangle((0.020, 0.520), 0.960, 0.400, facecolor="#F8FAFC",
                           edgecolor="#E2E8F0", lw=0.8, zorder=1))
    label(ax, 0.034, 0.895, "成对回归再加对齐", fs=9.0, color=BLUE, ha="left",
          va="top", weight="bold")
    up = ["图像对", "点图与置信度", "加权全局对齐", "场景"]
    ux = [0.045, 0.250, 0.500, 0.775]
    for x, t in zip(ux, up):
        box(ax, x, 0.615, 0.165, 0.140, t, fc="white", ec=BLUE, fs=8.4)
    for i in range(3):
        arrow(ax, (ux[i] + 0.167, 0.685), (ux[i + 1] - 0.002, 0.685), color=MUTED, lw=1.1)
    label(ax, 0.332, 0.578, "每对一份局部解", fs=7.4, color=MUTED)
    label(ax, 0.582, 0.578, "低置信度压权", fs=7.4, color=MUTED)
    label(ax, 0.966, 0.578, "缝的时候最易坏", fs=7.4, color=PINK, ha="right")

    ax.add_patch(Rectangle((0.020, 0.075), 0.960, 0.400, facecolor="#FDFBFA",
                           edgecolor="#EDE4E0", lw=0.8, zorder=1))
    label(ax, 0.034, 0.450, "一次前向多视图", fs=9.0, color=PINK, ha="left",
          va="top", weight="bold")
    dn = ["V 张视图", "帧内注意力", "全局注意力", "位姿 深度 点图"]
    dx = [0.045, 0.250, 0.465, 0.705]
    dw = [0.165, 0.165, 0.190, 0.230]
    for x, w, t in zip(dx, dw, dn):
        box(ax, x, 0.170, w, 0.140, t, fc="white", ec=PINK, fs=8.4)
    for i in range(3):
        arrow(ax, (dx[i] + dw[i] + 0.004, 0.240), (dx[i + 1] - 0.004, 0.240), color=MUTED, lw=1.1)
    arrow(ax, (0.540, 0.322), (0.360, 0.322), color=MUTED, lw=0.9, ls=(0, (3, 2)),
          style="-|>", ms=7, rad=0.38)
    label(ax, 0.450, 0.408, "交替若干层", fs=7.4, color=MUTED)
    label(ax, 0.930, 0.130, "分布外就整体崩", fs=7.4, color=PINK, ha="right")
    label(ax, 0.030, 0.028, "左边每步可查　右边一次到位　代价不同", fs=8.2, color=FAINT, ha="left")
    save(fig, "03", "fig03-06")


fig04()
fig05()
fig06()
