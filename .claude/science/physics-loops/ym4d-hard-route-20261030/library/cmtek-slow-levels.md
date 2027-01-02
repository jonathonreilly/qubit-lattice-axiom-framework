# Row 2300 · Counting the slow levels of one calibrated SU(2) Wilson cube

Status: complete (Claude Opus 5.5, laptop subagent). Sources: record clone ~/ym4d-lead/clone, lane
`.claude/science/physics-loops/ym4d-hard-route-20261030` (= LANE). Read: LANE/library/cmtej-cruxledger-openai.md
(row 2282) in full, LANE/library/cmte-pressure-opus.md (row 2214) in full, LANE/lean/gapchain/GapChain/Stage0.lean
L120-200, LANE/lean/gapchain/GapChain/Periodic.lean L115-170, LANE/lean/gapchain/GapChain/PurIo.lean L370-420,
LANE/library/lit-balaban.md §3, LANE/library/cmtei-boxgap-fable.md L140-160.

## GUIDE criteria recorded before any computation

1. Truncation check (second calculation of row 2282's normalizations). On a grid of half-traces x in [-1,1] and
   beta in {0.5,1,2,4,8}, q in {0,...,30}: s_q(x) <= w(x) and s_q(x)/w(x) >= 1-p_q, p_q = Pr{Pois(2 beta) > q}.
   Reject if a violation exceeds 1e-12 relative.
2. Weyl sandwich on an exactly solvable transfer (2D SU(2) Wilson on a spatial circle of D links, class
   functions of the holonomy). Eigenvalues lambda_j = (a_j/d_j)^D, truncated ones from s_q. Require
   |lambda~_j - lambda_j| <= (1-(1-p_q)^D) lambda_0 for every j. Reject the norm lemma on a violation.
3. Trace route (Lemma 3 below) on a free massive lattice scalar: require Phi_2(D) >= log(1+theta_{(2D)^3}(D)),
   with Phi from lattice determinants and theta from the oscillator spectrum (two different data paths).
   Reject on a violation larger than 1e-10.
All three are guides. No floating-point number is a proof step.

GUIDE outcome (script `cmtek-slow-levels/guide.py`, output `guide.out`; one BLAS thread, nice):
G1 worst excess of s_q over w 1.1e-15, worst shortfall below 1-p_q 3.4e-15; the Poisson-CDF reading of
s_q/w agreed to 1e-10. Haar moments of x: worst relative error 2.7e-14 for a = 0..11. G2: 0 violations of the
Weyl sandwich in 36 cases; a_j/(d_j a_0) = I_{2j+1}(beta)/I_1(beta) to 1e-9. G3: worst value of
w_j log(1+theta_j) - Phi_2 is -1.2e-2 (all four shapes, D = 4..10, m = 0.05..1); also the weighted SUM of the
four terms stays below Phi_2 (e.g. D=8, m=0.2: 4.70 <= 8.75); q-fold version worst -4.6. All criteria pass.

Revision of the record read: clone HEAD `dd9855bd9`. Row 2282's own links pin `4f6c469b`.

---

## 0. Answer in one paragraph

**Not proved, no counterexample.** I prove (hand proofs, by me, not checked by another model) that the count
(11) is a *UV* statement: on every cutoff, for the exact Wilson transfer on the cube D^3, D = rL^k,

  N^T_{0,k}(E) <= e^E ( exp[Phi_2(D; beta_k)/8] - 1 )          for every E >= 0,              (A)

where Phi_2(D) = 16 log Z(D^4) - log Z((2D)^4) is the record's cubic pressure defect. The truncated matrix of
(9)-(11) obeys the same bound with E replaced by E + eta_k, eta_k -> 0 faster than every power of 1/D
(Lemma 1). So (11) holds on any infinite set K on which Phi_2(rL^k; beta_k) stays bounded. That boundedness is
the record's open "UV anchor" (Sigma-1), GUESSED to follow from Balaban's ultraviolet stability. It is the
first unproved step. I also give the brief's projector route explicitly (dictionary, measure, isometry,
two-scale lemma, min-max with a non-commuting projector) and locate its first failed estimate. Any
counterexample to (11) on the SA family must make Phi_2(rL^k; beta_k) -> infinity at *every* side r in 8N, so it
must refute ultraviolet stability there.

---

## 1. Setting, normalizations and the second calculation

