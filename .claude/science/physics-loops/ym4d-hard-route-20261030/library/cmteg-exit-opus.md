# Row 2241: the exit, from a small stiffness to the checked pressure entrance (Claude Opus probe)

Author: Claude Opus 5.5 (laptop subagent), 2026-12-05. Checked by no one.
Record read at ~/ym4d-lead/clone commit 4d170dc06 (LANE = .claude/science/physics-loops/ym4d-hard-route-20261030).
Files: this note; scripts and Lean in `cmteg-exit-opus/` beside it (R2241Twin.lean).

## 0. Sources read (primary lines)

| Use | File and lines | Check status on file |
|---|---|---|
| Definition of H_1w; Ad-averaging (first derivative zero); bare start for profiles in [0,b] | library/gap-p4-band-carbon.md L91-149 (Thm 3.1, 3.2) | checked by row 2082 items 1-2 (HOLDS) |
| (V/b^2) H = sum p_lm (c_l+c_m); p_d <= 2H; excited wall singlets; spectator | library/gap-exit-check-astra62.md L74-175 | row 2076 (a check) |
| Telescope Phi(N;q) = sum_r q^{3-r}[qG_r(N) - G_r(qN)], G_r = log(1+Theta(N;Sigma_r)) >= 0 | library/gap-p4-band-carbon-check-astra62.md L56-60 | row 2082 item 4 (PROVED there) |
| Contraction: Phi_2(D) <= 1/100 => d_Q(2^J D) <= (7/10)^{2^J}/1050; only input = positive rectangular trace (I1) and axis symmetry | library/cmte-contraction-opus.md L17-62, L66-79, L89-92 | row 2206 checked row 2080 (1) |
| Twin of row 1953: w = e^{-b(1-x)} + e^t e^{-Rb(1-x)}, coexistence at (b_*, t_*), positive type, RP, seed fails at every a >= 3 | library/gap-wpar-astra62.md L19-171 | row 1958 (Opus check of an astra row): HOLDS WITH CORRECTION, items 1d, PAIR, seed failure "Correct" (gap-wpar-astra62-check-opus.md L16, L65-75) |
| Twin of row 1948 and its (9) | library/gap-select-astra62.md L231-444 | row 1952: HOLDS WITH CORRECTION |
| Theorem S (seed => uniform dyadic gap) | library/gap-crux-restate.md L170-200 | rows 698/699 cited there |

## 1. The hypotheses

- (a) One number: H(N,N;beta_K) <= eps0 at N = c r L^K (homogeneous slab, flat walls as in the brief).
- (b1) All pins: the same bound for every boundary configuration on the far wall.
- (b2) Profile-uniform (the form I test hardest): for every plaquette-coupling profile beta' with values in [1, beta_K],
  H(N,N;beta') <= eps0. Here H(d,n;beta') is the brief's H with plaquette p carrying exp(beta'_p(tr U_p/2 - 1)).
- (c) Named stronger statement: (b2) together with a neutral bound, the plaquette-reading susceptibility
  chi(N) = sup_f (6N^4)^{-1} Var(sum_p f(U_p)) <= C0 on the N-torus, f ranging over class functions with |f| <= 1.

Why an induction could deliver (b2): the record's own engine is stated for profiles. The anchor-free bare start
H_1w <= b holds for every profile in [0,b] (gap-p4-band-carbon.md L110-114, checked), and the sewing identity
(Thm 3.2) is stated for any profile that is invariant under unit time shifts. A blocking step produces
non-homogeneous effective couplings, so an induction that is closed under its own output needs uniformity over
a window of profiles. Whether a homogeneous-only induction delivers (b2) is the monotonicity question (M) in
section 4. Why an induction could deliver chi: it is a second derivative of log Z in a neutral source, so it obeys
the same slab sewing as H (Thm 3.2 with a nonzero first derivative). ARGUED only; no such induction is on file.

## 2. Three lemmas

**Lemma MIX (PROVED).** Let Z(theta) = sum_sigma c_sigma Z_sigma(theta), a finite sum with c_sigma > 0 and every
Z_sigma positive and C^2 near 0. Put pi_sigma = c_sigma Z_sigma(0)/Z(0), g_sigma = (log Z_sigma)'(0) and
h_sigma = -(log Z_sigma)''(0). Then

    -(log Z)''(0) = sum_sigma pi_sigma h_sigma - Var_pi(g)  <=  max_sigma h_sigma.

If every g_sigma = 0, it is an equality with the pi-average, and it lies between min h_sigma and max h_sigma.

