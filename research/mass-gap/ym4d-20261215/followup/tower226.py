"""VT226. Small deterministic comparisons, not Wilson simulation or proof."""
from math import exp, sqrt
import numpy as np


def path(n, bias):
    # 0 and 2n are favored. The edge conductance is min(pi_i,pi_{i+1})/4.
    i = np.arange(2*n + 1)
    pi = bias ** (-np.minimum(i, 2*n-i).astype(float))
    pi /= pi.sum()
    x = (i-n) / n
    c = np.minimum(pi[:-1], pi[1:]) / 4
    flow = np.diag(c, 1) + np.diag(c, -1)
    flow += np.diag(pi-flow.sum(axis=1))
    P = flow / pi[:, None]
    S = flow / np.sqrt(np.outer(pi, pi))
    assert np.max(abs(P.sum(axis=1)-1)) < 1e-13
    assert np.max(abs(pi @ P - pi)) < 1e-13
    assert np.linalg.eigvalsh(S)[0] >= -1e-13
    return pi, x, P, S, c


def cells(n, bias, h, E, T):
    pi, x, P, S, _ = path(n, bias)
    w, U = np.linalg.eigh(S)
    Q = U[:, w >= exp(-E)]
    r = Q.shape[1]
    ix = np.floor(x/h).astype(int)
    good, bad_mass, survived = [], 0., 0.
    for i in range(ix.min()-1, ix.max()+2):
        I, J = (ix == i), (abs(ix-i) <= 1)
        if not J.any():
            continue
        vals, vecs = np.linalg.eigh(S[np.ix_(J, J)])
        if vals[-1] > exp(-E/4):
            projected = np.linalg.norm(Q[J].T @ vecs[:, -1])**2
            assert projected > .5
            good.append(i)
        else:
            bad_mass += pi[I].sum()
            stay = (pi[J]*I[J]) @ np.linalg.matrix_power(P[np.ix_(J,J)], T)
            mass = stay.sum()
            assert mass <= sqrt(pi[I].sum()*pi[J].sum())*exp(-E*T/4)+1e-12
            survived += mass
    assert len(good) <= 6*r
    assert survived <= sqrt(3)*exp(-E*T/4)+1e-12
    # Compute the exact maximum displacement probability by killing separately
    # for each initial site, independent of the preceding three-cell tests.
    stay_mass = 0.
    for j, x0 in enumerate(x):
        mask = abs(x-x0) < h
        stay_mass += pi[j]*np.linalg.matrix_power(
            P[np.ix_(mask, mask)], T
        )[mask[:j].sum()].sum()
    assert bad_mass <= survived + (1-stay_mass) + 1e-12
    near = sorted({i+j for i in good for j in (-1,0,1)})
    g = x.copy()
    for i in near:
        g -= np.clip(x-i*h, 0, h)-np.clip(-i*h, 0, h)
    W = n*n*(x[:,None]-x[None,:])**2
    flow = pi[:,None]*P
    energy = (flow*(g[:,None]-g[None,:])**2).sum()*n*n
    tail = flow[abs(x[:,None]-x[None,:]) >= h].sum()
    assert energy <= sqrt((flow*W**2).sum()*(bad_mass+tail))+1e-11
    assert abs(energy-2*n*n*((pi*g) @ (g-P @ g))) < 1e-10
    print(f"cells  bias={bias:g}  rank={r}  good={len(good)}  "
          f"bad={bad_mass:.8g}  scaled cost={energy:.8g}")
    return len(good), bad_mass


def checks():
    # Uniform reflecting lazy path. Compare the complete spectrum with cosines.
    for n in (7, 15, 31):
        pi, x, P, S, _ = path(n, 1.)
        eig = np.linalg.eigvalsh(S)[::-1]
        exact = (1+np.cos(np.pi*np.arange(2*n+1)/(2*n+1)))/2
        assert np.max(abs(eig-exact)) < 1e-12
        V = n*n
        changed = 2*(pi*x) @ (x-np.linalg.matrix_power(P,V) @ x)
        assert changed > .15
        print(f"moving  n={n}  volume-time mean square={changed:.8f}")
    # Two wells. Test the resistance estimate and need for the late premise.
    for n in (5, 8, 12, 15):
        pi, x, P, S, c = path(n, 4.)
        eig = np.linalg.eigvalsh(S)[::-1]
        assert sum(eig >= exp(-.04)) == 2
        assert eig[2] <= 15/16 + 1e-12
        gap = 1-eig[1]
        mass = pi[x<0].sum()
        assert 1/sum(1/c)-2e-14 <= gap <= c[n-1]/(mass*(1-mass))+2e-14
        assert n*n*gap < .1
        print(f"two wells  n={n}  scaled splitting={gap*4**n:.8g}")
    cells(28, 1., .107, .04, 17)
    # Each moving step here crosses more than three cells.
    count0, mass0 = cells(9, 1., .032, .04, 4)
    assert count0 == 0 and abs(mass0-1) < 1e-12
    count, mass = cells(15, 4., .137, .04, 9)
    assert count and 0 < mass < .1
    # An endpoint-only distance test undercounts motion of a bridge that returns.
    pi, x, P, S, c = path(4, 1.)
    assert pi[3]*P[3,4]*P[4,3] > 0 and abs(x[3]-x[4]) > .2
    # A variance bound at one step cannot replace (3).
    V = 4096
    assert (1-1/(2*V))**V < .7 and V*(4/(2*V)) == 2.
    # A tiny overlap still selects the slower endpoint after late waits.
    eps = 1e-18
    value = lambda t: exp(-t)+eps*exp(-.02*t)
    assert value(1)/value(0) < .4 and value(101)/value(100) > .97
    print("finite comparisons passed")


if __name__ == "__main__":
    checks()
