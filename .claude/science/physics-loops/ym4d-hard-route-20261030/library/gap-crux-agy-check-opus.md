# Line-by-line check of library/gap-crux-agy.md (Opus 5.5)

Status: FINISHED 2026-11-29. Checker: Claude Opus 5.5 (one session). Nothing committed or pushed.

## Plan

1. Read library/gap-crux-agy.md in full. Read the earlier checks
   (gap-band-carbon-check-opus.md, gap-band-mid-neon-check-opus.md) for known
   failure modes. Read library/ladders/README.md end (owner rule on twins).
2. Priority 1: Theorems 3.1, 3.3, 3.4 and 1.1. Read lean/gapchain/ for
   Stage2.massGap_of_expClusters. Run agy-crux/verify_midband_and_effball.py
   from a scratch copy under agy-check-opus/ with python3 -I. Recompute the
   decisive inequalities with exact rationals and proved Bessel enclosures.
3. Priority 2: Theorems 1.2, 1.3, 3.2 (obstructions).
4. Priority 3: strong-edge certificates (0.4615, 0.4838 wide; 0.5065 height).
   Run verify_strong_edges_agy.py. Check transpose / root-dual direction and
   scope (periods, twists). Read StrongEdgeAgy.lean theorem statement only.
5. Priority 4: Theorem 4.1, Proposition 4.2. Rerun certify_weak_q8_dyadic.py
   and verify_weak_woodbury_stdlib.py if under 30 min and 2 GB (nice, 1 thread).
6. Verdict per item and a final VERDICT line.

## Findings


Sources read: library/gap-crux-agy.md (all 414 lines), lean/gapchain/GapChain/Stage0.lean
L177-L290, Stage2.lean L455-L656, RECEIPT-2.md, agy-crux/verify_midband_and_effball.py
(all), library/gap-strong-edge-neon.md L120-L146 (Lemma 2L-W), library/gap-strong-bigblock-astra62.md
L36-L60 (nested-row rule), library/gap-band-ledger-opus.md L25-L40, library/gap-band-mid-fable.md
L66-L68 (band width). Scratch: agy-check-opus/ (copies of agy-crux scripts in agy-check-opus/run/).

### F1. Theorem 1.1 and the Lean consumer

The lemma. I read the proof step by step. The triangle step, the identity
||T(t) P_perp v||^2 = <v, T(2t) v> - |<Omega, v>|^2, the log-convexity
f(k+1)^2 <= f(k) f(k+2), and the ratio argument are correct. HOLDS. PROVED (by hand,
standard spectral argument). It is a Hilbert-space lemma only.

The consumer. `GapChain.Stage2.massGap_of_expClusters` (Stage2.lean L588-L611) is
sorry-free (grep count 0) and RECEIPT-2.md L110 shows [propext, Classical.choice,
Quot.sound]. Its hypothesis `ExpClusters L K nu m` (Stage0.lean L228-L232) is:
for every Z in PositiveSpan, frequently in j, there is C with
latticeU(nu j, Z, (2n+1) a_j) <= C exp(-m (2n+1) a_j) for all n. The prefactor C may
depend on Z and j. The note states this correctly. The Lean proof already removes
the prefactor itself (`bound_all_times`, `completed_covariance_bound`), so Theorem 1.1
is a re-derivation of what the Lean file does, not a new weakening.

What the note overstates. `Inputs` (Stage0.lean L235-L243) fixes nu j as an
infinite-volume limit at beta_j = betaAt(L, M, K_j, g0), and beta_j -> infinity. The
rate m is in PHYSICAL units, uniform over the good j. So at lattice level ExpClusters
asks for decay at lattice rate m a_j at beta_j -> infinity: a physical mass gap along
the calibrated weak-coupling trajectory. A clustering theorem at a fixed bare beta
in (0.5065, 2.2] (the output of Theorem 3.4) is not an input of this consumer. The
note's phrase "infinite-volume lattice ExpClusters suffices without (PUR-io)'s cubic
tori ..." is true of the interface. It does not move the middle band.

