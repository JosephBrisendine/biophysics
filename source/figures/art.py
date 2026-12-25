"""The cover, the part pages and the picture at the head of each chapter. Every one is computed from
something in its chapter; the captions are in tex/back.tex."""
import os
import sys

import numpy as np
from matplotlib.collections import LineCollection, PatchCollection
from matplotlib.patches import Circle, Rectangle

from schematics import outline
from style import CREAM, DEEP, SPRUCE, plt, save
from tree import grow, layout

W, H = 7.25, 3.05                                     # a chapter band, with bleed, inches
VERM, GOLD, PALE, LEAF = "#E8593C", "#E0A93B", "#9DB8A6", "#4F7F69"


def band(xlim, ylim, name, w=W, h=H, bg=SPRUCE):
    fig = plt.figure(figsize=(w, h), facecolor=bg)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=xlim, ylim=ylim)
    ax.axis("off")
    return fig, ax


def done(fig, name):
    fig.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pdf", name + ".pdf"), facecolor=fig.get_facecolor())
    plt.close(fig)


def growing_state():
    """One cell, then two, then four: outlines of area and volume s, for s from 1 to 2."""
    fig, ax = band((0, 7.25), (0, 3.05), "")
    for k, (cx, r) in enumerate(((1.45, .6), (3.95, .44), (6.05, .27))):
        n = 2**k
        for j in range(n):
            cy = 1.52 + (j - (n - 1)/2)*(2.75/n if n > 1 else 0)
            for s in np.linspace(1, 2, 15):
                x, y = outline(s)
                t = s - 1
                ax.plot(cx + r*x, cy + r*y, color=VERM if s == 2 else CREAM, lw=1.3 if s in (1, 2) else .45,
                        alpha=1 if s in (1, 2) else .25 + .5*t)
    done(fig, "art-01")


def methods():
    """Forty counts of a molecule made at a constant rate and lost in proportion, and their mean."""
    rng = np.random.default_rng(5)
    fig, ax = band((0, 10), (0, 64), "")
    for _ in range(40):
        t, n, T, Y = 0., 0, [0.], [0]
        while t < 10:
            a, b = 34., .85*n
            t += rng.exponential(1/(a + b))
            n += 1 if rng.random() < a/(a + b) else -1
            T.append(t)
            Y.append(n)
        ax.step(T, Y, where="post", color=PALE, lw=.4, alpha=.6)
    t = np.linspace(0, 10, 300)
    ax.plot(t, 40*(1 - np.exp(-.85*t)), color=VERM, lw=2.2)
    done(fig, "art-02")


def time_translation():
    """The symmetry of the growth rate: Lambda(chi) for a cell of one route, for thirty drives."""
    def top(chi, A):
        r, k = 2., 3.
        L = np.array([[-2*r*np.exp(-A/2), 2*r*np.exp(-chi*A/2) + k*np.exp(-A/2 + chi*A/2)],
                      [k*np.exp(-chi*A/2) + 2*r*np.exp(-A/2 + chi*A/2), -r]])
        L[0, 0] -= k
        L[1, 1] -= k*np.exp(-A/2)
        return np.linalg.eigvals(L).real.max()
    fig, ax = band((-1.05, 2.05), (-3.4, 5.4), "")
    X = np.linspace(-1.05, 2.05, 201)
    for i, A in enumerate(np.linspace(.4, 9, 34)):
        y = np.array([top(x, A) for x in X])
        ax.plot(X, y, color=VERM if i == 20 else CREAM, lw=1.8 if i == 20 else .55, alpha=1 if i == 20 else .25 + .6*i/34, zorder=5 if i == 20 else 2)
    ax.axvline(.5, color=GOLD, lw=.8, ls=(0, (5, 4)))
    done(fig, "art-03")


