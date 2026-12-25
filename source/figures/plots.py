"""The computed figures of the book. Each function draws one, from the models in model/."""
import os
import sys

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal

from style import BLUE, HAIR, INK, MUTE, OCHRE, PAPER, RED, WASH, dot, note, panels, save

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "model"))


def least_cell():
    j = lambda x, p, k: p*k*x*(1 - x)/(p*(1 - x) + k*x)
    fig, (a, b) = panels(2)
    f, d, p, k = np.linspace(0, 1, 401), .12, 4., 1.
    best = p**.5/(p**.5 + k**.5)
    top = j(best, p, k) - d
    a.axhline(0, color=HAIR, lw=.7)
    a.plot(f, j(f, p, k) - d, color=BLUE)
    dot(a, [0, 1], [-d, -d], RED)
    dot(a, best, top, BLUE)
    note(a, "best list", (best, top), 0, 6, ha="center")
    note(a, "no machine", (0, -d), 8, -3)
    note(a, "no membrane", (1, -d), -8, -3, ha="right")
    a.set(xlabel="share of building given to machines, $f$", ylabel=r"growth rate, $\lambda$", xlim=(0, 1), ylim=(-.16, .4))
    T = np.linspace(0, 30, 400)
    for x0 in (.002, .02, .15, .4, .9, .99, .999):
        b.plot(T, solve_ivp(lambda t, x: j(x, p, k)*(best - x), (0, 30), [x0], t_eval=T, rtol=1e-8).y[0], color=BLUE, lw=1.1)
    for y, s in ((0, "no machine: stays dead"), (1, "no membrane: stays dead")):
        b.plot(T, 0*T + y, color=RED, lw=2, clip_on=False)
        b.text(30, y + .035, s, ha="right", fontsize=8)
    b.set(xlabel="time", ylabel="share of machines in the contents", xlim=(0, 30), ylim=(0, 1.12))
    save(fig, "least-cell")


def counted_cell():
    from small_cell import harmonic, leading
    fig, (a, b) = panels(2)
    J, d, f = harmonic(1, 1), .05, .5
    pts = [(r[1] @ r[2].sum(1), r[0]) for r in (leading(S, f, J, d, d) for S in (6, 8, 10, 14, 20, 30, 44, 60, 90))]
    m, lam = np.array(pts).T
    s = np.linspace(1.9, 65, 300)
    a.axhline(.2, color=MUTE, lw=1, ls=(0, (5, 3)))
    a.plot(s, .2 - .25/s, color=RED)
    dot(a, m, lam, BLUE, 5)
    a.text(64, .2045, "mean field", ha="right", fontsize=8, color=MUTE)
    a.text(12, .158, "first correction, (2.13)", fontsize=8)
    note(a, "exact", (m[0], lam[0]), 8, -4)
    a.set(xlabel="mean number of parts in a cell", ylabel=r"growth rate, $\lambda$", xlim=(0, 65), ylim=(0, .22))
    p, k, f = 4., 1., .5
    al = p*(1 - f)/(p*(1 - f) + k*f)
    _, n, st, v = leading(80, f, harmonic(p, k), .05, .05, left=True)
    q = st.sum(1) == 60
    M = st[q, 0]
    o = np.argsort(M)
    M, v = M[o], v[q][o]
    x = np.linspace(0, 60, 600)
    V = x**al*(60 - x)**(1 - al)
    b.plot(x, V/V[300], color=RED)
    dot(b, M[::4], v[::4]/v[30], BLUE, 4.5)
    b.plot([20, 23.5], [.52, .52], color=RED)
    dot(b, 21.75, .4, BLUE, 4.5)
    b.text(25, .5, "large-cell formula, (1.13)", fontsize=8)
    b.text(25, .38, "exact, counted cell", fontsize=8)
    b.set(xlabel="machines among 60 parts", ylabel="prospects, relative to 30 machines", xlim=(0, 60), ylim=(0, 1.3))
    save(fig, "counted-cell")