Verdict Theorem 1.1: HOLDS (PROVED). Consumer reading: HOLDS WITH CORRECTION (state
that ExpClusters is a uniform physical-rate statement at beta_j -> infinity).

### F2. Theorem 3.1 (virial split, kappa_el)

Part 1, identity (3.1)-(3.3). I re-derived it. Peter-Weyl: with Haar weight
(2/pi) sin^2 theta, int e^{s cos theta} chi_j = I_{2j} - I_{2j+2} = (2(2j+1)/s) I_{2j+1},
so c_j = 2 I_{2j+1}(s)/s and c_0/c_j = I_1/I_{2j+1}. Using I_n' = I_{n+1} + (n/s) I_n,
-s Delta eta_j' = 2j - s(r_1 - r_{2j+1}). Feynman-Hellmann on
lambda_i = <psi_i, M K M psi_i> with M' = V_1 M/2 gives
s lambda_i'/lambda_i = s <psi_i, V_1 psi_i> + D_el(psi_i; s). Subtracting i = 0 gives (3.1).
Jensen bound: exp(K_el) <= ||M psi_i||^2 / lambda_i. Correct. HOLDS, PROVED (by hand).
Sign facts used: r_n(s) = I_{n+1}/I_n decreases in n and increases in s (classical
Bessel-ratio monotonicity; CITED, not proved in the note). These give D_el >= 0.

What Part 1 does NOT give. The note says the obstruction "is isolated to spatial
magnetic plaquette ordering excess" and that the 9s|B| vacuum error is removed. Both
are re-statements. In (3.1) the term D_el(psi_i) - D_el(psi_0) is a difference of
two extensive quantities with no sign and no bound. kappa_el < 1 bounds D_el(psi) by
K_el(psi) for each psi separately. It does not bound the difference. So no part of
the mid-band problem is closed. ARGUED at best; the "isolation" claim is not proved.

Part 2, numbers. The script output (my rerun, agy-check-opus/run/midband.log, 75 s)
reproduces the printed values. Independent check: see F3.

### F3. Theorem 3.1 Part 2, independent recomputation

Script agy-check-opus/kappa_indep.py (log kappa_indep.log, 7 s). It uses a different
path from the agy script: it computes no logarithm. It proves kappa < c by
exp(N/c) < I_1/I_{2j+1}, with the Bessel series plus a geometric tail and exp by a
Taylor sum plus a remainder, all in exact Fractions. Results (all True):
- kappa_{1/2}(11/5) in (0.93192404, 0.93192405), so < 19/20. PROVED.
- kappa_{1/2}(5/2) in (0.97381257, 0.97381258). PROVED.
- kappa_{3/2} < kappa_1 < kappa_{1/2} at the seven listed points. PROVED (points only).
- sup over (0, 5/2] of kappa_{1/2} < 1. PROVED by a cover: on (0, 1] N < 1 and
  I_1(1)/I_2(1) > e; on [1, 5/2] a grid of step 1/200 with
  kappa(s) <= (1 - a(r_1(a) - r_2(b)))/log(I_1/I_2)(b) on [a, b] (worst 0.9773, guide).
  This uses the CITED monotonicity of r_n in s.

Correction. The note's headline (L219, L380) says spin-monotonicity holds "across all
of (0, 5/2]". Only seven points and j <= 3/2 are checked. The spin claim is PROVED at
those points only. Sub-unitarity on the whole of (0, 5/2] is now PROVED (my cover).
The K7 numbers are twin readings: guides only (owner rule). I did not recheck them.

Verdict Theorem 3.1: HOLDS WITH CORRECTIONS. Part 1 identity PROVED. Part 2 numbers
PROVED (two independent paths). The claims "isolates the obstruction to the
magnetic excess" and "removes the 9s|B| vacuum error" are not proved: the
D_el(psi_i) - D_el(psi_0) term stays unbounded. No band endpoint moves.

### F4. Theorem 3.3 (effective-action ball to 0.438)

