# -*- coding: utf-8 -*-
"""第 3 章新增插图：三部件与损失、动作翻译校准、码本权衡。

跑法：python books/code/video/ch03/fig_ch03.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *


# ---------------------------------------------------------------- fig03-03
def fig03():
    """三个部件与各自的损失，重点是那条 3 位宽的窄通道。"""
    fig, ax = canvas(7.3, 3.25)

    bands = [(0.610, 0.170, "分词器"), (0.345, 0.170, "潜动作"), (0.080, 0.170, "动力学")]
    for y0, h, name in bands:
        ax.add_patch(Rectangle((0.10, y0), 0.88, h, facecolor="#FCFCFD", edgecolor=GRID,
                               lw=0.8, zorder=1))
        label(ax, 0.052, y0 + h / 2, name, fs=8.6, color=INK, ha="center", rot=90)

    # ---- 分词器
    y = 0.653
    box(ax, 0.125, y, 0.135, 0.085, "视频帧 $x^t$", fc="#FAFAFA", ec=INK, fs=8.0)
    box(ax, 0.300, y, 0.165, 0.085, "时空 Transformer", fc="white", ec=BLUE, fs=7.6)
    box(ax, 0.505, y, 0.105, 0.085, "量化", fc=SOFT[1], ec=BLUE, fs=8.0)
    box(ax, 0.650, y, 0.135, 0.085, "解码器", fc="white", ec=BLUE, fs=8.0)
    arrow(ax, (0.262, y + 0.043), (0.298, y + 0.043))
    arrow(ax, (0.467, y + 0.043), (0.503, y + 0.043))
    arrow(ax, (0.612, y + 0.043), (0.648, y + 0.043))
    label(ax, 0.800, y + 0.052, "重建＋码本", fs=7.6, color=ACCENT, ha="left")
    label(ax, 0.800, y + 0.012, "码本 $K_t$ 个码字", fs=7.2, color=MUTED, ha="left")

    # ---- 潜动作
    y = 0.388
    box(ax, 0.125, y, 0.135, 0.085, "相邻两帧", fc="#FAFAFA", ec=INK, fs=8.0)
    box(ax, 0.300, y, 0.115, 0.085, "编码器", fc="white", ec=GREEN, fs=8.0)
    ax.add_patch(Rectangle((0.455, y + 0.008), 0.048, 0.069, facecolor=SOFT[2],
                           edgecolor=GREEN, lw=1.5, zorder=4))
    box(ax, 0.545, y, 0.095, 0.085, "$\\mathbf{a}_t$", fc=SOFT[2], ec=GREEN, fs=9)
    arrow(ax, (0.262, y + 0.042), (0.298, y + 0.042))
    arrow(ax, (0.417, y + 0.042), (0.452, y + 0.042), color=GREEN)
    arrow(ax, (0.505, y + 0.042), (0.543, y + 0.042), color=GREEN)
    label(ax, 0.479, y - 0.028, "3 位", fs=7.4, color=GREEN)
    label(ax, 0.680, y + 0.052, "预测＋码本", fs=7.6, color=ACCENT, ha="left")
    label(ax, 0.680, y + 0.012, "通道宽 $\\log_2 K$ 位", fs=7.2, color=MUTED, ha="left")

    # ---- 动力学
    y = 0.123
    box(ax, 0.125, y, 0.135, 0.085, "历史词元", fc="#FAFAFA", ec=INK, fs=8.0)
    box(ax, 0.300, y, 0.140, 0.085, "掩码预测", fc="white", ec=PURPLE, fs=8.0)
    box(ax, 0.485, y, 0.150, 0.085, "下一帧词元", fc="white", ec=PURPLE, fs=7.8)
    arrow(ax, (0.262, y + 0.042), (0.298, y + 0.042))
    arrow(ax, (0.442, y + 0.042), (0.483, y + 0.042))
    label(ax, 0.680, y + 0.052, "掩码交叉熵", fs=7.6, color=ACCENT, ha="left")
    label(ax, 0.680, y + 0.012, "遮住比例 $\\gamma$", fs=7.2, color=MUTED, ha="left")

    # a_t 只往动力学流
    curve_arrow(ax, [(0.592, 0.384), (0.592, 0.270), (0.371, 0.270), (0.371, 0.212)],
                color=GREEN, lw=1.2)
    label(ax, 0.610, 0.280, "只走这一条", fs=7.4, color=GREEN, ha="left")
    save(fig, "03", "fig03-03")


# ---------------------------------------------------------------- fig03-05
def fig04():
    """动作翻译的校准流程。"""
    fig, ax = canvas(7.2, 3.3)

    box(ax, 0.03, 0.74, 0.19, 0.13, "候选编号\n$k=1\\ldots K$", fc=SOFT[2], ec=GREEN, fs=8.0)
    box(ax, 0.28, 0.74, 0.17, 0.13, "固定起始帧", fc="#FAFAFA", ec=INK, fs=8.0)
    box(ax, 0.51, 0.74, 0.18, 0.13, "动力学推演", fc="white", ec=PURPLE, fs=8.0)
    box(ax, 0.03, 0.44, 0.19, 0.13, "推演结果", fc="white", ec=INK, fs=8.2)
    box(ax, 0.51, 0.44, 0.18, 0.13, "期望变化", fc=SOFT[0], ec=ACCENT, fs=8.2)
    box(ax, 0.25, 0.20, 0.17, 0.12, "比对得分", fc=SOFT[4], ec=ACCENT, fs=8.2)
    box(ax, 0.51, 0.20, 0.18, 0.12, "取最高者", fc=SOFT[4], ec=ACCENT, fs=8.2)
    box(ax, 0.75, 0.20, 0.22, 0.12, "固定为映射\n按键 $\\to k^*$", fc=SOFT[2], ec=GREEN, fs=7.6)

    arrow(ax, (0.222, 0.805), (0.277, 0.805))
    arrow(ax, (0.452, 0.805), (0.507, 0.805))
    arrow(ax, (0.600, 0.738), (0.150, 0.575), rad=0.15)
    arrow(ax, (0.222, 0.505), (0.335, 0.505))
    arrow(ax, (0.600, 0.505), (0.335, 0.505))
    arrow(ax, (0.335, 0.500), (0.335, 0.325))
    arrow(ax, (0.422, 0.260), (0.507, 0.260))
    arrow(ax, (0.692, 0.260), (0.748, 0.260))

    label(ax, 0.03, 0.085, "每个按键、每个候选各一次；不需要动作标签", fs=7.8,
          color=MUTED, ha="left")
    label(ax, 0.640, 0.408, "径向膨胀", fs=7.6, color=MUTED, ha="center")
    save(fig, "03", "fig03-05")


# ---------------------------------------------------------------- fig03-04
def fig05():
    """码本大小与两项指标（示意）。"""
    K = np.logspace(0, 3, 200)
    recon = 1 - 0.55 / K ** 0.45
    ctrl = 1 - 0.35 / K ** 0.12

    fig, ax = plt.subplots(figsize=(6.4, 3.3))
    ax.semilogx(K, recon, color=BLUE, lw=1.7)
    ax.semilogx(K, ctrl, color=ACCENT, lw=1.7)
    ax.annotate("重建质量", xy=(40, 1 - 0.55 / 40 ** 0.45), xytext=(-4, 11),
                textcoords="offset points", fontsize=8.4, color=BLUE, ha="right")
    ax.annotate("动作可分度", xy=(200, 1 - 0.35 / 200 ** 0.12), xytext=(0, 12),
                textcoords="offset points", fontsize=8.4, color=ACCENT, ha="center")

    ax.axvline(8, color=MUTED, lw=0.9, ls=(0, (3, 3)))
    ax.text(9, 0.30, "常用量级", fontsize=7.6, color=MUTED, ha="left")

    ax.set_xlabel("码本大小 $K$（对数轴）")
    ax.set_ylabel("指标（示意，越接近 1 越好）")
    ax.set_xlim(1, 1e3)
    ax.set_ylim(0.2, 1.05)
    clean(ax, grid=True)
    ax.grid(True, which="major", color=GRID, lw=0.7)
    ax.text(0.985, 0.04, "曲线形状是示意的，不是实测", transform=ax.transAxes,
            fontsize=7.4, color=FAINT, ha="right", va="bottom")
    save(fig, "03", "fig03-04")


if __name__ == "__main__":
    fig03()
    fig04()
    fig05()
