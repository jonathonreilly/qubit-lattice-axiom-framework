s=open('attack.md',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)
# --- (a): better constant 3s/16 (referee), free boxes specified
rep('("periodic", gauge lattice = torus of side bM). On L^2(C) let','("periodic", gauge lattice = torus of side bM). For a free box the gauge lattice is any finite box, with free boundary, that contains the p_x. On L^2(C) let')
rep("gauge invariant or not, H_j >= E_0 + 3s/32.","gauge invariant or not, H_j >= E_0 + 3s/16.")
rep("- sum_(v,a) K_(v,a)^2 of the four corners is >= 3/4 on such F. So int |grad_orbit F|^2 >= (3/16) int |F|^2.",
    "- sum_(v,a) K_(v,a)^2 of the four corners is >= 3/2 on such F: -1 at all four corners acts trivially on the links, so in every irreducible part (j1,...,j4) the sum j1+...+j4 is an integer, and it is not 0. So int |grad_orbit F|^2 >= (3/8) int |F|^2.")
rep("<F,H_j F> >= <rho,H_j rho> + (s/2)(3/16)|S| |F|^2 >= (E_0 + 3s/32)|F|^2","<F,H_j F> >= <rho,H_j rho> + (s/2)(3/8)|S| |F|^2 >= (E_0 + 3s/16)|F|^2")
# --- (c): which observables
rep("(c) Infinite volume. For 0 <= j <= j_c the vacuum expectation values of the time-ordered products of the phi_x converge as Lam -> Z^D (free boxes). The limit theory has a Hamiltonian H >= 0 with exactly ONE vacuum, and\n    truncated correlations of local observables tend to 0 at large separation in time or space.",
    "(c) Infinite volume. For 0 <= j <= j_c the vacuum expectation values of the time-ordered products of the phi_x converge as Lam -> Z^D (free boxes). The limit theory of the phi_x has a Hamiltonian H >= 0 with exactly ONE vacuum, and\n    truncated correlations of functions of finitely many phi_x(t_i) tend to 0 at large separation in time or space. (All other states on the links lie >= 3s/16 above the vacuum in every finite box, by (a).)")
# --- step 1: T -> infinity
rep("V_j is bounded and continuous. (Time integrals converge too: for real A, <A(0)A(t)> is convex in t on [0,T].)",
    "V_j is bounded and continuous. Time integrals of <A(0)A(t)>, A = sum f_x phi_x, converge too: for eps -> 0 at fixed T because this function is convex in t on [0,T]; for T -> infinity because it is\n<= C (exp(-t Delta_0) + exp(-(T-t) Delta_0)) for T >= 1, Delta_0 > 0 the gap of h on the finite box (expand the trace in eigenstates; <Omega,A Omega> = 0 and exp(-h/4) is trace class).")
# --- step 4 rounding, step 5 j=0, step 7 closedness
rep("= <phi_0^2> >= pi^2/12 - 1/2 = 0.32247, the value at j = 0, by (G). With (8.1): S_M(0)/|X| >= 0.32247 -","= <phi_0^2> >= pi^2/12 - 1/2 > 0.32246, the value at j = 0, by (G). With (8.1): S_M(0)/|X| >= 0.32246 -")
rep("Step 5 (at j_c correlations still decay). Let 0 < j < j_c.","Step 5 (at j_c correlations still decay). For j = 0 the sites are independent and there is nothing to show. Let 0 < j < j_c.")
rep("So m^2 <= s/chi(j) <= 2Ds(j_c - j), and m = 0 at j_c. This is (c).","So m^2 <= s/chi(j) <= 2Ds(j_c - j), and m = 0 at j_c. As the spectrum is closed, this is (c).")
# --- remark 8.1
rep("This is six independent copies of h; Theorem 8 holds with the same j_c.","This is six independent copies of h. Theorem 8 holds with the same j_c, with six copies of h in (a), with the slices c = 1 mod b\nin place of c = 0 mod b in the proof of (d), and with the fraction <= 26/b^3 in (e) and (f).")
# --- remark 8.2: G(0)
rep("give J_c with 2/D <= J_c <= 4G(0) (D = 3: 0.66 to\n1.02; E u^2 = 1/4 at J = 0)","give J_c with 2/D <= J_c <= 4 g_D, g_D = int d^Dk/(2 pi)^D 1/eps(k) (g_3 = 0.2527;\nD = 3: 0.66 to 1.02; E u^2 = 1/4 at J = 0)")
# --- corollary 2T'
rep("with n the admitted integer nearest to x xi_a(beta)","with n the integer nearest to x xi_a(beta) (beta is normalised as in the record: -log of the plaquette weight = beta (1 - (1/2)tr U) + higher order at U = 1, so beta = 2/tau + O(1))")
rep("monotonicity of (Tr T^h)^(1/h), convexity of the ground energy in a side, symmetry of Z)","monotonicity of (Tr T^h)^(1/h), convexity of log lambda_1 in a side, symmetry of Z)")
# --- what theorem 8 says: keep the lists apart
rep("the electric term; centre symmetry; locality, boundedness and reflection positivity of the potential; a unique positive vacuum; a linear potential between static charges. All of these are the same in the twin, or hold there too.\nBy (f) one may add: the zeros of the potential, its germ at the flat fields, and its exact form on all plaquettes but an arbitrarily small fraction. No bound gap >= c(g0) > 0, uniform in the torus, follows from those either.",
    "the electric term; centre symmetry; locality, boundedness and reflection positivity of the potential; a unique positive vacuum; a linear potential between static charges. All of these are the same in the twin H_j at j = j_c, or hold there too.\nA second list, for tori: the geometry together with the zeros of the potential, its germ at the flat fields, and its exact form on all plaquettes but an arbitrarily small fraction. By (f) no bound gap >= c(g0) > 0, uniform in the torus, follows from those\neither. The two lists belong to different twins: for the twins of (e) and (f) neither confinement nor one vacuum in infinite volume is shown.")
