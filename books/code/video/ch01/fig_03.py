import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

# 按式 (1.2) 计算：720x1280，空间压缩 8，块 p=2，24 帧每秒
per_latent_frame = (720 / 8 / 2) * (1280 / 8 / 2)
d = np.linspace(1, 60, 240)

fig, ax = plt.subplots(figsize=(6.4, 3.2))
for r_t, c in [(4, ACCENT), (8, BLUE), (16, GREEN)]:
    n = per_latent_frame * (24 * d / r_t) / 1000.0
    ax.plot(d, n, color=c, lw=1.6, label=f"时间压缩 {r_t} 倍")
    ax.annotate(f"{n[-1]:.0f}k", xy=(60, n[-1]), xytext=(5, 0), textcoords="offset points",
                color=c, fontsize=8.4, ha="left", va="center")

ax.set_xlabel("片段时长（秒）")
ax.set_ylabel("词元数（千）")
ax.set_xlim(0, 68)
ax.set_ylim(0, 1560)
ax.set_xticks([0, 10, 20, 30, 40, 50, 60])
clean(ax, grid=True)
ax.legend(loc="upper left", fontsize=8.6)
ax.text(0.985, 0.05, "按式 (1.2) 计算，不是任何模型的实测值", transform=ax.transAxes,
        ha="right", va="bottom", fontsize=7.6, color=FAINT)
save(fig, "01", "fig01-03")
