"""Control of growth in an exact stochastic cell, for changes of any size.

A cell is (m, c): whole numbers of machines and charges. One without machines
can never grow again and is counted as lost. Each kind of event r
has one rate constant k_r, so L(k) = sum_r k_r (B_r - D_r), where B_r holds the
offspring an event yields and D_r (diagonal) how often it strikes each state.
All rates are invented.
"""
import numpy as np
from math import comb
from scipy.linalg import eig, expm, lu_factor, lu_solve

M, MM, CC = 5, 9, 14            # smallest dividing m, largest m, largest c
NAMES = ["charge", "leak", "build", "decay", "divide", "death"]
K0 = np.array([1.5, 0.3, 0.05, 0.05, 1.0, 0.03])

def parts():
    """B_r and the diagonals D_r for unit rate constants."""
    N = MM * (CC + 1)
    ix = lambda m, c: (m - 1) * (CC + 1) + c
    B = np.zeros((len(NAMES), N, N)); D = np.zeros((len(NAMES), N))
    def go(r, i, j, a):                       # j < 0: no machines left, so lost
        D[r, i] += a
        if j >= 0: B[r, j, i] += a
    for m in range(1, MM + 1):
        for c in range(CC + 1):
            i = ix(m, c)
            if c < CC: go(0, i, ix(m, c + 1), m)
            if c > 0: go(1, i, ix(m, c - 1), c)
            if c > 1 and m < MM: go(2, i, ix(m + 1, c - 2), m * c * (c - 1) / 2)
            go(3, i, ix(m - 1, c), m)
            if m >= M:
                D[4, i] += 1
                for a in range(1, m + 1):
                    for b in range(c + 1):
                        B[4, ix(a, b), i] += 2 * comb(m, a) * comb(c, b) / 2**(m + c)
            D[5, i] += 1                      # death leaves nothing
    return B, D

B, D = parts()

def solve(k, start=None):
    """Growth rate, steady population n (sum 1) and prospects v (v.n = 1).

    Rayleigh iteration from a nearby answer. Only the leading eigenvalue has
    positive vectors, so positivity proves it is the right one; if the iteration
    lands elsewhere the full problem is solved instead."""
    L = np.tensordot(k, B, 1) - np.diag(k @ D)
    if start is not None:
        lam, n, v = start
        lam = v @ L @ n / (v @ n)
        for _ in range(12):
            lu = lu_factor(L - (lam + 1e-13) * np.eye(len(L)), check_finite=False)
            n = lu_solve(lu, n); v = lu_solve(lu, v, trans=1)
            n /= n.sum(); v /= v @ n
            new = v @ L @ n
            if abs(new - lam) < 1e-13: break
            lam = new
        if n.min() > 0 and v.min() > 0 and abs(L @ n - new * n).max() < 1e-10:
            return new, n, v
    e, W, R = eig(L, left=True)
    i = np.argmax(e.real)
    n = np.abs(R[:, i].real); n /= n.sum()
    v = np.abs(W[:, i].real); v /= v @ n
    return e[i].real, n, v

def ancestry(k, start=None):
    """J_r: events of kind r per unit time in the ancestry of living cells.
    T_r: chance rate of such events, for k_r = 1, in the states ancestors visit."""
    lam, n, v = solve(k, start)
    return lam, k * np.einsum("j,rji,i->r", v, B, n), D @ (v * n), n, v

def lower(k, k2, J, T):
    """Least growth rate at k2, from the ancestry at k."""
    on = J > 0
    return J.sum() * np.exp(J[on] @ np.log(k2[on] / k[on]) / J.sum()) - k2 @ T

