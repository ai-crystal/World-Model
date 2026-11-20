import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 2.6)

FW, FH = 0.074, 0.115
YF = 0.600
XS = [0.045 + i * 0.085 for i in range(6)]

# ---- 上下文窗口里的帧 ----
for i, x in enumerate(XS):
    ax.add_patch(Rectangle((x, YF), FW, FH, facecolor="#F9FAFB", edgecolor=INK, lw=0.8, zorder=3))
    for j in range(2):
        ax.plot([x + 0.014, x + FW - 0.014], [YF + 0.035 + j * 0.030, YF + 0.035 + j * 0.030],
                color=GRID, lw=0.8, zorder=4)
label(ax, XS[0] + FW / 2, YF - 0.042, "t−k+1", fs=7.2, color=MUTED)
label(ax, XS[-1] + FW / 2, YF - 0.042, "t", fs=7.2, color=MUTED)
bracket(ax, XS[0], XS[-1] + FW, YF + FH + 0.055, "上下文窗口　k 帧", fs=8.0, dy=0.048)

# ---- 按键 ----
YA = 0.470
for i, x in enumerate(XS):
    ax.add_patch(Rectangle((x + 0.012, YA), FW - 0.024, 0.044, facecolor="#EFF4FF", edgecolor=BLUE,
                           lw=0.7, zorder=3))
label(ax, XS[0] - 0.012, YA + 0.022, "按键", fs=7.4, color=BLUE, ha="right")

# ---- 生成器 ----
box(ax, 0.625, 0.430, 0.150, 0.300, "扩散模型\n一步前向", fc="#F5F3FF", ec=PURPLE, fs=8.2)
arrow(ax, (XS[-1] + FW + 0.006, YF + FH / 2), (0.619, YF + FH / 2), color=FAINT, lw=1.0)
arrow(ax, (XS[-1] + FW + 0.006, YA + 0.022), (0.619, YA + 0.060), color=BLUE, lw=1.0, rad=0.12)

# ---- 新帧 ----
NX = 0.815
ax.add_patch(Rectangle((NX, YF), FW + 0.020, FH, facecolor="#FDF2E9", edgecolor=ACCENT, lw=1.2, zorder=3))
arrow(ax, (0.781, YF + FH / 2), (NX - 0.006, YF + FH / 2), color=ACCENT, lw=1.2)
label(ax, NX + (FW + 0.020) / 2, YF - 0.042, "新帧 t+1", fs=7.4, color=ACCENT)

# ---- 窗口滑动 ----
YB = 0.130
for i in range(7):
    x = XS[0] + i * 0.085
    if i == 0:
        ax.add_patch(Rectangle((x, YB), FW, FH, facecolor="white", edgecolor=FAINT, lw=0.8,
                               ls=(0, (3, 2)), zorder=3))
        label(ax, x + FW / 2, YB - 0.040, "挤掉", fs=7.0, color=FAINT)
    else:
        last = (i == 6)
        ax.add_patch(Rectangle((x, YB), FW, FH, facecolor="#FDF2E9" if last else "#F9FAFB",
                               edgecolor=ACCENT if last else INK, lw=1.2 if last else 0.8, zorder=3))
label(ax, 0.045, YB + FH + 0.035, "下一轮：窗口整体右移一格", fs=7.6, color=MUTED, ha="left")
save(fig, "04", "fig04-01")
