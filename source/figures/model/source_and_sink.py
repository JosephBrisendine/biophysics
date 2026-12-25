"""Two invented growing cells, every step reversible. Energies in kT.
Cell A takes in one form (X) of its one conserved element. Cell B also takes in F and gives back W,
two forms of a second element. Contents are osmotically balanced: total concentration C0, so growth is
an output. Compares the dissipation summed over steps with what the outside flows alone give (eqs. 5-8)."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
C0 = 1.0; KM = 0.05          # total concentration held; equilibrium ratio of maker to building block in cell B
KA = 4.0                     # the same ratio in cell A, where the maker is stable against its food

def steps(c, bath, cell):
    """rows: (stoichiometry over contents, forward rate, reverse rate) per volume; first rows are crossings"""
    if cell == "A":
        x, m = c; X = bath[0]; e = .02 + m
        return [([1, 0], e*X, e*x), ([-1, 1], 5*m*x, 5*m*m/KA), ([1, -1], .3*m, .3*KA*x)], 1
    x, m, f, w = c; X, F, W = bath; e = .02 + m
    return [([1, 0, 0, 0], 3*e*X, 3*e*x), ([0, 0, 1, 0], 3*e*F, 3*e*f), ([0, 0, 0, 1], 3*e*W, 3*e*w),
            ([-1, 1, -1, 1], 40*m*x*f, 40*m*m*w/(KM*KF)), ([1, -1, 0, 0], .3*m, .3*KM*x)], 3
KF = np.exp(6)               # fall in standard free energy from F to W

def rhs(t, c, bath, cell):
    d = sum(np.array(s)*(a-b) for s, a, b in steps(c, bath, cell)[0]); return d - c*d.sum()/C0

def steady(bath, cell):
    c = np.array([.3, .7]) if cell == "A" else np.array([.18, .48, .1, .24])
    c = solve_ivp(rhs, (0, 600), c, args=(bath, cell), method="LSODA", rtol=1e-10, atol=1e-13).y[:, -1]
    st, nx = steps(c, bath, cell); lam = sum(sum(s)*(a-b) for s, a, b in st)/C0
    D = sum((a-b)*np.log(a/b) for _, a, b in st); I = np.array([a-b for _, a, b in st[:nx]])
    mu0 = np.array([0, -np.log(KA)]) if cell == "A" else np.array([0, -np.log(KM), 0, -np.log(KF)])
    G = c @ (mu0 + np.log(c))
    muX = np.log(bath[0]); Zx = c[0] + c[1]
    if cell == "A": return lam, D, lam*(muX*Zx - G), I, [lam*Zx], c, 0
    muF, muW = np.log(bath[1]), np.log(bath[2]) - np.log(KF); Zy = c[2] + c[3]
    thru = -I[2]                                       # F in, W out; basis forms X and F
    return lam, D, lam*(muX*Zx + muF*Zy - G) + thru*(muF-muW), I, [lam*Zx, lam*Zy], c, thru
if __name__ == "__main__":
    fA = lambda X: steady([X], "A")[0]; XA = brentq(fA, .1, .6, xtol=1e-10)
    fB = lambda X: steady([X, .3, .1], "B")[0]; XB = brentq(fB, .05, .3, xtol=1e-10)
    print("bath level of X at which growth stops: A %.6f (equilibrium value C0/(1+KA) = %.6f), B %.4f" % (XA, C0/(1+KA), XB))
    print("cell  bath X  growth    dissipation (steps)  (outside flows)  diss/growth  through-flow  balance error")
    for cell, X0 in (("A", XA), ("B", XB)):
        for k in (0, .01, .1, .5, 1, 2):
            X = X0*(1+k); bath = [X] if cell == "A" else [X, .3, .1]
            lam, D, D2, I, need, c, th = steady(bath, cell)
            got = [I[0]] if cell == "A" else [I[0], I[1]+I[2]]
            print(f"{cell}   {X:8.4f}  {lam:9.2e}  {D:14.6e}  {D2:16.6e}   {D/lam if lam>1e-7 else float('nan'):9.4f}   {th:10.5f}   {max(abs(np.array(got)-need)):.1e}")
