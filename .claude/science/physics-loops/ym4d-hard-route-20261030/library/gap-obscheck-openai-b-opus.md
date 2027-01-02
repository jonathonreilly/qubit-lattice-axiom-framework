# Row 2025: cross-provider re-check of obstructions L1, L10, N1 (Claude Opus 5.5)

Checker: Claude Opus 5.5 subagent on the laptop, 2026-12-01 (started about 12:40Z, written 13:05Z, date -u). Clone head `82ad7c892`. Authors of the items: gpt-6.2-astra (L1, L10, row 1779 of N1) and agy Neon (row 1781 of N1). So this is a different provider for every item. Rule 12 (g) of FINISH.md (L69) applies. Labels: PROVED (here, by hand), CITED, ARGUED, GUIDE. No recalled fact or float is a proof step below.

Files written: this note; `ym4d-obscheck-openai-b/l1_doubling_exact.py` (exact Fractions, run output in `l1_doubling_exact.out`); `ym4d-obscheck-openai-b/L1Dyadic.lean` (Init only, `decide`, no `native_decide`; not run here, Lean is not on the laptop; the lead replays it on the Mac mini with `#print axioms`). No git command changed the repository.

Sources read in full for the load-bearing steps: check 1983 `library/gap-direction-fable-check-astra62.md` L1-L75; row 1967 `library/gap-direction-fable.md` L388-L410, L472-L620; check 1991 `library/gap-dia-fable-check-astra62.md` L75-L92; row 1984 `library/gap-dia-fable.md` L165-L176, L232-L234; row 2001 `library/gap-boxgap-guide-astra62.md` (all), `ym4d-boxgap/boxgap.cpp` L150-L280 and L340-L378, `ym4d-boxgap/analyze.py` (all); row 1999 `library/gap-bnfull-astra62.md` L176-L206; row 1992 `library/gap-ec-fable.md` L134-L160, L280-L292; rows 1779 and 1781 (decision sections and RESULT lines); row 1708 `library/gap-largen-build-fable.md` L209-L234; check 1785 `library/gap-purity-directions-check-opus.md` L207-L262; audit 1907 A19; inventory `library/gap-obstruction-inventory.md` rows L1, L10, N1 and Section 8.

---

## L1. LAYER's quenched certificate fails above beta 1 (check 1983, L50-L64)

### Statement checked

Row 1967 Theorem LAYER (`gap-direction-fable.md` L472-L507): for the layer law mu_R of O(4) spins on Z_n^3 in an orthogonal connection R (R_yx = R_xy^T), the Langevin gap is at least 3 - beta sigma(R), with sigma(R) = sup spec A_R on l^2(Z_n^3; R^4). Check 1983 (L50-L64) claims: on a cubic torus of side 2^j b, b >= 3, every orthogonal connection has sigma(R) >= 3(1 - 5^(-j)). So the certificate 3 - beta sigma(R) is negative at every beta >= 1011/1000 when j >= 3, and for every fixed beta > 1 on large enough dyadic sides.

### (1) TRUTH: HOLDS (redone by hand)

