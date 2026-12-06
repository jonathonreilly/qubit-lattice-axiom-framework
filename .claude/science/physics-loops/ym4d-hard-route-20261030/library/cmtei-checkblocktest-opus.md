# Check of row 2247 (cmteh-nexitc-astra62): a Wilson block test that survives a time join

FINISH row 2265, committee Phase I probe. Checker: Claude Opus 5.5 (this run), one check.
I read no other review of row 2247.

Object: `LANE/library/cmteh-nexitc-astra62.md` (647 lines, written by Codex gpt-6.2-astra),
LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.
Record checkout: `~/ym4d-lead/clone` at `42ce00bf7be9`. The note cites `e987aabcf06c`. That
commit exists. I read the cited ranges at the current checkout.

Sources I read in full or in the cited range:
- the whole note, L1-647;
- `library/cmte-pressure-opus.md` L105-140 (reduction R-E and the sufficient form of the entrance);
- `library/cmte-contraction-opus.md` L60-92 (the contraction route);
- `library/gap-wpar-astra62.md` L110-175 and L200-215 (coexistence input and the variance test);
- `library/cmteg-exit-opus.md` L38-121 (Lemma MIX, Lemma TW, Theorem K);
- `library/gap-p4-band-carbon.md` L91-104 (flat-wall slab definitions);
- `ym4d-cmteh-nexitc/R2247Margin.lean` (all 89 lines; SHA-256 matches the note).

Labels: PROVED = complete written proof; CHECKED = checked line by line by Claude Opus 5.5 in
this run; RE-DERIVED = I reached the same statement by a different route; ARGUED, GUESSED,
CITED as in the process appendix.

## Verdict table

