"""One machine whose states form a ring. Tests the numbered equations of section.md."""
import numpy as np
from numpy.linalg import det, eigvals, solve
from scipy.optimize import minimize

rng = np.random.default_rng(1)


def generator(kp, km, y=0.0):
    """Rates L[to, from]. Step i goes i -> i+1 at kp[i] and back at km[i].
    Turns are counted at the last step, with weight e^-y forward and e^y back (y = chi A)."""
    N = len(kp)
    L = np.zeros((N, N))
    for i in range(N):
        j = (i + 1) % N
        last = i == N - 1
        L[j, i] += kp[i] * np.exp(-y * last)
        L[i, j] += km[i] * np.exp(y * last)
        L[i, i] -= kp[i]
        L[j, j] -= km[i]
    return L


def Q(g, kp, km):
    return det(g * np.eye(len(kp)) - generator(kp, km)) + kp.prod() + km.prod()


def top(kp, km, y):
    return eigvals(generator(kp, km, y)).real.max()


def passage(kp, km, g):
    """Chance of a first net turn forward, back, from state 0, before loss at rate g."""
    N = len(kp)
    M = 2 * N - 1                       # sites -(N-1) .. N-1 of the unrolled ring
    B = np.zeros((M, M)); up = np.zeros(M); dn = np.zeros(M)
    for a in range(M):
        i = (a - (N - 1)) % N
        u, d = kp[i], km[(i - 1) % N]
        B[a, a] = u + d + g
        if a + 1 < M: B[a, a + 1] = -u
        else: up[a] = u
        if a > 0: B[a, a - 1] = -d
        else: dn[a] = d
    return solve(B, up)[N - 1], solve(B, dn)[N - 1]


def cumulants(kp, km):
    """Mean rate, variance rate of turns, mean and squared relative spread of the clock."""
    h = 1e-3
    L = [top(kp, km, y) for y in (-2*h, -h, 0, h, 2*h)]
    J = -(-L[4] + 8*L[3] - 8*L[1] + L[0]) / (12*h)
    var = (-L[4] + 16*L[3] - 30*L[2] + 16*L[1] - L[0]) / (12*h*h)
    N = len(kp)
    cs = np.poly(generator(kp, km))     # det(g - L), highest power first
    q0, q1, q2 = kp.prod() + km.prod(), cs[-2], cs[-3]
    tau = q1 / q0
    c2 = (2*(q1/q0)**2 - 2*q2/q0) / tau**2 - 1
    return J, var, tau, c2


if __name__ == "__main__":
    e = dict(ratio=0, clock=0, sym=0, J=0, F=0, start=0)
    tur, topo, cl = 9, 9, 9
    for _ in range(2000):
        N = rng.integers(2, 7)
        kp, km = np.exp(rng.normal(0, 1, N)), np.exp(rng.normal(-.7, 1, N))
        if kp.prod() < km.prod(): kp, km = km[::-1].copy(), kp[::-1].copy()
        A = np.log(kp.prod() / km.prod()); g = np.exp(rng.normal())
        f, b = passage(kp, km, g)
        e["ratio"] = max(e["ratio"], abs(f / b * np.exp(-A) - 1))
        e["clock"] = max(e["clock"], abs((f + b) * Q(g, kp, km) / Q(0, kp, km) - 1))
        r = rng.integers(N); f2, _b = passage(np.roll(kp, r), np.roll(km, r), g)
        e["start"] = max(e["start"], abs(f2 / f - 1))
        x = rng.uniform(0, 1)
        e["sym"] = max(e["sym"], abs(top(kp, km, x*A) - top(kp, km, (1-x)*A)))
        if A < .05: continue
        J, var, tau, c2 = cumulants(kp, km)
        S = np.poly(generator(kp, km))[-2]
        e["J"] = max(e["J"], abs(J * S / (kp.prod() - km.prod()) - 1), abs(np.tanh(A/2)/tau/J - 1))
        F = var / J; m = np.tanh(A/2)
        e["F"] = max(e["F"], abs((1/m - (1 - c2)*m) / F - 1))
        tur = min(tur, F * A / 2); topo = min(topo, F * N * np.tanh(A / 2 / N))
        cl = min(cl, c2 - (1 - (1/m - 2/A)/m))
    print("largest relative errors on 2,000 random rings:", {k: f"{v:.1e}" for k, v in e.items()})
    print(f"F/(2/A) >= {tur:.4f}   F/[coth(A/2N)/N] >= {topo:.4f}   c2 - bound >= {cl:.4f}")
    for N in (1, 3, 10):
        if N > 1:
            for A in (1., 20.):
                J, var, t, c2 = cumulants(np.ones(N), np.full(N, np.exp(-A/N)))
                print(f"equal ring N={N} A={A}: F={var/J:.4f}, coth/N={1/np.tanh(A/2/N)/N:.4f}, 2/A={2/A:.3f}, c2={c2:.3f}")

    # a switch: the two-state ring read for where it stands, not for how often it turns
    err = 0
    for _ in range(300):
        a, b, c, d = np.exp(rng.normal(0, 1.5, 4))      # R = (t a + b)/(t c + d), t = amount of enzyme 1
        t = np.geomspace(1e-7, 1e7, 200001); R = (t*a + b)/(t*c + d)
        A = np.log(a*d/(b*c)); sl = np.gradient(np.log(R), np.log(t))
        err = max(err, abs(np.abs(sl).max() - np.tanh(abs(A)/4)))
    print(f"switch: steepest response against tanh(A/4), largest difference {err:.1e}")

    # sharing the push: J from the forces, and the best shares
    worst = 0
    for _ in range(300):
        N = rng.integers(2, 6); k = np.exp(rng.normal(0, 1, N)); A = rng.uniform(.5, 12)
        x = rng.dirichlet(np.ones(N)) * A
        Jx = 1 / np.sum(1 / (k * -np.expm1(-x))); p = Jx / (k * -np.expm1(-x))
        km = k * p / np.roll(p, -1) * np.exp(-x)   # the reverse constants that give these forces
        S = np.poly(generator(k, km))[-2]
        worst = max(worst, abs((k.prod() - km.prod()) / S / Jx - 1), abs(np.log(k.prod()/km.prod())/A - 1))
    print(f"J from forces, largest relative error {worst:.1e}")
    k = np.array([1., 4., 25.])
    for A in (.01, 3., 20.):
        f = lambda t: np.sum(1 / (k * -np.expm1(-A * np.exp(t) / np.exp(t).sum())))
        t = minimize(f, np.zeros(3), tol=1e-14, method="Nelder-Mead", options=dict(maxiter=9000, maxfev=9000, xatol=1e-10, fatol=1e-14)).x
        x = A * np.exp(t) / np.exp(t).sum()
        print(f"A={A}: best x={x.round(4)}, sinh(x/2)sqrt(k)={(np.sinh(x/2)*np.sqrt(k)).round(5)}, J={1/f(t):.5f}, small-A formula {A/np.sum(k**-.5)**2:.5f}, equal shares {1/np.sum(1/(k*-np.expm1(-A/3))):.5f}")
