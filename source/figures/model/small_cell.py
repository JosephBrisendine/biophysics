"""The two-part cell of Chapters 1 and 2, counted molecule by molecule.

State: M machines, W pieces of membrane, whole numbers. One building event at rate
J = p W k M / (p W + k M) adds a machine with probability f, a piece of membrane otherwise.
Each part is lost at rate d (dM, dW if unequal). At M + W = S the cell divides, and each
part goes to either daughter with probability 1/2. An empty daughter is dropped.
L acts on the mean numbers n(M, W) of cells in each state. Invented rates.
"""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigs
from scipy.stats import binom

def harmonic(p, k):
    return lambda M, W: np.where(M*W > 0, p*W*k*M/np.maximum(p*W + k*M, 1e-300), 0.0)

def build_L(S, f, J, dM, dW):
    st = [(M, s - M) for s in range(1, S) for M in range(s + 1)]
    ix = {q: i for i, q in enumerate(st)}
    r, c, a = [], [], []
    def add(i, j, x): r.append(i); c.append(j); a.append(x)
    split = {}
    for M in range(S + 1):
        W = S - M
        pm, pw = binom.pmf(range(M + 1), M, .5), binom.pmf(range(W + 1), W, .5)
        split[M] = [(ix[m, w], 2*pm[m]*pw[w]) for m in range(M + 1) for w in range(W + 1) if 0 < m + w < S]
    for (M, W), j in ix.items():
        g = float(J(M, W)); add(j, j, -g - dM*M - dW*W)
        for (m, w), q in (((M + 1, W), f), ((M, W + 1), 1 - f)):
            if g*q == 0: continue
            if m + w < S: add(ix[m, w], j, g*q)
            else:
                for i, y in split[m]: add(i, j, g*q*y)
        if M and M + W > 1: add(ix[M - 1, W], j, dM*M)
        if W and M + W > 1: add(ix[M, W - 1], j, dW*W)
    return coo_matrix((a, (r, c)), shape=(len(st),)*2).tocsc(), np.array(st)

def leading(S, f, J, dM, dW, left=False):
    L, st = build_L(S, f, J, dM, dW)
    guess = float(J(f, 1 - f)) + 0.5
    e, n = eigs(L, k=1, sigma=guess); n = np.abs(n[:, 0].real); n /= n.sum()
    if not left: return e[0].real, n, st
    e2, v = eigs(L.T.tocsc(), k=1, sigma=guess); v = np.abs(v[:, 0].real)
    return e[0].real, n, st, v/(v @ n)

def mean_field(f, J, dM, dW):
    """Largest growth rate of F(z) = J(z)(f, 1-f) - loss, by iterating on composition."""
    x = f
    for _ in range(20000):
        j = float(J(x, 1 - x)); lam = j - dM*x - dW*(1 - x)
        x += .02*(f*j - dM*x - lam*x)
    return lam, x

if __name__ == "__main__":
    print("1. Growth of a countable cell against the mean-field value (d = 0.05)")
    for p, k, f in ((1, 1, .5), (1, 1, .2), (4, 1, .5), (4, 1, 2/3)):
        J, d = harmonic(p, k), .05
        mf = p*(1-f)*k*f/(p*(1-f) + k*f); jpp = -2*p**2*k**2/(p*(1-f) + k*f)**3
        for S in (6, 12, 24, 48, 80):
            lam, n, st = leading(S, f, J, d, d); m = n @ st.sum(1)
            print(f"   p {p} k {k} f {f:.3f} S {S:3d} mean size {m:6.2f}  growth {lam:.5f}  mean field {mf-d:.5f}"
                  f"  first-order {mf-d+.5*jpp*f*(1-f)/m:.5f}  machines {n@st[:,0]/m:.6f}")
    print("2. Prospects against M^alpha W^beta, S = 80")
    for p, k, f in ((1, 1, .3), (4, 1, .5)):
        a = p*(1-f)/(p*(1-f) + k*f); lam, n, st, v = leading(80, f, harmonic(p, k), .05, .05, left=True)
        V = st[:, 0]**a*st[:, 1]**(1 - a); q = (st.sum(1) == 60); i = np.argmin(abs(st[:, 0] - 60*f) + 1e9*~q)
        print(f"   alpha {a:.3f}:", " ".join(f"M={st[l,0]}: {v[l]/v[i]:.3f}/{V[l]/V[i]:.3f}" for l in np.flatnonzero(q) if st[l, 0] % 10 == 0 or st[l,0] == 1))
    print("3. Bound growth <= mean field: random concave rates, unequal losses")
    rng = np.random.default_rng(0); worst = -9; N = 300
    for _ in range(N):
        p, k = np.exp(rng.normal(0, 1, 2)); f = rng.uniform(.1, .9); dM, dW = rng.uniform(0, .1, 2); h = rng.uniform(.3, 3); th = rng.uniform(.2,.8)
        J = [harmonic(p, k), lambda M, W: p*np.asarray(M, float)**th*np.asarray(W, float)**(1-th),
             lambda M, W: np.where(M*W > 0, (np.maximum(p*M, 1e-300)**-h + np.maximum(k*W, 1e-300)**-h)**(-1/h), 0.)][rng.integers(3)]
        lam = leading(int(rng.integers(4, 16)), f, J, dM, dW)[0]; worst = max(worst, lam - mean_field(f, J, dM, dW)[0])
    print(f"   {N} cells, largest (growth - mean field) = {worst:.4f}")
