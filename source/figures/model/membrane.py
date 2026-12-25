"""Numerical tests of chapter 5, The membrane. Run: python3 membrane.py"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, fsolve

rng = np.random.default_rng(1)


def pump_flows(E_in, E_out, k, mu_s_in, mu_s_out, fuel, coupled):
    """Six-state carrier: (facing in/out) x (empty, holding S, holding S after the fuel step).
    States: 0 in-empty, 1 in-S, 2 in-S*, 3 out-S*, 4 out-S, 5 out-empty. Every edge obeys
    rate(i->j)/rate(j->i) = exp(E_i - E_j + free energy given to the edge).
    Returns the inward flow of S and the burning of fuel at steady state (units of the k)."""
    E = np.r_[E_in, E_out[::-1]]
    edges = [(0, 1, mu_s_in, 0), (5, 4, mu_s_out, 0), (0, 5, 0, 0), (1, 4, 0, 0), (2, 3, 0, 0),
             (1, 2, fuel[0], 1), (4, 3, fuel[1], 1), (1, 2, 0, 0), (4, 3, 0, 0)]
    M = np.zeros((6, 6)); rates = []
    for (i, j, g, _), kk in zip(edges, k):
        f, b = kk * np.exp((E[i] - E[j] + g) / 2), kk * np.exp(-(E[i] - E[j] + g) / 2)
        M[j, i] += f; M[i, i] -= f; M[i, j] += b; M[j, j] -= b; rates.append((f, b))
    A = np.vstack([M, np.ones(6)]); p = np.linalg.lstsq(A, np.r_[np.zeros(6), 1], rcond=None)[0]
    J = [f * p[i] - b * p[j] for (i, j, _, _), (f, b) in zip(edges, rates)]
    return J[1], J[5] + J[6]          # S taken from outside, fuel burnt


def two_symmetries(n=2000):
    worst_rest, worst_mirror, pumped, second = 0, 0, [], np.inf
    for _ in range(n):
        Ein, Eout = rng.normal(0, 2, 3), rng.normal(0, 2, 3)
        k = np.exp(rng.normal(0, 1.5, 9)); mu = rng.normal()
        a = pump_flows(Ein, Eout, k, mu, mu, (0, 0), 1)[0]                 # asymmetric, no fuel
        ks = k.copy(); ks[1] = ks[0]; ks[6] = ks[5]; ks[8] = ks[7]
        b = pump_flows(Ein, Ein, ks, mu, mu, (8, 8), 1)[0]                 # fuel, mirror symmetric
        c = pump_flows(Ein, Eout, k, mu, mu, (8, 8), 1)[0]                 # both broken
        one = pump_flows(Ein, Ein, ks, mu, mu, (8, 0), 1)[0]               # symmetric machine, fuel inside only
        worst_rest, worst_mirror = max(worst_rest, abs(a)), max(worst_mirror, abs(b))
        pumped.append((abs(c), abs(one)))
        muo = mu + rng.normal(); js, jf = pump_flows(Ein, Eout, k, mu, muo, (8, 8), 1)
        second = min(second, js * (muo - mu) + jf * 8)
    print("two symmetries, %d random carriers, equal S on both sides" % n)
    print("  largest |flow|: no fuel %.1e; fuel but mirror-symmetric %.1e" % (worst_rest, worst_mirror))
    print("  median |flow|: both broken %.1e; symmetric machine with fuel on one side %.1e" % tuple(np.median(pumped, 0)))
    print("  smallest dissipation with a gradient and fuel: %.2e (must be >= 0)" % second)


def donnan():
    c0, zX = 1.0, 0.7
    r = brentq(lambda y: c0 * np.exp(-y) - c0 * np.exp(y) - zX, -20, 20)   # y = e psi/kT, fixed charge -zX
    print("Donnan: solved y = %.6f, formula -asinh(zX/2c0) = %.6f" % (r, -np.arcsinh(zX / 2 / c0)))


def growing_osmotic(q, g):
    """Contents X carrying q negative charges each, released with q cations; salt c0 of each ion outside.
    g = lambda/(P s), both ions with permeability P. Returns X/(2 c0), y."""
    def eqs(u):
        cm, X, y = u; cp = cm + q * X
        f = lambda z, c: (z * y * (1 - c * np.exp(z * y)) / np.expm1(z * y)) if abs(y) > 1e-9 else 1 - c
        Jp, Jm = f(1, cp), f(-1, cm)
        return [g * cm - Jm, Jp - Jm, cp + cm + X - 2]
    x0 = 2 * g / (1 + g) / (1 + q)
    s, _, ok, msg = fsolve(eqs, [max(1 - x0 * (1 + q) / 2, .01), x0, -0.1 if q else 1e-12], full_output=True, xtol=1e-12)
    return (s[1] / 2, s[2]) if ok == 1 else (np.nan, np.nan)


def swelling(P, s, lam, grow=5):
    """Cell of neutral contents N and one neutral permeant solute; water is fast. Contents and area double
    at rate lam, then both stop. Returns the settled X/c0 and time to reach v = 2 (area fixed)."""
    c0, V, N, A = 1.0, 1.0, 0.9, s
    f = lambda t, u: [P * A * np.exp(lam * t) * (N * np.exp(lam * t) / u[0]) / c0 + lam * N * np.exp(lam * t) / c0]
    # n = c0 V - N; dn/dt = P A (N/V)  ->  c0 dV/dt = P A N/V + dN/dt
    T = 40 / (lam + P * s)
    sol = solve_ivp(f, (0, max(T, 40 / lam)), [V], rtol=1e-10, atol=1e-12)
    V1 = sol.y[0, -1]; t1 = sol.t[-1]; X = N * np.exp(lam * t1) / V1; A1 = A * np.exp(lam * t1)
    s1 = A1 / V1
    hit = lambda t, u: u[0] - 2; hit.terminal = True
    st = solve_ivp(lambda t, u: [P * s1 * X / u[0]], (0, 1e7), [1.0], events=hit, rtol=1e-10, atol=1e-12)
    return X, s1, st.t[-1]


def voltage_factors(mV=-150.):
    y = mV / 25.7; f = lambda z: z * y / np.expm1(z * y)
    print("inflow at %.0f mV relative to none: cation %.2f, anion %.4f, ratio %.0f" % (mV, f(1), f(-1), f(1) / f(-1)))


def magnitudes(R=5e-7, T=3600.):
    lam, s = np.log(2) / T, 3 / R
    print("R = 0.5 um, one division an hour: lam/s = %.1e cm/s" % (lam / s * 100))
    for name, P in (("water", 1.6e-2), ("glycerol", 2.3e-6), ("amino acid", 1e-11), ("K+", 1e-12)):
        print("  %-11s P s/lam = %.1e" % (name, P / 100 * s / lam))
    print("  permeability needed for food at m/c0 = 200: %.1e cm/s" % (200 * lam / s * 100))
    q = 0.01 * 0.1 / 1.602e-19 / 1e12
    print("  100 mV: %.0f charges per um^2, %.1e in all; ions inside at 0.2 M: %.1e; charging current %.1f per um^2 per s"
          % (q, q * 4 * np.pi * 0.25, 0.2e3 * 6.022e23 * 4 / 3 * np.pi * R**3, q * lam))


def generalised_mean(g, w, amp=0.9, Ps=1.0, duty=None):
    """Mean inside level, relative to the mean outside, for inflow g(c0) - g(c) and c0 = 1 + amp cos wt."""
    per = 2 * np.pi / w; f = lambda t, c: Ps * (g(1 + amp * np.cos(w * t)) - g(c))
    n = int(max(8, np.ceil(30 / per))); u = [1.0]
    sol = solve_ivp(f, (0, n * per), u, rtol=1e-8, atol=1e-10, max_step=per / 40, method="LSODA")
    last = solve_ivp(f, (n * per, (n + 1) * per), sol.y[:, -1], rtol=1e-9, atol=1e-11, max_step=per / 200,
                     t_eval=np.linspace(n * per, (n + 1) * per, 2001))
    return np.trapezoid(last.y[0], last.t) / per


def selectivity(n=3000):
    """Food enters, is turned into contents, contents leak. Growth sets in where Pf c0 = Pp m."""
    bad = 0
    for _ in range(n):
        Pf, Pp, c0, m, s = np.exp(rng.normal(0, 2, 5)); k = 1e9        # conversion fast: food inside -> 0
        # food: Pf s (c0-c) = (k + lam) c ; contents: k c = (lam + Pp s) m
        h = lambda lam: Pf * s * c0 * k / (k + lam + Pf * s) - (lam + Pp * s) * m
        lam = brentq(h, -Pp * s, Pf * s * c0 / m + 1)
        bad += (lam > 0) != (Pf / Pp > m / c0) and abs(np.log(Pf * c0 / Pp / m)) > 1e-6
    print("selectivity: %d of %d random cells disagree with the sign of Pf c0 - Pp m" % (bad, n))


def bath_noise(k=1.0, P=0.6, tau=0.7, n=4_000_000, dt=0.01):
    from scipy.signal import lfilter
    a = np.exp(-dt / tau); x = lfilter([np.sqrt(1 - a * a)], [1, -a], rng.normal(size=n))
    b = np.exp(-k * dt); y = lfilter([P / k * (1 - b)], [1, -b], x)
    r = (y.var() / (P / k) ** 2) / x.var()
    print("bath noise: relative variance inside/outside %.3f, formula k tau/(1+k tau) = %.3f" % (r, k * tau / (1 + k * tau)))


def voltage_vs_composition():
    """Two ions of unequal permeability, equations with explicit capacitance; compare the two settling times."""
    F, VT, C, R, c = 96485., 0.0257, 0.01, 5e-7, 200.
    for P in (1e-12, 1e-8):
        te, tc = C * VT / (F * P * 2 * c), R / (3 * P)
        # linearised: x = (cation, anion) inside, y = F R (x+ - x-)/(3 C VT)
        a = F * R / (3 * C * VT); M = np.array([[-1 - c * a, c * a], [c * a, -1 - c * a]]) * 3 * P / R
        w = np.sort(-np.linalg.eigvalsh(M))
        print("P = %.0e m/s: voltage settles in %.2e s (formula %.2e), composition in %.2e s (%.2e), ratio %.1e"
              % (P, 1 / w[1], te, 1 / w[0], tc, w[0] / w[1]))


if __name__ == "__main__":
    two_symmetries(); donnan(); selectivity(); bath_noise(); voltage_vs_composition(); voltage_factors(); magnitudes()
    print("growing cell, neutral contents: X/c0 found, lam/(lam+Ps); time to double volume after stopping, formula")
    for P, s, lam in ((1, 1, .1), (1, 1, 1), (1, 1, 10), (.3, 2, .05)):
        X, s1, t = swelling(P, s, lam)
        print("  P s1/lam = %8.3f: %.5f %.5f; %.4f %.4f" % (P * s1 / lam, X, lam / (lam + P * s1), t, 3 * (lam + P * s1) / (2 * P * s1 * lam)))
    print("charged contents, salt bath: X/(2c0) and potential (mV) at lam/Ps")
    for g in (.01, .1, 1, 10):
        print("  %5.2f:" % g, "; ".join("q=%g %.4f %.1f" % (q, *(lambda a: (a[0], a[1] * 25.7))(growing_osmotic(q, g))) for q in (0, 1, 3)))
    print("inside level / mean outside, amplitude 0.9")
    gs = {"linear": (lambda c: c, 1.0), "pairs c^2": (lambda c: c * c, np.sqrt(1 + .405)),
          "saturating c/(0.2+c)": (lambda c: c / (.2 + c), None)}
    th = np.linspace(0, 2 * np.pi, 200001)[:-1]
    for name, (g, lim) in gs.items():
        if lim is None:
            q = g(1 + .9 * np.cos(th)).mean(); lim = .2 * q / (1 - q)
        print("  %-22s" % name, " ".join("w=%g: %.4f" % (w, generalised_mean(g, w)) for w in (.01, .1, 1, 10, 100)), " fast limit %.4f" % lim)
