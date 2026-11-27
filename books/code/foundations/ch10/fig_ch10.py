# -*- coding: utf-8 -*-
"""第 10 章插图：指标与感知的分歧、分布距离的两个陷阱、证据阶梯。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa
from scipy.ndimage import gaussian_filter, shift as ndshift


def _scene(n=96):
    y, x = np.mgrid[0:n, 0:n] / n
    img = 0.25 + 0.35 * x
    disc = ((x - 0.62) ** 2 + (y - 0.38) ** 2) < 0.075
    bar = (x < 0.28) & (y > 0.55) & (y < 0.72)
    img = np.where(disc, 0.85, img)
    img = np.where(bar, 0.55, img)
    img = np.where(((x - 0.62) ** 2 + (y - 0.38) ** 2 < 0.012), 0.35, img)
    return np.clip(img, 0, 1)


def _psnr(a, b):
    mse = np.mean((a - b) ** 2)
    return 10 * np.log10(1.0 / max(mse, 1e-9))


def fig01():
    gt = _scene()
    moved = ndshift(gt, shift=(0, 4), order=1, mode="nearest")
    blur = gaussian_filter(gt, sigma=2.2)
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.7))
    items = [(gt, "真值", ""), (moved, "整体平移四像素", "%.2f dB" % _psnr(gt, moved)),
             (blur, "高斯模糊", "%.2f dB" % _psnr(gt, blur))]
    for ax, (img, ttl, sub) in zip(axes, items):
        ax.imshow(img, cmap="gray", vmin=0, vmax=1)
        ax.set_title(ttl, fontsize=8.8, color=INK, pad=4)
        ax.set_xticks([])
        ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_edgecolor(GRID)
        if sub:
            ax.set_xlabel("PSNR " + sub, fontsize=8.0, color=ACCENT)
    fig.text(0.01, 0.005, "图为合成场景，数值按本图实际计算", ha="left", va="bottom",
             fontsize=7.2, color=FAINT)
    plt.tight_layout()
    save(fig, "10", "fig10-01")


def fig02():
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.9))

    ax = axes[0]
    models = ["模型甲", "模型乙"]
    f1 = [62.0, 54.0]
    f2 = [51.0, 60.0]
    xx = np.arange(2)
    ax.bar(xx - 0.17, f1, width=0.32, color=ACCENT, alpha=0.85, label="特征器一")
    ax.bar(xx + 0.17, f2, width=0.32, color=BLUE, alpha=0.75, label="特征器二")
    ax.set_xticks(xx)
    ax.set_xticklabels(models, fontsize=8.6)
    ax.set_ylabel("分数（越低越好）")
    ax.set_ylim(0, 72)
    ax.legend(loc="upper center", fontsize=8.0)
    clean(ax, grid=True)
    ax.set_title("换特征器，排序翻转", fontsize=8.8, color=INK, pad=5)

    ax = axes[1]
    n = np.array([32, 64, 128, 256, 512, 1024])
    d = 95 + 260 / np.sqrt(n)
    ax.plot(n, d, color=GREEN, lw=1.6, marker="o", ms=3.5)
    ax.set_xscale("log")
    ax.set_xlabel("评估用样本量")
    ax.set_ylabel("估出的分布距离")
    ax.set_ylim(90, 150)
    clean(ax, grid=True)
    ax.set_title("样本少，距离被高估", fontsize=8.8, color=INK, pad=5)

    fig.text(0.99, 0.005, "两条曲线与柱高均为示意", ha="right", va="bottom",
             fontsize=7.2, color=FAINT)
    plt.tight_layout(w_pad=1.8)
    save(fig, "10", "fig10-03")


def fig03():
    fig, ax = canvas(6.8, 3.2)
    levels = [("重建  画面像不像", 0.14, "#F3F4F6", FAINT),
              ("预测  能不能往后走", 0.34, SOFT[1], BLUE),
              ("干预  是否跟着动作变", 0.54, SOFT[0], ACCENT),
              ("下游  能不能带来更好的决策", 0.74, SOFT[2], GREEN)]
    for i, (t, y, fc, ec) in enumerate(levels):
        w = 0.42 + i * 0.10
        box(ax, 0.5 - w / 2, y, w, 0.14, t, fc=fc, ec=ec, fs=9.0, weight="normal")
        if i:
            arrow(ax, (0.5, y - 0.055), (0.5, y - 0.005), color=FAINT, lw=1.1, ms=8)
    label(ax, 0.07, 0.30, "证据变强", fs=8.2, color=MUTED, rot=90)
    arrow(ax, (0.035, 0.20), (0.035, 0.72), color=FAINT, lw=1.1, ms=8)
    label(ax, 0.5, 0.955, "越往上，越难被指标造假", fs=8.6, color=INK)
    save(fig, "10", "fig10-05")


# ---------- 以下为第二轮扩写新增 ----------

def _ssim(a, b, win=8, C1=0.01 ** 2, C2=0.03 ** 2):
    n = a.shape[0] // win * win
    A = a[:n, :n].reshape(n // win, win, n // win, win).transpose(0, 2, 1, 3).reshape(-1, win * win)
    B = b[:n, :n].reshape(n // win, win, n // win, win).transpose(0, 2, 1, 3).reshape(-1, win * win)
    ma, mb = A.mean(1), B.mean(1)
    va, vb = A.var(1), B.var(1)
    cov = ((A - ma[:, None]) * (B - mb[:, None])).mean(1)
    num = (2 * ma * mb + C1) * (2 * cov + C2)
    den = (ma ** 2 + mb ** 2 + C1) * (va + vb + C2)
    return float(np.mean(num / den))


def fig_blur():
    """图 10-2 平移与模糊对 PSNR、SSIM 的影响（实算，双纵轴）。"""
    gt = _scene(160)
    deg = np.linspace(0.3, 5.0, 24)
    pb, sb = [], []
    for sd in deg:
        b = gaussian_filter(gt, sigma=sd)
        pb.append(_psnr(gt, b))
        sb.append(_ssim(gt, b))
    mv = np.arange(0, 13)
    pm, sm = [], []
    for k in mv:
        sh = ndshift(gt, shift=(0, int(k)), order=1, mode="nearest")
        pm.append(_psnr(gt, sh))
        sm.append(_ssim(gt, sh))

    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.85))
    for ax, xs, ps, ss, xl, ttl in (
            (axes[0], deg, pb, sb, "模糊强度 $\\sigma$（像素）", "高斯模糊"),
            (axes[1], mv, pm, sm, "平移量（像素）", "整体平移")):
        ax.plot(xs, ps, color=ACCENT, lw=1.7, label="PSNR")
        ax.set_xlabel(xl, fontsize=8.8)
        ax.set_ylabel("PSNR（dB）", fontsize=8.8, color=ACCENT)
        ax.tick_params(axis="y", colors=ACCENT)
        ax.set_ylim(min(ps) - 3, 48)
        ax2 = ax.twinx()
        ax2.plot(xs, ss, color=BLUE, lw=1.7, ls="--", label="SSIM")
        ax2.set_ylabel("SSIM", fontsize=8.8, color=BLUE)
        ax2.tick_params(axis="y", colors=BLUE)
        ax2.set_ylim(0.55, 1.03)
        ax.set_title(ttl, fontsize=8.8, color=INK, pad=5)
        clean(ax, grid=True)
        ax2.spines["top"].set_visible(False)
        for sp in ("left",):
            ax2.spines[sp].set_visible(False)
    axes[0].text(0.06, 0.30, "PSNR 实线（左轴）", transform=axes[0].transAxes,
                 fontsize=7.2, color=ACCENT)
    axes[0].text(0.06, 0.18, "SSIM 虚线（右轴）", transform=axes[0].transAxes,
                 fontsize=7.2, color=BLUE)
    fig.text(0.99, 0.02, "同一张合成场景图实算", ha="right", va="bottom",
             fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "10", "fig10-02")


def _wilson(p, n, z=1.96):
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return h


def fig_wilson():
    """图 10-4 置信区间半宽随样本量的收缩（实算）。"""
    n = np.unique(np.round(np.logspace(1, 4, 120)).astype(int))
    fig, ax = plt.subplots(figsize=(6.6, 3.0))
    for p0, col in ((0.5, ACCENT), (0.7, GREEN), (0.9, BLUE)):
        h = np.array([_wilson(p0, int(k)) for k in n])
        ax.loglog(n, 100 * h, color=col, lw=1.7, label="成功率 %.1f" % p0)
    ax.set_xlabel("每组样本量 $n$（对数）", fontsize=9.2)
    ax.set_ylabel("区间半宽（百分点）", fontsize=9.2)
    ax.set_xlim(10, 10000)
    ax.legend(loc="lower left", fontsize=8.2)
    ax.axhline(2.5, color=FAINT, lw=0.9, ls=":")
    label(ax, 1400, 0.82, "半宽 2.5 点对应五个点的差距", fs=7.2, color=MUTED, ha="left")
    clean(ax, grid=True)
    fig.text(0.99, 0.02, "Wilson 区间，置信水平 95%", ha="right", va="bottom",
             fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "10", "fig10-04")


def fig_leak():
    """图 10-6 三种划分方式下的集合重叠（示意）。"""
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.5))
    rng = np.random.default_rng(2)
    titles = ["按帧随机划分", "按片段划分", "按场景划分"]
    for k, (ax, ttl) in enumerate(zip(axes, titles)):
        for scene in range(3):
            y0 = 0.72 - scene * 0.27
            for i in range(12):
                x = 0.08 + i * 0.072
                if k == 0:
                    tr = rng.random() < 0.7
                elif k == 1:
                    tr = (i // 4) != 1
                else:
                    tr = scene != 1
                col = (ACCENT if tr else BLUE)
                ax.add_patch(Rectangle((x, y0), 0.058, 0.11, facecolor=col,
                                       alpha=0.75, edgecolor="none"))

        ax.set_xlim(0, 1)
        ax.set_ylim(0.05, 0.95)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_title(ttl, fontsize=8.6, color=INK, pad=4)
        for sp in ax.spines.values():
            sp.set_visible(False)
    fig.text(0.5, 0.02, "橙为训练集，蓝为测试集；每行一个场景，每格一帧",
             ha="center", va="bottom", fontsize=7.4, color=FAINT)
    plt.tight_layout()
    save(fig, "10", "fig10-06")


fig01()
fig_blur()
fig02()
fig_wilson()
fig03()
fig_leak()