if __name__ == "__main__":
    lam, J, T, n, v = ancestry(K0)
    print(f"1. Growth rate {lam:.6f}. Control = events in ancestry - events by chance")
    h = 1e-5
    c = J - K0 * T
    for r, name in enumerate(NAMES):
        up, dn = K0.copy(), K0.copy(); up[r] *= 1 + h; dn[r] *= 1 - h
        num = (solve(up)[0] - solve(dn)[0]) / (2 * h)
        print(f"   {name:7s} J {J[r]:9.5f}  chance {K0[r]*T[r]:9.5f}  control {c[r]:+.6f}  direct {num:+.6f}  share {c[r]/lam:+.3f}")
    print(f"   sum of controls {c.sum():.6f}")

    print("\n2. The same at zero growth (death rate raised to stop growth)")
    k = K0.copy(); k[5] += lam
    l0, J0, T0, *_ = ancestry(k); c0 = J0 - k * T0
    print(f"   growth {l0:.1e}; controls " + " ".join(f"{x:+.5f}" for x in c0) + f"; sum {c0.sum():.1e}")

    print("\n3. Large changes: 2000 random draws at each size, every rate at once")
    rng = np.random.default_rng(0)
    print("   size = largest factor; exact = biggest error of the exchange formula")
    for size in (1.1, 1.5, 2, 4, 10):
        err, viol, mm, gl, g1 = 0, 0, 0, [], []
        for _ in range(2000):
            k2 = K0 * size ** rng.uniform(-1, 1, 6)
            l2, n2, v2 = solve(k2, (lam, n, v))
            dL = np.tensordot(k2 - K0, B, 1) - np.diag((k2 - K0) @ D)
            g = (v @ dL) / v
            err = max(err, abs(lam + (v * n2) @ g / (v @ n2) - l2))
            lo = lower(K0, k2, J, T); viol += lo > l2 + 1e-9
            mm += not (lam + g.min() - 1e-9 <= l2 <= lam + g.max() + 1e-9)
            gl.append(l2 - lo); g1.append(abs(lam + c @ np.log(k2 / K0) - l2))
        print(f"   x{size:<4}: exact {err:.1e}, lower bound broken {viol}, min-max broken {mm}, "
              f"median gap of bound {np.median(gl):.4f}, median error of linear rule {np.median(g1):.4f}")

    print("\n4. One rate changed by a factor: true growth, lower bound, linear rule")
    for r in (0, 2, 4, 5):
        for f in (0.5, 2, 4):
            k2 = K0.copy(); k2[r] *= f
            print(f"   {NAMES[r]:7s} x{f:<4}: true {solve(k2)[0]:+.5f}  bound {lower(K0,k2,J,T):+.5f}  linear {lam+c[r]*np.log(f):+.5f}")

    print("\n5. Response law: sum (J'-J) ln(k'/k) - (T'-T)(k'-k) >= 0, least of 2000 at x4")
    w = []
    for _ in range(2000):
        k2 = K0 * 4 ** rng.uniform(-1, 1, 6); _, J2, T2, *_ = ancestry(k2, (lam, n, v))
        on = J > 0
        w.append((J2 - J)[on] @ np.log(k2 / K0)[on] - (T2 - T) @ (k2 - K0))
    print(f"   {min(w):.2e}")

    print("\n6. A large change read off from unchanged ancestries (200,000 simulated, over times 1 to 2)")
    # An ancestor in state i goes to j by event r at the rate k_r v_j B_r[j,i] / v_i.
    N = len(n); rate = np.array([K0[r] * B[r] * v[:, None] / v[None, :] for r in range(6)])
    tab = rate.transpose(2, 0, 1).reshape(N, -1); out = tab.sum(1)
    cum = np.cumsum(tab / out[:, None], 1); cum[:, -1] = 1
    flat = (cum + np.arange(N)[:, None]).ravel()
    tests = {"charge x1.5": (0, 1.5), "build x0.5": (2, 0.5), "divide x2": (4, 2.0), "death x5": (5, 5.0)}
    # Rare histories dominate: the spread of the weights grows as exp(J (f-1)^2 t),
    # so the window is kept short and compared with the exact value for that window.
    walkers, t1, t2 = 200000, 1.0, 2.0
    x = rng.choice(N, walkers, p=v * n); t = np.zeros(walkers)
    phi = {q: np.zeros((2, walkers)) for q in tests}
    alive = np.arange(walkers)
    while len(alive):
        i = x[alive]; dt = rng.exponential(1 / out[i])
        for q, (r, fac) in tests.items():
            for w_, T_ in enumerate((t1, t2)):
                stay = np.clip(np.minimum(t[alive] + dt, T_) - t[alive], 0, None)
                phi[q][w_, alive] -= K0[r] * (fac - 1) * D[r, i] * stay
        t[alive] += dt
        pos = np.searchsorted(flat, i + rng.random(len(i)), side="right").clip(max=len(flat) - 1) - i * tab.shape[1]
        ev, x_new = np.divmod(pos, N)
        for q, (r, fac) in tests.items():
            for w_, T_ in enumerate((t1, t2)):
                phi[q][w_, alive] += np.log(fac) * ((ev == r) & (t[alive] <= T_))
        x[alive] = x_new; alive = alive[t[alive] < t2]
    for q, (r, fac) in tests.items():
        a, b = np.exp(phi[q]).reshape(2, 20, -1).mean(2)
        est = np.log(b.mean() / a.mean()) / (t2 - t1)
        err = np.std(np.log(b / a) / (t2 - t1)) / 20**0.5
        k2 = K0.copy(); k2[r] *= fac
        A = np.tensordot(k2, B, 1) - np.diag(k2 @ D) - lam * np.eye(N)
        ex = np.log((v @ expm(A * t2) @ n) / (v @ expm(A * t1) @ n)) / (t2 - t1)
        print(f"   {q:12s} from ancestries {est:+.4f} +- {err:.4f}   exact for this window {ex:+.4f}   long-time limit {solve(k2)[0]-lam:+.4f}")