rep("infinite volume at fixed eta, and (e) does not say that the Kogut-Susskind factor has one vacuum in infinite volume.",
    "infinite volume at fixed eta, and (e) does not say that the Kogut-Susskind factor has one vacuum in infinite volume. In (c) uniqueness of the vacuum at j_c is shown for the limit of free boxes, not for limits of tori or for other boundary conditions.")
rep("GUIDE (scripts/scalar_constants.py, scripts/check_scalar_ring.py): the constants;","GUIDE (referee2-work/pimc.py, path-integral Monte Carlo of the referee on small boxes): j_c/s is about 0.42 for D = 3 and about 0.69 for D = 2, inside the proved windows.\nGUIDE (scripts/scalar_constants.py, scripts/check_scalar_ring.py): the constants;")
# --- section 1: same care
rep("One may even keep the zeros of the magnetic energy, its germ at the flat fields and its\nexact form on all but a small fraction of the plaquettes: no bound on the gap that is uniform in the volume follows.",
    "A variant on tori keeps the zeros of the magnetic energy, its germ at the flat fields and its\nexact form on all but a small fraction of the plaquettes: no bound on the gap that is uniform in the torus follows from these either (for this variant confinement and a single infinite-volume vacuum are not shown).")
# --- hostile reading
rep("Fourth: Theorem 8(f) is a statement about fixed tori; eta is not controlled quantitatively.",
    "Fourth: Theorem 8(f) is a statement about tori: for delta -> 0 the torus grows and eta -> 0. Nothing is shown at fixed eta uniformly in the volume. No single Hamiltonian is shown to have the Kogut-Susskind potential almost everywhere, confinement, one\ninfinite-volume vacuum and no gap together.")
k=s.index("-"*100)
s=s[:k].rstrip("\n")+"\n"+"""- [B9] Referee report on the second pass (for-referee-2.md; scripts and outputs in referee2-work/). Verdict: no step that fails in Theorem 2T, Corollary 2T' (given the record's Theorems 5 and 7), Theorem 8 (a) to (f) and Remark 8.2. One false
  statement: Remark 8.1 with the fraction of part (e) (six plaquettes per block leave out 26/b^3, not 13/(3b^3)). One insufficient reason: convexity in t does not control T -> infinity in step 1. Both confirmed by my own check
  (scripts/check_referee2.py) and repaired. Also taken over: the better constant 3s/16 in (a) (checked), which observables (c) is about, free boxes, j = 0, closed spectrum, wording in Corollary 2T', and the warning not to merge the properties of
  different twins. The referee did not check the record's Theorems 5 and 7, and read the infrared bound and the GHS class in secondary sources (math-ph/0610025, arXiv 2609.08980).
"""+"\n"+s[k:]
open('attack.md','w',encoding='utf-8').write(s)
print("ok")
