import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 3.25)

# ---- 条件通道 ----
band(ax, 0.42, 0.755, 0.552, 0.20, "")
label(ax, 0.435, 0.915, "条件通道", fs=8.2, color=MUTED, ha="left")
chips = ["文本", "首帧图像", "相机位姿", "动作"]
cw, cg = 0.125, 0.016
for i, t in enumerate(chips):
    box(ax, 0.428 + i * (cw + cg), 0.782, cw, 0.082, t, fc="#FDF2E9", ec=ACCENT, fs=8.2, lw=0.9)

# ---- 主流程 ----
labels = ["原始片段\nT×H×W", "时空分词器", "潜变量\nT′×H′×W′", "切块成序列", "扩散\nTransformer", "潜空间解码器"]
w, gap, y, h = 0.125, 0.038, 0.28, 0.20
xs = []
for i, lab in enumerate(labels):
    x = 0.03 + i * (w + gap)
    fc = "#EFF4FF" if i in (1, 5) else ("#F5F3FF" if i == 4 else "white")
    ec = BLUE if i in (1, 5) else (PURPLE if i == 4 else INK)
    box(ax, x, y, w, h, lab, fc=fc, ec=ec, fs=8.0)
    xs.append(x)

for i in range(len(labels) - 1):
    arrow(ax, (xs[i] + w + 0.004, y + h / 2), (xs[i + 1] - 0.004, y + h / 2), color=FAINT, lw=1.0)

# 条件 -> 主干
x4 = xs[4] + w / 2
arrow(ax, (x4, 0.752), (x4, y + h + 0.006), color=ACCENT, lw=1.2)
label(ax, x4 + 0.012, 0.63, "每个去噪步都注入", fs=8.0, color=ACCENT, ha="left")

# 采样循环
curve_arrow(ax, [(x4 - 0.030, y - 0.006), (x4 - 0.030, 0.205), (x4 + 0.030, 0.205), (x4 + 0.030, y - 0.006)],
            color=PURPLE, lw=1.1, ms=7)
label(ax, x4, 0.155, "采样器循环 K 步", fs=8.4, color=PURPLE)

# 输出提示
arrow(ax, (xs[5] + w - 0.004, y - 0.012), (xs[5] + w - 0.004, y - 0.075), color=BLUE, lw=1.1)
label(ax, xs[5] + w - 0.014, y - 0.10, "画面", fs=8.4, color=BLUE, ha="right")

# 上方标注两个域
label(ax, 0.03, 0.60, "像素侧", fs=8.0, color=MUTED, ha="left")
label(ax, 0.356, 0.60, "潜空间侧", fs=8.0, color=PURPLE, ha="left")
save(fig, "01", "fig01-01")
