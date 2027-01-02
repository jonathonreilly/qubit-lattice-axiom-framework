#!/usr/bin/env python3
"""Row 2205. Exact checks by direct SU(2) quaternion integration (S^3 moments, rational arithmetic).
No representation theory is used here: only E[prod v_i^{n_i}] on the unit 3-sphere.
r, r1 are symbols: r = int f(W) w0 dW, r1 = int f(W) (4 w0^2 - 1)/3 dW for the normalised weight f.
"""
import sympy as sp
from itertools import product
from fractions import Fraction

def dfact(n):  # (n-1)!! for even n -> product of odd numbers below n
    out = 1
    k = n - 1
    while k > 1:
        out *= k; k -= 2
    return out

def moment(exps):
    if any(e % 2 for e in exps): return sp.Integer(0)
    n = sum(exps)
    num = 1
    for e in exps: num *= dfact(e)
    den = 1
    for k in range(n // 2): den *= (4 + 2 * k)
    return sp.Rational(num, den)

def haar(expr, *groups):
    """Integrate a polynomial over independent Haar unit quaternions; each group is a 4-tuple of symbols."""
    gens = [s for g in groups for s in g]
    P = sp.Poly(sp.expand(expr), *gens)
    tot = 0
    for mon, c in P.terms():
        m = c
        for gi in range(len(groups)):
            m *= moment(mon[4 * gi:4 * gi + 4])
            if m == 0: break
        tot += m
    return sp.simplify(sp.expand(tot))

def q(name): return sp.symbols(f'{name}0:4', real=True)
def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return (a0*b0 - a1*b1 - a2*b2 - a3*b3,
            a0*b1 + a1*b0 + a2*b3 - a3*b2,
            a0*b2 - a1*b3 + a2*b0 + a3*b1,
            a0*b3 + a1*b2 - a2*b1 + a3*b0)
def qinv(a): return (a[0], -a[1], -a[2], -a[3])
def tr(a): return 2 * a[0]
def dot4(a, b): return sum(x * y for x, y in zip(a, b))
def n2(a): return dot4(a, a)

r, r1 = sp.symbols('r r1')
ok = True
def check(name, lhs, rhs):
    global ok
    if isinstance(lhs, sp.MatrixBase):
        d = (lhs - rhs).applyfunc(lambda t: sp.simplify(sp.expand(t)))
        good = all(t == 0 for t in d)
        d = 'nonzero matrix'
    else:
        d = sp.simplify(sp.expand(lhs - rhs))
        good = (d == 0)
    ok &= good
    print(('PASS ' if good else 'FAIL ') + name + ('' if good else f'   diff={d}'))

u, v, a, b, e, x, y = q('u'), q('v'), q('a'), q('b'), q('e'), q('x'), q('y')

# T0 basic moments
check('E v0^2 = 1/4', haar(v[0]**2, v), sp.Rational(1, 4))
check('E v0^4 = 1/8', haar(v[0]**4, v), sp.Rational(1, 8))
check('E v0^2 v1^2 = 1/24', haar(v[0]**2 * v[1]**2, v), sp.Rational(1, 24))

# T1 one-link convolution with the weight truncated at spin 1 (homogenised in u):
# f1(U V^-1) = 1 + 2 r tr(UV^-1) + 3 r1 (tr(UV^-1)^2 - |u|^2)
def f1(U, V):
    t = tr(qmul(U, qinv(V)))
    return 1 + 2 * r * t + 3 * r1 * (t**2 - n2(U))
for i in range(4):
    check(f'conv linear coordinate v{i} -> r u{i}', haar(f1(u, v) * v[i], v), r * u[i])
for i in range(4):
    for j in range(i, 4):
        dl = 1 if i == j else 0
        check(f'conv quadratic v{i}v{j}', haar(f1(u, v) * v[i] * v[j], v),
              sp.Rational(dl, 4) + r1 * (u[i] * u[j] - sp.Rational(dl, 4) * n2(u)))

# T2 two loops A, B independent Haar: the two singlets of the (1/2,1/2) block and Mandelstam
cA, cB = tr(a), tr(b)
cAB = tr(qmul(a, b)); cABi = tr(qmul(a, qinv(b)))
check('Mandelstam chi(A)chi(B) = chi(AB)+chi(AB^-1)', cA * cB, cAB + cABi)
G = sp.Matrix(3, 3, lambda i, j: haar([cA*cB, cAB, cABi][i] * [cA*cB, cAB, cABi][j], a, b))
print('Gram of {chi(A)chi(B), chi(AB), chi(AB^-1)} =', G.tolist(), ' rank', G.rank())
check('<chiA chiB, chiAB> = 1/2', G[0, 1], sp.Rational(1, 2))
check('<chiAB, chiAB^-1> = -1/2 (twisted loop)', G[1, 2], -sp.Rational(1, 2))
ket0 = cAB
ket1 = (cA * cB - cAB / 2) * 2 / sp.sqrt(3)
check('<0|1> = 0', haar(sp.expand(ket0 * (cA*cB - cAB/2)), a, b), 0)
check('|1> normalised', haar(sp.expand((cA*cB - cAB/2)**2), a, b) * sp.Rational(4, 3), 1)
check('channel weight k=0 : 1/4', haar(cA*cB*ket0, a, b)**2, sp.Rational(1, 4))
check('channel weight k=1 : 3/4', haar(sp.expand(cA*cB*(cA*cB - cAB/2)), a, b)**2 * sp.Rational(4, 3), sp.Rational(3, 4))
adotb = a[1]*b[1] + a[2]*b[2] + a[3]*b[3]
check('a.b = (chi(AB^-1)-chi(AB))/4', adotb, (cABi - cAB) / 4)
check('E (a.b)^2 = 3/16', haar(adotb**2, a, b), sp.Rational(3, 16))
check('E a0 b0 (a.b) = 0', haar(a[0]*b[0]*adotb, a, b), 0)

# T3 electric step on the shared edge e, direct: psi(e') = tr(X e') tr(e'^-1 Y)
lhs = haar(f1(e, v) * tr(qmul(x, v)) * tr(qmul(qinv(v), y)), v)
rhs = r1 * tr(qmul(x, e)) * tr(qmul(qinv(e), y)) + sp.Rational(1, 2) * tr(qmul(x, y)) - r1 / 2 * tr(qmul(x, y)) * n2(e)  # = r1(...) + (1-r1)/2 tr(XY) on |e|=1
check('shared-edge step: K0[tr(Xe)tr(e^-1 Y)] = r1 tr(Xe)tr(e^-1Y) + (1-r1)/2 tr(XY)', lhs, rhs)

# T4 seam and cap factors
check('pants neck with membrane: int chi^2 (1+3 r1 chi_1) = 1+3 r1', haar(4*v[0]**2 * (1 + 3*r1*(4*v[0]**2 - 1)), v), 1 + 3*r1)
check('cap chi_1 on scalar part of the spin-1/2 block: +1', haar((4*v[0]**2 - 1) * v[0]**2, v) / haar(v[0]**2, v), 1)
check('cap chi_1 on vector part of the spin-1/2 block: -1/3', haar((4*v[0]**2 - 1) * v[3]**2, v) / haar(v[3]**2, v), -sp.Rational(1, 3))

# T5 marker h = 1 - (1/2) tr(P Q P^-1 Q^-1) = 2(|p|^2|q|^2 - (p.q)^2) = (1/2)|PQ-QP|^2
p_, q_ = q('p'), q('s')
comm = qmul(qmul(p_, q_), qmul(qinv(p_), qinv(q_)))
pv2 = p_[1]**2 + p_[2]**2 + p_[3]**2; qv2 = q_[1]**2 + q_[2]**2 + q_[3]**2
pdq = p_[1]*q_[1] + p_[2]*q_[2] + p_[3]*q_[3]
hm = n2(p_) * n2(q_) - comm[0]            # homogenised 1 - (1/2) tr (inverse = conjugate)
check('h = 2(|p|^2|q|^2 - (p.q)^2) on unit quaternions (homogeneous identity)', sp.expand(hm - 2*(pv2*qv2 - pdq**2)), 0)
d = [x1 - x2 for x1, x2 in zip(qmul(p_, q_), qmul(q_, p_))]
check('h = (1/2)|PQ-QP|^2', sp.expand(sum(t**2 for t in d) / 2), sp.expand(2 * (pv2*qv2 - pdq**2)))
check('E h = 3/4 under independent Haar', haar(2*(pv2*qv2 - pdq**2), p_, q_), sp.Rational(3, 4))

# T6 four fundamental lines on one link: Haar projector, pairings, Weingarten numbers
I = sp.I
def Vmat(w): return sp.Matrix([[w[0] + I*w[3], w[2] + I*w[1]], [-w[2] + I*w[1], w[0] - I*w[3]]])
V = Vmat(v)
idx = list(product(range(2), repeat=4))
Pm = sp.zeros(16, 16)
for A_, ia in enumerate(idx):
    for B_, ib in enumerate(idx):
        expr = V[ia[0], ib[0]] * V[ia[1], ib[1]] * V[ia[2], ib[2]] * V[ia[3], ib[3]]
        Pm[A_, B_] = haar(sp.expand(expr), v)
check('P^2 = P (4 lines)', Pm * Pm, Pm)
check('tr P = 2 singlets', Pm.trace(), 2)
eps = sp.Matrix([[0, 1], [-1, 0]])
va = sp.Matrix([eps[i, j] * eps[k, l] for (i, j, k, l) in idx])
vb = sp.Matrix([eps[i, l] * eps[j, k] for (i, j, k, l) in idx])
vc = sp.Matrix([eps[i, k] * eps[j, l] for (i, j, k, l) in idx])
check('P a = a', Pm * va, va); check('P b = b', Pm * vb, vb)
print('Gram <a|a>,<a|b>,<b|b> =', (va.T*va)[0], (va.T*vb)[0], (vb.T*vb)[0], '; Schouten a - c - b or similar:',
      [sp.simplify(sum(abs(t) for t in (va + s1*vb + s2*vc))) for s1 in (1, -1) for s2 in (1, -1)])
Gab = sp.Matrix([[(va.T*va)[0], (va.T*vb)[0]], [(vb.T*va)[0], (vb.T*vb)[0]]])
Wg = Gab.inv()
print('Weingarten (inverse Gram) =', Wg.tolist())
Prec = Wg[0, 0]*va*va.T + Wg[1, 1]*vb*vb.T + Wg[0, 1]*(va*vb.T + vb*va.T)
check('P = sum Wg |pi><sigma| over the two non-crossing pairings', Prec, Pm)
absW = Wg.applyfunc(abs); absG = Gab.applyfunc(abs)
signed_aa = (va.T * Pm * va)[0]; signed_ab = (va.T * Pm * vb)[0]
abs_aa = sum(absW[i, j] * absG[0, i] * absG[j, 0] for i in range(2) for j in range(2))
abs_ab = sum(absW[i, j] * absG[0, i] * absG[j, 1] for i in range(2) for j in range(2))
print('strand form: signed <a|P|a> =', signed_aa, ' abs =', abs_aa, ' ratio', sp.Rational(signed_aa) / abs_aa)
print('strand form: signed |<a|P|b>| =', abs(signed_ab), ' abs =', abs_ab, ' ratio', abs(signed_ab) / abs_ab)
print('abs-form junction operator |Wg| |G| eigenvalues (signed projector has eigenvalue 1):', (absW * absG).eigenvals())
print('ALL PASS' if ok else 'SOME FAIL')