Proof. Z'/Z = sum pi g and Z''/Z = sum pi (g^2 - h). So -(log Z)'' = (Z'/Z)^2 - Z''/Z = (sum pi g)^2 - sum pi g^2 + sum pi h. QED

Application to the row-1953 twin on the brief's slab. Expand each non-wall plaquette factor
w(x) = e^{-b(1-x)} + e^t e^{-Rb(1-x)} over a label sigma_p in {0,1}. Wall plaquettes have holonomy 1 for all theta and
give a constant factor. Thus Z_d(theta; w) = sum_sigma e^{t|sigma|} Z_d(theta; beta^sigma), where beta^sigma_p = b for
sigma_p = 0 and Rb for sigma_p = 1, and each term is a Wilson slab integral with that profile. A profile is gauge
invariant. The Ad-averaging argument of Thm 3.1(1) (constant gauge rotation of the wall through the integrated
temporal links) applies term by term, so every g_sigma = 0 for flat walls. Hence, with the brief's normalization,

    min_sigma H(d,n;beta^sigma) <= H(d,n;w) = sum_sigma pi_sigma H(d,n;beta^sigma) <= max_sigma H(d,n;beta^sigma).   (MIX)

For any other pin or twist, the upper bound in (MIX) still holds, by the variance term.

**Lemma FS (PROVED from checked rows 2080/2206 and 2082).** Let w be an isotropic one-plaquette weight whose periodic
torus integrals have the rectangular positive trace (I1) in every direction. Suppose there are eta > 0 and N_* with
Theta(N; N^3) >= eta for all N >= N_* (the full thermal sum of the cube N^3 at time N). Then Phi_2(D) > 1/100 for
every integer D >= 3.

Proof. The telescope at q = 2 gives Phi_2(N) >= sum_r 2^{3-r} G_r(N) >= 8 G_0(N) >= 8 log(1+eta) for N >= N_*.
If Phi_2(D) <= 1/100, the checked own route (cmte-contraction-opus.md L89-90) gives
Phi_2(2^J D) = 16 d_2(2^J D) <= 16 (7/10)^{2^J}/1050 for every J >= 0. Its only inputs are (I1) and axis symmetry
(ibid. L66-75). The right side tends to 0. Take J with 2^J D >= N_*: contradiction. QED

The same proof with the r = 3 term (G_3(N) = log(1 + S(N;(2N)^3))) shows: if the seed fails at every side,
S(a;(2a)^3) >= s_* for all a >= 3, then Phi_2(D) > 1/100 for every D >= 3 as soon as 16(7/10)^{2^J}/1050 < log(1+s_*)
for some J.

**Lemma TW (PROVED given rows 1953/1958 and 2080/2206).** For every R >= 2^512 and y >= R, the row-1953 coexistence
weight w = w_{b_*,t_*} (b_* in [y/R, y]) has Phi_2(D) > 1/100 for every integer D >= 3.

Proof. Row 1953 L161-171 (checked by row 1958, item 1d and L75) gives a positive character expansion (hence (I1):
positive trace-class transfer with a simple top in every direction) and S(a;(2a)^3) >= 1/5041 for every a >= 3.
So Phi_2(a) >= G_3(a) >= log(1+1/5041) >= 1/5042 (log(1+y) >= y/(1+y)). If Phi_2(D) <= 1/100, take J = 4:
Phi_2(16 D) <= 16 (7/10)^16/1050 < 1/5042, by the Lean-checked integer inequality 16 * 7^16 * 5042 < 10^16 * 1050
(section 6). Contradiction. QED (J = 3 does not suffice; the kernel rejects the J = 3 inequality.)

The row-1948 twin gives the same conclusion from its (9) (gap-select-astra62.md L436-439), which bounds
Phi_q(N)/q^4 below by (1/16)log(1+1/5041) at every N >= 3; with Q = 2 the same J = 4 inequality applies.

## 3. The main result: a stiffness-only exit is defeated inside pure one-plaquette SU(2)

