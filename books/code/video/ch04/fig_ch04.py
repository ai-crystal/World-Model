# -*- coding: utf-8 -*-
"""第 4 章新增插图：误差增长、延迟预算、两条路线对照。

跑法：python books/code/video/ch04/fig_ch04.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *


# ---------------------------------------------------------------- fig04-04
def fig03():
    """三种情形下偏差随推演步数的变化，按式 (4.3)。"""
    k = np.arange(1, 121)
    e = 0.01
    open_loop = np.full_like(k, e, dtype=float)
    stable = np.zeros_like(k, dtype=float)
    unstable = np.zeros_like(k, dtype=float)
    for i in range(1, len(k)):
        stable[i] = 0.86 * stable[i - 1] + e
        unstable[i] = 1.045 * unstable[i - 1] + e * 1.10

    fig, ax = plt.subplots(figsize=(6.5, 3.4))
    ax.semilogy(k, open_loop, color=BLUE, lw=1.6)
    ax.semilogy(k, stable, color=GREEN, lw=1.6)
    ax.semilogy(k, unstable, color=ACCENT, lw=1.6)

    ax.annotate("开环：每步都有真值", xy=(70, e), xytext=(0, 8),
                textcoords="offset points", fontsize=8.2, color=BLUE, ha="center")
    ax.annotate("闭环加噪训练：有平台", xy=(60, stable[59]), xytext=(-6, 10),
                textcoords="offset points", fontsize=8.2, color=GREEN, ha="right")
    ax.annotate("闭环未处理：指数发散", xy=(44, unstable[43]), xytext=(56, 0.28),
                textcoords="data", fontsize=8.2, color=ACCENT, ha="left",
                arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.7))

    ax.axhline(1.0, color=FAINT, lw=0.8, ls=(0, (3, 3)))
    ax.text(2, 1.15, "这一条之上基本不能玩", fontsize=7.4, color=FAINT, ha="left")

    ax.set_xlabel("推演步数 $k$")
    ax.set_ylabel("偏差（对数轴）")
    ax.set_xlim(0, 120)
    ax.set_ylim(5e-3, 3.0)
    clean(ax, grid=True)
    ax.grid(True, which="major", color=GRID, lw=0.7)
    ax.text(0.985, 0.04, "按式 (4.3) 计算，$e=0.01$", transform=ax.transAxes,
            fontsize=7.4, color=FAINT, ha="right", va="bottom")
    save(fig, "04", "fig04-04")


# ---------------------------------------------------------------- fig04-05
def fig04():
    """四行配置的延迟预算堆叠。"""
    rows = ["低分辨率／四步\n无缓存", "低分辨率／四步\n带缓存",
            "中等分辨率／四步", "中等分辨率／一步蒸馏"]
    pre = np.array([2, 1, 3, 3])
    den = np.array([24, 14, 46, 16])
    dec = np.array([12, 12, 28, 28])
    post = np.array([4, 4, 5, 5])
    total = pre + den + dec + post

    fig, ax = plt.subplots(figsize=(6.6, 3.4))
    x = np.arange(len(rows))
    parts = [(pre, BLUE, "输入处理"), (den, ACCENT, "去噪"),
             (dec, PURPLE, "解码"), (post, GREEN, "后处理")]
    base = np.zeros(len(rows))
    for vals, c, lab in parts:
        ax.bar(x, vals, 0.5, bottom=base, color=c, label=lab, zorder=3)
        base = base + vals

    ax.axhline(50, color=PINK, lw=1.0, ls=(0, (5, 2)), zorder=4)
    ax.text(-0.42, 52, "五十毫秒的预算线", fontsize=7.8, color=PINK, ha="left", va="bottom")

    for xi, tt in zip(x, total):
        ax.text(xi, tt + 2.0, "%d" % tt, ha="center", fontsize=8.4, color=INK)
    ax.set_xticks(x)
    ax.set_xticklabels(rows, fontsize=7.8)
    ax.set_ylabel("每帧耗时（毫秒）")
    ax.set_ylim(0, 100)
    ax.set_xlim(-0.55, len(rows) - 0.45)
    clean(ax, grid=True)
    ax.grid(True, axis="y", color=GRID, lw=0.7)
    ax.legend(loc="upper left", fontsize=8.0, ncol=2)
    save(fig, "04", "fig04-05")


# ---------------------------------------------------------------- fig04-03
def fig05():
    """两条路线的结构对照。"""
    fig, ax = canvas(7.3, 3.4)

    # 上：像素路线
    band(ax, 0.06, 0.56, 0.92, 0.34, "在像素潜空间里做扩散")
    box(ax, 0.075, 0.605, 0.155, 0.140, "历史潜帧\n64 帧", fc="#FAFAFA", ec=INK, fs=7.8)
    box(ax, 0.270, 0.605, 0.150, 0.140, "卷积主干\n两层降采样", fc="white", ec=BLUE, fs=7.6)
    box(ax, 0.455, 0.605, 0.140, 0.140, "最小层\n时间注意力", fc=SOFT[1], ec=BLUE, fs=7.4)
    box(ax, 0.630, 0.605, 0.120, 0.140, "解码器", fc="white", ec=BLUE, fs=8.0)
    box(ax, 0.785, 0.605, 0.170, 0.140, "下一帧\n$320\\times200$", fc="#FAFAFA", ec=INK, fs=7.8)
    for x0, x1 in [(0.232, 0.268), (0.422, 0.453), (0.597, 0.628), (0.752, 0.783)]:
        arrow(ax, (x0, 0.675), (x1, 0.675))
    label(ax, 0.270, 0.505, "时间注意力只在最小的 $5$×$4$ 特征图上做，省下三个数量级",
          fs=7.4, color=MUTED, ha="left")

    # 下：潜空间路线
    band(ax, 0.06, 0.10, 0.92, 0.34, "在更紧的潜空间里做扩散")
    box(ax, 0.075, 0.145, 0.120, 0.140, "观测", fc="#FAFAFA", ec=INK, fs=7.8)
    box(ax, 0.225, 0.145, 0.120, 0.140, "编码器", fc="white", ec=PURPLE, fs=7.8)
    box(ax, 0.375, 0.145, 0.150, 0.140, "潜扩散\n条件去噪", fc=SOFT[3], ec=PURPLE, fs=7.6)
    box(ax, 0.555, 0.145, 0.110, 0.140, "奖励头", fc="white", ec=GREEN, fs=7.6)
    box(ax, 0.690, 0.145, 0.110, 0.140, "终止头", fc="white", ec=GREEN, fs=7.6)
    box(ax, 0.825, 0.145, 0.130, 0.140, "策略与价值\n只看特征", fc=SOFT[2], ec=GREEN, fs=7.2)
    for x0, x1 in [(0.197, 0.223), (0.347, 0.373), (0.527, 0.553), (0.667, 0.688), (0.802, 0.823)]:
        arrow(ax, (x0, 0.215), (x1, 0.215))
    arrow(ax, (0.450, 0.335), (0.450, 0.290), color=GREEN)
    label(ax, 0.438, 0.352, "动作", fs=7.2, color=GREEN, ha="center")
    save(fig, "04", "fig04-03")


if __name__ == "__main__":
    fig03()
    fig04()
    fig05()
