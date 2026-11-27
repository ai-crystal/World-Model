# -*- coding: utf-8 -*-
"""第 4 章插图：两条生成路线、编辑性与一致性的取舍。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.1, 4.2)
    box(ax, 0.012, 0.445, 0.125, 0.135, "提示或图像", fc="white", ec=NAVY, fs=8.6)

    ax.add_patch(Rectangle((0.175, 0.545), 0.79, 0.365, facecolor="#F8FAFC",
                           edgecolor="#E2E8F0", lw=0.8, zorder=1))
    label(ax, 0.190, 0.885, "显式三维路线", fs=9.0, color=BLUE, weight="bold", ha="left", va="top")
    up = ["布局", "几何与外观", "三维场景"]
    ux = [0.195, 0.425, 0.655]; uw = 0.170
    for x, t in zip(ux, up):
        box(ax, x, 0.630, uw, 0.140, t, fc="white", ec=BLUE, fs=8.8)
    for i in range(2):
        arrow(ax, (ux[i] + uw + 0.010, 0.700), (ux[i + 1] - 0.010, 0.700), color=MUTED, lw=1.2)
    for x, t in zip(ux, ["可干预", "可重生成", "可导出 可漫游"]):
        label(ax, x + uw / 2, 0.585, t, fs=7.6, color=ACCENT)

    ax.add_patch(Rectangle((0.175, 0.075), 0.79, 0.365, facecolor="#FDFBFA",
                           edgecolor="#EDE4E0", lw=0.8, zorder=1))
    label(ax, 0.190, 0.415, "视频生成路线", fs=9.0, color=PINK, weight="bold", ha="left", va="top")
    dn = ["动作或相机位姿", "逐帧生成", "隐状态记忆"]
    dx = [0.195, 0.410, 0.625]; dw = 0.160
    for x, t in zip(dx, dn):
        box(ax, x, 0.170, dw, 0.140, t, fc="white", ec=PINK, fs=8.4)
    for i in range(2):
        arrow(ax, (dx[i] + dw + 0.010, 0.240), (dx[i + 1] - 0.010, 0.240), color=MUTED, lw=1.2)
    curve_arrow(ax, [(0.705, 0.168), (0.705, 0.122), (0.275, 0.122), (0.275, 0.168)],
                color=PINK, lw=1.0, ms=8)
    label(ax, 0.490, 0.098, "把上一帧接回去", fs=7.4, color=PINK)

    arrow(ax, (0.140, 0.520), (0.172, 0.660), color=FAINT, lw=1.0, rad=-0.15)
    arrow(ax, (0.140, 0.490), (0.172, 0.280), color=FAINT, lw=1.0, rad=0.15)
    label(ax, 0.080, 0.395, "同一个输入", fs=7.6, color=MUTED)
    save(fig, "04", "fig04-03")


def fig02():
    fig, ax = plt.subplots(figsize=(6.5, 3.9))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    clean(ax, spines=("left", "bottom"))
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel("可编辑性　越往右越能改", fontsize=9.2, color=MUTED, labelpad=7)
    ax.set_ylabel("一致性　越往上越不容易崩", fontsize=9.2, color=MUTED, labelpad=7)
    items = [(2.0, 8.6, "扫描重建", GREEN), (3.4, 6.6, "生成式场景", BLUE),
             (7.9, 3.0, "视频生成", PINK), (6.2, 5.6, "文生三维对象", GOLD)]
    for x, y, nm, c in items:
        ax.scatter([x], [y], s=340, color=c, alpha=0.13, zorder=2)
        ax.scatter([x], [y], s=44, color=c, zorder=3)
        ax.annotate(nm, (x, y), xytext=(0, -24), textcoords="offset points",
                    ha="center", va="top", fontsize=9.2, color=INK)
    ax.text(8.6, 8.4, "又可控\n又一致", fontsize=8.6, color=FAINT, ha="center")
    ax.plot([8.0, 8.0], [8.1, 8.7], color=GRID, lw=0.9, ls=(0, (3, 2)))
    ax.plot([7.6, 8.6], [8.4, 8.4], color=GRID, lw=0.9, ls=(0, (3, 2)))
    label(ax, 5.0, 0.5, "位置只表示倾向　不是评分", fs=7.8, color=FAINT)
    save(fig, "04", "fig04-04")


fig01()
fig02()


def fig03():
    """两阶段生成：骨架与外观。"""
    fig, ax = canvas(7.2, 3.9)
    ax.plot([0.375, 0.375], [0.060, 0.930], color=GRID, lw=0.9, ls=(0, (4, 3)))
    label(ax, 0.200, 0.940, "第一段　骨架", fs=9.0, color=BLUE, weight="bold", ha="center")
    label(ax, 0.640, 0.940, "第二段　外观", fs=9.0, color=ACCENT, weight="bold", ha="center")

    rows_l = [(0.700, "提示 布局 图像"), (0.410, "占用或体块生成"), (0.120, "粗骨架")]
    for y, t in rows_l:
        box(ax, 0.060, y, 0.250, 0.140, t, fc="white", ec=BLUE, fs=8.6)
    for i in range(2):
        arrow(ax, (0.185, rows_l[i][0] - 0.002), (0.185, rows_l[i + 1][0] + 0.142), color=MUTED, lw=1.1)

    rows_r = [(0.700, "多视角参考图"), (0.410, "高斯优化"), (0.120, "场景与网格导出")]
    for y, t in rows_r:
        box(ax, 0.430, y, 0.250, 0.140, t, fc="white", ec=ACCENT, fs=8.6)
    arrow(ax, (0.555, 0.698), (0.555, 0.552), color=MUTED, lw=1.1)
    arrow(ax, (0.555, 0.408), (0.555, 0.262), color=MUTED, lw=1.1)

    arrow(ax, (0.312, 0.250), (0.428, 0.430), color=BLUE, lw=1.2, ms=9, rad=0.10)
    arrow(ax, (0.428, 0.452), (0.314, 0.262), color=PINK, lw=1.0, ms=8, ls=(0, (3, 2)), rad=0.10)
    label(ax, 0.400, 0.482, "先验", fs=7.2, color=BLUE)
    label(ax, 0.400, 0.232, "绑定", fs=7.2, color=PINK)

    label(ax, 0.060, 0.045, "第一段错　墙位歪、门净宽不对", fs=7.8, color=MUTED, ha="left")
    label(ax, 0.430, 0.045, "第二段错　纹理贴着歪墙也自洽", fs=7.8, color=MUTED, ha="left")
    save(fig, "04", "fig04-01")


def fig04_edit():
    """三层编辑操作。"""
    fig, ax = canvas(7.2, 3.7)
    layers = [
        (0.660, 0.480, "结构级", "改形状 删物体后补洞", "先验补全模型", "十秒以上", PINK),
        (0.400, 0.545, "区域级", "选中一件东西挪动或替换", "实例划分", "秒", GOLD),
        (0.140, 0.610, "参数级", "整块平移 旋转 换材质", "只需高斯集合", "毫秒", GREEN),
    ]
    for y, w, nm, what, need, cost, c in layers:
        box(ax, 0.030, y, w, 0.180, "", fc="white", ec=c, lw=1.1)
        ax.add_patch(Rectangle((0.030, y), 0.008, 0.180, facecolor=c, edgecolor="none", zorder=4))
        label(ax, 0.052, y + 0.128, nm, fs=9.2, color=c, ha="left", weight="bold")
        label(ax, 0.052, y + 0.062, what, fs=8.0, color=INK, ha="left")
        label(ax, 0.655, y + 0.128, need, fs=8.0, color=MUTED, ha="left")
        label(ax, 0.655, y + 0.062, cost, fs=8.6, color=c, ha="left", weight="bold")
    for y0, y1 in ((0.660, 0.582), (0.400, 0.322)):
        arrow(ax, (0.905, y0 - 0.012), (0.905, y1 + 0.012), color=FAINT, lw=1.0, ms=8)
    label(ax, 0.948, 0.500, "越往下越自由", fs=8.0, color=FAINT, rot=90)
    label(ax, 0.030, 0.075, "参数级不需要重训　但阴影烘在别的高斯里　不会跟着走", fs=8.2, color=MUTED, ha="left")
    save(fig, "04", "fig04-02")


def fig05():
    """四项几何体检。"""
    fig, ax = canvas(7.2, 2.9)
    W, H, Y = 0.205, 0.470, 0.310
    xs = [0.020, 0.262, 0.504, 0.746]
    titles = ["墙地平面性", "表面闭合性", "构件穿模", "尺度合理性"]
    judges = ["法向离散度小于 3 度", "边界边为零", "包围体不相交", "门净高 1.9 到 2.2 米"]

    for x, t, j in zip(xs, titles, judges):
        ax.add_patch(Rectangle((x, Y), W, H, facecolor="#FCFCFD", edgecolor="#E5E7EB", lw=0.8, zorder=1))
        label(ax, x + 0.012, Y + H - 0.038, t, fs=8.8, color=INK, ha="left", weight="bold")
        label(ax, x + 0.012, Y - 0.060, j, fs=7.6, color=MUTED, ha="left")

    # 1 平面性
    x = xs[0]
    rng = np.random.default_rng(5)
    px = x + 0.030 + 0.145 * rng.random(90)
    py = Y + 0.150 + 0.038 * rng.normal(size=90)
    ax.scatter(px, py, s=6, color=SLATE, alpha=0.55, linewidths=0, zorder=3)
    ax.plot([x + 0.030, x + 0.175], [Y + 0.150, Y + 0.150], color=BLUE, lw=1.1, zorder=4)
    ax.add_patch(Wedge((x + 0.100, Y + 0.150), 0.075, 58, 82, facecolor=SOFT[5],
                       edgecolor=PINK, lw=0.8, alpha=0.9, zorder=2))
    label(ax, x + 0.102, Y + 0.262, "偏差角", fs=7.6, color=PINK)

    # 2 闭合性
    x = xs[1]
    ax.add_patch(Rectangle((x + 0.045, Y + 0.110), 0.115, 0.140, facecolor="none",
                           edgecolor=SLATE, lw=1.0, zorder=3))
    ax.plot([x + 0.100, x + 0.116], [Y + 0.110, Y + 0.110], color="white", lw=3.0, zorder=4)
    ax.plot([x + 0.098, x + 0.104], [Y + 0.110, Y + 0.104], color=PINK, lw=1.2, zorder=5)
    ax.plot([x + 0.110, x + 0.118], [Y + 0.110, Y + 0.116], color=PINK, lw=1.2, zorder=5)
    label(ax, x + 0.102, Y + 0.062, "开口", fs=7.6, color=PINK)

    # 3 穿模
    x = xs[2]
    ax.add_patch(Rectangle((x + 0.030, Y + 0.120), 0.095, 0.080, facecolor=SOFT[1],
                           edgecolor=BLUE, lw=0.9, zorder=3))
    ax.add_patch(Rectangle((x + 0.080, Y + 0.160), 0.095, 0.080, facecolor=SOFT[0],
                           edgecolor=GOLD, lw=0.9, alpha=0.85, zorder=4))
    ax.add_patch(Rectangle((x + 0.080, Y + 0.160), 0.045, 0.040, facecolor=PINK,
                           edgecolor="none", alpha=0.30, zorder=5))
    label(ax, x + 0.102, Y + 0.062, "相交体积", fs=7.6, color=PINK)

    # 4 尺度
    x = xs[3]
    ax.plot([x + 0.060, x + 0.060], [Y + 0.100, Y + 0.265], color=SLATE, lw=1.3, zorder=3)
    ax.plot([x + 0.150, x + 0.150], [Y + 0.100, Y + 0.265], color=SLATE, lw=1.3, zorder=3)
    ax.plot([x + 0.060, x + 0.150], [Y + 0.265, Y + 0.265], color=SLATE, lw=1.3, zorder=3)
    ax.plot([x + 0.040, x + 0.170], [Y + 0.100, Y + 0.100], color=SLATE, lw=1.3, zorder=3)
    ax.annotate("", xy=(x + 0.105, Y + 0.108), xytext=(x + 0.105, Y + 0.258),
                arrowprops=dict(arrowstyle="<|-|>", color=ACCENT, lw=0.9))
    label(ax, x + 0.158, Y + 0.180, "净高", fs=7.6, color=ACCENT, ha="left")

    label(ax, 0.020, 0.955, "四项检查都不需要人工看图　跑一遍几十秒", fs=8.4, color=FAINT, ha="left")
    save(fig, "04", "fig04-05")


fig03()
fig04_edit()
fig05()