def flows():
    """Lines of flow from sources to sinks."""
    fig, ax = band((0, 7.25), (0, 3.05), "")
    x, y = np.meshgrid(np.linspace(0, 7.25, 320), np.linspace(0, 3.05, 140))
    pts = [(1.2, 1.9, 1), (2.9, .75, 1), (5.1, 2.15, -1.15), (6.2, .8, -.85)]
    u = sum(q*(x - a)/((x - a)**2 + (y - b)**2) for a, b, q in pts)
    v = sum(q*(y - b)/((x - a)**2 + (y - b)**2) for a, b, q in pts)
    ax.streamplot(x, y, u, v, density=2.6, color=np.log(np.hypot(u, v)), cmap=plt.matplotlib.colors.LinearSegmentedColormap.from_list("f", [LEAF, PALE, CREAM]),
                  linewidth=.7, arrowsize=.5, broken_streamlines=True)
    ax.set(xlim=(0, 7.25), ylim=(0, 3.05))
    for a, b, q in pts:
        ax.add_patch(Circle((a, b), .085, fc=VERM if q > 0 else SPRUCE, ec=VERM, lw=1.6, zorder=6))
    done(fig, "art-04")


def control():
    """States of a small cell and the flux of ancestry through every event between them."""
    rng = np.random.default_rng(12)
    N = 26
    L = rng.gamma(.25, 1, (N, N))
    np.fill_diagonal(L, 0)
    L += np.diag(rng.normal(0, .4, N) - L.sum(0))
    w, R = np.linalg.eig(L)
    i = w.real.argmax()
    n = np.abs(R[:, i].real)
    w2, Q = np.linalg.eig(L.T)
    v = np.abs(Q[:, w2.real.argmax()].real)
    v /= v @ n
    J = v[:, None]*L*n[None]
    np.fill_diagonal(J, 0)
    J /= J.max()
    fig, ax = band((0, 7.25), (0, 3.05), "")
    x = np.linspace(.35, 6.9, N)
    base = 1.28
    big = np.unravel_index(np.argsort(J, None)[-4:], J.shape)
    red = set(zip(*big))
    for a in range(N):
        for b in range(N):
            if a != b and J[b, a] > .004:
                r, c = abs(x[b] - x[a])/2, (x[a] + x[b])/2
                t = np.linspace(0, np.pi, 80)
                sg = 1 if b > a else -1
                ax.plot(c + r*np.cos(t), base + sg*min(1, (1.55 if sg > 0 else 1.1)/r)*r*np.sin(t)*.98, color=VERM if (b, a) in red else CREAM,
                        lw=.25 + 2.6*J[b, a]**.7, alpha=1 if (b, a) in red else .2 + .6*J[b, a]**.5, zorder=3 if (b, a) in red else 2)
    ax.scatter(x, 0*x + base, s=10 + 900*v*n, color=GOLD, zorder=6, lw=0)
    done(fig, "art-05")


def membrane():
    """Shapes of a flexible sheet at equilibrium: each mode with a mean square amplitude as q to the power -4."""
    rng = np.random.default_rng(8)
    fig, ax = band((0, 1), (-1.5, 1.5), "")
    x = np.linspace(0, 1, 700)
    for j in range(46):
        h = sum(rng.normal()*np.sin(np.pi*k*x + rng.uniform(0, 2*np.pi))/k**2 for k in range(1, 40))
        for sg in (1, -1):
            ax.plot(x, .62*h + sg*.05, color=VERM if j == 45 else CREAM, lw=1.8 if j == 45 else .5, alpha=1 if j == 45 else .45, zorder=3 if j == 45 else 2)
    done(fig, "art-06")


def heredity():
    """A list of 116 letters copied downwards for 48 generations, with a mistake now and then."""
    rng = np.random.default_rng(2)
    n, g = 116, 48
    fig, ax = band((0, n), (g, 0), "")
    s = rng.integers(0, 4, n)
    s0 = s.copy()
    im = np.zeros((g, n, 3))
    col = [np.array(plt.matplotlib.colors.to_rgb(c)) for c in ("#173F31", "#1D4C3B", "#265A47", "#316853")]
    vc = np.array(plt.matplotlib.colors.to_rgb(VERM))
    age = np.full(n, -1)
    for i in range(g):
        m = rng.random(n) < .009
        s = np.where(m, (s + rng.integers(1, 4, n)) % 4, s)
        age = np.where(m, 0, np.where(age >= 0, age + 1, age))
        for j in range(n):
            im[i, j] = col[s[j]] if s[j] == s0[j] else (vc if age[j] == 0 else np.array(plt.matplotlib.colors.to_rgb(CREAM))*(.55 + .05*s[j]) + .45*col[s[j]])
    for i in range(g):
        ax.add_collection(PatchCollection([Rectangle((j + .08, i + .08), .84, .84) for j in range(n)], facecolors=im[i], lw=0))
    done(fig, "art-07")


