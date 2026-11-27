# -*- coding: utf-8 -*-
"""第 8 章插图：世界模型在驾驶栈里的位置、三条路线的分工。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.1, 4.1)
    main = ["传感器", "感知", "占用预测", "规划", "控制"]
    xs = [0.020, 0.215, 0.410, 0.620, 0.820]
    ws = [0.150, 0.150, 0.160, 0.150, 0.150]
    cols = [NAVY, BLUE, TEAL, GOLD, ACCENT]
    for x, w, t, c in zip(xs, ws, main, cols):
        box(ax, x, 0.560, w, 0.140, t, fc="white", ec=c, fs=8.6)
    for i in range(4):
        arrow(ax, (xs[i] + ws[i] + 0.006, 0.630), (xs[i + 1] - 0.006, 0.630), color=MUTED, lw=1.2)

    label(ax, 0.490, 0.525, "接在感知后面", fs=7.4, color=TEAL)

    box(ax, 0.180, 0.790, 0.230, 0.120, "生成式世界模型", fc=SOFT[4], ec=PINK, fs=8.6)
    arrow(ax, (0.295, 0.787), (0.295, 0.705), color=PINK, lw=1.1, ls="--")
    label(ax, 0.307, 0.735, "造数据 训感知", fs=7.4, color=PINK, ha="left")

    box(ax, 0.560, 0.150, 0.250, 0.120, "隐空间推演　候选轨迹打分", fc=SOFT[4], ec=GOLD, fs=8.0)
    arrow(ax, (0.685, 0.273), (0.685, 0.557), color=GOLD, lw=1.1, ls="--")
    label(ax, 0.716, 0.395, "嵌进规划", fs=7.4, color=GOLD, ha="center", rot=90)

    box(ax, 0.180, 0.150, 0.250, 0.120, "闭环仿真　重放与造场景", fc=SOFT[0], ec=BLUE, fs=8.0)
    curve_arrow(ax, [(0.430, 0.210), (0.520, 0.210)], color=BLUE, lw=1.0, ls="--")
    label(ax, 0.180, 0.095, "生成的数据灌回训练", fs=7.4, color=BLUE)
    save(fig, "08", "fig08-03")


def fig02():
    fig, ax = canvas(7.1, 4.3)
    cards = [
        (0.020, "占用预测", TEAL, ["体素占据", "未来的体素", "几何精度", "小物体被格子吃掉"]),
        (0.350, "视频生成", PINK, ["多视角图像", "未来的画面", "感知质量", "物理一致性弱"]),
        (0.680, "生成式规划", GOLD, ["图像与历史", "轨迹与得分", "驾驶表现", "说不清为什么"]),
    ]
    rows = ["输入", "输出", "评价看什么", "短板"]
    for x, name, c, vals in cards:
        ax.add_patch(Rectangle((x, 0.060), 0.300, 0.760, facecolor="#FCFCFD",
                               edgecolor="#E8EAED", lw=0.8, zorder=1))
        label(ax, x + 0.150, 0.775, name, fs=9.6, color=c, weight="bold")
        for i, (r, v) in enumerate(zip(rows, vals)):
            y = 0.640 - i * 0.155
            label(ax, x + 0.150, y + 0.052, r, fs=7.6, color=FAINT)
            label(ax, x + 0.150, y, v, fs=8.4, color=INK)
            if i < 3:
                ax.plot([x + 0.035, x + 0.265], [y - 0.062, y - 0.062],
                        color="#EEF0F2", lw=0.8, zorder=2)
    label(ax, 0.500, 0.905, "锚点不同　不能跨着比", fs=8.6, color=INK)
    save(fig, "08", "fig08-05")



def fig03():
    """占用预测的精度随预测步长的衰减。"""
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    clean(ax, spines=("left", "bottom"))
    t = np.linspace(0, 3.0, 120)
    hard = np.exp(-(t / 1.05) ** 1.9)
    soft = np.exp(-(t / 1.55) ** 2.6)
    first = 0.995 - 0.012 * t
    ax.plot(t, hard, color=SLATE, lw=1.6, label="全程真值历史训练")
    ax.plot(t, soft, color=GREEN, lw=1.8, label="训练时混入自生成历史")
    ax.plot(t, first, color=PINK, lw=1.3, ls="--", label="每步都喂真值（不可部署）")
    ax.axhline(0.5, color=FAINT, lw=0.8, ls=":")
    ax.text(0.03, 0.53, "可用的下限", fontsize=7.4, color=FAINT)
    ax.set_xlim(0, 3.0); ax.set_ylim(0, 1.02)
    ax.set_xticks([0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_yticklabels(["0", "25%", "50%", "75%", "100%"])
    ax.set_xlabel("预测步长（秒）", fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_ylabel("IoU 相对第一步", fontsize=8.8, color=MUTED, labelpad=8)
    ax.tick_params(length=3, width=0.7)
    ax.legend(loc="lower left", fontsize=8.0, handlelength=1.8)
    ax.annotate("", xy=(1.62, 0.30), xytext=(1.62, 0.62),
                arrowprops=dict(arrowstyle="<|-|>", color=FAINT, lw=0.9))
    ax.text(1.68, 0.46, "混合训练挣来的差距", fontsize=7.4, color=FAINT)
    save(fig, "08", "fig08-01")


def fig04():
    """反事实敏感性测试。"""
    fig, ax = plt.subplots(figsize=(6.2, 3.7))
    clean(ax, spines=("left", "bottom"))
    d = np.linspace(0, 1.0, 100)
    good = 0.86 * d ** 0.85
    weak = 0.10 * d ** 0.45
    ax.plot(d, good, color=GREEN, lw=1.8)
    ax.plot(d, weak, color=PINK, lw=1.8, ls="--")
    ax.fill_between(d, weak, good, color=GREEN, alpha=0.06)
    ax.set_xlim(0, 1.0); ax.set_ylim(0, 1.0)
    ax.set_xlabel("两组输入动作的差　归一", fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_ylabel("生成结果的差　归一", fontsize=8.8, color=MUTED, labelpad=6)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.tick_params(length=3, width=0.7)
    ax.text(0.70, 0.76, "动作条件生效", fontsize=8.2, color=GREEN)
    ax.text(0.66, 0.155, "动作被外推替代\n给什么都一样", fontsize=8.0, color=PINK)
    ax.annotate("", xy=(0.855, 0.096), xytext=(0.855, 0.748),
                arrowprops=dict(arrowstyle="<|-|>", color=FAINT, lw=0.9))
    ax.text(0.62, 0.420, "这一段差距\n就是控制能力", fontsize=7.6, color=FAINT)
    save(fig, "08", "fig08-02")


def fig05():
    """闭环评测的三档协议。"""
    fig, ax = canvas(7.2, 4.1)
    rows = [
        (0.720, "记录回放", SLATE,
         ["其他车按日志", "自车自由", "物理只推自车"], "最便宜　偏离后其他车行为失真"),
        (0.440, "非反应式伪闭环", BLUE,
         ["前段全体按日志", "后段只评分", "多项子指标"], "可复现　看不到真正的交互"),
        (0.160, "全反应式", GREEN,
         ["智能体响应自车", "物理引擎推进", "生成模型替代规则"], "最接近真实　有仿真到真实的差距"),
    ]
    for y, name, c, boxes, note in rows:
        label(ax, 0.020, y + 0.155, name, fs=8.8, color=c, weight="bold", ha="left")
        xs = [0.020, 0.240, 0.460]
        for x, t in zip(xs, boxes):
            box(ax, x, y, 0.175, 0.115, t, fc="white", ec=c, fs=7.9)
        for i in range(2):
            arrow(ax, (xs[i] + 0.180, y + 0.0575), (xs[i + 1] - 0.006, y + 0.0575),
                  color=MUTED, lw=0.9, ms=6)
        arrow(ax, (0.640, y + 0.0575), (0.662, y + 0.0575), color=c, lw=1.0, ms=7)
        label(ax, 0.670, y + 0.0575, note, fs=7.3, color=MUTED, ha="left")
    label(ax, 0.500, 0.055, "成本与真实性同步上升　保真度决定了能得出什么结论", fs=8.2, color=FAINT)
    save(fig, "08", "fig08-04")


fig03()
fig04()
fig05()

fig01()
fig02()
