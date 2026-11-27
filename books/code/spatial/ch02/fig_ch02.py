# -*- coding: utf-8 -*-
"""第 2 章插图：同一场景的五种表示、存储与速度的取舍、高斯参数与投影。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from figstyle import *   # noqa

EV = np.array([0.9, -1.2, 0.75]); EV = EV / np.linalg.norm(EV)
RX = np.array([0.8, 0.6, 0.0])
UY = np.array([-0.268, 0.357, 0.893])
YC = 0.45


def P(p):
    return (0.8 * p[0] + 0.6 * p[1], YC + (-0.268 * p[0] + 0.357 * p[1] + 0.893 * p[2]) - YC)


def D(p):
    return float(np.dot(p, EV))


def scene_points(step=0.08):
    pts = []
    g = np.arange(-1.1, 1.1001, step)
    for x in g:
        for y in g:
            pts.append((x, y, 0.0))
    for x in g:
        for z in np.arange(0, 1.3001, step):
            pts.append((x, 1.1, z))
            pts.append((-1.1, x, z))
    st2 = step * 0.45
    for x in np.arange(-0.15, 0.4501, st2):
        for y in np.arange(-0.2, 0.4001, st2):
            pts.append((x, y, 0.55))
    for y in np.arange(-0.2, 0.4001, st2):
        for z in np.arange(0, 0.5501, st2):
            pts.append((0.45, y, z))
    for x in np.arange(-0.15, 0.4501, st2):
        for z in np.arange(0, 0.5501, st2):
            pts.append((x, 0.4, z))
    c, r = np.array([-0.62, 0.52, 0.34]), 0.24
    for th in np.linspace(0.01, np.pi - 0.01, 26):
        for ph in np.linspace(0, 2 * np.pi, 46, endpoint=False):
            pts.append(tuple(c + r * np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])))
    return np.array(pts)


def quad_mesh():
    quads = []
    g = np.arange(-1.1, 1.1001, 0.22)
    for i in range(len(g) - 1):
        for j in range(len(g) - 1):
            quads.append([(g[i], g[j], 0), (g[i + 1], g[j], 0), (g[i + 1], g[j + 1], 0), (g[i], g[j + 1], 0)])
    gz = np.arange(0, 1.3001, 0.26)
    for i in range(len(g) - 1):
        for k in range(len(gz) - 1):
            quads.append([(g[i], 1.1, gz[k]), (g[i + 1], 1.1, gz[k]), (g[i + 1], 1.1, gz[k + 1]), (g[i], 1.1, gz[k + 1])])
            quads.append([(-1.1, g[i], gz[k]), (-1.1, g[i + 1], gz[k]), (-1.1, g[i + 1], gz[k + 1]), (-1.1, g[i], gz[k + 1])])
    x0, x1, y0, y1, z0, z1 = -0.15, 0.45, -0.2, 0.4, 0.0, 0.55
    n = 3
    xs = np.linspace(x0, x1, n + 1); ys = np.linspace(y0, y1, n + 1); zs = np.linspace(z0, z1, n + 1)
    for i in range(n):
        for j in range(n):
            quads.append([(xs[i], ys[j], z1), (xs[i + 1], ys[j], z1), (xs[i + 1], ys[j + 1], z1), (xs[i], ys[j + 1], z1)])
    for i in range(n):
        for k in range(n):
            quads.append([(x1, ys[i], zs[k]), (x1, ys[i + 1], zs[k]), (x1, ys[i + 1], zs[k + 1]), (x1, ys[i], zs[k + 1])])
            quads.append([(xs[i], y1, zs[k]), (xs[i + 1], y1, zs[k]), (xs[i + 1], y1, zs[k + 1]), (xs[i], y1, zs[k + 1])])
    c, r = np.array([-0.62, 0.52, 0.34]), 0.24
    ths = np.linspace(0.02, np.pi - 0.02, 7); phs = np.linspace(0, 2 * np.pi, 12, endpoint=False)
    for a in range(len(ths) - 1):
        for b in range(len(phs)):
            def on(t, p):
                return tuple(c + r * np.array([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)]))
            quads.append([on(ths[a], phs[b]), on(ths[a], phs[(b + 1) % len(phs)]),
                          on(ths[a + 1], phs[(b + 1) % len(phs)]), on(ths[a + 1], phs[b])])
    return quads


def make_panel(cx, cy, sx=0.060):
    sy = sx * 7.0 / 4.55
    return lambda p: (cx + sx * P(p)[0], cy + sy * (P(p)[1] - YC))


def fig01():
    fig, ax = canvas(7.0, 4.55)
    pts = scene_points(0.075)
    quads = quad_mesh()
    rng = np.random.default_rng(7)
    cells = {}
    for p in pts:
        k = tuple((np.array(p) / 0.11).astype(int))
        cells[k] = np.array(k) * 0.11
    xs = [0.105, 0.395, 0.685, 0.285, 0.575]
    ys = [0.615, 0.615, 0.615, 0.150, 0.150]
    names = ["点云", "体素", "网格", "隐式场", "高斯溅射"]
    for cx, cy, nm in zip(xs, ys, names):
        label(ax, cx, cy + 0.175, nm, fs=9.4, color=INK, weight="bold")

    f = make_panel(xs[0], ys[0])
    idx = np.argsort([D(p) for p in pts])
    xy = np.array([f(pts[i]) for i in idx])
    dd = np.array([D(pts[i]) for i in idx])
    ax.scatter(xy[:, 0], xy[:, 1], s=1.7, color="#3F4E5E", alpha=0.42, linewidths=0, zorder=3)

    f = make_panel(xs[1], ys[1])
    for c in sorted(cells.values(), key=D):
        p = f(c)
        ax.add_patch(Rectangle((p[0] - 0.0025, p[1] - 0.0034), 0.0050, 0.0068,
                               facecolor="#DCE6F2", edgecolor="#7E93AD", lw=0.32, zorder=3))

    f = make_panel(xs[2], ys[2])
    order = np.argsort([np.mean([D(q) for q in qd]) for qd in quads])
    for i in order:
        ax.add_patch(Polygon([f(q) for q in quads[i]], closed=True, facecolor="#EFF3F7",
                             edgecolor="#7C8FA6", lw=0.32, zorder=3))

    cx, cy = xs[3], ys[3]
    f = make_panel(cx, cy)
    N = 220
    gx = np.linspace(cx - 0.128, cx + 0.128, N)
    gy = np.linspace(cy - 0.128, cy + 0.128, N)
    GX, GY = np.meshgrid(gx, gy)
    PP = np.column_stack([GX.ravel(), GY.ravel()])
    M = np.zeros(N * N)
    C = np.zeros(N * N)
    for qd in quads:
        poly = np.array([f(q) for q in qd])
        inside = Path(poly).contains_points(PP).astype(float)
        M = np.maximum(M, inside)
        C += inside
    M = M.reshape(N, N)
    C = C.reshape(N, N)
    k = np.exp(-0.5 * (np.arange(-9, 10) / 2.6) ** 2)
    k = k / k.sum()
    def blur(A):
        A = A.copy()
        for i in range(N):
            A[i, :] = np.convolve(A[i, :], k, mode="same")
        for j in range(N):
            A[:, j] = np.convolve(A[:, j], k, mode="same")
        return A
    Mb = blur(M)
    ds = np.array([np.mean([D(q) for q in qd]) for qd in quads])
    t = (ds - ds.min()) / (ds.max() - ds.min() + 1e-9)
    c0 = np.array([0.965, 0.984, 0.980])
    c1 = np.array([0.541, 0.729, 0.698])
    for i in order:
        col = c0 + (c1 - c0) * t[i]
        ax.add_patch(Polygon([f(q) for q in quads[i]], closed=True, facecolor=col,
                             edgecolor="none", zorder=3))
    ax.contour(GX, GY, Mb, levels=[0.30, 0.72], colors=[TEAL], linewidths=0.5,
               alpha=0.35, zorder=4)

    f = make_panel(xs[4], ys[4])
    sel = pts[rng.choice(len(pts), 340, replace=False)]
    for p in sorted(sel, key=D):
        c = f(p)
        ax.add_patch(Ellipse(c, 0.007 + 0.008 * rng.random(), 0.009 + 0.011 * rng.random(),
                             angle=rng.uniform(0, 180), facecolor=[BLUE, TEAL, SLATE][rng.integers(0, 3)],
                             alpha=0.17, edgecolor="none", zorder=3))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    save(fig, "02", "fig02-02")


def fig02():
    fig, ax = plt.subplots(figsize=(6.6, 4.0))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    clean(ax, spines=("left", "bottom"))
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel("存储开销　越往右越费", fontsize=9.2, color=MUTED, labelpad=7)
    ax.set_ylabel("渲染速度　越往上越快", fontsize=9.2, color=MUTED, labelpad=7)
    items = [(2.4, 5.2, "点云", SLATE, "中"), (6.4, 7.0, "体素", GOLD, "高"),
             (1.9, 8.6, "网格", GREEN, "低"), (1.7, 1.9, "隐式场", TEAL, "低"),
             (8.0, 8.9, "高斯溅射", BLUE, "高")]
    for x, y, nm, c, _ in items:
        ax.scatter([x], [y], s=340, color=c, alpha=0.13, zorder=2)
        ax.scatter([x], [y], s=44, color=c, zorder=3)
        ax.annotate(nm, (x, y), xytext=(0, -24), textcoords="offset points",
                    ha="center", va="top", fontsize=9.4, color=INK)
    ax.plot([0.5, 9.7], [9.38, 9.38], color=GRID, lw=0.8, ls=(0, (3, 3)))
    label(ax, 4.9, 9.72, "又快又省的位置是空的", fs=8.6, color=FAINT)
    label(ax, 9.4, 0.55, "位置只表示相对关系", fs=8.0, color=FAINT, ha="right")
    save(fig, "02", "fig02-05")


def fig03():
    fig, ax = canvas(7.0, 3.4)
    cx, cy = 0.14, 0.52
    ax.add_patch(Ellipse((cx, cy), 0.20, 0.34, angle=-22, facecolor=SOFT[1],
                         edgecolor=BLUE, lw=1.1, alpha=0.85, zorder=2))
    ax.add_patch(Ellipse((cx, cy), 0.20, 0.34, angle=52, facecolor="none",
                         edgecolor=BLUE, lw=0.7, ls=(0, (3, 2)), alpha=0.7, zorder=2))
    arrow(ax, (cx, cy), (cx + 0.115, cy + 0.085), color=ACCENT, lw=1.0, ms=7)
    label(ax, cx + 0.126, cy + 0.100, r"$s_1$", fs=8.6, color=ACCENT, ha="left")
    arrow(ax, (cx, cy), (cx - 0.075, cy + 0.115), color=ACCENT, lw=1.0, ms=7)
    label(ax, cx - 0.108, cy + 0.150, r"$s_2$", fs=8.6, color=ACCENT, ha="right")
    arrow(ax, (cx, cy), (cx - 0.010, cy - 0.135), color=ACCENT, lw=1.0, ms=7)
    label(ax, cx - 0.050, cy - 0.178, r"$s_3$", fs=8.6, color=ACCENT, ha="right")
    ax.scatter([cx], [cy], s=12, color=INK, zorder=4)
    label(ax, cx, 0.24, "位置 旋转 缩放", fs=8.4, color=MUTED)

    arrow(ax, (0.29, 0.55), (0.44, 0.55), color=MUTED, lw=1.3, ms=10)
    label(ax, 0.365, 0.610, "投影", fs=8.6, color=MUTED)

    ax.add_patch(Rectangle((0.46, 0.22), 0.30, 0.56, facecolor="white", edgecolor="#9CA3AF", lw=0.8))
    ax.add_patch(Ellipse((0.61, 0.50), 0.13, 0.22, angle=-14, facecolor=BLUE, alpha=0.25,
                         edgecolor=BLUE, lw=1.0, zorder=3))
    label(ax, 0.61, 0.145, "投影后是二维协方差", fs=8.4, color=MUTED)

    box(ax, 0.80, 0.20, 0.185, 0.60, "", fc=PAPER, ec="#E7DCC8", lw=0.9)
    rows = [("位置", "3"), ("旋转", "4"), ("缩放", "3"), ("不透明度", "1"), ("球谐系数", "48")]
    for i, (k, v) in enumerate(rows):
        yy = 0.72 - i * 0.085
        label(ax, 0.815, yy, k, fs=8.2, color=INK, ha="left")
        label(ax, 0.965, yy, v, fs=8.2, color=ACCENT, ha="right")
    ax.plot([0.812, 0.972], [0.335, 0.335], color="#D8CBB4", lw=0.7)
    label(ax, 0.815, 0.285, "合计", fs=8.2, color=INK, ha="left", weight="bold")
    label(ax, 0.965, 0.285, "59", fs=8.2, color=ACCENT, ha="right", weight="bold")
    label(ax, 0.55, 0.880, "一个高斯从三维到屏幕", fs=9.6, color=INK, weight="bold")
    save(fig, "02", "fig02-01")


fig01()
fig02()
fig03()


def fig04():
    """三维协方差到二维协方差的一次投影，以及两处近似失效。"""
    fig, ax = canvas(7.2, 3.5)

    # 三段：世界坐标椭球 -> 相机坐标椭球 -> 屏幕椭圆
    ax.add_patch(Ellipse((0.105, 0.60), 0.115, 0.215, angle=-24, facecolor=SOFT[1],
                         edgecolor=BLUE, lw=1.0, zorder=3))
    ax.add_patch(Ellipse((0.105, 0.60), 0.115, 0.215, angle=54, facecolor="none",
                         edgecolor=BLUE, lw=0.7, ls=(0, (3, 2)), alpha=0.6, zorder=3))
    ax.scatter([0.105], [0.60], s=10, color=INK, zorder=4)
    label(ax, 0.105, 0.455, "世界坐标", fs=8.0, color=MUTED)
    label(ax, 0.105, 0.395, r"$\Sigma$  3 乘 3", fs=8.6, color=BLUE)

    arrow(ax, (0.180, 0.60), (0.255, 0.60), color=MUTED, lw=1.2, ms=9)
    label(ax, 0.2175, 0.655, "旋转 W", fs=8.0, color=MUTED)
    label(ax, 0.2175, 0.545, r"$\mathbf{W}\Sigma\mathbf{W}^{\top}$", fs=8.2, color=MUTED)

    ax.add_patch(Rectangle((0.270, 0.400), 0.130, 0.330, facecolor="white",
                           edgecolor="#9CA3AF", lw=0.8, zorder=2))
    for k in range(1, 4):
        ax.plot([0.270 + 0.130 * k / 4] * 2, [0.400, 0.730], color=GRID, lw=0.6, zorder=1)
    ax.add_patch(Ellipse((0.335, 0.565), 0.075, 0.150, angle=-16, facecolor=SOFT[1],
                         edgecolor=BLUE, lw=0.9, alpha=0.8, zorder=3))
    label(ax, 0.335, 0.355, "相机坐标", fs=8.0, color=MUTED)

    arrow(ax, (0.415, 0.590), (0.490, 0.590), color=MUTED, lw=1.2, ms=9)
    label(ax, 0.4525, 0.645, "雅可比 J", fs=8.0, color=MUTED)
    label(ax, 0.4525, 0.535, "一阶近似", fs=8.0, color=MUTED)

    ax.add_patch(Rectangle((0.505, 0.400), 0.150, 0.330, facecolor="white",
                           edgecolor="#9CA3AF", lw=0.8, zorder=2))
    ax.add_patch(Ellipse((0.580, 0.565), 0.085, 0.115, angle=-12, facecolor=BLUE,
                         alpha=0.22, edgecolor=BLUE, lw=1.0, zorder=3))
    label(ax, 0.580, 0.355, "屏幕上的二维椭圆", fs=8.0, color=MUTED)
    label(ax, 0.700, 0.640, r"$\Sigma'=\mathbf{J}\mathbf{W}\Sigma\mathbf{W}^{\top}\mathbf{J}^{\top}$",
          fs=8.6, color=ACCENT, ha="left")
    label(ax, 0.700, 0.575, "只保留二维", fs=8.0, color=MUTED, ha="left")
    label(ax, 0.700, 0.520, "双轴下限 0.3 像素", fs=8.0, color=MUTED, ha="left")

    # 两处近似失效
    ax.plot([0.030, 0.970], [0.300, 0.300], color=GRID, lw=0.9)
    label(ax, 0.030, 0.268, "三处最容易失效的地方", fs=8.4, color=MUTED, ha="left")

    # 近距
    label(ax, 0.115, 0.205, "近距", fs=8.2, color=PINK, weight="bold")
    ax.add_patch(Ellipse((0.115, 0.128), 0.075, 0.092, angle=0, facecolor=SOFT[5],
                         edgecolor=PINK, lw=0.9, zorder=3))
    ax.plot([0.036, 0.072], [0.128, 0.128], color=MUTED, lw=0.8)
    label(ax, 0.045, 0.038, "视场角大 一阶不准", fs=7.8, color=MUTED, ha="left")

    # 边界
    label(ax, 0.430, 0.205, "边界", fs=8.2, color=PINK, weight="bold")
    ax.add_patch(Rectangle((0.360, 0.062), 0.130, 0.112, facecolor="white",
                           edgecolor="#9CA3AF", lw=0.8, zorder=2))
    ax.add_patch(Ellipse((0.492, 0.116), 0.120, 0.070, angle=-10, facecolor=SOFT[5],
                         edgecolor=PINK, lw=0.9, zorder=3))
    label(ax, 0.360, 0.031, "该裁剪 不该压扁", fs=7.8, color=MUTED, ha="left")

    # 亚像素
    label(ax, 0.700, 0.205, "亚像素", fs=8.2, color=PINK, weight="bold")
    for x in (0.700, 0.742, 0.784, 0.826, 0.868):
        ax.scatter([x], [0.116], s=26, color=PINK, alpha=0.55, zorder=3)
    label(ax, 0.700, 0.031, "不设下限就在屏幕上闪", fs=7.8, color=MUTED, ha="left")
    save(fig, "02", "fig02-03")


def fig05():
    """五种表示之间的常用转换路径。"""
    fig, ax = canvas(7.2, 3.9)
    nodes = {
        "点云": (0.045, 0.400, BLUE),
        "网格": (0.420, 0.400, GREEN),
        "隐式场": (0.775, 0.660, TEAL),
        "体素": (0.420, 0.760, GOLD),
        "高斯": (0.775, 0.140, ACCENT),
    }
    W, H = 0.150, 0.130
    for name, (x, y, c) in nodes.items():
        box(ax, x, y, W, H, name, fc="white", ec=c, fs=9.2, lw=1.1)

    arrow(ax, (0.197, 0.465), (0.418, 0.465), color=SLATE, lw=1.3, ms=9)
    label(ax, 0.308, 0.520, "泊松 移动最小二乘", fs=7.8, color=MUTED)
    label(ax, 0.308, 0.418, "丢孔洞与薄壳", fs=7.5, color=PINK)

    curve_arrow(ax, [(0.130, 0.532), (0.130, 0.760), (0.418, 0.825)], color=SLATE, lw=1.1, ms=9)
    label(ax, 0.152, 0.640, "体素化", fs=7.8, color=MUTED, ha="left", rot=90)

    arrow(ax, (0.575, 0.510), (0.775, 0.700), color=TEAL, lw=1.2, ms=9, style="<|-|>")
    label(ax, 0.660, 0.468, "marching cubes", fs=7.6, color=MUTED, ha="left")
    label(ax, 0.660, 0.424, "与 SDF 烘焙", fs=7.6, color=MUTED, ha="left")

    arrow(ax, (0.495, 0.532), (0.495, 0.758), color=GOLD, lw=1.2, ms=9, style="<|-|>")
    label(ax, 0.512, 0.640, "体素化", fs=7.6, color=MUTED, ha="left")
    label(ax, 0.512, 0.596, "与等值面", fs=7.6, color=MUTED, ha="left")

    arrow(ax, (0.775, 0.185), (0.575, 0.420), color=ACCENT, lw=1.3, ms=9)
    label(ax, 0.560, 0.238, "累加深度再提等值面", fs=7.6, color=MUTED, ha="left")

    label(ax, 0.045, 0.955, "箭头越粗表示这条路径用得越多", fs=8.2, color=FAINT, ha="left")
    label(ax, 0.045, 0.048, "双向的两条路丢的东西不一样　转一圈精度掉一次", fs=8.2, color=FAINT, ha="left")
    save(fig, "02", "fig02-04")


fig04()
fig05()