SHADES = ("#8DB9D9", "#3F87BC", "#0F4A78")            # one hue, light to dark, for an ordered series


def symmetric(ax, X, curves):
    for (y0, y), name, col in curves:
        assert abs(y - y[::-1]).max() < 1e-9 and np.diff(y, 2).min() > -1e-9
        ax.plot(X, y, color=col)
        dot(ax, [0, 1], [y0, y0], col, 5)
        note(ax, name, (X[-1], y[-1]), 5, -3)
    lo, hi = ax.get_ylim()
    ax.set_ylim(lo, hi)
    ax.vlines(.5, lo, hi, color=HAIR, lw=.8, ls=(0, (4, 3)), zorder=0)
    ax.set(xlabel=r"$\chi$", ylabel=r"$\Lambda(\chi)$", xticks=[0, .5, 1])
    ax.set_xticklabels(["0", "½", "1"])


def growth_symmetry():
    def top(chi, A, m0=2, k=3., r=2., s_div=.4):
        s = (A - s_div)/m0
        L = np.zeros((m0 + 1, m0 + 1))
        for i in range(m0):
            L[i+1, i] += k*np.exp(-chi*s)
            L[i, i+1] += k*np.exp(-s + chi*s)
            L[i, i] -= k
            L[i+1, i+1] -= k*np.exp(-s)
        f = 2*r*np.exp(-s_div)
        L[0, m0] += 2*r*np.exp(-chi*s_div)
        L[m0, 0] += f*np.exp(chi*s_div)
        L[m0, m0] -= r
        L[0, 0] -= f
        return np.linalg.eigvals(L).real.max()
    X = np.linspace(-.25, 1.25, 151)
    fig, ax = panels(1, 2.4, 3.6)
    symmetric(ax, X, [((top(0, A), np.array([top(q, A) for q in X])), f"{A} $kT$", c) for A, c in zip((2, 4, 6), SHADES)])
    ax.set_xlim(-.25, 1.42)
    save(fig, "growth-symmetry")


def heredity_symmetry():
    def top(chi, share, c=.05, n=2, k=3., x=.6, r=2.):
        L = np.zeros((n + 1, n + 1))
        f, g = 2*r, 2*c*share
        s = np.log(f/g)
        for i in range(n):
            L[i+1, i] += k*np.exp(-chi*x)
            L[i, i+1] += k*np.exp(-x + chi*x)
            L[i, i] -= k
            L[i+1, i+1] -= k*np.exp(-x)
        L[0, n] += f*np.exp(-chi*s)
        L[n, 0] += g*np.exp(chi*s)
        L[n, n] -= r
        L[0, 0] -= g
        return np.linalg.eigvals(L).real.max()
    X = np.linspace(-.12, 1.12, 201)
    fig, ax = panels(1, 2.4, 3.6)
    symmetric(ax, X, [((top(0, s), np.array([top(q, s) for q in X])), t, c)
                      for s, t, c in zip((1, .1, .001), ("every cell", "one in 10", "one in 1,000"), SHADES)])
    ax.set_xlim(-.14, 1.46)
    save(fig, "heredity-symmetry")


def source_and_sink():
    from source_and_sink import steady
    A = np.array([steady([x], "A")[:2] for x in np.linspace(.2, .52, 17)])
    B = np.array([steady([x, .3, .1], "B")[:2] for x in np.linspace(.06211, .27, 17)])
    fig, ax = panels(1, 2.4, 3.9)
    for d, col, name in ((B, RED, "source and sink"), (A, BLUE, "source only")):
        ax.plot(d[:, 0], d[:, 1], color=col)
        dot(ax, d[0, 0], d[0, 1], col)
        note(ax, name, d[-1], 6, -3)
    note(ax, "at rest, still driven", B[0], 8, -13, MUTE)
    note(ax, "at rest, equilibrium", A[0], 9, 7, MUTE)
    ax.set(xlim=(0, .32), ylim=(0, 1.6), xlabel=r"growth rate, $\lambda$", ylabel="dissipation per volume")
    save(fig, "source-and-sink")


