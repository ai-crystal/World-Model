import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 2.55)


def cam_row(x0, names, fc, ec):
    for i, nm in enumerate(names):
        x = x0 + i * 0.062
        y = 0.430 + (2 - i) * 0.016
        ax.add_patch(Rectangle((x, y), 0.052, 0.088, facecolor=fc, edgecolor=ec, lw=0.9, zorder=3))
        ax.plot([x, x + 0.052], [y + 0.038, y + 0.038], color=GRID, lw=0.7, zorder=4)
        label(ax, x + 0.026, y - 0.038, nm, fs=7.0, color=MUTED)


# ---------- 左：历史多路帧 ----------
cam_row(0.030, ["前", "侧", "后"], "#F9FAFB", INK)
label(ax, 0.030, 0.630, "历史帧　多路相机", fs=8.2, color=MUTED, ha="left")

# ---------- 条件 ----------
conds = [("速度与转向", ACCENT), ("地图与检测框", GREEN), ("文本描述", PURPLE)]
for i, (t, c) in enumerate(conds):
    box(ax, 0.250, 0.560 - i * 0.105, 0.170, 0.075, t, fc="white", ec=c, fs=7.8)
ax.plot([0.437, 0.437], [0.362, 0.642], color=MUTED, lw=0.9, zorder=2)
for yy in (0.642, 0.362):
    ax.plot([0.437, 0.427], [yy, yy], color=MUTED, lw=0.9, zorder=2)
arrow(ax, (0.437, 0.502), (0.462, 0.502), color=MUTED, lw=1.0)
label(ax, 0.250, 0.690, "条件", fs=8.2, color=MUTED, ha="left")

# ---------- 生成模型 ----------
box(ax, 0.468, 0.250, 0.135, 0.360, "生成\n模型", fc="#F5F3FF", ec=PURPLE, fs=8.6)
arrow(ax, (0.250, 0.474), (0.462, 0.474), color=FAINT, lw=1.1)

# ---------- 右：未来多路帧 ----------
cam_row(0.660, ["前", "侧", "后"], "#FDF2E9", ACCENT)
label(ax, 0.660, 0.630, "未来帧　多路相机", fs=8.2, color=ACCENT, ha="left")
arrow(ax, (0.608, 0.474), (0.653, 0.474), color=ACCENT, lw=1.2)

label(ax, 0.030, 0.155, "只有速度与转向是对自车的干预，地图、检测框、文本都只是对场景的描述",
      fs=7.6, color=FAINT, ha="left")
save(fig, "05", "fig05-01")
