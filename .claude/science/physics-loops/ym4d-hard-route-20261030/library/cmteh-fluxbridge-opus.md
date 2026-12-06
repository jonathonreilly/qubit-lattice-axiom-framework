# Row 2257: slab wall charge to torus electric-flux suppression (Opus probe)

Status: complete (see RESULT at the end).

Lane: Claude Opus 5.5, laptop subagent, 2026-12-05, FINISH row 2257 (committee Phase H probe).
Research text. It grants no status. No other model has read it.

## 0. GUIDE criteria (fixed in writing before any computation was run or read)

Notation: u = I_2(beta)/I_1(beta) = beta/4 (1 + O(beta^2)), the spin-1/2 plaquette weight.
Deficits: D_tor(z) = 1 - Z^z(P^4)/Z^0(P^4); D_half(d,n) = 1 - F_d(-1)/F_d(1) (= 2 p_half if section 1 holds);
D_H(d,n) = (n/d) H(d,n;beta).

- G1. At leading order in u (beta -> 0 at fixed P, d, n), compute the leading term of max_z D_tor,
  of D_half and of D_H: the power of u and the prefactor (a polynomial in P).
- G2. (B) is CONSISTENT at strong coupling if, for k = 2, some slab with d, n in [P/2, 2P] has
  (power of u in the slab term) <= (power of u in the torus term), and in case of equality the ratio of
  prefactors torus/slab is at most 3. Checked separately for D_half and for D_H.
- G3. ROOM TO SPARE (T1) means: some admissible slab (k = 2) has a strictly smaller power of u than the
  torus term for every P >= 4, so the ratio torus/slab tends to 0 as beta -> 0 and as P -> infinity at
  fixed small beta. Failure of G2 for every admissible slab is reported as a failure of T1.
- G4. A two-dimensional SU(2) test (exactly solvable; a guide for the SU(2) step, never a proof step):
  criterion "D_tor(P^2) <= D_half(P,P)" on the grid beta in {0.1, 0.5, 1, 2, 4, 8, 16, 32},
  P in {2, 4, 8, 16, 32}; every failure is reported.

Sources read for this note (primary lines): library/cmteg-thermal-opus.md L240-290 (Example B, EF,
eta <= 7 max_z); library/cmteg-shortstep-fable.md L40-140 (Theorems 1, 2, 5); library/cmteg-exit-opus.md
section 6 (FU); library/gap-crux-fp.md L360-440 (Identity L, Proposition TW); FINISH.md L72 (yardstick);
library/cmteg-litcrossover-luna.md (citations only). Kanazawa arXiv:0808.3442v3 html: Theorem 1 eq. (4) and
Theorem 2 eqs. (26)-(27), read through a web-fetch summary of the first 100k characters (not read line by
line by me).

Conventions. T is the Wilson transfer matrix in the time direction t on the gauge-invariant L^2 space of a
spatial slice (Z/n)^3; T >= 0 (Osterwalder-Seiler; CITED as used in row 2239). C_i (i = 1,2,3) is the centre
flip: multiply by -1 every direction-i link of the slice that crosses the plane x_i = n - 1/2. c_i also
denotes the slice configuration "all links 1 except those links equal -1" (a flat connection with holonomy
-1 around cycle i). T^d(u, v) is the (continuous, positive) kernel of T^d. P_+- = (1 +- C_1)/2.

## 1. The slab centre twist: verdict

**Identity 1 (PROVED, given Theorem 2 of row 2235 for the last inequality only).**

    F_d(-1)/F_d(1) = 1 - 2 p_half,     2 p_half <= 2(1 - p_0) <= 2 (n/d) H(d,n;beta).

The brief's chain is right, with one correction of emphasis: the slab centre-twist DEFICIT
D_half := 1 - F_d(-1)/F_d(1) equals 2 p_half, not p_half. So D_half <= 2 (n/d) H.
Sharper (same proof): (n/d) H = (4/3) sum_j j(j+1) p_j >= p_half + (8/3) p_int>0, so
D_half <= 2 (n/d) H - (16/3) p_int>0.

