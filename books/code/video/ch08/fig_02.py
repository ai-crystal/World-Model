import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 2.75)

steps = [
    ("画质指标", "看起来像", "自动、便宜", MUTED),
    ("人工偏好", "更像人想要的", "需要标注人力", BLUE),
    ("干预实验", "真的学到了因果", "需要可控环境", PURPLE),
    ("下游任务", "对决策有用", "要闭环 代价最高", ACCENT),
]
W, SX, BASE, H = 0.205, 0.058, 0.150, 0.130

for i, (name, support, cost, c) in enumerate(steps):
    x = SX + i * (W + 0.012)
    h = H * (i + 1)
    ax.add_patch(Rectangle((x, BASE), W, h, facecolor=c, edgecolor="none", alpha=0.13, zorder=3))
    ax.add_patch(Rectangle((x, BASE), W, h, facecolor="none", edgecolor=c, lw=1.0, zorder=4))
    label(ax, x + W / 2, BASE + h / 2, name, fs=8.6, color=c)
    label(ax, x + W / 2, BASE + h + 0.055, support, fs=7.8, color=INK)
    label(ax, x + W / 2, BASE - 0.055, cost, fs=7.4, color=MUTED)

arrow(ax, (0.040, 0.120), (0.040, 0.760), color=FAINT, lw=1.0)
label(ax, 0.025, 0.440, "证据强度", fs=7.6, color=MUTED, ha="center", rot=90)
label(ax, SX, 0.850, "从下往上，代价与能支持的结论一起上升", fs=8.2, color=MUTED, ha="left")
save(fig, "08", "fig08-02")
