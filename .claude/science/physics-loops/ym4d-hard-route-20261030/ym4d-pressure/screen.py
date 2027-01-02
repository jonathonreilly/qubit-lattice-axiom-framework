# Guide only (floating point, mpmath 60 digits). Exactly solvable positive-transfer 4D models:
#  (P) independent 2D gauge planes in all six orientations, plane sum f(A)=1+N*w^A
#      (N = multiplicity of one excited character level; N=1,w=r_1 is the Z2/SU(2)-like plane)
#  (G) a global two-level spectator Z(x)=1+N*exp(-g*V)
# Products of models add F. Test (1): d_q(D)<=1/1600 => d_q(2D)<=1200 d_q(D)^2, and (2): A(2x)<=70 A(x)^2.
import itertools, mpmath as mp
mp.mp.dps = 60
def F_plane(x, N, w):
    tot = mp.mpf(0)
    for a, b in itertools.combinations(range(4), 2):
        cnt = 1
        for c in range(4):
            if c not in (a, b): cnt *= x[c]
        tot += cnt * mp.log1p(N * mp.power(w, x[a] * x[b]))
    return tot
def F_glob(x, N, g):
    V = x[0] * x[1] * x[2] * x[3]
    return mp.log1p(N * mp.e ** (-g * V))
def d(F, q, D):
    return F((D,) * 4) - F((q * D,) * 4) / mp.mpf(q) ** 4
def A(F, x):
    return 16 * F(x) - F(tuple(2 * t for t in x))
worst1 = mp.mpf(0); worst2 = mp.mpf(0); n1 = n2 = 0
for N in [1, 10, 10**3, 10**6, 10**12]:
    for w in [mp.mpf(k) / 100 for k in range(5, 100, 5)] + [mp.mpf('0.995'), mp.mpf('0.9995')]:
        for g in [None]:
            Fm = lambda x, N=N, w=w: F_plane(x, N, w)
            for D in [3, 4, 5, 6, 8]:
                for q in [2, 3, 5, 256]:
                    dd = d(Fm, q, D)
                    if 0 < dd <= mp.mpf(1) / 1600:
                        r = d(Fm, q, 2 * D) / (1200 * dd ** 2); n1 += 1
                        worst1 = max(worst1, r)
            for x in [(3, 3, 3, 3), (3, 4, 5, 6), (4, 4, 4, 8), (3, 3, 7, 9)]:
                s = A(Fm, x)
                if 0 < s <= mp.mpf(1) / 100:
                    r = A(Fm, tuple(2 * t for t in x)) / (70 * s ** 2); n2 += 1
                    worst2 = max(worst2, r)
# global spectator and product with a plane model
for N in [1, 10, 10**6, 10**12]:
    for g in [mp.mpf(10) ** (-k) for k in range(0, 8)]:
        for (Np, wp) in [(None, None), (10**3, mp.mpf('0.6'))]:
            if Np is None: Fm = lambda x, N=N, g=g: F_glob(x, N, g)
            else: Fm = lambda x, N=N, g=g, Np=Np, wp=wp: F_glob(x, N, g) + F_plane(x, Np, wp)
            for D in [3, 4, 6, 8, 16, 32]:
                for q in [2, 256]:
                    dd = d(Fm, q, D)
                    if 0 < dd <= mp.mpf(1) / 1600:
                        r = d(Fm, q, 2 * D) / (1200 * dd ** 2); n1 += 1
                        worst1 = max(worst1, r)
print("cases tested for (1):", n1, " max d(2D)/(1200 d^2) =", mp.nstr(worst1, 6))
print("cases tested for (2):", n2, " max A(2x)/(70 A^2)   =", mp.nstr(worst2, 6))
# no structural crossing: global spectator keeps d_2 >= 1/1600 for many doublings while d_2(D_w) <= log 2
g = mp.mpf(10) ** (-12); Fm = lambda x: F_glob(x, 1, g)
row = [(2 ** j, mp.nstr(d(Fm, 2, 2 ** j * 3), 4)) for j in range(0, 12)]
print("spectator N=1, g=1e-12, D=3*2^j, d_2:", row)
# degenerate level and purity: X(u)=log(1+N e^{-E u}); purity>=457/625 needs N e^{-Eu}<=25/sqrt(457)-1
print("purity slack 25/sqrt(457)-1 =", mp.nstr(25 / mp.sqrt(457) - 1, 8), "; half log(625/457) =", mp.nstr(mp.log(mp.mpf(625) / 457) / 2, 8))
# bookkeeping: smallest J with (7/10)^(2^J)/1050 <= (Q-1)/(81 Q^4) and the Hoelder version /3 with 16*(1/1600)*(7/10)^(2^J-1)
for Q in [256, 289, 2197, 4913, 28561]:
    J = next(J for J in range(1, 12) if mp.mpf('0.7') ** (2 ** J) / 1050 <= mp.mpf(Q - 1) / (81 * mp.mpf(Q) ** 4))
    Jh = next(J for J in range(1, 12) if 16 * mp.mpf('0.7') ** (2 ** J - 1) / (3 * 1600) <= mp.mpf(Q - 1) / (81 * mp.mpf(Q) ** 4))
    print("Q =", Q, " dyadic J =", J, " non-dyadic (Hoelder) k =", Jh)
