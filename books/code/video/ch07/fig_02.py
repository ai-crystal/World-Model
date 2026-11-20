import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 2.7)

stages = ["候选池", "几何一致", "物理合理", "语义对齐", "分布配平"]
heights = [1.00, 0.78, 0.62, 0.48, 0.40]
colors = [MUTED, BLUE, BLUE, BLUE, PURPLE]
BASE, BW, GAP, S = 0.310, 0.105, 0.048, 0.400

for i, (name, h, c) in enumerate(zip(stages, heights, colors)):
    x = 0.070 + i * (BW + GAP)
    ax.add_patch(Rectangle((x, BASE), BW, h * S, facecolor=c, edgecolor="none", alpha=0.16, zorder=3))
    ax.add_patch(Rectangle((x, BASE), BW, h * S, facecolor="none", edgecolor=c, lw=1.0, zorder=4))
    label(ax, x + BW / 2, 0.255, name, fs=8.0, color=INK)
    if i:
        prev_x = 0.070 + (i - 1) * (BW + GAP)
        arrow(ax, (prev_x + BW + 0.006, 0.700), (x - 0.006, 0.700), color=FAINT, lw=0.9)

for i in range(4):
    x = 0.070 + (i + 1) * (BW + GAP) - GAP / 2
    ax.annotate("", xy=(x, 0.190), xytext=(x, BASE - 0.014),
                arrowprops=dict(arrowstyle="-|>", color=PINK, lw=0.8, ls=(0, (2, 2))))

label(ax, 0.070, 0.115, "虚线下沉表示被拦下的样本，比例只是示意", fs=7.4, color=PINK, ha="left")
label(ax, 0.070, 0.830, "每一道闸都会拦下一批，也会错杀一批", fs=8.2, color=MUTED, ha="left")
label(ax, 0.560, 0.790, "留到最后的才进训练集", fs=7.8, color=FAINT, ha="left")
save(fig, "07", "fig07-02")