def rent():
    """Lines that nothing selects, and lines held in a well."""
    rng = np.random.default_rng(9)
    fig, ax = band((0, 1), (-9, 9), "")
    t = np.linspace(0, 1, 500)
    dt = t[1]
    for j in range(70):
        ax.plot(t, np.r_[0, np.cumsum(rng.normal(0, np.sqrt(60*dt), 499))], color=PALE, lw=.35, alpha=.42)
    for j in range(16):
        x = [0.]
        for _ in range(499):
            x.append(x[-1] - 90*x[-1]*dt + rng.normal(0, np.sqrt(60*dt)))
        ax.plot(t, x, color=VERM if j else GOLD, lw=.55 if j else 1.1, alpha=.8 if j else 1, zorder=5 + (not j))
    done(fig, "art-08")


def cycle():
    """The free energy of a machine and its bath over many turns, for drives from zero upwards."""
    fig, ax = band((0, 9), (-13.2, 9.5), "")
    x = np.linspace(0, 9, 1400)
    shape = lambda x: 1.15*np.sin(2*np.pi*x) + .55*np.sin(4*np.pi*x + .7) + .25*np.sin(6*np.pi*x)
    for i, A in enumerate(np.linspace(0, 2.2, 30)):
        y = 6.2 - .10*i + shape(x) - A*x
        ax.fill_between(x, y, -14, color=SPRUCE, lw=0, zorder=2*i)
        ax.plot(x, y, color=VERM if i == 29 else CREAM, lw=1.7 if i == 29 else .55, alpha=1 if i == 29 else .3 + .5*i/29, zorder=2*i + 1)
    done(fig, "art-09")


def machines():
    """The free energy of a motor in the plane of its two progresses, along the fuel and along the track, and one run over it."""
    fig, ax = band((0, 7.25), (0, 3.05), "")
    x, y = np.meshgrid(np.linspace(-.1, 7.35, 520), np.linspace(-.1, 3.15, 230))
    U = lambda x, y: -2.4*np.cos(2*np.pi*(x - 1.6*y)/1.25) - .75*np.cos(2*np.pi*(x + .4*y)/1.0) - .55*x + .35*y
    ax.contour(x, y, U(x, y), levels=np.linspace(-7, 4, 42), colors=[CREAM], linewidths=.45, alpha=.55, linestyles="solid")
    rng = np.random.default_rng(14)
    p = np.array([.5, .28])
    P = [p]
    h, dt = 1e-4, 2.2e-4
    for _ in range(60000):
        g = np.array([(U(p[0] + h, p[1]) - U(p[0] - h, p[1])), (U(p[0], p[1] + h) - U(p[0], p[1] - h))])/2/h
        p = p - g*dt + rng.normal(0, np.sqrt(2*.8*dt), 2)
        P.append(p)
        if p[1] > 3.1 or p[0] > 7.3:
            break
    P = np.array(P)[::12]
    ax.plot(P[:, 0], P[:, 1], color=VERM, lw=.8)
    print("run ends at", P[-1])
    done(fig, "art-10")