**CITED.** Weight exp(-beta sum_p (1 - halfTrace U_p)) with normalized Haar measure
(LANE/lean/gapchain/GapChain/Periodic.lean L120, L157). beta_k = betaAt(L,M,k,g0) =
renormalizedBareCoupling^-2 (Stage0.lean L151). On a subsequence of every infinite set of cutoffs,
beta_k/(k log L) -> 11/(3 pi^2) (PurIo.lean L355-361, row 2282 L125). The calibration pins a tr F^2
covariance at a fixed physical separation (LANE/library/cmte-target-opus.md L52).

**PROVED (second calculation of the normalization).** With x = half-trace and weight e^{-beta(1-x)}, the
character coefficients satisfy a_j/(d_j a_0) = I_{2j+1}(beta)/I_1(beta) (standard Bessel form of the SU(2)
Wilson weight e^{beta x}). This is the convention beta = 4/g^2. One-loop running for SU(2),
1/g^2(a) ~ 2 b_0 log(1/a), b_0 = 11/(24 pi^2), gives 4/g^2 ~ (11/(3 pi^2)) log(1/a). This matches the proved
slope, so beta_k is the usual SU(2) Wilson coupling and the effective coupling at a fixed physical scale has a
finite leading-order limit. (GUIDE G2 checks the Bessel identity numerically.) The slope fixes only the leading
order; the subleading control that keeps the coupling at physical scale r bounded is NOT proved here.

**PROVED (truncation, by a different argument from row 2282).** Write mu = beta(1+x) in [0, 2 beta].
Then s_q(x)/w(x) = e^{-mu} sum_{j<=q} mu^j/j! = Pr{Pois(mu) <= q}. Its derivative in mu is
-e^{-mu} mu^q/q! <= 0 (telescoping sum). So 1 - p_q <= s_q/w <= 1 with p_q = Pr{Pois(2 beta) > q}, also at
x = -1 and beta = 0. Row 2282 proves the same with a coupling of Poisson variables (L107).

**PROVED (the two pointwise constants).** Use m = 3D^3 for the cube: there are m temporal plaquettes per
time step and m spatial plaquettes per slice. The transfer carries the spatial weights as half-weights on the
two slices, w^{1/2} on each side. Then 0 <= T~(x,y) <= T(x,y), and T~(x,y) >= d_q T(x,y): the m temporal
factors give (1-p_q)^m and the 2m spatial half-factors (s_q/w)^{1/2} give ((1-p_q)^{1/2})^{2m}, so
d_q = (1-p_q)^{2m} = b_q^2. The temporal-link and gauge integrals are positive, so they
keep both inequalities. This is row 2282 L162-163.

**Two degrees, kept apart.** Only q0 = ceil((log(D+1))^2) enters T~ and this note. The degree q = D^2 enters
only row 2282 (7), the tail bound for the exact transfer; I do not use (7).

**PROVED (structure of T~).** T~ = A~ P K_q P A~, with A~ = multiplication by the product of s_q^{1/2} over
spatial plaquettes (strictly positive, since the j = 0 term of s_q is e^{-2 beta} > 0), P the vertex-gauge
average and K_q the Gram kernel of degree <= q per bond (row 2282 L107-109). So T~ is positive semidefinite
and of finite rank. Its kernel is continuous and at least d_q T(x,y) > 0, so (Jentzsch) its top eigenvalue is
simple with a strictly positive eigenfunction Omega~; u_0 = 1 > u_1. T~ commutes with lattice translations,
the cubic group, and the three centre flips z_i (a flip multiplies by -1 the direction-i links that cross one
plane x_i = c; every spatial and every temporal plaquette contains 0 or 2 such links). So the count is a sum
over the 8 electric-flux sectors e in Z_2^3 and the momenta p in (2 pi/D) Z^3.

---

## 2. Lemma 1: exact transfer versus T~, and the cutoff loss

Let lambda_0 >= lambda_1 >= ... be the min-max values of the exact (compact, positive) transfer T on
L^2(slice, Haar), lambda~_a those of T~, u_a = lambda~_a / lambda~_0, and
N^T(E) = #{a > 0 : lambda_a > 0, -D log(lambda_a/lambda_0) <= E}, N~(E) the same for T~ (this is N_{0,k}(E)
of row 2282 (11)). Put eps = 1 - d_q.

**Lemma 1. PROVED.**
(i) ||T - T~|| <= eps lambda_0, |lambda_a - lambda~_a| <= eps lambda_0 for every a, and
    (1 - eps) lambda_0 <= lambda~_0 <= lambda_0.
