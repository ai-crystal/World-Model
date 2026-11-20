import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.0, 3.4)

X0, X1 = 0.235, 0.965
t = np.linspace(0, 1, 300)
xs = X0 + t * (X1 - X0)


def smooth(u):
    return u * u * (3 - 2 * u)


rows = [
    (0.740, "照做", "按键与画面对得上", lambda u: 0.185 * smooth(u) + 0.004 * np.sin(11 * u)),
    (0.455, "忽略动作", "画面按惯性自己往下推", lambda u: 0.022 * u + 0.004 * np.sin(7 * u)),
    (0.170, "执行了但对不上", "方向对，幅度差一截", lambda u: 0.085 * smooth(u) + 0.012 * np.sin(13 * u)),
]

for y0, name, note, fn in rows:
    ax.plot([X0 - 0.012, X1 + 0.012], [y0, y0], color=GRID, lw=0.9, zorder=1)
    ax.plot(xs, y0 + 0.185 * smooth(t), color=INK, lw=1.1, ls=(0, (4, 2)), alpha=0.55, zorder=2)
    ax.plot(xs, y0 + fn(t), color=ACCENT, lw=1.8, zorder=3)
    label(ax, 0.030, y0 + 0.125, name, fs=8.8, color=INK, ha="left")
    label(ax, 0.030, y0 + 0.062, note, fs=7.4, color=MUTED, ha="left")
    # 动作输入
    for k in range(4):
        xa = X0 + 0.06 + k * 0.16
        ax.plot([xa, xa], [y0 - 0.048, y0 - 0.020], color=BLUE, lw=2.0, solid_capstyle="butt", zorder=3)
    label(ax, X0 - 0.020, y0 - 0.034, "按键", fs=7.2, color=BLUE, ha="right")

label(ax, X1, 0.035, "时间", fs=7.8, color=MUTED, ha="right")
label(ax, X0, 0.975, "虚线是期望的位移，实线是模型生成的结果", fs=7.6, color=MUTED, ha="left")
save(fig, "03", "fig03-02")