def sequences():
    """All 16,384 sequences of seven letters, each cell as bright as the sequence is common when the four letters aren't."""
    q = np.array([[.46, .24], [.19, .11]])
    M = np.ones((1, 1))
    for _ in range(7):
        M = np.kron(M, q)
    L = np.log(M)
    L = (L - L.min())/(L.max() - L.min())
    cm = plt.matplotlib.colors.LinearSegmentedColormap.from_list("s", [(0, SPRUCE), (.35, "#1F5A45"), (.62, PALE), (.82, CREAM), (1, VERM)])
    fig, ax = band((0, 128*7.25/3.05), (128, 0), "")
    for k in range(3):
        ax.imshow(L if k % 2 == 0 else L[:, ::-1], cmap=cm, extent=(128*k, 128*(k + 1), 128, 0), interpolation="nearest", aspect="auto")
    ax.set(xlim=(0, 128*7.25/3.05), ylim=(128, 0))
    done(fig, "art-11")


def mutations():
    """A cloud of sequences climbing a landscape and stopping where function is just good enough."""
    x = np.linspace(-4, 4.6, 260)
    dx, dt = x[1] - x[0], .0004
    n = np.exp(-(x + 2.3)**2/2/.35**2)
    n /= n.sum()*dx
    g = 7/(1 + np.exp(-5*(x - 1.3)))+.9*np.clip(x + 3, 0, 4.3)
    fig, ax = band((-3.7, 4.3), (-.35, 8.1), "")
    rows = 34
    Z = []
    for i in range(rows):
        Z.append(n.copy())
        for _ in range(int(.095/dt)):
            flux = -.55*np.diff(n)/dx - .55*(x[1:] + x[:-1])/2*(n[1:] + n[:-1])/2
            n = n + dt*(-np.diff(np.r_[0, flux, 0])/dx + n*(g - (g*n).sum()*dx))
    for i, z in enumerate(Z[::-1]):
        y0 = 6.7*(1 - i/(rows - 1))
        ax.fill_between(x, y0, y0 + 1.25*z, color=SPRUCE, lw=0, zorder=2*i)
        c = VERM if i == 0 else CREAM
        ax.plot(x, y0 + 1.25*z, color=c, lw=.75 if i else 1.5, alpha=.9, zorder=2*i + 1)
    done(fig, "art-12")


