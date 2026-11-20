import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = plt.subplots(figsize=(6.2, 3.0))

pts = [
    ("物理校验", 0.20, 0.42, MUTED, (0.030, -0.075)),
    ("几何先验", 0.47, 0.66, BLUE, (0.0, 0.085)),
    ("动作条件", 0.70, 0.52, PURPLE, (0.0, -0.105)),
    ("显式状态", 0.87, 0.86, ACCENT, (-0.02, 0.090)),
]
for name, x, y, c, (dx, dy) in pts:
    ax.scatter([x], [y], s=170, color=c, alpha=0.18, edgecolor=c, linewidth=1.2, zorder=3)
    ax.text(x + dx, y + dy, name, fontsize=8.6, color=c,
            ha="right" if dx < 0 else ("left" if dx > 0 else "center"), va="center")

ax.set_xlabel("改动的深度：只改输出 → 改训练 → 改结构")
ax.set_ylabel("保证的范围")
ax.set_xlim(0.02, 1.02)
ax.set_ylim(0.10, 1.02)
ax.set_xticks([])
ax.set_yticks([])
clean(ax, grid=False, spines=("left", "bottom"))
ax.annotate("", xy=(1.00, 0.135), xytext=(0.04, 0.135),
            arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.9))
ax.annotate("", xy=(0.055, 1.00), xytext=(0.055, 0.145),
            arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.9))
ax.text(0.98, 0.175, "改动越大", fontsize=7.4, color=FAINT, ha="right")
ax.text(0.095, 0.965, "从外观到状态", fontsize=7.4, color=FAINT, ha="left")
ax.text(0.50, 0.945, "右上角一致性最强，工程代价也最高", fontsize=7.8, color=MUTED, ha="center")
save(fig, "10", "fig10-02")
