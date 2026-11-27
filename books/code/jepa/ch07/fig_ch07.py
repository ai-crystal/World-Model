# -*- coding: utf-8 -*-
"""第 7 章插图：特征空间规划循环 / 两类世界模型结构 / 滚动时域重规划。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig1():
    fig, ax = canvas(7.0, 3.6)

    box(ax, 0.025, 0.620, 0.135, 0.110, "当前观测", fc="white", ec=SLATE, fs=8.6)
    box(ax, 0.025, 0.250, 0.135, 0.110, "目标观测", fc="white", ec=SLATE, fs=8.6)
    box(ax, 0.205, 0.560, 0.115, 0.230, "编码器", fc="#F3F4F6", ec=MUTED, fs=8.8)
    arrow(ax, (0.162, 0.675), (0.202, 0.675), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    arrow(ax, (0.162, 0.305), (0.202, 0.305), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)

    ax.add_patch(Ellipse((0.372, 0.675), 0.062, 0.088, facecolor="#EEF2FF",
                         edgecolor=BLUE, lw=1.1, zorder=3))
    label(ax, 0.372, 0.675, r"$\mathbf{s}_t$", fs=9.2, color=BLUE)
    ax.add_patch(Ellipse((0.372, 0.305), 0.062, 0.088, facecolor="#EEF2FF",
                         edgecolor=BLUE, lw=1.1, zorder=3))
    label(ax, 0.372, 0.305, r"$\mathbf{s}^{*}$", fs=9.2, color=BLUE)
    arrow(ax, (0.320, 0.648), (0.340, 0.648), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    arrow(ax, (0.320, 0.322), (0.340, 0.322), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)

    box(ax, 0.470, 0.600, 0.150, 0.115, "动作条件\n预测器", fc="white", ec=ACCENT, fs=8.4)
    arrow(ax, (0.405, 0.662), (0.467, 0.658), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    box(ax, 0.470, 0.400, 0.150, 0.110, "采样动作序列\n(CEM)", fc="white", ec=BLUE, fs=7.8)
    arrow(ax, (0.545, 0.514), (0.545, 0.596), color=BLUE, lw=1.1, shrinkA=1, shrinkB=1)

    ax.add_patch(Rectangle((0.665, 0.605), 0.140, 0.105, facecolor="#EEF2FF",
                           edgecolor=BLUE, lw=1.0, zorder=3))
    label(ax, 0.735, 0.657, r"$\hat{\mathbf{s}}_{t+k}$", fs=9.2, color=BLUE)
    arrow(ax, (0.622, 0.657), (0.662, 0.657), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)

    box(ax, 0.665, 0.400, 0.140, 0.105, "代价", fc="#FDF2E9", ec=GOLD, fs=8.6)
    arrow(ax, (0.735, 0.602), (0.735, 0.508), color=GOLD, lw=1.1, shrinkA=1, shrinkB=1)
    arrow(ax, (0.404, 0.318), (0.680, 0.396), color=FAINT, lw=1.0, rad=0.12,
          shrinkA=2, shrinkB=2)

    box(ax, 0.470, 0.190, 0.150, 0.100, "选最优\n执行第一步", fc="white", ec=INK, fs=8.0)
    arrow(ax, (0.735, 0.398), (0.566, 0.293), color=FAINT, lw=1.0, shrinkA=2, shrinkB=2)
    curve_arrow(ax, [(0.468, 0.215), (0.130, 0.215), (0.092, 0.380), (0.092, 0.616)],
                color=INK, lw=1.1, ms=7)
    label(ax, 0.300, 0.252, "重新观测", fs=7.8, color=MUTED)
    label(ax, 0.850, 0.235, "无解码器\n不还原像素", fs=7.8, color=FAINT, ha="center")
    save(fig, "07", "fig07-01")


def fig2():
    fig, ax = canvas(7.0, 3.9)

    # 上半：潜空间世界模型
    ax.add_patch(Rectangle((0.020, 0.545), 0.960, 0.400, facecolor="#FCFCFD",
                           edgecolor="#E5E7EB", lw=0.8, zorder=0))
    label(ax, 0.035, 0.910, "潜空间世界模型", fs=9.0, color=NAVY, weight="bold", ha="left")
    box(ax, 0.040, 0.660, 0.095, 0.100, "观测", fc="white", ec=SLATE, fs=8.2)
    box(ax, 0.165, 0.660, 0.105, 0.100, "编码器", fc="white", ec=ACCENT, fs=8.2)
    ax.add_patch(Ellipse((0.330, 0.710), 0.058, 0.078, facecolor="#EEF2FF",
                         edgecolor=BLUE, lw=1.0, zorder=3))
    label(ax, 0.330, 0.710, r"$\mathbf{s}$", fs=8.8, color=BLUE)
    box(ax, 0.400, 0.660, 0.105, 0.100, "动力学", fc="white", ec=ACCENT, fs=8.2)
    box(ax, 0.540, 0.660, 0.100, 0.100, "解码器", fc="white", ec=ACCENT, fs=8.2)
    box(ax, 0.675, 0.660, 0.095, 0.100, "奖励头", fc="white", ec=ACCENT, fs=8.2)
    box(ax, 0.805, 0.660, 0.130, 0.100, "重建 + 奖励\n损失", fc="#FDF2E9", ec=GOLD, fs=7.8)
    for a, b in [((0.137, 0.710), (0.163, 0.710)), ((0.272, 0.710), (0.300, 0.710)),
                 ((0.360, 0.710), (0.398, 0.710)), ((0.507, 0.710), (0.538, 0.710)),
                 ((0.642, 0.710), (0.673, 0.710)), ((0.772, 0.710), (0.803, 0.710))]:
        arrow(ax, a, b, color=FAINT, lw=0.9, shrinkA=1, shrinkB=1)
    label(ax, 0.480, 0.600, "三个头一起训，潜状态由重建与奖励塑造", fs=8.0, color=MUTED)

    # 下半：特征空间规划
    ax.add_patch(Rectangle((0.020, 0.075), 0.960, 0.400, facecolor="#FCFCFD",
                           edgecolor="#E5E7EB", lw=0.8, zorder=0))
    label(ax, 0.035, 0.440, "特征空间规划", fs=9.0, color=NAVY, weight="bold", ha="left")
    box(ax, 0.040, 0.190, 0.095, 0.100, "观测", fc="white", ec=SLATE, fs=8.2)
    box(ax, 0.165, 0.190, 0.105, 0.100, "", fc="#F3F4F6", ec=MUTED)
    label(ax, 0.2175, 0.257, "编码器", fs=8.2, color=INK)
    label(ax, 0.2175, 0.215, "冻结", fs=7.4, color=MUTED)
    ax.add_patch(Ellipse((0.330, 0.240), 0.058, 0.078, facecolor="#EEF2FF",
                         edgecolor=BLUE, lw=1.0, zorder=3))
    label(ax, 0.330, 0.240, r"$\mathbf{s}$", fs=8.8, color=BLUE)
    box(ax, 0.400, 0.190, 0.125, 0.100, "", fc="white", ec=ACCENT)
    label(ax, 0.4625, 0.257, "预测器", fs=8.2, color=INK)
    label(ax, 0.4625, 0.215, "只训这一块", fs=7.2, color=ACCENT)
    box(ax, 0.560, 0.190, 0.120, 0.100, "代价", fc="#FDF2E9", ec=GOLD, fs=8.2)
    for a, b in [((0.137, 0.240), (0.163, 0.240)), ((0.272, 0.240), (0.300, 0.240)),
                 ((0.360, 0.240), (0.398, 0.240)), ((0.527, 0.240), (0.558, 0.240))]:
        arrow(ax, a, b, color=FAINT, lw=0.9, shrinkA=1, shrinkB=1)
    ax.add_patch(Rectangle((0.720, 0.190), 0.150, 0.100, facecolor="white",
                           edgecolor=FAINT, lw=0.9, ls=(0, (3, 2)), zorder=2))
    label(ax, 0.795, 0.240, "无解码器", fs=8.0, color=FAINT)
    label(ax, 0.500, 0.125, "表征由预训练决定，规划器只学动作的效果", fs=8.0, color=MUTED)
    save(fig, "07", "fig07-02")


def fig3():
    fig, ax = canvas(6.8, 2.6)

    ax.plot([0.04, 0.96], [0.50, 0.50], color=INK, lw=1.1, zorder=2)
    for i in range(9):
        x = 0.06 + i * 0.105
        ax.plot([x, x], [0.465, 0.535], color=FAINT, lw=0.8, zorder=1)
    for i, x in enumerate([0.06, 0.165, 0.270, 0.375]):
        ax.scatter([x], [0.50], s=26, color=INK, zorder=4)
        label(ax, x, 0.442, f"$t_{{{i}}}$" if i else "$t_0$", fs=8.0, color=INK)

    # 推演区间
    ax.add_patch(Rectangle((0.060, 0.560), 0.420, 0.075, facecolor="#FDF2E9",
                           edgecolor=GOLD, lw=0.9, zorder=3))
    label(ax, 0.270, 0.598, "推演 7 步，只信到这里", fs=8.2, color=GOLD)
    for x in [0.060 + i * 0.07 for i in range(7)]:
        ax.scatter([x], [0.520], s=16, color=GOLD, zorder=5, marker="v")

    # 重规划
    curve_arrow(ax, [(0.480, 0.500), (0.560, 0.500), (0.560, 0.640), (0.600, 0.640)],
                color=BLUE, lw=1.1, ms=7)
    ax.add_patch(Rectangle((0.600, 0.560), 0.330, 0.078, facecolor="#EFF4FF",
                           edgecolor=BLUE, lw=0.9, zorder=3, alpha=0.7))
    label(ax, 0.765, 0.599, "重新观测后重算下一轮", fs=8.2, color=BLUE)

    label(ax, 0.112, 0.345, "真实执行", fs=8.0, color=MUTED)
    ax.plot([0.060, 0.165], [0.395, 0.395], color=MUTED, lw=0.9)
    ax.plot([0.060, 0.060], [0.395, 0.505], color=MUTED, lw=0.6, ls=(0, (2, 2)))
    ax.plot([0.165, 0.165], [0.395, 0.505], color=MUTED, lw=0.6, ls=(0, (2, 2)))
    label(ax, 0.380, 0.345, "被丢弃的计划", fs=8.0, color=FAINT)
    ax.plot([0.180, 0.480], [0.395, 0.395], color=FAINT, lw=0.9, ls=(0, (3, 2)))
    ax.plot([0.480, 0.480], [0.395, 0.505], color=FAINT, lw=0.6, ls=(0, (2, 2)))
    save(fig, "07", "fig07-05")


def fig4():
    """CEM 的分布收缩与丢掉的多模态。"""
    fig, ax = canvas(7.0, 3.6)
    rng = np.random.default_rng(7)

    ax.set_xlim(-0.02, 1.24)
    ax.set_ylim(-0.02, 1.02)

    gx, gy = np.meshgrid(np.linspace(0, 1, 300), np.linspace(0, 1, 300))
    c1 = 9.0 * ((gx - 0.30) ** 2 + 1.6 * (gy - 0.62) ** 2)
    c2 = 9.0 * ((gx - 0.70) ** 2 + 1.6 * (gy - 0.26) ** 2)
    k = 0.055
    cost = -k * np.log(np.exp(-c1 / k) + np.exp(-c2 / k))
    ax.contour(gx, gy, cost, levels=[0.05, 0.15, 0.30, 0.50, 0.75, 1.05, 1.45],
               colors="#C7CBD1", linewidths=0.7, zorder=1)
    ax.add_patch(Rectangle((0, 0), 1, 1, facecolor="none", edgecolor=GRID, lw=0.9, zorder=2))

    its = [((0.50, 0.50), (0.115, 0.105), "#B6BCC6", 0.32),
           ((0.37, 0.585), (0.058, 0.052), "#6B7280", 0.55),
           ((0.305, 0.615), (0.026, 0.024), ACCENT, 0.95)]
    for (mx, my), (sx, sy), c, a in its:
        px = rng.normal(mx, sx, 70)
        py = rng.normal(my, sy, 70)
        ax.scatter(px, py, s=6, color=c, alpha=a, linewidths=0, zorder=4)
        ax.add_patch(Ellipse((mx, my), 2 * sx, 2 * sy, fill=False,
                             edgecolor=c, lw=1.0, zorder=5, ls=(0, (4, 2))))

    # 第二个模态
    ax.scatter([0.70], [0.26], s=24, facecolor="white", edgecolor=BLUE, lw=1.1, zorder=6)
    ax.annotate("另一个低代价区\n收缩后不再被采到", xy=(0.70, 0.26), xytext=(0.505, 0.035),
                fontsize=7.8, color=BLUE, ha="center", va="bottom",
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=0.8,
                                shrinkA=4, shrinkB=8))

    # 迭代说明放在右侧留白
    notes = [("#B6BCC6", "第 1 次　覆盖全域"), ("#6B7280", "第 2 次　向低代价一侧收"),
             (ACCENT, "第 3 次　收成窄带")]
    for i, (c, t) in enumerate(notes):
        y = 0.90 - i * 0.085
        ax.scatter([1.035], [y], s=16, color=c, zorder=5, clip_on=False)
        ax.text(1.055, y, t, fontsize=7.4, color=INK, va="center")

    ax.text(0.012, 0.975, "灰线为代价等高线", fontsize=7.4, color=FAINT, va="top")
    save(fig, "07", "fig07-03")


def fig5():
    """动作注入的两条路径。"""
    fig, ax = canvas(7.0, 3.7)

    # 上：拼接
    band(ax, 0.02, 0.535, 0.96, 0.44, "拼接　动作作为额外 token", tc=NAVY, fs=8.8, z=0)
    box(ax, 0.045, 0.780, 0.125, 0.085, "状态 token", fc="white", ec=SLATE, fs=8.0)
    box(ax, 0.045, 0.655, 0.125, 0.085, "动作", fc="white", ec=BLUE, fs=8.0)
    box(ax, 0.205, 0.655, 0.100, 0.085, "MLP", fc="#EEF2FF", ec=BLUE, fs=8.0)
    box(ax, 0.340, 0.655, 0.135, 0.085, "动作 token", fc="#EEF2FF", ec=BLUE, fs=7.8)
    box(ax, 0.520, 0.640, 0.175, 0.175, "注意力块\n序列变长", fc="white", ec=ACCENT, fs=8.0)
    box(ax, 0.740, 0.700, 0.120, 0.085, "下一帧表征", fc="white", ec=INK, fs=7.4)

    arrow(ax, (0.172, 0.822), (0.516, 0.790), color=FAINT, lw=1.0, shrinkA=2, shrinkB=2)
    arrow(ax, (0.172, 0.697), (0.202, 0.697), color=BLUE, lw=1.0, shrinkA=2, shrinkB=2)
    arrow(ax, (0.307, 0.697), (0.337, 0.697), color=BLUE, lw=1.0, shrinkA=2, shrinkB=2)
    arrow(ax, (0.477, 0.700), (0.516, 0.710), color=BLUE, lw=1.0, shrinkA=2, shrinkB=2)
    arrow(ax, (0.698, 0.742), (0.736, 0.742), color=FAINT, lw=1.0, shrinkA=2, shrinkB=2)
    label(ax, 0.795, 0.598, "影响范围　新加的 token", fs=7.2, color=MUTED, ha="left")

    # 下：调制
    band(ax, 0.02, 0.055, 0.96, 0.44, "调制　动作生成逐层缩放与偏移", tc=NAVY, fs=8.8, z=0)
    box(ax, 0.045, 0.250, 0.125, 0.085, "动作", fc="white", ec=BLUE, fs=8.0)
    box(ax, 0.205, 0.250, 0.100, 0.085, "MLP", fc="#EEF2FF", ec=BLUE, fs=8.0)
    box(ax, 0.340, 0.235, 0.135, 0.115, "缩放 γ\n偏移 β", fc="#EEF2FF", ec=BLUE, fs=7.8)
    box(ax, 0.520, 0.235, 0.175, 0.130, "归一化层\n逐层调制", fc="white", ec=ACCENT, fs=8.0)
    box(ax, 0.740, 0.250, 0.120, 0.085, "下一帧表征", fc="white", ec=INK, fs=7.4)
    box(ax, 0.555, 0.110, 0.120, 0.072, "状态 token", fc="white", ec=SLATE, fs=7.8)

    arrow(ax, (0.172, 0.292), (0.202, 0.292), color=BLUE, lw=1.0, shrinkA=2, shrinkB=2)
    arrow(ax, (0.307, 0.292), (0.337, 0.292), color=BLUE, lw=1.0, shrinkA=2, shrinkB=2)
    arrow(ax, (0.477, 0.292), (0.516, 0.292), color=BLUE, lw=1.0, shrinkA=2, shrinkB=2)
    arrow(ax, (0.698, 0.292), (0.736, 0.292), color=FAINT, lw=1.0, shrinkA=2, shrinkB=2)
    arrow(ax, (0.615, 0.186), (0.615, 0.231), color=FAINT, lw=1.0, shrinkA=2, shrinkB=2)
    label(ax, 0.795, 0.150, "影响范围　全部位置", fs=7.2, color=MUTED, ha="left")

    save(fig, "07", "fig07-04")


def fig6():
    """一次决策的时间预算。"""
    fig, ax = new(6.8, 2.7)
    ax.set_xlim(0, 520)
    ax.set_ylim(0, 1)
    clean(ax, grid=False, spines=("bottom",))
    ax.set_yticks([])

    segs = [(0, 10, "", "#E5E7EB", INK),
            (10, 260, "规划　25 次串行前向", "#FDE9D0", ACCENT),
            (270, 200, "执行与等待", "#DBEAFE", BLUE)]
    for s, w, lab, fc, tc in segs:
        ax.add_patch(Rectangle((s, 0.36), w, 0.30, facecolor=fc, edgecolor="white", lw=1.2, zorder=3))
        ax.text(s + w / 2, 0.51, lab, fontsize=8.4, color=tc, ha="center", va="center", zorder=4)

    # 规划段内部的迭代分块
    for i in range(5):
        x = 10 + i * 50
        ax.plot([x, x], [0.36, 0.44], color=ACCENT, lw=0.8, zorder=5)
    ax.plot([260, 260], [0.30, 0.66], color=ACCENT, lw=1.0, ls=(0, (3, 2)), zorder=5)
    ax.annotate("编码 10 毫秒", xy=(9, 0.35), xytext=(46, 0.275), fontsize=7.8, color=MUTED,
                ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color=FAINT, lw=0.7, shrinkA=2, shrinkB=2))
    ax.text(150, 0.225, "每块 5 次串行推演 × 5 毫秒", fontsize=7.8, color=ACCENT, ha="left")
    ax.text(135, 0.735, "共 5 次迭代", fontsize=7.8, color=ACCENT, ha="center")

    ax.annotate("", xy=(10, 0.12), xytext=(470, 0.12),
                arrowprops=dict(arrowstyle="<|-|>", color=MUTED, lw=0.9))
    ax.text(240, 0.045, "单次决策约 0.47 秒，控制频率上限约 2 赫兹", fontsize=8.2,
            color=MUTED, ha="center")

    ax.set_xlabel("时间（毫秒）", fontsize=9)
    ax.set_xticks([0, 100, 200, 300, 400, 500])
    ax.text(0.985, 0.905, "按文中假设估算，非实测", transform=ax.transAxes, fontsize=7.6,
            color=FAINT, ha="right")
    save(fig, "07", "fig07-06")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
    fig6()
