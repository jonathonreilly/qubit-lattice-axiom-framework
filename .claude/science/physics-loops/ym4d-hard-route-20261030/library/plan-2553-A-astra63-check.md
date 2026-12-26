# Check Ac of run A of PLAN 2553.1 (FINISH row 2557)

Checker: Claude Fable 5.2, maximum effort, fresh session, not the author. Author of A: gpt-6.3-astra (row 2555).

Object: `LANE/library/plan-2553-A-astra63.md`, 414 lines, SHA-256 `4b5dcfce13705b627e94369c8099c320d09e66da2f1699cfb91c858973d80dc6`, with its folder `LANE/ym4d-plan-2553/A-2555/`.

Notation. A:n is line n of that file. PLAN:n is line n of `LANE/library/next-plan-2553-astra63.md`, revision 2553.1 (A calls it P). C0:n is line n of check 0, `LANE/library/next-plan-2553-astra63-check.md`. Equations (1)–(24) are PLAN's and (25)–(48) are A's. The symbol * is PLAN's order of limits, mesh first and then periods. A level is one split s of the hierarchy of PLAN:69–73. r_js, a_j and p_j are the scores of (1).

Labels. PROVED (a complete written proof), CHECKED (with the checker's name), ARGUED, GUESSED, CITED (file and line). Verdicts: HOLD means that I re-derived the statement at the scope given and found no failing step, so it is CHECKED by Claude Fable 5.2. FAIL means a wrong statement or step. OPEN means that no proof is offered.

## 1. Verdict

1. **No claim of A fails.** The displays (25)–(46) and (48) HOLD at the scope A states. I re-derived each by hand (§5), tested the hardest ones on a second data path (§6), and replayed A's two Lean files (§11).
2. **(A) is neither proved nor refuted.** (A), its residual (47), (B), (T) and the mass gap are OPEN. A says the same (A:12, A:414).
3. **What survives** is (46): on every radius N ≤ j < 2N of the matched SU(2) family, for the single vector (14), the original scores r_js summed over a rule-defined set 𝒟_j of levels are at most C_paid. The constant does not depend on the mesh, the period, the bare coupling, j, the accuracies or the number of levels. No near-perfect level is excluded and nothing is said about the maximum p_j.
4. **What (46) does not give.** Which levels lie in 𝒟_j is decided by conditional variances of the actual law at the actual cutoff. There is no lower bound on how many levels lie in 𝒟_j on the matched family, in A or here. Since r_js ≤ 1, a total over a set of levels was already bounded by the number of its levels, so (46) is not shown to remove anything on the matched family. The proof uses nesting, support and conditional independence across one empty layer of cells only. It therefore holds word for word on PLAN's Poisson column laws. On one of them (A) fails (PLAN:508–510), and the references of the tests do not follow the falling variances there (A:343).
5. **Classification** (§8). Not a proof of A. A correct uniform partial Wilson estimate, credited at its scope, for which the removal of an unbounded contribution is **not certified**. No strictly weaker replacement: (47) is equivalent to (A) given (46). No adverse test against Wilson. One checked limit of an inference (A:343). Overall an ordinary open return that carries proved conditional estimates.
6. **PLAN §3 applied literally** (§9). The precise partial success of §3(3) is not certified: every clause holds except "whose total was previously unbounded in the estimate", which I can certify only in the sense "no uniform bound had been written for this rule-defined set", not in the sense "the set is an unbounded list". **B is not released by this check.** Text B needs no edit. The one point of reading is stated in §9.3 so that the lead can rule on it without another run.
7. **No eligible repair.** Nothing failed, the missing estimate is (A) itself on the complementary levels, and §3(4) gives no repair for mere openness. §3(6) applies: decide again.
8. **Nothing came off the input list. No endpoint change. No mass gap.**

## 2. What was read and what was run

Read in full, as primary sources:

- `BRIEF.txt` in this folder, 19 lines. Its first three lines are text Ac of PLAN:172–174, unchanged (compared by script with `LANE/ym4d-plan-2553/briefs/Ac.txt`).
- PLAN, 565 lines, SHA-256 `8fd7a24a016d4dc13b9e97acf774d0d80a3301b200d0269757dfef72aca5432d`. This is the hash that A:16 and A's manifest give.
- A, 414 lines, hash as above. It equals the entry in `A-2555/manifest.sha256`.
- Check 0, 243 lines, SHA-256 `0add0867e0b49eb4b024200024768c58c97be153655b8560a6483e1a16c1270f` (equal to A's manifest entry). Its section 11 is absent from my copy, as the brief says.
- `LANE/committee-Y/BRIEF-2555.txt`, the brief that A received (owner frame and text A of PLAN:160–168).
- `LANE/ym4d-plan-2553/A-2555/`: `Offsets.lean`, `Tree.lean`, `checkpoint.md`, `preflight.tsv`, `manifest.sha256`, `packet-check.log`, `check_packet.sh`, `lean-01.log` to `lean-07.log`.
- `LANE/library/cmtev-contract-r8.md` lines 34–99 (terms: Consumer, Reduction, Strictly weaker, Credited at scope, Progress, Deferred), and `LANE/FINISH.md` rules 12–14 with the yardstick line (lines 69–73) and rows 2553–2557.

Not opened or not used: the October and November releases, the outside thread, the December manuscripts, the files of check 0 in `check-2554/`, and every earlier check whose new arguments nobody has checked. The base was not replayed.

Run (details and receipts in §6 and §11): a replay of A's two Lean files; one Lean file of my own with twelve arithmetic facts; seven exact integer or exact rational test scripts; one floating-point guide with a diagnosis script. None of these is a proof step.

## 3. What is actually bounded

### 3.1 The statement

CHECKED by Claude Fable 5.2 (proofs in §5; the term K_9/δ is CITED from PLAN:308–310 as CHECKED by Claude Opus 5.6 at C0:42 with K_9 = 1879).

Fix δ, τ in (0,1) and an integer p ≥ 1 once. Take the matched periodic SU(2) Wilson law at a finite cutoff on the ordered tails, that is with cell widths between ℓ and 3ℓ, a mesh fine enough for the propagation bound of PLAN:241 and the layer count of A:110, and room m > 4·2^K where 2^K is the least power of two that is at least 8R (A:185). Take any radius N ≤ j < 2N, the vector F° of (14) with any fixed positive weights such that Σ d_i M_i is finite, and h_j = Q f_j. Then

  0 ≤ a_j − Σ_{s ∉ 𝒟_j} r_js = Σ_{s ∈ 𝒟_j} r_js ≤ C_paid,

  C_paid = K_9/δ + 3p_0/τ + 6p_0 + 12L + C_2/τ + 2C_2[1+4(p−1)]/τ + 8/(1−√(3/4)),

with p_0 = 2⁴, L = 8(⌈4b/ℓ⌉+3), C_2 = 1,520,435,200. Here W_s = m⁴v_js/b_s, Z_s = m⁴v_js/n_s, H = ‖h_j‖², ℛ_j = {s : l(n_s) ≥ R}, 𝒮_j = {s : l(n_s) < R}, and 𝒟_j is the union of the following lists (A:287–290).

| List | Levels | Price | From |
|---|---|---|---|
| 1 | zero denominators; s in ℛ_j with W_s ≥ δH | K_9/δ | PLAN (9) |
| 2 | s in ℛ_j, s ≥ 4, W_s ≥ τW_4 | 3p_0/τ | (30) |
| 3a | s in 𝒮_j with W_s ≥ τℰ_j, ℰ_j = M_K + Σ_{r≤K} G_r | C_2/τ | (41) |
| 3b | 𝒫_{j,p}: s in 𝒮_j with W_s(h_j) ≥ τM_K(g) and W_s(e) ≤ n_s^{−1/2}W_s(h_j) | 2C_2[1+4(p−1)]/τ + 8/(1−√(3/4)) | (43)–(45) |
| 4 | one dyadic band of W on ℛ_j and one dyadic band of Z on 𝒮_j, among the levels left | 6p_0 + 12L | (33) |

In 3b, g is the projection of h_j onto the space ℒ_p of (42) in the norm √M_K, and e = h_j − g.

### 3.2 The positive part, the components and the translations

- The left side of (46) is formed from the scores of (1) exactly as PLAN defines them: all components of (14), all expectations and all m⁴ origins are combined first, then the positive part is taken, then the quotient (A:78, A:305–312).
- A's proofs bound a larger quantity. With c_D the real inner product of the two predictions at one origin, summed over all components, the proofs bound Σ_D (c_D)_+ ((28)) or Σ_D |c_D| ((34), (40)), and (Σ_D c_D)_+ is at most either. So the bound is valid for the original scores, and it would remain valid if the positive part were taken origin by origin. It is not a statement about single components: the sign test and the denominators are those of the whole vector.
- The exterior is averaged with its actual law. Every inner product is in the full L² of the torus law. No estimate is pointwise in the exterior and no supremum over boundary data occurs.
- No invariance of the law under a shift by one cell is used. The averages over origins enter through permutations of origins and through counting (A:67, A:207).

### 3.3 Spatial differences and accuracies

The estimate is for the one vector F° of (14), which contains every pair of displacement and accuracy with its fixed weight. The proofs use only that h_j is a mean-zero element of the direct Hilbert sum and that its support lies in the swept neighbourhood of the surface X(j) (PLAN:241). The bounds M_i, the weights d_i and the size of the vector do not enter C_paid. There is no statement for one accuracy or one displacement alone, and none is needed by PLAN:65.

### 3.4 Which radii count

- For (46): every radius N ≤ j < 2N on the tails. The lower density of this set is one (A:303).
- For (A): only radii on which the residual Σ_{s∉𝒟_j} r_js is also bounded. Nothing is known about how many there are. A:303 says so: "It does not certify any positive density for the full sum."

### 3.5 Dependence on the cutoff

- The price C_paid does not depend on the mesh, the period, β, m, j, N or the accuracies. L depends only on b/ℓ. HOLD.
- The set 𝒟_j does depend on the cutoff. Each test compares W_s or Z_s with H, W_4, ℰ_j, M_K(g) or a dyadic value, and all of these are conditional variances in the torus law at that cutoff. The projection g is also taken at that cutoff. So the residual in (47) is a sum over a cutoff-dependent set of levels. A:303 says so: "The count in a variance band can depend on all the cutoffs."
- The statement needs the tails only for room (m > 4·2^K) and for the count of layers. No limit of a ratio is taken (A:91).

### 3.6 The growing number of levels

- The price does not grow with the number of levels. HOLD.
- The number of levels that the price covers is not controlled. Lists 1, 2, 3a and 3b are floors on a conditional variance relative to a reference. List 4 is one dyadic band per list. A level whose variance lies below every reference and outside the two chosen bands stays in the residual, and nothing bounds the number of such levels: after a floor fails, W_s can keep falling through arbitrarily many dyadic bands, and one band is paid.
- So every scale range can remain in the residual: remote levels with W_s < min(δH, τW_4) outside the chosen W band, and local levels with W_s < τℰ_j, outside 𝒫_{j,p} and outside the chosen Z band (A:314).

### 3.7 Near-perfect levels

None is excluded, openly or implicitly. A level with r_js close to one may lie in 𝒟_j and is then paid inside C_paid, or may lie in the residual. The restriction s ≥ 4 in list 2 only says where the reference W_4 is taken. Levels 0 to 3 are not dropped from a_j. They are in list 1, in the band, or in the residual. (46) gives nothing on p_j, and A:316 says so.

### 3.8 The hypotheses actually used

CHECKED by Claude Fable 5.2 by reading every step of §5 for its inputs.

- (25)–(33) use only that the P_D are conditional expectations on nested sets and that P_C h = h when C misses the support of h. They hold for every probability law on the link variables. I confirmed this on random laws with no locality at all (§6, test 2).
- (34)–(45) use in addition only this: two sets of cells with one empty layer of cells between them are conditionally independent given all other links. This holds for every positive law whose density is a product of factors that each see cells at mutual distance at most one.
- (46) adds PLAN (9), which has the same kind of inputs (C0:92).

No property of the Wilson action beyond locality and positivity is used. β, the group and the dimension of the gauge group do not enter. A says this at A:78 and A:149. In the words of A's own prompt (A:4), the estimate is not yet "the first genuinely dynamical estimate". This is the reason for §1, point 4.

## 4. Material claims

There is no FAIL, so no failure type is assigned. "First unpaid step" names what a user of the row still has to supply. HOLD rows are CHECKED by Claude Fable 5.2 at the scope in the row. Rows 24 and 25 are outside Wilson.

| # | Claim | A | Verdict | Reason | First unpaid step |
|---|---|---|---|---|---|
| 1 | Gaussian-martingale challenge: a finite budget of absolute costs does not bound the relative costs | 18 | HOLD | Innovations with variances ρ^s: each step spends the fraction 1−ρ of what is left, for ever. A test of an inference, not of Wilson. | none |
| 2 | Ledger after PLAN (9): unpaid are the remote levels with W_s < δH and all local levels | 20–24 | HOLD | CITED from PLAN:302–335, CHECKED by Claude Opus 5.6 at C0:42–44. Both lists are unbounded (PLAN:304, 335). | none |
| 3 | (25), and c_D = e(D,A) when B misses the support | 30–35 | HOLD | ‖U‖² = L_D − L_B and ‖V‖² = L_D − L_A by nesting; then c ≤ ‖U‖‖V‖. If B misses the support, U = z and ⟨z,V⟩ = ‖V‖². §5.2. | none |
| 4 | Offset transport: uniform marginals, nested support, mass ≥ 1/(3n) on both end placements; (26) | 39–54 | HOLD | Re-derived; needs 0 < g ≤ l ≤ 3g, which the length rule gives. Built explicitly for 3280 splits with zero violations; the construction first fails at l/g ≈ 3.03 (§6, test 1). Lean replay §11. | none |
| 5 | Each anchor sum in (27) decreases down the hierarchy and pays one third of each end child that meets the anchor, also on a whole circle and in an unrestricted coordinate | 58–69 | HOLD | Three cases, §5.4. On a circle the reserved mass 2/(3n) per child offset fits under 1/l because l ≤ n. | none |
| 6 | (28) | 71–78 | HOLD | Per origin: both children touch the support, use (25); one touches, use the one-child identity; none, zero. §5.5. Exact tests on rings and a 4×4 torus, §6. | none |
| 7 | (29)–(30): corner anchors, W_s ≤ T_s^R ≤ p_0W_s, restart at any remote level at price 3p_0W_u | 95–106 | HOLD | A cyclic interval of at least R cells that meets an R-interval contains one of its end cells. All sides on ℛ_j are at least R. §5.6. | none |
| 8 | L = 8(⌈4b/ℓ⌉+3) layers; (31)–(32): restart at any level at price 6LZ_u | 110–127 | HOLD | Every support link starts within the propagation distance (< b) of a face in that face's normal coordinate, and an arc of length 4b meets at most ⌈4b/ℓ⌉+2 cells. Sides lie between n_s/2 and n_s. §5.6. | none |
| 9 | Z_s differs from W_s by a factor of order n_s³; (32) is not a bound on Σ W_s r_js | 129 | HOLD | Counting of offsets that meet a sheet. | none |
| 10 | (33): one dyadic band costs 6p_0 on ℛ_j and 12L on 𝒮_j | 133–138 | HOLD | Divide (30), (32) at the first member of the band by t. | none |
| 11 | Separated sets commute; (34) | 148–158 | HOLD | In fact c_D = ⟨(P_{D∖λ_L} − P_D)h, (P_{D∖λ_R} − P_D)h⟩ exactly, then Cauchy–Schwarz. §5.7. Exact test of the identity: 105 instances hold; with a range-two law all 22 fail (§6, test 5). | none |
| 12 | (35)–(36): A_k = M_k − M_{k−1} + Γ_k, 0 ≤ Γ_k ≤ C_1G_k | 162–181 | HOLD | Joint decomposition by the commuting child residuals; t − 1 ≤ t(t−1)/2; each pair is split by a central layer. 120 pairs, so C_1 = 256 has slack. §5.8. | none |
| 13 | (37), both lines | 185–196 | HOLD | Own derivation of line 1 by a nested chain of sets, §5.9. Line 2 telescopes over refinements. Exact tests reach ratio 1.0000 and the control without the mixed term is violated. | none |
| 14 | (38): mixed term ≤ 8·2^{4(k+1)}G_{k+1} | 198–205 | HOLD | The union residual is dominated by the sum of at most eight commuting face residuals; each lies in a slab product of a cube of side a_{k+1}. Needs k+1 ≤ K. | none |
| 15 | (39): refined nodes hit one of nine planes; weight 36·2^{4k}Σ2^{r−k}A_r | 207–212 | HOLD | A node missing all nine planes is inside D∖λ or beyond a buffer, so it stopped. Exact count in four dimensions for n = 65..140: 4960 cases, zero violations (§6, test 7). | none |
| 16 | (40)–(41) and C_2 = 1,520,435,200 | 216–236 | HOLD | b_s ≥ (n/2)⁴, 2^k < 4n, at most twelve levels per k (D_1 = 20 has slack), then (36). Arithmetic by the Lean kernel, §11. | none |
| 17 | (42)–(43): Σ_r G_r(g) ≤ 4(p−1)M_K(g) on ℒ_p | 242–255 | HOLD | One cut tree per first direction; a nonzero joint component has at most p terminal nodes, so at most p−1 branchings. §5.11. Exact test, §6. | none |
| 18 | The projection g of h_j onto ℒ_p in the norm √M_K exists | 257–259 | HOLD | √M_K is equivalent to the L² norm on mean-zero readings at fixed cutoff, with cutoff-dependent constants that enter no estimate. | none |
| 19 | (44)–(45) | 261–281 | HOLD | ‖Jh‖² ≤ 2‖Jg‖² + 2V_D(e) with J a projection below R_D; (40) and (43) for g; Σ n_s^{−1/2} is geometric. §5.11. | none |
| 20 | (46), C_paid and its uniformities | 285–301 | HOLD | Sum of rows 2, 7, 10, 16, 19. Overlaps only help. Uniform in mesh, period, β, j, accuracy and number of levels. | (47) |
| 21 | Certified candidates: all N ≤ j < 2N, density one, for (46) only | 303 | HOLD | (46) is unconditional on the tails. The same line says that it certifies no density for the full sum and no count of paid levels. I agree with both. | a count of paid levels on the matched family |
| 22 | (47) is the sole residual; with (46), (47) and (A) are equivalent | 305–314 | HOLD (the equivalence) | a_j = paid + residual and 0 ≤ paid ≤ C_paid. So (47) ⇒ (A) with C = C_paid + C′, and (A) ⇒ (47) with C′ = C. | (47) itself is OPEN |
| 23 | Consumer: on radii with the residual bound and p_j ≤ 1−η, (2) holds with multiplier D_0 exp(2(C_paid+C′)/η) | 316 | HOLD, conditional | PLAN:263–299 with C = C_paid + C′ (C0:41). A's caution that a marginal fraction need not meet the residual set is correct. | (47) and the margin on the same radii |
| 24 | Two-intensity control: all G_k vanish, (48), all local levels and all remote levels from level 4 are paid, (9) pays none of them for large j, unboundedly many scores are positive | 322–339 | HOLD, outside Wilson | Re-derived from PLAN:498–526 (CHECKED by Claude Opus 5.6, C0:56): linear swept reading, nonnegative bridge covariances, W_s^μ between cH_μ and B_0H_μ, slow part O(1/P). It shows what the tests can cover on that law. It says nothing on what they cover on Wilson, and A:322 says so. | none |
| 25 | Limit of the inference: §§2–5 with summable or vanishing mixed terms cannot give (A) | 343 | HOLD, outside Wilson, scope pinned in §9.4 | The intensity-1/P law satisfies every hypothesis of §3.8, has h_j in ℒ_1 and all G_k = 0, and (A) fails on it (PLAN:508–510, C0:56). | none |
| 26 | Wilson issue and target check | 345–347 | no verdict | ARGUED by A and offered as such. I found nothing in it that contradicts a checked statement. | — |
| 27 | Lean: integer and tree lemmas only | 351–408 | HOLD | Replayed under 4.36.0: exit 0, the fifteen axiom lines equal A's. The theorems state what A:353–354 says. The 35 quoted lines equal A's logs. No `sorry`, no `native_decide` in the two sources. §11. | none |
| 28 | Record: hashes, no numerical guide, no base replay, one continuation | 379, 410–412 | HOLD as far as it can be checked | Hashes of PLAN, check 0, A and both Lean files equal the manifest. | none |
| 29 | **(A)** | 12, 414 | **OPEN** | No proof and no refutation. | **(47)** |
| 30 | (B), (T), mass gap | 12, 414 | OPEN | Nothing offered. | (A), then the margin |

Points of slack that I noted while re-deriving. None changes a statement: 120 pairs against C_1 = 256 (A:173); two faces per direction give 2 in place of 8 in (38) (A:204); at most twelve levels share a value of k against D_1 = 20 (A:221); 2Σ_s n_s^{−1/2} over all levels is below 1/(1−√(3/4)) ≈ 7.5, because n_s > 64, against the allowance 8/(1−√(3/4)) ≈ 59.7 (A:276); the propagation distance is below b, against 2b (A:110).

## 5. My derivations

All PROVED here by hand, at the scope of the matching row of §4. Where the route is A's I say so; the steps were worked again, not copied. Where it differs I give mine.

### 5.1 Standing facts

𝓗 is the real Hilbert space of square-integrable vector readings with the components of (14), in the torus law. A set D of cells is also read as the set of links that start in those cells. P_D is the conditional expectation given all links outside D, R_D = 1 − P_D, V_D(h) = ‖R_D h‖².

- **(F1) Nesting.** If C ⊂ D then P_D P_C = P_C P_D = P_D. So P_C − P_D is an orthogonal projection, ‖(P_C − P_D)h‖² = V_D(h) − V_C(h) ≥ 0, and R_C ≤ R_D.
- **(F2) Support.** If no link in the support of h starts in C, then P_C h = h.
- **(F3) Separation.** Call E and E′ separated if no plaquette has a link starting in E and a link starting in E′. The links of one plaquette start at sites that differ by at most one lattice step in each coordinate, so their cells differ by at most one index in each coordinate, cyclically. Hence E and E′ are separated as soon as, in some coordinate, their index sets are at distance at least two both ways round the circle. For separated sets the Wilson density, given the links outside E ∪ E′, is a function of the E-links times a function of the E′-links. So P_E P_{E′} = P_{E′} P_E = P_{E∪E′}, likewise for several pairwise separated sets, and all the residuals R involved commute. A product of commuting projections is the projection onto the intersection of their ranges.

(F1) and (F2) hold for every probability law. (F3) holds for every positive law whose density is a product of factors that each see only cells at mutual distance at most one. Nothing else about the law is used below.

### 5.2 (25) and the one-child identity

By (F1), V = (P_A − P_D)h and U = (P_B − P_D)h are projections of z = R_D h, with ‖V‖² = L_D − L_A = e(D,A) and ‖U‖² = e(D,B). So c_D ≤ ‖U‖‖V‖ ≤ ½(e(D,A) + e(D,B)), which is (25). If B misses the support, (F2) gives U = z and c_D = ⟨z, (P_A − P_D)z⟩ = ‖V‖² = e(D,A) ≥ 0. If both children miss it, then D = A ∪ B (because 2l ≥ n) misses it and L_D = 0.

### 5.3 The offset transport (A §2.1)

Same route as A. Work in units of 1/(3nl). Each parent offset x in 0..n−1 has 3l units and each child offset y in 0..l−1 has 3n units. Put l units on (y,y) and l units on (y+g,y) for every y. These are 2l distinct pairs because g > 0. The parent offset x keeps l(3 − 1[x<l] − 1[x≥g]) ≥ l units and the child offset y keeps 3n − 2l units; both totals are 3nl − 2l². The prefix sums are X(k) = l[3k − min(k,l) − (k−g)_+] and Y(k) = (3n − 2l)k. For 0 ≤ k ≤ l:

- X(k) = l[2k − (k−g)_+] ≤ 2lk;
- 2lk ≤ (3n − 2l)k is the hypothesis l ≤ 3g;
- Y(k) ≤ X(k+g) is the two lines above at l − k. Indeed the parent weights are symmetric under x ↦ n−1−x, so X(k+g) = X(n) − X(l−k), and Y(k) = Y(l) − Y(l−k), and X(n) = Y(l).

Match the remaining mass by rank. A pair (x,y) gets mass only if [X(x), X(x+1)) meets [Y(y), Y(y+1)). If x < y then X(x+1) ≤ X(y) ≤ Y(y), and if x > y+g then X(x) ≥ X(y+1+g) ≥ Y(y+1); both exclude a common point. So the coupling has uniform marginals, lives on y ≤ x ≤ y+g, and gives at least 1/(3n) to each (y,y) and (y+g,y). A pair (x,y) is a child interval that starts x − y cells after the parent, with 0 ≤ x − y ≤ g, so it lies in the parent. (y,y) is the left end child and (y+g,y) the right end child.

The hypothesis 0 < g ≤ l ≤ 3g holds for the length rule: l ≥ n/2 gives g ≤ l, and l ≤ 3n/4 for n > 64 (PLAN:288) gives l ≤ 3g and g > 0.

### 5.4 Anchor sums decrease (A §2.2)

Fix one anchor p with fixed coordinates I, and a level s that splits coordinate i_0, with parent length n and child length l there. Write w_s(p) = Π_{i∈I} t_si and T_s(p) = w_s(p)^{−1} Σ_{D meets p} L_D. For each i in I exactly t_si of the m origins in that coordinate give an interval that contains the anchor's cell (also for a full circle, where t_si = m). So T_s(p) is a uniform average over the offsets in the coordinates of I and a plain sum over the origins in the others.

**Lemma.** T_s(p) − T_{s+1}(p) ≥ (1/3) w_s(p)^{−1} Σ_{D meets p} [1(A meets p)·e(D,A) + 1(B meets p)·e(D,B)] ≥ 0.

- (a) i_0 in I, proper split. Fix the other coordinates and couple the parent offset x with the child offset y by §5.3. Every coupled pair is a child box inside a parent box, so L_D − L_C ≥ 0 by (F1), and T_s(p) − T_{s+1}(p) is the integral of L_D − L_C against the coupling. Keep the mass 1/(3n) on the pairs (y,y) and (y+g,y), where the difference is e(D,A) and e(D,B).
- (b) i_0 in I, split of a whole circle. All m origins meet the anchor, each with weight 1/m = 1/n. The children start at the origin and half a period later. For each child offset y exactly one origin has A at offset y and exactly one has B at offset y. Reserve 1/(3n) on each of these pairs. This uses at most 2/(3n) of each row of mass 1/n and exactly 2/(3n) ≤ 1/l of each column of mass 1/l. Couple the rest by the normalised product. Every proper interval lies in the circle, so every pair is nested.
- (c) i_0 not in I. D ↦ A(D) and D ↦ B(D) are bijections of the origins that preserve "meets p", and w_{s+1}(p) = w_s(p). So T_{s+1}(p) = w_s(p)^{−1} Σ_{D meets p} ½(L_A + L_B), and the difference is w_s(p)^{−1} Σ_{D meets p} ½(e(D,A) + e(D,B)), where both children meet p.

### 5.5 (28)

Let 𝒫 be a list of anchors that all fix the same number of coordinates, B_s = max_p w_s(p) and T_s = Σ_p T_s(p). Suppose every child that touches the support meets some anchor of the list. Sum the Lemma over p, use w_s(p)^{−1} ≥ B_s^{−1}, and note that a child that meets p lies in a parent that meets p. With N_C(D) the number of anchors met by the child C of D,

  3B_s(T_s − T_{s+1}) ≥ Σ_D [N_A(D)·e(D,A) + N_B(D)·e(D,B)].

At one origin: if both children touch the support, N_A and N_B are at least one and the bracket is at least e(D,A) + e(D,B) ≥ 2(c_D)_+ by (25). If only A touches it, (c_D)_+ = e(D,A) and N_A ≥ 1; likewise for B. If neither does, c_D = 0. Hence Σ_D (c_D)_+ ≤ 3B_s(T_s − T_{s+1}), and r_js·Σ_D L_D = (Σ_D c_D)_+ ≤ Σ_D (c_D)_+. This is (28).

### 5.6 (29)–(33)

**Remote levels.** On ℛ_j every side of every child is at least l(n_s) ≥ R. A cyclic interval K of at least R cells that meets an interval J of R cells contains an end cell of J. Otherwise K, being connected, lies in one of the two arcs that remain when the two end cells are removed, and since it meets J it lies in the inner arc, which has R − 2 cells. Applied on each axis: a box with all sides at least R that touches the support contains one of the 2⁴ corner cells of the support cube. Take the corners as point anchors. Then w_s = b_s, the hypothesis of (28) holds for parents and children, and every D with L_D > 0 is counted at least once and at most p_0 = 16 times. So W_s ≤ T_s^R ≤ p_0 W_s and W_s r_js ≤ 3(T_s^R − T_{s+1}^R), which is (29). ℛ_j is an initial interval of levels because n_s does not increase. Telescoping from any u in ℛ_j gives Σ_{s∈ℛ_j, s≥u} W_s r_js ≤ 3T_u^R ≤ 3p_0 W_u, which is (30). Cases (b) and (c) of the Lemma cover the first four splits.

**Local levels.** By PLAN:241 (CHECKED by Claude Opus 5.6, C0:36) the support of h_j lies within maximum-coordinate distance (d+1)·201ℓ < b of the surface links, and every surface link starts on a face. So every support link starts at a site whose coordinate normal to some face is within b of that face. For each of the eight faces take as one-coordinate anchors all layers of cells of the normal coordinate that meet the arc of half-length 2b about the face (A's choice; b would do). Cells are at least ℓ wide, so an arc of length 4b meets at most ⌈4b/ℓ⌉ + 2 of them. There are at most L = 8(⌈4b/ℓ⌉ + 3) anchors, counted with multiplicity. A box that touches the support contains the starting cell of a support link and therefore meets the anchor of that cell's layer. For these anchors w_s(p) is one side length, between l(n_s) ≥ n_s/2 and n_s. Hence B_s ≤ n_s, each D with L_D > 0 contributes at least L_D/n_s and at most L·2L_D/n_s, so Z_s ≤ T_s^S ≤ 2L Z_s and Z_s r_js ≤ Σ_D (c_D)_+/B_s ≤ 3(T_s^S − T_{s+1}^S). This is (31), at every level. Telescoping from any u gives Σ_{s≥u} Z_s r_js ≤ 6L Z_u, which is (32).

**One band.** Let u be the first level of ℛ_j with t ≤ W_u < 2t. By (30) the levels s ≥ u of ℛ_j with W_s ≥ t have Σ r_js ≤ 3p_0 W_u/t < 6p_0. The same with (32) gives 12L. This is (33). The terms are nonnegative, so the band need not be contiguous.

### 5.7 (34) is an identity followed by Cauchy–Schwarz

Take a proper split with interval [0,n) in the split coordinate, so A = [0,l), B = [g,n), λ_L = {g−1}, λ_R = {l}, E = [0,g−1) and F′ = [l+1,n), each times the other three sides. Both layers exist because g ≥ n/4 > 16. E ⊂ A, F′ ⊂ B, E is separated from B, F′ from A, and E from F′; on local levels n < 2R is far below m, so this holds both ways round the circle. By (F1), P_E V = V and P_{F′} U = U. P_E and P_{F′} commute. So

  ⟨U,V⟩ = ⟨P_{F′}U, P_E V⟩ = ⟨P_E U, P_{F′} V⟩.

By (F3), P_E U = (P_{E∪B} − P_D)h with E ∪ B = D∖λ_L, and P_{F′} V = (P_{F′∪A} − P_D)h with F′ ∪ A = D∖λ_R. Hence

  c_D = Re⟨(P_{D∖λ_L} − P_D)h, (P_{D∖λ_R} − P_D)h⟩,

an identity, and (34) is Cauchy–Schwarz with d_D(λ) = ‖(P_{D∖λ} − P_D)h‖² = L_D − V_{D∖λ}(h). The identity is in A's proof (A:158). I state it separately because it can be tested exactly (§6, test 5).

### 5.8 (35)–(36)

For a cube Q of side a_k = 2^k − 1 the 2⁴ children of side a_{k−1} are pairwise separated by central layers, since a_k = 2a_{k−1} + 1. Their residuals R_C commute and P_UQ is the product of the P_C by (F3). Split h into joint components h_T, T the set of children whose residual acts as the identity. Then Σ_C V_C(h) = Σ_T |T|·‖h_T‖² and V_UQ(h) = Σ_{T≠∅} ‖h_T‖², so

  Γ(Q) = Σ_T (|T| − 1[T≠∅])·‖h_T‖² ≥ 0.

For t ≥ 1, t − 1 ≤ t(t−1)/2, the number of pairs in T. So Γ(Q) ≤ Σ_{pairs C≠C′} ‖R_C R_{C′} h‖². Two different children lie on opposite sides of the central layer in some direction i, so R_C ≤ R_{Q_i^−} and R_{C′} ≤ R_{Q_i^+} by (F1), and the range of R_C R_{C′} lies in the range of R_{Q_i^−} R_{Q_i^+}. Each of the 120 pairs is thus bounded by some G_i(Q), and Γ(Q) ≤ 120·Σ_i G_i(Q) ≤ C_1 Σ_i G_i(Q).

Summing V_UQ = Σ_C V_C − Γ(Q) over all origins: each of the 16 child placements runs through all origins, and 16/2^{4k} = 1/2^{4(k−1)}, so A_k = M_k − M_{k−1} + Γ_k. With M_0 = 0 this telescopes to (36). At k = 1 there are no children, UQ is empty, V_∅ = 0 and A_1 = M_1.

### 5.9 (37)–(39)

Setting as at A:185–187: a local split with parent length n, a layer λ, k least with 2^k ≥ 2n, T a cube of side a_k containing D with a uniform offset on each axis, the stopping rule, I and O the unions of the stopped inside and outside nodes. Then 2^k < 4n, n < 2R, so 2^k < 8R ≤ 2^K and k + 1 ≤ K. The number of offsets per axis is a_k − t_si + 1 = 2^k − t_si ≥ n. Stopped nodes are pairwise separated (at their first fork), I ⊂ D∖λ, and O is separated from D.

**Line 1 of (37), my route.** Let J = P_{D∖λ} − P_D, so d_D(λ) = ‖Jh‖². P_O commutes with P_D and P_{D∖λ}, so J = J P_O + J R_O with orthogonal ranges and ‖Jh‖² = ‖J P_O h‖² + ‖J R_O h‖².

- By (F3), J P_O = P_{(D∖λ)∪O} − P_{D∪O}, so ‖J P_O h‖² = V_{D∪O}(h) − V_{(D∖λ)∪O}(h). The sets are nested, I ∪ O ⊂ (D∖λ) ∪ O ⊂ D ∪ O ⊂ T, and V is monotone in the set by (F1). So ‖J P_O h‖² ≤ V_T(h) − V_{I∪O}(h).
- J ≤ R_D, and R_O commutes with J and R_D, so J R_O = J R_D R_O and ‖J R_O h‖² ≤ ‖R_D R_O h‖².

A's route (A:196) places the range of J P_O inside the range of P_{I∪O} − P_T. Both give the same line. Neither assumes that resampling D commutes with resampling the nodes that cross D.

**Line 2 of (37).** Start from the collection {T}. Replace one unstopped node Q of the current collection by its children, until only stopped nodes are left; an unstopped node of side 1 is replaced by nothing. A collection of nodes none of which is an ancestor of another is pairwise separated. With Y′ the union of the other nodes, (F3) gives V_{Q∪Y′} − V_{UQ∪Y′} = ‖P_{Y′}(P_UQ − P_Q)h‖² ≤ ‖(P_UQ − P_Q)h‖² = A(Q). Summing over the replacements, V_T − V_{I∪O} ≤ Σ_{Q refined} A(Q).

**(38).** Assign each outside node to one face that witnesses its separation, and let O_f be the union for the face f. The O_f are pairwise separated, so R_O = 1 − Π_f(1 − R_{O_f}) ≤ Σ_f R_{O_f} as commuting projections, and ‖R_D R_O h‖² = ⟨R_D h, R_O R_D h⟩ ≤ Σ_f ‖R_D R_{O_f} h‖². For a face f in direction i on the upper side let c be the cell just outside D. The cube Q_f of side a_{k+1} = 2a_k + 1 with central layer at c in direction i, starting where T starts in the other directions, has D in its lower slab, because D has at most a_k cells there, and O_f in its upper slab, because O_f lies in T, beyond c, and T has a_k cells and contains D. In the other directions Q_f contains T. So ‖R_D R_{O_f} h‖² ≤ G_i(Q_f). For a fixed offset and a fixed face, D ↦ Q_f is a bijection of origins. Hence Σ_D ‖R_D R_O h‖² ≤ Σ_f Σ_Q G_{i(f)}(Q) ≤ 8·2^{4(k+1)} G_{k+1}. The cube fits because a_{k+1} < 2^K < m/4.

**(39).** Suppose a node misses the plane of λ and the eight planes of cells just outside D. On each axis its interval then lies wholly before the lower outside cell, wholly after the upper one, or inside D's interval. In the first two cases it is an outside node. Otherwise it lies in D and off λ, so it is an inside node. So a refined node meets one of the nine planes. For a potential descendant of side a_r at a fixed place in T, and one plane, the offsets on that axis for which the plane falls into its interval are at most a_r < 2^r of at least n, so the probability of meeting some plane is at most 9·2^r/n. For a fixed offset, the descendant at that place runs through every origin once as D does, so its sum of A(Q) over D is 2^{4r}A_r. With 2^{4(k−r)} places at depth r and 1/n < 4/2^k, the offset mean of Σ_D Σ_{refined} A(Q) is at most (9·2^{4k}/n) Σ_r 2^r A_r ≤ 36·2^{4k} Σ_{r≤k} 2^{r−k} A_r. Averaging over the offset is allowed because (37) holds for every offset and its left side does not depend on it.

### 5.10 (40)–(41)

By (34), W_s r_js ≤ b_s^{−1} Σ_D |c_D| ≤ (2b_s)^{−1} Σ_D [d_D(λ_L) + d_D(λ_R)]. Each layer has the bound of §5.9. All sides are at least n/2, so b_s ≥ (n/2)⁴, and 2^k < 4n gives 2^{4k}/b_s < 8⁴ and 2^{4(k+1)}/b_s < 16·8⁴ = 16⁴. This is (40):

  W_s r_js ≤ 36·8⁴ Σ_{r≤k} 2^{r−k} A_r + 8·16⁴ G_{k+1}.

k is determined by 2^{k−2} < n ≤ 2^{k−1}. A length shrinks by a factor at most 3/4 per round, and 2·(3/4)³ < 1, so at most three rounds, twelve levels, share one k; D_1 = 20 is enough. Summing over the local levels, with Σ_{k≥r} 2^{r−k} ≤ 2 and k + 1 ≤ K, and then (36):

  Σ_{s∈𝒮_j} W_s r_js ≤ D_1[72·8⁴(M_K + C_1 Σ_r G_r) + 8·16⁴ Σ_r G_r] ≤ C_2 ℰ_j,  C_2 = D_1(72·8⁴·C_1 + 8·16⁴) = 1,520,435,200.

Dividing on the levels with W_s ≥ τℰ_j gives the second half of (41). If ℰ_j = 0 every term with a positive denominator is zero.

### 5.11 (42)–(45)

**(43).** Same route as A. Fix a root cube of side a_K and a direction i. Cut it at the central layer in direction i, then in the other directions in a fixed order, and repeat down to side 1. All node residuals commute: an ancestor and a descendant by (F1), two others by (F3) at their fork. Split g into joint components. In a component the active nodes form a subtree that contains the root if it is not empty, because R of a descendant is below R of an ancestor. Its terminal nodes (active, no active child) are pairwise incomparable, so pairwise separated. If a component had more than p terminal nodes, the product of p+1 of their residuals would act on it as the identity and would also annihilate g by (42), so the component vanishes. In a finite tree with outdegrees 0, 1 or 2, counting edges both ways gives: number of nodes with two active children = number of terminal nodes − 1. For a cube Q at the start of a round, G_i(Q; g) is the squared norm of the part of g on which both slabs are active, that is, on which Q is such a branching. So the sum of G_i(Q; g) over the cubes of this tree is at most (p−1)·V_root(g). The cubes of side a_r in the tree sit at 2^{4(K−r)} places in the root. Summing over all root origins and dividing by 2^{4K} gives Σ_r G_r^{(i)}(g) ≤ (p−1) M_K(g) for the part of G_r in direction i. Four directions, each with its own tree, give (43).

**The projection.** M_K(g) ≤ m⁴2^{−4K}‖g‖². For the other direction, with ρ_min ≤ dμ/dHaar ≤ ρ_max at the fixed cutoff: a conditional variance is the least squared distance to the readings measurable outside the set, so V_Q ≥ ρ_min V_Q^{Haar}; under product Haar the residuals commute and the cubes cover all links, so Σ_Q V_Q^{Haar}(g) ≥ Var_Haar(g); and Var(g) ≤ ρ_max Var_Haar(g). So √M_K is a norm on the mean-zero readings equivalent to the L² norm, ℒ_p is closed, and the projection exists with M_K(g) ≤ M_K(h_j). The constants depend on the cutoff and are used in no estimate.

**(44)–(45).** For h = g + e and the projection J ≤ R_D of §5.9, d_D(λ; h) = ‖Jh‖² ≤ 2‖Jg‖² + 2‖Je‖² ≤ 2d_D(λ; g) + 2V_D(e). With §5.10,

  W_s(h) r_js ≤ b_s^{−1} Σ_D [d_D(λ_L; g) + d_D(λ_R; g)] + 2W_s(e) =: F_s + 2W_s(e).

§5.9 uses no support property, so it applies to g, and as in §5.10 with (43), Σ_{s∈𝒮_j} F_s ≤ 2C_2[M_K(g) + Σ_r G_r(g)] ≤ 2C_2[1 + 4(p−1)]M_K(g). This is (44). On 𝒫_{j,p}, dividing by W_s(h) ≥ τM_K(g) and using W_s(e) ≤ n_s^{−1/2} W_s(h), r_js ≤ F_s/(τM_K(g)) + 2n_s^{−1/2}. Summing gives (45), because 2Σ_s n_s^{−1/2} ≤ 8·(1/8)/(1−√(3/4)) with four levels per round, n_s > 64 and a ratio at most 3/4 between rounds. If M_K(g) = 0 all F_s vanish.

### 5.12 (46) and (47)

(46) is the sum of the prices of the five lists of §3.1. List 2 is (30) with u = 4: Σ_{s∈ℛ_j, s≥4} W_s r_js ≤ 3p_0 W_4, divided by τW_4 on its levels, and zero if W_4 = 0. Since a_j = Σ_{𝒟_j} r_js + Σ_{s∉𝒟_j} r_js with 0 ≤ Σ_{𝒟_j} r_js ≤ C_paid, a bound C′ on the residual gives a_j ≤ C_paid + C′, and a_j ≤ C gives residual ≤ C. So (47) and (A) are equivalent given (46), with the same sets of radii up to the change of constant.

## 6. Independent tests of the hardest inequality

**Which inequality.** I take the volume estimate (41) as the hardest one. It is the only place where a loss at an original box is paid by boxes of other shapes, and it rests on the chain (34) → (37) → (38), (39) → (35), (36) with the mixed term G. I also tested the two other load-bearing new steps, the transport behind (28) and the order bound (43).

**Second data path.** A's proofs are operator arguments. The tests compute every projection directly from a table of probabilities, in exact rational arithmetic, on small laws that have exactly the structure the proofs use, and compare the two sides. The laws are random and not translation invariant. A cell is one site.

- ring law: positive nearest-neighbour weights on a ring of N binary sites (one empty site separates);
- torus law: positive weights on every 2×2 block of a 4×4 torus (cells at distance one interact, as Wilson cells do);
- any law: random positive weights on all 2^N states (no locality), for the statements that need nesting only.

**Direction and failure condition, fixed before each run:** every inequality must hold exactly in every instance and every identity with equality; one violation is a failure of the claim at that scope. Each test has a control, a deliberately wrong variant that should be violated somewhere. A control that is never violated makes that control uninformative, and I say so. All of this is a guide. None of it is a proof step.

| # | Script and log (in `check-2557/`) | What is compared | Result |
|---|---|---|---|
| 1 | `coupling_exact.py 160`, `coupling_exact.log` | The coupling of A §2.1 built as an integer matrix: marginals, nested support, mass on both end placements. Also the whole-circle reservation of A:67. | 3280 splits with 1 ≤ g ≤ l ≤ 3g and n ≤ 160: 0 violations. The length rule gives 0 < g ≤ l ≤ 3g for all n from 65 to 4000, and the coupling exists for n from 65 to 699: 0 violations. Whole circle: 19701 reservations, 0 violations. Control (hypothesis l ≤ 3g dropped): the construction first fails at l = 88, g = 29, ratio 3.03. Informative. |
| 2 | `spin_exact.py 28` and `28t`, `spin_28.log`, `spin_28t.log` | Nesting identities, (25), the one-child identity, monotone anchor sums and (28), over all origins. Rings of 10 and 12 with four successive splits including the split of the whole circle; the 4×4 torus with four splits and point, layer and mixed anchor lists. | Rings: 36 checks, 0 failures, largest left/right 0.264. Torus: 24 checks, 0 failures, largest 0.115. Control (constant 1/2 in place of 3): violated 3, 0 and 1 times on the three ring runs, never on the torus. So the tests show that the constant cannot be 1/2 in general; the torus control is uninformative. |
| 3 | `spin_exact.py 34`, `spin_34.log` | (34) on rings (12; n=8, l=5), (12; 9, 6), (11; 7, 4), all origins. | 105 checks, 0 failures, largest c²/(d_L d_R) 0.056. Control (layers one step further from the guard): violated 2, 1 and 6 times. Informative. |
| 4 | `spin_exact.py 37`, `spin_37.log` | In one dimension: Γ(Q) = G(Q) and commutation ((35)); both lines of (37) for every length, offset and position of the layer; the slab bounds of (38) where the larger cube fits. Rings of 12 (k = 3) and 11 (k = 2). | 262 checks, 0 failures. The ratio d_D(λ)/(first term + mixed term) reaches 1.0000, so line 1 of (37) is attained. Control (mixed term dropped): violated 6 and 1 times. Informative: the term ‖R_D R_O h‖² cannot be left out. |
| 5 | `slice_identity_exact.py`, `slice_identity_exact.log` | The identity of §5.7. | Holds with equality in 105 of 105 instances on nearest-neighbour rings. Control (a law that also couples second neighbours, so one empty site no longer separates): fails in 22 of 22. Informative: (34) needs exactly the separation A uses. |
| 6 | `chain_exact.py`, `chain_exact.log` | The assembled estimate in one dimension: Σ_D d_D(λ) ≤ Σ_r N_r·(Σ_Q A(Q) at depth r) + 2·Σ_Q G(Q) at depth k+1, with N_r the exact expected number of refined nodes under the uniform offset, and N_r ≤ A's count (three planes in one dimension). Rings of 10 and 9, t = 2, k = 2. | 16 checks, 0 failures, largest left/right 0.291. Control (mixed term dropped): never violated at this size. Uninformative control. The test confirms the bookkeeping over origins and offsets, not the need for the mixed term. |
| 7 | `count39_exact.py 140`, `count39_exact.log` | The count behind (39) in four dimensions, exactly: the offset-mean number of refined nodes of each depth, for the real length rule, n from 65 to 140, the four shapes of a round and both layers, against 2^{4(k−r)}·9·2^r/n. | 4960 cases, 0 violations. The largest count is 0.111 of A's bound. Control (five planes in place of nine): never violated. Uninformative, and it shows that the union bound over nine planes has a factor nine to spare here. |
| 8 | `spin_exact.py 43`, `spin_43.log` | The per-root form of (43) in one dimension: the sum of G over the tree is at most (p−1)·V_root, for random members of ℒ_p (sums of terms on at most p sites), ring of 12, K = 3. | p = 1: sum exactly 0 in 36 of 36. p = 2: 0 failures, largest ratio 0.285; control (p−2 in place of p−1) violated 36 times. p = 3: 0 failures, largest ratio 0.290; control never violated, so at p = 3 the test does not show that p−1 is needed. |
| 9 | `gauss_guide.py` with (seed, mass) = (2557, 0.6), (11, 0.05), (12, 0.005), `gauss_guide.log`; `gauss_diag.py`, `gauss_diag.log` | Floating point, two dimensions: Gaussian laws with a random precision matrix of range one and centred quadratic readings, for which P_D h_A = h_{Π^T A Π} and ⟨h_A, h_B⟩ = 2 tr(AΣBΣ). Separation, (34), (35) with C_1 = 16, both lines of (37) with k = 3, the face and slab bounds of (38), (43) with p = 2. Preset failure condition: a violation beyond relative tolerance 10⁻⁸. | First two runs: 1035 and 1016 checks, 0 failures. Third run: 1016 checks, **5 instances met the preset failure condition**, all in the upper bound of (35). See below. Largest ratios: (34) 0.42, (37) 0.84, (38) 0.12, (43) 0.051. The controls for separation and (35) were violated in every run, the one for (43) in the first two, the one for (34) in the last two. The control for (37) (mixed term dropped) was never violated here, so for the need of the mixed term only test 4 is informative. (38) has no control. |

**The five hits in test 9.** I report them as what they are: the preset criterion was met. `gauss_diag.py` replays the same random stream. In all five, the right side 16·ΣG is exactly 0.0, and Γ computed as the difference Σ_C V_C − V_UQ is between 1.0·10⁻¹² and 1.7·10⁻¹¹ while the two terms are between 3·10² and 1.2·10⁴, a relative difference of at most 5·10⁻¹⁵. The same Γ computed as a sum of nonnegative pieces is exactly 0.0. The covariance has condition number 4·10³ in that run. So the hits are rounding of a difference against a right side that is zero, where a relative tolerance gives no allowance. I did not change the criterion after the fact and I count the run as uninformative for (35) at those five instances. The exact tests 4 and the hand proof §5.8 carry (35).

**What the tests do not cover.** They are in one and two dimensions and at sizes far below n > 64; only the counting of test 7 is in four dimensions with the real length rule. The assembled four-dimensional inequality (41) was not computed anywhere. The check of (41) is the hand derivation of §5.7–5.10. The tests support its operator steps one by one, on laws with the structure used.

## 7. The price through (1) and (2)

### 7.1 In (1)

For every radius, a_j = paid_j + residual_j with 0 ≤ paid_j ≤ C_paid and residual_j = Σ_{s∉𝒟_j} r_js. The terms of C_paid, with PLAN's default constants d = 131⁴ = 294,499,921 and b/ℓ just above 3·67·(d+2) = 59,194,484,523 (PLAN:75–77, C0:169; arithmetic by the Lean kernel, §11):

| Term | Value | Depends on |
|---|---|---|
| K_9/δ (old, PLAN (9)) | 1879/δ; 3758 at δ = 1/2 | δ |
| 3p_0/τ | 48/τ | τ |
| 6p_0, the W band | 96 | — |
| 12L, the Z band | at least 22,730,682,057,216 | b/ℓ only |
| C_2/τ + 2C_2[1+4(p−1)]/τ = (8p−5)C_2/τ | 16,724,787,200/τ at p = 2 | τ, p |
| 8/(1−√(3/4)) | 59.7 | — |

At δ = τ = 1/2 and p = 2 this is C_paid ≈ 2.2764·10¹³. Without the Z band it is 3.3·10¹⁰.

- The price is uniform in everything that tends to a limit. That is all (A) asks of a constant.
- Since r_js ≤ 1 (PLAN:268), the bound says something on a given torus and radius only if 𝒟_j has more than C_paid levels. A torus with m cells per side has at most 4(1 + log(m/64)/log(4/3)) levels. With the default constants this exceeds 12L only for ln(m/64) above 1.6·10¹². So (46) is a statement about the limit. PLAN:79 allows sharper constants; L is governed by the default colouring degree.

### 7.2 Through (2)

Take a radius with residual_j ≤ C′ and p_j ≤ 1−η. Multiplying (8) over all levels and using −log(1−r) ≤ r/η (PLAN:293), the scores enter only through exp(2a_j/η) and a_j ≤ C_paid + C′. So

  q_{j+1} ≤ D_*·(q_j − q_{j+1}),  D_* = D_0·exp(2(C_paid + C′)/η),  D_0 = Γd²,

as A:316 says (HOLD, row 23 of §4). Then κ = log(1 + 1/D_*), γ = κθ′/(16b) (PLAN:384) and m_phys ≥ γ/2 (PLAN:420), on PLAN's premises. With the default constants log₁₀ D_0 ≈ 68.8 (C0:169) and log₁₀ D_* ≥ 68.8 + 1.98·10¹³/η. This is finite and independent of every cutoff, so it is not "a physical constant tending to zero in a later limit" (PLAN:211). It is an existence statement.

Three things are missing before (2) says anything:

- θ′: no radius is certified to have a bounded residual, so the set on which (2) would hold is not known to be non-empty.
- The margin η is needed at every level, paid or not. A paid level may have r_js close to one. (46) enters (2) only through the sum.
- C′ and its set of radii, that is (47).

So at present the price reaches (2) only as a formula. A:316 ends with the same statement.

## 8. Classification

Text Ac asks to distinguish six things. Contract terms are from `cmtev-contract-r8.md`:48–54.

| Category | Does the return fall in it? | Reason |
|---|---|---|
| A proof of A | No | (47) is open (A:12, A:305–314). |
| A usable partial Wilson estimate removing an unbounded contribution | The estimate: yes. It is correct, uniform, on the Wilson law, on the unchanged mark and witness, and it fits (1) and (2) as they stand. "Removing an unbounded contribution": **not certified** | §3.6 and §9.3. No count of the paid levels on the matched family. |
| A genuinely strictly weaker replacement | No, and none is claimed (A:412) | Old-to-new holds: (A) ⇒ (47). The reverse also holds given (46): (47) ⇒ (A). Contract r8:50 needs evidence that the converse fails on the class. It does not fail. |
| An equivalent formulation | Yes: (47), given (46) | It earns nothing under rule 13(d) and PLAN:211. A:314 says so itself. |
| An adverse test | None against Wilson, against (A) or against the route | A:343 is the limit of one inference in a comparison class. It HOLDs at that scope (§9.4). A:322–339 is a favourable example outside Wilson, for which PLAN:211 gives no physical credit, and A claims none. |
| An ordinary open return | Yes, this is the return as a whole | (A) open, with proved estimates. |

In the contract's words: (46) is **credited at scope** (r8:53), state CHECKED, scope as in §3.1, open item (47). "Credit at scope is not by itself progress under rule 13 (d). By itself it advances no endpoint: only a proof of the endpoint inequality does" (r8:53). The replacement of the open input (A) by (47) is a reduction whose new input is neither proved nor strictly weaker, so it is not recorded as progress.

## 9. PLAN §3 applied literally

### 9.1 §3(1) Admission

This file is the one other-model check of A at maximum effort. Arguments of my own that would add a result are in §12 and are not used above.

### 9.2 §3(2) Progress

- "A new paid input has to be proved and checked with a consumer." (46) is now proved and checked. Its consumer is the implication of A:316. That implication replaces (A) by (47), which is equivalent to it. No input is paid.
- "A replacement earns progress only if proved or checked strictly weaker". Not the case (§8).
- "No physical credit for the existence of (2), a favorable example, a bound on finitely many summands of A". Whether (46) is more than a bound on finitely many summands on the matched family is exactly what is not established (§9.3).
- "No endpoint is changed here." None is.

### 9.3 §3(3) Release

The rule (PLAN:212), clause by clause.

| Clause | Finding |
|---|---|
| "If A already proves the joint claim, skip B" | No. |
| "send B only for checked A" | (A) is OPEN. |
| "a common family" | HOLD. A keeps the law, the vector (14), the cells, the hierarchy, the colouring and the lengths (A:16, A:316 "no change of mark or witness"). δ, τ and p are fixed once and are not part of the experiment (A:285). |
| "a certified set of lower density θ>0" | HOLD in this form: all radii N ≤ j < 2N on the tails, θ = 1. What is certified on it is (46), and nothing about the full sum (A:303). |
| "a specified subset of levels on each of those radii" | HOLD as a rule: 𝒟_j is given by an explicit deterministic rule (A:285–290). Its members are not known: they are decided by conditional variances at the actual cutoff (§3.5). |
| "whose total was previously unbounded in the estimate" | **NOT CERTIFIED.** See below. |
| "and is now uniformly bounded" | HOLD: (46). |
| "The sole residual for A must be the sum on the complementary levels on that same set." | HOLD: (47), and A adds no other premise (A:314). |
| "B must bound the maximum on the certified set, retaining positive lower density, with the residual sum bound needed there still explicit. Do not multiply two marginal fractions." | These are B's duties and they can be stated (A:316). Note what they become here: the certified set is all radii, while the radii that count for (A) are the unknown ones with a bounded residual. B would have to retain density inside that unknown set. (46) gives B nothing on the maximum. So B's task on this return is the task it would have on (A) as a bare hypothesis. |
| "Require Ac to certify that the surviving statement can use B as written." | I certify less than this. Text B needs no edit: its sentence for a partial dispatch (PLAN:184) can be filled with "certified candidate set = all N ≤ j < 2N" and "the one named residual = (47)". I do not certify the precise partial success, because of the one clause above. |
| "If an author uses the local alternative §5.8 ..." | Not used (A:314). |
| "On a plain open A or incompatible choices stop the allocation after Ac. Do not spend B as consolation." | Applies. |

**Why the one clause is not certified.** The total of a set 𝒯 of levels is Σ_{s∈𝒯} r_js. The estimate that was on file before A contains r_js ≤ 1 for every level (PLAN:268 has c ≤ v and r = c_+/v; C0:39: "Always c ≤ v, so r ≤ 1"). So it already bounded every such total by the number of levels of 𝒯, and a total was unbounded in it exactly when that number is unbounded along the family. PLAN uses the word in this sense: "the number of levels larger than the whole experiment is already unbounded" (PLAN:304), "an unbounded list of levels" (PLAN:425). Text A asks for "a specified contribution that could otherwise grow without limit" and adds "No fixed number of summands ... earns that result" (PLAN:168). For the two lists of the ledger this is known: the remote list grows with the period at fixed j and the local list grows with j (A:24). For 𝒟_j it is not known:

- A has no lower bound on the number of levels in 𝒟_j on the matched family. It says so at A:12 ("I have no lower bound on how many levels the matched trajectory places in the paid sets"), A:138 ("Nothing here certifies how many the actual Wilson law puts in it"), A:303 ("I have no lower bound on the cardinality of the newly paid subset on the matched trajectory") and A:412 (no "matched-law count for the newly covered levels").
- I cannot supply one, and none can come out of A's proof. Every list of 𝒟_j is a floor on a conditional variance relative to a reference, or one dyadic band. The proof uses only the inputs of §3.8, which hold equally on laws where (A) is false. On the intensity-1/P law the remote variances fall geometrically and "Neither the top reference nor one fixed-ratio W band follows them down" (A:343, HOLD). On the two-intensity law the same tests capture unboundedly many levels (A:322–339, HOLD). Which behaviour the Wilson family shows is decided by nothing in A, in PLAN or in check 0.
- On a single torus the comparison is numerical: (46) is below the count only if 𝒟_j has more than C_paid ≥ 2.27·10¹³ levels (§7.1).

So what I can certify is: a uniform bound for a rule-defined set of levels for which no uniform bound had been written. What I cannot certify is: a set of levels whose total was unbounded.

**The one point of reading, for the lead.** If "previously unbounded in the estimate" is read as "no uniform bound had been written for this set", every clause above holds, and B could then run unchanged in its conditional form, with the certified set and the residual named in the table.

Two things in the primary texts speak for that reading, and the lead should see them.

- PLAN speaks of its own (9) in this way. (9) carries a floor, it "pays even a scattered subset" (PLAN:312), and nothing certifies how many levels pass the floor. Yet §5.4 is headed "A part of the growing sum can be bounded now" (PLAN:302), and text A calls it "the already paid part (9)" (PLAN:166). PLAN:335 then asks: "A must remove an additional unpaid contribution." Lists 2 to 4 of A are payments of the same kind as (9). They are new, and they lie on levels that were unpaid.
- The words "in the estimate" (PLAN:212) and "could otherwise grow without limit" (PLAN:168) can be taken as statements about what the estimate on file controlled. No bound on the number of levels of 𝒟_j was on file, and none is now.

I do not adopt that reading, for four reasons from the same texts.

1. With r_js ≤ 1 on file, the number of levels is a bound that was there before. A set of levels that is not shown to be an unbounded list is not shown to have had an unbounded total. The clause says "unbounded", and I can affirm only "not known to be bounded".
2. PLAN:211 refuses credit to "a bound on finitely many summands of A". On a law where 𝒟_j holds boundedly many levels, (46) is such a bound, and it is below the count only if that number exceeds C_paid. The matched family is not shown to differ.
3. PLAN:335 says of the payment (9), and of the test (11) that shows when its floor holds, that neither "authorizes dispatching B without A". It names what is missing: "I have no Wilson bound on the frequency of those radii, or on the growing sum at the levels below the support scale". Text Ac repeats that the bound of §5.4 "cannot earn B on its own" (PLAN:172). A's new payments move the floor, to W_4, to ℰ_j, to M_K(g) or to a band at any height, and they reach below the support scale, which (9) did not. This is a real extension. But neither missing item is supplied. There is still no Wilson bound on how often a floor holds, now counted in levels instead of radii, and none on the growing sum below the support scale.
4. The rule calls the partial success "precise", makes Ac certify it, and ends "Do not spend B as consolation". Text Ac asks me to establish "the growing number of levels" (PLAN:172). In doubt the clause is not met.

This is a reading of the lead's own rule, and the lead owns it. Nothing else in this check stands against text B.

**Verdict on release: B is not released by this check.**

### 9.4 §3(4) Failure kinds and repair

- K1 (refutes the assertion in its own class): none. A comparison theory "can break an inference using only its common hypotheses. It cannot refute a Wilson-only assertion merely by sharing a symmetry" (PLAN:214), and A does not use the comparison laws against a Wilson assertion: "These are tests of the inference only. They do not test the Wilson assertion" (A:18; also A:322).
- K2 (breaks a proof): none. No proof in A failed.
- K3 (excludes a method in its proved scope): one statement of this kind, A:343. Pinned: *an argument for (A) that uses only (F1)–(F3) of §5.1, the location of the support of h_j, and the vanishing or summability of the mixed terms G_k, would also prove (A) for the Poisson column law of intensity 1/P, where (A) is false.* Source: A at the hash above, line 343; PLAN:464, 504–510; C0:55–56. Authority: PLAN §§5.9–5.10 as CHECKED by Claude Opus 5.6, and this check for the two facts that the law has the conditional independence (PLAN:464) and that its swept reading is a linear combination of single spins, so that all G_k vanish (PLAN:504). Verdict HOLD. It excludes more bookkeeping of the kind of §§2–5 as a way to (47). It excludes no Wilson estimate.
- K4 (spends a budget): this is the one submission of line A in the packet, with its one continuation used (brief line 15; A:140, A:412). "One unproductive submission ends ordinary work on that line in this packet."
- Repair R needs "the first checked K2 or K3 ... with exactly one identified repairable step, a proved surviving estimate and an unambiguous corrected obligation restoring the consumer", and "No repair for mere openness". There is a proved surviving estimate, (46). There is no repairable step: the K3 statement names a method that cannot work, not a step that can be corrected, and the only obligation that restores the consumer is (47), which is (A). A designates nothing for repair (A:412). **No eligible repair.** I do not find this ambiguous.

### 9.5 §3(5) Adverse uses

This check records no adverse test against Wilson work. If the lead uses the K3 statement of §9.4 to steer, its exact text, source, authority, scope and verdict are pinned there.

### 9.6 §3(6) Decide again

Applies: a blocker with no eligible repair, and exhaustion of line A in this packet. "At exhaustion report what came off the input list and what did not."

- Came off: nothing.
- Still on it: (A), now also in the equivalent form (47); (B); (T) for the local alternative; premise L and the construction and detector premises, untouched.
- Added to the record at its scope: (46) with (30), (32), (33), (41), (43)–(45), CHECKED; the K3 statement of §9.4; the controls of A §7 outside Wilson.
- No endpoint change (FINISH.md:73 stays as it is).

## 10. Explicit answers

- **Surviving estimate.** (46) as stated in §3.1, with its parts: restart at any remote level at price 3p_0W_u (30); restart at any level at price 6LZ_u (32); one dyadic band per list (33); the volume estimate Σ_{𝒮_j} W_s r_js ≤ C_2ℰ_j (41); Σ_r G_r(g) ≤ 4(p−1)M_K(g) on ℒ_p (43); the decomposition bound (44)–(45).
- **Its precise witness.** The family frozen by PLAN §1.1 and check 0, unchanged by A: the one matched periodic SU(2) Wilson family in the order *, the single vector (14) with its fixed weights, the cell grid with free ℓ, the hierarchy l(n), the fixed colouring with degree d and spacing b, h_j = Qf_j, and all radii N ≤ j < 2N on the tails with room m > 4·2^K. Constants: p_0 = 16, L = 8(⌈4b/ℓ⌉+3), C_1 = 256, D_1 = 20, C_2 = 1,520,435,200, K_9 = 1879, and δ, τ, p fixed once. The certified candidate set for (46) is all radii of the window; for the full sum it is empty.
- **First missing line.** (47): for one common choice, C′ < ∞ and θ > 0 with Σ_{s∉𝒟_j} r_js ≤ C′ on a set of radii of lower density θ. In A's chain it is the division: the weighted bounds (30), (32) and (41) hold on all levels, and they give unweighted scores only where W_s or Z_s is at least a fixed fraction of a reference. What is missing is a Wilson bound on the scores of the levels where the conditional variance has fallen below every reference: the remote levels with W_s < min(δH, τW_4) outside the chosen band, and the local levels with W_s < τℰ_j outside 𝒫_{j,p} and outside the chosen band. For the release question the missing line is weaker and also absent: any lower bound, on the matched family, for the number of levels in 𝒟_j or for their summed scores.
- **Can B run unchanged?** As a text, yes; no edit is needed. It is **not released**: §3(3) is not certified in full (§9.3). If the lead rules the one clause satisfied, B's conditional form applies with certified set = all N ≤ j < 2N and named residual = (47), and B has to retain positive lower density inside the set of radii where the residual is bounded.
- **The exact single eligible repair.** None (§9.4).
- **Bc, R, Rc.** Not earned.
- **Endpoint, gap.** No endpoint change. No mass gap proved.

## 11. Computation receipts

Environment. Lean 4.36.0 with the command of the brief (`ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 <file>`), one thread, 4000 MB. Before each Lean job `memory_pressure` showed 67 percent free and `pgrep -x lean` showed no other lean process. Exact scripts: Python 3.9.6, standard library only, `nice`, one thread. Guide: Python 3.12.8 with numpy 2.4.1, `nice`, with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1`. All files are in `./check-2557/`. Nothing was written outside this folder.

**Replay of A's Lean files** (`replayA/`, copies with the hashes of A's manifest; exit 0 for both). Output of `#print axioms`, verbatim:

```
'Offsets.totals' depends on axioms: [propext, Classical.choice, Quot.sound]
'Offsets.parent_increment' depends on axioms: [propext, Quot.sound]
'Offsets.child_increment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Offsets.parent_mono' depends on axioms: [propext, Quot.sound]
'Offsets.prefix_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Offsets.paired_offsets' depends on axioms: [propext, Classical.choice, Quot.sound]
```

```
'BoxTree.tip_count' depends on axioms: [propext, Quot.sound]
'BoxTree.pair_count' depends on axioms: [propext, Quot.sound]
'BoxTree.stopping' depends on axioms: [propext, Classical.choice, Quot.sound]
'BoxTree.hit_slot' depends on axioms: [propext, Classical.choice, Quot.sound]
'BoxTree.hit_inj' depends on axioms: [propext, Quot.sound]
'BoxTree.scales' depends on axioms: [propext, Classical.choice, Quot.sound]
'BoxTree.slabs' depends on axioms: [propext, Classical.choice, Quot.sound]
'BoxTree.stride' depends on axioms: [propext, Quot.sound]
'BoxTree.geom_factor' does not depend on any axioms
```

These fifteen lines equal A's `lean-05.log` and `lean-07.log` and the first two blocks at A:359–376. The 35 axiom lines quoted in A (A:359–408) equal the lines of A's logs 05, 07, 03, 04 and 06 in that order (`diff` empty; `axioms_from_report.txt`, `axioms_from_logs.txt`). Neither source contains `sorry`, `native_decide`, `admit` or an `axiom` declaration. What the kernel checked there, read from the sources: over the integers, the totals, increments, monotonicity, (26) and the nesting of rank-matched offsets of §2.1; the count tips = forks + 1 on unary/binary trees; 2(t−1) ≤ t(t−1); the one-dimensional stopping alternative; the injection of plane-hitting offsets; the size relations of T, D and b_s; slab containment; 2^{4(k−r)}·2^{4r} = 2^{4k}; and 2·4 = 8, 8+1 = 9, 9·4 = 36, 36·2 = 72. It checked nothing about projections, the Wilson law, the coupling as a measure, or any limit. A:351 says the same.

**My file** `Check2557.lean` (twelve theorems, plain `decide` and `omega`, exit 0). It contains arithmetic only: d = 131⁴ = 294499921; 3·67·(d+2) = 59194484523; 8(4·59194484523 + 1 + 3) = 1894223504768 and 12 times that = 22730682057216; 120 ≤ 256; D_1 = 20 and C_2 = 1520435200; 8·(16·8⁴) = 8·16⁴; 2·3³ < 4³ and the same with lengths; 3·2⁴ = 48, 6·2⁴ = 96; u < 4n, n < 2R, 8R ≤ v ⇒ u < v; l ≤ n ⇒ 2l ≤ 3n; and the three per-origin cases behind (28) over the integers. Output of `#print axioms`, verbatim (`lean-2.log`):

```
'Check2557.degree_value' does not depend on any axioms
'Check2557.spacing_value' does not depend on any axioms
'Check2557.layer_count' does not depend on any axioms
'Check2557.pairs_le_C1' does not depend on any axioms
'Check2557.C2_value' does not depend on any axioms
'Check2557.mixed_factor' does not depend on any axioms
'Check2557.rounds_per_k' does not depend on any axioms
'Check2557.fourth_round_leaves' depends on axioms: [propext, Quot.sound]
'Check2557.corner_prices' does not depend on any axioms
'Check2557.top_fits' depends on axioms: [propext, Quot.sound]
'Check2557.circle_column' depends on axioms: [propext, Quot.sound]
'Check2557.score_cases' depends on axioms: [propext, Quot.sound]
```

The file was built twice. The first build (`lean-1-first.log`) gave the same twelve lines and exit 0; I then reworded one comment and built again. The two logs are byte-identical.

**Scripts.** Results are in §6. Logs have the script's name with `.log`; `spin_exact.py` writes `spin_28.log`, `spin_28t.log`, `spin_34.log`, `spin_37.log`, `spin_43.log`.

**Failures of my own on the way.** The first draft of `spin_exact.py` computed a signed position wrongly at half the ring; I rewrote it before any run that is reported. The guide was first started twice with an interpreter path that does not exist on this machine. The shell did not split a variable holding the three parameter sets, and I reran them with explicit arguments. Five instances of the guide met its preset failure condition (§6). Tests 3 and 4 were first run to the terminal only; I ran them again into log files with the same seed and the same output.

**Read-back of this file.** After writing I compared the quotations and line numbers of this file with the primary files by script (`cite_check.py`, `cite_scan.py`, `cite_context.py`, with logs of the same names). `cite_scan.py` finds every quoted passage of at least 14 characters in this file and looks it up in A, PLAN, check 0, the contract, FINISH.md and the brief. The pass found three slips of mine, all corrected: one wrong line number (PLAN:427 for PLAN:425), one quotation of r8:53 cut before its colon, and one paraphrase of PLAN:214 that dropped a qualifier and is now a quotation. In the final state the scan reports 60 passages. 28 stand on a line of this file that cites the line where they occur. 21 are clauses of PLAN:211–215 quoted where the citation is in a heading or in a cross-reference, and one is a column title of my own. The remaining 10 are five phrases of my own in quotation marks, one phrase of text Ac that I capitalise, one clause of PLAN:212 whose TeX I render in plain symbols, and three pieces of text that the scan picked up between two short quotations; I read these by eye. The unquoted citations of lines 1–299 were read against the first 300 characters of each cited line (`cite_context.log`), and those of §§7–12 against the excerpts in `cite_check.log`. Where an excerpt did not show the cited fact I read the line in full: PLAN:65, 166–168, 210–214, 241, 263–278, 302–335, 425 and the sentence of PLAN:420 with the bound; A:12, 16, 18, 78, 110, 129, 138, 149, 303, 314, 316, 410–414. This pass is a comparison of texts. It checks no mathematics.

SHA-256:

```
fd9d094a0b5b1961867318bab6848721c3443db009c4a1e7daba4ab9cc9fef55  Check2557.lean
cd9a4889081f51d1f907cfac11d430002f5605505794b8a3c285e9cd83a98843  lean-2.log
cc9d5b92c1ec10e4875f98e48cf965f430504175dd2aecae5b8a2b584b8eef03  replayA/Offsets.lean
02e91a3467860642bf6746f44c1ccea89130b804c47ec97613cb8d12a0bb0824  replayA/Tree.lean
515cc9cbb57508b8e3f9d999f1c88df07dff93b26989960fb2592adbde7f63cc  replayA/replay-Offsets.log
fb91691176219037060d53bcf8000d072c9479a3a30ce9774ebfc634d0d3d7a4  replayA/replay-Tree.log
a3161e91219f6b95333e3d3b87c87a176057cb793e1770dea67bbca3adcfeb88  coupling_exact.py
ef9d5b53541bd6741f4db964ee0d95fa6dc46641c41f06405be05b6644b59bfe  spin_exact.py
711f0fc2726a8e7b6bbae4362bfbe535aa2a4b3105ae6cc979126ea29936b177  slice_identity_exact.py
d24c936d3eb7fd8f2ee56351a3cac0f9d97392e1dde55f4a1aeab7c7abd474f0  chain_exact.py
dc903f3382343c3c4ea0cf2cf6dacbca588bf20c05188886261d213a8858d336  count39_exact.py
8fa2ddd5a97059d3393e700886d9f3e727622125fd68220c60c216f11f5d4b82  gauss_guide.py
2f4ded8078689efec2564d84942af8d4f1acc9e793db6d46c663e0842b28781c  gauss_diag.py
40f1cff75f0647eb30d1cbbc76fbf525158c203f9b87953f95a7ba2dca282800  cite_check.py
d71ff5806bcc79b0365b6aa9c94cc0066e13b9978c45c67e5bf99da0922a82c3  cite_scan.py
b7a896e5c12c3e7029903277ee6836cfa25d80fb9a6030ffe759303c01cbd6ea  cite_context.py
```

## 12. Own arguments, UNCHECKED

Nobody has checked this section. Nothing in §§1–10 uses it. Both items are short consequences of statements that HOLD above, ARGUED by me.

**U1. The remote estimate in logarithmic form.** Let u ≤ v be levels of ℛ_j with W_{v+1} > 0. Then

  Σ_{s=u}^{v} r_js ≤ 3p_0·log(p_0 W_u / W_{v+1}) = 48·log(16 W_u / W_{v+1}).

Argument. Write T_s for T_s^R. The parents of level v+1 are the children of level v, with all sides at least R, so T_{v+1} ≥ W_{v+1} > 0, and then T_s ≥ T_{v+1} > 0 and W_s ≥ T_s/p_0 > 0 for u ≤ s ≤ v. By (29), r_js ≤ 3(T_s − T_{s+1})/W_s ≤ 3p_0(1 − T_{s+1}/T_s) ≤ 3p_0·log(T_s/T_{s+1}). The sum telescopes to 3p_0·log(T_u/T_{v+1}), and T_u ≤ p_0 W_u. In the same way (31) gives Σ_{s=u}^{v} r_js ≤ 6L·log(2L Z_u / Z_{v+1}) on any range of levels.

Remarks.

1. With u = 0 and v the last remote level, the whole remote sum is at most 48·log(16H/W_exit) on every radius, where W_exit is the weight at the first local level. No floor, band or selection is needed for it.
2. PLAN (8) gives the converse with a margin: if r_js ≤ 1−η on the range, then log(W_u/W_{v+1}) ≤ log Γ + (2/η)·Σ r_js. So, given a margin, the remote sum is bounded exactly when W_exit/H is bounded below.
3. It is what (33) gives when every dyadic band between W_u and W_{v+1} is paid. A declines to sum over the bands (A:106), rightly as a route to (A), because their number is not bounded.
4. If checked, it would let lists 1 and 2 and the W band be replaced by one statement, and the remote half of the residual (47) by one number per radius, log(H/W_exit). It would not change §9.3: W_exit/H has no Wilson lower bound, which is the same missing frequency.
5. The version with Z is not uniform: Z carries a factor of order n_s³ (A:129), so log(Z_u/Z_{v+1}) grows with the range of lengths.

**U2. On the Poisson column law of intensity 1/P, 𝒟_j has a bounded number of levels.** This extends the sentence of A:343 from the remote weights to all lists.

Argument. PLAN:508 (CHECKED by Claude Opus 5.6, C0:56) gives c·t_s/m ≤ W_s(h_j) ≤ C·t_s/m at all levels, with t_s the time side of the parent and c, C independent of j. The time side does not increase and falls by a factor at most 3/4 once per round. So if s′ is r rounds after s, then W_{s′} ≤ (C/c)(3/4)^r W_s.

- List 1 needs t_s/m ≥ δc/C, list 2 needs t_s ≥ (cτ/C)·t_4, and a dyadic band of W needs t_s within a factor 2C/c. Each holds for at most 1 + log(x)/log(4/3) rounds with x = C/(cδ), C/(cτ), 2C/c.
- The swept reading is a linear combination of single spins (PLAN:504). So all G_k vanish, h_j lies in ℒ_1 ⊂ ℒ_p, g = h_j and e = 0, and lists 3a and 3b are both {s in 𝒮_j : W_s ≥ τM_K}. The proof of (22) uses only the time side of a box and the count of covering translates, so it applies to the cubes of side a_K and gives M_K ≥ c′·2^K/m. A local level has t_s < 2R ≤ 2^K/4. So W_s ≥ τM_K leaves t_s a range of ratio at most C/(4c′τ), hence boundedly many rounds.
- Z_s = W_s b_s/n_s, and b_s/n_s falls by a factor at most (3/4)³ per round. So a dyadic band of Z also holds boundedly many rounds.

So on that law the number of levels in 𝒟_j is bounded in terms of δ, τ and the constants of (22), uniformly in j and in the cutoffs, while a_j diverges (PLAN:510). There (46) is a bound on boundedly many summands and the whole divergence sits in the residual. Every line of A §§2–6 applies to that law. This illustrates §9.3. The verdict there does not rest on it: it rests on the absence of a count for the matched family, which A states itself.

## 13. Not verified

- The November construction, premise L, the detector and everything of PLAN that check 0 covers. I used PLAN (9) with K = 1879, the propagation bound and the support of h_j as CHECKED by Claude Opus 5.6, and did not check them again. The base was not replayed.
- Whether (A), (47), (B) or (T) is true for the Wilson family.
- Whether 𝒟_j is an unbounded list on the matched family, and whether its summed scores exceed anything.
- The assembled inequality (41) in four dimensions by computation, and any instance with n > 64 other than the counting of test 7. Their check is the hand derivation of §5.
- A §7 (outside Wilson) by any computation of my own. I re-derived it by hand from PLAN:498–526 as checked by check 0.
- Section 11 of check 0, row 2556, and every earlier check with unchecked arguments: not seen and not used.
- §12, by anyone.

RESULT: Check Ac of run A (row 2555) is complete and no claim of A FAILS. HOLD, re-derived by hand and CHECKED by Claude Fable 5.2 on the finite periodic SU(2) Wilson law, for the single vector (14) and every radius N ≤ j < 2N: the offset transport and the decreasing anchor sums with (28), the restarts (30) and (32), one dyadic band (33), the slice bound (34), the volume estimate (41) with its mixed term, the order bound (43), (44)–(45), and the paid total (46) with a constant independent of mesh, period, coupling, radius, accuracy and number of levels; also the equivalence of (47) and (A) given (46), the controls of A §7 outside Wilson, and A's Lean receipts (replayed; integer and tree lemmas only). Failed: nothing in A; in my own floating-point guide five instances met the preset failure condition and were traced to rounding against a right side that is exactly zero. OPEN: (A), (47), (B), (T) and the mass gap. Classification: an ordinary open return that carries a correct uniform partial Wilson estimate, credited at its scope; no strictly weaker replacement; (47) is an equivalent formulation; the removal of an unbounded contribution is not certified, because there is no lower bound on the number of paid levels on the matched family. PLAN §3: the precise partial success of §3(3) is not certified, so B is not released by this check (text B needs no edit; the one point of reading is put to the lead in §9.3); no eligible repair; decide again under §3(6); nothing came off the input list and no endpoint changed. First unproved step: (47), a bound on the scores of the levels outside 𝒟_j on a positive lower density of radii, which given (46) is (A) itself.