def large_change():
    from cell_control import K0, ancestry, lower, solve
    lam, J, T, n, v = ancestry(K0)
    c = J - K0*T
    X = np.geomspace(.3, 3, 81)
    true, low = [], []
    for x in X:
        k = K0.copy()
        k[4] *= x
        true.append(solve(k, (lam, n, v))[0])
        low.append(lower(K0, k, J, T))
    assert (np.array(low) <= np.array(true) + 1e-12).all()
    fig, ax = panels(1, 2.4, 4.0)
    for y, col, st, name, dy in ((lam + c[4]*np.log(X), RED, (0, (5, 3)), "control coefficient", 2),
                                 (true, INK, "-", "true growth rate", -6), (low, BLUE, "-", "least growth rate, (5.12)", -4)):
        ax.plot(X, y, color=col, ls=st)
        note(ax, name, (X[-1], y[-1]), 5, dy)
    dot(ax, 1, lam, INK)
    ax.set_xscale("log")
    ax.set_xticks([.3, .5, 1, 2, 3])
    ax.set_xticklabels(["0.3", "0.5", "1", "2", "3"])
    ax.minorticks_off()
    ax.set(xlim=(.28, 8.4), ylim=(-.17, .36), ylabel=r"growth rate, $\lambda$")
    ax.set_xlabel("rate of dividing, relative to the original cell", x=.36)
    save(fig, "large-change")


def membrane_means():
    from membrane import generalised_mean, growing_osmotic
    fig, (a, b) = panels(2, 2.35)
    G = np.geomspace(.01, 100, 81)
    for q, col, name in ((0, INK, "uncharged"), (1, BLUE, "one charge\nper particle"), (3, RED, "three charges")):
        y = [growing_osmotic(q, g)[0] for g in G]
        a.plot(G, y, color=col)
        note(a, name, (G[-1], y[-1]), 4, -2, va="center", linespacing=.95, fontsize=7.5)
    a.set_xscale("log")
    a.set_xticks([.01, .1, 1, 10, 100])
    a.set_xticklabels(["0.01", "0.1", "1", "10", "100"])
    a.minorticks_off()
    a.set(xlim=(.01, 9000), ylim=(0, 1.05), ylabel="contents / total solute in the bath")
    a.set_xlabel(r"growth rate / leak rate, $\lambda/Ps$", x=.36)
    W = np.geomspace(.03, 100, 33)
    for g, col, name in ((lambda c: c*c, BLUE, "crosses\nin pairs"), (lambda c: c, INK, "simple leak"), (lambda c: c/(.2 + c), RED, "saturating\ncarrier")):
        y = [generalised_mean(g, w) for w in W]
        b.plot(W, y, color=col)
        note(b, name, (W[-1], y[-1]), 4, 0, va="center", linespacing=.95, fontsize=7.5)
    b.set_xscale("log")
    b.set_xticks([.1, 1, 10, 100])
    b.set_xticklabels(["0.1", "1", "10", "100"])
    b.minorticks_off()
    b.set(xlim=(.03, 3000), ylim=(.5, 1.3), ylabel="mean level inside / outside")
    b.set_xlabel("speed of the bath / speed of the inside", x=.42)
    save(fig, "membrane-means")


