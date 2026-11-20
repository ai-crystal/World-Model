import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 2.65)

PW, TW, TH, TY = 0.285, 0.108, 0.145, 0.440
XS = [0.030, 0.360, 0.690]
TITLES = ["重叠区错位", "遮挡关系矛盾", "运动不共享"]
NOTES = [("竖线应是同一位置", "同一个墙角，两路差几个像素"),
         ("同一块路面，两路说法矛盾", "一路被车挡住，一路露出来"),
         ("同一个转弯，斜度不同", "自车姿态只有一个")]


def tile(x, y, fc="#F9FAFB", ec=INK, ls="-"):
    ax.add_patch(Rectangle((x, y), TW, TH, facecolor=fc, edgecolor=ec, lw=1.0, ls=ls, zorder=3))


def person(x, y, color=INK):
    ax.add_patch(Circle((x, y + 0.026), 0.007, facecolor="white", edgecolor=color, lw=1.0, zorder=5))
    ax.plot([x, x], [y - 0.012, y + 0.018], color=color, lw=1.4, zorder=5, solid_capstyle="round")


for i, x0 in enumerate(XS):
    ax.add_patch(Rectangle((x0, 0.235), PW, 0.555, facecolor="white", edgecolor=GRID, lw=0.9, zorder=1))
    label(ax, x0 + PW / 2, 0.850, TITLES[i], fs=8.8, color=INK)
    label(ax, x0 + 0.022, 0.760, "相机 A", fs=7.2, color=MUTED, ha="left")
    label(ax, x0 + PW - 0.022, 0.760, "相机 B", fs=7.2, color=MUTED, ha="right")
    label(ax, x0 + PW / 2, 0.380, NOTES[i][0], fs=7.4, color=INK)
    label(ax, x0 + PW / 2, 0.325, NOTES[i][1], fs=7.4, color=MUTED)

AX0 = [x + 0.022 for x in XS]
BX0 = [x + PW - 0.022 - TW for x in XS]
for a, b in zip(AX0, BX0):
    tile(a, TY); tile(b, TY)

# ---- 1 位置错位 ----
person(AX0[0] + 0.048, TY + 0.068)
person(BX0[0] + 0.062, TY + 0.068)
for x in (AX0[0] + 0.048, BX0[0] + 0.048):
    ax.plot([x, x], [TY + 0.014, TY + TH - 0.014], color=FAINT, lw=0.8, ls=":", zorder=4)
ax.plot([AX0[0] + 0.048, BX0[0] + 0.062], [TY + 0.030, TY + 0.030], color=PINK, lw=1.0, ls=(0, (2, 2)), zorder=6)

# ---- 2 遮挡矛盾 ----
ax.add_patch(Rectangle((AX0[1] + 0.018, TY + 0.040), 0.058, 0.062, facecolor="#9CA3AF", edgecolor=INK,
                       lw=0.8, zorder=4))
label(ax, AX0[1] + 0.047, TY + 0.071, "车", fs=7.4, color="white")
ax.add_patch(Rectangle((BX0[1] + 0.018, TY + 0.040), 0.058, 0.062, facecolor="#FDF2E9", edgecolor=ACCENT,
                       lw=0.9, ls=(0, (3, 2)), zorder=4))
label(ax, BX0[1] + 0.047, TY + 0.071, "空", fs=7.4, color=ACCENT)

# ---- 3 运动不共享 ----
ax.plot([AX0[2], AX0[2] + TW], [TY + 0.055, TY + 0.055], color=INK, lw=1.2, zorder=4)
ax.plot([BX0[2], BX0[2] + TW], [TY + 0.040, TY + 0.070], color=INK, lw=1.2, zorder=4)

save(fig, "05", "fig05-02")
