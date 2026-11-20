import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 2.85)

# ---------------- 左：射线 ----------------
apx, apy = 0.055, 0.330
ax.add_patch(Rectangle((apx - 0.020, apy - 0.045), 0.040, 0.090, facecolor="#EFF4FF", edgecolor=BLUE, lw=1.0))
label(ax, apx, apy - 0.085, "光心 o", fs=7.4, color=BLUE)

# 像平面（斜放）
plane = np.array([[0.330, 0.150], [0.400, 0.210], [0.400, 0.720], [0.330, 0.660]])
ax.add_patch(Polygon(plane, closed=True, facecolor="#F9FAFB", edgecolor=INK, lw=1.0, zorder=3))
for i in range(1, 4):
    t = i / 4
    p0 = plane[0] + (plane[3] - plane[0]) * t
    p1 = plane[1] + (plane[2] - plane[1]) * t
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=GRID, lw=0.6, zorder=4)
    q0 = plane[0] + (plane[1] - plane[0]) * t
    q1 = plane[3] + (plane[2] - plane[3]) * t
    ax.plot([q0[0], q1[0]], [q0[1], q1[1]], color=GRID, lw=0.6, zorder=4)

targets = [(0.352, 0.230), (0.368, 0.430), (0.384, 0.630)]
for tx, ty in targets:
    ax.plot([apx, tx], [apy, ty], color=ACCENT, lw=1.0, zorder=5)
    ax.scatter([tx], [ty], s=16, color=ACCENT, zorder=6, edgecolor="white", linewidth=0.6)
label(ax, 0.415, 0.700, "像素 u", fs=7.4, color=MUTED, ha="left")
label(ax, 0.230, 0.560, "射线 $(\\mathbf{d},\\ \\mathbf{m}=\\mathbf{o}\\times\\mathbf{d})$", fs=7.8, color=ACCENT, rot=0)
label(ax, 0.045, 0.790, "每一路相机给出每个像素的一条世界坐标射线", fs=7.8, color=MUTED, ha="left")

# ---------------- 右：拼接 ----------------
tiles = [("图像 RGB", "#F9FAFB", INK), ("方向 d", "#FDF2E9", ACCENT), ("矩 m", "#FDF2E9", ACCENT)]
for i, (t, fc, ec) in enumerate(tiles):
    x = 0.520 + i * 0.150
    ax.add_patch(Rectangle((x, 0.540), 0.120, 0.140, facecolor=fc, edgecolor=ec, lw=1.0, zorder=3))
    for j in range(1, 3):
        ax.plot([x + 0.120 * j / 3] * 2, [0.540, 0.680], color=GRID, lw=0.6, zorder=4)
    label(ax, x + 0.060, 0.712, t, fs=7.4, color=ec if ec != INK else MUTED)

box(ax, 0.520, 0.330, 0.420, 0.090, "拼成 9 通道输入", fc="#F5F3FF", ec=PURPLE, fs=8.0)
for i in range(3):
    arrow(ax, (0.580 + i * 0.150, 0.536), (0.580 + i * 0.150, 0.424), color=FAINT, lw=0.9)
arrow(ax, (0.730, 0.326), (0.730, 0.250), color=PURPLE, lw=1.1)
box(ax, 0.520, 0.140, 0.420, 0.100, "生成主干", fc="white", ec=INK, fs=8.0)

label(ax, 0.520, 0.790, "几何成为输入的一部分，而不是靠全局向量猜", fs=7.8, color=MUTED, ha="left")
save(fig, "06", "fig06-01")
