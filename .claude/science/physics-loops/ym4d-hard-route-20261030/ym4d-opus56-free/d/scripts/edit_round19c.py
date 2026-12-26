def rep(p, pairs):
    s=open(p,encoding='utf-8').read()
    for old,new,n in pairs:
        c=s.count(old)
        assert c==n, (p,c,old[:90])
        s=s.replace(old,new)
    open(p,'w',encoding='utf-8').write(s)
B='work/new/appB.md'
rep(B,[(" (Checks: (B.9), the eigenfunction, Checks: (B.9), the eigenfunction, and the decay"," (Checks: (B.9), the eigenfunction, and the decay",1)])
s=open(B,encoding='utf-8').read()
n=s.count('(B.10)'); print('occurrences of (B.10) in appB:',n)
s=s.replace('(B.10)','(B.11)')
cor = r'''
**Corollary 8.4 (the gap without centre charge; PROVED from the same two inputs).** Let C_1 (C_2) be the flip of the 1-links (2-links) that cross y_1 = -1/2 (y_2 = -1/2) modulo 2s. On the functions F it is a symmetry of om on all levels, and it defines a unitary involution on HH that commutes with H and fixes Om; C_1 C_2 = C_2 C_1. Let HH_n be the subspace of HH where C_1 = C_2 = 1. For every eta in (0,1) there is B_0(eta) such that for B >= B_0(eta), s as in Theorem 8 and every limit om of Corollary 8.2, the lowest point E_n of the spectrum of H on the orthogonal complement of Om in HH_n satisfies

  (2 - eta) pi/(2s) <= E_n <= (2 + eta) pi/(2s).     (B.10)

*Proof. The flips.* On the covering space C_1 is the central gauge transformation with si(y) = (-1)^{floor((y_1 + 1/2)/(2s))}. si is constant on the cells z + [-1/2,1/2)^4, so on every level it acts by its values at the sites, and by (R1) the kernels commute with it, as in B.9 (d): K_{m,M}(F o C_1) = (K_{m,M}F) o C_1, and the same for K^. The states <.>_N are invariant under C_1, being limits of states with this symmetry. So om(F o C_1) = om(F). C_1 maps AA_+^M to itself and commutes with tau_t and th. Hence [F]_0 -> [F o C_1]_0 is well defined and unitary on HH_0, its square is 1, and it commutes with all T_t, so with P_0 and H; and it fixes [1]. The same for C_2. HH_n is the closure of the set of the [F] with F = F o C_1 = F o C_2, because the average over the four flips is the projection onto HH_n and maps each [F] to a vector of this kind.
*From below.* For such an F the function K_{M,N}F has the same symmetry. So in the proof of (c) of Corollary 8.2 the vector on which T_3 acts lies in the neutral flip-even sector of Section 5.5. By Corollary 7.6 (a), with eta/2 in place of eta, the decay rate is at least (2 - eta/2) omega_{2s} for all N and all base sides >= 4sm, hence in the infinite base and in the limit.
*From above.* Let Zt be the argument of f in the proof of Corollary 8.3, g(z) = min(1, z^2), and F_2 = g(Zt), in AA_+^0. C_1 changes the sign of every ga(x), because the closed 1-line through x contains exactly one of the links that C_1 flips; C_2 does not act on 1-links. So Zt is odd under C_1 and even under C_2, and F_2 is neutral. Under the trial law Zt has the law of sig_N X + o(1) as before. For two standard Gaussian variables X, X' with the correlation rho, only the even Hermite components of g(sig X) are nonzero, and

  Cov(g(sig X), g(sig X')) >= rho^2 g_2^2,   g_2 = E[g(sig X) (X^2 - 1)]/2^{1/2},

 and g_2 is a continuous function of sig which is positive for sig > 0, because g(sig x) is a nondecreasing and not constant function of x^2. So Cov >= c rho^2 for the sig that occur, and rho(T)^2 >= c T^{-1} e^{-pi T} for T >= 1. The rest is as in the proof of Corollary 8.3, with m' and then B so large that the errors are small compared with K^{-1} e^{-pi (K+2)}: for v = [F_2] - om(F_2) Om, a vector in HH_n orthogonal to Om,

  c K^{-1} e^{-pi (K+2)} <= <v, e^{-tH} v> <= e^{-t E_n},   Ks <= t <= Ks + 2.

 So E_n <= (pi/s) (1 + 2/K) + (C + log K)/(K s), which is <= (2 + eta) pi/(2s) if K is large. []

*Comparison with a conjecture.* T. Misumi (arXiv:2612.00849, Section III C; 1 December 2026) conjectures for the continuum theory on R^2 x T^2 with the twist, L the side of the torus, "a positive gap at L Lam_YM << 1, with L m_gap -> pi and L m_n -> 2 pi as g(L) -> 0"; m_gap is the gap of the full spectrum, m_n the one of the centre-neutral sector. His theorems are for a fixed number of lattice sites in the thin directions, where he proves the corresponding limits omega_n and 2 omega_n and goes further (the glueball as a bound state). Here L = 2s, and g(L) -> 0 means B -> infinity: the coupling at the thin scale is B + O(log log B).
So Corollaries 7.1, 7.6, 8.3 and 8.4 prove both limits for the lattice theories of the release, uniformly in the cutoff, and for their continuum limits. The restrictions are those of this section: Theorem R and Z.minLength = 0 are taken from the release, the continuum limits are along subsequences and concern the blocked fields, and nothing is said about the bound state.
'''
mark='\n*Remarks.*\n1. *What this is.*'
assert s.count(mark)==1
s=s.replace(mark, cor+mark)
open(B,'w',encoding='utf-8').write(s)
rep('work/new/sec8.md',[('(B.10)','(B.11)',open('work/new/sec8.md',encoding='utf-8').read().count('(B.10)'))])
print('ok')
