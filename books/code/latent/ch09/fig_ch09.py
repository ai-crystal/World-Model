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


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
