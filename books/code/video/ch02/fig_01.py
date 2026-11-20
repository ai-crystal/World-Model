import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 3.3, xlim=(-0.07, 1.03))

Y0, Y1 = 2022.0, 2026.9


def X(yr):
    return 0.115 + 0.80 * (yr - Y0) / (Y1 - Y0)


def track(y, items, color, name):
    ax.plot([0.075, 0.965], [y, y], color=SLATE, lw=1.1, zorder=2)
    for yr, lab, up in items:
        x = X(yr)
        ax.plot([x, x], [y + 0.012, y + up - 0.008], color=FAINT, lw=0.7, zorder=1)
        ax.scatter([x], [y], s=24, color=color, zorder=4, edgecolor="white", linewidth=0.8)
        label(ax, x, y + up, lab, fs=7.6, color=INK, va="bottom")
        label(ax, x, y - 0.038, f"{int(yr)}", fs=7.0, color=MUTED, va="top")
    label(ax, 0.048, y, name, fs=8.2, color=color, ha="center", va="center", rot=90)


track(0.60, [(2022.0, "Video Diffusion\nModels", 0.205),
             (2022.6, "Imagen Video", 0.070),
             (2023.0, "Make-A-Video", 0.140),
             (2023.5, "Phenaki", 0.070),
             (2024.1, "Sora", 0.140),
             (2025.4, "Sora 2", 0.070)], ACCENT, "画质与时长")

track(0.22, [(2023.9, "Genie", 0.070), (2024.7, "GameNGen", 0.140),
             (2025.2, "Cosmos", 0.070), (2025.6, "Genie 3", 0.140),
             (2026.5, "Flip Test", 0.070)], BLUE, "可交互与可控")

label(ax, 0.075, 0.015, "只列有公开材料的节点，横轴位置按发布年份估算", fs=7.4, color=FAINT, ha="left")
save(fig, "02", "fig02-01")
