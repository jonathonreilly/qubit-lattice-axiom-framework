# Check C of run S (FINISH row 2568, input row 2567)

Checker: Claude Opus 5.6, maximum effort, fresh session, not the author (author: gpt-6.3-astra).
Labels: PROVED (complete written proof here), CHECKED (by whom), ARGUED, GUESSED, CITED (file:line).
Paths: LANE = ./.claude/science/physics-loops/ym4d-hard-route-20261030. INPUT = LANE/library/plan-2564-S-astra63.md (S:n is a line of it).
PLAN = LANE/library/next-plan-2564-astra63.md (P:n). C0 = LANE/library/next-plan-2564-astra63-check.md. Scratch and Lean files: ./check-2568/.

Status line: COMPLETE.

Reading order (honest record). I read the brief, INPUT, PLAN, C0 and the row 2566 check before I wrote the derivations below. So section A is an
independent derivation by route (other identities, own constants), not a blind one.

## 0. Verdict in brief

* CHECKED by Claude Opus 5.6: no claim that INPUT labels PROVED fails. First failing step in INPUT: none.
* (S) stays OPEN. INPUT neither proves it nor refutes it, and says so.
* The two-sided bound (23) on the worst work ratio holds for every h, and it omits no load. Its upper end diverges as the mesh goes to zero. Its lower end is one plus a
  positive amount that goes to zero. For m ≥ 5 the cleared ceiling lies between the two ends. So (23) does not decide (S).
* No K1, no K2. No single precise correction exists, so no repair R is eligible. This is the second unsuccessful round on (S).
* Under PLAN §3(5) and §3(6) the row 2564 allocation is used up. The next step is a fresh decision, not another author run.

## A. Own derivation of the key estimates

