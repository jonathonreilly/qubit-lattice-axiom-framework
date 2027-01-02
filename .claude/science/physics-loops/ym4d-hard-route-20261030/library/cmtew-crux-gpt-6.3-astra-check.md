Anthropic claude-fable-5-2, max effort (laptop subagent, as launched), lane clone read between commits f20a26a24847 and 801e8abc34b9 (the lead commits in parallel; INPUT fixed at sha256 ae9fbd8c3d1db0e1d40a679e9fa08ae59ed14c7e8ba74ada2be3e1ffe7e91d0c, last changed in 45f9b4de3), FINISH row 2441, order-2 check of row 2437 (`library/cmtew-crux-gpt-6.3-astra.md`, OpenAI gpt-6.3-astra max), a check of correctness and scope, not an audit.

Labels. PROVED: I redid the proof line by line in this run. CHECKED (by whom): a check on file by another model, which I name. CITED (file and line): taken from a source that I read but did not re-derive. ARGUED: an argument without a full proof. GUESSED: a guess. "INPUT" is `library/cmtew-crux-gpt-6.3-astra.md`; "INPUT n" is its line n. A dagger (†) marks a verdict that could be used to deny credit or to stop a line; see the rule-14 note at the end of section 6.

## 0. What was read

- The check brief (`~/ym4d-lead/committee/X-opus/run/prompt-check-2441.txt`) and BRIEF (`~/ym4d-lead/committee/W-opus/brief-crux.txt`), both in full.
- INPUT (684 lines), in full, twice.
- Primary sources that INPUT uses, at the point of use: `library/cmtek-checkuvanchor-astra62.md` 1-110 (row 2306); `library/cmteu-check-coarse-links.md` 26-34, 116-124 (row 2343); `library/cmtem-spatial-trace.md` 50-150, 296-312 (row 2319); `library/cmteo-check-sources.md` 12-26 (row 2325); `library/cmtep-check-crux-carbon.md` 25-60, 118-136 (row 2334); `library/gap-constraints-max.md` 405-445 (row 962, Lemma SHIFT); `library/gap-rotgeom-opus.md` 265-290, 310-346 (row 963) and `library/gap-rotgeom-check-astra.md` 100-116, 341-348; `library/am1-port.md` 40-66; `library/cmtej-neutralprop.md` 145-160 (row 2281); `library/gap-solve9-astra62.md` 1-232 (row 1161) and `library/gap-solve9-check-opus.md` 413-431 (row 1162); `library/gap-solve8-astra62.md` 19-40 (row 1157); `library/gap-seed-shape.md` 1-12, 28-82 (rows 705, 707); `ym4d-cmteu-kernel-seed/GapChain/SeedStatement.lean` 22-38, `SeedContraction.lean` 370-396, `SeedConsumer.lean` 128-156; `library/cmteu-kernel-seed-check.md` 15-41 (row 2348); `lean/gapchain/GapChain/Stage0.lean` 146-152, 238-246.
- For the novelty test: `library/cmtej-checkneutralprop-astra62.md` 92-136 (row 2297); `library/cmtew-crux-fable-5-2.md` (row 2431; its outline and 183-260); `library/cmtew-crux-fable-5-2-check.md` (row 2434; 1-60, 96-163), also as the model for this file; the ledger text of FINISH rows 707, 780, 783, 843, 962, 963, 1157, 1160-1163, 1948, 1953, 2080, 2206, 2241, 2245, 2252, 2254, 2263, 2281, 2297, 2299, 2306, 2319, 2325, 2330, 2334, 2338, 2343, 2344, 2348, 2417, 2420, 2431-2442 (each to a cut of at most 2500 characters) and the head of the yardstick line. I did not open `library/cmtew-crux-carbon.md` or its check (rows 2432, 2433); for them I use the ledger text only.
- Row 2440 is an earlier check of this return. Its ledger row says that the lead stopped it before any verdict and kept its partial file outside the repository. I read that ledger row and nothing else of it.
- Not read: committee reports; other files in the committee folders; `library/cmtex-slab-check*.md`; `library/cmtex-slice-guide*.md`; any other check of this return.
- The Sussman-Alpoge release environment is not available to me. I did not open the release. Section 11 lists what this leaves unverified.

## 1. Repo search

I ran greps over `LANE/library/*.md` (excluding INPUT and the files that I may not read) for the new tools of the return. Patterns and nearest hits:

- "rational shear", "profinite", "mixed time", `K* = UK`, "q-th harmonic", "all twists tend", "nearby odd", "sum of energies": no file.
- "residue class", "momentum residue": hits in unrelated contexts only (for example `cmteu-campaign-check-1.md`, `gap-band-mid-neon.md`); no comparison of a momentum residue class between neighbouring periods.
- "Lemma SHIFT", "sheared torus": `gap-constraints-max.md` (row 962) and `gap-rotgeom-opus.md` (row 963) have the lattice relabelling and the diagonal geometry. Row 963 left the finite-torus trace of the diagonal operator ARGUED (its lines 343-345), and its check left it open ("finite-torus trace construction remains open", `gap-rotgeom-check-astra.md` 344).
- "Ky Fan", "second level": `gap-solve8-astra62.md` 25-31 (row 1157) has the single second-level comparison 1 - lambda_(chi,2)^s >= (1/4)(1 - rho^s). `cmtem-spatial-trace.md` 140-149 and `cmtep-crux-carbon.md` 144 use Ky Fan for harmonic counting. No sum over d levels with multiplicity.
- "aligned comparison", "nonzero momentum": `cmtem-spatial-trace.md` 305-308 (row 2319) states that no spectral comparison between the aligned side D and the nearby odd side is known. `cmtep-check-crux-carbon.md` 124-134 (row 2334) proves the large-order bound on the aligned boxes and leaves the low-order branch without a bound.
- "twist zero", "identity theorem", "Montel": no propagation of a vanishing twist ratio across aspect ratios.
- "2^-45", "240": `gap-solve9-astra62.md` 215-226 (row 1161) is the source of the 2^-46 and 2^-45 thresholds. `cmtej-checkneutralprop-astra62.md` 94-108 and 133 (row 2297) has the bridge Phi_2(n) <= 240 S_w(n/2; n^3), the conclusion Phi_2(n) < 240/2^19 in the periodic branch, and the converse with a fixed enlargement of the side, for October.

Conclusion (CITED greps; a grep cannot prove absence): the tools in sections 2, 4, 5 (without divisibility), 6 (finite-torus diagonal trace), 7, 8 (sum form), 9 and 11 of INPUT (the projected comparisons (29), (30)) are not on file. The pattern "a neutral short-time trace plus a selection of the twist branch gives the seed, and conversely after a fixed enlargement" is on file (rows 1161, 2281, 2297, 2431).

## 2. Faithfulness and order of quantifiers

**What the return fixes.** The Sussman-Alpoge (SA) family only. One odd L from the simultaneous choice of row 2306, then M and delta as the construction chooses them, with 8 <= 2 L^M; one g0 with 0 < g0 < delta. Cutoff a = L^-k. Coupling beta = betaAt(L, M, k, g0) on every lattice in the argument, aligned or not. Weight prod_p exp(-beta (1 - Re tr U_p / 2)), probability Haar on each link, one factor per geometric plaquette, unnormalized Z. This is BRIEF's SA family at its own coupling. The return makes no October statement and no statement for another group.

**What the return claims PROVED, in my words, quantifiers in order.**

1. Pressure ceiling (1). For every rho > 0 there is C_rho, and then a k_0, such that for every k >= k_0 and every rectangle with all four periods at least max(3, rho/a): 1 <= W(n) <= exp(C_rho a^4 V), where W = e^(-p_k V) Z and p_k is the infimum of V^-1 log Z at that cutoff. C_rho is chosen before k and before the rectangle. The continuity bounds (2), (3) follow on compact ranges of physical periods.
2. Residue comparison (4). For every fixed q, every set S of residues mod q and every compact range, there is C_q such that for late k and periods n, n' both divisible by q, the vacuum-normalized trace over the slots with first momentum in S changes by at most C_q a |n' - n|. The same holds inside an electric sector and jointly in three directions.
3. Band exclusion and (16). For every fixed integer r >= 1 there are J and eta > 0, and then a k_0, such that for every k >= k_0, on each of the four boxes B_j with D = r L^k, at time D, in every electric sector, every slot with non-zero spatial momentum has E_i >= eta/2. Every slot with E_i < eta has a translation character of order at most J whose prime factors all divide L.
4. Twists. (6): at every coupling and on every box, for every static twist, every temporal star and even s > d > 0, X(s)^2 <= Z_+(s - d) X(s + d). (7): on the SA run, along any subsequence of cutoffs, if one bulk-normalized twisted partition function tends to zero on one sequence of rectangles with physical lengths in a compact subset of (0, infinity)^4, it tends to zero uniformly on every such compact range, along the same subsequence. (9), (10): bounds in the 42 sectors with Mq != 0, with no divisibility hypothesis. Dichotomy: if one rank-two ratio tends to zero as in (7), all 63 non-identity ratios do.
5. Diagonal transfer. At every coupling: a Hilbert-Schmidt normal operator K with K\* = UK = KU, Tr K^n = Z on the torus with plane periods (n, 0), (s, s), and Tr (K\*K)^l = Z on (l, -l), (s, s). On the SA run: the moment bound (13) and the recurrence (15), with P independent of the cutoff.
6. Moving states. (18): if the largest moving weight in an electric character tends to v > 0 along a subsequence, the neutral excited trace at time tD has liminf at least g_j sum_h v^(h^2 t) (neutral) or g_j sum_h v^(4 h^2 t) (charged). (19) follows.
7. Sums over levels. (20): at every coupling, for every d, sum_(i<=d) (1 - x_(0,i)) <= 2 sum_(i<=d) (1 - x_(chi,i)). (21): on the SA run, sum_(i>h) V_(chi,i)^t <= sum_(i>1) V_(0,i)^(th/(2(h+1))) + o(1).
8. (22): for a fixed weight threshold w there is P_0 such that for every fixed q, for late k (depending on q), every slot of weight at least w has momentum mod q in [-P_0, P_0].
9. Criteria. (26) on a branch that is not selected. (27), (29), (30): upper bounds for the charged traces and for theta_j(D) by the neutral quarter-time trace or one projected neutral short-time trace, plus the seven zero-momentum charged top weights. (28): if at one fixed integer r the liminf over k of 2 sum_j w_j log(1 + s_j^4 + C_j) is below 1/100, then `SeedSA L M g0 r`. (31): for a fixed odd q >= 3 dividing a power of L, [there is r in 512 N with S_0(1/(512 q^2); q) <= 1/8 and Z_12(D^4)/Z(D^4) >= 2^-45 for infinitely many k] if and only if [there is r_0 with `SeedSA L M g0 r_0`]; forward at the same r, backward at r = 512 q^2 2^h r_0 for one fixed h.
10. Controls: the sign group at beta = 3 log(1/a) and at the SA numerical couplings, and a neutral two-level spectator.

