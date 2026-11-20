# -*- coding: utf-8 -*-
"""第 1 章插图：三段式数据流、梦里的进化搜索、三个部件的训练信号。"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *


def fig01():
    fig, ax = canvas(7.2, 3.5)

    ax.add_patch(Rectangle((0.185, 0.115), 0.795, 0.815, facecolor="#FDF8F3",
                           edgecolor="#EBDFCF", lw=0.9, ls=(0, (5, 4)), zorder=0))
    label(ax, 0.585, 0.955, "模型内部　训练完成后可脱离真实环境", fs=8.6, color=ACCENT)
    label(ax, 0.095, 0.955, "真实环境", fs=8.6, color=NAVY)

    box(ax, 0.02, 0.42, 0.115, 0.22, "画面\n$\\mathbf{o}_t$", fc="white", ec=NAVY, fs=9)
    box(ax, 0.215, 0.42, 0.125, 0.22, "编码器\nV", fc="white", ec=BLUE, fs=9.2)
    ax.add_patch(Ellipse((0.437, 0.53), 0.082, 0.115, facecolor="#EFF4FF",
                         edgecolor=BLUE, lw=1.1, zorder=3))
    label(ax, 0.437, 0.53, r"$\mathbf{z}_t$", fs=9.6, color=BLUE)
    box(ax, 0.525, 0.42, 0.125, 0.22, "控制器\nC", fc="white", ec=GREEN, fs=9.2)
    ax.add_patch(Ellipse((0.742, 0.53), 0.082, 0.115, facecolor="#ECFDF5",
                         edgecolor=GREEN, lw=1.1, zorder=3))
    label(ax, 0.742, 0.53, r"$\mathbf{a}_t$", fs=9.6, color=GREEN)
    box(ax, 0.825, 0.42, 0.135, 0.22, "动态模型\nM", fc="white", ec=PURPLE, fs=9.2)

    arrow(ax, (0.137, 0.53), (0.212, 0.53), color=NAVY, lw=1.3)
    arrow(ax, (0.342, 0.53), (0.394, 0.53), color=BLUE, lw=1.3)
    arrow(ax, (0.480, 0.53), (0.522, 0.53), color=BLUE, lw=1.3)
    arrow(ax, (0.652, 0.53), (0.699, 0.53), color=GREEN, lw=1.3)
    arrow(ax, (0.785, 0.53), (0.822, 0.53), color=GREEN, lw=1.3)

    # 下一时刻的状态回到控制器
    curve_arrow(ax, [(0.892, 0.413), (0.892, 0.235), (0.560, 0.235), (0.560, 0.408)],
                color=PURPLE, lw=1.2, ms=9)
    label(ax, 0.700, 0.290, r"$\mathbf{z}_{t+1}$ 与 $\mathbf{h}_{t+1}$ 回传", fs=8.0,
          color=PURPLE)

    label(ax, 0.240, 0.330, "编码器与动态模型", fs=8.2, color=MUTED, ha="left")
    label(ax, 0.240, 0.285, "在真实数据上训练", fs=8.2, color=MUTED, ha="left")
    label(ax, 0.240, 0.165, "控制器只在模型内部训练", fs=8.2, color=GREEN, ha="left")
    frame_note(ax, "$32$ 维潜变量　$256$ 维循环状态　$867$ 个控制器参数", y=0.02)
    save(fig, "01", "fig01-01")


def fig02():
    fig, ax = canvas(7.0, 3.6)

    box(ax, 0.03, 0.50, 0.195, 0.30,
        "参数分布\n" + r"$\mathcal{N}(\mu,\Sigma)$", fc="#F5F3FF", ec=PURPLE, fs=8.8)
    label(ax, 0.52, 0.935, "从同一组参数分布里采样，每组的参数在模型里跑一整局", fs=8.6, color=MUTED)

    ax.plot([0.272, 0.272], [0.395, 0.815], color=PURPLE, lw=1.1, zorder=2)
    ax.plot([0.228, 0.272], [0.650, 0.650], color=PURPLE, lw=1.1, zorder=2)

    rows = [(0.815, "$R_1$"), (0.605, "$R_2$"), (0.395, "$R_3$")]
    for y, r in rows:
        arrow(ax, (0.276, y), (0.313, y), color=PURPLE, lw=1.0, ms=7)
        box(ax, 0.316, y - 0.0675, 0.340, 0.135, "控制器在模型里跑一局", fc="white", ec=GREEN, fs=8.4)
        label(ax, 0.700, y, r, fs=9.4, color=ACCENT)

    # 汇总总线
    ax.plot([0.765, 0.765], [0.815, 0.145], color=ACCENT, lw=1.1, zorder=2)
    for y, _ in rows:
        ax.plot([0.722, 0.765], [y, y], color=ACCENT, lw=1.1, zorder=2)

    box(ax, 0.316, 0.075, 0.340, 0.140, "按总回报排序　重估分布", fc="#FFFBEB", ec=ACCENT, fs=8.6)
    arrow(ax, (0.765, 0.145), (0.660, 0.145), color=ACCENT, lw=1.1)

    curve_arrow(ax, [(0.313, 0.145), (0.130, 0.145), (0.130, 0.494)],
                color=ACCENT, lw=1.2, ms=9)
    label(ax, 0.152, 0.268, "更新分布\n重新采样", fs=7.9, color=ACCENT, ha="left")
    frame_note(ax, "示意　每一代采样数十到上百组参数", y=0.02)
    save(fig, "01", "fig01-02")


def fig03():
    fig, ax = canvas(7.0, 3.3)

    heads = [("部件", 0.115), ("训练信号", 0.455), ("怎么更新", 0.790)]
    for t, x in heads:
        label(ax, x, 0.895, t, fs=9.0, color=MUTED, weight="bold")
    ax.plot([0.03, 0.97], [0.855, 0.855], color="#D1D5DB", lw=0.9)

    rows = [
        ("编码器 V", "$96\\times96$ 画面\n还原误差 + KL", "梯度下降"),
        ("动态模型 M", "$\\mathbf{z}_t,\\mathbf{a}_t\\rightarrow\\mathbf{z}_{t+1}$\n混合密度似然", "梯度下降"),
        ("控制器 C", "整局总回报\n一个标量", "进化策略\n不要求可微"),
    ]
    ys = [0.700, 0.470, 0.240]
    for (name, sig, upd), y in zip(rows, ys):
        band(ax, 0.03, y - 0.100, 0.94, 0.200, "", fc="#FCFCFD")
        box(ax, 0.045, y - 0.048, 0.140, 0.096, name, fc="white", ec=INK, fs=8.8)
        label(ax, 0.315, y, sig, fs=8.2, color=INK, ha="left")
        label(ax, 0.725, y, upd, fs=8.4, color=INK, ha="left")

    frame_note(ax, "三段各自独立训练　没有联合优化　真实环境只在上两行出现", y=0.03)
    save(fig, "01", "fig01-03")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
