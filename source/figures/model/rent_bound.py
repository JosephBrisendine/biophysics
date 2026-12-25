"""Test: a function that holds I nats pays a rent of at least c(m) * eps * I per turn, however its working
sequences are arranged, and at finite error  r >= I * tanh(alpha ln 1/theta), theta = 1 - m eps/(m-1).
Working set W in the space of all m**n sequences; each letter is miscopied with chance eps, evenly to the others;
every sequence outside W is dead.  Rent r = -ln(largest eigenvalue of the copying matrix kept inside W).
Also: mean share of harmless changes over W  <=  1 - I/(n ln m).
Usage: python3 rent_bound.py"""
import numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator

def alpha(m): return .5 if m == 2 else (1-2/m)/np.log(m-1)
def c(m): return alpha(m)*m/(m-1)

def copy(f, m, n, eps):                                   # apply the one-letter copying matrix at every position
    f = f.reshape((m,)*n); th = 1-m*eps/(m-1)
    for i in range(n): f = th*f + (1-th)*f.mean(axis=i, keepdims=True)
    return f.ravel()

def rent(W, m, n, eps):
    idx = np.flatnonzero(W)
    if idx.size == 1: return -n*np.log(1-eps)
    def mv(x):
        f = np.zeros(m**n); f[idx] = np.ravel(x); return copy(f, m, n, eps)[idx]
    if idx.size < 40:
        A = np.array([mv(e) for e in np.eye(idx.size)]); return -np.log(np.linalg.eigvalsh((A+A.T)/2)[-1])
    return -np.log(eigsh(LinearOperator((idx.size,)*2, matvec=mv, dtype=float), k=1, which='LA', v0=np.ones(idx.size), return_eigenvectors=False)[0])

def harmless(W, m, n):                                    # share of single changes that keep a working sequence working
    f = W.reshape((m,)*n).astype(float); k = sum(f.sum(axis=i, keepdims=True)-f for i in range(n))
    return (k*f).sum()/f.sum()/(n*(m-1))

def sets(m, n, rng):
    S = np.stack(np.unravel_index(np.arange(m**n), (m,)*n), 1); d = (S != 0).sum(1)
    for k in range(n): yield 'ball', d <= k
    for f in np.geomspace(2/m**n, .9, 12): yield 'scattered', rng.permutation(m**n) < max(1, f*m**n)
    for _ in range(12):                                   # some letters allowed at each position
        k = rng.integers(1, m+1, n); yield 'pattern', (S < k).all(1)
    for _ in range(12):                                   # additive function above a threshold
        h = rng.normal(size=(n, m)); g = h[np.arange(n), S].sum(1); yield 'threshold', g >= np.quantile(g, 1-rng.uniform(1/m**n, 1)**3)
    for _ in range(12):                                   # threshold with pair terms
        J = rng.normal(size=(n, n, m, m)); g = sum(J[i, j, S[:, i], S[:, j]] for i in range(n) for j in range(i)); yield 'pairs', g >= np.quantile(g, 1-rng.uniform(1/m**n, 1)**3)

if __name__ == '__main__':
    rng = np.random.default_rng(1)
    print('c(2), c(4), c(20) =', *(round(c(m), 4) for m in (2, 4, 20)), '  1/ln m =', *(round(1/np.log(m), 4) for m in (2, 4, 20)))
    for m, n in ((2, 12), (4, 6), (20, 3)):
        for eps in (1e-4, .02, .2):
            th = 1-m*eps/(m-1); lb = np.tanh(alpha(m)*np.log(1/th)); lo = 9; tol = -9; N = 0
            for name, W in sets(m, n, rng):
                I = n*np.log(m)-np.log(W.sum())
                if I < 1e-9: continue
                r = rent(W, m, n, eps); lo = min(lo, r/(lb*I)); tol = max(tol, harmless(W, m, n)-(1-I/(n*np.log(m)))); N += 1
            print(f'm={m:2d} n={n:2d} eps={eps:<6} sets={N}: smallest rent/bound {lo:.4f};  largest (harmless share - its bound) {tol:+.1e}')