def open_questions():
    """Twenty-four circles, one for each question. None is closed."""
    rng = np.random.default_rng(24)
    fig, ax = band((0, 7.25), (0, 3.05), "")
    for k in range(24):
        c = np.array([.78 + .815*(k % 8), 2.4 - .87*(k // 8)])
        a, gap = rng.uniform(0, 2*np.pi), rng.uniform(.35, 1.9)
        for r in np.linspace(.09, .3, 6):
            t = np.linspace(a + gap/2, a + 2*np.pi - gap/2, 120)
            ax.plot(c[0] + r*np.cos(t), c[1] + r*np.sin(t), color=CREAM if r < .299 else VERM, lw=.5 if r < .299 else 1.5, alpha=.65 if r < .299 else 1, solid_capstyle="round")
    done(fig, "art-13")


def radial(ax, cells, T, r0, r1, thin, thick, lost, kept, line, dots=1.):
    """The tree with time running outwards."""
    y = layout(cells)
    n = max(y.values()) + 1
    ang = lambda i: 2*np.pi*y[i]/n + np.pi/2
    rad = lambda t: r0 + (r1 - r0)*(min(t, T)/T)**.92
    alive = [i for i, c in enumerate(cells) if c["end"] >= T]
    anc = set()
    for i in alive:
        while i is not None and i not in anc:
            anc.add(i)
            i = cells[i]["parent"]
    pick = alive[int(len(alive)*.137)]
    one = set()
    while pick is not None:
        one.add(pick)
        pick = cells[pick]["parent"]
    G = {0: [], 1: [], 2: []}
    D = []
    for i, c in enumerate(cells):
        k = 2 if i in one else 1 if i in anc else 0
        a, s, e = ang(i), rad(c["start"]), rad(c["end"])
        G[k].append(np.array([[s*np.cos(a), s*np.sin(a)], [e*np.cos(a), e*np.sin(a)]]))
        if c["parent"] is not None:
            t = np.linspace(ang(c["parent"]), a, max(3, int(abs(ang(c["parent"]) - a)*60)))
            G[k].append(np.c_[s*np.cos(t), s*np.sin(t)])
        if not c["kids"] and c["end"] < T:
            D.append((e*np.cos(a), e*np.sin(a)))
    for k, col, w, al in ((0, lost, thin, .75), (1, kept, thick, .95), (2, line, 3.2*thick, 1)):
        ax.add_collection(LineCollection(G[k], colors=col, linewidths=w, alpha=al, zorder=k + 2, capstyle="round"))
    ax.scatter(*np.array(D).T, s=dots, color=lost, lw=0, zorder=2)
    tips = np.array([(r1*np.cos(ang(i)), r1*np.sin(ang(i))) for i in alive])
    ax.scatter(*tips.T, s=3.2*dots, color=GOLD, lw=0, zorder=7)
    print("tree: cells", len(cells), "alive", len(alive))


def cover():
    fig, ax = band((-3.625, 3.625), (-6.03, 4.22), "", 7.25, 10.25, SPRUCE)
    cells = grow(np.random.default_rng(25), 7.4, birth=1., death=.32, start=2)
    radial(ax, cells, 7.4, .0, 3.22, .35, .5, LEAF, CREAM, VERM)
    done(fig, "cover")


def part_one():
    """Growing by a factor s and returning: the outlines of one cell laid over a shift in scale."""
    fig, ax = band((-3.625, 3.625), (-5.6, 4.65), "", 7.25, 10.25, SPRUCE)
    for i, u in enumerate(np.linspace(0, 6, 91)):
        s, R = 2**(u % 1), .13*2**(u/3*2.35)
        x, y = outline(s)
        t = u*.42
        x, y = R*(x*np.cos(t) - y*np.sin(t)), R*(x*np.sin(t) + y*np.cos(t))
        whole = i % 15 == 0
        ax.plot(x, y - .0, color=VERM if whole else CREAM, lw=1.5 if whole else .45, alpha=1 if whole else .55)
    done(fig, "part-one")


def part_two():
    """A staircase of turns seen from above: each turn is like the last and one drive lower."""
    fig, ax = band((-3.625, 3.625), (-5.6, 4.65), "", 7.25, 10.25, SPRUCE)
    n, turns = 24, 9
    for k in range(n*turns, -1, -1):
        t = 2*np.pi*k/n
        r = 3.3*np.exp(-.262*t/(2*np.pi)*1.12)
        r2 = 3.3*np.exp(-.262*(t + 2*np.pi)/(2*np.pi)*1.12)
        s = np.linspace(t, t + 2*np.pi/n, 8)
        f = lambda q: 3.3*np.exp(-.262*q/(2*np.pi)*1.12)
        P = np.r_[np.c_[f(s)*np.cos(s), f(s)*np.sin(s)], np.c_[f(s + 2*np.pi)*np.cos(s), f(s + 2*np.pi)*np.sin(s)][::-1]]
        shade = plt.matplotlib.colors.LinearSegmentedColormap.from_list("t", [PALE, LEAF, SPRUCE, DEEP])(min(1, k/(n*turns)*1.15))
        ax.fill(*P.T, color=shade, lw=0, alpha=.95 if k % 2 else .8)
        ax.plot([r*np.cos(t), r2*np.cos(t)], [r*np.sin(t), r2*np.sin(t)], color=VERM if k % n == 6 else CREAM, lw=2 if k % n == 6 else .8, alpha=1 if k % n == 6 else .8, solid_capstyle="round")
    t = np.linspace(0, 2*np.pi*(turns + 1), 5000)
    r = 3.3*np.exp(-.262*t/(2*np.pi)*1.12)
    ax.plot(r*np.cos(t), r*np.sin(t), color=GOLD, lw=1.3)
    done(fig, "part-two")


ALL = [growing_state, methods, time_translation, flows, control, membrane, heredity, rent, cycle, machines, sequences, mutations, open_questions,
       cover, part_one, part_two]
if __name__ == "__main__":
    want = sys.argv[1:]
    for f in ALL:
        if not want or f.__name__ in want:
            f()
