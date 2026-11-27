# -*- coding: utf-8 -*-
"""第 6 章新增插图：记忆的三种载体、环路误差、两种几何绑定方式。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa
from matplotlib.patches import Rectangle, FancyArrowPatch


def _frames(ax, x0, y, n=5, w=0.023, h=0.088, gap=0.007, color=SLATE, fc="#F9FAFB"):
    for i in range(n):
        x = x0 + i * (w + gap)
        ax.add_patch(Rectangle((x, y - h / 2), w, h, facecolor=fc, edgecolor=color,
                               lw=0.9, zorder=3))
        ax.plot([x + w * 0.25, x + w * 0.75], [y + h * 0.18, y + h * 0.18],
                color=GRID, lw=0.8, zorder=4)
        ax.plot([x + w * 0.25, x + w * 0.75], [y - h * 0.05, y - h * 0.05],
                color=GRID, lw=0.8, zorder=4)
    return x0 + n * (w + gap)


def fig03():
    fig, ax = canvas(7.2, 4.0)
    rows = [
        ("a", 0.80, "扩展注意力窗口", BLUE),
        ("b", 0.50, "固定槽位", PURPLE),
        ("c", 0.20, "循环状态", GREEN),
    ]
    for tag, y, name, col in rows:
        label(ax, 0.022, y, f"（{tag}）", fs=8.6, color=MUTED, ha="left")
        x_end = _frames(ax, 0.072, y)
        arrow(ax, (x_end + 0.002, y), (0.268, y), color=FAINT, lw=0.9)

    # a：宽缓存
    box(ax, 0.272, 0.735, 0.320, 0.130, "缓存全部 $K,V$", fc="#EFF4FF", ec=BLUE, fs=8.2)
    for i in range(9):
        ax.plot([0.286 + i * 0.033] * 2, [0.745, 0.855], color=BLUE, lw=0.7,
                alpha=0.35, zorder=4)
    arrow(ax, (0.596, 0.80), (0.640, 0.80), color=FAINT, lw=0.9)
    box(ax, 0.642, 0.755, 0.100, 0.090, "输出", fc="white", ec=INK, fs=8.2)
    label(ax, 0.760, 0.800, "精确回溯\n成本与长度成正比", fs=7.6, color=BLUE, ha="left")

    # b：定长槽位
    box(ax, 0.272, 0.435, 0.320, 0.130, "", fc="#F5F3FF", ec=PURPLE)
    label(ax, 0.432, 0.535, "记忆词元  $M$ 个槽位", fs=8.0, color=PURPLE)
    for i in range(6):
        ax.add_patch(Rectangle((0.310 + i * 0.042, 0.452), 0.028, 0.058,
                               facecolor=PURPLE, edgecolor=PURPLE, lw=0.8,
                               alpha=0.22, zorder=4))
    label(ax, 0.432, 0.392, "写：交叉注意力覆盖", fs=7.2, color=MUTED)
    arrow(ax, (0.596, 0.500), (0.640, 0.500), color=FAINT, lw=0.9)
    box(ax, 0.642, 0.455, 0.100, 0.090, "输出", fc="white", ec=INK, fs=8.2)
    label(ax, 0.760, 0.500, "容量固定\n会互相覆盖", fs=7.6, color=PURPLE, ha="left")

    # c：循环状态
    box(ax, 0.272, 0.135, 0.320, 0.130, "状态 $\\mathbf{h}_t$", fc="#ECFDF5", ec=GREEN, fs=8.6)
    ax.add_patch(FancyArrowPatch((0.556, 0.266), (0.505, 0.266),
                                 connectionstyle="arc3,rad=-0.55",
                                 arrowstyle="-|>", mutation_scale=8,
                                 color=GREEN, lw=1.0, zorder=5))
    label(ax, 0.405, 0.300, "逐帧更新", fs=7.2, color=GREEN)
    arrow(ax, (0.596, 0.200), (0.640, 0.200), color=FAINT, lw=0.9)
    box(ax, 0.642, 0.155, 0.100, 0.090, "输出", fc="white", ec=INK, fs=8.2)
    label(ax, 0.760, 0.200, "成本恒定\n容量最小", fs=7.6, color=GREEN, ha="left")

    label(ax, 0.072, 0.930, "历史帧", fs=7.6, color=MUTED, ha="left")
    label(ax, 0.980, 0.930, "三者只能同时满足两项", fs=7.6, color=INK, ha="right")
    frame_note(ax, "可回溯性 · 每帧成本 · 容量")
    save(fig, "06", "fig06-03")
    plt.close(fig)


def fig04():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.0),
                             gridspec_kw={"width_ratios": [1.0, 1.12]})
    ax = axes[0]
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    cx, cy, rx, ry = 0.50, 0.50, 0.34, 0.32
    t = np.linspace(0, 2 * np.pi, 400)
    gx, gy = cx + rx * np.cos(t), cy + ry * np.sin(t)
    ax.plot(gx, gy, color=INK, lw=1.3, zorder=3)
    e = t / (2 * np.pi)
    ax.plot(gx + 0.075 * e, gy - 0.045 * e, color=ACCENT, lw=1.2, ls=(0, (4, 2)), zorder=4)

    ax.scatter([cx + rx], [cy], s=42, color=INK, zorder=6, edgecolor="white", linewidth=0.8)
    label(ax, cx + rx + 0.020, cy + 0.070, "起点 = 终点", fs=7.4, color=INK, ha="left")
    ax.scatter([cx + rx + 0.075], [cy - 0.045], s=42, color=ACCENT, zorder=6,
               edgecolor="white", linewidth=0.8)
    arrow(ax, (cx + rx + 0.078, cy - 0.050), (cx + rx + 0.004, cy - 0.012),
          color=ACCENT, lw=1.1, style="<|-|>", ms=8)
    label(ax, cx + rx + 0.095, cy - 0.075, "$E_t$", fs=8.6, color=ACCENT, ha="left")

    mx, my = cx - rx * 0.02, cy + ry
    ax.plot([mx, mx], [my, my + 0.085], color=SLATE, lw=1.0, zorder=5)
    ax.add_patch(Polygon([[mx, my + 0.085], [mx + 0.060, my + 0.070], [mx, my + 0.055]],
                         closed=True, facecolor=SLATE, edgecolor=SLATE, lw=0.8, zorder=6))
    label(ax, mx + 0.070, my + 0.088, "中段标志物", fs=7.4, color=SLATE, ha="left")

    for ang, txt in [(0.9, "去程"), (4.0, "回程")]:
        px, py = cx + rx * np.cos(ang) * 1.28, cy + ry * np.sin(ang) * 1.28
        label(ax, px, py, txt, fs=7.4, color=MUTED)
    label(ax, 0.02, 0.040, "实线 给定轨迹　虚线 从生成视频反解", fs=7.4, color=MUTED, ha="left")

    ax2 = axes[1]
    L = np.linspace(0, 10, 200)
    a, b1, b2 = 0.06, 0.004, 0.030
    ax2.plot(L, np.sqrt(a * L) + b1 * L, color=GREEN, lw=1.6, label="仅随机误差")
    ax2.plot(L, np.sqrt(a * L) + b2 * L, color=ACCENT, lw=1.6, label="叠加 2% 尺度偏差")
    ax2.set_xlabel("路径长度 $L$（百米）")
    ax2.set_ylabel("平移漂移 $e$（米）")
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 1.05)
    clean(ax2, grid=True, spines=("left", "bottom"))
    ax2.legend(loc="lower right")
    ax2.annotate("曲线向上弯\n说明系统偏差主导", xy=(7.9, 0.735), xytext=(1.9, 0.97),
                 fontsize=7.6, color=ACCENT, va="top",
                 arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=0.9,
                                 shrinkA=4, shrinkB=3))
    ax2.set_title("两种误差增长形态（示意）", fontsize=9.0, color=INK, pad=6)
    plt.tight_layout(w_pad=1.4)
    save(fig, "06", "fig06-05")


def fig05():
    fig, ax = canvas(7.2, 4.0)
    label(ax, 0.030, 0.930, "高斯循环", fs=8.8, color=ACCENT, ha="left", weight="bold")
    box(ax, 0.060, 0.700, 0.200, 0.110, "三维高斯集", fc="#FDF2E9", ec=ACCENT, fs=8.4)
    box(ax, 0.320, 0.700, 0.210, 0.110, "渲染\n颜色图与深度图", fc="white", ec=INK, fs=8.2)
    box(ax, 0.610, 0.700, 0.220, 0.110, "生成模型补细节", fc="white", ec=INK, fs=8.4)
    box(ax, 0.610, 0.470, 0.220, 0.110, "反投与筛选", fc="white", ec=INK, fs=8.4)
    arrow(ax, (0.262, 0.755), (0.318, 0.755), color=FAINT, lw=1.0)
    arrow(ax, (0.532, 0.755), (0.608, 0.755), color=FAINT, lw=1.0)
    arrow(ax, (0.720, 0.698), (0.720, 0.582), color=FAINT, lw=1.0)
    label(ax, 0.735, 0.638, "生成帧", fs=7.2, color=MUTED, ha="left")
    curve_arrow(ax, [(0.608, 0.525), (0.160, 0.525), (0.160, 0.696)], color=ACCENT, lw=1.1)
    label(ax, 0.385, 0.556, "新增点回写", fs=7.2, color=ACCENT)

    ax.plot([0.030, 0.970], [0.420, 0.420], color=GRID, lw=0.8)

    label(ax, 0.030, 0.370, "占用预测", fs=8.8, color=BLUE, ha="left", weight="bold")
    box(ax, 0.060, 0.140, 0.190, 0.110, "占用栅格\n$200\\times200\\times16$", fc="#EFF4FF",
        ec=BLUE, fs=7.8)
    box(ax, 0.300, 0.140, 0.180, 0.110, "分词器\n$\\mathrm{VQ}$", fc="white", ec=INK, fs=8.0)
    box(ax, 0.530, 0.140, 0.190, 0.110, "自回归预测", fc="white", ec=INK, fs=8.4)
    box(ax, 0.770, 0.140, 0.180, 0.110, "解码回栅格", fc="white", ec=INK, fs=8.2)
    arrow(ax, (0.252, 0.195), (0.298, 0.195), color=FAINT, lw=1.0)
    arrow(ax, (0.482, 0.195), (0.528, 0.195), color=FAINT, lw=1.0)
    arrow(ax, (0.722, 0.195), (0.768, 0.195), color=FAINT, lw=1.0)
    curve_arrow(ax, [(0.858, 0.252), (0.858, 0.320), (0.155, 0.320), (0.155, 0.252)],
                color=BLUE, lw=1.0, ls=(0, (4, 2)))
    label(ax, 0.700, 0.345, "下一帧", fs=7.2, color=BLUE)
    label(ax, 0.115, 0.100, "几何由体素保证", fs=7.2, color=MUTED)
    label(ax, 0.935, 0.100, "无外观", fs=7.2, color=MUTED, ha="right")
    save(fig, "06", "fig06-04")
    plt.close(fig)


fig03()
fig04()
fig05()