| # | Lines | Verdict | Label after this check | Correction or note |
|---|---|---|---|---|
| 1a | L25-48 profile mixture (1) | HOLDS | CHECKED; RE-DERIVED | Re-derived (1) from Z'/Z and Z''/Z of the finite sum. The constant conjugation g A g^{-1} = -A (exists in SU(2)) maps the pinned wall exp(θA) to exp(-θA), fixes the identity wall, Haar and every plaquette trace. So each Z_σ is even, s_σ = 0 and H_w = Σ π_σ H_σ. No time-reflection symmetry of the profile is used. Agrees with cmteg-exit-opus.md L38-56. |
| 1b | L50-61 coexistence input | HOLDS AS CITED | CITED (gap-wpar-astra62.md L114-171) | Faithful to the source. The 1/5041 bound is itself a CITED implication there: it uses the row-1917 seed-persistence argument. The note says so (L58-60). Not re-proved here. |
| 1c | L63-76 consequences | HOLDS | CHECKED | Telescope 16a_0 - a_4 = Σ_j 2^{3-j}(2a_j - a_{j+1}) re-derived. log(1+1/5041) ≥ 1/5042 by log(1+x) ≥ x/(1+x). 16(7/10)^16/1050 < 1/5042 is the Lean fact twin_contradiction. The contraction is cited from cmte-contraction-opus.md L85-90 (d_Q(2^J D) ≤ (7/10)^{2^J}/1050); used with J = 4. Upper telescope Φ_2 ≤ 2Σ 2^{3-j}Θ_j matches cmte-pressure-opus.md L127-130. |
| 1d | L78-87 quantifier | HOLDS | CHECKED (logic); depends on CITED 1b | b_* ∈ [1,R] and R b_* ≤ R^2 ≤ β, so every label profile lies in [1,β]. Same as Theorem K of cmteg-exit-opus.md L85-99. It is a statement about an implication on the class of positive-type weights; it says nothing about the Wilson exit. The note says so (L85-86). |
| 1e | L89-107 what χ reads | HOLDS WITH CORRECTION | CHECKED | Var M = 1/4 - E[M(1-M)]; E Var(M\|U) ≤ 1/(24V); Var F ≥ 15/64 - 1/(24V) ≥ 3/16; χ ≥ 6V Var F because F = (6V)^{-1} Σ_p h(u_p) with h a class function in [0,1]. Between-state variance (1/2)^2/4 is correct. **Correction:** the source gives E[M(1-M)] ≤ 1/64 only "for all sufficiently large even L" (gap-wpar-astra62.md L118). The note's L91-94 says "on the individually balanced even tori" without that qualifier. The lower bound on χ holds on those large tori only. |
| 2a | L111-146 setup, sectors, positivity | HOLDS | CHECKED; RE-DERIVED (sewing) | Re-derived K^n_h K^n_l = K^n_{h+l} from simultaneous centre invariance K(cx,cy) = K(x,y) (a global centre flip of one sheet keeps every plaquette). Spatial plaquettes contain 0 or 2 links of a flipped sheet, so W is centre invariant. Kernels are symmetric under time reflection. Top vector unique, positive, centre invariant (Jentzsch argument as written). |
| 2b | L148-182 measured family | HOLDS | CHECKED | Each boundary spatial link meets exactly one temporal plaquette in an open slab, so (2) is exact. P_v = e^{-2β} Σ_{j<k} z^j/j!, z = β(2 + v·s) ∈ [0,4β], is a degree-(k-1) polynomial in s, so the reading needs only the moments of order < k. P_v ≥ e^{-2β} > 0. |
| 2c | L184-202 uniform price (4) | HOLDS | CHECKED; RE-DERIVED | P_v/F_v = Pr{Poisson(z) < k}. Chernoff with λ = log(k/z): tail ≤ e^{-z}(ez/k)^k ≤ 2^{-k} since ez/k ≤ 4eβ/k ≤ 1/2. Pointwise bracket (1-ε)F ≤ P ≤ F survives any average, so each log mean moves by at most γ and each supremum by at most γ. γ ≤ ε/(1-ε) ≤ 2ε, and 2M 2^{-k} ≤ 1/128 from 2^k ≥ 256M. |
| 3a | L206-273 exterior and both fluctuations | HOLDS | CHECKED | (5) is the exact law of the separating slice. (6) is the law of total variance with conditional independence. (7) re-derived: K(x',z)/K(x,z) = π(L), K(x,z')/K(x,z) = π(R), K(x',z')/K(x,z) = π(LR). Only the semigroup identity is needed for (7); the raw-cut representation at L215-224 and L262-273 is correct (I re-derived Y = aU and the one-seam density) but no later step uses it. |
| 3b | L275-300 contraction (8) | HOLDS | CHECKED; RE-DERIVED | Telescoping gives Δ ≤ B. Cauchy-Schwarz with sd ≤ (range)/2 and mean ≥ min gives \|Cov\|/(πL πR) ≤ (e^p-1)(e^q-1)/4. The first line of (8) needs the x↔x' swap of L287-288: if the covariance is negative, the reciprocal ratio is the same four-pin ratio at base pin x', with the same oscillation bound, and its covariance is positive. Without the swap one only gets e^Δ - 1 ≤ c/(1-c). With it, (8) holds as written. Second line: b_{h+l,e} ≤ log(1 + (e^{b_{h,e}}-1)(e^{B_l}-1)/4), then Σ(e^{b_e}-1) ≤ e^{Σ b_e} - 1 and (4). |
| 3c | L302-309 numerical margin | HOLDS | CHECKED; Lean (own encoding) | 1/64 + 1/128 = 3/128 < 1/32; e^{1/32} - 1 ≤ (1/32)/(31/32) = 1/31; (1/31)^2/4 = 1/3844; 1/128 + 1/3844 < 1/64. Statement is at fixed spatial periods only, as the note says. |
| 4a | L313-332 neutral trace (9) | HOLDS | CHECKED; RE-DERIVED | Four-pin bound with x' = z, z' = x and symmetry gives K(x,z) ≥ e^{-Δ/2} g(x) g(z). Rayleigh at g: ⟨g,Kg⟩/‖g‖² ≥ e^{-Δ/2} Z_S and ≤ ‖P_S T^N‖ = λ_0^N. √(1+c) - 1 ≤ c/2 gives (9). Diagonal integral = Tr(P_S T^N), so every state counts with its multiplicity; no overlap assumption. 1/7688 = (1/31)^2/8. |
| 4b | L334-356 charged budget (10), four shapes | HOLDS | CHECKED; Lean | 1 + Θ_all = (1+Θ_n)(1+ρ) since all sectors share λ_0 (top is neutral). (1+1/7688)(1+1/6000) < 1 + 3/10000 (Lean, product form). 2·15·3/10000 = 9/1000. The charged bound is an input on the periodic box; not proved. |
| 5 | L358-420 strong coupling | HOLDS | CHECKED; Lean (window N = 64..95 directly) | Influence c_ij = β n_ij: oscillation of the changed log density ≤ 4β n_ij, and d/dτ P_τ(E) = Cov(1_E, ψ) ≤ osc/4. Row sum 6·3·β = 18β. Coupled random-scan heat bath from the two Gibbs laws; upper recursion; Σ C^n b ≤ 1 by induction; w_i ≤ q^{dist} by induction on distance; reading at distance ≥ h-1; range of reading [e^{-2β}, e^{2β}]. Neutral case by convex combinations. Margin: 3·24N^3·(1/8)·2^{1-⌊N/2⌋} = 9N^3 2^{1-⌊N/2⌋} ≤ 1/64 for N ≥ 64. |
| 6 | L422-485 ordered tail (11a) | HOLDS | CHECKED | D Markov (D1 = 1). J is a Gram kernel; J^j positive; rank of D_s ≤ C(4M+s-1, s-1). Diagonal J(x,x) = 2M gives the Poisson trace formula; A(β) ≥ 1. Compression by WP_* does not increase the trace of the positive remainder. λ_0 ≥ e^{-2βM} from Rayleigh at W^{-1}1. Ky Fan step re-derived: Tr T = Tr(QTQ) + Tr((1-Q)(T - T_s)(1-Q)), Tr(QTQ) ≤ top R_s eigenvalues. (e^{3βM} 2^{-s})^N ≤ 2^{-sN/2} ≤ 2^{-16}. The tail starts at index R_s, which is astronomically large; it says nothing about low states. The note says so. |
| 7 | L487-573 inversion-odd word | HOLDS | CHECKED; Lean (edge lists replayed) | Walk closes; six distinct links. Non-coincidence: a+C = b-C forces (a_2,a_3) = (b_2-1,b_3) from the direction-2 bases and (b_2,b_3-1) from the direction-3 bases, impossible mod n ≥ 2. Stabilizer of {0,1} on Z_n is trivial for n ≥ 3. Orthogonality by flipping an unpaired link; E(tr U)^2 = 1. Inversion composed with translation fixes any class reading of a plaquette and flips G, so the overlap is zero. DG = r_β^6 G (each link enters linearly; the conjugate of a unit quaternion is linear). Rayleigh ≥ r_β^6 e^{-2βP}; the odd subspace is orthogonal to the even vacuum. (13): Var = ∫J^2/Z = ‖J‖²_HS/Z; matrix element r_β^6 ∫W^2G^2 > 0. 2×2 example: ratio ≤ η, four-pin log = 3 log(1/η). Face ratio formula correct. |
| 8 | L575-599 open inequality (14), other shapes | HOLDS (statement and reduction) | ARGUED (open, as labelled); reduction CHECKED | Translation by one sheet is a slice gauge transformation (gauge −I on one plane), so P_n keeps translation and cubic symmetry. On N^3 all M = 3N^3 suprema are equal, so B ≤ 1/64 ⟺ per-link ≤ 1/(192N^3). On Σ_j, B = V_j Σ_i ω_{h,i} with ω computed **on that shape**. "Same supremum" means the same definition, not the same value as on N^3. The per-link requirement there is 2^j times stricter (V_j = 2^j N^3). (14) is the first open step, not the only one: the three other shapes and ρ ≤ 1/6000 on each shape are also open. See the plausibility warning below. |
| 9 | L601-646 Lean replay | HOLDS (replay reproduced) | CHECKED (kernel, this run) | See the section below. The 14 theorems are integer identities and two edge lists. They are the integer margins the proofs use. None of the analytic steps is in Lean. |

