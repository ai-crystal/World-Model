import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

k = np.linspace(0.4, 32, 300)
q1 = 1 - np.exp(-k / 7.0)
q2 = 1 - np.exp(-k / 2.2)
Q = 0.90
k1 = -7.0 * np.log(1 - Q)
k2 = -2.2 * np.log(1 - Q)

fig, ax = plt.subplots(figsize=(6.3, 3.05))
ax.plot(k, q1, color=INK, lw=1.7, label="原始模型")
ax.plot(k, q2, color=ACCENT, lw=1.7, ls=(0, (5, 2)), label="蒸馏之后")

ax.axhline(Q, color=FAINT, lw=0.9, ls=":")
ax.scatter([k1, k2], [Q, Q], s=28, color=[INK, ACCENT], zorder=5, edgecolor="white", linewidth=0.8)
ax.annotate("", xy=(k2, Q - 0.055), xytext=(k1, Q - 0.055),
            arrowprops=dict(arrowstyle="<|-|>", color=ACCENT, lw=1.0))
ax.annotate(f"{k1:.0f} 步", xy=(k1, Q), xytext=(2, 7), textcoords="offset points",
            fontsize=7.8, color=INK, ha="left", va="bottom")
ax.annotate(f"{k2:.0f} 步", xy=(k2, Q), xytext=(-4, 7), textcoords="offset points",
            fontsize=7.8, color=ACCENT, ha="center", va="bottom")

ax.set_xlabel("采样步数")
ax.set_ylabel("质量（示意）")
ax.set_xlim(0, 33)
ax.set_ylim(0, 1.05)
ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
clean(ax, grid=True)
ax.legend(loc="lower right", fontsize=8.4)
save(fig, "09", "fig09-02")
