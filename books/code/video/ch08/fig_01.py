import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 2.9)

CX = 0.310
layers = [
    (0.100, 0.620, 0.460, "画质", ACCENT, "FVD、峰值信噪比、人工偏好"),
    (0.310, 0.460, 0.300, "条件对齐", BLUE, "文本对齐、轨迹跟随、指令响应"),
    (0.520, 0.300, 0.150, "物理与因果", PURPLE, "干预实验、可判定场景、下游任务"),
]
for y, wb, wt, name, c, note in layers:
    h = 0.190
    poly = Polygon([(CX - wb / 2, y), (CX + wb / 2, y), (CX + wt / 2, y + h), (CX - wt / 2, y + h)],
                   closed=True, facecolor=c, alpha=0.12, edgecolor=c, lw=1.1, zorder=3)
    ax.add_patch(poly)
    label(ax, CX, y + h / 2, name, fs=8.6, color=c)
    arrow(ax, (0.600, y + h / 2), (0.638, y + h / 2), color=c, lw=0.9, style="-", alpha=0.6)
    label(ax, 0.655, y + h / 2, note, fs=7.8, color=INK, ha="left")

arrow(ax, (0.055, 0.180), (0.055, 0.700), color=MUTED, lw=1.0)
label(ax, 0.038, 0.440, "样本量递减", fs=7.6, color=MUTED, ha="center", rot=90)

label(ax, 0.640, 0.800, "能支持的结论越来越强", fs=8.0, color=MUTED, ha="left")
label(ax, 0.150, 0.020, "越往上越难自动化，也越难拿到可重复的结果", fs=7.6, color=FAINT)
save(fig, "08", "fig08-01")
