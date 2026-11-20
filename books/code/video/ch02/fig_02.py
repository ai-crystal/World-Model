import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 2.85)

W, H, Y0 = 0.275, 0.500, 0.245
base_y = Y0 + 0.245
spread = 0.155
targets = [base_y + spread, base_y, base_y - spread]
xs_in, xs_out = 0.098, W - 0.030
u = np.linspace(0, 1, 80)


def panel(x0):
    ax.add_patch(Rectangle((x0, Y0), W, H, facecolor="#FCFCFD", edgecolor=GRID, lw=0.9, zorder=1))


def branch(x0, t, **kw):
    ax.plot(x0 + xs_in + u * (xs_out - xs_in), base_y + (t - base_y) * u ** 1.6, zorder=3, **kw)


def strip(x0):
    for i in range(3):
        ax.add_patch(Rectangle((x0 + 0.020, base_y - 0.052 + i * 0.036), 0.050, 0.030,
                               facecolor="#F3F4F6", edgecolor=MUTED, lw=0.6, zorder=2))


def head(x0, title, mech, col):
    label(ax, x0 + W / 2, Y0 + H + 0.115, title, fs=9.4, color=col, weight="bold")
    label(ax, x0 + W / 2, Y0 + H + 0.045, mech, fs=7.6, color=MUTED)


def foot(x0, cost):
    label(ax, x0 + W / 2, Y0 - 0.115, cost, fs=7.8, color=INK)


DASH = dict(color="#D8DBE0", lw=1.0, ls=(0, (3, 2)))

# ---- A 逐帧回归：三条可能未来被平均 ----
x0 = 0.020
panel(x0); strip(x0)
for t in targets:
    branch(x0, t, **DASH)
ax.plot(x0 + xs_in + 0.02 + u * (xs_out - xs_in - 0.03), np.full_like(u, base_y), color=INK, lw=6.5,
        alpha=0.14, zorder=4, solid_capstyle="round")
ax.plot(x0 + xs_in + 0.02 + u * (xs_out - xs_in - 0.03), np.full_like(u, base_y), color=INK, lw=0.9,
        alpha=0.45, zorder=5)
head(x0, "逐帧回归", "输出是所有可能未来的平均", MUTED)
foot(x0, "走八步就糊成一片")

# ---- B 隐变量加解码 ----
x0 = 0.3625
panel(x0); strip(x0)
cols = [ACCENT, BLUE, GREEN]
for t, c in zip(targets, cols):
    branch(x0, t, color=c, lw=1.5)
for i, t in enumerate(targets):
    xt = x0 + xs_in + 0.42 * (xs_out - xs_in)
    yt = base_y + (t - base_y) * 0.42 ** 1.6
    label(ax, xt, yt + 0.026, f"$z_{i+1}$", fs=8.0, color=cols[i], ha="center")
head(x0, "隐变量加解码", "先猜一个潜编码再解码", BLUE)
foot(x0, "细节不稳 训练易崩")

# ---- C 扩散采样 ----
x0 = 0.705
panel(x0); strip(x0)
for t in targets:
    branch(x0, t, **DASH)
xs_curve = x0 + xs_in + u * (xs_out - xs_in)
ax.plot(xs_curve, base_y + (targets[0] - base_y) * u ** 1.6, color=ACCENT, lw=1.6, zorder=5)
ax.scatter([x0 + xs_in], [base_y], s=26, color=ACCENT, zorder=6, edgecolor="white", linewidth=0.8)
head(x0, "扩散采样", "从噪声出发生成一个未来", ACCENT)
foot(x0, "清晰 但要多步采样")

label(ax, 0.020, 0.035, "每一栏的左侧是同一段开头，右侧的虚线是数据里真实存在的几种后续", fs=7.4,
      color=FAINT, ha="left")
save(fig, "02", "fig02-02")
