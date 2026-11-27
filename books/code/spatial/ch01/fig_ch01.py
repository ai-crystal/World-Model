# -*- coding: utf-8 -*-
"""第 1 章插图：三项能力与技术栈、观测到动作的四段路径。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa


def fig01():
    fig, ax = canvas(7.0, 3.75)
    rows = [
        (0.715, "感知", "看懂三维结构", "位置 朝向 尺寸 遮挡 可通行", ["单目深度", "前馈重建"], BLUE),
        (0.445, "生成", "造出可探索的世界", "走得进去 回头一致 光影随行", ["场景生成", "高斯溅射"], TEAL),
        (0.175, "行动", "在空间里做成事", "目标变成真实世界里的动作序列", ["视觉语言动作", "世界模型规划"], ACCENT),
    ]
    for y, tag, title, desc, chips, c in rows:
        box(ax, 0.02, y, 0.075, 0.155, tag, fc="white", ec=c, tc=c, fs=9.4, weight="bold")
        label(ax, 0.115, y + 0.108, title, fs=10.2, color=INK, ha="left", weight="bold")
        label(ax, 0.115, y + 0.048, desc, fs=8.6, color=MUTED, ha="left")
        x = 0.50
        for ch in chips:
            box(ax, x, y + 0.030, 0.155, 0.098, ch, fc=SOFT[1], ec=c, tc=INK, fs=8.4, lw=0.9)
            x += 0.172
    for y0, y1 in ((0.71, 0.605), (0.44, 0.335)):
        arrow(ax, (0.53, y0), (0.53, y1), color=FAINT, lw=1.1)
    curve_arrow(ax, [(0.82, 0.170), (0.82, 0.075), (0.058, 0.075), (0.058, 0.168)],
                color=ACCENT, lw=1.1, ms=9)
    label(ax, 0.46, 0.108, "行动暴露的几何误差 反过来要求更准的重建", fs=8.0, color=ACCENT)
    label(ax, 0.10, 0.955, "越往下 越靠近闭环", fs=8.4, color=FAINT, ha="left")
    save(fig, "01", "fig01-01")


def fig02():
    fig, ax = canvas(7.0, 3.6)
    y, h = 0.58, 0.20
    xs = [0.03, 0.25, 0.48, 0.74]
    ws = [0.14, 0.15, 0.18, 0.14]
    names = ["观测", "三维几何", "可推演的世界", "动作"]
    cols = [NAVY, BLUE, TEAL, ACCENT]
    for x, w, nm, c in zip(xs, ws, names, cols):
        box(ax, x, y, w, h, nm, fc="white", ec=c, fs=9.2)
    mids = [0.21, 0.44, 0.70]
    for i, xm in enumerate(mids):
        arrow(ax, (xs[i] + ws[i] + 0.002, y + h / 2), (xs[i + 1] - 0.002, y + h / 2),
              color=MUTED, lw=1.2)
        ax.plot([xm, xm], [y - 0.012, y - 0.048], color=FAINT, lw=0.7, ls=(0, (2, 2)))
    fails = [(0.21, "深度歧义 遮挡"), (0.44, "接触 动力学"), (0.70, "本体 延迟")]
    for xm, t in fails:
        label(ax, xm, 0.462, t, fs=7.8, color=MUTED, va="top")

    curve_arrow(ax, [(0.81, y + h + 0.005), (0.81, 0.868), (0.10, 0.868), (0.10, y + h + 0.007)],
                color=NAVY, lw=1.0, ls=":", ms=9)
    label(ax, 0.455, 0.906, "执行之后重新观测", fs=8.0, color=NAVY)

    box(ax, 0.30, 0.135, 0.17, 0.12, "语言目标", fc=SOFT[4], ec=GOLD, fs=8.8)
    curve_arrow(ax, [(0.472, 0.195), (0.552, 0.195), (0.552, y - 0.022)],
                color=GOLD, lw=1.1, ls="--", ms=9)
    label(ax, 0.575, 0.155, "只给目标 不碰几何", fs=7.8, color=GOLD, ha="left")
    save(fig, "01", "fig01-02")


fig01()
fig02()


def fig03():
    """三项能力各自的判据：一张四列的卡片表。"""
    fig, ax = canvas(7.2, 3.9)
    c_in, c_met, c_fail = 0.250, 0.400, 0.720
    ax.plot([0.020, 0.960], [0.905, 0.905], color=GRID, lw=1.0)
    for x, t in ((0.020, "能力"), (c_in, "输入"), (c_met, "度量与判据"), (c_fail, "典型失败")):
        label(ax, x, 0.930, t, fs=8.6, color=MUTED, ha="left", weight="bold")

    rows = [
        (0.610, ["理解三维结构"], BLUE, ["图像 视频", "扫描"],
         ["深度 法向 位姿误差", "报 95 分位而非均值"], ["透明 反光", "薄结构 动态"]),
        (0.360, ["生成可探索", "的世界"], TEAL, ["提示 图像", "布局"],
         ["外推一致 回访一致", "轨迹可控"], ["走远重复", "回头不一致"]),
        (0.110, ["在空间中行动"], ACCENT, ["观测", "目标"],
         ["成功率 时间 干预率", "违规次数"], ["长序列 可变形", "接触任务"]),
    ]
    for y, name, c, inp, metric, fail in rows:
        box(ax, 0.020, y, 0.205, 0.210, "", fc="white", ec=c, lw=1.0)
        for k, line in enumerate(name):
            off = 0.090 * (len(name) - 1 - 2 * k) / 2
            label(ax, 0.1225, y + 0.105 + off, line, fs=8.8, color=c, weight="bold")
        for k, line in enumerate(inp):
            label(ax, c_in, y + 0.138 - 0.056 * k, line, fs=8.0, color=INK, ha="left")
        for k, line in enumerate(metric):
            label(ax, c_met, y + 0.138 - 0.056 * k, line, fs=8.0, color=INK, ha="left")
        for k, line in enumerate(fail):
            label(ax, c_fail, y + 0.138 - 0.056 * k, line, fs=8.0, color=MUTED, ha="left")

    label(ax, 0.020, 0.035, "三张卡片的分数不能相加　它们的时间尺度从毫秒到小时", fs=8.2, color=FAINT, ha="left")
    save(fig, "01", "fig01-03")


def fig04():
    """六个维度上语言到三维的迁移难易。"""
    fig, ax = canvas(7.0, 3.85)
    hdr = 0.885
    label(ax, 0.030, hdr, "维度", fs=8.6, color=MUTED, ha="left", weight="bold")
    label(ax, 0.215, hdr, "语言", fs=8.6, color=MUTED, ha="left", weight="bold")
    label(ax, 0.430, hdr, "三维几何", fs=8.6, color=MUTED, ha="left", weight="bold")
    label(ax, 0.650, hdr, "问题性质", fs=8.6, color=MUTED, ha="left", weight="bold")
    ax.plot([0.030, 0.960], [0.862, 0.862], color=GRID, lw=1.0)

    rows = [
        ("监督落点", "逐位置标签", "全局约束", "结构问题", PINK),
        ("词表", "离散 有限", "无天然词表", "结构问题", PINK),
        ("数据来源", "人类已生产", "专门采集", "工程问题", GREEN),
        ("单样本成本", "近乎零", "采集加标定", "工程问题", GREEN),
        ("错误后果", "可以撤回", "物理不可逆", "结构问题", PINK),
        ("组合方式", "句法", "刚体变换群", "部分可迁移", GOLD),
    ]
    y = 0.775
    for dim, lg, sp, verdict, c in rows:
        ax.add_patch(Rectangle((0.030, y - 0.012), 0.005, 0.084, facecolor=c,
                               edgecolor="none", zorder=3))
        label(ax, 0.045, y + 0.030, dim, fs=8.8, color=INK, ha="left")
        label(ax, 0.215, y + 0.030, lg, fs=8.4, color=MUTED, ha="left")
        label(ax, 0.430, y + 0.030, sp, fs=8.4, color=INK, ha="left")
        label(ax, 0.650, y + 0.030, verdict, fs=8.2, color=c, ha="left", weight="bold")
        y -= 0.128
    ax.plot([0.030, 0.960], [0.078, 0.078], color=GRID, lw=0.9)
    label(ax, 0.030, 0.040, "绿色两行靠钱和时间就能补　粉色三行是结构问题　金色一行取决于怎么用", fs=8.4, color=FAINT, ha="left")
    save(fig, "01", "fig01-04")


def fig05():
    """评测的四个层次。"""
    fig, ax = canvas(7.0, 3.8)
    rows = [
        (0.700, "像素层", "画质 相似度 时序平滑", "PSNR  SSIM  LPIPS  FID\nVBench 多维打分", BLUE),
        (0.520, "几何层", "重投影一致 深度 位姿", "多视图一致性检查\nWorldScore 分维度打分", TEAL),
        (0.340, "物理层", "常识 因果 场景刚性", "VideoPhy  PhysBench\nStrideWorld  SciWorldBench", GOLD),
        (0.160, "任务层", "动作成功 干预 安全", "导入仿真跑策略\n真机长时试运行", ACCENT),
    ]
    for y, name, what, how, c in rows:
        box(ax, 0.075, y, 0.885, 0.135, "", fc="white", ec="#E5E7EB", lw=0.9)
        ax.add_patch(Rectangle((0.075, y), 0.010, 0.135, facecolor=c, edgecolor="none", zorder=4))
        label(ax, 0.100, y + 0.0675, name, fs=9.2, color=c, ha="left", weight="bold")
        label(ax, 0.235, y + 0.0675, what, fs=8.4, color=INK, ha="left")
        label(ax, 0.545, y + 0.0675, how, fs=8.0, color=MUTED, ha="left")
    for y0 in (0.700, 0.520, 0.340):
        arrow(ax, (0.035, y0 - 0.006), (0.035, y0 - 0.170), color=FAINT, lw=1.0, ms=8)
    label(ax, 0.014, 0.430, "代价与可信度同增", fs=8.2, color=FAINT, ha="center", rot=90)
    label(ax, 0.075, 0.095, "层间不包含　上一层好推不出下一层好", fs=8.2, color=FAINT, ha="left")
    save(fig, "01", "fig01-05")


fig03()
fig04()
fig05()
