import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 2.95)

BW, BH = 0.215, 0.135
TOP, BOT = 0.720, 0.300
XS = [0.055, 0.385, 0.715]

top = ["采集与索引", "检索与配对", "生成候选"]
bot = ["失败挖掘", "训练与验证", "四道闸筛选"]
colors = [MUTED, MUTED, ACCENT, BLUE, PURPLE, PURPLE]

for i, t in enumerate(top):
    box(ax, XS[i], TOP, BW, BH, t, fc="white", ec=colors[i], fs=8.2)
for i, t in enumerate(bot):
    box(ax, XS[i], BOT, BW, BH, t, fc="white", ec=colors[i + 3], fs=8.2)

for i in range(2):
    arrow(ax, (XS[i] + BW + 0.006, TOP + BH / 2), (XS[i + 1] - 0.006, TOP + BH / 2), color=FAINT, lw=1.0)

# 右：生成 -> 筛选
arrow(ax, (XS[2] + BW / 2, TOP - 0.006), (XS[2] + BW / 2, BOT + BH + 0.006), color=ACCENT, lw=1.0, ms=7)
label(ax, XS[2] + BW / 2 + 0.016, 0.560, "候选", fs=7.4, color=ACCENT, ha="left")

# 下排：筛选 -> 训练 -> 失败挖掘
for i in (1, 0):
    arrow(ax, (XS[i + 1] - 0.006, BOT + BH / 2), (XS[i] + BW + 0.006, BOT + BH / 2), color=FAINT, lw=1.0)

# 左：失败挖掘 -> 采集
curve_arrow(ax, [(XS[0] + BW / 2, BOT + BH + 0.006), (XS[0] + BW / 2, 0.510),
                 (XS[0] + BW / 2 - 0.032, 0.510), (XS[0] + BW / 2 - 0.032, TOP - 0.006)],
            color=BLUE, lw=1.0, ms=7)
label(ax, XS[0] + BW / 2 + 0.012, 0.200, "下一轮要补的场景", fs=7.4, color=BLUE, ha="left")

label(ax, 0.420, 0.590, "每一圈都要在真实测试集上验一次", fs=8.2, color=MUTED, ha="left")
label(ax, 0.420, 0.540, "否则偏差会自己越滚越大", fs=7.8, color=FAINT, ha="left")
save(fig, "07", "fig07-01")