**What the return does not claim.** The seed. Any upper bound on the neutral zero-momentum low-energy weight. Any lower bound on a twist ratio. Any statement at a named coupling in the band. Any step that separates SU(2) from another theory. The return says each of these itself (INPUT 15, 572, 596, 672-674, 680).

**Scope check.** Family: SA, with (L, M, delta) as the construction chooses them; this rests on row 2306 C6 (CITED). Side: any fixed integer r >= 1 for the unconditional bounds; r in 512 N for (31); sides are aligned, D = r L^k. Cutoffs: the unconditional bounds hold for all late k; (28) and (31) are needed on infinitely many k, which is what `SeedSA` asks (`SeedStatement.lean` 35-37). Coupling: one beta_k on all auxiliary lattices; the auxiliary lattices are exact relabellings of the same Wilson integral, or nearby rectangles at the same beta_k. Sectors and multiplicities: all momenta, all eight electric sectors, every slot counted; restrictions are written in each display. Field domain of the consumer: the centred smeared plaquette-energy scalar of the volume-first hierarchy (row 2334), as INPUT 574 says. I found no mismatch between what the return says it proved and what its proofs give. The return's own RESULT line agrees with its body.

## 3. Verdict table

Scope S-SA means: the SA run above, late k, conditional on the CITED SA inputs (L1), (C3/C4), (C6) and the expansion bound as row 2306 reads them (not replayed). Scope S-ALL means: every beta > 0 and every finite torus on which the objects are defined (no family input). The proofs behind each verdict are in section 4.

| # | Claim (INPUT lines) | Scope | Verdict | First failing line, correction or note |
|---|---|---|---|---|
| 1 | Hand test of the lattice bases and the torsion test (line 28) | elementary | HOLDS | none |
| 2 | (1) pressure ceiling (37-58) | S-SA; every rho > 0; every rectangle with physical periods >= rho | HOLDS | none. Conditional on (L1) at level t = k - h and on the expansion bound |
| 3 | (2), (3) continuity (60-70) | S-SA; compact ranges of physical periods | HOLDS | none |
| 4 | (4) residue comparison, with the electric-sector version (74-93) | S-SA; fixed q; q divides n and n' | HOLDS | none |
| 5 | Spectral consequence (95) | S-SA | HOLDS | none |
| 6 | Band exclusion (99-123) | S-SA; any fixed integer r >= 1; four boxes; time D; all electric sectors | HOLDS | none. Zero momentum and orders that are powers of primes of L are not excluded, as the return says |
| 7 | (5) and the ordinary-time ceiling (125-135) | as row 6 | HOLDS | none |
| 8 | Hand test (143) and (6) mixed time inequality (147-167) | S-ALL; any static twist; even s > d > 0 | HOLDS | none |
| 9 | (7) propagation of twist zeros (171-182) | S-SA; any twist; every compact range; same subsequence | HOLDS | none |
| 10 | Opposite endpoint (184) | S-SA | HOLDS | none |
| 11 | (8), (9), (10), 42 sectors (190-223) | S-SA; any compact range [rho, R] | HOLDS | none. The rate gamma depends on the trace ceiling A_\* |
| 12 | Rank-two dichotomy (225-233) | S-SA | HOLDS | none. Wording note, statement unchanged: the display at INPUT 229 subtracts twice the odd trace; subtracting it once already holds, so the display is a valid weaker bound |
| 13 | Geometry test (239); diagonal operator, (11), (12) (245-272) | S-ALL | HOLDS | none. Supplies the finite-torus trace that row 963 left open |
| 14 | (13), (14), (15) (276-291) | S-SA | HOLDS | none |
| 15 | (16), (17): every non-zero momentum has E_i >= eta/2 (295-333) | S-SA; any fixed integer r >= 1; four aligned boxes; time D; all sectors | HOLDS | none. Wording note, statement unchanged: the exponent at INPUT 331 is exactly (eta/2)(mN + 1)/D; the display writes (eta/2) mN/D; the two agree in the limsup |
| 16 | Hand test (339); sector recurrence (343-357); other side changes (359) | S-SA | HOLDS | none |
| 17 | Tower (18) (363-386) | S-SA; each shape; each electric character | HOLDS | none |
| 18 | (19) and the two remarks (388-398) | S-SA | HOLDS | none |
| 19 | Hand test (407); (20) sum of energies (411-426) | S-ALL; also restricted to one joint character | HOLDS | none |
| 20 | (21) sum of weights (430-447) | S-SA; four shapes; fixed t > 0, h >= 1 | HOLDS | none |
| 21 | Hand tests (453); (22) with (23), (24), lemma (25), reciprocal step, separation, uniformity (458-524) | S-SA; fixed threshold w; every fixed q | HOLDS | none. Not used toward (27)-(31). Verified as a chain of implications; the compactness extractions were not written out at full length (section 11) |
| 22 | Application and limitation (526) | as row 21 | HOLDS | none |
| 23 | Alternative for electric free energies and (26) (530-540) | S-SA | HOLDS | none. The branch is not decided |
| 24 | (27) (542-561) | S-SA; four aligned shapes | HOLDS | none |
| 25 | (28) as a sufficient criterion, with the consumer as CITED (563-574) | S-SA; one fixed integer r >= 1; infinitely many k | HOLDS | none. Not established; see section 6 for its strength |
| 26 | Hand test (580); joint comparison (600); (29); (30) (582-613) | S-SA; q odd, q divides a power of L, q^2 divides D | HOLDS | none |
| 27 | Optional improvement (615) | as row 26, given (22) | HOLDS | none |
| 28 | (31), forward direction, steps 1-3 (620-636) | S-SA; r in 512 N; D >= 2^70; cube j = 0; same r | HOLDS | none. Step 2 is row 1161's explicit test (by Codex gpt-6.2-astra; CHECKED by Claude Opus 5.5, row 1162; constants recomputed here); step 3 is Lemma E' (by Claude Fable 5.2, row 705; CHECKED by Claude Opus 5.5, row 707; re-derived here) |
| 29 | (31), converse, step 4 (638) | S-SA; r = 512 q^2 2^h r_0, one fixed h | HOLDS | none. Uses the kernel propagation `phi_iter` (CHECKED by Codex gpt-6.2-astra, row 2348; not replayed here) |
| 30 | Separation of the two inputs (640) | as row 28 | HOLDS | none |
| 31 | Controls: sign group, same couplings, spectator, other controls (650-674) | the stated model systems | HOLDS | none |
| 32 | Provenance of the upper bounds (678) | description | HOLDS | none |

No claim FAILS and no claim needs a corrected statement. Every "HOLDS" at scope S-SA is conditional on the CITED SA inputs. A row may group the displays of one PROVED block of the return; every display in a row has the verdict and the scope of that row.

## 4. Line-by-line record

Each paragraph gives the claim, my re-derivation in short form and the verdict. Every "HOLDS" is at the scope written in that paragraph and in the table of section 3.

### 4.1 INPUT sections 1 to 3 (pressure normalization, residue classes, band exclusion)

