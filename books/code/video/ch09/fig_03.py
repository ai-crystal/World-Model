import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

b = np.array([1, 2, 4, 8, 16, 32])
lat = 1.0 + 0.42 * (b - 1) ** 0.85          # 批内排队与显存压力带来的延迟上升
thr = b / lat                                # 单位时间完成的请求数

fig, ax = plt.subplots(figsize=(6.2, 3.0))
ax2 = ax.twinx()

l1, = ax.plot(b, lat, "o-", color=ACCENT, lw=1.6, ms=4, label="单请求延迟（示意）")
l2, = ax2.plot(b, thr, "s--", color=BLUE, lw=1.6, ms=4, label="总吞吐（示意）")

ax.set_xscale("log", base=2)
ax.set_xticks(b)
ax.set_xticklabels([str(int(x)) for x in b])
ax.set_xlabel("批大小")
ax.set_ylabel("延迟", color=ACCENT)
ax2.set_ylabel("吞吐", color=BLUE)
ax.set_ylim(0, max(lat) * 1.15)
ax2.set_ylim(0, max(thr) * 1.25)
ax.tick_params(axis="y", colors=ACCENT)
ax2.tick_params(axis="y", colors=BLUE)
clean(ax, grid=True, spines=("left", "bottom"))
ax2.spines["top"].set_visible(False)
ax2.spines["left"].set_visible(False)
ax.axvspan(3.2, 9.5, color=BLUE, alpha=0.06)
ax.text(5.6, max(lat) * 1.02, "常见的折中区", fontsize=7.6, color=MUTED, ha="center")
ax.legend(handles=[l1, l2], loc="upper left", fontsize=8.4)
save(fig, "09", "fig09-03")
