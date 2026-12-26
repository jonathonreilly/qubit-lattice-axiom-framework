s=open('attack.md',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90])
    s=s.replace(a,b)
rep("""    stay true with the same j_c. The plaquettes left out are a fraction <= 13/(3b^3) of all (D = 3).
""","""    stay true with the same j_c. The plaquettes left out are a fraction <= 13/(3b^3) of all (D = 3).
(f) Same zeros, same germ at the flat fields. Let t > 0. For every delta > 0 there are a torus, a number eta > 0 and a continuous, gauge-invariant, centre-neutral potential V' whose range and size do not depend on delta, such that
    V' >= 0; V'(U) = 0 if and only if all plaquettes are 1; V'(U) = t sum_p (1 - u_p), the full Kogut-Susskind potential, whenever all 1 - u_p are <= eta; V' has the unchanged term t(1 - u_p) for all plaquettes except the fraction
    in (e); and the gap of (s/2)(-Delta) + V' on gauge-invariant, centre-neutral functions is < delta.
""")
rep("""shares a link with 12 other plaquettes for D = 3. QED

""","""shares a link with 12 other plaquettes for D = 3. QED (e)
Proof of (f). Take j = j_c and by (e) a torus on which the gap of the Hamiltonian H'' in (e) is < delta/2. Up to a constant its scalar part is A0 = sum_x a_x, a_x = (j/2) sum_(y~x) (pi^2/4 - phi_x phi_y) >= 0. For eta > 0 let kap_x in [0,1]
be a continuous function of the numbers 1 - u of p_x and of its neighbours p_y, equal to 1 if all of them are <= eta and to 0 if one is >= 2 eta. Put
      V' = t sum_(p in e) (1 - u_p) + sum_(p left out in (e), p not a p_x) min{ t(1 - u_p), t eta } + sum_x [ (1 - kap_x)(a_x + eta) + kap_x t(1 - u_(p_x)) ].
All terms are >= 0. If V' = 0, then kap_x = 1 for all x (else the term with eta is positive), so u_(p_x) = 1, and the other terms give u_p = 1 for the other plaquettes. If all 1 - u_p <= eta, V' is the Kogut-Susskind potential. Where kap_x > 0, the
angles theta at x and its neighbours are <= arccos(1 - 2 eta), so a_x <= j D pi arccos(1 - 2 eta). So V' differs from the potential of H'' + const by at most C eta^(1/2) times the number of blocks, C independent of eta. On this fixed torus every
eigenvalue moves by at most that (min-max). Choose eta small. QED (f)

""")
i=s.index("**What Theorem 8 says.**"); j=s.index("**Remark 8.1")
s=s[:i]+"""**What Theorem 8 says.** At j = 0 the curvature does force a gap (Theorem 2 with Omega = 1: lambda_1 >= k_D). A local gauge-invariant potential of the size of the curvature energy itself, j_c = (0.39 to 0.50) g0^2 per pair of neighbours for D = 3, removes
it, at every cutoff a and every g0, while the orbit space and its metric stay exactly the same. So no lower bound on the gap follows from any combination of: the orbit space, its metric, curvature, volume element, topology and strata; the Gauss law;
the electric term; centre symmetry; locality, boundedness and reflection positivity of the potential; a unique positive vacuum; a linear potential between static charges. All of these are the same in the twin, or hold there too.
By (f) one may add: the zeros of the potential, its germ at the flat fields, and its exact form on all plaquettes but an arbitrarily small fraction. No bound gap >= c(g0) > 0, uniform in the torus, follows from those either.
The reason: the metric enters the Hamiltonian only through -Delta, and -Delta contains, as an exact tensor factor, the kinetic operator of a lattice scalar field, one component for each of a set of disjoint plaquettes. The metric does not know which
function on the orbit space is the potential. (The Kogut-Susskind potential 4/g0^2 per plaquette is much larger than g0^2 at weak coupling, so there the potential, and not the curvature, has the first word.)
What the twins do not have: translations by one lattice unit; the same term on every plaquette; and the true magnetic energy at typical fields, 1 - u_p of order g0^2, on all plaquettes. A proof of the gap has to use something of this list.
Limits of (f): eta depends on delta and on the torus and may be far below a^4, so (f) is about bounds whose constants depend on g0 and on the germ of V; it is not a continuum theory with the classical limit F^2. In (e) and (f) nothing is said about the
infinite volume at fixed eta, and (e) does not say that the Kogut-Susskind factor has one vacuum in infinite volume.
On file already: drafts/stress.md (Theorems T, T2, T3; appendix A.4, remark 2, mentions one-component models at their critical point) has gapless or two-phase twins for Euclidean lattice weights. They change the coupling between time slices, that is the
kinetic operator and so the metric; the question about the orbit space is not answered by them. New here: the same metric exactly, a proof that the vacuum is unique at the massless point, and the size g0^2 of the potential that is needed.

"""+s[j:]
k=s.index("-"*100)
s=s[:k].rstrip("\n")+"\n"+"""- [B6] Objection to my own theorem: "of course the gap can go if the magnetic energy is dropped". Part (f) added: the zeros of the potential and its germ at the flat fields can be kept as well (perturbation in sup norm on a fixed torus).
  Construction tested numerically (GUIDE, scripts/check_germ.py). Limits of (f) written next to it. Small potentials: Yarotsky's theorem (math-ph/0412040) should give that the gap survives for j << s; abstract read only, not used.
"""+"\n"+s[k:]
open('attack.md','w',encoding='utf-8').write(s)
