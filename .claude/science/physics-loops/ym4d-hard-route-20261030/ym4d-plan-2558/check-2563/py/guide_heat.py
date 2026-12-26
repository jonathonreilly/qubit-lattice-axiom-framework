#!/usr/bin/env python3
"""Guide 2 of check 2563 (a guide, never a proof step).

Object. The mechanism of (J19) (J:354-377) on a model where everything can be
diagonalised: a chain of N Ising spins with nearest-neighbour couplings K_e
and fields h_e (arbitrary strength), heat-bath projections E_e (conditional
expectation over spin e given the rest), D_e = 1 - E_e, A = sum_e D_e.
Two bonds are neighbours when they share an action term: e ~ e+-1.

Claim tested. For b, c functions of single spins at graph distance D, and any
v > 0, Lam > 0, alpha > 0,

  | Cov(b,c) - <b, exp(-vA) 1_(0,Lam](A) c> |
        <=  ( v exp(-alpha D + 2 (cosh(alpha)-1) v) + exp(-v Lam) ) ||b|| ||c||.

This is J's proof of (J19) with its constants written out for this graph
(two neighbours per bond, neighbour blocks of norm <= 1, ||partial b|| <= ||b||
for a one-site function).  J's (J19) is the case alpha = 2 w log D / D,
v = D^2/(4 C_3 w log D), Lam = w log D / v, which needs D far beyond what can
be diagonalised; the inequality above is the statement its proof gives for
all parameters, and that is what a small chain can test.

Direction and failure criterion, fixed before the first run.
 ADVERSE to the mechanism of (J19) if the inequality fails by more than 1e-9
 for any tested coupling (including strong couplings, where Cov(b,c) is close
 to ||b|| ||c|| and the correlation length exceeds the chain), any distance,
 and any (v, Lam, alpha) on the grid below.
 Also printed: the smallest positive eigenvalue of A and Cov(b,c)/(||b|| ||c||),
 to show that the test includes cases where the covariance itself is large and
 is carried by the retained slow interval.
 Cross-check of the code: A must be symmetric in L^2(P), nonnegative, with a
 one-dimensional kernel; otherwise the run is void.
"""
import itertools
import numpy as np

rng = np.random.default_rng(25630)


def build(N, K, h):
    conf = np.array(list(itertools.product([-1, 1], repeat=N)))
    E = -(conf[:, :-1] * conf[:, 1:] * K).sum(axis=1) - (conf * h).sum(axis=1)
    w = np.exp(-(E - E.min()))
    P = w / w.sum()
    idx = {tuple(c): k for k, c in enumerate(conf)}
    M = len(conf)
    A = np.zeros((M, M))
    for e in range(N):
        flip = np.array([idx[tuple(np.where(np.arange(N) == e, -c, c))] for c in conf])
        pe = P / (P + P[flip])  # prob of the current value of spin e given the rest
        # (E_e F)(s) = pe F(s) + (1-pe) F(flip s)
        De = np.zeros((M, M))
        De[np.arange(M), np.arange(M)] += 1 - pe
        De[np.arange(M), flip] -= 1 - pe
        A += De
    sq = np.sqrt(P)
    S = (sq[:, None] * A) / sq[None, :]
    asym = np.abs(S - S.T).max()
    S = (S + S.T) / 2
    lam, V = np.linalg.eigh(S)
    return conf, P, lam, V, sq, asym


def run(N, K, h, tag):
    conf, P, lam, V, sq, asym = build(N, K, h)
    ok = asym < 1e-10 and lam[0] > -1e-10 and lam[1] > 1e-12
    worst = -np.inf
    info = []
    for (ib, ic) in ((0, N - 1), (1, N - 2), (0, N // 2)):
        D = abs(ib - ic)
        for fb, fc in ((lambda s: s, lambda s: s), (lambda s: s + 0.5 * s * 0 + 0.3, lambda s: (s > 0) * 1.0)):
            b = fb(conf[:, ib].astype(float))
            c = fc(conf[:, ic].astype(float))
            nb, nc = np.sqrt((P * b * b).sum()), np.sqrt((P * c * c).sum())
            cov = (P * b * c).sum() - (P * b).sum() * (P * c).sum()
            bh, ch = V.T @ (sq * b), V.T @ (sq * c)
            for v in (0.5, 1, 2, 4, 8, 16, 32):
                for Lam in (0.05, 0.2, 0.5, 1.0, 2.0):
                    keep = (lam > 1e-10) & (lam <= Lam)
                    approx = float((bh * np.exp(-v * lam) * keep * ch).sum())
                    err = abs(cov - approx)
                    best = min(v * np.exp(-a * D + 2 * (np.cosh(a) - 1) * v) for a in np.linspace(0.05, 6, 400))
                    bound = (best + np.exp(-v * Lam)) * nb * nc
                    worst = max(worst, err - bound)
            info.append((D, cov / (nb * nc)))
    print(f"{tag}: N={N}, code {'ok' if ok else 'VOID'} (asym {asym:.1e}, lam0 {lam[0]:.1e}), gap {lam[1]:.3e}, "
          f"Cov/(||b||||c||) at D={info[0][0]}: {info[0][1]:+.4f}, at D={info[4][0]}: {info[4][1]:+.4f}; max(err-bound) = {worst:.3e}")
    return ok, worst


def main():
    N = 11
    allok, worst = True, -np.inf
    for Kval in (0.2, 0.8, 1.5, 2.5, 4.0):
        ok, w = run(N, np.full(N - 1, Kval), np.zeros(N), f"uniform K={Kval}")
        allok &= ok
        worst = max(worst, w)
    for rep in range(4):
        K = rng.uniform(-3, 3, size=N - 1)
        h = rng.normal(scale=0.3, size=N)
        ok, w = run(N, K, h, f"random couplings and fields #{rep}")
        allok &= ok
        worst = max(worst, w)
    # a tight case: exhibit one row of the comparison explicitly
    conf, P, lam, V, sq, _ = build(N, np.full(N - 1, 2.5), np.zeros(N))
    b = conf[:, 0].astype(float)
    c = conf[:, N - 1].astype(float)
    cov = (P * b * c).sum()
    bh, ch = V.T @ (sq * b), V.T @ (sq * c)
    print("one row at K=2.5, D=10, b=c=spin:   v    Lam    Cov      <b,F c>   |diff|     bound")
    for v, Lam in ((2, 1.0), (4, 1.0), (4, 2.0), (8, 0.5)):
        keep = (lam > 1e-10) & (lam <= Lam)
        approx = float((bh * np.exp(-v * lam) * keep * ch).sum())
        best = min(v * np.exp(-a * 10 + 2 * (np.cosh(a) - 1) * v) for a in np.linspace(0.05, 6, 400))
        print(f"                                  {v:4.1f}  {Lam:4.2f}  {cov:.5f}  {approx:.5f}  {abs(cov-approx):.2e}  {best+np.exp(-v*Lam):.2e}")
    print("criterion: " + ("VOID" if not allok else ("ADVERSE" if worst > 1e-9 else "not adverse")) + f" (max err-bound over all cases {worst:.3e})")


if __name__ == "__main__":
    main()