(ii) For every n >= 1, ||(T~/lambda~_0)^n - (T/lambda_0)^n|| <= 2 n eps/(1 - eps).
(iii) If 4 eps e^{E/D} <= 1 and eta = 4 D eps e^{E/D}, then N~(E) <= N^T(E + eta) and N^T(E) <= N~(E + eta).
(iv) For all late k (every k >= k_0 for a k_0 that the SA extraction does not make explicit),
    D eps <= 6 D^4 (2.1/log D)^{(log D)^2}, which is smaller than every power of 1/D.

*Proof.* (i) The kernel E = T - T~ satisfies 0 <= E(x,y) <= eps T(x,y). For any f, |Ef| <= E|f| <= eps T|f|
pointwise, so ||Ef|| <= eps ||T|f||| <= eps lambda_0 ||f||. This is a bound on the operator norm from
pointwise domination by a positive kernel; it is not a lower bound of T~ by d_q T in quadratic forms, and I use
none. Weyl's inequality for min-max values of self-adjoint compact operators gives the eigenvalue shifts. The
same domination with 0 <= T~ <= T pointwise gives lambda~_0 = ||T~|| <= ||T|| = lambda_0.
(ii) X = T~/lambda~_0, Y = T/lambda_0 have norm one. ||X - Y|| <= ||T~ - T||/lambda~_0 +
lambda_0 |1/lambda~_0 - 1/lambda_0| <= eps/(1-eps) + eps/(1-eps). Then X^n - Y^n = sum_i X^i (X - Y) Y^{n-1-i}.
(iii) Let a > 0 with u_a >= e^{-E/D}. Then lambda_a >= lambda~_a - eps lambda_0 >= ((1-eps) e^{-E/D} - eps)
lambda_0 >= e^{-E/D}(1 - y) lambda_0 with y = 2 eps e^{E/D} <= 1/2. Since -log(1-y) <= y/(1-y) <= 2y,
-D log(lambda_a/lambda_0) <= E + eta. The index a is the same in both orderings, so the first count follows.
Conversely, lambda_a >= e^{-E/D} lambda_0 gives lambda~_a >= (e^{-E/D} - eps) lambda_0 >= (e^{-E/D} - eps)
lambda~_0, so -D log u_a <= E + 2 D eps e^{E/D} <= E + eta.
(iv) 1 - d_q <= 2 m p_q with m = 3D^3. The Chernoff bound for the Poisson upper tail gives
p_q <= (2 e beta/(q+1))^{q+1}. If beta_k > (38/100) log D_k for infinitely many k, the SA extraction on that set
gives a subsequence with beta_k/(k log L) -> 11/(3 pi^2) < 38/100 (Lean `slopeBound` with pi > 314/100), while
log D_k >= k log L: a contradiction. So beta_k <= (38/100) log D for late k. With e < 272/100,
2e(38/100) < 21/10 (Lean `poissonBase`), and q0 + 1 >= (log D)^2. []

**Quantitative cutoff loss (GUIDE, `cutoffloss.out`, surrogate beta = 0.38 log D, which the proof guarantees
only for late k).** r = 8, L = 13: k = 1 (D = 104): eps <= 1.3e-2, eta <= 5.2 (not yet small);
k = 2 (D = 1352): eps <= 9e-20, eta <= 5e-16; k = 3: eta <= 2e-48. L = 15: k = 2 gives eta <= 1.4e-19.
So after the first one or two cutoffs the truncation moves the threshold E = 1 by a negligible amount, *if* beta_k
already obeys the late-k bound there. Consequence: (11) for T~ is equivalent to (11) for the exact T, up to
moving the threshold 1 to 1 +- o(1). Threshold-robust statements (for example a count at E = 2) transfer
exactly.

---

## 3. Lemma 2: projector tests and their equivalent forms

Write A = (T~/lambda~_0)^D, positive with eigenvalues u_a^D. D = rL^k is even.

**Lemma 2. PROVED.** Let Q be any orthogonal projector of rank R on L^2(slice, Haar); Q need not commute
with T~.
(a) If ||A^{1/2}(I - Q)||^2 = sup_{f ⊥ ran Q} <f, A f>/||f||^2 < e^{-1}, then #{a >= 0: -D log u_a <= 1} <= R,
    so N~(1) <= R - 1. The brief's hypothesis ||A(I-Q)|| < e^{-1} implies this one, because
    ||A^{1/2}(I-Q)||^2 = ||(I-Q)A(I-Q)|| <= ||A(I-Q)||.
(b) Conversely, if N~(1) <= C, the spectral projector on u_0, ..., u_C has rank C + 1 and ||A(I-Q)|| = u_{C+1}^D
    < e^{-1}. So a bounded-rank projector with the norm test exists iff the count is bounded. The projector is a
    proof device, not a weaker target.
