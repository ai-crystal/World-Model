# -*- coding: utf-8 -*-
"""第 1 章插图：三种预测目标 / 误差随步长变化 / 分层架构里的世界模型。"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def _pixel_block(ax, x, y, w, h, nx=5, ny=5):
    for i in range(nx):
        for j in range(ny):
            v = 0.55 + 0.30 * np.sin(i * 0.9 + j * 1.3)
            ax.add_patch(Rectangle((x + w * i / nx, y + h * j / ny), w / nx, h / ny,
                                   facecolor=plt.cm.Greens(0.20 + 0.55 * v),
                                   edgecolor="none", alpha=0.9, zorder=2))
    grid(ax, x, y, w, h, nx, ny, color="#FFFFFF", lw=0.7)
    ax.add_patch(Rectangle((x, y), w, h, facecolor="none", edgecolor=INK, lw=1.0, zorder=4))


def fig1():
    fig, ax = canvas(7.0, 4.0)
    cols = [(0.035, "在像素上预测", "#FDF8F3"),
            (0.358, "在特征上预测", "#F5F8FF"),
            (0.681, "预测抽象变量", "#F4FBF7")]
    W = 0.284

    for x0, title, fc in cols:
        ax.add_patch(Rectangle((x0, 0.045), W, 0.885, facecolor=fc,
                               edgecolor="#E5E7EB", lw=0.8, zorder=0))
        label(ax, x0 + W / 2, 0.878, title, fs=9.4, color=NAVY, weight="bold")
        box(ax, x0 + 0.055, 0.730, W - 0.110, 0.085, r"观测 $\mathbf{o}_t$", fc="white",
            ec=SLATE, fs=9)
        arrow(ax, (x0 + W / 2, 0.726), (x0 + W / 2, 0.660), color=FAINT, lw=1.1)

    # ---- 第一栏
    x0 = cols[0][0]
    c = x0 + W / 2
    box(ax, x0 + 0.040, 0.545, W - 0.080, 0.110, "预测器", fc="white", ec=MUTED, fs=9)
    arrow(ax, (c, 0.541), (c, 0.480), color=FAINT, lw=1.1)
    _pixel_block(ax, x0 + 0.050, 0.320, 0.150, 0.155)
    label(ax, x0 + 0.208, 0.398, "整块\n像素", fs=8.4, color=MUTED, ha="left")
    arrow(ax, (c, 0.314), (c, 0.255), color=ACCENT, lw=1.2)
    box(ax, x0 + 0.030, 0.140, W - 0.060, 0.110, "逐像素算误差\n细节全部计入", fc="white",
        ec=ACCENT, fs=8.4)
    label(ax, c, 0.095, "不可约的项最大", fs=8.6, color=ACCENT)

    # ---- 第二栏
    x0 = cols[1][0]
    c = x0 + W / 2
    box(ax, x0 + 0.030, 0.545, W - 0.060, 0.110, "编码器 + 预测器", fc="white", ec=BLUE, fs=8.8)
    arrow(ax, (c, 0.541), (c, 0.478), color=FAINT, lw=1.1)
    ax.add_patch(Rectangle((x0 + 0.045, 0.340), W - 0.090, 0.130, facecolor="white",
                           edgecolor=BLUE, lw=1.1, zorder=3))
    for i in range(9):
        hgt = 0.030 + 0.070 * (0.35 + 0.65 * ((i * 5) % 9) / 8)
        ax.plot([x0 + 0.062 + i * 0.0195] * 2, [0.362, 0.362 + hgt],
                color=BLUE, lw=2.0, solid_capstyle="round", zorder=4)
    label(ax, c, 0.312, r"$\hat{\mathbf{s}}_{t+1}$ 一个向量", fs=8.6, color=BLUE)
    arrow(ax, (c + 0.098, 0.336), (c + 0.098, 0.258), color=BLUE, lw=1.2)
    box(ax, x0 + 0.030, 0.140, W - 0.060, 0.110, "在向量上算距离\n纹理已被压掉", fc="white",
        ec=BLUE, fs=8.4)
    label(ax, c, 0.095, "不可约的项变小", fs=8.6, color=BLUE)

    # ---- 第三栏
    x0 = cols[2][0]
    c = x0 + W / 2
    box(ax, x0 + 0.030, 0.545, W - 0.060, 0.110, "提特征 + 动力学", fc="white", ec=GREEN, fs=8.8)
    arrow(ax, (c, 0.541), (c, 0.470), color=FAINT, lw=1.1)
    box(ax, x0 + 0.035, 0.340, W - 0.070, 0.125, "位置  速度  质量", fc="white", ec=GREEN, fs=9)
    label(ax, c, 0.312, "共七个标量", fs=8.6, color=MUTED)
    arrow(ax, (c + 0.098, 0.336), (c + 0.098, 0.258), color=GREEN, lw=1.2)
    box(ax, x0 + 0.030, 0.140, W - 0.060, 0.110, "只对这几个量负责", fc="white", ec=GREEN, fs=8.0)
    label(ax, c, 0.095, "其余细节全部放弃", fs=8.6, color=GREEN)

    frame_note(ax, "三种做法都可行，差别在模型被要求为什么负责", x=0.985, y=0.955)
    save(fig, "01", "fig01-01")


def fig2():
    fig, ax = new(6.4, 3.2)
    ax.set_xlim(0, 30)
    ax.set_ylim(0, 1.05)
    clean(ax, grid=True, spines=("left", "bottom"))

    k = np.linspace(0, 30, 400)
    floor = 0.78
    pix = floor * (1 - np.exp(-k / 2.2)) + 0.004
    feat = 0.30 * (1 - np.exp(-k / 10.0)) + 0.02

    ax.fill_between(k, pix, floor, color=ACCENT, alpha=0.08, zorder=1)
    ax.axhline(floor, color=ACCENT, lw=1.0, ls=(0, (4, 3)), alpha=0.8, zorder=2)
    ax.plot(k, pix, color=ACCENT, lw=1.8, label="在像素上预测", zorder=3)
    ax.plot(k, feat, color=BLUE, lw=1.8, label="在特征上预测", zorder=3)
    ax.text(9.0, 0.815, "给定观测后不可约的地板", color=ACCENT, fontsize=8.6,
            va="bottom", ha="center")

    ax.set_xlabel("从当前帧往后的预测步数")
    ax.set_ylabel("归一化预测误差")
    ax.set_xticks([0, 5, 10, 15, 20, 25, 30])
    ax.set_yticks([0, 0.25, 0.50, 0.75, 1.0])
    ax.legend(loc="lower right", bbox_to_anchor=(0.995, 0.015), handlelength=1.6)
    ax.text(0.015, 0.955, "示意，非实测数据", transform=ax.transAxes,
            fontsize=8.2, color=FAINT, va="top")
    save(fig, "01", "fig01-02")


def fig3():
    fig, ax = canvas(7.0, 4.2)

    box(ax, 0.300, 0.885, 0.400, 0.078, "配置器　设定当前子目标", fc="#F5F3FF", ec=PURPLE, fs=9)
    arrow(ax, (0.400, 0.881), (0.400, 0.842), color=PURPLE, lw=1.1)
    label(ax, 0.412, 0.862, "子目标", fs=7.8, color=PURPLE, ha="left")
    arrow(ax, (0.702, 0.920), (0.800, 0.802), color=PURPLE, lw=1.0, rad=-0.1)

    ax.add_patch(Rectangle((0.035, 0.455), 0.615, 0.375, facecolor="#FFFCF6",
                           edgecolor=ACCENT, lw=0.9, ls=(0, (5, 3)), zorder=1))
    label(ax, 0.048, 0.805, "世界模型", fs=9, color=ACCENT, weight="bold", ha="left")

    box(ax, 0.052, 0.495, 0.125, 0.115, "编码器", fc="white", ec=MUTED, fs=8.8)
    arrow(ax, (0.180, 0.5525), (0.208, 0.5525), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    ax.add_patch(Ellipse((0.245, 0.5525), 0.068, 0.092, facecolor="#EEF2FF",
                         edgecolor=BLUE, lw=1.1, zorder=3))
    label(ax, 0.245, 0.5525, r"$\mathbf{s}_t$", fs=9.2, color=BLUE)
    arrow(ax, (0.282, 0.5525), (0.306, 0.5525), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    box(ax, 0.310, 0.495, 0.125, 0.115, "预测器", fc="white", ec=ACCENT, fs=8.8)
    arrow(ax, (0.438, 0.5525), (0.462, 0.5525), color=FAINT, lw=1.0, shrinkA=1, shrinkB=1)
    ax.add_patch(Ellipse((0.500, 0.5525), 0.072, 0.092, facecolor="#EEF2FF",
                         edgecolor=BLUE, lw=1.1, zorder=3))
    label(ax, 0.500, 0.5525, r"$\hat{\mathbf{s}}_{t+1}$", fs=9.2, color=BLUE)

    box(ax, 0.690, 0.640, 0.285, 0.150, "", fc="#FDF2E9", ec=GOLD)
    label(ax, 0.8325, 0.735, "代价模块", fs=9, color=INK)
    label(ax, 0.8325, 0.688, "本能代价 + 学到的评判器", fs=8.2, color=MUTED)
    arrow(ax, (0.520, 0.598), (0.700, 0.702), color=GOLD, lw=1.2, rad=-0.12,
          shrinkA=2, shrinkB=2)
    label(ax, 0.556, 0.692, "打分", fs=8.2, color=GOLD, ha="left")

    box(ax, 0.690, 0.455, 0.285, 0.130, "", fc="white", ec=BLUE)
    label(ax, 0.8325, 0.545, "行动者", fs=9, color=INK)
    label(ax, 0.8325, 0.498, r"动作序列 $\mathbf{a}_{t:t+k}$", fs=8.4, color=MUTED)
    arrow(ax, (0.780, 0.636), (0.780, 0.590), color=GOLD, lw=1.2, shrinkA=1, shrinkB=1)
    label(ax, 0.792, 0.613, "分数", fs=7.8, color=GOLD, ha="left")

    curve_arrow(ax, [(0.688, 0.500), (0.660, 0.500), (0.660, 0.400), (0.372, 0.400),
                     (0.372, 0.487)], color=BLUE, lw=1.1, ms=7)
    label(ax, 0.520, 0.428, "动作进入预测器", fs=8.0, color=BLUE)

    box(ax, 0.035, 0.270, 0.615, 0.090, "感知　原始信号 → 观测", fc="white", ec=SLATE, fs=8.6)
    arrow(ax, (0.114, 0.364), (0.114, 0.491), color=FAINT, lw=1.1, shrinkA=1, shrinkB=1)
    label(ax, 0.128, 0.428, r"$\mathbf{o}_t$", fs=9, color=MUTED, ha="left")

    box(ax, 0.035, 0.075, 0.615, 0.090, "环境", fc="#F9FAFB", ec=SLATE, fs=8.8)
    arrow(ax, (0.300, 0.169), (0.300, 0.266), color=SLATE, lw=1.0, shrinkA=1, shrinkB=1)
    label(ax, 0.314, 0.218, "传感器读数", fs=7.8, color=MUTED, ha="left")

    curve_arrow(ax, [(0.8325, 0.451), (0.8325, 0.130), (0.656, 0.130)],
                color=BLUE, lw=1.0, ls=(0, (4, 2)), ms=7)
    label(ax, 0.700, 0.098, "执行动作", fs=7.8, color=BLUE, ha="left")

    frame_note(ax, "依据 2022 年立场文件的分层提案绘制", x=0.988, y=0.010)
    save(fig, "01", "fig01-05")


def fig4():
    fig, ax = new(6.6, 3.5)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 1.12)
    clean(ax, grid=True, spines=("left", "bottom"))

    x = np.linspace(0, 10, 300)
    floor = 0.46
    reducible = 0.62 * np.exp(-x / 2.3) + 0.03
    total = floor + reducible

    ax.fill_between(x, 0, floor, color=ACCENT, alpha=0.14, zorder=1)
    ax.fill_between(x, floor, total, color=BLUE, alpha=0.11, zorder=1)
    ax.plot(x, total, color=BLUE, lw=1.9, zorder=4, label="总误差")
    ax.plot(x, np.full_like(x, floor), color=ACCENT, lw=1.3,
            ls=(0, (4, 3)), zorder=3, label="条件方差给出的地板")
    ax.plot(x, reducible, color=MUTED, lw=1.0,
            ls=(0, (1.5, 2.5)), zorder=3, label="可约部分")

    ax.text(2.30, 0.11, "地板　换更大模型也降不下去", color=ACCENT, fontsize=8.8,
            ha="center", va="center")
    ax.annotate("容量增加，这一块收缩", xy=(1.15, 0.84), xytext=(2.05, 1.02),
                fontsize=8.6, color=BLUE,
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=0.9,
                                shrinkA=3, shrinkB=3))
    ax.annotate("残余可约误差", xy=(7.05, 0.495), xytext=(5.55, 0.63),
                fontsize=8.0, color=MUTED, ha="left", va="center",
                arrowprops=dict(arrowstyle="-|>", color=FAINT, lw=0.7,
                                shrinkA=3, shrinkB=3))

    ax.set_xlabel("模型容量（参数量，对数尺度）")
    ax.set_ylabel("期望损失")
    ax.set_xticks([0, 2, 4, 6, 8, 10])
    ax.set_xticklabels([r"$10^6$", r"$10^7$", r"$10^8$", r"$10^9$", r"$10^{10}$", r"$10^{11}$"])
    ax.set_yticks([0, 0.25, 0.50, 0.75, 1.0])
    ax.legend(loc="upper right", bbox_to_anchor=(0.995, 0.995), handlelength=1.8)
    frame_note(ax, "示意，纵轴为归一化值", x=9.9, y=0.055)
    save(fig, "01", "fig01-03")


def fig5():
    fig, ax = new(6.8, 3.3)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.2)
    clean(ax, grid=True, spines=("bottom",))
    ax.set_yticks([])

    items = [
        ("1080p 原始一帧", 4.98e7, ACCENT, ""),
        ("H.264 码流一帧", 1.7e5, GOLD, "少 300 倍"),
        ("768 维半精度嵌入", 1.23e4, BLUE, "少 4000 倍"),
        ("一句场景描述", 1.0e3, TEAL, "少 5 万倍"),
        ("杯子状态十个量", 80, GREEN, "少 60 万倍"),
    ]
    ys = np.arange(len(items))[::-1]
    for y, (name, v, c, note) in zip(ys, items):
        ax.barh(y + 0.34, np.log10(v), height=0.42, color=c, alpha=0.20,
                edgecolor="none", zorder=2)
        ax.barh(y + 0.34, np.log10(v), height=0.10, color=c, alpha=0.95,
                edgecolor="none", zorder=3)
        ax.text(np.log10(v) + 0.12, y + 0.34, _bit_label(v), fontsize=8.4,
                color=c, va="center", ha="left", zorder=5)
        ax.text(0.06, y + 0.72, name, fontsize=8.8, color=INK, va="bottom", ha="left", zorder=5)
        if note:
            ax.text(3.05, y + 0.72, note, fontsize=8.0, color=FAINT, va="bottom", ha="left", zorder=5)

    ax.set_xticks([0, 1, 2, 3, 4, 5, 6, 7, 8])
    ax.set_xticklabels([r"$1$", r"$10$", r"$10^2$", r"$10^3$", r"$10^4$", r"$10^5$",
                        r"$10^6$", r"$10^7$", r"$10^8$"])
    ax.set_xlabel("每帧（或每个状态）携载的比特数，对数尺度")
    ax.set_xlim(0, 9.6)

    frame_note(ax, "按 8 位每通道、16 位每嵌入维度估算，像素为 1920×1080 三通道", x=9.55, y=4.62)
    save(fig, "01", "fig01-04")


def _bit_label(v):
    if v >= 1e6:
        return f"{v / 1e6:.1f} Mbit"
    if v >= 1e3:
        return f"{v / 1e3:.0f} kbit"
    return f"{v:.0f} bit"


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    fig5()
