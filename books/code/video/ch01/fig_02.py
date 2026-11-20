import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 2.55)
Y0, Hh = 0.36, 0.34

# ---------- A 原始片段 ----------
bx, bw = 0.045, 0.160
for k in [3, 2, 1]:
    ax.add_patch(Rectangle((bx + 0.017 * k, Y0 + 0.024 * k), bw, Hh, facecolor="white",
                           edgecolor=FAINT, lw=0.8, zorder=10 - k))
ax.add_patch(Rectangle((bx, Y0), bw, Hh, facecolor="#FBF7F0", edgecolor=INK, lw=1.1, zorder=12))
grid(ax, bx, Y0, bw, Hh, 4, 3, color="#E5DED2", lw=0.6)

# ---------- B 潜变量 ----------
gx, gw = 0.415, 0.195
ax.add_patch(Rectangle((gx, Y0), gw, Hh, facecolor="#F5F3FF", edgecolor=PURPLE, lw=1.1))
grid(ax, gx, Y0, gw, Hh, 9, 6, color="#DDD6FE", lw=0.6)
cw, ch = gw / 9, Hh / 6
ax.add_patch(Rectangle((gx + 3 * cw, Y0 + 2 * ch), 3 * cw, 3 * ch,
                       facecolor=ACCENT, edgecolor=ACCENT, lw=0.9, alpha=0.22))

# ---------- C 词元 ----------
tx = 0.725
for yy, col, fc in [(0.535, ACCENT, "#FDE8D3"), (0.455, PURPLE, "#F5F3FF")]:
    for i in range(9):
        ax.add_patch(Rectangle((tx + i * 0.0225, yy), 0.016, 0.045,
                               facecolor=fc, edgecolor=col, lw=0.7, zorder=5))
label(ax, tx + 0.207, 0.505, "…", fs=10, color=MUTED, ha="left")

# ---------- 箭头 ----------
arrow(ax, (0.262, 0.53), (0.385, 0.53), color=BLUE, lw=1.2)
label(ax, 0.323, 0.605, "时空分词器", fs=8.2, color=BLUE)
label(ax, 0.323, 0.455, "压缩 8×8×8", fs=7.4, color=FAINT)

arrow(ax, (0.618, 0.53), (0.700, 0.53), color=ACCENT, lw=1.2)
label(ax, 0.659, 0.605, "切块", fs=8.2, color=ACCENT)
label(ax, 0.659, 0.455, "投影成向量", fs=7.4, color=FAINT)

# ---------- 面板说明 ----------
label(ax, bx + 0.080, 0.265, "原始片段", fs=8.8)
label(ax, bx + 0.080, 0.195, "T 帧　H × W", fs=7.8, color=MUTED)
label(ax, gx + gw / 2, 0.265, "潜变量网格", fs=8.8, color=PURPLE)
label(ax, gx + gw / 2, 0.195, "T′ 帧　H′ × W′", fs=7.8, color=MUTED)
label(ax, tx + 0.095, 0.265, "词元序列", fs=8.8)
label(ax, tx + 0.095, 0.195, "长度 n", fs=7.8, color=MUTED)

label(ax, 0.045, 0.855, "压缩改变尺寸，切块只改变排列", fs=8.2, color=MUTED, ha="left")
save(fig, "01", "fig01-02")
