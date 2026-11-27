# -*- coding: utf-8 -*-
"""第 6 章插图：三种输出结构、动作表示的取舍、双系统。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.1, 4.4)
    bands = [
        (0.700, "RT-2", PINK, ["图像 指令", "共享词表", "动作词元"], "离散 每维 256 格"),
        (0.400, "OpenVLA", BLUE, ["双视觉编码器", "Llama 2 骨干", "词元头"], "离散 每维 256 格"),
        (0.100, "π0", GREEN, ["视觉语言骨干", "动作专家", "连续动作块"], "流匹配 十步一输出"),
    ]
    for y0, name, c, boxes, tail in bands:
        ax.add_patch(Rectangle((0.015, y0), 0.97, 0.215, facecolor="#FCFCFD",
                               edgecolor="#EDEFF2", lw=0.8, zorder=1))
        label(ax, 0.030, y0 + 0.190, name, fs=9.4, color=c, weight="bold", ha="left")
        xs = [0.120, 0.350, 0.580]
        for x, t in zip(xs, boxes):
            box(ax, x, y0 + 0.045, 0.180, 0.115, t, fc="white", ec=c, fs=8.6)
        for i in range(2):
            arrow(ax, (xs[i] + 0.183, y0 + 0.1025), (xs[i + 1] - 0.003, y0 + 0.1025),
                  color=MUTED, lw=1.1)
        arrow(ax, (0.763, y0 + 0.1025), (0.790, y0 + 0.1025), color=c, lw=1.2)
        label(ax, 0.797, y0 + 0.1025, tail, fs=7.8, color=MUTED, ha="left")
    save(fig, "06", "fig06-06")


def fig02():
    fig, ax = plt.subplots(figsize=(6.5, 3.9))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    clean(ax, spines=("left", "bottom"))
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel("控制频率　越往右越快", fontsize=9.2, color=MUTED, labelpad=7)
    ax.set_ylabel("动作的精细与多模态　越往上越强", fontsize=9.2, color=MUTED, labelpad=7)
    items = [(2.6, 5.4, "离散词元", PINK), (6.4, 3.2, "连续回归", GOLD),
             (6.9, 8.2, "扩散与流匹配", GREEN)]
    for x, y, nm, c in items:
        ax.scatter([x], [y], s=360, color=c, alpha=0.14, zorder=2)
        ax.scatter([x], [y], s=46, color=c, zorder=3)
        ax.annotate(nm, (x, y), xytext=(0, -24), textcoords="offset points",
                    ha="center", va="top", fontsize=9.2, color=INK)
    ax.annotate("回归在这里吃亏\n平均出来的动作不可行", xy=(6.4, 3.2), xytext=(2.4, 1.8),
                fontsize=8.0, color=MUTED,
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.9,
                                connectionstyle="arc3,rad=0.2"))
    label(ax, 5.0, 9.5, "位置只表示倾向　不是评分", fs=8.0, color=FAINT)
    save(fig, "06", "fig06-02")


def fig03():
    fig, ax = canvas(7.1, 4.0)
    ax.add_patch(Rectangle((0.150, 0.620), 0.810, 0.300, facecolor="#F8FAFC",
                           edgecolor="#E2E8F0", lw=0.8, zorder=1))
    label(ax, 0.165, 0.895, "系统二　慢　低频", fs=9.2, color=BLUE, weight="bold", ha="left", va="top")
    for x, t in ((0.185, "图像与指令"), (0.400, "视觉语言模型"), (0.640, "子任务与条件")):
        box(ax, x, 0.680, 0.170, 0.130, t, fc="white", ec=BLUE, fs=8.4)
    for x0, x1 in ((0.358, 0.397), (0.573, 0.637)):
        arrow(ax, (x0, 0.745), (x1, 0.745), color=MUTED, lw=1.1)

    ax.add_patch(Rectangle((0.150, 0.120), 0.810, 0.300, facecolor="#FDFBF8",
                           edgecolor="#EFE6DA", lw=0.8, zorder=1))
    label(ax, 0.940, 0.395, "系统一　快　高频", fs=9.2, color=ACCENT, weight="bold", ha="right", va="top")
    for x, t in ((0.185, "条件向量"), (0.400, "扩散动作头"), (0.640, "动作块")):
        box(ax, x, 0.180, 0.170, 0.130, t, fc="white", ec=ACCENT, fs=8.4)
    for x0, x1 in ((0.358, 0.397), (0.573, 0.637)):
        arrow(ax, (x0, 0.245), (x1, 0.245), color=MUTED, lw=1.1)

    curve_arrow(ax, [(0.725, 0.672), (0.725, 0.520), (0.270, 0.520), (0.270, 0.318)],
                color=GOLD, lw=1.2, ms=9)
    label(ax, 0.500, 0.480, "子任务变成条件向量", fs=7.8, color=GOLD)

    curve_arrow(ax, [(0.812, 0.245), (0.905, 0.245), (0.905, 0.745), (0.812, 0.745)],
                color=NAVY, lw=1.0, ls=":", ms=8)
    label(ax, 0.918, 0.480, "结果回送", fs=7.8, color=NAVY, rot=90)
    label(ax, 0.50, 0.052, "两层用不同的时钟　接口只传结果不传细节", fs=8.4, color=MUTED)
    save(fig, "06", "fig06-01")


fig01()
fig02()
fig03()


def fig04():
    """词元化的两条路径：逐维分箱 vs 频域压缩。"""
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(7.5, 4.2),
                                   gridspec_kw={"width_ratios": [1.66, 1.0]})
    axL.set_xlim(0, 1); axL.set_ylim(0, 1); axL.axis("off")

    w, gap, x0 = 0.196, 0.042, 0.020
    xs = [x0 + i * (w + gap) for i in range(4)]

    # 上行　逐维分箱
    label(axL, 0.020, 0.960, "逐维分箱　每步一个词元向量", fs=8.8, color=PINK,
          weight="bold", ha="left", va="center")
    row1 = ["动作块\n7 乘 50", "按维度分位数\n分箱", "每步 7 个词元\n顺序输出", "自回归解码"]
    for x, t in zip(xs, row1):
        box(axL, x, 0.700, w, 0.150, t, fc="white", ec=PINK, fs=7.9)
    for i in range(3):
        arrow(axL, (xs[i] + w + 0.004, 0.775), (xs[i + 1] - 0.004, 0.775),
              color=MUTED, lw=1.0, ms=7)
    cw = 0.026
    label(axL, xs[2] + 0.012 + 3.5 * cw, 0.640, "一步 = 7 个词元，先出的约束后出的",
          fs=7.3, color=MUTED)

    # 下行　频域压缩
    label(axL, 0.020, 0.448, "频域压缩　一个动作块压成少量词元", fs=8.8, color=TEAL,
          weight="bold", ha="left", va="center")
    row2 = ["动作块\n7 乘 50", "离散余弦\n变换", "保留低频\n系数", "字节对编码\n成词元"]
    for x, t in zip(xs, row2):
        box(axL, x, 0.208, w, 0.150, t, fc="white", ec=TEAL, fs=7.9)
    for i in range(3):
        arrow(axL, (xs[i] + w + 0.004, 0.283), (xs[i + 1] - 0.004, 0.283),
              color=MUTED, lw=1.0, ms=7)
    label(axL, xs[3] + 0.030 + 2.5 * cw, 0.148, "整块只剩数十个词元", fs=7.3, color=MUTED)

    # 右panel：五十步块所需词元数
    ax = axR
    clean(ax, spines=("left", "bottom"))
    names = ["连续动作头", "频域压缩", "逐维分箱"]
    vals = [0.0, 40, 350]
    cols = [GREEN, TEAL, PINK]
    ys = np.arange(len(names))
    ax.barh(ys, vals, height=0.42, color=cols, alpha=0.30, edgecolor=cols, lw=1.0, zorder=3)
    for y, v, c in zip(ys, vals, cols):
        ax.text(8, y, ("0（不占词元）" if v == 0 else f"约 {v}"), va="center", ha="left",
                fontsize=8.2, color=c, zorder=4)
    ax.set_yticks(ys); ax.set_yticklabels(names, fontsize=8.4)
    ax.set_xlim(0, 400); ax.set_xticks([0, 100, 200, 300])
    ax.set_ylim(-0.55, 2.55)
    ax.set_xlabel("五十步动作块需要的词元数", fontsize=8.4, color=MUTED, labelpad=6)
    ax.tick_params(length=3, width=0.7)
    ax.text(0.02, 0.04, "量级示意", transform=ax.transAxes, fontsize=7.6,
            color=FAINT, ha="left", va="bottom")
    fig.tight_layout(w_pad=1.2)
    save(fig, "06", "fig06-03")


def fig05():
    """示教条数与成功率，训练分布内与换位之后两个读法。"""
    fig, axes = plt.subplots(1, 2, figsize=(7.3, 3.2), sharey=True)
    n = np.array([2, 5, 10, 25, 50, 100, 200], float)

    def sig(lo, hi, n0, k):
        return lo + (hi - lo) / (1 + np.exp(-(np.log10(n) - np.log10(n0)) / k))

    curves = [
        ("全参数微调", ACCENT, sig(0.10, 0.96, 7, 0.20), sig(0.06, 0.60, 40, 0.24)),
        ("低秩适配", BLUE, sig(0.08, 0.93, 18, 0.22), sig(0.07, 0.80, 26, 0.24)),
        ("从零训练", FAINT, sig(0.03, 0.52, 24, 0.26), sig(0.03, 0.28, 30, 0.26)),
    ]
    caps = ["训练分布内", "物体挪到示教没覆盖的位置"]
    for ax, idx, cap in zip(axes, (2, 3), caps):
        clean(ax, spines=("left", "bottom"))
        for nm, c, y1, y2 in curves:
            ax.plot(n, (y1 if idx == 2 else y2), "-o", color=c, lw=1.5, ms=3.4,
                    label=nm, zorder=3)
        ax.set_xscale("log")
        ax.set_xticks([2, 5, 10, 25, 50, 100, 200])
        ax.set_xticklabels(["2", "5", "10", "25", "50", "100", "200"])
        ax.set_xlim(1.6, 260)
        ax.set_ylim(0, 1.02)
        ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
        ax.set_yticklabels(["0", "25%", "50%", "75%", "100%"])
        ax.set_xlabel("每个任务的示教条数", fontsize=8.6, color=MUTED, labelpad=6)
        ax.tick_params(length=3, width=0.7)
        ax.text(0.03, 0.95, cap, transform=ax.transAxes, fontsize=8.4, color=INK,
                va="top", ha="left")
    axes[0].set_ylabel("任务成功率", fontsize=8.6, color=MUTED, labelpad=6)
    axes[0].legend(loc="lower right", fontsize=8.0, handlelength=1.6)
    axes[1].annotate("排序在这里颠倒", xy=(45, 0.50), xytext=(2.6, 0.60),
                     fontsize=7.6, color=FAINT,
                     arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.8,
                                     connectionstyle="arc3,rad=-0.2"))
    axes[1].text(0.98, 0.03, "示意", transform=axes[1].transAxes, fontsize=7.4,
                 color=FAINT, ha="right", va="bottom")
    fig.tight_layout(w_pad=1.4)
    save(fig, "06", "fig06-04")


def nl(*parts):
    """把若干行文字拼成带换行的标签，避免在源码里写转义字符。"""
    return chr(10).join(parts)


def fig06():
    """跨本体对齐的四个步骤与各自的失效症状。"""
    fig, ax = canvas(7.1, 3.0)

    box(ax, 0.080, 0.830, 0.800, 0.098,
        "三种本体　单臂 7 维 3 Hz　双臂 14 维 10 Hz　人形 20 维 30 Hz",
        fc="#F8FAFC", ec=SLATE, fs=8.0)
    arrow(ax, (0.116, 0.826), (0.116, 0.766), color=MUTED, lw=1.0, ms=8)
    label(ax, 0.129, 0.796, "混在一起", fs=7.4, color=MUTED, ha="left")

    w, gap = 0.150, 0.045
    xs = [0.035 + i * (w + gap) for i in range(4)]
    steps = [nl("换算到", "末端增量"), nl("重采样到", "统一频率"),
             nl("按维度做", "分位归一化"), nl("分箱或", "连续动作头")]
    cols = [BLUE, BLUE, TEAL, GREEN]
    for x, t, c in zip(xs, steps, cols):
        box(ax, x, 0.580, w, 0.155, t, fc="white", ec=c, fs=8.0)
    for i in range(3):
        arrow(ax, (xs[i] + w + 0.004, 0.6575), (xs[i + 1] - 0.004, 0.6575),
              color=MUTED, lw=1.0, ms=7)
    arrow(ax, (0.116, 0.766), (0.116, 0.740), color=MUTED, lw=1.0, ms=8)

    notes = [nl("坐标系选错", "换个工位就失效"), nl("3 Hz 与 10 Hz 混训", "动作忽快忽慢"),
             nl("夹爪维度退化", "分母为零"), nl("量程选宽", "接近目标对不准")]
    for x, t in zip(xs, notes):
        label(ax, x + w / 2, 0.480, t, fs=7.2, color=MUTED)

    box(ax, 0.815, 0.580, 0.150, 0.155, nl("同一套", "动作语言"),
        fc="#FDFBF8", ec=ACCENT, fs=8.6)
    arrow(ax, (xs[3] + w + 0.005, 0.6575), (0.811, 0.6575), color=ACCENT, lw=1.1, ms=8)

    label(ax, 0.500, 0.300, "四步都不难　难在错了不报错", fs=8.2, color=FAINT)
    save(fig, "06", "fig06-05")


fig04()
fig05()
fig06()