Lemma 3.3a(1), (3.5). The note gives no proof, only a citation. It does hold.
The proof of Lemma 2L-W(1) (gap-strong-edge-neon.md L139-L143) works for any tilt
w = e^{psi - inf psi} in [1, e^{2 omega_0}]. With a(0) = 1/4 it gives the slope
a_11 = (e^{2w}+1)/8 + (e^{4w}-1)/(8 sqrt 3). The note's kappa_vMF is larger by
(e^{2w}-1)^2/(8 sqrt 3) >= 0. So (3.5) HOLDS, PROVED given CITED Theorem V and
Lemma V-Var.
Lemma 3.3a(2), (3.6). The two-point extremal argument is correct, and
max_p p(1-p)(b-a)/(pb+(1-p)a) = tanh(Delta/4). HOLDS, PROVED.

The certified table. I reran the script: all five rows pass (alpha_eff 0.0453,
0.8160, 0.9558, 0.7799, 0.7504). The JSON is byte-identical to the committed one.
Wilson-only probe (agy-check-opus/midband_probe.py, probe_driver.py): with
omega_0 = rho_1 = 0 the same code gives 0.74701 at 0.438 and 0.99091 at 239/500,
v_P = 173/100. Opus's own code (row 1894, F6) gave 0.992114 at that point. The
difference comes from agy's per-event axis and pin choice. That choice is allowed:
each exterior event may use its own coupling construction. So the Wilson part is
consistent.

The gap. The proof paragraph (L303) does not show that the nested-strip rule of
Row 1854 still works when V_poly is non-local. That rule uses locality: "The two
children share no plaquette and have no direct return to each other"
(gap-strong-bigblock-astra62.md L48). With V_poly of unbounded range, three
couplings are missing from the model in `certify_1L_square_and_eff_ball`:
(a) a child-strip link kicks links outside its own subtree (the sibling child, the
    root row, and the parent rows) through V_poly. The child rows add only
    rho_1 * max(z over the child and deeper strips). The return maps `rmap` carry
    only Wilson returns into parent spokes;
(b) an exterior polymer kick into a child-strip link is costed at Z_block_max.
    That number is a maximum of child terminal duals and root duals. It is not the
    full cost of a child link, which also contains its returns;
(c) the cover term charges exterior kicks only into B. That part is right.
So the table is not a certificate as written. NOT PROVED AS WRITTEN.

Size of the missing terms (ARGUED, a guide). Each omitted term is rho_1 times a
cost of order Z_block_max (at most about 5) per unit of child difference, so the
omission is of the same order as the polymer term already in alpha_eff, possibly a
few times it. That term is alpha_eff - alpha_Wilson: about 1.4e-4 at 0.438 (margin
0.25) and about 0.020 at beta = 0.4, v_P = 171/100 (margin 0.044). So the 0.438 and
0.43 rows very likely survive a corrected model; the beta = 0.4 one-plane row is not
clear. None of this is proved.

What survives with proof (my fallback, agy-check-opus/dob_poly.py, exact). The plain
single-link W1 Dobrushin condition needs no nesting and no locality:
18 beta kappa_vMF(omega_0) + rho_1 < 1. It holds, for example, at
(beta, omega_0, rho_1) = (1/5, 1/50, 1/20) and (21/100, 1/100, 1/50). This is
PROVED given CITED Theorem V, Lemma V-Var and Dobrushin's W1 uniqueness theorem. At
omega_0 = rho_1 = 0 it is Theorem DOB's beta < 2/9. So a non-empty effective-action
strong ball exists for beta up to about 0.21, without Lemma SYM. The ledger's
"no strong endpoint at any y > 0 for effective actions" (gap-band-ledger-opus.md L33)
is answered for this ball class, at about 0.21 with proof, and at 0.438 only as
ARGUED.

Caution on use. Any real RG-blocked action at order-one coupling has polymer
oscillation of order one. The balls at 0.43 and 0.438 have omega_0 = 1/100 and
1/2000. They are far from any blocked action.

