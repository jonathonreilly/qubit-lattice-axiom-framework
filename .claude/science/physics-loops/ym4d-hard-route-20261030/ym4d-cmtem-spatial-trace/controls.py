"""Row 2319 numerical guides (never proof steps).

Part H: harmonic lemma on random translation-invariant positive transfers on rings.
Part B: order-two control (antiferromagnetic transverse Ising ring, even vs odd side).
Part F: zero-momentum label realised by a local model (ferromagnetic transverse Ising ring).
Part A: analytic two-state label costs (shift average, ratio with unshifted, projected fold).

Run with: nice env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -I controls.py
"""
import math
import numpy as np
from scipy.linalg import expm, eigh

rng = np.random.default_rng(2319)
TOL = 1e-9


def rot(x, n):
    """Cyclic translation by one site of an n-bit configuration."""
    return ((x << 1) | (x >> (n - 1))) & ((1 << n) - 1)


def translation_matrix(n):
    N = 1 << n
    Tm = np.zeros((N, N))
    for x in range(N):
        Tm[rot(x, n), x] = 1.0
    return Tm


def momentum_eigs(S, Tr, n):
    """Joint eigenpairs of symmetric S and the cyclic translation (orbit basis).
    Returns list of (eigval, k, vector) with  translation f = w^k f,  w = exp(2 pi i/n)."""
    N = S.shape[0]
    w = np.exp(2j * np.pi / n)
    seen = np.zeros(N, dtype=bool)
    orbits = []
    for x in range(N):
        if seen[x]:
            continue
        orb = [x]
        seen[x] = True
        y = rot(x, n)
        while y != x:
            orb.append(y)
            seen[y] = True
            y = rot(y, n)
        orbits.append(orb)
    out = []
    for k in range(n):
        cols = []
        for orb in orbits:
            p = len(orb)
            if (k * p) % n != 0:
                continue
            v = np.zeros(N, dtype=complex)
            for s, y in enumerate(orb):
                v[y] = w ** (-k * s)
            cols.append(v / math.sqrt(p))
        if not cols:
            continue
        B = np.array(cols).T
        Sk = B.conj().T @ S @ B
        Sk = (Sk + Sk.conj().T) / 2
        ev, V = np.linalg.eigh(Sk)
        for i in range(len(cols)):
            out.append((ev[i].real, k, B @ V[:, i]))
    return out


def harmonic_check(S, n, Tr, Jcap=12, label=""):
    """S symmetric, nonnegative entries, PSD, commutes with Tr; normalised top eigenvalue 1."""
    ev, V = eigh(S)
    lam = ev[-1]
    S = S / lam
    psi = np.abs(V[:, -1])
    pi = psi ** 2
    trace = np.trace(S)
    pairs = momentum_eigs(S, Tr, n)
    # Markov kernel in L^2(pi): P(x,y) = S(x,y) psi(y)/psi(x); <f,Pg>_pi = sum psi f* S psi g
    def form(f, g):
        return np.vdot(psi * f, S @ (psi * g))
    worst_rq = np.inf
    worst_tr = np.inf
    worst_orth = 0.0
    checked = 0
    for (v, k, phi) in pairs:
        if k == 0:
            continue
        o = n // math.gcd(n, k)
        J = min(o - 1, Jcap)
        u = phi / psi
        u = u / math.sqrt(np.sum(pi * np.abs(u) ** 2))
        ws = []
        for j in range(1, J + 1):
            wj = np.abs(u) * np.exp(1j * j * np.angle(u))
            ws.append(wj)
        rq = [form(wj, wj).real for wj in ws]
        for j, q in enumerate(rq, start=1):
            worst_rq = min(worst_rq, q - (1 - j * j * (1 - v)))
        G = np.array([[np.vdot(np.sqrt(pi) * a, np.sqrt(pi) * b) for b in ws] for a in ws])
        worst_orth = max(worst_orth, np.max(np.abs(G - np.eye(J))))
        worst_tr = min(worst_tr, (trace - 1) - sum(rq))
        checked += 1
    print(f"  {label}: n={n} trace={trace:.6f} nonzero-momentum eigvecs checked={checked} "
          f"min[RQ-(1-j^2(1-v))]={worst_rq:.3e} min[(Tr-1)-sum RQ]={worst_tr:.3e} "
          f"max|Gram-I|={worst_orth:.3e}")
    ok = worst_rq > -TOL and worst_tr > -TOL and worst_orth < 1e-8
    return ok


def random_ti_transfer(n, density=0.3):
    N = 1 << n
    Tr = translation_matrix(n)
    B = rng.random((N, N)) * (rng.random((N, N)) < density)
    B = (B + B.T) / 2
    A = np.zeros((N, N))
    P = np.eye(N)
    for s in range(n):
        A += P @ B @ P.T
        P = Tr @ P
    A /= n
    A += 0.05 * np.eye(N)
    return A @ A, Tr