**Theorem K (PROVED given Lemmas MIX, TW and their cited inputs).** Fix R = 2^512 and a slab (d,n). Let beta >= R^2 = 2^1024.
Suppose the Wilson profile-uniform bound holds:

    H(d,n;beta') <= eps0 for every profile beta' with values in [1, beta].                    (b2)

Then the row-1953 coexistence weight w_R (y = R, so b_* in [1,R] and R b_* <= R^2 <= beta) is a positive-type,
reflection-positive, isotropic one-plaquette SU(2) weight with positive transfer, and it satisfies

    H(d,n;w_R) <= eps0   and   Phi_2(D;w_R) > 1/100 for every integer D >= 3.

Proof. Every label profile beta^sigma takes values in {b_*, R b_*} within [1, beta]. Apply (MIX), then Lemma TW. QED

Reading for the calibrated exit. The witnesses satisfy beta_{K_j} -> infinity, so all but finitely many have
beta_{K_j} >= 2^1024. Suppose a stiffness induction delivers (b2) at the blocks N_j = c r L^{K_j} with window
[1, beta_{K_j}], frequently in j. Then the one fixed weight w_R meets the same bound at the same blocks, for the
same r, frequently in j. It fails the entrance at every side, and therefore also the cubic seed at every side.
So no implication "(b2) at the block => Phi_2(r L^{K_j}) <= 1/100" can hold uniformly on the class of positive-type
one-plaquette SU(2) weights. The same holds for (b1) with profiles (upper bound in MIX for any pin), and for any
normalization of H. A proof of the exit for Wilson must use a property of the Wilson weight that w_R lacks. The
property cannot be preserved under plaquette-level positive mixtures of Wilson profiles (section 5).

This moves the scope result of row 2076 item 2 from classes closed under products (the spectator) to classes that
contain only ordinary SU(2) gauge links with one plaquette weight. The face labels act as a hidden spectator. They
couple to the gauge field only through the plaquette stiffness, and the wall response averages over them.

Scope and limits (stated plainly).
- The theorem is conditional on (b2) itself. It is a dichotomy: either the induction does not deliver (b2) on a
  window reaching 2^1024, or (b2) does not give the entrance on the class. Neither branch gives an exit from (b2).
- For the homogeneous form (a) one more step is needed. Call it (M): sup over profiles in [1,beta] of H(N,N;beta')
  equals H(N,N;beta) (the one-wall stiffness does not decrease when any coupling increases). Given (M), the
  conclusion of Theorem K follows from (a) at one witness with beta_{K_j} >= 2^1024. (M) is NOT proved. No GKS
  structure is known for SU(2) in any variable set on file (row 2210). It is physically expected (ARGUED). At
  N_t = 1, H <= max beta_p holds (Thm 3.1(3)); this is not (M).
- The window ratio 2^512 comes from row 1953's chessboard bound (2). A narrower window is not covered. The
  calibrated trajectory reaches beta_K >= 2^1024 only at astronomically late K, but the entrance quantifies
  "infinitely many j", so this is no restriction in the logic.

## 4. Tests T1-T4

**T1, spectator (row 2076 item 2).** The class of one-plaquette SU(2) weights is not closed under products, so the
spectator is excluded by the class, not by H (PROVED, trivial). Theorem K shows that excluding products does not
rescue a stiffness-only exit, because a mixture does the spectator's job inside the class.

**T2, coexistence twins.**
- Row 1953 twin: Phi_2 > 1/100 at every side (Lemma TW, PROVED). Its stiffness at coexistence is the pi-average of
  Wilson-profile stiffnesses with couplings in {b_*, R b_*} (MIX, PROVED). So it lies between the least and the largest
  Wilson-profile stiffness in that window. A stiffness hypothesis excludes this twin exactly at those blocks where
  some window profile is stiff. It cannot exclude it wherever all window profiles are soft. Hence "show that your
  hypothesis excludes them" fails for (b1)/(b2): this is Theorem K. For (a) it fails given (M).
  On fixed boxes as b_* -> infinity the twin is stiff (H/b_* -> at least 1 is ARGUED from the fixed-box limit
  H_1w/beta -> 1 of Thm 3.1(2), proved for homogeneous couplings only), so (a) excludes it on every box that is
  small compared with the confinement length of the window couplings. Nothing is proved on larger boxes.
- Row 1948 twin: Phi_2 > 1/100 at every side (from its (9) and the contraction, PROVED as in Lemma TW). Its weight
  exp(bx + J V_p) is not a finite label mixture of Wilson profiles, so MIX does not reduce its stiffness. On fixed
  boxes its tight phase is rigid (curvature of order Jp), so H is large there (ARGUED). Undecided on large boxes.

**T3, critical endpoint.** What is established. Bhanot and Creutz (1981) found by Monte Carlo a first-order bulk line in
the SU(2) fundamental-adjoint plane that ends at a point. The Lattice 2012 proceedings of Rinaldi et al.
(arXiv:1212.0635, read in its ar5iv HTML) confirm the first-order line. They place the end at beta_adj about 1.25,
roughly, on a 40^4 lattice without good control of errors. Approaching it, the string tension stays constant and the
0++ mass only "slightly decreases". They do not show that it vanishes, and they call the order of the end point
"still controversial". Heller's 1995 paper (hep-lat/9508009) is about SU(3), not SU(2). I found it by search and did not
read it in full. It argues that the 0++ mass vanishes at the SU(3) end point. So for SU(2) a massless 0++ at the end
point is GUESSED, not established. Nothing is rigorous.
What the hypotheses do there. The end-point weight exp(beta_F x + beta_A chi_1) with beta_F, beta_A >= 0 has positive
type, so it is in the class. If the end point is second order with finite-size scaling Theta(N;N^3) >= eta, then
Lemma FS gives Phi_2 > 1/100 at every side. If also sigma > 0, flux suppression would make H small at large N
(ARGUED). Then (a) holds there and the entrance fails, a second counterexample. It is not a mixture of Wilson profiles,
so Theorem K does not cover it, and its status is GUESSED. Theorem K does not need T3.

**T4, four-dimensional U(1).** The contraction's only input (I1) holds for U(1) Wilson at beta >= 0 (positive
coefficients I_n(beta)), so Lemma FS applies.
- Strong coupling. The Osterwalder-Seiler cluster expansion gives both small H and Phi_2 <= 1/100 (CITED, not
  re-derived). The implication holds, but for the stated reason: both conclusions come from the expansion, not from H.
- Weak coupling (Coulomb phase; Guth 1980, Froehlich-Spencer 1982, CITED via row 2210, not re-read). Photon
  finite-size energies of order 2 pi/N give Theta(N;N^3) >= eta, so Phi_2 > 1/100 at every side by Lemma FS
  (conditional on that spectrum). The electric-flux states between the walls are light, so p_d is of order one and
  H >= p_d/2 is of order one (ARGUED). The hypothesis fails, as it must. In U(1) the light states are wall-charged
  flux states, so here H does see the failure. In SU(2) the twins' coexistence is wall-neutral, and H does not.

**Positive control (bare |beta| <= 0.816, KP on file).** Both H and Phi_2 are small there. Theorem K needs couplings
>= 1 and a window of ratio 2^512, so it does not touch this regime. No inconsistency (ARGUED; no constants computed).

## 5. What more the induction must carry

**Mixture principle (PROVED, corollary of Theorem K).** Let P be any property of a weight at block N that passes from all
Wilson profiles with values in {b_*, R b_*} to their plaquette-level label mixture. If P holds for those profiles, then
P cannot imply the entrance on the one-plaquette class. Upper bounds on -(log Z)'' for any source, at any pin, are such
properties (MIX: the mixture's response is at most the largest component's response). So the stiffness at flat walls,
all pins, typical pins and every normalization all fail as stand-alone exits whenever the induction makes them hold.

What can separate the twin from Wilson: a quantity that increases when components are mixed. By the law of total
variance, Var_mix = E Var + Var E, so neutral variances qualify. At the twin's coexistence, the plaquette reading
F = (6V)^{-1} sum_p h(u_p) has Var(F) >= 3/16 on balanced tori (row 1953 (11), checked by 1958). Then chi(N) grows like
the volume. The pressure defect Phi qualifies too (Lemma TW).

Necessity of a neutral input (CITED). If the entrance holds at side D, the contraction gives the strict seed at
2^J D. Theorem S and the row-1917 covariance estimate then give a uniform per-site variance bound for sums of
plaquette readings bounded by one on the doubling cubes (gap-wpar-astra62.md L163, hypotheses checked by 1958 L75).
So any exit must deliver at least a bound on chi on those cubes. That is a neutral quantity, and the stiffness does
not control it (Theorem K).

So the induction must carry a neutral, mixture-detecting quantity across the crossover: chi, or Phi itself.

## 6. Hypothesis (c) and the first unproved step

Hypothesis (c) is (b2) plus chi(N) <= C0. It excludes T1 (class), T2 (both twins have chi growing like the volume at
coexistence: row 1953 (11); for row 1948 by the same total-variance argument, ARGUED), T3 (a critical 0++ couples to the
plaquette energy, so chi diverges; ARGUED) and T4 weak (H large). It holds at strong coupling (KP). No model in the class
is known that meets (c) and fails the entrance. Such a model would need a light or degenerate neutral sector invisible to
every bounded one-plaquette reading.

The implication (c) => Phi_2 <= 1/100 is NOT proved. First unproved step, exactly:

    (FU) From H(N,N;.) <= eps0 (charged) and chi(N) <= C0 (neutral, bounded one-plaquette readings), derive the full
    untwisted thermal sums Theta(N;Sigma_r) <= 1/3000 on the four boxes Sigma_r = (2N)^r N^{3-r} at time N
    (row 2214's R-E; then the telescope gives Phi_2(N) <= 2 * 15 * (1/3000) = 1/100).

Two separate gaps sit inside (FU), and neither is closed here.
(i) Charged half. The flat-wall stiffness bounds the wall-charged fraction at the flat pin (p_d <= 2H). The periodic
torus needs the charged flux fraction at typical pins under the periodic law. That is a pin-insensitivity estimate at
physical size; only beta < 1/6 is on file (Proposition TW, gap-crux-fp.md L367-).
(ii) Neutral half. A variance bound on one-plaquette readings does not bound the neutral thermal sum. The sum counts
every neutral excitation, including multi-plaquette and parity-odd channels. Passing from chi to Theta is a form of the
gap at physical size: the low-energy term on which rows 2199, 2211, 2213, 2214, 2216 and 2217 also stop.

## 7. Lean (Mac mini, folder "/Volumes/SANDISK SSD/lean-replay/r2241")

File R2241Twin.lean, sha256 35ddc34f5f0510d3f651d254be4872b11f85f192d75a417fe60595ed4e29a8e4 (same hash locally and on
the Mini). Lean 4.36.0 (commit 611c117bfaf7), `lean -j1 -M 4000`, plain `decide`, started at 65% free memory, rc 0.
Statements checked by the kernel:
- twin_J4: 16 * 7^16 * 5042 < 10^16 * 1050 (Nat), i.e. 16 (7/10)^16 / 1050 < 1/5042.
- twin_J3_fails: not (16 * 7^8 * 5042 < 10^8 * 1050) (control: J = 3 is too few).
- chain_const: 1 * 10 * 1050 = 100 * 7 * 15, i.e. (1/100)(10/7)/15 = 1/1050.
Verbatim axiom output:
```
'R2241.twin_J4' does not depend on any axioms
'R2241.twin_J3_fails' does not depend on any axioms
'R2241.chain_const' does not depend on any axioms
```
Everything else is a hand proof (Lemmas MIX, FS, TW, Theorem K) or a citation. The log(1+y) >= y/(1+y) step is analytic.

## 8. Labels summary

- PROVED here: Lemma MIX; Lemma FS (from checked rows 2080/2206, 2082); Lemma TW (from 1953/1958 and 2080/2206); Theorem K;
  mixture principle; T1.
- CITED: twin coexistence and seed failure (1953, checked 1958); contraction (2080, checked 2206); telescope (2082);
  Theorem S and the row-1917 covariance bound; U(1) Coulomb phase (via row 2210).
- ARGUED: fixed-box stiffness of the twins; (M); U(1) H at weak coupling; that an induction can carry chi.
- GUESSED: SU(2) critical end point with a massless 0++ (literature does not establish it).

RESULT: PROVED (by hand, unchecked; one integer step Lean-checked) a K1 for stiffness-only exits inside ordinary one-plaquette SU(2). Whenever a stiffness induction delivers the profile-uniform bound H(N,N;beta') <= eps0 for all Wilson coupling profiles in [1, beta] with beta >= 2^1024, the row-1953 coexistence weight w_R meets the same bound at the same block (Lemma MIX: its wall stiffness is the average of Wilson-profile stiffnesses). It is positive-type, reflection positive and isotropic with positive transfer, yet Phi_2(D) > 1/100 at every side D >= 3 (Lemma TW). So no stiffness hypothesis (flat walls, all pins or typical pins, any normalization) can imply the entrance on that class. For the homogeneous single number (a) the same holds given the unproved coupling monotonicity (M). Tests: T1 excluded by the class but replaced by the in-class mixture; T2 Phi_2 > 1/100 at every side proved for both twins, their stiffness not excluded (1953 twin exactly reduced to Wilson profiles); T3 not established in the literature (SU(2) 0++ only "slightly decreases"), GUESSED; T4 consistent (strong coupling holds via KP; weak coupling H of order one, ARGUED). The induction must also carry a neutral quantity that grows under mixing, such as the plaquette-reading susceptibility chi or Phi itself; the entrance forces a chi bound (CITED). First unproved step: (FU), from H <= eps0 and chi <= C0 at the block to the full thermal sums <= 1/3000 on the four boxes. It contains a charged pin-insensitivity estimate at physical size and the neutral low-energy estimate (a form of the gap).