## Item 9 in detail: what the kernel checked

I replayed `R2247Margin.lean` (SHA-256 `566328f2…9ac2`, same as the note) on the Mac mini,
folder `/Volumes/SANDISK SSD/lean-replay/r2265`, Lean 4.36.0, `lean -j1 -M 4000`, free memory
67% before the run. Exit 0. Verbatim output:

```text
'R2247.twin_contradiction' does not depend on any axioms
'R2247.balanced_variance' does not depend on any axioms
'R2247.tolerance_budget' does not depend on any axioms
'R2247.propagated_budget' does not depend on any axioms
'R2247.sewing_denominator' does not depend on any axioms
'R2247.charged_margin' does not depend on any axioms
'R2247.four_shape_margin' does not depend on any axioms
'R2247.strong_prefactor' does not depend on any axioms
'R2247.link_constants' does not depend on any axioms
'R2247.strong_initial_pair' does not depend on any axioms
'R2247.strong_pair_step' does not depend on any axioms
'R2247.ordered_tail_budget' does not depend on any axioms
'R2247.chair_edges' does not depend on any axioms
'R2247.inverted_chair_edges' does not depend on any axioms
```

What each statement is, and where the proof uses it:
- `twin_contradiction`: 16·7^16·5042 < 1050·10^16, i.e. 16(7/10)^16/1050 < 1/5042 (L73). Used.
- `balanced_variance`: 15·24 − 64 ≥ 3·4·24, i.e. 15/64 − 1/24 ≥ 3/16 at V = 1. The proof needs V ≥ 81; the
  bound is monotone in V by hand. Used (worst case).