Verdict Theorem 3.3: Lemma 3.3a HOLDS. The theorem (0.438 table): NOT PROVED AS
WRITTEN (missing non-local polymer returns in the nested model; conclusion ARGUED).
A ball up to about beta 0.21 is PROVED by the Dobrushin fallback.

### F5. Theorem 3.4 (reduction of the middle band)

As a conditional lemma, the decomposition Cov = Cov(Fbar, Gbar) + E[Cov(F, G | coarse)]
is correct. Hypothesis (2) has no constants ("decay at scale O(k)", "local Lipschitz
sensitivity"). The quasi-locality truncation of Fbar is stated, not carried out. So
the lemma is ARGUED. NOT CHECKABLE AS WRITTEN with constants.

It rests on Theorem 3.3, which is not proved at 0.438 (F4).

The claimed link to the consumer fails. The output is clustering at a fixed bare
beta in (0.5065, 2.2]. `ExpClusters` needs clustering at the calibrated
beta_j -> infinity, at a physical rate (F1). Nothing in Theorem 3.4 reaches beta_j.
Bridge II also needs the weak-coupling carry, which is open.

"<2 doublings": the source (gap-band-mid-fable.md L66-L68) labels the 1.7 doublings
GUESSED, from recalled string tensions. Under the owner rule this is a guide and
cannot be relied on. The ledger's own one-loop guide (gap-band-ledger-opus.md
conversion table) gives about 3.9 doublings per unit beta, so about 6.6 doublings
on [0.5065, 2.2]. Both numbers are guides. The theorem as stated does not use the
count, but the summary (L222, L312, L382, L414) does.

