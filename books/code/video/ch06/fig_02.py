import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = plt.subplots(figsize=(6.2, 3.1))

pts = [
    ("长上下文", 0.30, 0.80, 260, BLUE, (0.015, 0.075)),
    ("摘要", 0.66, 0.30, 120, GREEN, (0.015, -0.085)),
    ("检索", 0.62, 0.58, 190, PURPLE, (-0.02, 0.085)),
    ("显式三维缓存", 0.87, 0.86, 380, ACCENT, (-0.02, -0.105)),
]
for name, x, y, s, c, (dx, dy) in pts:
    ax.scatter([x], [y], s=s, color=c, alpha=0.22, edgecolor=c, linewidth=1.2, zorder=3)
    ax.text(x + dx, y + dy, name, fontsize=8.6, color=c,
            ha="right" if dx < 0 else "left", va="center")

ax.set_xlabel("能记住的时长")
ax.set_ylabel("空间精度")
ax.set_xlim(0.10, 1.02)
ax.set_ylim(0.06, 1.05)
ax.set_xticks([])
ax.set_yticks([])
clean(ax, grid=False, spines=("left", "bottom"))
ax.annotate("", xy=(1.01, 0.075), xytext=(0.11, 0.075),
            arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.9))
ax.annotate("", xy=(0.115, 1.04), xytext=(0.115, 0.085),
            arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.9))
ax.text(0.99, 0.115, "越长", fontsize=7.6, color=FAINT, ha="right")
ax.text(0.155, 1.00, "越准", fontsize=7.6, color=FAINT, ha="left")
ax.text(0.52, 0.965, "圆越大，每帧额外开销越高", fontsize=7.8, color=MUTED)
save(fig, "06", "fig06-02")
