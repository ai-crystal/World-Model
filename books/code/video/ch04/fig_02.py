import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

k = np.linspace(1, 128, 300)
stable = 1 - np.exp(-k / 16.0)
cost = (k / 64.0) ** 2

fig, ax = plt.subplots(figsize=(6.4, 3.1))
ax2 = ax.twinx()

l1, = ax.plot(k, stable, color=BLUE, lw=1.8, label="能记住的状态")
l2, = ax2.plot(k, cost, color=ACCENT, lw=1.6, ls=(0, (4, 2)), label="单步开销，按平方估")

ax.axvline(64, color=FAINT, lw=0.9, ls=":")
ax.text(66, 0.14, "GameNGen 取 64 帧", fontsize=7.6, color=MUTED, ha="left", va="bottom")

ax.set_xlabel("上下文长度（帧）")
ax.set_ylabel("可维持的一致性", color=BLUE)
ax2.set_ylabel("相对计算开销", color=ACCENT)
ax.set_xlim(0, 130)
ax.set_ylim(0, 1.05)
ax2.set_ylim(0, 4.2)
ax.set_xticks([1, 16, 32, 64, 96, 128])
ax.tick_params(axis="y", colors=BLUE)
ax2.tick_params(axis="y", colors=ACCENT)
clean(ax, grid=True, spines=("left", "bottom"))
ax2.spines["top"].set_visible(False)
ax2.spines["left"].set_visible(False)
ax.legend(handles=[l1, l2], loc="center left", bbox_to_anchor=(0.30, 0.66), fontsize=8.6)
save(fig, "04", "fig04-02")