**Inputs from the Sussman-Alpoge (SA) release. CITED, not replayed.** The Sussman-Alpoge environment is not available to me. Every step below that needs it uses the reading of row 2306 (`library/cmtek-checkuvanchor-astra62.md` 38-96, Codex gpt-6.2-astra) and of `library/cmteu-check-coarse-links.md` 30, 120. I read both files at those lines. They state: (L1) for every real beta and natural t with the coupling floor through t, and block sides n <= n' with L | n, n', n >= L T.n_0, n >= n_S x_t^(1/100), |log Z((n' L^t)^4) - (n'/n)^4 log Z((n L^t)^4)| <= C (1 + log x_t) (n')^4, with C >= 0 and n_S >= 1 fixed before beta, t, n, n'; (C3/C4) 2^1600 <= y <= x_k <= W' on the late tail; (C6) one simultaneous choice of (L, M, delta) and the floor for all j <= k on the run; (expansion) |x_(j+1) - x_j| <= 2B for j < k. INPUT 32-35 quotes these correctly. I did not open the release itself. Every verdict of this file at scope S-SA is conditional on (L1), (C3/C4), (C6) and the expansion bound as row 2306 reads them.

**(1), INPUT 37-58. PROVED (given the CITED inputs).** f(n) = V^-1 log Z(n) lies in [-12 beta, 0] because the action has six faces per site, each term in [0, 2]. f is non-increasing in each period: for the transfer T in that direction with top lambda, u^-1 log Z = log lambda + u^-1 log Tr (T/lambda)^u, and log Tr (T/lambda)^u is non-negative and non-increasing in u (T is positive semidefinite), so its quotient by u is non-increasing. Hence inf f = limit over cubes = p_k, W >= 1 and Lambda >= 1. Upper bound: with d_h = L max{T.n_0, 1, ceil(n_S (W' + 2Bh)^(1/100)/L)} <= rho L^h and t = k - h, the run gives x_t <= x_k + 2Bh <= W' + 2Bh, so n = d_h is admissible in (L1) at level t (the floor holds through k, hence through t). Dividing (L1) by (n' L^t)^4 and sending n' to infinity over multiples of L at the same cutoff gives f((d_h L^t)^4) - p_k <= C (1 + log(W' + 2Bh)) L^(-4t). The fine side d_h L^t is at most rho L^k, so monotonicity gives f(n) - p_k <= C_rho a^4 for every rectangle with min a n_i >= rho, C_rho = C (1 + log(W' + 2Bh)) L^(4h). The step back by h levels is legitimate because (L1) is stated at every t with the floor through t; no coupling below the floor is used. HOLDS.

**(2), INPUT 60-64. PROVED.** For an eigenvalue 0 <= x <= 1 of A: (1 - x) m x^(m-1) <= 1 - x^m <= 1 gives x^u (1 - x^d) <= d x^(floor(u/2)) /(ceil(u/2) + 1) <= (2d/u) x^(floor(u/2)). For x > 1: x^(u+d) - x^u <= d log(Lambda) x^(u+d) and Lambda^u <= W(B_\*, u), so log Lambda <= u^-1 C_rho a^4 V = O(a). Summing with (1) at exponents floor(u/2) and u + d gives O(ad) on compact physical intervals. HOLDS.

**(3), INPUT 66-70. PROVED.** For each time s, n -> log Z is convex (Z = sum of n-th powers of the non-negative eigenvalues of the transfer in that direction), the bulk subtraction is linear in n, and a pointwise limit of convex functions is convex. 0 <= g <= C_rho a^4 b = O(a). A convex function with range O(a) on an interval that extends c/a sites beyond both points has secant slopes O(a^2). HOLDS.

**(4), INPUT 74-93. PROVED.** Fourier inversion on Z/q writes H_S as a combination of Lambda^-u e^(-p_k b u) Tr(tau^(jn/q) T^u). I checked the two bases: (d, hu) = ((1 - hl)/Q)(Qd, 0) + h (ld, u) and (0, Qu) = -l (Qd, 0) + Q (ld, u), both integer combinations, and both pairs have determinant of absolute value Q d u. So the Wilson integral equals Tr(tau'^(hu) A'^d) on the crossed box (Qu, b, c), and neither A' nor the insertion depends on d. (2) on the crossed box bounds the change in d; (3) bounds the change of Lambda^-u; (1) bounds the traces. Fixed q is used: a d = a n/Q stays in a positive compact interval. Electric-sector version: I redid the cohomology step (six coordinate two-cycles classify a closed mod-two plaquette cochain on the four-torus up to link flips; the change-of-basis matrix with plane columns (-l, Q) and ((1 - hl)/Q, h) does not depend on d) and the bound of the twisted crossed trace by the untwisted rectangular trace (all its spatial signs involve the Qu circle; read with Qu as time they are an electric insertion, a unitary). HOLDS. The return's own remark (INPUT 91) is right that the gap argument of section 3 does not need this sector version.

**Spectral consequence, INPUT 95. PROVED.** v_i <= C^2/i^2 follows from sum v_i^(1/2) <= W at exponent floor(D/2). Power sums at every integer m >= 1 then pass to coordinatewise limits, and the sorted positive list is recovered from its power sums (largest value from m-th roots, multiplicity from the normalized sums, subtract and repeat). HOLDS, and the limitation it states (no identification of exact zero-momentum subspaces) is correct.

**Band exclusion, INPUT 99-123. PROVED.** M_\* = exp(27 C_r r^4) bounds Tr (T/lambda)^D on boxes with periods in [D, 3D] by (1). Harmonic counting (row 2319, `library/cmtem-spatial-trace.md` 97-149, which I read; aligned version row 2334, `library/cmtep-check-crux-carbon.md` 128-134, which I read): for a slot of order > J the J + 1 functions 1, w_1, ..., w_J are orthonormal with distinct characters, the conjugated operator is positive, Markov and reversible, and E(w_h) <= h^2 (1 - v); the trace bound gives 1 - v >= epsilon. The new step: on n' = q J! ceil(n/(q J!)) a character of order e <= J has n' | e m_1, e | J!, hence q | m_1. So H_S(n', m_\* D) <= (M_\* - 1)(1 - epsilon)^(m_\* - 1) for S the non-zero residues mod q, and (4) transfers this to n with error C_q a q J! -> 0. With m_\* fixed so that (M_\* - 1)(1 - epsilon)^(m_\* - 1) < (1/2)(1 - epsilon/2)^(m_\*), no slot with v >= 1 - epsilon/2 lies in S. Taking q = the part of the period coprime to L (fixed, since the period is r L^k or 2 r L^k) leaves only primes dividing L in the order; the order is at most J by the counting bound. HOLDS at the scope: SA run of row 2306 C6 with one fixed g0; any fixed integer r >= 1; D = r L^k; the four boxes B_j; all electric sectors; all multiplicities; one common late tail of k (the tail depends on r and on the fixed denominators); time D. The constants epsilon, eta, J depend on r through M_\*. The excluded set never contains momentum zero or a momentum of order a power of a prime of L; the return says so (INPUT 109, 123, 137).

**(5), INPUT 125-135. PROVED.** Every slot of D_j has E_i >= eta by the band exclusion, and the vacuum is not in D_j, so sum v_i^m <= e^(-(m-1) eta) (M_\* - 1). The ordinary-time ceiling uses v_i <= e^(-eta/2) v_i^(1/2) and (1) on the box at time floor(D/2) (a^4 V <= 4 r^4, minimum physical period >= r/3). HOLDS.

**Hand test before section 1, INPUT 28. PROVED.** 2 (h, 3) - (2h, 0) = (0, 6); 3 (2h, t) - (5h, 0) = (h, 3t) and the areas agree (6h and 5ht); the inverse 3 of 2 mod 5 appears, not 2; the label r L^k/p has order p and is divisible, for late k, by every fixed q that divides r L^k infinitely often. The conclusion that fixed rational shifts cannot cover all torsion is correct. HOLDS.

### 4.2 INPUT sections 4 to 7 (twists, diagonal transfer, moving states)

**Hand test and (6), INPUT 141-167. PROVED.** With real symmetric non-negative kernels and C a measure-preserving involution of the slice that commutes with T: X(s) = integral of ||w_x||^2 with w = sqrt(b b'); X(s+d) = integral of \<b, T^d b'> >= integral of \<w, T^d w> by pairing (y, z) with (z, y) and the arithmetic-geometric mean (this uses T^d(y, z) >= 0); ||w||^2 <= <(b + b')/2, w> = <(a_x + a_Cx)/2, T^(d/2) w>; Schwarz in x and the inner variable, with integral of ||(a_x + a_Cx)/2||^2 = (Z(s-d) + X(s-d))/2 = Z_+(s-d). So X(s)^2 <= Z_+(s-d) X(s+d) for even s > d > 0. The two-point test gives (1 - y^s)^2 <= 1 - y^(s+d), true; the one-level sign test gives a right side 0 and a left side > 0, so kernel positivity (C a point map) is needed and is used. The free-energy form follows by division. HOLDS for every Wilson transfer with a static centre twist: the twisted spatial weights stay positive and the half-weight sandwich keeps the kernel symmetric and non-negative.

**(7), INPUT 171-182. PROVED.** 0 < W_B <= W: the integrand is positive, and dropping the temporal flips frame by frame bounds each signed trace by the trace without them (row 2281, `library/cmtej-neutralprop.md` 149-159, CITED and re-derived here in two lines). The argument of (2) applies to each W_B because its absolute spectral sums are bounded by untwisted traces. The interpolation f_k(z) = sum c_jk alpha_jk^(z/a) is bounded on compact subsets of the right half-plane by two static traces at bracketing integer times; Montel gives locally uniform limits; the limit vanishes at t_0; (6) in bulk units (the bulk factors on the two sides agree) makes it vanish on (t_0/2, t_0); the identity theorem makes it vanish identically. When the twist has no star in the chosen axis, (6) is log-convexity of a positive sum and the same proof runs. Replacing the four lengths one at a time gives the uniform statement on every compact range, with no change of subsequence. HOLDS.

**Opposite endpoint, INPUT 184. PROVED.** W - W_B = 2 x (odd-sector trace) for a purely temporal twist, a positive sum of powers; log-convexity between a smaller fixed time and the given time, and monotone domination by Lambda^(u'-u) = O(1) for later times, give the claim. HOLDS.

**(8), (9), (10), INPUT 190-223. PROVED.** (8): lambda_M <= lambda_0 from the static trace comparison at long times; Y_M(u) <= b_M^(1/2) Y_M(floor(u/2)) <= b_M^(1/2) A_\*. Sector count: for each of the seven non-zero M the characters q with Mq != 0 number 8 - 2 = 6, so 42. On a box with sides divisible by 2^p > H the compensated unit shift S_i has S_i^(n_i) = -1 on a sector with (Mq)\_i = 1, so its phase has order divisible by 2^(p+1) > H; the H harmonics and the magnetic vacuum are orthonormal for this one shift; counting in magnetic units gives 1 - v' >= gamma_c when b_M >= c. The unconditional bound in periodic units: Y_M(u) >= (H+1) b_M - sum h^2 (b_M - v) >= H + 1 - sum h^2 (1 - v) because the coefficient of b_M is non-positive and b_M <= 1; hence v <= 1 - gamma_1. Return: b_M^m <= Y_M(mu) <= A_\* b_M^(m-1) forces equal limits of the two tops; the sector sums move by o(1) (Fourier inversion of the 64 traces and (3)); the choice of m as in section 3 transfers the bound with gamma/2. (10) follows by summing. HOLDS at the scope: any fixed compact range [rho, R] of the four physical lengths, all 42 sectors, late cutoffs, the SA run; constants depend on [rho, R].

**Dichotomy, INPUT 225-233. PROVED.** Rank two is Pf(B) = e . m = 0 (m the vector of M), which is e in the row space of M; then q . e = 1 implies Mq != 0. If the static ratio for M stayed above c_0, (8) and (9) with 2c = (c_0/A_\*)^2 give Tr(C P_M^m) >= 1/2 for a fixed m and the original ratio at time mu is at least (2c)^m/(2 A_\*), against (7). Erasing the stars of the two other vertices in turn keeps a non-zero matrix of rank two each time, so a single edge tends to zero; (7) with the permutation symmetry of the action gives all six edges; every non-zero twist is bounded by any one of its edges. HOLDS. The return's limits are stated correctly: no uniformity as rho -> 0 or R -> infinity, and no implication from a rank-four zero alone.

**Diagonal operator, (11), (12), INPUT 237-272. PROVED.** I redid the geometry: with h = x - t, j = t, an xt-plaquette is a diamond with two vertices (h, j), (h, j+1) at one height, one above at (h+1, j) and one below at (h-1, j+1); the upper path lies in the slab above and the lower path in the slab below; summing the Gram index restores the face weight. The kernel is Hilbert-Schmidt (finite layer, coefficient sum per diamond finite; with the weight exp(-beta (1 - s.s')) the sum is e^(-beta) e^(4 beta) = e^(3 beta) as the return says). Tr K^n is the partition function with plane periods (n, 0), (s, s). The reflection x <-> t maps (h, j) to (-h, j + h), fixes height zero and sends the state at height one to R y' at height minus one, with no inversion of a feature path; hence K(y, y') = K(R y', y), K\* = UK = KU and K is normal. Tr(K^n U^l) closes with the vector (n - l, -l); with n = 2l this is (12). HOLDS. `library/gap-rotgeom-opus.md` 313-345 (row 963), which I read, left the finite-torus trace formula ARGUED; the return supplies it.

**(13), (14), (15), INPUT 276-291. PROVED.** (13): reflect t -> -t to exchange l and s, use that l^p norms decrease in p, and at s = l bound the half-shift trace by the unshifted one. (14) is the definition. (15): I rechecked each constant (sum sqrt(w_i) <= 2 B_\*^2, sum w_i <= 4 B_\*^4, small slots cost < eps_0/3 for every d because a slot with |xi| > 1 has w > 1 > sigma, at most J_0 retained, pigeonhole on Q^(J_0) + 1 phase vectors, magnitudes w_i^(d/N) -> 1). The strict inequalities in the choice of sigma and Q leave fixed slack, so the total is below eps_0 for late cutoffs. HOLDS. P does not depend on the cutoff.

**(16), (17), INPUT 295-333. PROVED.** With d a multiple of K the valuations of N + d at the primes <= J are eventually fixed, so q = prod over p <= J of p^(nu_p(N+d)) is a fixed divisor and a non-zero label of order <= J is non-zero mod q; the section 3 argument on N + d then excludes every slot with non-zero first label from the band. L(n, s) is a sum of non-negative terms; L(N + d, s) <= 2 (A_0 - 1) e^(-(mN/D - 1) eta); (2), (3), (15) transfer it to N up to the accuracy; on N the shift is one, and a failing slot has order <= J, so its deficit is at least (1 - cos(2 pi/J)) e^(-(eta/2)(mN + 1)/D), which exceeds the bound for one large fixed m. HOLDS at the scope: the SA run; any fixed integer r >= 1; the four aligned boxes; time D; every non-zero momentum; all electric sectors; late k. In words: on the calibrated boxes a state with non-zero spatial momentum has time-D weight at most e^(-eta/2), eta > 0 depending on r only through the pressure ceiling. It says nothing about zero momentum.

**Hand test, sector recurrence, other side changes, INPUT 337-359. PROVED.** I redid the stack test (the -t link from j_\* and the +x link from j_\* - 1 both arrive at upper label j_\* - 1; flipping the upper spectator link at the spectator cut exchanges the two sign conventions and leaves the lower boundary alone) and the side-three test (2 = -1 mod 3, so the first two harmonic orbits coincide; large order is needed). K_M(y, y') = K_M(R\~ y', y); Tr (K_M\* K_M)^l is bounded by (12) by dropping unitary insertions in a spectator transfer; Tr(G K_M^n) is a sum of n-th powers with coefficients of modulus at most one in the normal eigenbasis; the pigeonhole runs on finitely many lists. HOLDS. The spectator-length comparison HOLDS (the transfer in the spectator direction and the remaining cut do not depend on the spectator length).

**Tower (18) and (19), INPUT 363-398. PROVED.** Step 1: the projected deficit at N is at least (1 - cos(2 pi/H)) w_2^((mN+1)/D), against at most 2 A_0 w_1^(mN/D - 1) on N + d if every state there with non-zero first label were below w_1; the extra factor 2 in K makes d/(N/D) an integer on a doubled side; rounding the base to a multiple of q H! and the power-sum comparison give a state of order > H and weight >= w on a shape whose base differs from D by O(1) sites. Step 2: the h-th phase harmonic has one-step Rayleigh quotient >= 1 - h^2 (1 - w^(1/D)), so its sector carries a time-D weight >= (1 - h^2 (1 - w^(1/D)))^D -> w^(h^2); orbit sizes are >= 6 on a cube and >= 2 otherwise; orbits of distinct h are disjoint because h omega = P h' omega gives (h^l - h'^l) omega = 0 with 0 < |h^l - h'^l| < (2 H_1)^48 < order. Step 3: the q = 1 spectral comparison returns the sorted weights to the original box. (19) follows from v <= z^(1/t) or z^(1/(4t)) and Tr_chi <= Tr_0 = 1 + theta^neu. HOLDS. The two closing remarks (a moving weight bounded below forces the short neutral traces to diverge; bounded short traces force the moving weight to zero) HOLD.

### 4.3 INPUT sections 8 to 12 (sums over levels, residue measurements, criteria, controls)

**Hand test and (20), INPUT 407-426. PROVED.** Circle test: f = sqrt 2 (cos x, sin x) gives W_f with Hilbert-Schmidt coordinates (1, cos 2x, sin 2x), uncentred covariance diag(1, 1/2, 1/2), energy 4 against 2 for the input; the two odd levels have energy 1 and the first even level 4, so (20) is an equality there at d = 2 and the factor 2 cannot be lowered in this class. Proof of (20): the integral of ||W_f||\_HS^2 is d; |tr(A\* W_f)|^2 <= |A\* f|^2 pointwise and the integral of |A\* f|^2 is ||A||\_HS^2 by orthonormality, so the coordinate functions of W_f have Gram matrix G <= 1 with trace d; the operator sum of their rank-one projections is a positive contraction of trace d in the trivial joint character, so its energy against 1 - P is at least the sum of the d smallest values 1 - x_(0,i); pointwise 2|u - v|^2 - ||uu\*/|u| - vv\*/|v|||\_HS^2 = (|u| - |v|)^2 + 2|u||v||1 - z|^2 >= 0 (I expanded both sides), so the energy is at most twice the energy of f. HOLDS, also in the restricted form (right side in one joint translation and electric character, left side in the trivial one). At d = 2 it implies the second-level comparison of row 1157 (`library/gap-solve8-astra62.md` 25-31, which I read): 1 - rho <= 4 (1 - lambda_(chi,2)).

**(21), INPUT 430-447. PROVED.** D (1 - x) -> E when x^D -> e^(-E) > 0; (20) gives 2 sum_(i<=d) E_i^chi >= sum_(2<=i<=d) E_i^0; the averages step gives sum_(h<i<=m+h) E_i^chi >= ((m+h-1)/(2(m+h))) sum_(2<=i<=m+1) E_i^0 >= (h/(2(h+1))) sum_(2<=i<=m+1) E_i^0; for increasing lists with dominated initial sums, sum (L - a_i)\_+ <= sum (L - b_i)\_+; and the integral of t^2 e^(-tL) (L - a)\_+ over L > 0 is e^(-ta). HOLDS on the four shapes of the SA run, any fixed t > 0 and h >= 1, all multiplicities; the o(1) is as k -> infinity along the tail.

**(22) and its lemmas, INPUT 451-526. PROVED (redone as a chain of implications; see the scope note).** Hand tests: label k! on period (k!)^2, label r L^(floor(k/2)) on r L^k, and H = -9K/4 at x = 3/2 are as stated. (23): K\* = UK on a joint eigenvector gives kappa^2 = |kappa|^2 e(nu/s), and (14) at even n gives the identity. Diagonal analogue of (4): Tr((K\*K)^l U^(-m)) closes with (l, -l) + m (1, 1); the change of basis in the directions (1, 1), (1, -1) is the same computation as in section 2 and gives the diagonal operator at length Q l, power s/Q, with a fixed unitary; the proof of (2) with the moment bound (13) gives the Lipschitz bound in s. Limits: bounded power sums in every residue class, Lipschitz in the physical length along q-divisible meshes, give continuous sorted residue lists after one diagonal extraction; counts in a spectral window with open boundary gaps are constant on a connected interval for every q, so a cluster carries a constant multiset of compatible residue systems (elements of the profinite integers; I checked that the cylinder counts determine the multiset). (24) is the limit of (23) at rational z with n in an arithmetic progression. Lemma (25): H is a closed subgroup; R is its annihilator and is saturated because a homomorphism from Q to a finite group is trivial; the point (K l + c)/N' - A(1/N') is annihilated by R, hence lies in H; v = 1 + N' x with N' through factorials gives (25); when l_i = l_\* the difference e_i - e_\* lies in R with integer slope c_i - c_\*. Reciprocal step and triangle test: with real frequencies the axis average against e(-Az) times a triangle centred at 1 has real part >= c_\* - o(1) (integer frequency differences give non-negative Fourier integrals of the triangle; the others tend to zero as K grows), and the reciprocal averages are O(|A|^(-1/2)) uniformly in the frequency B because the phase B/z - Az has monotone derivative; this contradicts the error c_\*/4. Uniform boundedness of the integer labels and the return to finite k are compactness arguments by contradiction; each uses only the uniform moment and Lipschitz bounds. HOLDS. Scope note: (22) is used only in the optional improvement at INPUT 615, not in (27), (28), (29), (30) or (31). The extraction steps are stated in the return as short arguments; I verified each implication but did not write them out at full length here.

**Alternative and (26), INPUT 530-541. PROVED.** If the reference ratio tends to zero on the whole tail, the dichotomy of section 5 gives all 63 ratios -> 0 on compact ranges; then each character trace equals the neutral one up to o(1), every full trace is at least 8 - o(1), and Phi_2 = sum_j w_j l_j with l_j >= log(1 + theta_j(D)) gives liminf Phi_2 >= 15 log 8 for every fixed r (I rechecked the telescoping: 16 log Z_0 - log Z_4 = sum_j 2^(3-j) (2 log Z_j - log Z_(j+1)) and sum_j 2^(3-j) = 15). Otherwise a subsequence has a positive floor c(rho, R) for every rank-two ratio on each compact range, and (26) follows from Tr_0 = zbar Tr and zbar >= (1 + 7c)/8. HOLDS. The return is right that the branch is not decided and that c is not shown close to one.

**(27), INPUT 543-561. PROVED.** First slot of each charged sector: stationary (bounded by b_(j,chi)) or moving (bounded by I_g^-1(s_j) + o(1) by (18) at t = 1/4, where g sum v^(4 h^2 /4) = I_g(v)). All later slots: (21) with h = 1, t = 1 gives s_j + o(1) per sector. -log zbar_j <= log(1 + charged sum) because the neutral trace is at least one. Neutral excited sum at time D is at most s_j^4. HOLDS on the aligned shapes on the SA tail.

**(28), INPUT 563-574. PROVED as a sufficient criterion.** Phi_2 <= 2 sum_j w_j log(1 + theta_j(D)) and (27) with strict slack give Phi_2(D) <= 1/100 on an infinite set of k at the same r, which is `SeedSA L M g0 r` (`ym4d-cmteu-kernel-seed/GapChain/SeedStatement.lean` 24-37, read). HOLDS. The return states that (28) is not established and is not shown weaker than the seed; see section 6.2.

**Hand test, (29), (30), joint comparison, INPUT 578-613. PROVED.** Tests: on side 3 multiplication by 6 sends both non-zero labels to 0; on side 9 the residues 1, 2 mod 3 go to 6, 3 mod 9; on side 6 label 3 is 0 mod 3 and its square is constant. Joint comparison: the basis change of section 2 with spectator shifts gives generators (0, Q alpha b, Q alpha' c, Q u) and (d, h alpha b, h alpha' c, h u); the crossed slice is a sheared three-torus that does not depend on d. (29), neutral line: the rest of each of the q^3 - 1 non-zero residue blocks costs x by (21) restricted to a joint character; the first slots of those blocks map under the q-th harmonic to neutral slots of momenta q rho mod q^2, distinct and non-zero, of weight at least v^(q^2), so their sum is at most y. Charged line: 2q-th harmonics give momenta 2 q rho mod q^2, injective because q is odd, of weight at least v^(4 q^2), so the sum is at most s; the first slot at residue zero is stationary, or has 2m != 0 (second harmonic, bounded by x), or has a component n/2, which the rounding of n to a multiple of 2^(d_2 + 1) q^2 turns into a label of order divisible by four, again bounded by x through the joint comparison. (30): x <= s^(q^2), y <= s^4, S_j(1; q) <= s^(4 q^2); the excess is 7s + s^4 + (8 q^3 + 6) s^(q^2) + s^(4 q^2) <= 8s for s <= 1/16 and q >= 3. HOLDS on the aligned shapes, late k, q a fixed odd divisor of a power of L, q^2 | D.

**Optional improvement, INPUT 615. PROVED given (22).** At most (2 P_0 + 1)^3 joint residues contain a slot of weight >= w; all lower weights cost at most (A_(1/2) - 1) sqrt w. HOLDS.

**(31), INPUT 620-642. Forward direction PROVED here given two CITED results; converse PROVED given one CITED result.**
- Step 1 (PROVED): (29) at time D/512 gives theta^neu_0(D/512) <= s_\*^(q^2) + s_\* + (q^3 - 1) s_\*^(q^2/4) + o(1), because 1/2048 = (1/(512 q^2)) (q^2/4) and q^2/4 >= 1. At s_\* <= 1/8 and q = 3 this is at most 8^-9 + 1/8 + 27/96 < 1/2, and the middle function decreases in q.
- Step 2 (CITED, row 1161, `library/gap-solve9-astra62.md` 46-64, 215-226, which I re-read; CHECKED by Claude Opus 5.5 in row 1162). The quotation is faithful: for 4 | n, n >= 2^70 and s(u) <= 1/2 at an integer 3 <= u <= n/512, the seven periodic charged top weights at time n are all below 2^-46 or all above 1 - 2^-46; in the first case S_per(n/2) < 7 x 2^-23 + 8 x 2^-84 < 2^-19; in the second every non-zero purely magnetic trace at time n in periodic vacuum units is below 2^-46 + 161 h < 2^-45. I recomputed the constants of that test (h < 2^-169, |H'(1)| < 2^-59, derivative gap 2^-51, U_N < 2^-84, U_C + U_M < 2^-50, the 2^-46 threshold); see section 5. The ratio Z_12/Z is at most the magnetic trace in periodic vacuum units, so the floor 2^-45 excludes the second case.
- Step 3 (CITED, Lemma E2 of `library/gap-seed-shape.md` 58-70 with t' = t, CHECKED by Claude Opus 5.5 in row 707; I re-derived it from its three inputs (A), (K), (X)): g(D/2; B_j) <= 4^j g(D/2; B_0), so Phi_2(D) < 2 sum_j 2^(3-j) 4^j 2^-19 = 240 x 2^-19.
- Step 4, converse (PROVED given `phi_iter`, `ym4d-cmteu-kernel-seed/GapChain/SeedContraction.lean` 381-383, read; kernel theorem checked by row 2348): from SeedSA at side D_0, g(b; (2b)^3) <= delta_h at b = 2^h D_0; three enlargements at time b give g(b; D^3) <= (512 q^2)^3 delta_h at D = 512 q^2 b; one fixed h makes this less than log(9/8); then the full excited sum at time D/(512 q^2) is below 1/8 and the twist ratio is at least 7/9. For q = 3, h = 7 suffices (my computation, Lean line c21, section 5).

HOLDS at the scope: SA run; q a fixed odd divisor of a power of L; r in 512 N; D = r L^k >= 2^70; the cube j = 0; "equivalent over sides" means (31) at r implies SeedSA at the same r, and SeedSA at r_0 implies (31) at 512 q^2 2^h r_0 for one fixed h.

**Separation of the two inputs, INPUT 640. PROVED.** Steps 1 to 3, axis permutations, and dropping stars. HOLDS.

**Controls, INPUT 646-674. PROVED.** Sign group: flat mass 2^(-3V+3) (kernel of the coboundary has dimension (V - 1) + 4 among 4V link bits); 1 <= 2^(3V-3) Z <= (1 + q)^(6V) and 2^(3V-3) Z_B <= (1 + q)^(6V) - 1; W <= 8 (1 + q)^(6V), which gives (1) with C_rho = (log 8)/rho^4 + 6; Phi_2 -> 45 log 2 = 15 log 8. Same couplings: frustrated components are closed dual surfaces with at least six faces when the periods are at least seven; the count 6V 20^(2(m-1)) and e^(-12 beta_k) = o(a^4) when liminf beta_k/log(1/a) > 1/3 (11/(3 pi^2) > 1/3 because pi^2 < 484/49 < 11) give (1), vanishing twist ratios, a neutral trace including the vacuum tending to one, and Phi_2 -> 15 log 8. Spectator: the factor 1 + exp(-a^5 V) keeps p_k, raises C_rho by at most (log 2)/rho^4, leaves the twist ratios unchanged, and adds 15 log 2 to the fold. HOLDS. Note for section 8: the sign group {1, -1} with the weight exp(-beta (1 - sigma)) is the Wilson theory of the subgroup {1, -1} of SU(2), which contains the whole centre. So this control is an instance of the team's finite-subgroup test (rows 780, 783, 843) at the SA numerical couplings.

## 5. Constants: Lean replay and guides

The return names no Lean file and uses no machine computation, so there was no file to replay. Per item 2 of the check brief I rebuilt the constants by hand (section 4) and put the exact integer inequalities behind them in the Lean 4.36.0 kernel on the Mac mini, in my own new folder `/Volumes/SANDISK SSD/lean-replay/r2441`. The Mac mini showed 74 percent free memory before the run. Command: `~/.elan/bin/lean -j1 -M 4000 R2441.lean`. Result: exit 0, 1.0 s, 402 MB peak. File sha256 `8740f52fddcba1c2d13a0f532dadc814855a344127b06217a6fa43960781ba35`; output sha256 `d9e2b70ffb94a6bf39895ce78282ccdb0d4842cc51d93e53d1171aa1576af60d`. Core Lean only, plain `decide`, no `native_decide`, no `sorry`. The repository holds no copy (I may write only this file), so the full text of the file follows.

```lean
/-
FINISH row 2441. Exact integer inequalities behind the constants that the check of row 2437
recomputed by hand. Core Lean only, statements over Nat with denominators cleared, plain `decide`.
No native_decide, no sorry. Each comment gives the rational inequality that the line encodes.
-/
set_option exponentiation.threshold 4096

namespace R2441

/-- (3/4)^3 < 1/2. -/
theorem c01 : 27 * 2 < 64 := by decide
#print axioms c01

/-- h = (3/2)(3/4)^511 < 2^-169 (row 1161 explicit test, K = 512, s_0 = 1/2). -/
theorem c02 : 3 ^ 512 * 2 ^ 169 < 2 * 4 ^ 511 := by decide
#print axioms c02

/-- (3/2)(3/4)^255 < 2^-84 (the n/2 tails and U_N in row 1161). -/
theorem c03 : 3 ^ 256 * 2 ^ 84 < 2 * 4 ^ 255 := by decide
#print axioms c03

/-- 2^-99 + 384 * 2^-69 < 2^-59 (Taylor bound on |H'(1)| with h/r < 2^-99, r <= 2^-69). -/
theorem c04 : 1 + 384 * 2 ^ 30 < 2 ^ 40 := by decide
#print axioms c04

/-- 64 * (3/2) = 96, 8 * 96 = 768, 768/2 = 384 (second-derivative constants). -/
theorem c05 : 64 * 3 = 96 * 2 ∧ 8 * 96 = 768 ∧ 768 = 2 * 384 := by decide
#print axioms c05

/-- 20 basis additions, each 4 signs times 2 * 2^-59: 160 * 2^-59 < 2^-51. -/
theorem c06 : 20 * 8 < 2 ^ 8 := by decide
#print axioms c06

/-- 2^-51 + 2^-84 < 2^-50 (U_C + U_M). -/
theorem c07 : 2 ^ 33 + 1 < 2 ^ 34 := by decide
#print axioms c07

/-- 7 * 2^-50 < 2^-47 (one level of the seven-character average). -/
theorem c08 : 7 < 8 := by decide
#print axioms c08

/-- 7 * 2^-23 + 8 * 2^-84 < 2^-19 (small branch: S_per(n/2)). -/
theorem c09 : 7 * 2 ^ 61 + 8 < 2 ^ 65 := by decide
#print axioms c09

/-- 161 * 2^-169 < 2^-46, hence 2^-46 + 161 h < 2^-45 (large branch: magnetic traces). -/
theorem c10 : 161 < 2 ^ 123 := by decide
#print axioms c10

/-- Fold weights: 16 * 3 - 3 = 45, 8 + 4 + 2 + 1 = 15, 2 * (8 + 16 + 32 + 64) = 240. -/
theorem c11 : 16 * 3 - 3 = 45 ∧ 8 + 4 + 2 + 1 = 15 ∧ 2 * (8 + 16 + 32 + 64) = 240 := by decide
#print axioms c11

/-- 240 * 2^-19 < 1/100. -/
theorem c12 : 240 * 100 < 2 ^ 19 := by decide
#print axioms c12

/-- 2^(27/4) >= 96, so 27 * 8^(-9/4) <= 27/96 (step 1 of (31) at q = 3). -/
theorem c13 : 96 ^ 4 ≤ 2 ^ 27 := by decide
#print axioms c13

/-- 8^-9 + 1/8 + 27/96 < 1/2 (step 1 of (31) at q = 3). -/
theorem c14 : 96 + 12 * 8 ^ 9 + 27 * 8 ^ 9 < 48 * 8 ^ 9 := by decide
#print axioms c14

/-- ((q+1)/q)^3 * 2^(-3(2q+1)/4) < 1 at q = 3, the largest ratio: (64/27)^4 < 2^21. -/
theorem c15 : 64 ^ 4 < 27 ^ 4 * 2 ^ 21 := by decide
#print axioms c15

/-- (30) at q = 3: 8 q^3 + 6 <= 2^(3q+1) and 2^(3q+1) * 16^(1 - q^2) <= 1/4. -/
theorem c16 : 8 * 3 ^ 3 + 6 ≤ 2 ^ (3 * 3 + 1) ∧ 2 ^ (3 * 3 + 1) * 4 ≤ 16 ^ (3 ^ 2 - 1) := by decide
#print axioms c16

/-- (30): for s <= 1/16, s^4 <= s/4096, and 1/4096 + 1/4 + 1/4 <= 1. -/
theorem c17 : 16 ^ 3 = 4096 ∧ 1 + 1024 + 1024 ≤ 4096 := by decide
#print axioms c17

/-- (22/7)^2 < 11, so with pi < 22/7: 11/(3 pi^2) > 1/3 and 12 * 11/(3 pi^2) > 4. -/
theorem c18 : 22 * 22 < 11 * (7 * 7) := by decide
#print axioms c18

/-- Converse of (31) at q = 3 with h = 7: (512 * 9)^3 * (7/10)^128 / 70 < 1/9 <= log(9/8). -/
theorem c21 : 4608 ^ 3 * 7 ^ 128 * 9 < 70 * 10 ^ 128 := by decide
#print axioms c21

/-- (28) from the seed at side D_0, with b = 2^6 D_0 and D = 4b: 450 * 2 * 512 * (7/10)^64 / 70 < 1/100.
Here e^x - 1 <= 2x for 0 <= x <= 1 gives theta <= 2 * 512 * delta_6, and 2 * 15 * 15 = 450. -/
theorem c22 : 450 * 2 * 512 * 100 * 7 ^ 64 < 70 * 10 ^ 64 ∧ 2 * 15 * 15 = 450 := by decide
#print axioms c22

end R2441
```

Output, verbatim (20 lines):

```
'R2441.c01' does not depend on any axioms
'R2441.c02' does not depend on any axioms
'R2441.c03' does not depend on any axioms
'R2441.c04' does not depend on any axioms
'R2441.c05' does not depend on any axioms
'R2441.c06' does not depend on any axioms
'R2441.c07' does not depend on any axioms
'R2441.c08' does not depend on any axioms
'R2441.c09' does not depend on any axioms
'R2441.c10' does not depend on any axioms
'R2441.c11' does not depend on any axioms
'R2441.c12' does not depend on any axioms
'R2441.c13' does not depend on any axioms
'R2441.c14' does not depend on any axioms
'R2441.c15' does not depend on any axioms
'R2441.c16' does not depend on any axioms
'R2441.c17' does not depend on any axioms
'R2441.c18' does not depend on any axioms
'R2441.c21' does not depend on any axioms
'R2441.c22' does not depend on any axioms
```

There are no lines c19 and c20. Lines c01 to c10 are the constants of row 1161's explicit test that step 2 of (31) uses. Lines c11 and c12 are the fold constant. Lines c13 to c15 are step 1 of (31). Lines c16 and c17 are (30). Line c18 is the coupling ratio of the sign-group control. Line c21 is the converse of (31) at q = 3. Line c22 is my converse for (28) in section 6.2.

Negative control (`R2441neg.lean`, same folder, sha256 prefix `4855f8ff5bf54168`): the false statement `3 ^ 512 * 2 ^ 169 < 2 * 4 ^ 400` under plain `decide` gives exit 1 with "Tactic `decide` proved that the proposition ... is false".

What Lean covers: integer arithmetic only. The inequalities that connect these integers to the analysis (pi < 22/7, log(9/8) >= 1/9, e^x - 1 <= 2x on [0, 1], monotone fourth roots) are elementary and were done by hand. No analytic step of the return is kernel-checked.

GUIDE (floating point, never a proof step; my script in my scratch folder, one BLAS thread, niced). Random finite models: 24000 cases of (6) for symmetric non-negative matrices that commute with a permutation involution (smallest value of right side minus left side: -2.2e-16, rounding at an equality case); 15105 cases of (20) for reversible chains with an involution (smallest slack 0.12); 20000 random evaluations of the pointwise identity behind (20) (largest deviation 7.1e-14). No violation.

## 6. Novelty and strength

### 6.1 Proved lemmas (class (a): proved and new at the stated scope)

Each item below HOLDS (section 3) and I found no earlier version in the lane (section 1). "Bearing" says what the item gives toward the forms of the estimate on file.

- **(1), (2), (3).** On file: trace ceilings at the anchor sides (rows 2325 (A), 2334). New: every rho > 0, by stepping back h levels in (L1); every rectangle, by monotonicity; the continuity bounds. Bearing: a ceiling exp(C_rho a^4 V) for the whole trace. C_rho is not small. No form is bounded.
- **(4) and its spectral consequence.** On file: the relabelling Lemma SHIFT (row 962). New: the comparison of a momentum residue class between neighbouring periods. A tool.
- **Band exclusion, (5), (16).** On file: row 2319 Theorem N on the nearby odd cube, with the aligned comparison open (`cmtem-spatial-trace.md` 305-308); row 2334 (large orders on the aligned boxes; no bound in the low-order branch). New: every non-zero momentum on the aligned boxes. Bearing: each moving level has box energy at least eta/2, where epsilon = (J + 1 - A_0)/sum_(h<=J) h^2, J = ceil(2 A_0), A_0 = 2 + exp(27 C_r r^4) and eta = -log(1 - epsilon/2). This does not make a thermal weight small at time D: each moving slot has weight at most e^(-eta/2), a number close to one, and the total moving weight at time D is bounded only by a constant of the size of the trace ceiling. Zero momentum is untouched. No form is bounded.
- **(6), (7), (9), (10), dichotomy, alternative.** On file: row 1161 for the 42 sectors under a short-time neutral bound, and its (16) under 2-divisibility. New: the mixed time inequality; propagation of a twist zero to every compact range; the 42-sector bound with no neutral and no divisibility hypothesis; all 63 twists vanish together. Bearing: qualitative. Either every twist ratio tends to zero on every compact range along the whole tail, and then `SeedSA` fails at every r; or a subsequence has positive floors c(rho, R). No floor is quantified. The twist free energy at the box stays open.
- **Diagonal operator (11), (12), and (13)-(15).** On file: row 963, with the finite-torus trace ARGUED and, in its check, open. New: the construction, K\* = UK = KU, the two trace identities, the recurrence. A tool.
- **(18), (19).** On file: harmonic counting under divisibility (rows 1157, 1161). New: bounded-order modes are handled, on the aligned shape at ordinary time. Bearing: the moving weight at time D is bounded by an open quantity, the neutral trace at an earlier time.
- **(20), (21).** On file: row 1157 (1), one second level with factor 1/4. New: all d levels with multiplicity. (20) at d = 2 implies row 1157 (1). Bearing: every charged slot after the first in each sector is bounded by an open quantity, the neutral quarter-time trace.
- **(22).** New. Not used toward any form.
- **(27), (29), (30) as comparisons.** New. Their right sides are open quantities (6.2). (29) shows that one neutral residue class at a time shorter by q^2 controls the full neutral trace: S_j(t; q) <= theta^neu_j(tD) trivially, and theta^neu_j(q^2 t D) <= s^(q^2) + s + (q^3 - 1) s^(q^2/4) + o(1) with s = S_j(t; q).
- **Controls.** Frozen-group precedents are on file (INPUT 648 cites `gap-oddgap-max.md` 255-272 and `gap-l3-direction-fable.md` 125-127; I did not open these two files). New: the pressure ceiling (1) for the sign group at the SA numerical couplings, and that this system passes the neutral test of (31) and fails the twist test.

### 6.2 Sufficient estimates

- **(28). Class (c)†: equivalent to `SeedSA` up to a fixed enlargement of the side. Not checked strictly weaker.** Forward: (28) at r gives `SeedSA` at the same r (table row 25). Converse (PROVED here; my argument, checked by no one; it uses `phi_iter` and Lemma E' as CITED in section 4.3). Let `SeedSA` hold at side D_0 = r_0 L^k on an infinite set of k. Put b = 2^h D_0. `phi_iter` gives Phi_2(b) <= delta_h = (7/10)^(2^h)/70. The term j = 3 of the fold has weight one, so g(b; (2b)^3) <= delta_h. Put D = 4b. Lemma E' at time b (the side is 2b, and 3 <= b < 2b) enlarges a side 2b to 4b at the cost of a factor 4, and to 8b at the cost of a factor 8. So g(b; B_j) <= 512 delta_h on the four boxes of base D, and theta_j(b) <= 2 x 512 delta_h =: T, by e^x - 1 <= 2x on [0, 1]. Then s_j = theta^neu_j(D/4) <= T. Also b_(j,chi) <= theta_j(D) <= theta_j(b) <= T. Also I_g(v) >= g v >= v, so I_g^-1(s_j) <= s_j. So C_j <= 14 T, s_j^4 + C_j <= 15 T and 2 sum_j w_j log(1 + s_j^4 + C_j) <= 450 T. At h = 6 this is below 1/100 (Lean line c22). So `SeedSA` at r_0 gives (28) at r = 256 r_0 on the same cutoffs. At the same r the implication from the seed to (28) is not proved, and the trace identities alone do not give it: (28) reads the neutral trace at time D/4, and a positive spectrum with N neutral levels at one box energy E, with N e^(-E) small and N e^(-E/4) large, meets the seed bound and violates (28) (a GUIDE on abstract spectra, not a statement about the Wilson family). The inputs of (28) are the neutral excited trace on the four boxes at a quarter of the time, and the seven zero-momentum charged top weights per box. The second is the electric flux energy, the twist free energy in spectral form (INPUT 680 says the same). Neither input is proved. The return says that it has not shown (28) weaker than the seed (INPUT 572); I agree.
- **(30) as a criterion (INPUT 613). Class (c)†, by the same argument** with D = 4 q^2 b: the time D/(4 q^2) equals b, each enlargement of a side costs at most 8 q^2, so S_j(1/(4 q^2); q) <= theta_j(b) <= 2 (8 q^2)^3 delta_h and b_(j,chi) <= theta_j(b); delta_h tends to zero, so one fixed h makes the fold test pass with the four short traces below 1/16.
- **(31). Class (c)†: equivalent to `SeedSA` up to the fixed enlargement 512 q^2 2^h of the side (h = 7 for q = 3, Lean line c21).** The return proves this itself, and both directions HOLD (table rows 28, 29). Its two parts, taken separately:
  - S_0(1/(512 q^2); q) <= 1/8 is a form of the neutral input on file. It implies the hypothesis of N(r) on the same cube (step 1: theta^neu_0(D/512) < 1/2). So at a fixed side it is at least as strong as N(r)'s input, not weaker. By (29) (see 6.1) it is implied by a bound on the full neutral excited trace at time D/(512 q^2), and it implies a bound on the full neutral excited trace at time D/512. It is the neutral excited trace input up to the fixed factor q^2 in the time.
  - Z_12/Z >= 2^-45 is the twist free energy at the box in threshold form. Given the first part, row 1161's test leaves two cases on the cube: every single-plane ratio is above 1 - 2^-18 (periodic branch: theta_0(D) <= S_per(D/2) < 2^-19, and a ratio is at least (1 - theta)/(1 + theta)), or every one is below 2^-45. So the floor 2^-45 asks for the same thing as a floor near one: the selection between the two branches of row 1161. It is not a weaker open statement. The two cases are the return's own separation paragraph (INPUT 640), and the return says that it cannot select the branch (INPUT 680).
- **Repeat test.** As a reduction (31) repeats what is on file. Row 2297 (`cmtej-checkneutralprop-astra62.md` 94-108, 133; October; by Codex gpt-6.2-astra) has: the bridge Phi_2(n) <= 240 S_w(n/2; n^3) by doubling sides at time n/2 at a factor 4 each; in the periodic branch Phi_2(n) < 240/2^19; N(r) plus the selection (13) of row 1161 gives the full-pressure entrance at side r on its pairs; and conversely full pressure at side r gives N(2^15 r). Steps 2 and 3 and the constant 240 x 2^-19 of (31) are this argument on SA. Row 2431 Corollaries 4.1 and 4.2 are reductions of the same kind (two numbers on one torus give E(r); N(r) and a mean twist ratio >= 3/4 on N(r)'s torus give E(r)). The return was not allowed to read rows 2431-2434 (FINISH row 2437), and it cites rows 1161 and 705 for steps 2 and 3, not row 2297. What differs from the derivations on file: the neutral number is one momentum residue class, reached by phase harmonics of degree q and 2q, at a time shorter by q^2 (this is (29), new); the twist number is a finite threshold on one single-plane ratio at the same cube; the family is SA, with the enlargement 512 q^2 2^h in the converse. I see no overlap with row 2432 in its ledger text (pinned-cell stiffness, a Pfaffian cubic seed, a U(1) twist bound); I did not open its file.
- **Model rows.** Row 2420 found row 2417's (12) to be `SeedSA`. Row 2434 found `OneFoldSA` equivalent to the seed up to one doubling. Row 2433 found no input weaker than the existing neutral alternative. Rows 2252/2263 found the crossing bound equivalent to a neutral gap. The same test here: (28), (30) and (31) are equivalent to the seed up to a fixed enlargement of the side, and the two parts of (31) are the neutral excited trace and the twist free energy at the box.

### 6.3 Progress in the team's sense

† No new input of the return is progress in the team's sense (proved, or checked strictly weaker). The inputs of (28), (30) and (31) are open, and each criterion is equivalent to the seed over sides. The lemmas of 6.1 are proved and new at their scope; they keep credit at that scope. None of them is an upper bound on the neutral zero-momentum low-energy weight or a lower bound on a twist ratio.

**Rule-14 note for every verdict marked †.** These verdicts are checks of scope. They do not reject, close or kill anything. If one of them is used to reject, discard, kill, park or deny credit to work, the team's rule 14 (b) first needs its exact text checked by two providers other than the return's author (OpenAI) at their highest effort. This file is a check by one such provider (Anthropic). No second provider has checked this text.

## 7. Band statement

The return claims no proved statement at a named coupling strictly above 0.816009490 and below the weak-coupling control. Its quantitative statements are on the SA ray, where beta_k tends to infinity. (6), the diagonal operator (11)-(12) and (20) hold at every beta > 0, so also at every coupling of the band. They are structural: they hold for the sign group and for every model with the same positive kernels, they bound no form, and they tell no theory apart from SU(2). † No proved statement of the return lies strictly inside the band in the team's sense.

## 8. Selectivity

The return names no step that separates SU(2) from another theory (INPUT 672-674). So there is no separating property whose use I could check. I checked each comparison theory of the brief against the proved steps.

- **Finite subgroup with the same centre (rows 780, 783, 843).** The sign group {1, -1} with weight exp(-beta (1 - sigma)) is the Wilson theory of a subgroup of SU(2) that contains the whole centre. PROVED in the return and redone here (table row 31): at the SA numerical couplings it satisfies (1) and every structural input (positive transfer, real Gram expansion, centre flips, four dimensions); its neutral trace including the vacuum tends to one at every fixed positive time, so it passes the first test of (31); its twist ratios tend to zero; Phi_2 tends to 15 log 8. So every proved step of the return is consistent with a system in which the seed fails. For Q_8 and the binary polyhedral groups the structural inputs are the same (ARGUED, not written out: restriction of the same class function and the same Gram formula; -1 is in the group). The pressure ceiling (1) at these couplings is not decided for them, in the return or here.
- **Weak compact U(1).** The return says that the circle admits the sign flips and the transfer arguments and that it does not assume the SA pressure estimate for it (INPUT 673). I did not decide (1) for the circle. No step separates.
- **Weak 5D SU(2).** No claim. The power four in (1) and the count 42 are four-dimensional, and the SA input does not exist there (INPUT 672).
- **Coexistence twins (rows 1948/1953).** No pressure comparison is made; the energy comparisons do not use log-affinity of the Wilson head (INPUT 674). No step separates.
- **Decoupled spectator.** PROVED in the return and redone here: the factor 1 + exp(-a^5 V) meets every bound, sits at zero momentum, and adds 15 log 2 to the fold.
- The one remark that is specific to SU(2) (a rank-two twisted flat connection exists, INPUT 655) is used in no step. The return says that it gives no lower bound.

† Verdict: no step of the return is selective. The only family-specific input is the CITED SA volume bound behind (1), and the sign-group control shows that (1) together with every other proved step does not exclude failure of the seed.

## 9. Consumer

(28) and (31) each give `SeedSA L M g0 r` at the same r. The consumer is `GapChain.KernelSeed.su2_fixed_observable_gap_of_seed` (`ym4d-cmteu-kernel-seed/GapChain/SeedConsumer.lean`, statement at 130-138, read; INPUT cites 132-155): for all (L, M, g0) of the fixed-observable limit and every integer r >= 1, `SeedSA L M g0 r` gives witnesses on cutoffs in the entrance set, `HasMassGap` at gapRate(2^15 r) = (2/(2^15 r)) log(2^18/5041) (`lean/gapchain/GapChain/Stage0.lean` 243) and a unique vacuum. CHECKED by Codex gpt-6.2-astra (row 2348). I did not replay the kernel theorem; the Sussman-Alpoge environment is not available to me.

- Implication: holds as a kernel theorem on file; INPUT 574 states it correctly. r in 512 N is admissible because the consumer takes every r >= 1.
- Family: SA. Phase: the return selects none; the consumer selects cutoffs inside the entrance set. Field domain: the centred smeared plaquette-energy scalar of the volume-first hierarchy only (row 2334). Multiplicities: all kept.
- Still needed to reach row 2344: the two inputs of (31), or the inputs of (28), on infinitely many k at one r. All are open.
- Rows 2245 and 2281 are October statements. The return has no October estimate; its only analytic input is the SA volume bound. Step 1 of (31) gives the hypothesis of N(r) on an SA cube from the projected input, but the consumer of N(r) (row 2281 Theorem 7.1 with row 2297) is stated for October.

## 10. First unproved step

Stated exactly. Fix the SA data (L, M, g0) and an odd q >= 3 that divides a power of L. Find one r in 512 N such that for infinitely many k, with D = r L^k and beta = betaAt(L, M, k, g0):

1. the sum, over the eigenvalue slots i of the transfer T_0 of the periodic cube D^3 that are not the vacuum, are electrically neutral and have all three momentum labels divisible by q, of (lambda_i/lambda_0)^(D/(512 q^2)) is at most 1/8; and
2. Z^12_beta(D^4)/Z_beta(D^4) >= 2^-45, where Z^12 carries the centre twist in the single plane 12.

Both are unproved, as the return says (INPUT 680). The step is an equivalent of the seed, not a weaker statement: (1 and 2 at r) implies `SeedSA` at the same r, and `SeedSA` at r_0 implies (1 and 2) at 512 q^2 2^h r_0 for one fixed h. So over sides the conjunction is the seed itself, and at a fixed side it is at least as strong as the seed. Part 1 is the neutral excited trace input. Part 2 is the twist free energy at the box. In the return's own words there is still no small upper bound for the neutral low-energy weight at one r, including zero momentum, and no selection of the branch with a twist floor.

## 11. What this check did not verify

- The Sussman-Alpoge release. (1) and everything at scope S-SA rest on the reading of the release in rows 2299 and 2306 ((L1) at every level t with the floor through t; C3/C4; C6; the expansion bound). Row 2299 (Claude Fable 5.2) made the reading; row 2306 (Codex gpt-6.2-astra max) checked it against the release's own axiom index and did not re-elaborate the release proofs (FINISH row 2306). I read row 2306's file and row 2343's check of the coarse links (Claude Opus 5.5). I did not open the release, and the release environment is not available to me.
- The kernel theorems `phi_iter` and `su2_fixed_observable_gap_of_seed` were read, not replayed (row 2348 replayed them).
- Row 1161's inputs (3) and (5) were read and followed; I re-derived its (4), the two-branch argument and every constant of the explicit test. Row 1162 (Claude Opus 5.5) is the check on file. My reading is a second Anthropic reading of that test, not a check by a third provider.
- In section 9 of INPUT the extraction steps are compactness arguments. I verified each implication; I did not write them out at full length. (22) is not used toward (27)-(31).
- This is one line-by-line reading by one model. It is not a second derivation of any claim and it is not an audit. The guides of section 5 are floating point.

RESULT: Every PROVED claim of the row 2437 return HOLDS at its stated scope when redone line by line (32 table rows; no FAILS; no corrected statement): on the Sussman-Alpoge family at its own couplings, for every fixed integer side r >= 1 (r in 512 N for (31)), late cutoffs, all momenta, all eight electric sectors and all multiplicities, conditional on the cited SA inputs as rows 2299/2306 read them (not replayed; the release environment was not available to me) and, for (31), on rows 1161/1162, 705/707 and 2344/2348; (6), the diagonal operator (11)-(12) and (20) hold at every beta > 0. Proved and new at that scope: the pressure ceiling at every aspect (1), the residue-class comparison (4), the box-energy floor eta/2 for every non-zero momentum on the aligned boxes (16), the mixed time inequality (6) with propagation of twist zeros (7) and the all-or-none dichotomy for the 63 twists, the finite diagonal transfer with K\* = UK, the level-sum comparisons (20)-(21), the fixed-residue exclusion (22) and the comparisons (27), (29), (30); none of them bounds the neutral zero-momentum low-energy weight or gives a twist floor. The sufficient estimates (28), (30) and (31) are equivalent to SeedSA up to a fixed enlargement of the side ((28) at 256 r_0 by my converse with a Lean-checked constant; (31) at 512 q^2 2^h r_0, h = 7 for q = 3); their inputs are the neutral excited trace at a shorter time and the twist free energy at the box in threshold form, and (31) repeats the reduction of rows 1161, 2297 and 2431 with one new ingredient, the projected comparison (29). No new input is progress in the team's sense: no open input is proved, and none is checked strictly weaker than one on file. No step separates SU(2) from the sign-group control (a subgroup of SU(2) with the same centre, at the same numerical couplings), compact U(1), the coexistence twins or a spectator; the return claims none. These two verdicts are a check by one provider (Anthropic) and need the two-provider highest-effort check of rule 14 (b) before any adverse use. No proved statement lies strictly inside the band (above 0.816009490 and below the weak-coupling control). First unproved step: at one fixed r in 512 N on infinitely many SA cutoffs, S_0(1/(512 q^2); q) <= 1/8 and Z_12(D^4)/Z(D^4) >= 2^-45; the conjunction is an equivalent of the seed (it implies SeedSA at the same r, and SeedSA at r_0 implies it at 512 q^2 2^h r_0), not a weaker statement.