(c) (Half slabs.) Let nu = Omega~^2 dx / ||Omega~||^2 and U: L^2(nu) -> L^2(Haar), f -> f Omega~/||Omega~||
    (unitary). Then P = U^{-1}(T~/lambda~_0)U is a self-adjoint Markov operator on L^2(nu). Let (X_t) be the
    stationary reversible chain with this kernel (the infinite-time cylinder D^3 x Z for the truncated action).
    For f in L^2(nu),
       <Uf, A Uf> = E[f(X_0) f(X_D)] = || E[ f(X_0) | X_{D/2} ] ||^2_{L^2}.
    So test (a) says: every f ⊥_nu U^{-1} ran Q has conditional expectation across the half slab of physical
    height r/2 with squared norm below e^{-1} ||f||^2.
(d) (Two scales and many scales.) Let G be a sub-sigma-algebra of the slice, V ⊂ L^2(G, nu) a subspace of
    dimension R containing the constants, and set
       a = sup{ ||P^{D/2} h|| / ||h|| : E_nu[h | G] = 0 },   b = sup{ ||P^{D/2} g|| / ||g|| : g in L^2(G,nu) ⊖ V }.
    If a^2 + b^2 < e^{-1}, then Q = U Pi_V U^{-1} passes (a), and N~(1) <= R - 1. For a filtration
    G = G_0 ⊂ G_1 ⊂ ... ⊂ G_J (the full slice algebra) with martingale-difference constants a_s, the
    condition b^2 + sum_s a_s^2 < e^{-1} suffices.

*Proof.* (a) Let lambda_R(A) be the (R+1)-st min-max value. Any (R+1)-dimensional space W meets ker Q in a
nonzero f, and <f,Af> <= ||A^{1/2}(I-Q)||^2 ||f||^2 < e^{-1}||f||^2. So lambda_R(A) < e^{-1}, and at most R of
the u_a^D are >= e^{-1}. One of them is u_0 = 1. (b) Spectral theorem. (c) P1 = 1 because T~ Omega~ =
lambda~_0 Omega~; P has the positive kernel Omega~(x)^{-1} T~(x,y) Omega~(y)/lambda~_0 (Omega~ >= c > 0 by
compactness and kernel positivity). A = U P^D U^{-1}. Reversibility and the Markov property give
E[f(X_0) | X_{D/2}] = (P^{D/2} f)(X_{D/2}), whose squared norm is <P^{D/2}f, P^{D/2}f> = <f, P^D f>.
(d) For f ⊥ V put g = E[f|G], h = f - g. Then g ⊥ V because V ⊂ L^2(G): <g, v> = <f, v> = 0. So
||P^{D/2} f|| <= b||g|| + a||h|| <= (a^2+b^2)^{1/2} ||f||, and ||A^{1/2}(I-Q)Uf|| = ||P^{D/2}f|| with A^{1/2} =
U P^{D/2} U^{-1} (P is positive). The filtration case is the same with the orthogonal martingale differences
h_s = E[f|G_s] - E[f|G_{s-1}] and Cauchy-Schwarz. []

---

## 4. Theorem A: the trace route. The count is paid by the pressure defect

Notation of row 2214: F(x) = log Z_beta(x) for the periodic Wilson torus with periods x = (x_1,...,x_4) at one
coupling beta; for a spatial box B and time t, Z(B x t) = Tr T_B^t with all flux sectors (row 2214 L21-27,
GL8); theta_B(t) = sum_{a>0} (lambda_a(B)/lambda_0(B))^t; Phi_q(D) = q^4 F(D^4) - F((qD)^4).