*Proof.* F_d = sum_j a_j chi_j converges absolutely (sum a_j d_j = F_d(1) < infinity, |chi_j| <= d_j), so it
may be evaluated at -1: chi_j(-1) = sum_m (-1)^{2m} = (-1)^{2j} d_j. Hence F_d(-1) = sum_j (-1)^{2j} a_j d_j
= F_d(1)(sum_{j int} p_j - sum_{j half} p_j) = F_d(1)(1 - 2 p_half). With a_j >= 0 (Theorem 2),
p_half <= 1 - p_0 because p_0 is one of the integer terms; 1 - p_0 <= (n/d)H is Theorem 2. For the
sharper form use j(j+1) >= 3/4 (half-integer j) and >= 2 (integer j >= 1). QED

**Identity 2 (transfer-matrix form; PROVED, independent of Theorem 2).** Let the slab walls be flat.

    F_d(-1)/F_d(1) = T^d(c_1, 1)/T^d(1, 1),    D_half = 2 <delta_1, P_- T^d delta_1> / <delta_1, T^d delta_1> >= 0.

*Proof.* By Theorem 1 (seam form; its proof was re-read and is a change of Haar variables), F_d(-1) is the
slab integral whose bottom wall is the flat slice c_1 (seam links -1) and whose top wall is 1. The slab weight
counts only plaquettes with a free link; the wall plaquettes are all equal to 1 for both c_1 and 1, so the
slab integral equals the transfer kernel T^d(c_1, 1) times a constant that is the same for c_1 and 1.
Next, C_1 maps configurations to configurations, preserves Haar measure, and maps every plaquette to itself
(each plaquette contains 0 or 2 flipped links), so T^d(c_1 u, c_1 v) = T^d(u, v) and
T^d(c_1, 1) = <C_1 a, a> with a = T^{d/2}(., 1) (Cauchy-Schwarz form of the kernel, T^{d/2} >= 0 commuting
with C_1). Then <a,a> - <C_1 a, a> = 2 ||P_- a||^2. QED

*Reading.* The seam -1 at the bottom wall is the sheet S of (t,1)-plaquettes in layer [0,1] at the x_1-seam,
spanning x_2, x_3: the same sheet that C_1 inserts into the torus trace Tr(C_1 T^n). So the slab twist is the
electric twist z = e_1 of the torus, in a box whose time direction has flat (Dirichlet) walls at both ends.
Two further exact facts follow from the Markov property (row 2078 Theorem 3.2, checked in row 2082):

**Identity 3 (PROVED).** On the torus (Z/P)^4 condition on the spatial slice at t = 0 (and, for m | P, on the
slices t = 0, P/m, ..., (m-1)P/m). If every conditioned slice equals 1, the conditioned torus is the product of
m slabs of height P/m with flat walls and cross-section (Z/P)^3, and the twisted/untwisted ratio of the
conditioned measures (sheet S in layer [0,1]) is F_{P/m}(-1)/F_{P/m}(1) with n = P.
Without conditioning, Z^{e_1}/Z^0 = E_mu[ rho(w) ], rho(w) := T^P(c_1 w, w)/T^P(w, w), mu(dw) proportional to
T^P(w,w) dw (the torus law of the slice).
*Proof.* After conditioning, every plaquette of the slices has no free link and is constant; every other
plaquette has a free link and lies in exactly one of the m slabs. The twist sheet lies in the first slab.
The second statement is Z^z = integral of T^P(c_1 w, w) dw, the trace written as an integral of the kernel. QED

So (B) is a statement that conditioning a time slice to be flat does not decrease the odd-flux fraction.
That is a correlation inequality; section 3 proves it for Abelian groups and section 4 isolates it for SU(2).

## 2. GUIDE at strong coupling (criteria of section 0; computed after they were written)

Leading orders (beta -> 0 at fixed sizes; character expansion; surfaces of spin 1/2 carry u per plaquette and
d^{Euler characteristic}, boundary loops on a fixed wall carry the wall character):

- Torus, twist z: Z^0 - Z^z is carried by closed spin-1/2 sheets with odd intersection with the twist sheets,
  i.e. flat (t,i)-tori for i in z, area P^2, Euler characteristic 0, P^2 positions each.
  D_tor(z) = 2 |z| P^2 u^{P^2} (1 + o(1)); max_z D_tor = 6 P^2 u^{P^2}.
- Slab, half-integer charge: the boundary on the twisted wall must wind x_1 an odd number of times, so the
  surface reaches the far wall; minimum area nd (a column, n^2 positions), weight 2 u^{nd} chi_{1/2}(g)
  (Theorem 5 of row 2235 gives the same column weight 2^{1-nd} b_{1/2}^{nd}). So p_{1/2} = 4 n^2 u^{nd} and
  D_half = 8 n^2 u^{nd} (1 + o(1)), every d >= 1.
