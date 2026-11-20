import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *

fig, ax = canvas(7.2, 3.9)

W, H, PITCH = 0.128, 0.130, 0.156
ZH = "$\\hat{z}$"


def lane(y, items, color=INK):
    n = len(items)
    total = n * W + (n - 1) * (PITCH - W)
    x0 = (1 - total) / 2
    xs = []
    for i, t in enumerate(items):
        x = x0 + i * PITCH
        box(ax, x, y - H / 2, W, H, t, fc="white", ec=color, fs=7.8)
        xs.append(x)
        if i:
            arrow(ax, (x - (PITCH - W) + 0.006, y), (x - 0.006, y), color=FAINT, lw=0.9)
    return xs


# ---------------- 训练 ----------------
band(ax, 0.018, 0.500, 0.964, 0.460, "")
label(ax, 0.032, 0.930, "训练　只有视频　没有动作标签", fs=8.6, color=MUTED, ha="left")

Y1 = 0.790
xs1 = lane(Y1, ["无标注视频", "视频分词器", "词元序列", "动力学模型", "预测下一帧"])
cx = xs1[2] + W / 2
box(ax, cx - 0.100, 0.580, 0.200, 0.100, "潜动作模型\n码本量化", fc="#F5F3FF", ec=PURPLE, fs=7.8)
arrow(ax, (cx, 0.724), (cx, 0.684), color=PURPLE, lw=1.0)
arrow(ax, (cx + 0.104, 0.620), (xs1[3] + W / 2, 0.722), color=PURPLE, lw=1.0, rad=-0.2)
label(ax, 0.032, 0.522, "相邻两帧之间的变化被压成一个编号，通道被故意做窄", fs=7.4, color=FAINT, ha="left")

# ---------------- 使用 ----------------
band(ax, 0.018, 0.040, 0.964, 0.400, "")
label(ax, 0.032, 0.400, "使用　有人按键", fs=8.6, color=MUTED, ha="left")

Y2 = 0.240
xs2 = lane(Y2, ["用户按键", "动作翻译", "潜动作 " + ZH, "动力学模型", "解码器", "画面"], color=BLUE)
label(ax, xs2[1] + W / 2, 0.348, "离线校准好的对应表", fs=7.2, color=FAINT)

curve_arrow(ax, [(xs2[5] + W / 2, 0.172), (xs2[5] + W / 2, 0.112),
                 (xs2[3] + W / 2, 0.112), (xs2[3] + W / 2, 0.170)],
            color=BLUE, lw=0.9, ms=7)
label(ax, (xs2[3] + xs2[5]) / 2 + W / 2, 0.078, "历史帧一起回灌", fs=7.4, color=BLUE)
save(fig, "03", "fig03-01")