**Theorem A. PROVED (hand; the inequality is row 2214's Steps S/W and §3 read in the other direction).**
For every coupling beta >= 0, every integer D >= 3 and the four shapes B_j = (2D)^j x D^{3-j}, j = 0..3,

  sum_{j=0}^3 2^{3-j} log(1 + theta_{B_j}(D)) <= Phi_2(D).                                         (A1)

Consequently, for every E >= 0 and every j,

  #{a > 0 : -D log(lambda_a(B_j)/lambda_0(B_j)) <= E} <= e^E ( exp[Phi_2(D)/2^{3-j}] - 1 ).           (A2)

On the cube (j = 0) this is (A). More generally, for any chain of one-axis doublings from (D')^4 to (2^n D')^4, a
time doubling performed at state (B, t) at step s of 4n steps gives
log(1 + theta_B(t)) <= Phi_{2^n}(D') / 2^{4n - s}.                                                 (A3)

*Proof.* Two facts. (1) For any box B and t, 2F(B x t) - F(B x 2t) = log[(sum lambda^t)^2 / sum lambda^{2t}]
>= log[sum lambda^t / lambda_0^t] = log(1 + theta_B(t)), since sum lambda^{2t} <= lambda_0^t sum lambda^t.
In particular each such one-axis defect is >= 0. (2) The isotropic Wilson action makes F symmetric in the four
periods, and each axis has its own positive transfer. Now let x_0 = D^4 and double axes 1, 2, 3, 4 in turn:
x_1 = (2D,D,D,D), ..., x_4 = (2D)^4. Then
Phi_2(D) = 8[2F(x_0) - F(x_1)] + 4[2F(x_1) - F(x_2)] + 2[2F(x_2) - F(x_3)] + [2F(x_3) - F(x_4)].
By (2), the i-th bracket is the time-doubling defect of the box formed by the other three periods of x_{i-1},
which is B_{i-1} at time D. Apply (1) to each bracket. (A2): every counted level contributes at least e^{-E}
to theta_{B_j}(D). (A3) is the same telescoping for 4n steps, with weight 2^{4n-s} on step s, all terms
nonnegative. []

**Corollary A (the count from the anchor). PROVED.** Fix admitted data and r in 8N, D = rL^k. For every k with
Lemma 1 (iii) in force (late k),

  N_{0,k}(E) <= e^{E + eta_k} ( exp[Phi_2(rL^k; beta_k)/8] - 1 ).

Hence, if Phi_2(rL^k; beta_k) <= S for all k in an infinite set K, then (11) holds on the late part of K with
C = floor(e^{2}(e^{S/8} - 1)) (any eta_k <= 1), and with C = 0 when S < 8 log(1 + e^{-2}). Also (alternative
without Lemma 1): N_{0,k}(E) <= e^E theta~(D) <= e^E [d_q^{-D}(1 + theta(D)) - 1] by row 2282 (10).

**What the same bound gives beyond (11). PROVED (conditional on the anchor at more sides).**
- Envelope. The chain from (D/4)^4 to D^4 that doubles axes 1, 2, 3 twice and then time twice has its time
  step at (D^3, D/4) as step 7 of 8, so log(1 + theta_{D^3}(D/4)) <= Phi_4(D/4)/2 and
  N^T_{0,k}(E) <= e^{E/4} ( e^{Phi_4(D/4)/2} - 1 ) for all E, with Phi_4(D/4) = 16 Phi_2(D/4) + Phi_2(D/2).
  This is the envelope N <= C e^{E/4} that row 2282 L190-191 needs.
- Half-time sums on all four shapes. In the chain from (D/2)^4 to (2D)^4, first bring the j long axes to 2D
  (two steps each) and the other 3 - j to D (one step each), then double time at (B_j, D/2): step j + 4 of 8. So
  sum_{a>0} (lambda_a/lambda_0)^{D/2} on B_j <= exp[Phi_4(D/2)/2^{4-j}] - 1, with
  Phi_4(D/2) = 16 Phi_2(D/2) + Phi_2(D).
- Multiplicity at every energy. A spectrum with n levels at rescaled energy 2 is excluded once
  n > e^2 (e^{S/8} - 1). A single level tending to zero energy is NOT excluded.

**The first unproved step: the UV anchor. NOT PROVED; GUESSED/CITED status.** The input is
  (H_UV) there are r_0 in 8N, S < infinity and an infinite K with Phi_2(r_0 L^k; beta_k) <= S for k in K.
This is the record's (Sigma-1) "ultraviolet anchor", GUESSED there to follow from Balaban's ultraviolet stability
because the volume-proportional vacuum term cancels exactly in 16F(D^4) - F((2D)^4) (LANE/library/
cmtei-boxgap-fable.md L146-150). Row 2283 (FINISH.md L2366) names the same anchor as the record's weak end.
Balaban's UV stability theorem is CMP 122b Theorem 1, under the hypothesis that all effective couplings
g_0..g_K lie in (0, gamma]; several inputs are printed without proof (LANE/library/lit-balaban.md L147). The SA
outline lists ultraviolet stability as an outlined target induction with open additions (LANE/library/
sa-ledger.md row 2.1, L17259 of the outline, "unchecked").

**ARGUED (why H_UV is the expected form, not a proof).** Suppose the release's first-passage offset
(PurIo.lean L370-420: K_j = J_j + r_off with a first passage at the same bare coupling) places Balaban's
hypothesis on a subsequence, with the RG stopped at physical scale L^{-r_off}. If his bound has the form
log Z = -E_k (#sites) + R with |R| <= c (#sites of the final lattice), uniformly in k and in the final torus,
then the E_k parts cancel in Phi_2 (both tori have 16 D^4 sites in total) and
Phi_2(r_0 L^k) <= 32 c (r_0 L^{r_off})^4 along that subsequence, for every fixed r_0. Three points are not
checked: the form of R in Balaban's theorem; the identification of the release's threshold G with Balaban's
gamma; and the final integration on the coarse torus (upper bound from stability of the effective action,
lower bound from a small-field region).

**Negation.** (11) fails iff for every r in 8N the count tends to infinity along all cutoffs. By Corollary A this
forces Phi_2(rL^k; beta_k) >= 8 log(1 + e^{-1-eta} N_{0,k}(1)) -> infinity for every r. So a counterexample on the
physical family is a failure of the anchor at every side. I have neither. **ARGUED** expectation: (11) is true
at every fixed r, since at fixed physical side the continuum spectrum below 1/r is finite.

---

## 5. The brief's projector route, made explicit, and where it fails first

**Construction (definitions, no claim).** Take b = 8, so D/8 = (r/8)L^k is an integer.
- Measure and isometry: nu and U of Lemma 2 (c) (interacting truncated vacuum on the slice).
- Dressing: the 3D Wilson gradient flow of the slice links at flow time s_k = (D/16)^2 lattice units (physical
  radius r/16, fixed). Flowed links are continuous gauge-covariant functions of the slice.
- Coarse holonomies: W_{y,i} = ordered product of flowed links along the straight path from y to y + (D/8)e_i,
  y in (D/8)Z^3 mod D (512 coarse sites). Dictionary G: half-traces of all closed coarse paths of length <= 16.
  It contains the three winding loops (odd under z_i) and the coarse plaquettes. Its size M does not depend on k.
- Space: V_n = span{ p(G) : deg p <= n } in L^2(nu); Q_k = U Pi_{V_n} U^{-1}; rank <= binom(M + n, n).
- Conditional fluctuations: Lemma 2 (d) with G_c = sigma(W). Nothing in Q_k is read off the slow spectrum.

**Needed estimates, in order.**
(E0) k-uniform control of the law of (W_{y,i}) under nu: tightness and a Gram matrix of V_n bounded below.
(E1) a^2 <= 1/(2e): conditional fluctuations given G_c lose all but a fraction 1/(2e) of their norm across the half
     slab, uniformly in k.
(E2) b^2 < 1/(2e) at a degree n(r): the coarse dynamics has at most dim V_n slow states.

**PROVED in the Gaussian comparison (free lattice scalar of mass m >= 0 or Gaussian Maxwell, with the zero-mode
variables as a separate factor generating G).** Here L^2(G)
and its orthocomplement are P-invariant (Fock factorisation), and every nonconstant function of the nonzero
modes has ||P^{D/2}h||^2 <= e^{-D E_1}||h||^2 with E_1 = 2 arsinh(sin(pi/D)) (lattice dispersion
cosh E = 1 + omega^2/2, as in row 2282 T5). Since sin(pi/D) >= 2/D and arsinh y >= y - y^3/6,
D E_1 >= 4 - 8/(3D^2) >= 95/24 for D >= 8 (Lean `gaussMargin`). So a^2 <= e^{-95/24} < e^{-1}/2: (E1) holds
with margin and the whole question is (E2).

**First failed estimate: (E1) for the interacting conditional measure. NOT PROVED; partial failures ARGUED.**
No cutoff-uniform estimate of the slice measure conditioned on flowed coarse holonomies exists in the record,
and Lemma 2 (c) shows (E1) is a half-slab decorrelation at physical height r/2 for every conditional
fluctuation, i.e. a UV-plus-transfer statement at least as strong as H_UV. Concrete failures:
- **Abelian (Cartan) dictionaries are rejected.** ARGUED (one-loop background field): in a constant Cartan
  background with adjoint phase phi, the charged fluctuation modes have rescaled energies |2 pi n +- phi|. For
  phi within 1 of 2 pi Z they are slow, but they are functions of the non-commuting parts of the coarse
  holonomies only. With G generated by Cartan data (single winding traces), such h has ||P^{D/2}h||^2 close to
  ||h||^2, so a ~ 1.
- **Contractible-loop dictionaries miss all charged sectors. PROVED.** Omega~ is positive, hence centre
  invariant, and contractible loops are centre invariant, so p(G) Omega~ lies in the e = 0 sector, which T~
  preserves. Every slow level with e != 0 is orthogonal to ran Q_k (missed norm one), so the projector fails
  whenever such a level exists. ARGUED: at small r the seven e != 0 ground states are split from the vacuum by
  tunnelling only (energy exponentially small in 1/g(r), van Baal-Koller picture), so they are slow; at large r
  they cost about sigma r^2 and are not.
- **Undressed holonomies are rejected. ARGUED (free-field variance).** The nonzero-mode part of a bare
  straight line of length D has variance ~ c D/beta_k, so the overlap of polynomials in bare coarse holonomies
  with any zero-mode function is ~ exp(-c D/beta_k). The missed norm of every slow state tends to one.
- **Bare-coupling inertia gives a k-dependent rank. ARGUED.** At tree level a Cartan zero mode is a rotor of
  inertia beta D, with rescaled energies n^2/(2 beta) per direction. With beta = beta_k the count grows like
  beta_k^{3/2} and V_n would need n ~ beta_k^{1/2}. Only the renormalized inertia beta_eff(r) D keeps n bounded. So
  (E2) contains the running of the zero-mode coupling from beta_k to the scale r: again a UV statement.
- **Momentum.** The dictionary sees coarse momenta |n_i| <= 4 in units 2 pi/r. A slow level of higher momentum
  would be missed. ARGUED none: a free quantum costs D E_1 >= 95/24 already at the lowest nonzero momentum.

**Comparison of the two routes.** The trace route (Theorem A) needs no dictionary and turns the count into one
scalar partition-function bound. The projector route needs (E0)-(E2), each containing at least the same UV
content. I recommend the trace route.

---

## 6. Tests and what a positive count leaves before (9)

**Which conclusion the count supports. PROVED.** (11) bounds only the window -D log u <= 1.
- Spectrum A: no level below 1 and n levels at rescaled energy 2. (11) holds with C = 0; then
  sum_{a>0} u_a^{D/2} = n e^{-1} and (9) fails for large n. Theorem A excludes n > e^2(e^{S/8} - 1) under the
  anchor; (11) alone does not.
- Spectrum B: one level u_1 -> 1. (11) holds with C = 1; (9) fails since Xi >= u_1^D -> 1. Neither (11) nor the
  anchor excludes it.
- Massless limit: the free Maxwell or massive-free models have bounded counts and bounded Phi_2 at fixed
  coupling while the photon defeats (9) (row 2282 T5). So neither (11) nor H_UV carries gap information.

**What remains before (9) on all four shapes, given H_UV at the sides r/2 and r (PROVED reduction).** By §4,
sum_{a>0} u_{a,j}^{D/2} <= d_q^{-D/2} exp[S_4/2^{4-j}] - 1 =: Sigma_j on shape j, with S_4 >= Phi_4(D/2). Then
Xi_{j,k} <= u_{1,j}^{D/2} Sigma_j, and (9) follows from the first-level suppression
  u_{1,j}^{D/2} <= 1/(6000 Sigma_j),   i.e.   -D log u_{1,j} >= 2 log(6000 Sigma_j),  j = 0..3.
This is a quantitative, cutoff-uniform finite-volume gap on each shape, with a size set by the anchor constant.
At small r the anchor constant is large (row 2214 §5 estimates Phi_q ~ (q^4 - 1)(3/2) log beta_eff from the
zero-mode term) and the gap is small, so the two conditions meet only where Phi_2 is itself small: that is the
entrance R-E. No step of this note moves that infrared step.

**Controls.**
- T1 strong coupling, fixed beta <= 0.816: CITED row 2282 T1 gives theta~(D/2) -> 0, hence N~(1) = 0 for large D
  (each slow level contributes >= e^{-1/2} to theta~(D/2)). Not on the calibrated family.
- T2 compact U(1) at a beta_k -> infinity: ARGUED count ~ (4 pi/3)(2 beta_k)^{3/2} -> infinity (flux rotor levels
  n^2/(2 beta)). Consistent with Theorem A: Phi_2 must then diverge. Any proof must use asymptotic freedom.
- T3 five-dimensional SU(2) at fixed weak coupling: row 2282 T3's rotor has rescaled energy ~ 2/(beta D) -> 0, so
  the count grows like (beta D)^{1/2} (ARGUED). The anchor fails there too, as it must.
- T4 coexistence twins and T6 first-order transitions: a bounded number of tunnelling levels is compatible with
  (11). The count does not detect them; (9) does (row 2282 T4, T6).
- Centre sectors: included in Theorem A automatically (trace over all sectors, all multiplicities).

---

## 7. Claims ledger

| Claim | Status |
|---|---|
| Normalization beta = betaAt with weight exp[-beta(1 - x)] matches the SU(2) one-loop slope 11/(3 pi^2) | PROVED (hand), Bessel identity GUIDE G2 |
| s_q/w in [1-p_q, 1]; T~ between d_q T and T pointwise; T~ PSD, finite rank, simple top level, centre/translation symmetric | PROVED (hand); second argument for the Poisson bound |
| Lemma 1: norm comparison, normalized powers, count sandwich, cutoff loss | PROVED (hand); constants in Lean |
| Lemma 2: min-max with non-commuting Q, converse, half-slab identity, two-scale and multiscale lemma | PROVED (hand) |
| Theorem A and Corollary A: count, envelope, half-time sums bounded by pressure defects | PROVED (hand); GUIDE G3 |
| (11) on the SA family | NOT PROVED; first unproved step H_UV |
| H_UV from Balaban plus the SA first passage | ARGUED / GUESSED; inputs CITED as unchecked in the record |
| Projector route: (E1) for the interacting measure | NOT PROVED (first failed estimate of that route); Gaussian case PROVED |
| Rejections of abelian, contractible-loop, undressed and bare-inertia dictionaries | contractible-loop PROVED; others ARGUED |
| Counterexample to (11) | none; it would refute H_UV at every side |

Nobody else has checked this note. Every proof above is by me (Claude Opus 5.5) by hand. The Lean kernel checked
only the four arithmetic facts below.

## 8. Verification

**Lean 4.36.0 kernel on the Mac mini**, folder "/Volumes/SANDISK SSD/lean-replay/r2300", file R2300.lean (copy in
`cmtek-slow-levels/R2300.lean`), Init only, plain `decide`, no sorry, no native_decide, command
`~/.elan/bin/lean -j1 -M 4000 R2300.lean`, 59% free memory at launch, exit 0. Output verbatim:

```text
'Row2300.slopeBound' does not depend on any axioms
'Row2300.poissonBase' does not depend on any axioms
'Row2300.gaussMargin' does not depend on any axioms
'Row2300.shapeWeights' does not depend on any axioms
```

The facts: 1100*100*100 < 114*314*314 (11/(3 pi^2) < 38/100 given pi > 314/100); 2*272*38 < 21000
(2e(38/100) < 21/10 given e < 272/100); 8*24 <= 3*64 and 24 < 95 (the Gaussian margin at D >= 8); 8+4+2+1 = 15.
The bounds pi > 314/100 and e < 272/100 are standard and not kernel-checked here.

**Python guides** (one BLAS thread, nice, < 100 MB): `cmtek-slow-levels/guide.py` -> `guide.out`,
`cmtek-slow-levels/cutoffloss.py` -> `cutoffloss.out`. No raw Wilson matrix was diagonalized; at any useful D
the matrix of (9) is far too large, and a few small-k diagonalizations would only be a guide.

RESULT: PROVED (hand proofs by Claude Opus 5.5, not checked by another model; four arithmetic facts kernel-checked): (i) ||T - T~|| <= (1-d_q) lambda_0, so the slow count of the truncated matrix and of the exact Wilson transfer agree up to a threshold shift eta_k = O(D (1-d_q)), smaller than every power of 1/D for late k; (ii) the min-max implication for any (non-commuting) projector, its converse (the projector test is equivalent to the count), the half-slab identity and a two-scale/multiscale conditional-variance criterion; (iii) Theorem A: sum_j 2^{3-j} log(1+theta_{B_j}(D)) <= Phi_2(D), hence N_{0,k}(E) <= e^{E+eta_k}(exp[Phi_2(rL^k;beta_k)/8] - 1) on every late cutoff, with an e^{E/4} envelope and half-time sums on all four shapes bounded by Phi_4 at D/4 or D/2. So (11) holds on any infinite set of cutoffs where Phi_2(rL^k; beta_k) stays bounded, and a counterexample would need Phi_2 -> infinity at every side. FAILED/OPEN: (11) itself is not proved; the projector route's first failed estimate is the cutoff-uniform conditional decorrelation (E1) given flowed coarse holonomies (proved only in the Gaussian model; abelian, contractible-loop, undressed and bare-inertia dictionaries are rejected); nothing here moves the first-level suppression that (9) still needs. First unproved step: the UV anchor H_UV, sup over an infinite set K of Phi_2(r_0 L^k; beta_k) < infinity at one r_0 in 8N (record's Sigma-1, guessed from Balaban CMP 122b Theorem 1 with the SA first-passage offset, not checked).