Notation as in INPUT §2. X_a f(U) = d/ds f(e^{sE_a}U) at s = 0, D = β^{-1/2}X, H = ΣD_i^*D_i entry by entry, Q(w) = ⟨w,Lw⟩, E² = Q(w), β ≥ 1.
Three things differ from the author's route: the operator is explicit with numerical constants, the one-step bound comes from the vector-field identity
(author's (20)) and not from (3), and the moment bound (7) is closed by a differential inequality and not by induction on the order.

**A.1 PROVED. The operator.** On one link [X_i,X_j] = −2ε_{ijl}X_l, and X_i^* = −X_i + (X_iV). Different links commute. Expand
‖δ_h w‖² + ‖dw‖² with dw(X_i,X_j) = X_iw_j − X_jw_i + 2ε_{ijl}w_l. Move derivatives to the test side. Use X_kX_j^* − X_j^*X_k = 2ε_{kjl}X_l + (X_kX_jV). The result is

    β(Lw)_k = βH w_k + 2Σε_{ijk}X_i w_j − 2Σε_{ijk}(X_iV)w_j + Σ_i (X_kX_iV)w_i + 4w_k ,

where the ε terms act on the component's own link and the last sum runs over all links. Constants, for every h:

* First-order term: norm at most (2√2/√β)‖Dw‖.
* Own link, order zero. As a function of one link, V = const − βU·S, where S is a sum of six unit quaternions. With E_iE_k = −δ_{ik} + ε_{ikl}E_l the two
  zero-order terms combine to β[(U·S)δ_{ki} − ε_{ikl}g_l], g_l = −(E_lU)·S. Its norm is β|S| ≤ 6β.
* Other links of the same row: four spatial plaquettes with three other links each, each block of norm at most β. Rows and columns sum to at most 12β.
* Neighbour rows: the block is −A or its transpose, A_ab = (E_aY)·(E_bU), of norm at most one, because A^tA + cc^t = 1.

So the zero-order part N_pp of the same-row block has norm at most 18 + 4/β ≤ 22. No constant sees h, the volume or the number of rows.

**A.2 PROVED. The vector-field bound (author's (20)) with constants.** Let u sit on the row of U, let Y be the neighbour link, a_0 = Y·U, X_a = X_{Y,a}. Then
Σ(X_aa_0)² = 1 − a_0² and ΣX_a²a_0 = −3a_0. Integrate Σ_aX_a(a_0(X_aa_0)|u|²) against the weight. This gives

    ∫(1−4a_0²)|u|² = Σ_a∫ a_0(X_aa_0) [ (X_aV)|u|² − 2u·X_au ].

Put S² = Σ_a‖(X_aV)u‖². From ∫X_a((X_aV)|u|²) and |X_a²V| ≤ 6β: S² ≤ 18β‖u‖² + 2S‖X_Yu‖, so S ≤ 2‖X_Yu‖ + 3√2√β‖u‖. Hence

    ‖u‖² ≤ 4‖a_0u‖² + √β ‖a_0u‖ ( 4‖D_Yu‖ + 3√2‖u‖ ).                                          (A2)

Also |a_0u| ≤ |Au|, since |Au|² = |u|² − (c·u)² ≥ (1−|c|²)|u|² and |c|² = 1 − a_0². The sum over positions uses Cauchy–Schwarz only. Nothing is divided by a_0.

**A.3 PROVED. One step, with an explicit constant.** Let w be supported in the union, z = 1_{[0,1]}(L)w on the full circle, n_j = ‖z_j‖. By the spectral
theorem ‖w−z‖, ‖Lz‖ and ‖𝒟z‖ are at most E. Let s, p, t be consecutive rows, v = z_p, u = z_t, b = E + n_s + n_p + ‖Hv‖. Then

    ‖A u‖ ≤ 24 b   and   n_t ≤ 208 √β b .                                                       (A3)

Proof. ‖Dv‖² = ⟨v,Hv⟩ gives ‖Dv‖ ≤ (n_p + ‖Hv‖)/2. The row p equation reads Au = L_ppz_p − A_{sp}^tz_s − (Lz)_p. By A.1 its norm is at most
E + n_s + (1+√2)‖Hv‖ + (22+√2)n_p ≤ 24b. The entries X_{Y,a}u_b − X_{U,b}v_a are components of dz on two different links, so ‖D_Yu‖ ≤ E + ‖Dv‖ ≤ b.
Insert both in (A2) with x = n_t: x² ≤ 24·(4+3√2)√β b x + 96√β b². Solve the quadratic: x ≤ 197.83√β b + 9.80β^{1/4}b ≤ 208√β b. ∎
This is INPUT (6). The step from (Au) to u costs one factor √β. The mixed curl is necessary: without it ‖D_Yu‖ has no bound.

**A.4 PROVED. The moment bound (7) by a second route.** Both routes use the same two local facts. I re-derived them, and the script of B tests the commutator exactly.

* (L1) A matrix with entries that are bounded polynomials of boundedly many links, with boundedly many entries per row and column, satisfies
  ‖D^j(NF)‖ ≤ C Σ_b binom(j,b)(C/√β)^b‖D^{j−b}F‖. Reason: each D inserts a unit generator, and only boundedly many indices give a nonzero result.
* (L2) [H,D_i] = Σ_l( −(D_iD_lV)D_l + (D_lV)[D_l,D_i] ) is such a matrix times D. So ‖[H,D^j]F‖ ≤ Cj Σ_{b<j} binom(j,b)(C/√β)^b‖D^{j−b}F‖.

Let 𝒱 be the range of 1_{[0,1]}(L). It is finite-dimensional at a finite stage, L maps it to itself, and ‖Lz‖ ≤ ‖z‖ there. For z in 𝒱 put a_j = τ^j‖D^jz‖/j!,
Φ² = Σ_{j≤J}a_j², S² = Σ_{j≤J}j²a_j², and let G_J(τ) be the maximum of Φ² over unit z. Start from ‖D^{j+1}z‖² = ⟨D^jz, D^jHz + [H,D^j]z⟩ and
Hz = Lz − MDz − Nz. Multiply by (τ^j/j!)² and sum over j < J. The binomials become a convolution with weights (Cτ/√β)^b/b!, whose sum is ε = e^{Cτ/√β}. So

    S²/τ² ≤ G_J + (C/√β)ΦS/τ + Cε(Φ+S)Φ ,   hence   S ≤ C(τ+τ²)ε G_J^{1/2} .

The right derivative of G_J is at most the maximum of (2/τ)Σja_j² ≤ (2/τ)SΦ over the maximizing z. So G_J' ≤ C(1+τ)εG_J, with G_J(0) = 1. For every J, j and τ > 0,

    ‖D^jz‖ ≤ j! τ^{−j} exp( C(τ+τ²)e^{Cτ/√β} ) ‖z‖ .                                             (A4)

Take τ = c·min(√k, √β log(2+k/β)) with c small. Then e^{Cτ/√β} ≤ (2+k/β)^{1/2} and the exponent is at most Ck. Also k/τ ≤ R/(cB), with INPUT's
R = B(√k + k/(√β log(2+k/β))). So ‖D^jz‖ ≤ R^j e^{Ck}‖z‖ for j ≤ 2k. The contraction ‖D^*·Z‖ ≤ C(‖DZ‖+‖Z‖) and (L2) give
max_{j≤i}R^{−j}‖D^jHF‖ ≤ CR² max_{j≤i+2}R^{−j}‖D^jF‖ for i ≤ 2k−2. Iterate k times: ‖H^kz‖ ≤ (CR²)^k‖z‖, which is (7). ∎
The two routes give the same R. Here the logarithm in R is the best choice of the free radius τ.

**A.5 PROVED. Depth, cuts, and the upper end of (23).** (Same route as the author, every line re-derived.) Let W = ‖w‖, X = W+E, e = E/X, x_i = n_i/X, θ = 1−1/k.
Row selection commutes with H, so Hölder on the spectral measure of z_p gives ‖Hz_p‖ ≤ CR²Xx_p^θ. With (A3): x_t ≤ Q_0 max(e,x_p,x_s)^θ, Q_0 = C√βR².
Both exterior rows at each end have x ≤ e. So x ≤ Q_0^ℓe^{θ^ℓ} at depth ℓ from the nearer end. Since w is supported in the L_0 rows of the union,
1 ≤ (2+√L_0)Q_0^d e^{θ^d}, which bounds X/E. For k = ⌈d log(2+d)⌉ one has 1−θ^ℓ ≤ ℓ/k and θ^d ≥ 1/2, and log Q_0 = O(log d) on the trajectory. So

    ‖w_t‖ ≤ E D^ℓ ,   D = Cd²/√β ,   ℓ ≥ 1 .

Cut w once between each pair of neighbour pins. The splitting identity is exact: Σ_iQ(w^{(i)}) = Q(w) + 2Σ_cuts c_j, c_j = ⟨w_j, A w_{j+1}⟩. The ith cut can sit at depth
p_i = min(s_i−s_0, s_{m+1}−s_{i+1}). A value of p_i occurs at most twice. A geometric sum gives (14). For the better factor use ‖Az_t‖ ≤ 24b before √β is paid. Then
|c_j| ≤ CR²D^{2p_i}E², because log(X/E) = O(d log d) and so (X/E)^{1/k} = O(1). For the Riesz optimizer w of the union,

    R_{I(J)}(f) = Q(w) = Σ_i⟨f,Bw^{(i)}⟩ ≤ (Σ_iR_{I_i}(f))^{1/2} (Σ_iQ(w^{(i)}))^{1/2} .

This gives the upper end of (15) and (23) for every load, also for vector loads. If all R_{I_i}(f) vanish, the union work vanishes. ∎

**A.6 PROVED. The gain is strictly positive, and its size.** Let 1 < i < m, f = b·v at the pin s_i with a unit axis v, y the optimizer on I_i, R_I = ⟨g,y⟩, g = b(b·v).

* Strictness by unique continuation (own argument). If the union gains nothing, y also solves the union problem. Then the force Ay_first vanishes on both omitted endpoint
  rows. (A2) gives y_first = 0. The next row equation has no load, so again Ay = 0 and y = 0. This runs from both sides through the pin row. So y = 0. But R_I ≥ c > 0, by the constant trial field v and PLAN (7). Contradiction.
* Size. Let ρ be the larger end force over Y_0 = ‖y‖. (A2) with interpolation gives x_t ≤ Q_1^{h'}ρ^{η^{h'}}, η = (2k−2)/(2k+1), Q_1 = C√βR³. All rows are reached
  in at most b_0 steps, so ρ ≥ (Cb_0³/β)^{−b_0}. Let F be the end force field on that row. It is orthogonal to g, ⟨y,F⟩_Q = −‖F‖² and Q(F) ≤ CR²Y_0²ρ^{2−1/k}.
  The trial y+λF gives R_{I(J)} ≥ R_I + ‖F‖⁴/Q(F). With c ≤ R_I ≤ 4Y_0 the relative gain is at least cR^{−2}Y_0ρ^{2+1/k} ≥ (C_6b_0³/β)^{−2b_0}. This is (17). ∎

**A.7 What A does not show.** A gives no bound on the ratio that is uniform in the mesh. A bound ‖w_t‖ ≤ D^ℓE with any fixed D > 1 diverges at the cut,
because the cut depth p_* is about ⌊m/2⌋r/a. So propagation from the ends plus one cut per overlap cannot reach (S), at any r. This is a limit of the style, not of (S).

## B. Receipts and replay

* CHECKED by this checker, Lean replay. I copied Strip.lean (SHA-256 36827425…) to check-2568/replay/ and built it with Lean 4.36.0 by the command of the brief. Before the
  job: no lean process, 69 percent free memory. Exit 0. The output is byte-identical to strip-3.log. The file has no sorry, native_decide, axiom or unsafe declaration.
* CHECKED, scope of Strip.lean. I read all 18 statements. Each says what INPUT §8 says it says. They are finite integer algebra. No analytic statement is formalized.
* CHECKED, texts. PLAN contains the S and C bodies that the two briefs use, word for word. The process appendix is the same in both. The three logs stand verbatim in
  INPUT. The hashes of PLAN, C0 and the row 2566 check equal those in the author's checkpoint. (own/receipts.log)
* CHECKED, decisive exact calculations, rebuilt. own/exact_identities.py works in the field with 2^61−1 elements, with exact Haar moments, as formal series in β to order three. The model has
  three SU(2) links in consecutive rows and frozen random staples. 13 of 13 tests pass: the frame operator of A.1 as a full bilinear form, (2), (3), (4), the identity behind (20), the score
  identity, the adjoint square under (6), the commutator (8), and a control in which a flipped sign is detected. own/power_of_tests.log shows that every left side tested is nonzero in some
  order, so no test compared zero with zero. A random test over a finite field supports a polynomial identity. The proofs are the hand derivations in A.
* CHECKED, constant 18 of A.1. own/zero_order.py builds the zero-order block on a 3³ torus of SU(2) links with two temporal neighbours per link. The own-link formula holds, and the norm is 11.0 at the
  vacuum, 10.4 near it, 9.5 for centre-valued links and 8.1 for random links. This is a guide for the hand bound.
* CHECKED, own Lean file. own/Check2568.lean states the same finite algebra with its own quaternion product: all nine entries of A^tA + cc^t, the second turn, the sums for (20), the exact
  chord, the exponents, the constant 208, both ceilings at m = 5, the failure of m = 3, 4 at K = 1, and the cut count. Exit 0. Output in H.

## C. Claim by claim

HOLDS means: I re-derived the statement and found no failing step. "Own route" points to A. S:n is a line of INPUT.

| Item | Verdict | Remark |
|---|---|---|
| §1, adaptive pin load, ratio ≥ 1 (S:17) | HOLDS | Only the window at that pin has work. The union contains it. |
| §1, chain with Haar pairs, ratio → T_m (S:19–21) | HOLDS | Abstract comparator. It rejects one inference only, see F. |
| §2, diagonal block, (1), L_pt = −A, (2) (S:38–52) | HOLDS | Own route A.1, constants 22 and 1. Exact test. |
| (3), (4) (S:54–74) | HOLDS | Exact test, and by hand below. Not needed on my route. |
| (5), (6) (S:83–113) | HOLDS | Own route A.3, constant 208. |
| (7)–(10) (S:117–167) | HOLDS | Checked line by line, and own route A.4. |
| (11)–(13) (S:171–202) | HOLDS | Both ends start with two rows outside the union. n > 2m+4 supplies them. |
| (14), (15) (S:207–232) | HOLDS | Exact splitting identity. The same functional is restricted. |
| (16) and the limsup (S:234–247) | HOLDS | p_* = ⌊m/2⌋T/n + O(1), log D = 2log(1/a) − ½loglog(1/a) + O(1). |
| (17)–(22) (S:252–326) | HOLDS | Own route for strictness, A.6. It needs an interior pin, so m ≥ 3, which (S) has. |
| (23) and its lower logarithm (S:331–354) | HOLDS | Both ends hold for every h. |
| (24), (25) (S:356–376) | HOLDS | Exact squared chord 2sin²Δt. Signed charges are treated correctly. |
| Use of (25) at K−1 = Δ (S:379–380) | HOLDS | Non-strict form. The amount tends to zero. |
| §6.1 (S:384–417), with (26) | HOLDS | The mark sees both responses equally and is blind to their difference. |
| §7, ceilings, slack, complement, quantifiers (S:422–441) | HOLDS | 5·K_loose = T_m − 2. K_sharp solves 1 + 2√(2K) + 3K = T_m. |
| §7–8, stop, scope, process (S:443–460) | HOLDS | ARGUED items are labelled so. The failed first build is reported. |

By hand for (3): u·F = Au·AF + (c·u)(c·F) by (2). Also c·u = −X_{Y,1}(Au)_1 + Σ_bA_{1b}X_{Y,1}u_b by the second turn, and X_{Y,1}u_b = √β(D_{U,b}v_1 + e_{1b}). Integrate by parts.
By hand for (4): ⟨𝒟w,𝒟[G]_p⟩ = ⟨w,L[G]_p⟩ has three row terms, and the row t term is −⟨Au,G⟩.

**The replacement question.** CHECKED by this checker. INPUT claims no replacement for (S). Statement (25) is a necessary condition for a large ratio. PROVED: a ratio above K implies (25).
The converse is false for general positive nearest-neighbour forms. Exact example: two rows, L = [[2,−1],[−1,2]], load (1,1), m = 2, unit cells. The ratio is 2. At K = 3
condition (25) holds, since h = 1 > 8/π². INPUT does not claim the converse (S:376). So (25) is not an equivalent or weaker target, and it earns nothing under PLAN §3(4) as a reduction.

**The literal brief.** CHECKED against BRIEF-2567.txt. The S text asks for a proof or a refutation. It accepts, as a useful incomplete answer, a bound of the total worst ratio with a stated deficit, or a mandatory
contribution of controlled size. INPUT gives both, on the actual conditional law. It contains the preset challenge, a load that follows its own holonomies, the Maxwell and U(1)
remark, and the omitted loads with the direction of each bound. It stops by PLAN §3 and returns one result.

## D. The hardest asserted cases

All items: CHECKED by this checker, against the INPUT lines named in C and against A.

* **Loads that follow the field, also on rare events.** The upper end comes from an inequality for every form w in the union. No step uses a typical configuration, a maximum over
  loads after averaging, or a probability. So a load concentrated on an event of tiny conditional probability is covered. Vector loads are covered too. For the lower end the load b·v reads its own two loops.
* **Coefficients that read all links.** Only components are localized. The projection z leaves the union, and the full error ‖w−z‖ ≤ E is paid back in (12).
* **Both ends of the union.** The sweeps start at both omitted endpoints with two empty rows each. The cut in each overlap takes the nearer end. The deepest cut has p_* near ⌊m/2⌋T/n.
  For the lower end both omitted endpoints of the window lie inside the union exactly when 1 < i < m.
* **The pin row.** The lower-end sweep passes through the pin row but never uses its equation as a homogeneous one. I checked this index by index.
* **Same conditioning.** Numerator, denominator, projection and trial fields use one μ_h. No further conditioning and no change of h occurs.
* **Exceptional h.** Every constant in A is uniform in h. For a central holonomy any unit axis serves. So no exceptional set is used, and none can help or hurt (23).
* **Nested limits.** First a → 0 at fixed P, then P → ∞. The constants do not depend on P. The words "sufficiently fine" may depend on P. INPUT says this (S:202, S:441).
* **Zero denominator.** The union work is then zero, by A.5.

## E. The ratio, in the units of the brief

PROVED by the author, re-derived in A. The table is CHECKED (own/numbers.log). The ceilings are those cleared by check 0.

**Direction.** Union work over the sum of window works, with the same h, the same f and the same law. (S) needs an upper bound.

    𝒦(f) = R_{I(J)}(f) / Σ_{i∈J} R_{I_i}(f) ,    R_I(f) = sup_{w∈V_I} { 2Σ_e∫f_e(Bw)_e dμ_h − Q(w) } ,

* Complete numerator: the supremum over all forms with components on the whole open union, with coefficients that read every spatial link.
* Complete denominator: all m window works, each with its own supremum over the forms on its own two cells.
* PROVED, for every h, J on the ordered tails: 1 + Δ ≤ sup_f 𝒦(f) ≤ K_+(J) =: U, Δ = (C_6b_0³/β)^{−2b_0}, U = 1 + min{4D/(1−D^{−2}), C_7d²/β}·D^{2p_*}.
  For fixed m, r, P: log(U−1) = 4⌊m/2⌋(P/na)log(1/a) − ⌊m/2⌋(P/na)loglog(1/a) + O(1/a), and log Δ = −6(P/na)log(1/a) + 2(P/na)loglog(1/a) + O(1/a).
* **Part guaranteed to be covered.** The window works recover at least the fraction 1/U of the union work, for every load. This fraction tends to zero.
  Required for a pass: strictly more than 1/K_c for one m, where K_c is a cleared ceiling.

| m | T_m | K_c loose | K_c sharp | cost/T_m at K = 1 (loose, sharp) |
|---|---|---|---|---|
| 3 | 3.4142 | 0.2828 | 0.2937 | 2.050, 2.000 |
| 4 | 5.2361 | 0.6472 | 0.6512 | 1.337, 1.304 |
| 5 | 7.4641 | 1.0928 | 1.1456 | 0.938, 0.915 |
| 6 | 10.0978 | 1.6196 | 1.7761 | 0.693, 0.676 |
| 7 | 13.1371 | 2.2274 | 2.5424 | 0.533, 0.520 |
| 8 | 16.5817 | 2.9163 | 3.4442 | 0.422, 0.412 |

* **Margin after every cost.** The unpaid amount on the upper side is U − K_c → +∞. In fractions it is 1/K_c − 1/U → 1/K_c, that is, everything. In slack units the guaranteed
  lower bounds 1 − (2+5U)/T_m and 1 − (1+3U+2√(2U))/T_m go to −∞ in the inner limit.
* On the lower side 1 + Δ − K_c < 0 for every m ≥ 5 on the tail. So the mandatory gain refutes no choice that matters. It excludes only K = 1 in the work line.
* The circle-variant loads are paid by PLAN (21) at 1 + CβPa/r². So the whole unpaid amount sits in the circle-invariant loads, and an adverse load may be purely invariant.

## F. Adverse tests and comparators, with their exact reach

CHECKED by this checker, except the third column of the last row, which is CITED from the row 2566 check (section 13, lines 271–298).

| Test | Kind | What it rejects | What it does not reject |
|---|---|---|---|
| Massless chain, P:164–169 | abstract comparator | any proof of (S) that would also cover this chain | (S) on Wilson |
| Chain with Haar pairs, S:19–21 | abstract comparator, outside the Wilson law | the inference "a fast measuring axis alone makes the cut cheap" | (S), and any proof that uses more of the Wilson law |
| Load b·v on one pin, (17) | actual Wilson law, every h, every r and m ≥ 3 | K = 1 in the work line | any fixed K > 1, so every choice with m ≥ 5 survives |
| Small instanton, check 0 section I | proposal, examined in row 2566 | nothing | (S). Its criterion (C) is unproved. INPUT and this check do not use it. |

* INPUT contains no physical counterexample. This check adds none. No single adverse m or r was found, and one alone would not refute an existence statement.
* No test here rejects work in the sense of FINISH rule 14 (FINISH:71). So the registry needs no new rejection. If the lead later uses the Haar-pair chain against an argument, the entry is:
  test S:19–21, revision INPUT 908384f0…, evidence this check, reach as in the table.

## G. Decision under PLAN §3

CITED rules: P:144–152 and FINISH:70–71. Their application here is ARGUED.

**Earlier debits.** The first debit is PLAN's own attack on (S) (P:369–440, counted at P:472). Run S (row 2567) is the second round. It improved the knowledge of the ratio but did not reach the target.
So by PLAN's count the two-unsuccessful-round ceiling is reached. Rows 2565 and 2566 rejected nothing and are not debits on (S).

**Kind of ending.**

* K1: no. No counterexample to (S) exists in INPUT or here.
* K2: no. I found no faulty step.
* K3: the style "propagate from the ends, then one cut per overlap" cannot reach (S), by A.7. This is a limit of the method. INPUT states it correctly as exhaustion (S:443).
  It would earn a repair only with a surviving estimate and a single precise correction. I cannot name such a correction. Replacing D by any other fixed factor above one changes nothing,
  and (24)–(25) leave an amount that no estimate in INPUT controls.
* K4: if the lead wants a label for the end of this allocation, it is a budget stop with plain openness as its last state.

**What §3 permits now.**

1. §3(1): (1)–(26) of INPUT count as checked at their stated scope and may be used there. Section I of this file may not be used before its own check.
2. §3(4): record a finite estimate on the actual family, uniform in h. Record no progress toward the margin, no reduction and no endpoint change.
3. §3(5): this was the one C for the open answer. No ordinary continuation and no R/C pair. Plain openness does not merit a repair.
4. §3(6): the authorized checks are done and the allocation is exhausted. So decide again. This check releases no job.
5. §3(7): the return on failure is complete. The first unpaid term is named below, and S:384–417 says what a mark can see. No follow-up may only rewrite the same ratio as another operator norm.

**First unproved step.** One physical r and one m ≥ 5 with a bound of the circle-invariant ratio below the ceiling K_c(m), uniform in the mesh and the period on a common set of h with probability tending to one.
Or a violation that survives every r and m on sets of h whose probability does not tend to zero.

**Checked facts that a new decision can use.** (i) The upper end of (23) holds for all vector loads, so it uses no property of the measurement. (ii) The lower end uses b ≠ 0 only to have a nonzero load.
(iii) Any violation must show positive transmission across every edge of one full overlap, by (25). None of the three separates a massive phase from a massless one.

## H. Guides and kernel output

The criteria were written before the runs (guides/CRITERIA.txt). A guide is not a proof step.

* **G1, (24) and (25).** 11253 cases of random and adversarial positive nearest-neighbour forms, 1366 of them with a negative charge. No violation of (24) or (25). The largest quotient
  (ratio−1)/bound is 0.405, so the test has some power. PASS.
* **G2, growth law (7), compact U(1).** Reported: ‖H^k1_{L≤1}‖^{1/k}/(k + k²/(β log²(2+k/β))).
  One angle, exact Fourier coefficients of the only low mode, two working precisions agree to 6·10⁻⁷ or better:

  | β | k=1 | 4 | 16 | 64 | 256 | 400 | same at k=400 without the logarithm |
  |---|---|---|---|---|---|---|---|
  | 1 | 0.883 | 0.399 | 0.428 | 0.527 | 0.614 | 0.634 | 0.019 |
  | 4 | 1.362 | 0.353 | 0.312 | 0.399 | 0.516 | 0.551 | 0.031 |
  | 16 | 1.759 | 0.382 | 0.249 | 0.283 | 0.389 | 0.429 | 0.055 |
  | 64 | 1.931 | 0.448 | 0.242 | 0.220 | 0.274 | 0.306 | 0.101 |

  Two angles, dense solve, k ≤ 8, β ≤ 8: the quotient lies between 0.37 and 2.17, and two cutoffs agree in all printed digits. PASS on the tested range. The one-angle values still rise slowly at
  k = 400. Finite k cannot exclude slow growth. The bound itself rests on the two proofs of (7).
  Along β the k = 1 column stays below 2 for one angle, because H = L − 2cos there.
* **G3** belongs to section I.3 only.

Replay of the author's Strip.lean (check-2568/replay/strip_replay.log), verbatim:

```text
'Strip.ambient_frame' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.second_turn' depends on axioms: [propext]
'Strip.missing_slot' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.derivative_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.absorption' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.sphere_score' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.power_deficit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.cut_depth' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.pin_region' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.cut_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.force_exponents' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.work_gain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.five' does not depend on any axioms
'Strip.partition' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.chord' depends on axioms: [propext, Classical.choice, Quot.sound]
'Strip.half_edges' depends on axioms: [propext, Quot.sound]
'Strip.visibility' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Own file (check-2568/own/check2568_lean.log), verbatim:

```text
'Check2568.units' depends on axioms: [propext]
'Check2568.eps_cyclic' depends on axioms: [propext]
'Check2568.gram' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2568.slot' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2568.heights' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2568.chord_exact' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2568.exponents' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2568.step_constant' does not depend on any axioms
'Check2568.five_loose' does not depend on any axioms
'Check2568.five_sharp' does not depend on any axioms
'Check2568.short_lists' does not depend on any axioms
'Check2568.cuts' depends on axioms: [propext, Quot.sound]
```

The kernel checked finite integer statements only. No differential identity, Hilbert space estimate, integral, spectral step or limit was formalized.

## I. New arguments of my own — UNCHECKED, not used in A–H

Nobody has checked this section. It is not an input for stopping, steering or release.

**I.1 PROVED here, unchecked. (S) compares the bottoms of Q.** Let λ_I(h) = inf Q(w)/‖w‖² over V_I. If the work line of (S) holds on h with constant K for one J and all f, then

    min_{i∈J} λ_{I_i}(h) ≤ (16+o(1)) K λ_{I(J)}(h) .

Proof. Constant trial fields give λ_{I(J)} ≤ C. Take w in the union with ‖w‖ = 1 and Q(w) ≤ (1+ε)λ_{I(J)}, and the load f = Bw. The union work is at least ‖Bw‖⁴/Q(w).
Since |b| ≤ 2, R_{I_i}(f) ≤ 4‖f1_{I_i}‖²/λ_{I_i}. Each row lies in at most two windows, so the denominator is at most 8‖Bw‖²/min λ_{I_i}. By PLAN (9), ‖Bw‖² = 1/2 + o(1), since the Haar average
of bb^t is one half for unit quaternions (own/numbers.log). Combine and let ε → 0. ∎
In the other direction PLAN (19) gives K ≤ 1 + C/A as soon as λ_{I(J)} ≥ A(a/r)². Meaning: two-sided bounds on these two numbers could refute (S) for a given r and m.
Limits: the loss 16 is too large to refute (S) by a diffusive floor λ ~ (number of rows)^{−2}. The statement is another way to write part of the question. It earns no progress under PLAN §3(4) or FINISH rule 13(d),
and I propose no job on it.

**I.2 PROVED here, unchecked. Positivity and neighbour coupling alone never bound K.** Take scalar rows, m = 3, cells of b rows, and Q(w) = Σ_j(w_{j+1} − x_jw_j)² with x_j = 2 left of the middle pin and
x_j = 1/2 right of it. All entries are at most 5. Put w_j = u_jφ_j with u_{j+1} = x_ju_j. The form becomes a resistor chain, and the load at the middle pin gives the ratio (4^{2b}−1)/(4^b−1) = 4^b + 1.
Exact rational arithmetic confirms b = 1,…,6. This is an abstract comparator outside the Wilson law. It has the geometric charge profile of S:443. It shows that a proof of (S) needs an input on the Wilson dynamics
beyond the structure used in (24).

**I.3 ARGUED. The upper end does not see the gauge group, and rare events can set the worst ratio.**

* The proof of the upper end of (23) carries over to compact U(1) for all vector loads: A = cos, c = sin, no Ricci or bracket terms, and 1 − 2a_0² in place of 1 − 4a_0² in A.2.
  So it cannot separate a gapped from a massless phase. (The scalar measurement itself is zero there.)
* Comparator G3: a U(1) rotor chain with rows 0..4, all rows integrated, cells 1, 2, 1, all vector loads. Near a configuration with one inverted bond, the least local cost of a one-form is
  |negative eigenvalue| + (compressed Hessian). This predicts the worst ratio 2.2195 as β → ∞ (guides/g3_predict.log, written first). The smooth vacuum gives 1.5. Computed:

  | β | largest basis per bond | worst ratio | mean cosine on the critical bond |
  |---|---|---|---|
  | 2 | 9 | 3.1754 | −0.42 |
  | 4 | 11 | 2.2857 | −0.49 |
  | 8 | 14 | 2.1904 | −0.88 |
  | 16 | 16 | 2.2028 | −0.95 |

  The values at β = 8 and 16 still rise a little with the basis. They lie 1.3 and 0.8 percent below the prediction. So a test on typical configurations misses the worst load in this model.
* The same count on one SU(2) time line gives a different result. The antipodal bond has three negative directions, so the local floor is 2.97 and the local ratio 1.053. The mechanism is absent there.
  I did not study critical points with several links.

**I.4 ARGUED. The form of (7) is attained.** For one angle the harmonic one-form has Fourier coefficients (−1)^nI_n(β). The largest term gives ‖H^k·‖^{1/k} ≈ 4e^{−2}k²/(β log²(k/β)) for k much larger than β.
So the logarithm in R is needed, and the general structure used for (7) gives no smaller power. This says nothing about a better bound that uses the Wilson law.

## J. Process, failures and limits

* Independence. The one-step bound, the moment bound and the strictness of the gain have a second derivation here. The depth recursion (11)–(13), the cut sum (14)–(16) and the size of the gain (21)–(22) were
  re-derived along the author's route only. A shared blind spot there is possible.
* I did not check again PLAN §5 or check 0. I used (7)–(9), (19), (21) of PLAN and the two ceilings at their stated scope. No audit of the base, no literature search, no external source.
* Constants C, C_5, C_6, C_7 are not evaluated. Only A.1–A.3 have numbers.
* Failed or discarded runs, all kept or described: the first G2 pass (guides/g2-first.log) is discarded for k = 12 in part (b), for the β = 2 row of (b), and for β = 32, k = 96 in part (a). The causes are round-off
  and an inexact sparse eigenbasis. g2b.log and g2c.log replace it. The first G3 start stopped on an assertion, before any result, because of complex phases of nearly equal levels. I changed the basis and ran it again.
* Machine. One Lean process at a time, each after a check that no other ran and that at least 40 percent of memory was free (69 percent both times). The numerical scripts used one BLAS thread per process and
  a lowered priority. A few small scripts first ran without these settings. I ran them again with the settings, and the output was the same.
  At most six processes ran at once. I did not log their memory. The largest dense matrix has about 2600 rows.
* I changed no staged source, record or repository file. I committed, pushed and posted nothing, and I started no other agent.

RESULT: CHECKED by Claude Opus 5.6 — every claim that INPUT labels PROVED holds; first failing step none. PROVED (author, re-derived here): for every h and every load, on the ordered tails, 1 + (C_6b_0³/β)^{−2b_0} ≤ worst union work over summed window work ≤ K_+(J) of (23), with at least the lower amount attained by a circle-invariant load that reads its own holonomies; and (25) is necessary, not sufficient, for a ratio above K. Lean covers finite algebra only. FAILED, as INPUT says, to prove or refute (S): the guaranteed covered fraction 1/K_+ tends to zero, the unpaid amount K_+ − K_c diverges, and the mandatory gain vanishes, so every m ≥ 5 survives. First unproved step: a mesh-independent bound below a cleared ceiling on the circle-invariant ratio at one fixed r and m on a common good set of h, or a violation that survives every r and m. No K1, no K2, no eligible correction, so no R; second unsuccessful round on (S); PLAN §3(5)–(6) now permits only a fresh decision. No gap claim and no endpoint change.