Verdict Theorem 3.4: FAILS as stated in the summary ("reducing the middle band via
Stage2.massGap_of_expClusters to a < 2-doubling exact-marginal RG step"): its output
is not the consumer's input, and the doubling count is GUESSED. As a bare
conditional clustering lemma: ARGUED.

### F6. Theorem 1.2 (UV momentum entropy obstruction)

Part 1. The trace bound (1.3) follows from Rayleigh-Ritz on each sector:
Tr(S_p^t) >= ||S_p||^t >= (<chi, S chi>/||chi||^2)^t. Correct. The commutation
tau_a P_0 = P_0 tau_a on H_inv by the central coboundary g_j is plausible. I did not
check it against the Lean definitions of `neutralProj` (Stage4.lean). ARGUED.

Part 2. ERROR in a stated inequality. The note claims
24 (4/11) (6 beta_0)^6 < (1/100) (beta_0/5)^4 at beta_0 = 1/25600. Exact values:
the left side is 6.213e-4 beta_0^4; the right side is 1.6e-5 beta_0^4. FALSE, by a
factor of about 39. With the note's own error bound,
C_p(1) >= (1/4)(0.24 beta_0)^4 - 6.213e-4 beta_0^4 = 2.081e-4 beta_0^4 > 0, and with
C_p(0) < 1/2 one gets gamma_0 >= 4.16e-4 beta_0^4 = 0.260 (beta_0/5)^4. So (1.4)
holds with gamma_0 := (1/4)(beta_0/5)^4 (half the stated value). Exact check run
inline (Fractions). Note: agy-crux/verify_sec1_obstructions.py (rerun, passes) uses
24 (4/11) q^8/(1-q) with q < 6 beta_0, exponent 8, not the exponent 6 of the note.
With exponent 8 the stated inequality is true. So the note's text has a wrong
exponent, or the script has a wrong face count. Which one is right depends on the
face count of Row 1886 polymers that meet both plaquettes (CITED, not rechecked).
Under either exponent, (1.4) holds with gamma_0 >= (1/4)(beta_0/5)^4. The other KP
inputs (the < 1e-18 tail, E_1 >= 1/300) are CITED from Row 1886, not rechecked.

Part 3. The argument is correct given Parts 1-2 and the hypothesis
E_1(beta_K) <= M_IR L^{-K}: the budget is K log L - log K + C_1, the need is
K log L - C_2. The new gamma_0 changes only C_1. It is a conditional statement about
the Theorem TR budget. It is not a statement about Yang-Mills.

Verdict Theorem 1.2: HOLDS WITH CORRECTION (gamma_0 = (1/4)(beta_0/5)^4; one false
inequality replaced). PROVED given CITED Row 1886 constants; Part 1 commutation ARGUED.

### F7. Theorem 1.3 (Renyi-2 identity, P = 1/2 wall)

Part 1: I re-derived (1.7) and (1.8). The sign of (1.7) is the reweighting
inequality E_q[E] <= E_p[E] with q proportional to p w and E decreasing in w.
Correct. Part 2: P = sum p_j^2 <= p_0, so P >= 1/2 gives p_k <= 1 - P and
P - p_k >= 2P - 1. Correct. Part 3: the construction is correct. Conditions
theta in (P_0, sqrt(P_0/2)) and small eta give S_2 < P_0. The intermediate-value step
on the convex set C is valid. The sign computation of (1.8) is right.
Minor correction: the theorem says E_2 = ... = E_{M+1}. The construction gives
distinct E_{1+m} > E_1 in general (the q_m come from the IVT, not the uniform point).

The critique of Carbon-5 (L134-L138) and the twin readings are ARGUED/GUIDE. They use
recalled values (J about (pi^2/8) 512^3, W > 2^2800). Under the owner rule they are
guides only.

Verdict Theorem 1.3: HOLDS (PROVED by hand), minor correction to the spectrum shape.

### F8. Theorem 3.2 (Coulomb obstruction to (VIR-band))

The proof is correct given CITED Theorem TR (Row 708) and the claim that the six
axis-momentum sectors share the lowest level (cubic symmetry of B and of P_0; ARGUED).
Arithmetic: e^{1/1000} - 1 < 1.0005002e-3, 6/(that) > 5997, 2 log 5997 = 17.398 > 17.39.
True. Part 2: 6 e^{-pi} > 1/4 and log(5/4) > 1/5. True.
ERROR: "17.39/b > 5.53 x (2 pi)/b" is false (5.53 x 2 pi = 34.75). Correct form:
17.39/b > 2.76 x (2 pi)/b (= 5.53 pi/b).
Meaning: (VIR-band) forces the lowest momentum-2pi/b neutral level above
2.76 x (2 pi)/b. A confined SU(2) phase with a mass gap meets this. So the theorem
says (VIR-band) is false in a massless phase. It does not touch SU(2).

Verdict Theorem 3.2: HOLDS WITH CORRECTION (the constant 5.53 x 2 pi -> 2.76 x 2 pi).
PROVED as a conditional; its U(1)/5D application is a guide.

### F9. Strong edges (Theorems 2.1, 2.2; Section 2.1 audit)

Rerun. `verify_strong_edges_agy.py` from a copy (agy-check-opus/run/strong.log),
5 min, single thread: all checks pass. q_max(Q4x4, 923/2000) = 0.99927267;
q_max(Q8x8, 967/2000) = 0.99649317; q_max(Q8x8, 2419/5000) = 0.99882333;
bulk 1013/2000: q_circ = 0.99853328, q_upper = 0.99863106. The regenerated
StrongEdgeAgy.lean is byte-identical to the committed file (SHA-256 prefix
0d7f0f8323715e74, as in the receipt).

Transpose / root-dual direction (the Carbon round-5 bug). In
`certify_dual_system` the adjacency row of input i lists the links that i kicks
(Wilson neighbours, symmetric) plus the child returns i -> s. The inequality is
z_i >= C_i + sum_j A_ij W_j(z), with W_j the cost of a kick on j's staple
(x z_j, or max over bins of c_s z_j + c_c z_partner). That is the correct dual
(cost at i = own cost + cost of what i disturbs). The same function serves child and
root, so there is no separate copy-for-transpose line. The bulk root
z_i[t] >= 1 + W_i[t-1] + W_i[t+1] + W_{i xor 3}[t] + 2 (m * W)_i[t] has the form that
check 1894 F4 derived by hand. Cross-check: `carbon5_mode` reproduces 0.99495678 at
Q8x8, 12/25, v_P = 349/200. That is Opus's independent corrected value 0.994956777
(row 1894, F6, a different implementation). So the shared geometry and the dual
direction are right. HOLDS.

New pieces, read line by line:
- Binwise envelope (L1): W_j(z) = max over q2 of (c_s(q2) z_j + c_c(q2) z_partner).
  Each configuration has its partner staple in one bin, so the max bounds every
  case. Valid. The table `certified_S2_table` matches Lemma 2L-W/2L-J with
  k_min = 0 and c_c = beta (beta a_11) a(R_lo).
- Rung pairs (L2): consecutive unpinned rungs share a (0,1) plaquette whose other two
  links are rails. Rails are tree links (I) inside Q, so Delta W = 0. For the leaf
  strip, one rail lies outside Q. It is an exterior link. It is fixed and equal in
  eta, eta' unless it is the event link. An event on that rail has its root in that
  leaf row, where `child_all | {e_m}` forbids the pair. So Delta W = 0 holds where the
  pair is used. Valid.
- End-spoke pairs: W links are two exterior links of the same row. The same argument
  applies. Valid.
- Axis and pin per event (L3): each exterior event may use its own coupling of the
  block law. Valid (Row 1854 L56).
- Theorem 2.1 (coupling duality): the drift and Cesaro argument is correct. HOLDS,
  PROVED given CITED Lemma 2L-J(1) and Theorem V.

Bulk (Part 3). New pieces: odd cycle 2049 with rung pairs (1,2), ..., (1023,1024) and
mirror; the pair-sum profile hs with c_sum = max_q (c_s + c_c); the Pareto root. I
checked (i) the primal rung rows (one external axial neighbour per paired rung);
(ii) that sum_i h_i satisfies the hs system, since
sum_i (m * h)_i = h_s * (h_s + 4b) and a pair's total response to one kick is at most
c_s(q) + c_c(q) <= c_sum; (iii) that the cycle pattern equals the line pattern within
distance 1024 of the pin, so short walks are exact and long walks go to the majorant.
All valid.
Majorant. agy's tail rows (L713-L742 of the script) are not the corrected rows of
check 1894 F7. They use c_+ in some rows and the old constants
(A, P, O, U, R) = (17/2, 14, 15/2, 20, 45). I did not derive them. Instead I adapted
Opus's corrected F7 system (agy-check-opus/maj/maj_pairs.py; the Opus file is copied
unchanged as majorant_opus_copy.py): rung kicks cost c_+ and a rung has one external
axial neighbour. Its exact check passes with event cap 8.03 < 20. ARGUED (my reading
of the pair structure). A uniform c_+ everywhere diverges, so the pair structure
matters. The margin 1.37e-3 tolerates an event cap up to about 378
(eps_finite = 4 cap/2^20 + 2.15e-5 and 1 - q_circ = 1.4667e-3, so cap < 378). So the edge does not depend on this detail.