- `tolerance_budget`: 2·128 = 256 and 3·32 < 128, i.e. 2M/(256M) = 1/128 and 3/128 < 1/32. Used.
- `propagated_budget`: 64(3844+128) < 128·3844 and 4·31^2 = 3844, i.e. 1/128 + 1/3844 < 1/64. Used.
- `sewing_denominator`: 8·31^2 = 7688. Used.
- `charged_margin`: (6000+7688+1)/(6000·7688) < 3/10000. Used.
- `four_shape_margin`: 3/10000 < 1/3000 and 2·15·3/10000 = 9/1000. Used.
- `strong_prefactor`, `link_constants`: 3·24/8 = 9; 2(4−1)·3 = 18; 36 = 2·18; 4β ≤ 1/9; 9−1 = 8; 3·64 = 192. Used.
- `strong_initial_pair`: 64·9·65^3 ≤ 2^31. Used (N = 64, 65).
- `strong_pair_step`: 5^3 ≤ 2·4^3, i.e. (5/4)^3 < 2. Used for the step N → N+2.
- `ordered_tail_budget`: 2^16 = 65536 (and an unused 3000 < 65536). Used.
- `chair_edges`, `inverted_chair_edges`: the based edge lists of C and −C. Used as data for the
  non-coincidence argument. The argument itself (no translation matches them; trivial stabilizer)
  is by hand, and I re-did it above.

Not in Lean (hand proofs, all checked above): both Poisson tail bounds, e^{1/32} − 1 ≤ 1/31, the
covariance identity (7), Cauchy-Schwarz, the x↔x' swap, the Rayleigh step (9), Dobrushin, the rank and
Ky Fan steps, the parity arguments, and monotonicity in N of the strong-coupling bound beyond the
two-term step inequality.

Own Lean file `R2265Check.lean` (independent encodings, same folder), exit 0, verbatim:

```text
'R2265.join_margin' does not depend on any axioms
'R2265.trace_denominator' does not depend on any axioms
'R2265.charged_product' does not depend on any axioms
'R2265.strong_window' does not depend on any axioms
'R2265.doubling_instance' does not depend on any axioms
'R2265.doubling_C3' does not depend on any axioms
```

`join_margin`: 3844 + 128 < 2·3844. `charged_product`: 7689·6001·10000 < 10003·7688·6000.
`strong_window`: 64·9·N^3·2 ≤ 2^{⌊N/2⌋} for every N in 64..95 by direct evaluation (a different
route from the pair-plus-step argument). `doubling_*`: margins of the answer below. Log:
`scratchpad/cmtei-checkblocktest-opus/lean-replay.log`.

## Plausibility warning on (14) at fixed r (ARGUED, not a verdict on any item)

The propagation theorem is correct. Its base case is the problem. (14) asks that one boundary link
respond to an **arbitrary** far-pin change by at most 1/(192N^3), with N = rL^K → ∞ at fixed r.

ARGUED (saddle-point / Gaussian zero-mode heuristic, not a proof). Take near pin x = identity, far pin
y = identity and y' = y with every direction-1 far link multiplied by exp(θT). y' is flat, so it changes
no spatial action. In the quadratic approximation the zero-momentum direction-1 mode X (mean link angle)
has an h-step kernel ∝ exp(−βV(X_top − X_bottom)^2/(2h)) up to constants, or with a finite-volume energy
E (in lattice units, E ≈ c(r)/N) a Mehler kernel with cross coefficient βV·E/sinh(Eh). One near link
moves X_bottom by φ/V. The far change moves X_top by θ. The four-pin log is then about
β φ θ E/sinh(Eh) ≈ (β/N)·f(r) with f(r) > 0 fixed by the physical size. So the single-link response
scales like one power of the lattice spacing, β/N, while (14) needs N^{-3}. The sum B is then about
3βN^2 f(r), which grows without bound along the calibrated cutoffs at fixed r.

If this heuristic is right, (14) fails at fixed r for all large K, and the test of items 2-3 cannot be
the base case. This is exactly the "cost of testing all pins" the note itself flags at L561-566. The
heuristic ignores non-Gaussian effects and the neutral projection; these change f(r) but I see no
mechanism that changes the power of N. Before further attacks invest in (14), someone should check this
scaling. A thermal (pin-averaged) version of the test would avoid this sup, but the Rayleigh step (9)
uses the pointwise lower bound K(x,z) ≥ e^{-Δ/2} g(x) g(z), which needs the sup.

