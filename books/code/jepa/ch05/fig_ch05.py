# -*- coding: utf-8 -*-
"""第 5 章插图：管状掩码 / 三阶段训练 / 动作条件规划循环。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def _cells(i0, j0, w, h):
    return [(i, j) for i in range(i0, i0 + w) for j in range(j0, j0 + h)]


def _grid(ax, x0, y0, w, h, n, cells, color=ACCENT, base="#F3F4F6"):
    cw, ch = w / n, h / n
    ax.add_patch(Rectangle((x0, y0), w, h, facecolor=base, edgecolor="#D1D5DB", lw=0.6,
                           zorder=1))
    for (i, j) in cells:
        ax.add_patch(Rectangle((x0 + i * cw, y0 + j * ch), cw, ch, facecolor=color,
                               edgecolor="none", alpha=0.85, zorder=2))
    grid(ax, x0, y0, w, h, n, n, color="#D1D5DB", lw=0.45)


def fig1():
    fig, ax = canvas(7.0, 3.0)

    label(ax, 0.155, 0.880, "图像上的块", fs=9.2, color=NAVY, weight="bold")
    _grid(ax, 0.045, 0.310, 0.220, 0.340, 10, _cells(3, 3, 4, 4))
    label(ax, 0.155, 0.245, "单帧，挖一个矩形", fs=8.4, color=MUTED)
    label(ax, 0.278, 0.520, "上下文" + chr(10) + "就在四周", fs=8.2, color=MUTED, ha="left")

    label(ax, 0.680, 0.880, "视频上的管", fs=9.2, color=NAVY, weight="bold")
    xs = [0.395, 0.545, 0.695, 0.845]
    cells = _cells(3, 3, 4, 4)
    for x0 in xs:
        _grid(ax, x0, 0.310, 0.115, 0.340, 10, cells, color=ACCENT)
    for i in range(len(xs) - 1):
        for yy in (0.310 + 0.34 * 0.32, 0.310 + 0.34 * 0.68):
            ax.plot([xs[i] + 0.115, xs[i + 1]], [yy, yy], color=ACCENT, lw=0.8,
                    ls=(0, (2, 2)), alpha=0.7, zorder=4)
    label(ax, 0.4525, 0.245, "t", fs=8.4, color=MUTED)
    label(ax, 0.9025, 0.245, "t+3", fs=8.4, color=MUTED)
    arrow(ax, (0.600, 0.170), (0.700, 0.170), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    label(ax, 0.650, 0.125, "时间", fs=8.4, color=MUTED)

    label(ax, 0.560, 0.760, "同一位置贯穿所有帧", fs=8.4, color=ACCENT)
    save(fig, "05", "fig05-01")


def fig2():
    fig, ax = canvas(7.0, 3.6)

    xs = [0.030, 0.360, 0.690]
    w = 0.275
    titles = ["① 自监督预训练", "② 与语言对齐", "③ 动作条件后训练"]
    bodies = ["管状掩码\n特征预测\n编码器在训练",
              "冻结编码器\n交叉注意力接语言模型\n视频文本对",
              "冻结编码器\n训动作条件预测器\n六十小时机器人视频"]
    colors = [ACCENT, BLUE, GREEN]

    for x0, t, b, c in zip(xs, titles, bodies, colors):
        ax.add_patch(Rectangle((x0, 0.300), w, 0.470, facecolor="white", edgecolor=c,
                               lw=1.1, zorder=3))
        label(ax, x0 + w / 2, 0.720, t, fs=9.2, color=c, weight="bold")
        label(ax, x0 + w / 2, 0.520, b, fs=8.4, color=INK)
        label(ax, x0 + w / 2, 0.345, "产出：通用编码器" if x0 < 0.1 else
              ("产出：视频理解模型" if x0 < 0.4 else "产出：可规划的预测器"),
              fs=7.8, color=MUTED)

    for i in range(2):
        arrow(ax, (xs[i] + w + 0.004, 0.535), (xs[i + 1] - 0.004, 0.535), color=FAINT,
              lw=1.2, shrinkA=1, shrinkB=1)

    label(ax, 0.150, 0.215, "百万小时级视频", fs=8.2, color=MUTED)
    label(ax, 0.485, 0.215, "视频文本对", fs=8.2, color=MUTED)
    label(ax, 0.820, 0.215, "带动作的机器人视频", fs=8.2, color=MUTED)
    label(ax, 0.500, 0.105, "编码器：第一段可训练，后两段冻结", fs=8.6, color=NAVY)
    save(fig, "05", "fig05-02")


def fig3():
    fig, ax = canvas(7.0, 3.7)

    box(ax, 0.030, 0.560, 0.150, 0.110, "当前观测\n$\\mathbf{o}_t$", fc="white", ec=SLATE, fs=8.4)
    arrow(ax, (0.182, 0.615), (0.222, 0.615), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    box(ax, 0.225, 0.560, 0.135, 0.110, "冻结编码器", fc="#F3F4F6", ec=MUTED, fs=8.2)
    arrow(ax, (0.362, 0.615), (0.402, 0.615), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    ax.add_patch(Ellipse((0.440, 0.615), 0.070, 0.098, facecolor="#EEF2FF",
                         edgecolor=BLUE, lw=1.1, zorder=3))
    label(ax, 0.440, 0.615, r"$\mathbf{s}_t$", fs=9.2, color=BLUE)

    box(ax, 0.225, 0.340, 0.135, 0.105, "采样动作序列\n$\\mathbf{a}_{t:t+k}$", fc="white",
        ec=BLUE, fs=7.8)
    box(ax, 0.520, 0.420, 0.150, 0.120, "动作条件\n预测器", fc="white", ec=ACCENT, fs=8.4)
    arrow(ax, (0.362, 0.395), (0.518, 0.450), color=BLUE, lw=1.1, rad=0.08,
          shrinkA=1, shrinkB=1)
    arrow(ax, (0.478, 0.600), (0.540, 0.545), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)

    ax.add_patch(Rectangle((0.700, 0.430), 0.150, 0.110, facecolor="#EEF2FF",
                           edgecolor=BLUE, lw=1.0, zorder=3))
    label(ax, 0.775, 0.505, "未来特征", fs=8.2, color=BLUE)
    label(ax, 0.775, 0.462, r"$\hat{\mathbf{s}}_{t+k}$", fs=8.6, color=BLUE)
    arrow(ax, (0.672, 0.482), (0.697, 0.482), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)

    box(ax, 0.700, 0.660, 0.150, 0.100, "", fc="white", ec=SLATE)
    label(ax, 0.775, 0.732, "目标图像", fs=8.2, color=INK)
    label(ax, 0.775, 0.690, r"$\mathbf{o}^{*}$", fs=8.6, color=MUTED)
    arrow(ax, (0.775, 0.657), (0.775, 0.545), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    label(ax, 0.789, 0.600, "编码", fs=7.6, color=MUTED, ha="left")

    box(ax, 0.700, 0.225, 0.150, 0.110, "", fc="#FDF2E9", ec=GOLD)
    label(ax, 0.775, 0.300, "代价", fs=8.4, color=GOLD)
    label(ax, 0.775, 0.257, r"$\|\hat{\mathbf{s}}_{t+k}-\mathbf{s}^{*}\|^2$", fs=7.8, color=INK)
    arrow(ax, (0.775, 0.427), (0.775, 0.338), color=GOLD, lw=1.0, shrinkA=1, shrinkB=1)

    box(ax, 0.400, 0.150, 0.160, 0.100, "选最优序列\n只执行第一步", fc="white", ec=INK, fs=7.8)
    arrow(ax, (0.698, 0.252), (0.563, 0.202), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)

    curve_arrow(ax, [(0.398, 0.170), (0.180, 0.170), (0.105, 0.330), (0.105, 0.556)],
                color=INK, lw=1.1, ms=7)
    label(ax, 0.132, 0.208, "重新观测", fs=7.8, color=MUTED)
    save(fig, "05", "fig05-03")


def fig4():
    fig, ax = canvas(7.4, 3.3)
    n = 6
    fw = 0.075
    fh = fw * 7.4 / 3.3
    gap = 0.010
    y0 = 0.300
    panels = [(0.035, "立方体掩码", "只挖少数帧的局部", ACCENT),
              (0.365, "管状掩码", "同位置贯穿全部帧", BLUE),
              (0.695, "双管掩码", "同时挖两根分离的管", GREEN)]

    for x0, name, sub, c in panels:
        label(ax, x0 + (3 * fw + 2 * gap) / 2, 0.700, name, fs=9.4, color=c, weight="bold")
        label(ax, x0 + (3 * fw + 2 * gap) / 2, 0.630, sub, fs=8.0, color=MUTED)
        for t in range(3):
            ox = x0 + t * (fw + gap)
            for j in range(n):
                for i in range(n):
                    if name == "立方体掩码":
                        hit = (t == 1) and (2 <= i < 4) and (2 <= j < 4)
                    elif name == "管状掩码":
                        hit = (2 <= i < 4) and (2 <= j < 4)
                    else:
                        hit = ((0 <= i < 2) and (0 <= j < 2)) or ((4 <= i < 6) and (4 <= j < 6))
                    ax.add_patch(Rectangle((ox + fw * i / n, y0 + fh * j / n),
                                           fw / n, fh / n,
                                           facecolor=(c if hit else "white"),
                                           alpha=(0.82 if hit else 1.0),
                                           edgecolor=GRID, lw=0.4, zorder=3))
            ax.add_patch(Rectangle((ox, y0), fw, fh, facecolor="none", edgecolor=c,
                                   lw=1.0, zorder=6))
            label(ax, ox + fw / 2, y0 - 0.055, "t=%d" % (t + 1), fs=7.8, color=FAINT)

    label(ax, 0.500, 0.135, "三格从左到右代表时间推进，每格是一帧的俯视网格，深色为被挖掉的位置",
          fs=8.2, color=MUTED)
    frame_note(ax, "网格取 6×6，实际配置的时间跨度与空间尺寸另见正文", x=0.985, y=0.030)
    save(fig, "05", "fig05-04")


def fig5():
    fig, axes = new(7.2, 3.2, ncols=2)
    rng = np.random.default_rng(11)
    axL, axR = axes

    # 左：候选代价分布
    costs = np.concatenate([rng.gamma(2.4, 1.15, 265), rng.gamma(11.0, 1.25, 35)]) + 1.8
    axL.hist(costs, bins=30, color=BLUE, alpha=0.25, edgecolor=BLUE, lw=0.5)
    thr = np.quantile(costs, 0.18)
    axL.axvline(thr, color=ACCENT, lw=1.3, ls=(0, (4, 3)))
    axL.annotate("保留阈值\n取代价最低的 K 条", xy=(thr, axL.get_ylim()[1] * 0.55),
                 xytext=(thr + 3.2, axL.get_ylim()[1] * 0.80), fontsize=8.2,
                 color=ACCENT, ha="left", va="center",
                 arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=0.9,
                                 shrinkA=3, shrinkB=3))
    axL.set_xlabel("候选序列的代价")
    axL.set_ylabel("候选数")
    axL.set_title("一轮采样的代价分布", fontsize=9.0, color=INK, pad=8)
    axL.text(0.97, 0.06, "示意", transform=axL.transAxes, fontsize=7.6, color=FAINT,
             ha="right")

    # 右：方差收缩
    it = np.arange(0, 6)
    for r, c, lab in [(0.05, ACCENT, "K/N = 0.05"), (0.15, BLUE, "K/N = 0.15"),
                      (0.35, GREEN, "K/N = 0.35")]:
        axR.plot(it, (1 - r) ** it, "o-", color=c, lw=1.6, ms=4, label=lab)
    axR.set_xlabel("CEM 迭代轮数")
    axR.set_ylabel("分布标准差（相对初值）")
    axR.set_title("收缩速度由保留比例决定", fontsize=9.0, color=INK, pad=8)
    axR.set_xticks(it)
    axR.legend(loc="lower left", bbox_to_anchor=(0.02, 0.02), handlelength=1.8, fontsize=8.2)
    axR.text(0.97, 0.30, "示意", transform=axR.transAxes, fontsize=7.6, color=FAINT,
             ha="right")

    for a in (axL, axR):
        clean(a, grid=True, spines=("left", "bottom"))
    fig.subplots_adjust(wspace=0.30)
    save(fig, "05", "fig05-05")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