def tfim(n, Jz, h):
    """H = Jz sum Z_i Z_{i+1} - h sum X_i on a ring (computational basis)."""
    N = 1 << n
    H = np.zeros((N, N))
    for x in range(N):
        e = 0.0
        for i in range(n):
            zi = 1 - 2 * ((x >> i) & 1)
            zj = 1 - 2 * ((x >> ((i + 1) % n)) & 1)
            e += Jz * zi * zj
        H[x, x] = e
        for i in range(n):
            H[x ^ (1 << i), x] -= h
    return H


def part_H():
    print("Part H: harmonic lemma on random positive translation-invariant transfers")
    allok = True
    for n in (5, 6, 7, 8, 9):
        for rep in range(2):
            S, Tr = random_ti_transfer(n)
            allok &= harmonic_check(S, n, Tr, label=f"random rep{rep}")
    for n in (7, 8, 9):
        for (Jz, h, t) in ((1.0, 0.6, 1.0), (-1.0, 0.8, 2.0)):
            H = tfim(n, Jz, h)
            S = expm(-t * H)
            Tr = translation_matrix(n)
            allok &= harmonic_check(S, n, Tr, label=f"TFIM Jz={Jz} h={h} t={t}")
    print("Part H verdict:", "PASS (no violation)" if allok else "FAIL")
    return allok


def spectrum_by_momentum(S, n):
    Tr = translation_matrix(n)
    pairs = momentum_eigs(S, Tr, n)
    lam = max(p[0] for p in pairs)
    return lam, pairs


def part_B():
    print("Part B: order-two control, antiferromagnetic ring H = sum ZZ - h sum X, h=0.3, time t=n")
    h = 0.3
    for n in (6, 8, 10, 5, 7, 9, 11):
        H = tfim(n, 1.0, h)
        S1 = expm(-H)
        lam, pairs = spectrum_by_momentum(S1, n)
        vals = [(p[0] / lam, p[1]) for p in pairs]
        trace_n = sum(x ** n for x, _ in vals)
        vmax_nonzero = {}
        for x, k in vals:
            if k == 0:
                continue
            o = n // math.gcd(n, k)
            vmax_nonzero[o] = max(vmax_nonzero.get(o, 0.0), x ** n)
        top0 = sorted([x ** n for x, k in vals if k == 0], reverse=True)[1]
        s = ", ".join(f"order {o}: {vmax_nonzero[o]:.6f}" for o in sorted(vmax_nonzero))
        print(f"  n={n:2d} Tr[(T/lam)^n]={trace_n:.6f} second zero-momentum v={top0:.6f} "
              f"max v per order: {s}")
        if n % 2 == 0:
            v2 = vmax_nonzero[2]
            print(f"      order-two harmonic bound 1-v >= (1+1-Tr)/1 = {2 - trace_n:.6f}; actual 1-v = {1 - v2:.3e}")


def part_F():
    print("Part F: zero-momentum label in a local model, ferromagnetic ring H = -sum ZZ - h sum X, h=0.3")
    h = 0.3
    for n in (5, 7, 9, 11):
        H = tfim(n, -1.0, h)
        S1 = expm(-H)
        lam, pairs = spectrum_by_momentum(S1, n)
        vals = [(p[0] / lam, p[1]) for p in pairs]
        trace_n = sum(x ** n for x, _ in vals)
        zero = sorted([x for x, k in vals if k == 0], reverse=True)
        nonzero = max(x for x, k in vals if k != 0)
        for m in (2, 4):
            z0 = sum(x ** (m * n) for x, k in vals if k == 0)
            zfull = sum(x ** (m * n) for x, k in vals)
            z0_2 = sum(x ** (2 * m * n) for x, k in vals if k == 0)
            print(f"  n={n:2d} m={m} Tr[(T/lam)^n]={trace_n:.5f} v1(k=0)^n={zero[1]**n:.6f} "
                  f"max v(k!=0)^n={nonzero**n:.3e} z0(mn)-1={z0-1:.6f} "
                  f"z0/z(mn)={z0/zfull:.6f} fold0={z0**2/z0_2:.6f}")


def part_A():
    print("Part A: two-state translation-invariant label U_d = Pi + exp(-1/d^2)(I-Pi), analytic")
    for m in (2, 4, 16):
        for d in (9, 129, 2049, 32769):
            x = math.exp(-m / d)
            shift_avg = 1 + x            # factor multiplying z_0(md)
            ratio = 1.0                  # Tr(tau_x T^t)/Tr(T^t): label factor cancels
            fold = (1 + x) ** 2 / (1 + x * x)
            print(f"  m={m:2d} d={d:6d}: label factor in z_0(md) = {shift_avg:.8f} "
                  f"(excess >= {x:.8f}); in shifted/unshifted ratio = {ratio:.1f}; "
                  f"in projected fold = {fold:.8f}")


if __name__ == "__main__":
    okH = part_H()
    part_B()
    part_F()
    part_A()
    print("overall harmonic-lemma guide:", "PASS" if okH else "FAIL")
