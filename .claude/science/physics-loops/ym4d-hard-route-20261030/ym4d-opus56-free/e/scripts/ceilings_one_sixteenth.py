# Ceilings from the datum F*/16 (Referee F): one fermion mode for each k in N_0^3, energies w_k = 2 pi |((k_i+1/2)/L_i)|, simple vacuum.
# (1) S(a;(ra)^3) = prod_k (1+exp(-2 pi |k+1/2| / r)) - 1.   (2) e_{m+1}(w) and the tail beyond m levels at aspect 2.
# (3) the exact lattice array  Z(L) = prod_j sum_i (2-2cos(pi (j_i+1/2)/L_i)) : symmetry, trace form and the values at finite size.
import math, itertools
def S(r, K=60):
    s = 0.0
    cut = 2 * math.pi / r
    n = int(K * r / (2 * math.pi)) + 2
    for a in range(n):
        for b in range(n):
            for c in range(n):
                e = cut * math.sqrt((a + .5) ** 2 + (b + .5) ** 2 + (c + .5) ** 2)
                if e < K:
                    s += math.log1p(math.exp(-e))
    return math.expm1(s)
print('r : S(a;(ra)^3) for F*/16')
for r in (1.0, 1.2, 4 / 3, 1.5, 5 / 3, 2.0, 2.5, 3.0, 3.5, 3.88, 4.0):
    print('  %.3f  %.5f' % (r, S(r)))
def logZ(L):                       # exact lattice array, bulk included
    s = 0.0
    for j in itertools.product(*[range(x) for x in L]):
        s += math.log(sum(2 - 2 * math.cos(math.pi * (jj + .5) / x) for jj, x in zip(j, L)))
    return s
def top(L3):                       # log of the top eigenvalue on the slice L3:  sum over j of the energies E_j, 2cosh E = 2 + sum(2-2cos)
    e = 0.0; lst = []
    for j in itertools.product(*[range(x) for x in L3]):
        c = 1 + 0.5 * sum(2 - 2 * math.cos(math.pi * (jj + .5) / x) for jj, x in zip(j, L3))
        E = math.acosh(c); e += E; lst.append(E)
    return e, lst
for t, B in ((3, (6, 6, 6)), (5, (4, 7, 3)), (4, (6, 6, 6)), (8, (12, 12, 12))):
    e, lst = top(B)
    direct = logZ((t,) + B)
    trace = t * e + sum(math.log1p(math.exp(-2 * t * E)) for E in lst)
    print(t, B, 'log Z direct %.10f  as a trace %.10f  excited sum %.5f' % (direct, trace, math.expm1(sum(math.log1p(math.exp(-2 * t * E)) for E in lst))))
print('symmetry:', logZ((3, 4, 5, 6)), logZ((6, 3, 5, 4)))
# e_{m+1}(w) at aspect 2 by the generating function of the levels: list levels up to a cut
L = 2.0
modes = sorted(2 * math.pi / L * math.sqrt((a + .5) ** 2 + (b + .5) ** 2 + (c + .5) ** 2) for a in range(9) for b in range(9) for c in range(9))
modes = [e for e in modes if e < 26]
levels = [0.0]
for e in modes:
    levels += [x + e for x in levels if x + e < 26]
levels.sort()
Z = math.exp(sum(math.log1p(math.exp(-e)) for e in modes))
w = [math.exp(-x) / Z for x in levels]
print('levels kept', len(w), 'sum of weights', sum(w))
M = 10
E = [1.0] + [0.0] * M
for x in w:
    for k in range(M, 0, -1):
        E[k] += x * E[k - 1]
for m in (1, 2, 3, 4, 8):
    print('m', m, 'e_{m+1} %.4e' % E[m + 1], 'prob. all different %.3e' % (E[m + 1] * math.factorial(m + 1)), 'tail beyond m levels %.4f' % (1 - sum(w[:m])))
