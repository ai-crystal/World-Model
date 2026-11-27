# -*- coding: utf-8 -*-
"""第 6 章插图：MuZero 三函数、树搜索的四步、搜索与学习的闭环。"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); from figstyle import *


def fig01():
    fig, ax = canvas(7.2, 3.0)

    box(ax, 0.015, 0.60, 0.105, 0.120, "观测\n$\\mathbf{o}_{1:t}$", fc="white", ec=NAVY, fs=7.8)
    box(ax, 0.148, 0.60, 0.115, 0.120, "表示\n$h_\\theta$", fc="white", ec=BLUE, fs=8.0)
    for x, t in ((0.300, r"$\mathbf{s}^0$"), (0.500, r"$\mathbf{s}^1$"), (0.700, r"$\mathbf{s}^2$")):
        ax.add_patch(Ellipse((x + 0.050, 0.660), 0.095, 0.115, facecolor="#EFF4FF",
                             edgecolor=BLUE, lw=1.1, zorder=3))
        label(ax, x + 0.050, 0.660, t, fs=9.0, color=BLUE)

    arrow(ax, (0.122, 0.660), (0.145, 0.660), color=NAVY, lw=1.1)
    arrow(ax, (0.265, 0.660), (0.300, 0.660), color=BLUE, lw=1.1)
    for x0, x1, a, r in ((0.398, 0.498, r"$\mathbf{a}^1$", r"$r^1$"),
                         (0.598, 0.698, r"$\mathbf{a}^2$", r"$r^2$")):
        arrow(ax, (x0, 0.660), (x1, 0.660), color=GREEN, lw=1.2, ms=8)
        label(ax, (x0 + x1) / 2, 0.715, a, fs=8.4, color=GREEN)
        label(ax, (x0 + x1) / 2, 0.590, r, fs=8.4, color=ACCENT)

    for x in (0.300, 0.500, 0.700):
        ax.plot([x + 0.050, x + 0.050], [0.600, 0.470], color=FAINT, lw=0.9, ls=(0, (3, 3)))
        box(ax, x - 0.005, 0.340, 0.110, 0.125, "预测\n$f_\\theta$", fc="#FCFCFD", ec=PURPLE, fs=7.8)
        label(ax, x + 0.125, 0.402, r"$\mathbf{p},v$", fs=7.8, color=PURPLE, ha="left")

    label(ax, 0.360, 0.130, "动态函数 $g_\\theta$ 负责推进状态与给出即时奖励", fs=8.2, color=MUTED)
    label(ax, 0.500, 0.930, "整条链上没有解码器　状态不为任何观测服务", fs=8.6, color=MUTED)
    frame_note(ax, "展开长度 $K$ 通常为 5", y=0.02)
    save(fig, "06", "fig06-01")


def fig02():
    fig, ax = canvas(7.0, 3.3)

    root = (0.500, 0.870)
    kids = [(0.250, 0.650), (0.500, 0.650), (0.750, 0.650)]
    gk = [(0.160, 0.420), (0.330, 0.420)]

    for k in kids:
        ax.plot([root[0], k[0]], [root[1], k[1]], color=MUTED, lw=1.0, zorder=1)
    for g in gk:
        ax.plot([kids[0][0], g[0]], [kids[0][1], g[1]], color=MUTED, lw=1.0, zorder=1)
    ax.plot([kids[1][0], 0.520], [kids[1][1], 0.440], color=FAINT, lw=1.0,
            ls=(0, (3, 3)), zorder=1)

    ax.scatter([root[0]], [root[1]], s=240, facecolor="#EFF4FF", edgecolor=BLUE, lw=1.2, zorder=4)
    label(ax, root[0], root[1], r"$\mathbf{s}$", fs=8.8, color=BLUE)
    for k in kids:
        ax.scatter([k[0]], [k[1]], s=200, facecolor="white", edgecolor=INK, lw=1.1, zorder=4)
    for g in gk:
        ax.scatter([g[0]], [g[1]], s=200, facecolor="white", edgecolor=INK, lw=1.1, zorder=4)
    ax.scatter([0.520], [0.420], s=200, facecolor="white", edgecolor=FAINT, lw=1.0,
               ls="--", zorder=4)

    label(ax, 0.160, 0.355, r"$v=0.4$", fs=7.8, color=INK)
    label(ax, 0.330, 0.355, r"$v=0.1$", fs=7.8, color=INK)
    label(ax, 0.520, 0.360, "未展开", fs=7.4, color=FAINT)

    # 四步
    label(ax, 0.383, 0.800, "①", fs=9.0, color=ACCENT)
    label(ax, 0.183, 0.688, "①", fs=9.0, color=ACCENT, alpha=0)
    label(ax, 0.578, 0.470, "②", fs=9.0, color=ACCENT, ha="left")
    label(ax, 0.578, 0.395, "③", fs=9.0, color=ACCENT, ha="left")
    label(ax, 0.218, 0.700, "④", fs=9.0, color=ACCENT, ha="right")

    label(ax, 0.500, 0.955, "每一轮模拟走一条路径　几百轮之后根节点的访问次数就是策略", fs=8.4, color=MUTED)
    label(ax, 0.500, 0.150, r"① 选择　② 扩展　③ 评估　④ 回传", fs=8.6, color=ACCENT)
    frame_note(ax, "示意　分支数与深度都做了简化", y=0.02)
    save(fig, "06", "fig06-02")


def fig03():
    fig, ax = canvas(6.8, 3.2)

    box(ax, 0.360, 0.760, 0.280, 0.140, "先验 $\\mathbf{p}$ 与价值 $v$", fc="#F5F3FF", ec=PURPLE, fs=8.2)
    box(ax, 0.360, 0.430, 0.280, 0.140, "树搜索展开若干轮", fc="white", ec=GREEN, fs=8.2)
    box(ax, 0.360, 0.100, 0.280, 0.140, "训练更新 $\\theta$", fc="white", ec=INK, fs=8.2)

    arrow(ax, (0.500, 0.757), (0.500, 0.573), color=MUTED, lw=1.2)
    label(ax, 0.515, 0.665, "当作节点先验", fs=7.8, color=MUTED, ha="left")
    arrow(ax, (0.500, 0.427), (0.500, 0.243), color=MUTED, lw=1.2)
    label(ax, 0.515, 0.335, "访问次数与回传价值", fs=7.8, color=MUTED, ha="left")

    curve_arrow(ax, [(0.360, 0.130), (0.075, 0.130), (0.075, 0.830), (0.357, 0.830)],
                color=ACCENT, lw=1.3, ms=9)
    label(ax, 0.045, 0.500, "更强的先验", fs=8.0, color=ACCENT, rot=90)

    label(ax, 0.700, 0.170, "同一份数据", fs=7.6, color=FAINT, ha="left")
    label(ax, 0.700, 0.830, "下一轮搜索", fs=7.6, color=FAINT, ha="left")
    label(ax, 0.500, 0.955, "搜索是策略改进　训练是把改进写回参数", fs=8.6, color=MUTED)
    frame_note(ax, "闭环每一圈都让同样的模拟次数更值钱", y=0.02)
    save(fig, "06", "fig06-03")


def fig04():
    fig, ax = canvas(7.4, 3.4)

    label(ax, 0.215, 0.945, "一个节点里存的四样东西", fs=8.6, color=MUTED)
    rows = [(0.660, r"潜状态 $\mathbf{s}$"),
            (0.510, r"先验 $\mathbf{p}$（子动作上的分布）"),
            (0.360, r"访问计数 $n$、累计价值 $w$"),
            (0.210, r"入边奖励 $r$")]
    for y, t in rows:
        box(ax, 0.030, y, 0.370, 0.115, t, fc="white", ec=BLUE if "s" in t else INK, fs=7.8)
    label(ax, 0.215, 0.140, r"$Q=w/n$ 不存，用时现算", fs=7.6, color=FAINT)
    label(ax, 0.215, 0.075, "每条出边各存一份 $n,w,r$", fs=7.6, color=FAINT)

    ax.plot([0.425, 0.425], [0.075, 0.800], color=GRID, lw=1.0)

    label(ax, 0.700, 0.945, "一次回传：先加奖励，再折现", fs=8.6, color=MUTED)
    ys = [0.790, 0.520, 0.250]
    for i, y in enumerate(ys):
        ax.add_patch(Ellipse((0.700, y), 0.150, 0.135, facecolor="#EFF4FF",
                             edgecolor=BLUE, lw=1.1, zorder=4))
        label(ax, 0.700, y, r"$\mathbf{s}^{%d}$" % i, fs=8.4, color=BLUE)
        label(ax, 0.788, y, r"$n=%d$" % (8 - 3 * i), fs=7.0, color=MUTED, ha="left")
    for i in range(2):
        arrow(ax, (0.700, ys[i] - 0.072), (0.700, ys[i + 1] + 0.072), color=GREEN, lw=1.2, ms=8)
        label(ax, 0.722, (ys[i] + ys[i + 1]) / 2, r"$\mathbf{a}^{%d}$" % (i + 1), fs=7.8,
              color=GREEN, ha="left")
        label(ax, 0.600, (ys[i] + ys[i + 1]) / 2, r"$r^{%d}$" % (i + 1), fs=7.8,
              color=ACCENT, ha="right")

    curve_arrow(ax, [(0.615, 0.235), (0.500, 0.235), (0.500, 0.805), (0.613, 0.805)],
                color=PURPLE, lw=1.4, ms=9)
    label(ax, 0.468, 0.520, "回传", fs=8.0, color=PURPLE, rot=90)

    label(ax, 0.700, 0.130, r"$v\leftarrow r+\gamma v$　叶子处 $v$ 由预测函数给", fs=7.8, color=INK)
    label(ax, 0.700, 0.062, "顺序写反会让五步以后的估值系统性偏低", fs=7.6, color=FAINT)
    frame_note(ax, "示意　分支数与深度都做了简化", y=0.99)
    save(fig, "06", "fig06-04")


def fig05():
    fig, ax = canvas(7.2, 3.2)

    label(ax, 0.245, 0.945, "目标从哪来", fs=8.4, color=MUTED)
    label(ax, 0.600, 0.945, "要学的东西", fs=8.4, color=MUTED)

    rows = [(0.700, "环境", r"即时奖励 $u_t$", "奖励头", ACCENT),
            (0.470, "搜索回传", r"$n$ 步价值 $z_t$", "价值头", PURPLE),
            (0.240, "根节点访问分布", r"策略目标 $\pi_t$", "策略头", GREEN)]
    for y, src, tgt, head, c in rows:
        box(ax, 0.020, y, 0.180, 0.130, src, fc="white", ec=INK, fs=7.6)
        box(ax, 0.235, y, 0.215, 0.130, tgt, fc="#FCFCFD", ec=c, fs=7.6)
        box(ax, 0.485, y, 0.150, 0.130, head, fc="white", ec=c, fs=7.6)
        arrow(ax, (0.202, y + 0.065), (0.232, y + 0.065), color=MUTED, lw=1.0, ms=7)
        arrow(ax, (0.452, y + 0.065), (0.482, y + 0.065), color=c, lw=1.0, ms=7)

    box(ax, 0.680, 0.200, 0.170, 0.660, "三项\n损失", fc="#FDF2F8", ec=PINK, fs=8.0)
    for y in (0.765, 0.535, 0.305):
        arrow(ax, (0.637, y), (0.677, y), color=FAINT, lw=1.0, ms=7)

    label(ax, 0.765, 0.130, "没有任何一项经过解码器", fs=7.8, color=PINK)
    label(ax, 0.360, 0.150, "三份目标里", fs=7.4, color=FAINT)
    label(ax, 0.360, 0.100, "没有一份来自固定网络", fs=7.4, color=FAINT)
    frame_note(ax, "示意　搜索这一侧的梯度在目标处断开", y=0.99)
    save(fig, "06", "fig06-05")


if __name__ == "__main__":
    fig01()
    fig02()
    fig03()
    fig04()
    fig05()