PROVED (by hand, here). Let N >= 6 be even. Let J embed fields on the all-even sites E by zero extension. For x, z in E, (J* A_R^2 J)_(x,z) is the sum of R_xy R_yz over two-step paths x -> y -> z.
- Backtracks z = x: six of them (N >= 3 gives six distinct neighbours). Each gives R_xy R_yx = I. Sum 6I.
- Turns x + s e_i + t e_j, i != j: two coordinates are odd (N even keeps parity mod N). Not in E. Removed.
- Straight paths x -> x + s e_i -> x + 2s e_i: the end is in E. On the coarse torus of side N/2 >= 3 the six coarse neighbours are distinct, so each is reached by exactly one path. The block is R'_(x,x+2se_i) := R_(x,x+se_i) R_(x+se_i,x+2se_i). It is orthogonal, and R'_(z,x) = (R'_(x,z))^T.

So J* A_R^2 J = 6I + A_(R'), with R' an orthogonal connection on the coarse torus (check 1983 L58). J is an isometry. For a unit top eigenvector w of A_(R'), the Rayleigh principle gives ||A_R||^2 >= <Jw, A_R^2 Jw> = 6 + sigma(R'). The fine torus is bipartite, so (-1)^|x| conjugates A_R to -A_R and sigma(R) = ||A_R||. Thus sigma(R)^2 >= 6 + sigma(R').

Iteration. Sides 2^j b, 2^(j-1) b, ..., 2b are even and at least 6; the last side b >= 3. On side b, a unit vector at one site has Rayleigh quotient 0 (no loops at a site), so sigma >= 0. Put a_k = 3(1 - 5^(-k)), a_0 = 0. If sigma_k >= a_k >= 0, then sigma_(k+1)^2 >= 6 + a_k >= a_(k+1)^2, hence sigma_(k+1) >= a_(k+1). The middle inequality is, with t = 5^k, 25 t (9t - 3) - 9 (5t - 1)^2 = 15t - 9 >= 0 (hand identity; t >= 1). No square root is needed. So sigma >= 3(1 - 5^(-j)) on side 2^j b. At j = 3, a_3 = 372/125, and 372 * 1011 = 376092 > 375000 = 3000 * 125, so beta sigma(R) > 3 for every beta >= 1011/1000. At j = 2 the bound is 72/25 and 72 * 1011 < 25 * 3000, so j = 3 is needed (the least j is 3 for beta = 1011/1000 and 51/50).

Extension to all large sides (check 1991, L79; Astra, same provider as 1983; re-done here by hand). Lift a side-n connection periodically to side 2^j n. Restrict a top eigenvector to each translate of a box with n - 1 sites per direction and project to Z_n^3. Each site is counted (n-1)^3 times, each oriented edge (n-2)(n-1)^2 times (count checked exactly for n = 3..7 by the script). So sigma_n >= ((n-2)/(n-1)) sigma_(2^j n) -> 3(n-2)/(n-1). At beta = 1011/1000 the certificate is negative on every cube of side n >= 93, and on every side 8b, b >= 3.

Independent note (PROVED here): restricting to tangent vectors does not help a pointwise certificate. For a top eigenvector v of A_R, choose unit u_x orthogonal to v_x at each site (possible in R^4). Then the tangent projection P_u fixes v, so sup_u sup spec (P_u A_R P_u) = sigma(R).

Verdict: HOLDS. Check 1983 L50-L64 is correct as written. The words "on all these tori" at L64 refer to sides 8b, b >= 3, at beta >= 1011/1000; check 1991 removes the divisibility condition for each fixed beta > 1.

### (2) SCOPE: exact

Excluded: for every fixed beta > 1, every n large enough (n > (2 beta - 1)/(beta - 1)), and every orthogonal connection R on Z_n^3 (so every exterior, also the best one), the number 3 - beta sigma(R) is negative. Equivalently, every "edge criterion" "beta sigma(R) < c implies decay", with c <= 3, certifies no connection on large cubes at beta > c/3 (row 1984 Proposition LIN, check 1991). This includes the tangent-restricted pointwise form.

Not excluded:
- The true quenched gap of mu_R at any exterior. L1 is about a lower bound, not about the gap. (A quenched gap uniform over ALL exteriors does fail at beta > 4 G_3, but by a different argument: the flat exterior plus the Frohlich-Simon-Spencer infrared bound, CITED, check 1983 L70-L75; the rational comparison 4 G_3 < 1011/1000 is NOT CHECKED as a proof step there or here.)
- At beta = 1 exactly, and on small tori (check 1991 L81: side 4 has sigma = sqrt 6).
- Bochner bounds that keep the measure weight: a field-dependent one-site constant lambda(|F_x|) under the integral (row 1984 L233 calls the pointwise form useless because F can vanish; the averaged form is ARGUED absent, not refuted), or the dropped mixed terms sum_(x != y) |grad_x grad_y f|^2.
- Other dynamics or Dirichlet forms (heat bath, block dynamics), Dobrushin or cluster criteria with exterior-dependent influence, and local decay with rare-region control at typical exteriors ((T-b) of row 1967; Remark G is ARGUED).
- Annealed bounds that integrate the spatial links.

### (3) CITATIONS broader than the proved scope

| Place | Text | Correction |
|---|---|---|
| FINISH L2061 (row 1984 lead addendum) | "So the non-linear half of (DIA) must gain from integrating the background (annealing), not from a quenched layer gap uniform over exteriors." | "... not from Theorem LAYER's bound 3 - beta sigma(R) or any edge criterion with c <= 3 (check 1983, proved for every exterior); a quenched gap uniform over all exteriors fails only above 4 G_3, by the flat exterior and the cited FSS bound." |
| Briefs `gap-m1r-astra62.item`, `gap-m1r2-astra62.item` | "So a proof of (M-1r) cannot rest on a quenched layer gap that is uniform over exteriors" | Same correction. The first sentence (the certificate fails) is right. |
| FINISH L2069 (row 1992 brief), "proved obstructions you must not repeat" | "a quenched layer certificate uniform over exteriors fails at every beta > 1" | "the LAYER certificate 3 - beta sigma(R) (and edge criteria with c <= 3) is negative on large cubes for every exterior at every fixed beta > 1". Under rule 12 (g) it may now be listed as "checked (row 2025)". |
| Briefs `gap-wide-lit-luna.item`, `gap-oaimath-screen-luna.item` item (O3) | "a random or frustrated gauge background where every quenched bound fails (rows 1967, 1983, 1985)" | "where the quenched LAYER edge bound and the static path-sum and product comparisons of row 1985 fail". Not "every quenched bound". |
| Inventory L108 | "at every beta > 1 on large tori for every exterior" | Correct as written. |
| FINISH L2062 (row 1985), L2070 (row 1993), `gap-ec-fable.md` L47, L53, L255; `gap-dia-fable.md` L45 | name "the LAYER certificate" or "edge criterion" | Within scope. `gap-dia-fable.md` L174 "no background is certified at any beta >= 1" needs check 1991's endpoint correction (beta = 1 and finite sizes are not covered); 1991 already recorded it. |

### (4) COMPUTATION

The load-bearing finite parts are rational inequalities. `ym4d-obscheck-openai-b/L1Dyadic.lean` checks: the recursion inequality 9(5t-1)^2 <= 25t(9t-3) for t = 5^k, k < 40 (`allOK 40 = true`), and separately for k = 0, 1, 2; a_3 = 372/125; 372*1011 > 3000*125 and 124*1011 > 125*1000; and that j = 2 is not enough. Expected `#print axioms`: none, or only `propext` (Nat `decide` reductions). The script `l1_doubling_exact.py` replays exactly (Fractions) the identity J* A_R^2 J = 6I + A_R' on sides 6 and 8 with random rational SO(4) transports w -> a w b^(-1) (189 and 448 blocks), the recursion for k < 60 with the hand identity 15t - 9, and the box count (n-2)(n-1)^2. All pass (`l1_doubling_exact.out`). The identity itself is a path count by hand; the script is a replay, not the proof. No float enters.

### (5) STEERING: justified, with corrected wording

The steer of rows 1984, 1985, 1990, 1992 ("gain from integrating the spatial links; do not rely on the quenched LAYER certificate") is justified for the certificate and for edge criteria with c <= 3. The broader steer away from "quenched layer gaps uniform over exteriors" is also right above 4 G_3, but its basis is FSS at the flat exterior (CITED, comparison unchecked), not L1. No route is wrongly closed. Keep open: quenched bounds at typical exteriors that are not uniform over exteriors (rare-region expansions), and weighted Bochner forms. The reading briefs should not say "every quenched bound fails".

---

## L10. Row 2001 box-gap GUIDE listed as "ruled out"

### Statement checked

Row 1999 (`gap-bnfull-astra62.md` L183-L205): Box(m, kappa) is sum_(e in B) E_nu Var_e h >= kappa Var_nu h for every h, every exterior and every admitted field, with kappa > (beta/sqrt 3)(1 + 6/m). It implies a global heat-bath gap gamma > beta/sqrt 3, and then L = 1/(12 gamma^2) < 1/(4 beta^2), which is (BN'). Row 2001 (`gap-boxgap-guide-astra62.md`) estimates upper bounds on the box gap and the torus gap at beta = 51/50.

### (1) TRUTH: HOLDS as a GUIDE; the estimators are valid population upper bounds

PROVED here (estimator logic, by hand):
- Variational quotient. For the box law with fixed exterior, the operator H_B = sum Q_e has gap = inf over h of E(h)/Var(h), with E(h) = sum_e E Var_e h, which is exactly the left side of (15) (rate one per link). Any one test h gives an upper bound. Pooling components and sites by summing energies and variances keeps an upper bound (each scalar part obeys E_i >= gap Var_i). Estimators: two independent copies at the same exterior give E|d|^2/2 = Var h (d = h(copy 1) - h(copy 2)). One sweep is N = |B| = 3m^3 uniform updates with replacement, and at stationarity old and new link values are independent given the rest, so E[sum of squared changes over a sweep] = 2 E(h). The code does this: `energy += (e1 + e2)/4`, `var += |d|^2/2` (`boxgap.cpp` L247-L254); N is `g.active.size()`.
- Decay reading. P = (1/N) sum_e E_e is self-adjoint and positive (an average of projections), so its centred spectrum lies in [0, 1 - gap/N], and E[d(t).d(t+k)]/E|d|^2 = <h~, P^(kN) h~>/<h~, h~> <= (1 - gap/N)^(kN). So gap <= N(1 - r^(1/(kN))). The code: `-links * expm1(log(rho)/(links*lag))` (`analyze.py`), lags kept inside one half and one replica (`boxgap.cpp` L255-L262). Copy seeds are seed + 2i and seed + 2i + 1, so the copies are independent.
- Sampler: exact conditional (von Mises-Fisher on S^3) with action check 1.6e-14 and moment checks (`data/checks.txt`); beta = 0 controls give 1.009 +- 0.010 against 1.
- Replay: I re-ran `analyze.py` on `data/screen.csv.gz` and `data/torus-repeat.csv.gz` (python3 -I). The corner quotients 0.4644, 0.4635, 0.4745, 0.4651, 0.4643, 0.4836, 0.4614, 0.4722 (sides 9-16) and the torus plane-sum lag-two readings 0.5749, 0.5751, 0.5731 match the note.

Error rule: delete-one-pair jackknife over independent replica pairs, plus a split-half check; five SE; the note says it has no formal coverage. Ratio-estimator bias and burn-in bias are small next to the margins. Margins: box 0.47 against 0.81-0.98 (about 60 SE, factor 1.7 or more); torus 0.575 against 0.5889 (about 10 SE, but only 2.4 percent).

So the GUIDE statements are sound: (a) at the flat exterior and zero field (both admitted), (15) fails for the tested h at every side 9-16; (b) the global heat-bath gap in pattern a (fields 0 or 2 beta, admitted) on tori of side 6, 8, 12 is below beta/sqrt 3. "DEAD at GUIDE level for every tested box side" (L108) follows the criteria fixed before the runs. No number here is a proof.

### (2) SCOPE: exact

GUIDE scope: Box(m, kappa) for this box shape (all three positive links at m^3 tails), sup over exteriors, sides 9 <= m <= 16; sides m <= 8 are PROVED out by row 1999 (L220). The heat-bath chain gamma -> L = 1/(12 gamma^2) at pattern a, on tori 6, 8, 12.

Not covered:
- Sides m > 16, including the proposed m = 64 (threshold (beta/sqrt 3)(35/32) = 0.644). The corner quotient is a local boundary mode, flat in m (0.46-0.48), and every threshold exceeds beta/sqrt 3 = 0.589, so failure at all m is plausible. It is an extrapolation.
- Large tori. (M-1r) and (BN') need tori of side n >= n_0, and Box(m) speaks only about periods >= 2m + 4. The note says so (L98). The flat readings across 6, 8, 12 make extension plausible, not shown.
- Other box shapes or covers, and boxes whose condition is needed only off a small set of exteriors (but note: H_B commutes with exterior functions, so the operator inequality H_B^2 >= kappa H_B needs every exterior in the support; this route really needs the sup form).
- Any route through the heat-bath gap that does not use the bound Var(u_z) <= |z|^2/(4 gamma): for example Lambda <= Var(u_z)/(3 gamma |z|^2) with a separate variance bound, sector gaps, or the Langevin response directly.
- (BN') itself (row 1992 GUIDE: Lambda >= 0.139 against 0.2403; not refuted). Row 2001 says this.

### (3) CITATIONS broader than the scope

| Place | Text | Correction |
|---|---|---|
| Brief `gap-m1r51-astra62.item`, list "Ruled out" | "row 2001 GUIDE (box route and any route through the heat-bath gap with L = 1/(12 gamma^2) dead for pattern a)" | Move out of "Ruled out" (README L20-L25: a GUIDE never stops a lane; rule 12 (g)). Write: "GUIDE, unchecked as a proof, you may challenge it: Box(m, kappa) fails at sides 9-16 at the flat exterior (corner test); the global heat-bath gap in pattern a reads below beta/sqrt 3 on tori 6, 8, 12; larger sides and tori are untested." |
| Brief `gap-bndense-astra62.item` | "Box(m, kappa) is dead at GUIDE level" and "ANY route that goes through the heat-bath gap and L = 1/(12 gamma^2) is dead at GUIDE level for pattern a" | Add "at sides 9-16" and "on tori 6, 8, 12"; "any route" is right only for the chain with Var(u_z) <= 1/(4 gamma). |
| FINISH L2078 (row 2001 lead's read) | "any route to (BN') through the heat-bath gap with L = 1/(12 gamma^2) is dead at GUIDE level for pattern a" | Add "on tori 6, 8, 12". |
| FINISH L2079 (row 2002 brief) | "the heat-bath and box routes are dead at GUIDE level (row 2001)" | "the box route at sides 9-16, and the heat-bath chain L = 1/(12 gamma^2) in pattern a on tori 6-12, read dead at GUIDE level". |
| Inventory L117 | lists the scope correctly | none |

### (4) COMPUTATION

Monte Carlo, double precision, `std::mt19937_64`. Reproducible from `ym4d-boxgap/run.sh` and the stored sums; the analysis replays exactly from the data. It is not exact and not a proof; no Lean is relevant. An exact refutation of Box(m, kappa) would need an exact bound on a law of a 3D gauge box; I did not attempt one.

### (5) STEERING

"DEAD at GUIDE level" is justified for the tested sides with the pre-fixed rule. Listing it under "Ruled out" is not justified by rule 12 (g) and README L20-L25. The practical steer away from the printed Box(m, kappa) is reasonable as a priority choice (large margin, local corner mode). The steer away from "the heat-bath route" is broader than the evidence: the 2.4 percent margin applies only to the chain with the variance bound 1/(4 gamma), on three small tori. Keep open: heat-bath (or Langevin) gap bounds combined with a separate variance bound for the linear sources u_z, and (BN') by any non-gap route.

---

## N1. Large N parked on "no bridge from large N to N = 2"

### Statement checked

Row 1779 (Astra, `gap-purity-direction2-astra62.md` L11, L31, L35-L44, L147): park large-N continuation as a route to rank two; ARGUED. It also proves a conditional "bridge across ranks" (L31): D_(N,1/2) <= h - delta plus a return estimate |log Z_0(s) - log Z_(N,1/2)(s) - c_K s| <= delta/3 at s = u, 2u gives D_K <= h; "No ladder supplies the return estimate." Row 1781 (Neon, `gap-purity-direction-neon.md` L72-L79, L252): STOP LD, PS, THM-T and large-N LANGEVIN; reason 1 "zero bridge to N = 2"; reason 2 "large-N Wilson is strictly harder than SU(2)".

### (1) TRUTH: narrow reading HOLDS; broad reading GAP (not proved, not provable as a no-go in this form)

PROVED here by inspection of the targets: the four parked ladders target statements for N >= N_0(lambda) with N_0 > 2 by construction (LANGEVIN.md L3 "uniform in volume and rank for N >= N0(lambda)"; THM-T.md L14 rank count N0; LD.md L11 "enough for some N0"; row 1708 L211 "No comparison, no interpolation in N: N0 exceeds 2 by construction, and the frame has no monotonicity in N"). So completing them gives no SU(2) statement. I found no rank-reduction theorem in the ladders, the crux card or the band ledger. Row 1779's own bridge is conditional on a return estimate that no ladder supplies. Narrow reading: "no bridge on file, and the parked ladders' targets cannot give one" HOLDS.

Broad reading, "there is no bridge from large N to N = 2": GAP. It is a claim about all arguments. Rows 1779 and 1781 give no proof, and row 1779 states a sufficient bridge condition that is open, not refuted. Audit 1907 A19 (Opus) grades it ARGUED and advises "demote". Check 1785 checked only the proved pieces and Part C (the listed large-N obstructions are void or absent at SU(2), with 1740 numerical only and the 1753 second well a real SU(2) obstruction).

Neon reason 2 ("strictly harder") is ARGUED and does not follow: obstructions that are void at N = 2 do not transfer to SU(2), which says the two problems differ, not that one is harder (large N also has the small parameter N^-2).

### (2) SCOPE: exact

What is established: (i) the targets of LD, PS, THM-T and large-N LANGEVIN do not include N = 2; (ii) no rank bridge is on file; (iii) the specific large-N obstructions are void or absent at SU(2) per check 1785 Part C (so they also do not argue against SU(2) routes).

Not excluded: estimates with constants uniform in N >= 2 (they would include N = 2 directly); a proof of row 1779's return estimate; group-comparison inequalities between SU(N) and SU(2); LOOPEQ, which row 1779 only redirects (LQ5 reaches bare SU(2) through beta_W = 69/250). The tools that transfer (Lemma 1 at N = 2, (X3), LV5e at fixed N = 2, the one-well geometry) were kept by both rows.

### (3) CITATIONS broader than the scope

| Place | Text | Correction |
|---|---|---|
| `ladders/SU2.md` L3 | "Reason: no bridge from large N to N = 2" | "Reason (ARGUED, a priority decision, not a no-go): the parked ladders target N >= N_0 > 2 with no monotonicity in N (row 1708 L211), no rank bridge is on file, and row 1779's conditional bridge needs a return estimate that no ladder supplies." |
| FINISH L1862 (row 1781 RESULT) | "no bridge from large N to N = 2" and the reason "strictly harder" | "no bridge on file"; drop "strictly harder" as a reason. |
| Inventory L102 | grades it ARGUED | correct |
| `ladders/README.md` L15, ledger L93 | "PARKED as routes to rank two" | within scope |

### (4) COMPUTATION

None is load-bearing. No script or Lean is needed.

### (5) STEERING

Parking is a priority decision, and it is justified as one: finishing those ladders would not reach N = 2 without a new open bridge. It is not a closure. Under rule 12 (g) the briefs should list it as "ARGUED parking; unchecked as a no-go; you may challenge it". No route needs to reopen as a campaign lane. But a proposal with N-uniform constants, or one that targets row 1779's return estimate, must not be rejected by citing "no bridge".

---

## Summary table

| ID | Truth | Exact scope | Broader citations | Exact / Lean status | Steering verdict |
|---|---|---|---|---|---|
| L1 | HOLDS (dyadic bound and its all-sizes extension redone by hand) | For each fixed beta > 1, on every large cube, every orthogonal connection (every exterior, also the best) has 3 - beta sigma(R) < 0; same for edge criteria with c <= 3 and for the tangent-restricted pointwise form. Silent on the true quenched gap, on beta = 1, on small tori, on weighted Bochner forms, other dynamics, rare-region and annealed bounds. | FINISH L2061 and briefs gap-m1r / gap-m1r2 ("quenched layer gap uniform over exteriors"); FINISH L2069 ("a quenched layer certificate"); briefs gap-wide-lit-luna, gap-oaimath-screen-luna ("every quenched bound fails"); gap-dia-fable L174 endpoint (already corrected by 1991) | Exact script passes (`l1_doubling_exact.py`); Lean `L1Dyadic.lean` written, NOT YET REPLAYED | Justified for the certificate; the broader "uniform quenched gap" steer rests on FSS above 4 G_3 (cited), not on L1. No route wrongly closed; fix wording. |
| L10 | HOLDS as GUIDE: estimators are valid population upper bounds in the units of (15); analysis replays; error rule adequate for a GUIDE | Box(m, kappa), this shape, sides 9-16, flat exterior, zero field; heat-bath chain L = 1/(12 gamma^2) in pattern a on tori 6, 8, 12 (margin 2.4 percent) | Brief gap-m1r51 lists it under "Ruled out"; brief gap-bndense and FINISH L2078, L2079 drop the size limits and generalize "the heat-bath route" | Monte Carlo (reproducible, not exact); no Lean applies | "DEAD at GUIDE level" justified for tested sides; "Ruled out" not justified (rule 12 (g), README L20-L25). Reopen: heat-bath or Langevin gap plus a separate variance bound for u_z; (BN') by other routes. |
| N1 | Narrow ("no bridge on file; the parked targets exclude N = 2"): HOLDS. Broad ("no bridge exists"): GAP, ARGUED only | The four ladders cannot give an SU(2) statement as targeted; no rank bridge on file; listed large-N obstructions void at SU(2) | SU2.md L3 and FINISH L1862 state "no bridge" without "on file"; Neon's "strictly harder" | None needed | Parking justified as a priority choice, not as a no-go; N-uniform estimates and row 1779's return estimate stay admissible. |

RESULT: L1 HOLDS (check 1983's bound sigma(R) >= 3(1 - 5^-j), and 3(n-2)/(n-1) on all sides, redone by hand; exact script passes; Lean L1Dyadic.lean awaits Mac mini replay) but is cited too broadly as excluding "quenched layer gaps" or "every quenched bound" (the uniform-quenched-gap steer rests on cited FSS above 4 G_3, not on L1); L10 HOLDS as a GUIDE (valid upper-bound estimators, analysis replays) but is wrongly listed as "ruled out" and its size limits (box sides 9-16, tori 6-12, 2.4 percent margin) are dropped in briefs; N1 HOLDS only as "no bridge on file" (GAP as a no-go; parking is a justified priority choice, not a closure). No item FAILS; no route needs reopening as a lane, but the heat-bath-gap-plus-separate-variance route and N-uniform estimates must not be excluded.
