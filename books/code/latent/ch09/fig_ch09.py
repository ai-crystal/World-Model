# -*- coding: utf-8 -*-
"""第 9 章插图：词元化流水线、两种主干的成本、三种解码方式的位置。"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *


def fig01():
    fig, ax = canvas(7.2, 3.3)

    label(ax, 0.070, 0.900, "一帧画面", fs=8.4, color=MUTED)
    box(ax, 0.020, 0.760, 0.100, 0.110, "画面", fc="white", ec=NAVY, fs=8.0)
    box(ax, 0.155, 0.760, 0.110, 0.110, "编码器", fc="white", ec=BLUE, fs=8.0)
    box(ax, 0.300, 0.760, 0.110, 0.110, "量化到\n码本", fc="white", ec=PURPLE, fs=7.6)
    arrow(ax, (0.122, 0.815), (0.152, 0.815), color=NAVY, lw=1.0)
    arrow(ax, (0.267, 0.815), (0.297, 0.815), color=BLUE, lw=1.0)

    # 词元方块
    for i in range(5):
        x = 0.450 + i * 0.042
        ax.add_patch(Rectangle((x, 0.780), 0.032, 0.070, facecolor="#F5F3FF",
                               edgecolor=PURPLE, lw=0.9, zorder=3))
        label(ax, x + 0.016, 0.815, str(i + 1), fs=6.4, color=PURPLE)
    label(ax, 0.520, 0.900, "十几个词元", fs=8.0, color=MUTED)
    arrow(ax, (0.412, 0.815), (0.446, 0.815), color=PURPLE, lw=1.0)

    # 序列
    band(ax, 0.020, 0.480, 0.760, 0.170, "", fc="#FCFCFD")
    seq = [("帧 1", PURPLE), ("$\\mathbf{a}_1$", GREEN), ("帧 2", PURPLE),
           ("$\\mathbf{a}_2$", GREEN), ("帧 3", PURPLE)]
    x = 0.045
    for t, c in seq:
        w = 0.085 if "帧" in t else 0.070
        box(ax, x, 0.510, w, 0.110, t, fc="white", ec=c, fs=7.6)
        x += w + 0.022
    label(ax, 0.820, 0.565, "词元与动作交错", fs=7.8, color=MUTED, ha="left")

    # Transformer
    box(ax, 0.155, 0.240, 0.400, 0.130, "Transformer　自回归预测下一个词元",
        fc="#EFF4FF", ec=BLUE, fs=8.2)
    arrow(ax, (0.400, 0.478), (0.400, 0.373), color=MUTED, lw=1.1)

    box(ax, 0.600, 0.240, 0.150, 0.130, "解码器", fc="white", ec=NAVY, fs=8.0)
    arrow(ax, (0.558, 0.305), (0.597, 0.305), color=BLUE, lw=1.1)
    label(ax, 0.790, 0.305, "画面或奖励", fs=7.8, color=MUTED, ha="left")

    label(ax, 0.500, 0.960, "分词器的误差一旦进入序列　后面再也补不回来", fs=8.6, color=ACCENT)
    label(ax, 0.500, 0.150, "序列长度　等于帧数乘每帧词元数再乘二", fs=8.0, color=MUTED)
    frame_note(ax, "示意图　词元数做了简化", y=0.02)
    save(fig, "09", "fig09-01")


def fig02():
    fig, ax = plt.subplots(figsize=(6.4, 2.7))
    clean(ax, grid=True, spines=("left", "bottom"))
    groups = ["训练一段序列", "生成一帧"]
    trans = [1.0, 3.4]
    rnn = [3.2, 1.0]
    x = np.arange(len(groups))
    ax.bar(x - 0.19, trans, width=0.34, color=BLUE, alpha=0.9, label="Transformer")
    ax.bar(x + 0.19, rnn, width=0.34, color=ACCENT, alpha=0.9, label="循环主干")
    ax.set_xticks(x)
    ax.set_xticklabels(groups, fontsize=8.6)
    ax.set_yticks([])
    ax.set_ylabel("相对耗时（越短越好）", fontsize=8.6, color=MUTED)
    ax.set_ylim(0, 4.2)
    ax.legend(loc="upper left", fontsize=8.4)
    ax.text(0.5, 3.70, "训练并行换来了推理串行", fontsize=7.8, color=MUTED, ha="center")
    save(fig, "09", "fig09-02")


def fig03():
    fig, ax = plt.subplots(figsize=(5.8, 3.2))
    clean(ax, grid=False, spines=("left", "bottom"))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("生成一帧的相对代价　→", fontsize=8.8, color=MUTED)
    ax.set_ylabel("细节保真度　→", fontsize=8.8, color=MUTED)

    pts = [(1.9, 2.3, "连续回归", "最便宜　容易糊", BLUE),
           (3.5, 5.4, "离散词元", "折中　有量化损失", PURPLE),
           (7.9, 7.6, "扩散", "最贵　保真最好", ACCENT)]
    for x, y, name, note, c in pts:
        ax.scatter([x], [y], s=330, color=c, alpha=0.14, edgecolor="none", zorder=3)
        ax.scatter([x], [y], s=70, color=c, edgecolor="white", lw=1.2, zorder=4)
        ax.text(x, y + 1.05, name, fontsize=9.0, color=c, ha="center")
        ax.text(x, y - 1.30, note, fontsize=7.4, color=MUTED, ha="center")

    ax.annotate("", xy=(7.2, 7.2), xytext=(4.0, 5.9),
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=1.0,
                                linestyle=(0, (4, 3))))
    ax.text(5.1, 7.4, "代价换细节", fontsize=7.6, color=FAINT, rotation=28)
    ax.text(0.3, 0.5, "位置只表示大致取向", fontsize=7.2, color=FAINT)
    save(fig, "09", "fig09-03")


def fig04():
    fig, ax = plt.subplots(figsize=(6.8, 2.7))
    clean(ax, grid=True, spines=("left", "bottom"))

    names = ["原始像素  64×64×3", "连续潜变量  32 维",
             "离散词元  16×9 比特"]
    vals = [98304, 512, 144]
    cols = [FAINT, BLUE, PURPLE]
    ys = [2, 1, 0]
    for y, v, c in zip(ys, vals, cols):
        ax.barh(y, v, height=0.46, color=c, alpha=0.22, edgecolor=c, lw=1.0, zorder=3)
        ax.text(1.9e5, y, "%d 比特" % v, fontsize=8.0, color=c, va="center", ha="left")

    ax.set_xscale("log")
    ax.set_xlim(80, 1.4e6)
    ax.set_yticks(ys)
    ax.set_yticklabels(names, fontsize=8.0)
    ax.set_xlabel("一帧画面携带的比特数（对数轴）", fontsize=8.6, color=MUTED)
    ax.set_xticks([100, 1000, 10000, 100000])
    ax.set_xticklabels(["$10^2$", "$10^3$", "$10^4$", "$10^5$"])
    ax.tick_params(axis="y", length=0)
    ax.set_ylim(-0.6, 2.75)
    ax.text(90, 2.45, "压缩比约 683 倍", fontsize=7.8, color=ACCENT, ha="left")
    save(fig, "09", "fig09-04")


def fig05():
    fig, ax = canvas(7.6, 3.1)

    label(ax, 0.400, 0.950, "逐帧分词　每帧一组词元", fs=8.6, color=MUTED)
    for t in range(8):
        x0 = 0.030 + t * 0.100
        box(ax, x0, 0.760, 0.090, 0.105, "帧 %d" % (t + 1), fc="white", ec=FAINT, fs=6.6)
        for k in range(5):
            ax.add_patch(Rectangle((x0 + 0.007 + k * 0.0165, 0.686), 0.012, 0.052,
                                   facecolor=PURPLE, edgecolor="none", alpha=0.30, zorder=3))
    label(ax, 0.030, 0.635, "每帧 $16$ 词元　合计 $128$", fs=7.6,
          color=PURPLE, ha="left")

    ax.annotate("", xy=(0.832, 0.565), xytext=(0.030, 0.565),
                arrowprops=dict(arrowstyle="<|-|>", color=PURPLE, lw=0.9))
    label(ax, 0.430, 0.510, "序列长度 $128$　注意力开销按平方增长", fs=8.0, color=PURPLE)

    label(ax, 0.400, 0.425, "分块压缩　每四帧一块", fs=8.6, color=MUTED)
    for b in range(2):
        x0 = 0.030 + b * 0.404
        box(ax, x0, 0.245, 0.370, 0.130, "第 %d 到 %d 帧" % (4 * b + 1, 4 * b + 4),
            fc="#F5F3FF", ec=PURPLE, fs=7.6)
        for k in range(5):
            ax.add_patch(Rectangle((x0 + 0.020 + k * 0.075, 0.180), 0.055, 0.048,
                                   facecolor=BLUE, edgecolor="none", alpha=0.26, zorder=3))
    label(ax, 0.030, 0.128, "每块 $16$ 词元　合计 $32$", fs=7.6,
          color=BLUE, ha="left")
    ax.annotate("", xy=(0.832, 0.075), xytext=(0.030, 0.075),
                arrowprops=dict(arrowstyle="<|-|>", color=BLUE, lw=0.9))
    label(ax, 0.380, 0.030, "序列长度 $32$　同样的时间跨度", fs=8.0, color=BLUE)

    label(ax, 0.880, 0.800, "时间分辨率", fs=7.2, color=MUTED, ha="left")
    label(ax, 0.880, 0.760, "细到帧", fs=7.6, color=PURPLE, ha="left")
    label(ax, 0.880, 0.310, "时间分辨率", fs=7.2, color=MUTED, ha="left")
    label(ax, 0.880, 0.270, "粗到四帧", fs=7.6, color=BLUE, ha="left")
    frame_note(ax, "示意", y=0.005)
    save(fig, "09", "fig09-05")


def fig06():
    fig, ax = plt.subplots(figsize=(6.2, 3.1))
    clean(ax, grid=True, spines=("left", "bottom"))

    pts = [(16.0, 1.0, "离散词元", PURPLE), (1.0, 14.0, "扩散", ACCENT),
           (1.0, 1.0, "连续回归", BLUE)]
    xs = np.linspace(0.5, 22, 200)
    for cst in (16.0, 48.0):
        ax.plot(xs, cst / xs, color=FAINT, lw=0.9, ls=(0, (4, 3)), zorder=2)
    ax.annotate("等成本线", xy=(4.9, 9.8), xytext=(6.4, 13.0),
                fontsize=7.4, color=FAINT,
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.8, shrinkA=3, shrinkB=4))

    for x, y, nm, c in pts:
        ax.scatter([x], [y], s=70, color=c, edgecolor="white", lw=1.2, zorder=5)
        if nm == "扩散":
            ax.text(x + 1.2, y, nm, fontsize=8.2, color=c, ha="left", va="center")
        else:
            ax.text(x, y * 1.55, nm, fontsize=8.2, color=c, ha="center")

    ax.set_xlabel("每帧前向次数　→", fontsize=8.6, color=MUTED)
    ax.set_ylabel("单次前向的相对成本　→", fontsize=8.6, color=MUTED)
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 17)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.text(2.4, 0.9, "一次就出一帧", fontsize=7.2, color=FAINT, ha="left")
    save(fig, "09", "fig09-06")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
    fig06()