def rent_and_excess():
    M = 1024

    def two(w, u):                                    # the good kind, and all the others lumped
        b = u/(M - 1)
        A = np.array([[w - u, b], [u, -b]])
        e, v = np.linalg.eig(A)
        i = e.real.argmax()
        r = np.abs(v[:, i].real)
        r /= r.sum()
        e2, h = np.linalg.eig(A.T)
        h = np.abs(h[:, e2.real.argmax()].real)
        return e[i].real, r, r*h/(r @ h)

    def excess(T, w=1., u=.3, N=4000):
        q = np.array([1/M, 1 - 1/M])
        p, x, dt, b = q.copy(), 0, T/N, u/(M - 1)
        for i in range(N):
            wi = w*(i + .5)/N
            e, V = np.linalg.eig(np.array([[wi - u, b], [u, -b]]))
            p = (V @ (np.exp(e*dt)*np.linalg.solve(V, p))).real
            s = p.sum()
            x += e.real.max()*dt - np.log(s)
            p /= s
        lamf, r, _ = two(w, u)
        e, V = np.linalg.eig(np.array([[w - u, b], [u, -b]]))
        p = (V @ (np.exp((e - lamf)*60/.7)*np.linalg.solve(V, p))).real
        return x - np.log(p.sum()), np.log((r*r/q).sum())
    fig, (a, b) = panels(2)
    U = np.linspace(.002, 1.5, 600)
    S = [two(1, u) for u in U]
    gain = np.array([s[2][0] for s in S]) - 1/M
    R = gain + 1/M - np.array([s[0] for s in S])
    a.plot(U, gain, color=RED)
    a.plot(U, R, color=BLUE)
    a.text(.12, 1.03, "gain", fontsize=8)
    a.text(.40, .52, "rent", fontsize=8, ha="right")
    a.text(1.27, .17, "information lost", fontsize=8, color=MUTE, ha="center")
    a.set(xlabel="copying errors per unit time / advantage", ylabel="growth rate / advantage", ylim=(-.02, 1.15), xlim=(0, 1.5),
          xticks=[0, .5, 1, 1.5], yticks=[0, .5, 1])
    T = np.logspace(-1, 6, 40)
    X = [excess(t) for t in T]
    I = X[0][1]
    b.plot(T, [x[0] for x in X], color=BLUE)
    for y, n, dy in ((I, "sudden switch, $I_2$", 3), (I/2, "least possible, $I_2/2$", -10)):
        b.axhline(y, color=MUTE, lw=.8, ls=(0, (4, 3)))
        note(b, n, (.12, y), 0, dy, MUTE)
    b.set_xscale("log")
    b.set_xticks([1e-1, 1e1, 1e3, 1e5])
    b.minorticks_off()
    b.set(xlabel="time taken to bring selection on", ylabel="excess, nats of growth forgone", ylim=(0, 7.5), xlim=(.1, 1e6))
    save(fig, "rent-and-excess")


def sequence_limit():
    fig, ax = panels(1, 2.75, 4.3)
    e = np.logspace(-11, -.7, 300)
    a = -np.log(1 - e)
    ax.fill_between(e, np.log(2)/a, np.log(1000)/a, color=BLUE, alpha=.12, lw=0)
    ax.plot(e, np.log(2)/a, color=BLUE)
    ax.plot(e, np.log(1000)/a, color=BLUE, ls=(0, (5, 3)))
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set(xlim=(1e-11, .3), ylim=(3, 1e11), xlabel="chance of a wrong letter, per letter copied", ylabel="essential letters")
    ax.set_xticks([1e-10, 1e-8, 1e-6, 1e-4, 1e-2])
    ax.set_yticks([1e2, 1e4, 1e6, 1e8, 1e10])
    ax.minorticks_off()
    for t, x, y in (("2 copies a turn", 1.1e-9, 1.1e8), ("1,000 copies a turn", 3.5e-8, 1.6e9)):
        ax.text(x, y, t, rotation=-33, rotation_mode="anchor", ha="center", va="center", fontsize=8)
    ax.text(3e-4, 3e7, "takes more than 1,000 copies", fontsize=8, color=MUTE, ha="center")
    for x, y, n, d in ((.059, 45, "copying RNA", (-24, -10)), (4.4e-5, 15900, "measles virus", (-7, -10)), (2.2e-10, 4.6e6, "E. coli", (7, -3))):
        dot(ax, x, y, RED, 6.5)
        note(ax, n, (x, y), *d, ha="right" if d[0] < 0 else "left", style="italic" if n == "E. coli" else "normal")
    save(fig, "sequence-limit")


