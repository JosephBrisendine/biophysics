"""Schematic figures. The shapes and the tree are computed; the rest is drawn."""
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

from style import BLUE, CREAM, HAIR, INK, MUTE, OCHRE, PAPER, RED, SPRUCE, WASH, dot, note, panels, plt, save
from tree import grow, layout


def doublet(s):
    """Two overlapping equal spheres whose joint area and volume are both s times those of the unit sphere.
    Returns the radius and the cosine c of the cut: s = 4(1+c)^3/(2+3c-c^3)^2, R^2 = s/(1+c)."""
    lo, hi = 0., 1.
    for _ in range(60):
        c = (lo + hi)/2
        if 4*(1 + c)**3/(2 + 3*c - c**3)**2 < s:
            lo = c
        else:
            hi = c
    R = np.sqrt(s/(1 + c))
    assert abs(R**3*(2 + 3*c - c**3)/2 - s) < 1e-9
    return R, c


def outline(s, n=120):
    R, c = doublet(s)
    t = np.linspace(-(np.pi - np.arccos(c)), np.pi - np.arccos(c), n)
    x, y = R*c + R*np.cos(t), R*np.sin(t)
    return np.r_[x, -x], np.r_[y, y[::-1]]


def why_cells_divide():
    fig, (a, b) = panels(2, 1.9, gridspec_kw={"width_ratios": [2.2, 1]})
    x0 = 0
    for s in (1, 1.25, 1.5, 1.75, 2):
        x, y = outline(s)
        a.fill(x + x0 + x.max(), y, facecolor=WASH, edgecolor=BLUE, lw=1.3, joinstyle="round")
        a.text(x0 + x.max(), -1.62, f"{s:g}", ha="center", fontsize=8)
        x0 += 2*x.max() + .55
    a.text(-.35, -1.62, "$s$ =", ha="right", fontsize=8)
    a.set(xlim=(-1.6, x0 - .4), ylim=(-2, 1.3), aspect="equal")
    a.axis("off")
    s = np.linspace(1, 2, 100)
    b.fill_between(s, s**(2/3), s, color=RED, alpha=.14, lw=0)
    b.plot(s, s, color=BLUE)
    b.plot(s, s**(2/3), color=INK)
    b.text(1.6, 1.72, "area made", ha="right", fontsize=7.5)
    b.text(1.47, 1.15, "needed by a sphere", ha="left", fontsize=7.5)
    b.set(xlabel="growth since birth, $s$", ylabel="area", xlim=(1, 2), ylim=(1, 2), xticks=[1, 1.5, 2], yticks=[1, 1.5, 2])
    save(fig, "why-cells-divide", pad=.5)


def two_readings():
    fig, ax = panels(1, 2.2, 4.9)
    T = 5.4
    cells = grow(np.random.default_rng(3), T, birth=1., death=.62)
    y = layout(cells)
    alive = {i for i, c in enumerate(cells) if c["end"] >= T}
    anc = set()
    for i in alive:
        while i is not None and i not in anc:
            anc.add(i)
            i = cells[i]["parent"]
    for i, c in enumerate(cells):
        col, z, w = (RED, 3, 1.1) if i in anc else ("#A9B0AA", 2, .8)
        ax.plot([c["start"], min(c["end"], T)], [y[i]]*2, color=col, lw=w, zorder=z, solid_capstyle="round")
        if c["parent"] is not None:
            ax.plot([c["start"]]*2, [y[c["parent"]], y[i]], color=col, lw=w, zorder=z, solid_capstyle="round")
        if c["end"] < T and not c["kids"]:
            ax.plot(c["end"], y[i], "o", color="#A9B0AA", ms=2.2, mew=0)
    ax.set(xlim=(-.02, T), yticks=[], xticks=[0, T])
    ax.set_xticklabels(["0", "$T$"])
    ax.set_xlabel("time", labelpad=-6)
    ax.spines["left"].set_visible(False)
    save(fig, "two-readings")
    print("alive", len(alive), "cells", len(cells))