- Stiffness: D_H = (n/d)H = 16 n^2 u^{3n} (d >= 4; row 2235 Theorem 5, integer charge j = 1 from the U-strip);
  D_H = 4 n^2 u^{nd} for d = 1, 2.

Results against the criteria:
- G2, D_half form, n = d = P: same power u^{P^2}; prefactor ratio max_z D_tor / D_half = 6/8 = 3/4 <= 3. PASS.
  (Single direction: 2/8 = 1/4.)
- G2/G3, D_half form, n = P, d = P/2: slab power P^2/2 < P^2. PASS with room u^{P^2/2}.
- G2/G3, D_H form, n = d = P >= 4: slab power 3P < P^2. PASS with room u^{P^2 - 3P}.
- Next order (ARGUED, not computed): near a flat wall a bump of the column costs u^3 instead of u^4 (the face
  in the wall is absent), so the walls ENHANCE D_half by about exp(+c u^3 n). This is the direction that the
  Abelian theorem of section 3 predicts (flat walls increase the odd-flux fraction).
- G4 (2D SU(2), exact character sums, script cmteh-fluxbridge-opus/g4_2d.py, output g4_2d.out): 0 failures on
  the 40-point grid. D_tor/D_half -> 1/4 at small beta or large P (the same 1/4 as in 4D at leading order),
  maximum 0.834 at beta = 32, P = 2. In 2D the pinned ratio rho(h) is minimal at the flat pin h = 1 on all four
  tested (beta, P), and the K-path ratio of section 4 is non-increasing in K. GUIDE only.

T1 verdict: (B) is consistent at strong coupling with room to spare, including the powers of P. GUESSED level
for the o(1) terms; this is not a KP proof.

## 3. The bridge for Abelian groups (Z_2 and U(1)): PROVED

**Theorem A.** Let G = Z_2 or U(1) (links e^{i theta}, Re U_p = cos theta_p), beta >= 0, P >= 3, m a divisor of
P, d = P/m, n = P. Let Z^z (z in Z_2^3) be the torus partition functions with the centre element -1 inserted
on the sheets S_z (Re U_p -> -Re U_p for p in S_z), and F_d the slab function (U(1): F_d(e^{i phi})). Then

    max_{z != 0} (1 - Z^z/Z^0) <= 3 (1 - F_d(-1)/F_d(1)),

and for U(1) moreover <= 6 (n/d) H(d, n; beta). The constants are absolute; nothing depends on beta, P or a
mesh. With m = 1 this is (B) with k = 1, C = 3 in the slab-deficit form.

*Step 1 (Lemma S, flux subadditivity; PROVED for any compact G with centre containing -1 and T >= 0, SU(2)
included).* 1 - Z^z/Z^0 <= sum_{i in z} (1 - Z^{e_i}/Z^0).
Proof. The C_i commute with each other and with T. Let P_e (e in Z_2^3) be their joint spectral projections.
omega_e := Tr(P_e T^P)/Tr T^P = Tr(T^{P/2} P_e T^{P/2})/Tr T^P >= 0, sum_e omega_e = 1, and
1 - Z^z/Z^0 = sum_e omega_e (1 - (-1)^{e.z}) = 2 sum_e omega_e [e.z odd]. The pointwise inequality
[e.z odd] <= sum_{i in z} [e_i = 1 and z_i = 1] (Lean, section 6) gives the claim.
By the lattice symmetry that permutes spatial axes (it maps the slab family to itself), it is enough to treat
z = e_1; max_z <= 3 (1 - Z^{e_1}/Z^0).

