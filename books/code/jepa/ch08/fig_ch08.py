# -*- coding: utf-8 -*-
"""第 8 章插图：信息量与决策相关性 / 三段成本的相对关系。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig1():
    fig, ax = new(6.4, 3.4)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    clean(ax, grid=False, spines=("left", "bottom"))

    ax.add_patch(Rectangle((0.04, 0.45), 0.44, 0.50, facecolor="#EFF4FF",
                           edgecolor=BLUE, lw=0.9, ls=(0, (4, 3)), zorder=1, alpha=0.55))
    ax.text(0.06, 0.925, "表征式保留的区域", fontsize=8.2, color=BLUE, va="top")

    pts = [(0.78, 0.16, "树叶纹理", ACCENT),
           (0.90, 0.30, "背景文字", ACCENT),
           (0.66, 0.38, "光照变化", ACCENT),
           (0.52, 0.62, "物体类别", GREEN),
           (0.30, 0.80, "位置与速度", GREEN),
           (0.20, 0.60, "接触状态", GREEN),
           (0.44, 0.86, "动作方向", GREEN)]
    for x, y, t, c in pts:
        ax.scatter([x], [y], s=36, color=c, zorder=5, edgecolor="white", linewidth=0.9)
        ax.text(x + 0.022, y, t, fontsize=8.2, color=c, va="center")

    ax.set_xlabel("每个样本保留的信息量", fontsize=9)
    ax.set_ylabel("对决策的相关性", fontsize=9)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.text(0.97, 0.965, "生成式覆盖整个平面", fontsize=8.2, color=MUTED, ha="right", va="top")
    save(fig, "08", "fig08-01")


def fig2():
    fig, ax = new(6.6, 2.9)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    clean(ax, grid=False, spines=())
    ax.set_xticks([])
    ax.set_yticks([])

    rows = [("生成式", [(0.22, ACCENT, "预训练"), (0.38, GOLD, "推演"), (0.16, PINK, "解码")]),
            ("表征式", [(0.22, ACCENT, "预训练"), (0.10, GOLD, "推演"), (0.00, PINK, "解码")])]
    for i, (name, segs) in enumerate(rows):
        y = 0.60 - i * 0.30
        ax.text(0.02, y + 0.055, name, fontsize=9.4, color=INK, va="center")
        x = 0.16
        for w, c, lab in segs:
            if w <= 0:
                continue
            ax.add_patch(Rectangle((x, y), w, 0.16, facecolor=c, edgecolor="white",
                                   lw=1.0, alpha=0.85, zorder=3))
            if w > 0.09:
                ax.text(x + w / 2, y + 0.08, lab, fontsize=8.2, color="white",
                        ha="center", va="center", zorder=4)
            x += w

    ax.add_patch(Rectangle((0.16, 0.145), 0.74, 0.075, facecolor="#F3F4F6",
                           edgecolor="none", zorder=2))
    ax.text(0.17, 0.182, "解码为零，但代价是特征不可视", fontsize=8.0, color=MUTED,
            va="center")

    ax.annotate("", xy=(0.90, 0.845), xytext=(0.70, 0.845),
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.9))
    ax.text(0.905, 0.845, "总成本", fontsize=8.2, color=MUTED, va="center")
    ax.text(0.16, 0.045, "示意，只表示相对长短，不代表具体倍数", fontsize=8.0, color=FAINT)
    save(fig, "08", "fig08-02")


def fig3():
    """率失真曲线上的两个位置。"""
    fig, ax = new(6.4, 3.3)
    ax.set_xscale("log")
    clean(ax, grid=True, spines=("left", "bottom"))

    D = np.logspace(np.log10(0.002), np.log10(1.0), 400)
    R = 0.5 * np.log2(1.0 / D)
    ax.plot(D, R, color=INK, lw=1.9, zorder=3)

    marks = [(0.004, "生成式　低失真高码率", (0.0115, 4.72), "left", BLUE),
             (0.20, "表征式　高失真低码率", (0.26, 1.80), "left", ACCENT)]
    for d, name, tx, ha, c in marks:
        r = 0.5 * np.log2(1.0 / d)
        ax.plot([d, d], [0, r], color=c, lw=0.9, ls=(0, (4, 3)), zorder=2)
        ax.scatter([d], [r], s=34, color=c, zorder=5, edgecolor="white", linewidth=0.8)
        ax.annotate(name, xy=(d, r), xytext=tx,
                    fontsize=8.0, color=c, ha=ha, va="center",
                    arrowprops=dict(arrowstyle="-", color=FAINT, lw=0.7,
                                    shrinkA=3, shrinkB=4))

    ax.set_xlabel("允许的失真 D（对数轴）", fontsize=9)
    ax.set_ylabel("R(D)　比特 / 采样", fontsize=9)
    ax.set_xlim(0.002, 1.0)
    ax.set_ylim(0, 5.2)
    ax.set_yticks([0, 1, 2, 3, 4, 5])
    ax.text(0.60, 0.055, "按式 (8.4) 的高斯源形式计算，非实测", transform=ax.transAxes,
            fontsize=7.6, color=FAINT, ha="left")
    ax.text(0.985, 0.94, "允许的失真减半，码率只多一位", transform=ax.transAxes,
            fontsize=8.0, color=MUTED, va="top", ha="right")
    save(fig, "08", "fig08-04")


def fig4():
    """四类指标与四项能力的覆盖关系。"""
    fig, ax = new(6.4, 3.6)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    rows = ["像素级", "分布级", "人工或模型打分", "下游任务", "干预实验"]
    cols = ["画面质量", "时序一致", "物理规律", "表征结构"]
    # 0 无 1 弱 2 中 3 强
    M = np.array([[3, 1, 0, 0],
                  [3, 2, 1, 0],
                  [3, 2, 2, 0],
                  [0, 1, 1, 3],
                  [0, 0, 3, 3]])
    texts = [["强", "弱", "无", "无"],
             ["强", "中", "弱", "无"],
             ["强", "中", "中", "无"],
             ["无", "弱", "间接", "强"],
             ["无", "无", "强", "强"]]
    shades = ["#F3F4F6", "#DBEAFE", "#93B4F5", "#1D4ED8"]

    x0, y0 = 0.235, 0.115
    cw, chh = 0.175, 0.150
    for i in range(len(rows)):
        for j in range(len(cols)):
            v = M[i, j]
            x = x0 + j * cw
            y = y0 + (len(rows) - 1 - i) * chh
            ax.add_patch(Rectangle((x, y), cw, chh, facecolor=shades[v],
                                   edgecolor="white", lw=1.4, zorder=2))
            tc = "white" if v == 3 else INK
            ax.text(x + cw / 2, y + chh / 2, texts[i][j], fontsize=8.4, color=tc,
                    ha="center", va="center", zorder=3)

    for i, r in enumerate(rows):
        y = y0 + (len(rows) - 1 - i) * chh
        ax.text(x0 - 0.015, y + chh / 2, r, fontsize=8.4, color=INK, ha="right", va="center")
    for j, c in enumerate(cols):
        x = x0 + j * cw
        ax.text(x + cw / 2, y0 + len(rows) * chh + 0.030, c, fontsize=8.4, color=NAVY,
                ha="center", va="bottom")

    lx, ly = 0.31, 0.005
    for i, (s, t) in enumerate(zip(shades, ["无", "弱", "中", "强"])):
        ax.add_patch(Rectangle((lx + i * 0.115, ly), 0.030, 0.026, facecolor=s,
                               edgecolor=GRID, lw=0.6, zorder=2))
        ax.text(lx + i * 0.115 + 0.040, ly + 0.013, t, fontsize=7.6, color=MUTED, va="center")
    save(fig, "08", "fig08-05")


def fig5():
    """生成 1 秒视频的三类串行步数。"""
    fig, ax = new(6.4, 2.9)
    ax.set_xscale("log")
    clean(ax, grid=True, spines=("left", "bottom"))

    names = ["自回归\n逐 token", "扩散\n多步采样", "特征预测\n逐帧推演"]
    steps = [2560, 50, 5]
    par = ["每步 1 个 token", "每步全部 2560 个 token", "每步 256 个 token"]
    colors = [PINK, GOLD, BLUE]

    ypos = [2.0, 1.0, 0.0]
    for y, s, n, p, c in zip(ypos, steps, names, par, colors):
        ax.barh(y, s, height=0.52, color=c, alpha=0.85, zorder=3)
        ax.text(s * 1.15, y, "约 %d 步" % s, fontsize=8.4, color=c, va="center")
        ax.text(1.5, y - 0.40, "%s　%s" % (n.replace("\n", " "), p), fontsize=7.8, color=MUTED,
                va="center")

    ax.set_xlim(1, 20000)
    ax.set_ylim(-0.85, 2.65)
    ax.set_yticks([])
    ax.set_xlabel("生成 1 秒视频所需的串行前向次数（对数轴）", fontsize=9)
    ax.text(0.985, 0.93, "按文中假设估算，非实测", transform=ax.transAxes, fontsize=7.6,
            color=FAINT, ha="right")
    save(fig, "08", "fig08-03")


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