def staircase():
    fig, (a, b) = panels(2, 2.1, gridspec_kw={"width_ratios": [1, 2.1]})
    names = ["empty", "holds $S$", "holds $P$"]
    P = [np.array([np.sin(t), np.cos(t)]) for t in (0, 2*np.pi/3, 4*np.pi/3)]
    for i in range(3):
        for sg, col, r in ((1, BLUE, .18), (-1, HAIR, .18)):
            p, q = (P[i], P[(i + 1) % 3]) if sg > 0 else (P[(i + 1) % 3], P[i])
            a.add_patch(FancyArrowPatch(p*1.0, q*1.0, connectionstyle=f"arc3,rad={-.33 if sg > 0 else .12}", arrowstyle="-|>", mutation_scale=8,
                                        color=col, lw=1.2 if sg > 0 else 1, shrinkA=9, shrinkB=9))
        a.add_patch(Circle(P[i], .13, fc=SPRUCE, ec="none", zorder=5))
        a.text(*(P[i]*(1.32 if i == 0 else 1.34) + (0, 0 if i == 0 else -.1)), names[i], ha="center", va="center", fontsize=8)
    a.set(xlim=(-1.7, 1.7), ylim=(-1.35, 1.6), aspect="equal")
    a.axis("off")
    A, G, bar = 3., np.array([0, -1.6, -.5]), 1.5
    xs, gs = [], []
    for n in range(3):
        for i in range(3):
            xs.append(3*n + i)
            gs.append(G[i] - n*A)
    xs.append(9)
    gs.append(-3*A)
    xx, yy = [], []
    for k in range(9):
        t = np.linspace(0, 1, 40)
        top = max(gs[k], gs[k + 1]) + bar
        w = .5 - .5*np.cos(np.pi*t)
        base = gs[k] + (gs[k + 1] - gs[k])*w
        xx.append(xs[k] + t)
        yy.append(base + (top - (gs[k] + gs[k + 1])/2)*np.sin(np.pi*t)**2)
    b.plot(np.concatenate(xx), np.concatenate(yy), color=BLUE)
    for n in range(4):
        dot(b, 3*n, -n*A, SPRUCE, 6.5)
        b.text(3*n, -n*A - 1.05, f"$n$ = {n}", ha="center", va="top", fontsize=8)
    for n in range(3):
        b.plot([3*n + 1, 3*n + 2], [G[1] - n*A, G[2] - n*A], "o", color=PAPER, mec=SPRUCE, mew=1.1, ms=4.5, zorder=6)
    b.plot([3, 6.62], [-3, -3], color=MUTE, lw=.7, ls=(0, (3, 3)))
    b.annotate("", (6.45, -6), (6.45, -3), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=1, shrinkA=0, shrinkB=0, mutation_scale=7))
    b.text(6.65, -4.1, "$A$", fontsize=9, va="center")
    b.set(xlim=(-.5, 9.5), ylim=(-11.2, 2.2), xticks=[], yticks=[], ylabel="free energy, $G(i,n)$")
    b.set_xlabel("steps taken")
    save(fig, "staircase", pad=.8)


def two_descriptions():
    fig, ax = panels(1, 1.75, 4.9)
    for x, head, body in ((0, "The cell", "contents $z$, growth rate $\\lambda$\nits list of parts is given"),
                          (6.6, "The sequences", "numbers $n(\\xi)$, their rent\nthe cell around them is given")):
        ax.add_patch(FancyBboxPatch((x, 0), 3.4, 1.7, boxstyle="round,pad=.05,rounding_size=.18", fc=SPRUCE, ec="none"))
        ax.text(x + 1.7, 1.27, head, color=CREAM, ha="center", va="center", fontsize=9.5)
        ax.text(x + 1.7, .58, body, color=CREAM, ha="center", va="center", fontsize=7.8, linespacing=1.35)
    kw = dict(arrowstyle="-|>", mutation_scale=10, color=RED, lw=1.4, shrinkA=0, shrinkB=0)
    ax.add_patch(FancyArrowPatch((3.55, 1.45), (6.45, 1.45), connectionstyle="arc3,rad=-.25", **kw))
    ax.add_patch(FancyArrowPatch((6.45, .25), (3.55, .25), connectionstyle="arc3,rad=-.25", **kw))
    ax.text(5, 2.08, "sets the rates of copying, $\\beta(\\xi,z)$", ha="center", fontsize=8)
    ax.text(5, -.42, "make up the contents", ha="center", fontsize=8)
    ax.set(xlim=(-.1, 10.1), ylim=(-.65, 2.35), aspect="equal")
    ax.axis("off")
    save(fig, "two-descriptions")


ALL = [why_cells_divide, two_readings, staircase, two_descriptions]
if __name__ == "__main__":
    for f in ALL:
        f()
