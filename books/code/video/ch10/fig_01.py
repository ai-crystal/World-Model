import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 3.25, ylim=(0.140, 1.0))

LX, LW = 0.045, 0.200
RX, RW = 0.640, 0.300
fails = ["物体恒存", "遮挡与穿透", "因果", "计数与数量", "长期记忆", "符号与文字"]
roots = ["训练目标只看像素", "数据里的相关性太强", "没有干预数据", "没有显式状态"]

FY = [0.815, 0.690, 0.565, 0.440, 0.315, 0.190]
RY = [0.742, 0.548, 0.354, 0.160]
FH, RH = 0.095, 0.120

for y, name in zip(FY, fails):
    box(ax, LX, y, LW, FH, name, fc="white", ec=INK, fs=8.2)
for y, name in zip(RY, roots):
    box(ax, RX, y, RW, RH, name, fc="#F5F3FF", ec=PURPLE, fs=8.2)

links = {0: [0, 3], 1: [0], 2: [2, 1], 3: [1, 3], 4: [3], 5: [0]}
for i, targets in links.items():
    for j in targets:
        ax.plot([LX + LW + 0.008, RX - 0.008], [FY[i] + FH / 2, RY[j] + RH / 2],
                color=FAINT, lw=0.7, alpha=0.55, zorder=1)

label(ax, LX, 0.950, "六类失败", fs=8.6, color=INK, ha="left")
label(ax, RX, 0.950, "四个上游根源", fs=8.6, color=PURPLE, ha="left")
save(fig, "10", "fig10-01")