## Question: can the test reproduce itself under spatial doubling as well as under a time join?

**Answer: OPEN.** First missing estimate: a comparison of the single-link far-pin response between a
spatial torus and its double at the same height and coupling.

Reason there is no proof from the present tools (ARGUED). The time join works because of the exact
semigroup identity K_h K_l = K_{h+l} on a fixed spatial torus. No such identity relates the kernel on
Σ' = 2Σ to kernels on Σ. A join along a spatial axis would need pins on spatial slices. Its interface
runs through the whole time extent and so touches the near pin x; a sup over that interface includes
links adjacent to the changed link, with O(β) effect, so a child test of the same form cannot be small.
Also B is extensive: it sums M = 3V single-link suprema against a fixed threshold.

Conditional closure (PROVED given (H_C)). Let Σ = N^3, Σ' = (2N)^3, heights h = ⌊N/2⌋, l = ⌈N/2⌉,
exact (untruncated) tests B. Hypothesis (H_C): for some C ≥ 1/4 and every height m, the single-link
supremum b_m on Σ' is at most C times b_m on Σ (all links are equivalent by symmetry on cubic tori).
Then B_m(Σ') = 24N^3 b_m(Σ') ≤ 8C B_m(Σ). Suppose B_h(Σ), B_l(Σ) ≤ ε ≤ 1/(64C^2). Put x = 8Cε ≤ 1/(8C) ≤ 1/2,
so e^x − 1 ≤ x/(1−x) ≤ 2x. The second line of (8) without truncation, applied on Σ' with h + l = N, gives
B_N(Σ') ≤ (e^x − 1)^2/4 ≤ x^2 = 64C^2 ε^2 ≤ ε. Both heights of the next scale equal N, so the hypothesis
reproduces at side 2N. (C = 1, ε = 1/64 and C = 3, ε = 1/576 are kernel-checked instances.) So the test
does reproduce under full 4D doubling with a quadratic gain, but only given (H_C) at each scale. (H_C) is
the first missing estimate. Nothing on file proves it. The strong-coupling bound (11) is
volume-independent, which is consistent with (H_C) at β < 1/18 but does not prove a comparison. The
warning above concerns the base ε, not (H_C).

Side fact used for uneven heights (PROVED): b_{h+1,e} ≤ b_{h,e}, because
K_{h+1}(x',z)/K_{h+1}(x,z) is an average of K_h(x',y)/K_h(x,y) under a z-dependent law, so its range in z
lies inside the range in y.

## Summary of corrections

1. Item 1e: the contour bound E[M(1−M)] ≤ 1/64, and so χ ≥ 6V·3/16, holds on balanced even tori of
   sufficiently large side only (gap-wpar-astra62.md L118). Add that qualifier at L91-94.
2. Item 3b (clarification, no change in result): the first line of (8) is valid only with the x↔x' swap
   stated at L287-288; a reader who skips it gets e^Δ − 1 ≤ c/(1−c) instead.
3. Item 8 (clarification): on Σ_j the per-link requirement is 1/(64·2^j N^3) summed over the three
   directions, up to 8 times stricter than (14). (14) on N^3 is necessary, not sufficient.

RESULT: The propagation theorem of row 2247 (items 2-4) HOLDS, checked line by line by Claude Opus 5.5 with sewing, (7), the Cauchy-Schwarz bound, the x↔x' swap and the Rayleigh step re-derived: two children with truncated test ≤ 1/64 on one spatial torus give a joined block with test < 1/64 and neutral excited trace ≤ 1/7688, and with ρ ≤ 1/6000 the full trace < 3/10000. Items 5-7 also HOLD (strong coupling for N ≥ 64 at β ≤ 1/36; ordered tail ≤ 1/65536 beyond index R_s; odd six-link channel). Item 1 HOLDS with one missing qualifier (large balanced tori in 1e). All 14 Lean theorems replay with exit 0 and no axioms; they are only the integer margins and two edge lists. Nothing failed. The first unproved step remains (14), with the other three shapes and the charged bound also open; an ARGUED zero-mode heuristic says the single-link response to an arbitrary far pin scales like β/N, not N^{-3}, so (14) at fixed r probably fails along the calibrated cutoffs and should be checked before it is used as a base case. Spatial doubling of the test is OPEN: it reproduces with a quadratic gain given a per-link volume comparison (H_C), which is the first missing estimate.