def clock_and_coin():
    from ring import generator
    rng = np.random.default_rng(4)

    def walk(kp, km, T):
        N, t, x, ts, xs = len(kp), 0., 0, [0.], [0]
        while t < T:
            u, d = kp[x % N], km[(x - 1) % N]
            t += rng.exponential(1/(u + d))
            x += 1 if rng.random() < u/(u + d) else -1
            ts.append(t)
            xs.append(x)
        return np.array(ts), np.array(xs)

    def turns(ts, xs, N):                             # each counted from the last completed one
        m, out = 0, [(0., 0)]
        for t, x in zip(ts, xs):
            if abs(x - m*N) == N:
                m += 1 if x > m*N else -1
                out.append((t, m))
        return np.array(out)
    shape, back = np.array([1., 2.5, .8]), np.array([1., .5, 2.])

    def ring(A):                                      # drive A, mean time per turn set to 1
        kp = shape.copy()
        km = back*np.exp(-(A - np.log(shape.prod()/back.prod()))/3)
        tau = np.poly(generator(kp, km))[-2]/(kp.prod() + km.prod())
        return kp*tau, km*tau
    fig, (a, b) = panels(2)
    for A, col in ((0, INK), (1, RED), (4, BLUE)):
        m = turns(*walk(*ring(A), 40), 3)
        m = m[m[:, 0] <= 40]
        m = np.r_[m, [[40, m[-1, 1]]]]
        a.step(m[:, 0], m[:, 1], where="post", color=col, lw=1.2)
        note(a, f"{A} $kT$", (40, m[-1, 1]), 4, -3)
    a.set(xlim=(0, 47), xticks=[0, 10, 20, 30, 40], xlabel="time, in mean times per turn", ylabel="net turns made")
    kp, km = ring(2.)
    M = turns(*walk(kp, km, 200000), 3)
    dt, dm = np.diff(M[:, 0]), np.diff(M[:, 1])
    B, out = np.zeros((5, 5)), np.zeros((2, 5))       # exact density, from the unrolled ring
    for i in range(5):
        s = (i - 2) % 3
        u, d = kp[s], km[(s - 1) % 3]
        B[i, i] = -u - d
        if i < 4:
            B[i + 1, i] = u
        else:
            out[0, i] = u
        if i > 0:
            B[i - 1, i] = d
        else:
            out[1, i] = d
    w, U = np.linalg.eig(B)
    c = np.linalg.solve(U, np.eye(5)[2])
    t = np.linspace(0, 4, 200)
    dens = np.array([out @ (U @ (np.exp(w*s)*c)).real for s in t])
    r = dens[5:, 0]/dens[5:, 1]
    assert abs(r - np.e**2).max() < 1e-6
    bins = np.linspace(0, 4, 21)
    for j, (sg, col, name, mk) in enumerate(((1, BLUE, "forward", "o"), (-1, RED, "backward", "s"))):
        h = np.histogram(dt[dm == sg], bins)[0]/len(dt)/np.diff(bins)
        b.semilogy(t[1:], dens[1:, j], color=col)
        b.semilogy((bins[1:] + bins[:-1])/2, h, mk, color=col, ms=4.2, mec=PAPER, mew=.7)
        note(b, name, (t[105], dens[105, j]), 7, 4)
    b.minorticks_off()
    b.set(xlabel="time taken, in mean times per turn", ylabel="probability density", xlim=(0, 4), ylim=(1e-3, 2))
    save(fig, "clock-and-coin")