*Step 2 (Ginibre's comparison inequality; PROVED here, following Ginibre 1970, CMP 16, which I recall and did
not re-read).* On T^N with Haar measure let C be the set of functions cos(A.theta), A in Z^N.
(i) For f_1, ..., f_r in C and signs s_i, I := integral over T^N x T^N of prod_i (f_i(x) + s_i f_i(y)) >= 0.
Proof. Under (x, y) -> (x + pi e_k, y + pi e_k) the integrand is multiplied by (-1)^{sum_i A_{i,k}}; if this is
-1 for some k, I = 0. Otherwise the integrand is a function of phi = x + y and psi = x - y (mod 2 pi), and the
map (x,y) -> (phi, psi) is a surjective homomorphism of T^{2N}, so it pushes Haar to Haar. With lifts to R^N,
cos a + cos b = 2 cos((a+b)/2) cos((a-b)/2) and cos a - cos b = -2 sin((a+b)/2) sin((a-b)/2). So the integrand
is (-2)^{q} 2^{r-q} Gamma(phi) Gamma(psi), q = number of minus signs, Gamma(phi) = prod_i g_i(A_i.phi/2) with
g_i = cos or sin. Gamma is 2 pi-periodic because each column sum of A is even. psi -> -psi changes
Gamma(psi) by (-1)^q, so the integral of Gamma vanishes when q is odd. When q is even, I = 2^r (int Gamma)^2 >= 0.
For Z_2 (theta in {0, pi}) the same holds with the substitution y = x tau: prod_i (sigma^{A_i}(x) + s_i
sigma^{A_i}(y)) = sigma^{sum A_i}(x) prod_i (1 + s_i tau^{A_i}), and both sums are >= 0.
(ii) Let J_A >= 0 and |J'_A| <= J_A (finitely many A), mu_J proportional to exp(sum_A J_A cos(A.theta)).
Then for f in C: <f>_J >= |<f>_{J'}|.
Proof. Z_J Z_J' (<f>_J -+ <f>_J') = double integral of (f(x) -+ f(y)) exp(sum_A [((J_A + J'_A)/2)(f_A(x) + f_A(y))
+ ((J_A - J'_A)/2)(f_A(x) - f_A(y))]). Both coefficients are >= 0; expand the exponential in absolutely
convergent power series; every term is a non-negative multiple of an integral as in (i). QED

*Step 3 (the K-path).* Let O(w) = sum over spatial plaquettes p of the conditioned slices of cos theta_p, plus
(U(1) only) sum over all straight lines L of these slices of cos(2 theta_L) (theta_L the holonomy). Every term
is in C. Put Z^z_K, Z^0_K = the torus integrals with the extra weight exp(K O). The untwisted couplings are
J = (beta on every plaquette, K on every O-term), all >= 0; the twisted ones J' differ only on S (-beta), so
|J'| = J. By Step 2 (ii), d/dK log(Z^{e_1}_K/Z^0_K) = <O>^{e_1}_K - <O>^0_K <= 0. So Z^{e_1}_K/Z^0_K is
non-increasing in K.

*Step 4 (the limit K -> infinity).* Z^z_K = integral of e^{K O(w)} k^z(w) dw over the conditioned slices, with
k^z, k^0 continuous and k^0 > 0 (integrals of positive continuous weights over a compact space). The maximum
set A of O is the set of slices that are flat with holonomies in {1, -1}^3 (for Z_2 every flat slice). On A,
g := k^{e_1}/k^0 is constant: a flat slice with holonomies (-1)^a is gauge equivalent to the seam
configuration c^a; k^z and k^0 are invariant under slice gauge transformations (Haar invariance of the
integrated links; the twist is central); and the global map "flip every link that crosses the plane
x_i = P - 1/2, for each i with a_i = 1, at every t" preserves both weights and sends c^a to 1. So g = g(1) on A,
and g(1) = F_d(-1)/F_d(1) by Identity 3. Laplace: for eps > 0 take an open U containing A with |g - g(1)| < eps
on U; O <= max O - delta off U; the set {O > max O - delta/2} is open and non-empty, so it has positive Haar
measure; hence the weight off U is O(e^{-K delta/2}) relative to the total, and Z^{e_1}_K/Z^0_K -> g(1).
For Z_2 the slice space is finite and the limit is immediate.

*Step 5.* Steps 3-4 give 1 - Z^{e_1}/Z^0 <= 1 - F_d(-1)/F_d(1); Step 1 gives the factor 3. For U(1),
F_d(e^{i phi}) = sum_k c_k e^{ik phi} with c_k >= 0 and (n/d) H = sum_k k^2 pi_k (row 2235 Theorem 2 and its
Remark 2; NOT re-proved here), so 1 - F_d(-1)/F_d(1) = 2 sum_{k odd} pi_k <= 2 (n/d) H. QED

## 4. SU(2): the exact first unproved step

Steps 1, 3 (as a reduction), 4 and 5 hold for SU(2) verbatim, with the O-terms Re U_p for the slice plaquettes
and chi_1(U_L) = |tr U_L|^2 - 1 for the straight slice lines L (centre-blind; maximal exactly at U_L = +-1), and
Identity 1 in place of the U(1) character fact. Only Step 2 fails: the change of variables
(x, y) -> (x + y, x - y) is a homomorphism only for an Abelian group, and no Ginibre inequality is known for the
SU(2) character cone. **This is the one step that uses (here: is blocked by) the non-Abelian structure.**

So for SU(2), (B) with C = 3, k = 1, uniformly in beta and P, follows from either of:

(G-SU2) [differential form] For every K >= 0 and every term O_q of O,
        <O_q>^{e_1}_K <= <O_q>^0_K   on the K-modified torus (Z/P)^4.
        Equivalently, with the flux-sector averages O_+- = Tr(P_+- e^{KO} O T^P)/Tr(P_+- e^{KO} T^P)
        (O commutes with C_1): O_- >= O_+ (the odd-flux sector is at least as ordered on the slice).
        [Derivation: <O>^z - <O>^0 = 2x (O_+ - O_-)/(1 - x^2), x = Z_-/Z_+.]

(FU-B)  [integrated form, the first unproved step exactly] For the SU(2) Wilson measure on (Z/P)^4,
        every beta >= 0 and some divisor m of P (m <= k):
            E_mu[ T^P(c_1 w, w)/T^P(w, w) ] >= F_{P/m}(-1)/F_{P/m}(1),
        mu the torus law of the slice(s). By Identity 3 the left side is Z^{e_1}/Z^0, so (FU-B) with m is
        exactly (B) with C = 1 for one twist direction; Lemma S then gives max_z with C = 3, and Identity 1
        gives the D_H form with C = 6.

Evidence (GUIDE only): leading strong coupling (section 2: ratio 1/4); the sign of the first correction
(flat walls enhance the column); 2D SU(2) exact sums (no failure on 40 points; pinned ratio minimal at the
flat pin; K-path monotone). A pointwise sufficient form, rho_P(w) >= rho_P(1) for all w, holds at leading
strong-coupling order (it reduces to |chi_{1/2}(L_y(w))| <= 2).

No counterexample was found. Not K1. The obstruction is not a model: it is a missing correlation inequality.

Tools from the brief that do not give this step:
- Tomboulis-Yaffe / Kanazawa (CITED, arXiv:0808.3442v3 eq. (4), (26)-(27), read through a fetch summary):
  they bound a Wilson loop ABOVE by a power of the twist deficit (or of 1 - <F^[0]>). That is the converse
  direction: a charged correlator from the torus deficit. The paper has no upper bound on the deficit.
- Chessboard estimates bound |<prod f>| from above by disseminated products; the deficit is a difference.
  The crude route (sup over pins plus T^P(w,w) <= T^P(1,1)) loses the factor T^P(1,1)/Tr T^P, which is
  exponential in P^3, and cannot beat a slab deficit of size e^{-sigma P^2}. Not pursued further.
- Proposition TW (gap-crux-fp.md) gives the pin-uniform bound only for beta < 1/6.
- Z_2 x SO(3) splitting: given the SO(3) links, the Z_2 system has couplings beta Re U~_p of both signs
  (frustration = SO(3) monopoles), so the Z_2 Ginibre step does not apply, and conditioning also moves the
  SO(3) law. This is where the non-Abelian structure enters a second time.

## 5. Tests

T1 (strong coupling). Section 2: PASS with room (D_half at d = P/2: room u^{-P^2/2}; D_H: room u^{-(P^2-3P)};
at n = d = P the leading ratio is 3/4 for max_z and 1/4 for one direction). GUIDE, not a KP proof.

T2 (compact U(1), Coulomb phase). Analogues: torus side = 2 Prob(electric flux E_1 odd) = 1 - Z^{pi}/Z^0
(the centre is all of U(1); the Z_2 subgroup gives a twist of the same kind); slab side =
2 sum_{k odd} pi_k <= 2 (n/d)H, H the U(1) one-wall stiffness (dielectric constant). Theorem A PROVES the
bridge for U(1) in both phases. It does not distinguish the phases and need not: in the Coulomb phase both
sides stay of order one (flux energy e^2 E^2/(2L) against period L; H -> 1/e_R^2 > 0, ARGUED), and the input
(n/d)H -> 0 fails there. Limit: the parity twist controls odd fluxes only; Prob(E != 0) needs general twist
angles, whose couplings cos(theta + alpha) leave Ginibre's cone. Not done.

T3 (Example B of row 2239). The proof uses: (a) the twist is a sign change of local couplings in a
configuration-space measure whose Boltzmann weight lies in a Ginibre cone; (b) the flat slice is the
K -> infinity limit of couplings from that cone (so the slab is a ferromagnetic limit of the torus). Example B
is a pair of abstract transfer matrices: it has no configuration space, no local couplings, and no flat pin.
Its torus deficit is 1 (the twisted trace is Z_0 - Z_1 = 0), while the pinned deficit at any vector of
the neutral block is 0, so the analogue of (FU-B) fails there for every neutral pin. The Wilson property that
Example B lacks is (a)+(b), and for SU(2) the missing half of (a) is exactly (G-SU2).

T4 (SU(2), short periodic time, deconfined; heuristic). The torus side stays large: the electric twist forces
a Polyakov-loop domain wall, Z^z/Z^0 ~ exp(-sigma_int L^2), deficit -> 1. The corresponding slab has its
periodic direction x_1 equal to the short time: its flat walls pin the wall Polyakov loop to +1 and, under the
twist, to -1, so F_d(-1)/F_d(1) also carries the domain-wall cost; D_half -> 1 and D_H is large. Both sides
stay large; (B) is consistent, and Theorem A's mechanism (flat walls only add order) predicts slab >= torus.
On the cubic P^4 at fixed beta and P -> infinity (zero temperature) T4 does not apply.

## 6. Lean (Mac mini, folder "/Volumes/SANDISK SSD/lean-replay/r2257")

File R2257Subadd.lean (copy in cmteh-fluxbridge-opus/). Lean (version 4.36.0, arm64-apple-darwin24.6.0,
commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release); memory free 66 percent at start.
Statement checked by the kernel (plain decide, over Nat):
  forall e1 e2 e3 z1 z2 z3 : Bool, ind((e1&&z1) xor (e2&&z2) xor (e3&&z3)) <= ind(e1&&z1) + ind(e2&&z2) + ind(e3&&z3).
This is the pointwise inequality [e.z odd] <= sum_{i in z} [e_i = 1] used in Lemma S. Output verbatim:
  'r2257_subadd' does not depend on any axioms
No other step is a finite computation. The 2D test is floating point (mpmath, 50 digits) and is a GUIDE.

## 7. Labels

- Identity 1: PROVED (last inequality GIVEN row 2235 Theorem 2, unchecked). Identity 2, 3: PROVED.
- Lemma S: PROVED for SU(2), U(1), Z_2 (finite case: Lean). Ginibre (i), (ii): PROVED here (Ginibre 1970
  recalled, not re-read). Theorem A: PROVED for Z_2; for U(1) PROVED, the H form GIVEN row 2235 Theorem 2
  Remark 2. Nothing here is checked by a second model.
- SU(2) reduction (B) <= (G-SU2), (B) <=> (FU-B) for one direction with C = 1: PROVED.
- (G-SU2), (FU-B): OPEN. Strong-coupling leading orders and the 2D test: GUIDE. Next-order wall
  enhancement, Coulomb-phase sizes, T4: ARGUED.

RESULT: The slab identity is right with deficit 1 - F_d(-1)/F_d(1) = 2 p_half <= 2(n/d)H (PROVED given row
2235 Thm 2), and the slab twist equals the torus electric twist conditioned on a flat time slice (PROVED). At
strong coupling (B) holds with room (max_z torus/slab = 3/4 at n = d = P, power u^{P^2} on both sides; slab
d = P/2 or the H form wins by u^{-P^2/2} or more; GUIDE). (B) is PROVED for Z_2 and U(1) at every beta and P
with k = 1: max_z(1 - Z^z/Z^0) <= 3(1 - F_P(-1)/F_P(1)) (<= 6(n/d)H for U(1)), via flux subadditivity
(Lean-checked case table), Ginibre's inequality along a flat-slice coupling K -> infinity, and a Laplace
limit. For SU(2) no proof and no counterexample: every step transfers except Ginibre. First unproved step,
exactly: (FU-B) E_mu[T^P(c_1 w,w)/T^P(w,w)] >= F_{P/m}(-1)/F_{P/m}(1) for the SU(2) Wilson torus slice law mu
(some fixed m), or its sufficient differential form (G-SU2): on the K-modified torus the odd-flux sector is at
least as ordered as the even sector for the slice observables Re U_p and chi_1(U_L). 2D SU(2) exact sums
support it (0 failures in 40).