Lean. `agy_bulk_5065_cert : Bulk5065Certificate` is a Prop of seven Boolean table
checks (h rows, hs row, rung rows, root rows, H < 1, weight window, strict
contraction). The last one is exactly q_circ + eps_finite < 1 with
q_circ = (kick_N (1 + H) + 2 kick_P B)/(1 - H). It checks finite arithmetic only, as
the receipt says. It does not state the block criterion or any Yang-Mills fact.

Corrections:
1. Part 2 cites Theorem R-W (Row 1871 §8, 6-plane cover, unit weights) for the
   consequences. With v_P = 43/25 the note's own Remark 2.3 says the right tool is
   Row 1854's single-plane weighted cover. Scope then: L_1, L_2 >= 10, L_0, L_3 >= 6
   (summary L378), not "min L >= 10, 6-plane".
2. The note says the Lean file "awaits Mac mini kernel replay" (L193, L376, L412).
   The receipt shows it ran: rc = 0, no axioms. Stale text.
3. The committed strong_edge_certificates_agy.json has a wrong field in the
   Carbon-5 bulk audit entry: cs_max_num = 2550522934823 (0.00255). A rerun gives
   127526146741150 (0.127526, equal to check 1894 F5). The Lean file does not read
   this field. Cosmetic, but the JSON must be regenerated.