def grip_and_stability():
    fig, (a, b) = panels(2, 2.5)
    u = np.linspace(-9, 9, 721)
    for ratio, col, name, xy in ((1, INK, "1 : 1", (0, .52)), (1e2, BLUE, "100 : 1", (0, .86)), (1e4, RED, "10,000 : 1", (3.0, .97))):
        s = np.sqrt(ratio)
        a.plot(u, (s + 1/s)/(s + 1/s + 2*np.cosh(u)), color=col)
        a.text(*xy, name, fontsize=8, ha="left" if xy[0] else "center")
    a.text(5.5, .70, "rate of work :\nrate of arrival,\nor the reverse", fontsize=7.5, color=MUTE)
    a.set(xlabel="grip, measured from the best, $kT$", ylabel="turnover / turnover with no loss to grip", ylim=(0, 1.16), xlim=(-9, 12))
    lam, kf, G = np.log(2)/3600, 1e3, np.linspace(0, 26, 521)
    b.axvspan(5/.593, 10/.593, color=WASH, lw=0)
    b.text(7.5/.593, 1.085, "most natural proteins", ha="center", fontsize=7.5, color=MUTE)
    for T, col, name in ((600, INK, "10 min"), (60, BLUE, "1 min"), (1, RED, "1 s")):
        d, ku = 1/T, kf*np.exp(-G)
        Q = kf + d + lam
        b.plot(G, kf/Q*lam/(lam + ku*(d + lam)/Q), color=col)
        g = np.log(d/lam)
        b.text(*{600: (.2, .94), 60: (4.3, .28), 1: (g + 1, .48)}[T], name, fontsize=8)
    g = np.log(kf/lam)
    b.plot([g, g], [0, 1.03], color=MUTE, lw=.8, ls=(0, (4, 3)))
    b.text(g + .5, .10, "opens less\nthan once in\na time $1/\\lambda$", fontsize=7.5, color=MUTE)
    b.set(xlabel=r"stability of the fold, $\Delta G/kT$", ylabel="amount held / most that growth allows", ylim=(0, 1.16), xlim=(0, 26))
    save(fig, "grip-and-stability")


def glycine():
    k = "Gly Ala Asp Glu Val Pro Ser Ile Leu Thr".split()
    x = np.array([1, .497, .1633, .1153, .0724, .0437, .0286, .0226, .0116, .0008])
    x /= x.sum()
    h = lambda p: -(p*np.log2(p) + (1 - p)*np.log2(1 - p))
    fig, ax = panels(1, 2.35, 4.4)
    i = np.arange(10)
    ax.bar(i - .2, h(x), .36, color=BLUE)
    ax.bar(i + .2, h(np.full(10, .1)), .36, color="#C9CEC8")
    ax.axhline(1, color=MUTE, lw=.8, ls=(0, (4, 3)))
    ax.text(9.45, 1.02, "the most a yes or no can tell", ha="right", fontsize=8, color=MUTE)
    ax.text(1.05, .85, "weighted by abundance", fontsize=8)
    ax.text(9.45, .49, "all ten equally common", ha="right", fontsize=8)
    ax.set_xticks(i, k)
    ax.tick_params(axis="x", length=0)
    ax.set(ylabel="bits told by “this one or not?”", ylim=(0, 1.12), yticks=[0, .5, 1])
    save(fig, "glycine")


def rent_floor():
    from rent_bound import c, rent, sets
    rng = np.random.default_rng(1)
    m, n = 4, 6
    lab = {"pattern": ("some letters allowed at each place", "o", BLUE), "threshold": ("additive function above a threshold", "s", RED),
           "pairs": ("function with pairs of letters", "^", OCHRE), "ball": ("a number of errors allowed", "D", INK),
           "scattered": ("scattered at random", "x", MUTE)}
    P = {q: [] for q in lab}
    for _ in range(3):
        for q, W in sets(m, n, rng):
            I = n*np.log(m) - np.log(W.sum())
            if I > .02:
                P[q].append((I, rent(W, m, n, 1e-4)/1e-4))
    fig, ax = panels(1, 2.9, 4.5)
    for q, (t, mk, col) in lab.items():
        a = np.array(P[q])
        ax.plot(a[:, 0], a[:, 1], mk, color=col, ms=4.2, alpha=.9, mec=col if mk == "x" else PAPER, mew=.9 if mk == "x" else .6, label=t)
    I = np.array([0, n*np.log(m)])
    ax.fill_between(I, 0, c(m)*I, color=MUTE, alpha=.12, lw=0)
    ax.plot(I, c(m)*I, color=INK)
    ax.axhline(n, color=MUTE, lw=.8, ls=(0, (4, 3)))
    ax.text(4.9, 2.35, "no arrangement can pay less", fontsize=8)
    ax.text(.1, 6.1, "every error fatal", color=MUTE, fontsize=8)
    ax.set(xlabel="information of the function, nats", ylabel="rent per turn, in units of $\\varepsilon$", xlim=(0, 8.5), ylim=(0, 6.6))
    ax.legend(frameon=False, fontsize=7.5, loc="lower right", bbox_to_anchor=(1.01, -.02), handletextpad=.3, labelspacing=.3)
    save(fig, "rent-floor")


