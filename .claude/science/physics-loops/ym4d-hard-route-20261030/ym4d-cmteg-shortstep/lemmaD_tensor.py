# Guide check of Lemma D (row 2235) by exact tensor contraction, independent of the Haar sampling in lemmaD_haar.py
# and of the hand integration in the note.
# I(g) = Haar integral of the product of the 3n fundamental traces of the U-channel, seam link g at position n-1.
# Every link occurs exactly twice, so each link integral is a degree-2 moment. The quaternion group Q8 is a
# unitary 2-design for SU(2) on these moments (V(x)V and V(x)V* contain the trivial representation of Q8 once),
# so each link tensor is built as the average over Q8 of U^{s1} (x) U^{s2}; no integration formula is assumed.
# The design property itself is tested below against the standard formula delta*delta/2.
import numpy as np, math, sys
s0 = np.eye(2, dtype=complex)
sx = np.array([[0, 1], [1, 0]], dtype=complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.array([[1, 0], [0, -1]], dtype=complex)
Q8 = [sgn * m for sgn in (1, -1) for m in (s0, 1j * sx, 1j * sy, 1j * sz)]
def link_tensor(s1, s2):
    T = np.zeros((2, 2, 2, 2), dtype=complex)
    for U in Q8:
        A = U if s1 > 0 else U.conj().T; B = U if s2 > 0 else U.conj().T
        T += np.einsum('ij,kl->ijkl', A, B)
    return T / 8
# test of the design property on the (+,-) moment: int U_ij (U^-1)_kl = delta_il delta_jk / 2
ref = np.einsum('il,jk->ijkl', np.eye(2), np.eye(2)) / 2
assert np.allclose(link_tensor(1, -1), ref)
def I_exact(n, g):
    # traces: list of lists of (name, sign) or ('W', matrix)
    one = np.eye(2, dtype=complex); traces = []
    for a in range(n):
        b = (a + 1) % n; w = g if a == n - 1 else one
        traces.append([('W', w), (('tau', b), 1), (('lam', a), -1), (('tau', a), -1)])
        traces.append([(('lam', a), 1), (('mu', b), 1), (('lamp', a), -1), (('mu', a), -1)])
        traces.append([('W', w), (('taup', b), 1), (('lamp', a), -1), (('taup', a), -1)])
    idx = 0; occ = {}; ops = []          # ops: (sort key, tensor, index list)
    for t, tr in enumerate(traces):
        k = len(tr); ids = list(range(idx, idx + k)); idx += k
        for p, (name, sgn) in enumerate(tr):
            i, j = ids[p], ids[(p + 1) % k]
            if name == 'W': ops.append((t // 3, sgn, [i, j]))
            else: occ.setdefault(name, []).append((sgn, i, j))
    for name, lst in occ.items():
        assert len(lst) == 2, name
        (s1, i, j), (s2, k, l) = lst
        ops.append((name[1] - (0.5 if name[0] in ('tau', 'taup', 'mu') else 0.0), link_tensor(s1, s2), [i, j, k, l]))
    ops.sort(key=lambda o: o[0])
    # sequential contraction along the ring; an index is summed as soon as no later operand carries it
    cur, cur_idx = np.ones((), dtype=complex), []
    for q, (_, T, ti) in enumerate(ops):
        later = set(i for o in ops[q + 1:] for i in o[2])
        out = sorted(i for i in set(cur_idx) | set(ti) if i in later)
        m = {i: c for c, i in enumerate(sorted(set(cur_idx) | set(ti)))}   # relabel to small integers for einsum
        assert len(m) <= 52
        cur = np.einsum(cur, [m[i] for i in cur_idx], T, [m[i] for i in ti], [m[i] for i in out]); cur_idx = out
    assert cur_idx == []
    return complex(cur)
worst = 0.0
for n in (3, 4):
    for phi in (0.0, math.pi / 3, math.pi / 2, 2.0, 0.7):
        for axis in (sx, sz, (sx + sy + sz) / math.sqrt(3)):
            g = math.cos(phi) * s0 + 1j * math.sin(phi) * axis
            val = I_exact(n, g); claim = 2.0 ** (-3 * n) * (2 * math.cos(phi)) ** 2
            worst = max(worst, abs(val - claim))
            if axis is sx: print(f"n={n} phi={phi:.4f} contraction={val.real:.12e} (imag {val.imag:.1e}) claim={claim:.12e}")
print("largest |contraction - claim| over all cases:", worst)