4. Carbon-5 bulk audit: agy's own tables give q_upper = 0.99979696; check 1894 F8 gave
   0.999735939 on Carbon's tables. Both < 1. Different supersolutions; no conflict.

Not done: I did not write an independent implementation of the new finite-square
rule. The new rule pieces are checked by reading, and the shared base by the
carbon5_mode cross-check.

Verdict Theorem 2.2: HOLDS WITH CORRECTIONS. 0.4615 (Q4x4; L_1, L_2 >= 6, L_0,
L_3 >= 6), 0.4838 (Q8x8; L_1, L_2 >= 10, L_0, L_3 >= 6), both twist signs, and
0.5065 (bulk, planar periods >= 2^40 + 2, transverse >= 6). PROVED as exact author
arithmetic, rerun, given CITED Lemma 2L-J(1), Theorem V and the Row 1854 block
criterion. The seed, gap and purity consequences are CITED, not rechecked. The
majorant is ARGUED but not decisive. Section 2.1 audit: HOLDS.

### F10. Weak side (Theorem 4.1, Proposition 4.2)

Runs (agy-check-opus/q8/, nice, single thread): certify_weak_q8_dyadic.py 32 s,
peak 97 MB. Q_4 reproduces Row 1880 bit for bit. Q_8 output equals the committed
JSON except the timing field. verify_weak_woodbury_stdlib.py 3.6 s; JSON
byte-identical.

Proposition 4.2: HOLDS. PROVED as an exact enclosure of the discrete sum Q_8 b^0, given
CITED `ym4d-weak-charged/certify.py` (`prove_node`). It says nothing about b_ch itself
at N = 8. The "pin target about 0.691" and "overshoots" are guides.

Theorem 4.1. Parts 1-2: I re-derived (4.1) (harmonic cancellation) and the
Hermitian-part identity Re K = Re A + Z_R^T Z_R - Z_I^T Z_I, with
Z_I = (v_R ^) L_I + (nu_I e_0 ^) L_R. Correct. The 2x2 majorant (4.2) I read; it is
plausible. I did not re-derive each norm.

GAP in Part 3. The script evaluates every hyperbolic factor at |Im k_0| = 9/40 only
(cosh_iv(tau), sinh_iv(tau) at the single point tau = t/3). Its docstring says the
bound then holds "throughout the strip by subharmonicity / maximum modulus of the
resolvent". That needs K(k) invertible in the open strip first, which is not shown.
Also some lower bounds are not monotone in Im k_0: for the m_0 = +-1 aliases,
Re v^2 = 4 sin^2 + 4 sinh^2 (sin^2 - cos^2) increases with Im, so its value at 9/40
is not a lower bound inside the strip.
Repair (mine, agy-check-opus/q8/woodbury_fullstrip_variant.py): replace each
hyperbolic factor by its interval over the whole strip, cosh in [1, cosh(t/3)] and
sinh in [-sinh(t/3), sinh(t/3)] (and the same at t/6). Interval arithmetic then
covers every 0 <= |Im k_0| <= 9/40 directly. Result (exact, 3.4 s): Re K >= 0.398011,
||K^{-1}|| <= 2.5125, |f| <= 2^120.56 on the closed strip, N_cert = 400
(1.6e9 orthant nodes).
So the stated constants (c > 1/2, ||K^{-1}|| <= 1.9481 < 2, 2^116.12, N = 386) are
NOT proved for the strip. The corrected constants are PROVED, given CITED Row 1880's
saddle and stencil representation and the 4D error constant 8M/(e^{tN} - 1), which
needs strips in all four axes (axis symmetry, CITED from Row 1880).

Verdict Theorem 4.1: HOLDS WITH CORRECTION (constants 0.398, 2.5125, 2^120.56,
N = 400). Proposition 4.2: HOLDS.

## Summary