def edge_and_numbers():
    fig, (a, b) = panels(2, 2.5)
    z = 3**.5
    x = np.linspace(-3.5, 5, 800)
    a.plot(x, np.exp(-x*x/2)/np.sqrt(2*np.pi), color=MUTE)
    a.axvline(z, ymax=.92, color=INK, lw=.8, ls=(0, (4, 3)))
    X = np.linspace(z, z + 10, 6001)[1:-1]
    d = X[1] - X[0]
    _, v = eigh_tridiagonal(2/d**2 + X**2/4, -np.ones(X.size - 1)/d**2, select="i", select_range=(0, 0))
    n = abs(v[:, 0])*np.exp(-X**2/4)
    n /= n.sum()*d
    r = np.exp(-X**2/2)
    r /= r.sum()*d
    k = X < 5
    a.plot(X[k], .45*r[k], color=MUTE, lw=1.1, ls=(0, (2, 2)))
    a.fill_between(X[k], .45*n[k], color=BLUE, alpha=.25, lw=0)
    a.plot(X[k], .45*n[k], color=BLUE)
    a.text(-3.4, .43, "all sequences, $\\Omega$", fontsize=7.5, color=MUTE)
    a.text(2.75, .32, "the living cloud", fontsize=7.5)
    a.text(1.92, .80, "those that work,\ntaken at random", fontsize=7.5, color=MUTE, linespacing=.95)
    a.text(z - .12, .9, "edge", ha="right", fontsize=7.5)
    a.annotate("", (-.1, .52), (1.45, .52), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.3, shrinkA=0, shrinkB=0))
    a.text(.62, .56, "errors push\nthis way", ha="center", fontsize=7.5, linespacing=.95)
    a.set(xlabel="function $\\xi$, in units of $\\sigma$", ylabel="share per unit $\\xi$ (living: rescaled)", yticks=[], ylim=(0, 1.05), xlim=(-3.5, 5.6))
    T = np.load(os.path.join(HERE, "model", "threshold.npy"))
    Dinf, T, I = T[-1, 1], T[:-1], np.log(63)
    N = np.logspace(.6, 4.5, 50)
    b.plot(N, I/2/N, color=RED)
    b.axhline(Dinf, color=BLUE)
    dot(b, T[:, 0], T[:, 1], INK, 4.5)
    b.text(45, .02, "$I/2N$", fontsize=8, ha="right")
    b.text(3e4, .022, "endless population:\nset by the rent", fontsize=7.5, ha="right", linespacing=.95)
    b.text(900, .15, "held", fontsize=8, color=MUTE)
    b.text(9, .009, "lost", fontsize=8, color=MUTE)
    b.set_xscale("log")
    b.set_yscale("log")
    b.minorticks_off()
    b.set(ylim=(.004, 1), xlabel="number of sequences, $N$", ylabel="advantage needed, nats per turn")
    save(fig, "edge-and-numbers")


ALL = [least_cell, counted_cell, growth_symmetry, source_and_sink, large_change, membrane_means, heredity_symmetry, rent_and_excess,
       sequence_limit, clock_and_coin, grip_and_stability, glycine, rent_floor, edge_and_numbers]
if __name__ == "__main__":
    want = sys.argv[1:]
    for f in ALL:
        if not want or f.__name__ in want:
            f()
