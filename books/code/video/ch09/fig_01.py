import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 2.6)

# 相对耗时（按公式粗算）：预处理 1.2，每步 1.0，解码 3.0，传输 1.5
parts = [("预处理与文本编码", 1.2, MUTED), ("主干采样", None, PURPLE), ("潜空间解码", 3.0, BLUE), ("传输与后处理", 1.5, GREEN)]
bars = [(20, "二十步"), (4, "四步")]

BW_, X0 = 0.115, 0.215
for i, (steps, name) in enumerate(bars):
    y = 0.560 - i * 0.230
    total = 1.2 + steps * 1.0 + 3.0 + 1.5
    cx = X0
    label(ax, X0 - 0.020, y + BW_ / 2, name, fs=8.4, color=INK, ha="right")
    for pname, val, c in parts:
        v = steps * 1.0 if val is None else val
        w = 0.700 * v / total
        ax.add_patch(Rectangle((cx, y), w, BW_, facecolor=c, edgecolor="white", lw=1.0, alpha=0.30, zorder=3))
        ax.add_patch(Rectangle((cx, y), w, BW_, facecolor="none", edgecolor=c, lw=0.8, zorder=4))
        if w > 0.075:
            label(ax, cx + w / 2, y + BW_ / 2, f"{100 * v / total:.0f}%", fs=7.8, color=INK)
        cx += w

# 图例
for j, (c, t) in enumerate([(PURPLE, "主干采样"), (BLUE, "潜空间解码"),
                            (GREEN, "传输与后处理"), (MUTED, "预处理与文本编码")]):
    x = 0.140 + j * 0.205
    ax.add_patch(Rectangle((x, 0.075), 0.022, 0.024, facecolor=c, edgecolor=c, lw=0.8, alpha=0.35))
    label(ax, x + 0.030, 0.087, t, fs=7.4, color=INK, ha="left")
label(ax, 0.070, 0.030, "按式 (9.2) 粗算的相对比例，不是实测", fs=7.2, color=FAINT, ha="left")

label(ax, 0.215, 0.870, "同一份模型只改步数，瓶颈会换位置", fs=8.4, color=MUTED, ha="left")
save(fig, "09", "fig09-01")