| Item | Verdict | Label |
|---|---|---|
| Thm 1.1 (prefactor elimination) | HOLDS | PROVED (by hand) |
| Consumer `Stage2.massGap_of_expClusters` | HOLDS WITH CORRECTION: it accepts ExpClusters, but ExpClusters is a physical-rate bound at beta_j -> infinity; fixed-beta mid-band clustering is not its input | Lean, sorry-free, standard axioms (RECEIPT-2) |
| Thm 1.2 (UV entropy) | HOLDS WITH CORRECTION: one stated inequality false; gamma_0 = (1/4)(beta_0/5)^4 | PROVED given CITED Row 1886; Part 1 commutation ARGUED |
| Thm 1.3 (P = 1/2 wall) | HOLDS (minor: E_2..E_{M+1} not equal) | PROVED |
| Sec 2.1 (Carbon-5 audit) | HOLDS | author exact arithmetic, matches check 1894 F6 |
| Thm 2.1 (coupling duality) | HOLDS | PROVED given CITED Lemma 2L-J(1), Theorem V |
| Thm 2.2 (0.4615, 0.4838, 0.5065) | HOLDS WITH CORRECTIONS: cite Row 1854 single-plane cover; scope L_1, L_2 >= N+2, L_0, L_3 >= 6; stale Lean text; one stale JSON field | PROVED (author exact arithmetic, rerun) given CITED; majorant ARGUED, not decisive |
| Lean StrongEdgeAgy.lean | states only the finite table checks of the 0.5065 bulk certificate | Lean, no axioms (receipt) |
| Thm 3.1 (virial split, kappa_el) | HOLDS WITH CORRECTIONS: identity and numbers proved; spin order at 7 points only; "isolation of the obstruction" not proved | PROVED (two paths) / ARGUED |
| Thm 3.2 (Coulomb obstruction) | HOLDS WITH CORRECTION: 5.53 x 2pi -> 2.76 x 2pi | PROVED as a conditional |
| Lemma 3.3a | HOLDS | PROVED given CITED |
| Thm 3.3 (effective ball to 0.438) | NOT PROVED AS WRITTEN: nested model omits non-local polymer returns; fallback ball to about beta 0.21 PROVED (Dobrushin) | ARGUED (0.438) / PROVED (0.21) |
| Thm 3.4 (mid-band reduction) | FAILS as claimed (output is not the consumer's input; "<2 doublings" GUESSED); conditional lemma ARGUED | ARGUED |
| Thm 4.1 (strip 9/40) | HOLDS WITH CORRECTION: constants hold only on the boundary lines; full strip gives 0.398, 2.5125, 2^120.56, N = 400 | PROVED (my full-strip variant) given CITED Row 1880 |
| Prop 4.2 (Q_8 enclosure) | HOLDS (discrete sum only) | PROVED given CITED certify.py |

Twin readings (U(1), 5D, K7) in the note: guides only (owner rule), not checked.

Scripts and logs (all in agy-check-opus/): run/ (copies of the agy scripts; midband.log,
strong.log), kappa_indep.py (+ .log), midband_probe.py + probe_driver.py, dob_poly.py,
maj/maj_pairs.py (+ unchanged copy of carbon5/check-opus/majorant.py), q8/ (Q_8 and
Woodbury reruns, woodbury_fullstrip_variant.py, its JSON). Resource use: largest run
5 min, under 110 MB.

VERDICT: HOLDS WITH CORRECTIONS - the strong edges 0.4615 and 0.4838 (all tori with L_1, L_2 >= N+2, L_0, L_3 >= 6, both twists) and 0.5065 (bulk) survive, as do Theorems 1.1, 1.3, 2.1, the kappa_el identity and bounds, Proposition 4.2 and, with corrected constants, Theorems 1.2 (gamma_0 halved), 3.2 (2.76 x 2pi) and 4.1 (N = 400); but the mid-band claims do not: the effective-action ball at 0.438 is not proved (only about 0.21 by a Dobrushin fallback), and Theorem 3.4 does not reduce the middle band to the Lean consumer, so the middle band (0.5065, 2.2] and weak STEP-1 stay open.
