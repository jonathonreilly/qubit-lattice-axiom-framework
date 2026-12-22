# Check 2c of the row 2545 plan: the return of run K (FINISH row 2550)

Checker: Claude Opus 5.6, maximum effort, fresh session, not the author (author: gpt-6.3-astra).
Status: FINAL.

**Labels.** PROVED: a complete written proof is here or at the cited lines. CHECKED: verified, with the checker named. ARGUED, GUESSED. CITED: file and line. GUIDE: a floating-point run, never a proof step.
**Verdicts.** HOLD, FAIL, OPEN. HOLD on a line of the source means that I derived it again and found no false step. A HOLD on a conditional statement keeps all its conditions.

**Names.** SRC is LANE/library/plan-2545-K-astra63.md. "SRC:65" is its line 65, and (K1)–(K21) are its displays. PLAN is LANE/library/next-plan-2545-astra63.md, and (5) is its display (5). C0 is check 0, LANE/library/next-plan-2545-astra63-check.md. N is `_releases/OpenAI-YM-20261104/lean/YangMills`. My files are in `check-2550/`.

## 0. Answer

**No claim of the return fails. K stays open.** I derived (K1)–(K21) again line by line and found no false step. The negative statements hold at the scope they state.

**What the return buys**, on the actual finite periodic SU(2) Wilson law, is (K17): K is at most
- the slow part P_< of the conditional force variance, that is, the conditional modes with rate below θ = 449/r², where r → ∞ with the cutoff,
- plus (12+o(1))B/ρ,
- plus a term from links in rare exceptional cut configurations.

**What it does not buy** is any useful bound on the slow part or on the exceptional links. By (K19), the slow part and the true cost of the exceptional links in a middle band are together equivalent to K in the tail limit.

| Claim | Verdict | Scope |
|---|---|---|
| (K1), cheap test | HOLD | One-row Gaussian channel with a hidden sign, outside the Wilson class |
| (K2)–(K3), reserve D_i ⪰ (1+β/3)I | HOLD | Every finite periodic SU(2) Wilson law, every cut configuration |
| (K4)–(K8), signed price by spectral deficit | HOLD | Same law, every frozen direction. (K8) at δ = (1+ρT)^(−1/2) is equivalent to K |
| (K9)–(K12), localization | HOLD | r even, r+2 < L−n+1, 4r < N. (K12) also needs r² ≥ 898β |
| (K13)–(K17), box price, exceptions, rarity | HOLD | β ≥ 1. (K17) needs β large enough that r(β) ≥ 2. Rarity is per specified link |
| (K18)–(K19), signed remainder | HOLD | (K18) is a finite estimate. (K19) is an equivalent reformulation of K, as SRC says |
| (K20)–(K21), consumers | HOLD | The finite inequality is unconditional. The tail and mass statements keep N, V and S as hypotheses |
| Controls, SRC:354–384 | HOLD | None is in the Wilson class. None rejects K |
| K, (22), a sufficient price at one duration | OPEN | Neither proved nor refuted |

**For the lead.**
1. Record K as open with a checked partial input. The target does not change, S keeps its original brief, and no repair or kill label is earned (§18).
2. Do not log (K8) or (K19) as a reduction. Each restates K (§15).
3. The paid band shrinks to zero physical width. With the source's constants θ falls below 1 only for β above about 1.7·10¹² (§11). It is an input to the interface, not a gain at a physical scale.

**What the verdict rests on.** The line-by-line derivation in §§2–9. It does not depend on the further evidence, which agrees with it: second proofs by other methods for (K3), (K14) and (K15), a second route to the whole paid band (§12), exact kernel checks of finite parts (§13), and a numerical guide (§14). The guide met one of its preset failure criteria once. The cause was a number near e^(−1594) that was rounded to zero.

**Not verified.** The November construction. The truth of K, V, S and (22) on the Wilson phase. The analysis is not kernel-checked, by the author or by me. No simulation reaches a radius at which (K17) has content on the actual law.

## 1. The packet

- PROVED (hash) · SRC has SHA-256 707e2b72…eadab9. PLAN has c8f36d4e…1f8c5d, the value in ym4d-plan-2545/SHA256SUMS. K-2549/CutPrice.lean has 8748d73d…710292. The assignment text equals ym4d-plan-2545/briefs/C.txt.
- HOLD · Citations at SRC:50–51. N/WilsonLattice:20–57 sums 1 − Re tr U_p/(n+1) once per site and unordered plane. N/PerturbativeMatching:44–53 is `MatchedRun`. N/CutoffTrajectory:35 gives 4 ∣ period, so the circumference is even. N/LatticeFields:53–54 gives β/log(1/a) → 2b₀ uniformly in the period. SRC uses these as hypotheses only.
- HOLD · The cited ranges of PLAN and C0 say what SRC takes from them.
- No verdict · SRC:15–17 says the cheap test was registered before the estimate. The files do not show the order either way.
- The return of run V is not staged. Its one-paragraph summary stands in FINISH row 2547, which I read with the ledger. Nothing from it is used here.
- The November statements are hypotheses. Nothing in that construction was replayed.

## 2. Conditional covariance, signs and components

### 2.1 The law of one arc, SRC:61–67. HOLD

Let U_k(y) be the time links on an arc of length m that starts at x (inverses on the reversed arc). Put g_0 = 1, g_{k+1}(y) = g_k(y)U_k(y), and Y_{k,i} = g_k(y)·(link i of row k)·g_k(y+μ)⁻¹ for i = (y,μ).
- A time plaquette has real part Y_{k,i}·Y_{k+1,i}. A spatial plaquette is conjugated.
- The change from time links and rows to g_1, …, g_m and Y_1, …, Y_{m−1} preserves Haar measure.
- g_1, …, g_{m−1} drop out of the weight. What remains is (K2), with Y_m equal to R moved by the free g_m.
- The change of variables does not involve x.

### 2.2 The force and the sign of the covariance, SRC:67–71. HOLD

The force of plaquettes inside x is a function of x. So the centred score is s_i = β Σ_arcs Π_{x_i}(Y_{1i} − μY_{1i}), and s·v = Σ_arcs F_v for a frozen tangent v. The two arcs are independent given the cuts, hence

  vᵀMv = Σ_arcs Var_μ(F_v).

**Second derivation of the sign, from the marginal alone.** Let N(x) be the integral of the exponential of (K2) over one arc. Then p_j(x | R) ∝ e^{U(x)} N₊(x) N₋(x), with U the plaquette sum inside x. Move every x_i along its geodesic with velocity v_i, so x_i″ = −|v_i|² x_i. Differentiating log N twice gives

  (log N)″ = Var_μ(F_v) − β Σ_i q_i |v_i|², with q_i = x_i·μY_{1i}.

So the covariance enters ∇² log p with a **plus** sign, as in PLAN (10). The correction is diagonal in the links. For i ≠ l, M_il is therefore the mixed Hessian of log N₊ + log N₋, which is PLAN (12). The exact computation in 1+1 dimensions (§14, G2a) uses this form and not the covariance.

### 2.3 Which entries belong to K

| Pair | Where it is charged |
|---|---|
| Same link, all nine colour entries | M_ii, inside D_i ⪰ I + M_ii as 3×3 matrices. Paid |
| Same site, different spatial direction | k_j, so K |
| Different sites, any distance, any colours | k_j, so K |
| Links on different arcs | Zero, given the cuts |
| Different real components (three curls, real and imaginary parts) | No cross terms. Each component has its own v and the same M and D. The results are summed |
| Different rows j | No cross terms. One signed number per j, summed |
| Plaquettes inside x | Deterministic given x. No covariance |

### 2.4 Adaptive directions. HOLD

v depends on (x, R), the mark, the train, ρ and j. Every estimate on an arc is made at fixed (x, R), where v is a constant vector, and no derivative of v appears. The same v stands in r_j = ‖h‖² + c·E vᵀDv (PLAN (14)) and in F_v. In (K18) v is cut by a mask that depends on (x, R) only, so it stays frozen on the arc.

### 2.5 One positive part, SRC:141–157. HOLD

With the bracket of SRC:143, [μF_v²] = (a/(nS₀)) Σ_j E vᵀMv. Subtracting the diagonal gives K = (P_all − D_paid)₊. There is one positive part, taken after the sums over j, components and arcs. By (11) and (14), 0 ≤ D_paid ≤ B/ρ.

This bounds the signed sum. It says nothing about Σ|v_iᵀM_il v_l|, and SRC:157 says so.

## 3. The cheap test (K1), SRC:19–46. HOLD, outside the Wilson class

- *Model.* Given a fair sign z, x_i = z + unit normal. The prediction of z is tanh s. The residual is z − tanh s at every link, so M_il = sech² s for all i, l and D_i = 1 + M_ii.
- *Flux.* w has divergence adjoint f. On |s| ≤ d, 1/p ≤ 2Z e^{−|s|/2} because s²/(2d) ≤ |s|/2. For s ≥ d, p(s+z)/p(s) ≤ e^{−z²/(2d)}. So c·E wᵀDw is bounded.
- *Lower bound on r.* ‖f‖² = ⟨Au, f⟩ + c·E vᵀDw, and Cauchy–Schwarz in the two summands gives SRC:41. Since ‖f‖² → 1, r is bounded below.
- *Price.* r = E[m Σv_i] and E m ≤ π/Z, so c·E vᵀMv ≥ d·r²/π. The v_i are equal, so the joint price is exactly d times the diagonal one.

**Second derivation, with constants (ARGUED, leading order in d).** For large d the mass of p sits near |s| = d, while u′ lives at |s| = O(1). Matching the flux through s = 0 gives r → 8/(8+3π) = 0.4591. The joint price divided by d, and the diagonal price, both tend to (π/8)·(8/(8+3π))² = 0.0828. A direct solution of the equation agrees (§14, G1).

**What it rejects.** Only this inference: "each link passes alone and the diagonal expenditure is bounded, also after integration and with the resolvent direction, so the joint price is bounded." There is no gauge field and d is a free number. It is not a counterexample to K.

## 4. The reserve (K3), SRC:73–89. HOLD

**Line by line.** J rotates Y_{1i} in the plane of x_i and e. It preserves Haar measure, so μ[(Jℓ)²] = −μ[J²ℓ] ≤ 6β, with six incident terms of size β each. Also μ[(e·Y_{1i} − mean)Jℓ] = −μ[e·JY_{1i}] = −q_i. Cauchy–Schwarz gives a variance of at least βq_i²/6 for the arc force along e. By PLAN (11), D_i = I + M_ii + βΣ_{6 plaquettes} E(1−Re P)·I. Keep the two time plaquettes. Each arc then gives β(1−q+q²/6) = β/6 + β(1−q)(5−q)/6 ≥ β/6. This proves D_i ⪰ (1+β/3)I at every cut configuration. With c·E vᵀDv ≤ r_j it gives (a/(nS₀))Σ_j E β|v|² ≤ 3B/ρ. In the bracket that sums over arcs the bound is 6B/ρ.

**Second proof, by the Gibbs variational principle (mine).** This one uses neither the covariance nor an integration by parts.
1. log N(x) = sup_ν {ν(ℓ_x) − H(ν | Haar)}, attained at μ. Move x_i to x_i(t) = cos t·x_i + sin t·e.
2. As a trial law, rotate Y_{1i} by the angle αt in the same plane. The rotation preserves Haar measure, so the entropy does not change.
3. The trial value touches log N at t = 0 from below. So its second derivative at 0 is a lower bound for that of log N.
4. The time term gives −β(1−α)²q. The five other incident terms give at least −5βα². Hence (log N)″ ≥ −β[(1−α)²q + 5α²].
5. For 0 ≤ q ≤ 1 take α = q/(5+q), which gives (log N)″ ≥ −5βq/(5+q). For q < 0 take α = 0.
6. D_i = (1+6β)I + (∇²U)_ii + Σ_arcs (∇² log N)_ii and (∇²U)_ii ≥ −4β. Each arc keeps β(5−4q)/(5+q) ≥ β/6. So D_i ⪰ (1+β/3)I. ∎

**Sharpness (PROVED for one link).** Freeze the five other neighbours at x_i. Then log N = log I(k) with k² = β²(26+10 cos t), and (log N)″ = −(5β/6)·m₁(6β) at t = 0, with m₁ the mean of the one-link law. This tends to −5β/6. So β/6 per arc is the best constant that six incident terms with arbitrary neighbours allow.

## 5. The signed price (K4)–(K8), SRC:91–159. HOLD

- **(K4).** This is the weighted Bochner identity for one-forms. The Ricci tensor of the unit three-sphere is 2g. Dividing by β gives the 2/β term, and the Hessian enters as ∇²(−ℓ/β).
- **(K5).** Completing the square gives "≤", and w = d_β 𝓛_e⁻¹F gives equality. A field with 𝒲(w) = 0 is closed and coclosed. It vanishes because a product of three-spheres has no harmonic one-form. No spectral gap is used.
- **The correction U**, block by block:

| Term | Second derivative of its negative | Correction | Bound |
|---|---|---|---|
| Time edge, both rows free | (\|w\|²+\|w′\|²)Y·Y′ − 2w·w′ | (1−Y·Y′)(\|w\|²+\|w′\|²), leaving \|w−w′\|² | 2 per slot |
| Time edge at x | \|w₁\|² x·Y₁ | the same, leaving \|w₁\|² | 2 |
| Spatial plaquette | Re P·\|Σb\|² + 2 Im P·Σ_{α<γ} b_α×b_γ | its negative part | 4(−Re P)₊ + 3\|Im P\| ≤ 5 |
| Far seam, three free factors | same form, three increments | its negative part | 3(−Re P)₊ + 2\|Im P\| |

  SRC uses 7 for the third bound, which is safe.
- **(K6).** The time edges 0 ≤ k < m−1 become exact squares in the ambient space ℝ⁴. The other terms are nonnegative after the correction.
- **(K7).** |⟨b, w⟩| ≤ √β|v|·‖w₁‖ and ℋ(w) ≥ ‖w₁‖², so the mass is at most β|v|². With 𝒲 = ℋ(1−J), optimizing in the ℋ product gives ∫dσ/(1−q). The value q = 1 is excluded because 𝒲 has no null field.
- **(K8), upper side.** K ≤ P_all, and modes with 1−q ≥ δ cost at most [β|v|²]/δ ≤ 6B/(ρδ).
- **(K8), lower side.** K ≥ P_all − D_paid ≥ R_δ − B/ρ.
- **SRC:159.** At δ = (1+ρT)^(−1/2) both errors in K/T vanish with T. So a small R_δ/T is the K target again. SRC says so and claims no gain.

## 6. The localization (K9)–(K12), SRC:161–239. HOLD

| Constant | Value | Reason |
|---|---|---|
| Σ_z φ_z² | ≥ (r+1)³/4 ≥ r³/4 | The cube of radius r/2 carries values at least 1/2 |
| Σ_z (φ_z(i)−φ_z(l))² | ≤ 16r | Two supports of at most (2r)³ sites, increments at most 1/r |
| Spatial squared differences of τ | ≤ 64/r² | Ratio of the two lines above |
| Temporal squared differences | ≤ (π/2r)² ≤ 4/r² | A chord of the unit circle |
| Partners of a slot | 4·3+2 = 14 | Four spatial plaquettes with three other links, two time edges |
| Localization error | 14·½·64/r² = 448γ | 2ab ≤ a²+b² for each unordered pair |
| With the shift | 449γ | One more γ from Σ_z χ_z² ≤ 1 |

- **Geometry.** Two links of one spatial plaquette have base sites at sup distance at most one. The multipliers are constant from layer r+1 on, and r+1 ≤ m−2, so the seam gives no error.
- **(K10).** Mixed blocks have norm at most one per plaquette. The star term is dropped because 𝒲 ≥ 0. Restricting derivatives to a box only lowers the derivative term.
- **(K9).** With g the part of F_v above θ and w = d_β 𝓛_e⁻¹g: ⟨b, w⟩ = ‖g‖², 𝒲(w) = ‖g‖² and ‖w‖² ≤ ‖g‖²/θ. Cauchy–Schwarz gives the factor 1 + 449γ/θ = 2. The operator form at SRC:211–216 is the same estimate, not a second one.
- **(K11).** The projections of J are orthogonal for 𝒲 as well. ‖w_rest‖² ≤ (β/2ε)𝒲(w_rest) uses the 2/β term of (K6). The low projection composed with δ_β has norm at most √θ. The two spectral decompositions need not commute, and the proof does not say they do.
- **(K12).** At ε = 2βθ the coefficient is ½. Squaring and absorbing gives the factor 4. The condition ε ≤ 1 means r² ≥ 898β.
- **SRC:239.** The substitution γ = (a/l)²(1+o(1)) at a fixed physical length l is right. The size conditions hold once the period is large and the mesh fine, in the stated order.

## 7. The box price, the exceptions and their rarity (K13)–(K17), SRC:241–325. HOLD

**(K13).**
- U_z ≤ 4·7+2·2 = 32. If every plaquette touching the box has |1−P| ≤ 1/(32r²), then Re P > 0, |Im P| ≤ |1−P| and 1−Re P ≤ |1−P|. So U_z ≤ 14/(32r²) ≤ γ/2. Hence 0 ≤ V_z ≤ 32 on the event E_z, and V_z = 0 off it.
- D₁ = 𝒲_z+γ+V_z ≥ 𝒲_z+U_z+γ/2. It contains the full time differences, with zeros on missing slots, and a positive mass.
- The two-step identity holds for operators that do not commute. Its last term is at most r²‖V_z p‖² ≤ 32r²⟨p, V_z p⟩.
- (1+32r²)·min{1, 32rp} ≤ 1056·min{r², r³p}. The minimum is concave, so averaging over the box environment goes the right way (Jensen).
- 2·6 = 12 and 2·1056 = 2112.

**(K14), line by line.** The test field (1−M/|p_k|)₊p_k is the residual of a projection onto a ball. The derivative pairing is nonnegative. Interior time edges are nonnegative because the same monotone map acts in the common ambient space. The layer matrices pair nonnegatively because each layer is multiplied by a nonnegative scalar. The first edge pays the source. So the test field is zero.

**(K14), second proof, by Kato's inequality and a maximum principle (mine).** Let φ_k = |p_k| over all slots of layer k. The equation for p and Kato's inequality give, weakly on the configuration space,

  (−β⁻¹Δ_μ + 2/β + γ/2)φ_k + 2φ_k − φ_{k−1} − φ_{k+1} ≤ M·δ_{k1}, with φ_0 = φ_{r+1} = 0.

The function M(1−k/(r+1)) satisfies the reverse inequality. Testing the difference with its positive part gives φ_k ≤ M(1−k/(r+1)) ≤ M. ∎

**(K15), line by line.** Reflection in two opposite integer planes preserves the law. Given all links in the planes, the two halves are independent mirror copies, so Z(A)² ≤ Z(A₊)Z(A₋) with |A₊|+|A₋| = 2|A|. The maximizer argument is correct, including Z(all) = 0. The parity template closes up because N is even. Every plaquette lies in at most four unit cubes, so the full array has at least V/4 distinct bad plaquettes, each with energy above h²/2. The partition function is at least (c₀⁴β⁻⁶e⁻⁴⁸)^V. This gives C = c₀⁻⁴e⁴⁸, a number independent of the side.

**(K15), second proof, by Hölder's inequality for traces (mine).**
1. Cut the torus into N slabs in one direction. Let T_k be the integral operator of slab k with its events inserted. All kernels are bounded on a compact space. The probability of the pattern is Tr(T_1⋯T_N)/Tr(T_0^N), with T_0 the empty slab.
2. |Tr(T_1⋯T_N)| ≤ Π_k ‖T_k‖, in the Schatten norm of order N. For even N, ‖T‖^N = Tr (T*T)^{N/2}.
3. T* is the operator of the reflected slab, and ‖T_0‖^N = Tr(T_0^N). So a pattern confined to one slab has probability at most the N-th root of the probability of its alternately reflected copies.
4. Start with one event. After each step the pattern lies in one slab of the next direction, so the four directions can be used in turn. One event has probability at most P(full array)^{1/N⁴}. The count of plaquettes and the partition bound finish as before. ∎

**(K16).** A box has at most 3r(2r)³ slots with six plaquettes each, so 144r⁴ incidences. With h = 1/(32r²), h²/8 = 1/(8192r⁴). The events are gauge invariant, so averaging p_z over (x, R) gives their probability under the full law.

**(K17).** r⁴ ≤ β/(262144 log β) makes the exponent at least 32 log β. So E p_z = O(β⁻²⁵) and, by Markov's inequality, P(A_z) = O(β⁻¹⁷). Off A_z, e_z ≤ r³β⁻⁸. The coefficient is 12 + 12672r³β⁻⁸, and the correction depends on β only.

**SRC:325 and 309.** The limits stated there are right: no bound on the weighted probability of the exceptional set, no volume-independent bound on density ratios, no union bound over a row.

## 8. The signed remainder (K18)–(K19), SRC:327–352. HOLD

**(K18).**
- The mask is per arc and per row, and it depends on (x, R) only. A link lies in at most (2r)³ boxes, so it is masked with probability O(r³β⁻¹⁷).
- If p_z > β⁻⁸, every link in the support of τ_z is masked, so τ_z v^g = 0. On the other boxes e_z ≤ r³β⁻⁸. So (K9) and (K13) give (12+o(1))B/ρ for the band of F_{v^g} above θ. (K9) holds for every frozen vector, hence for v^g.
- Above d_T the scalar spectral theorem gives ‖d_β F_v‖²/d_T ≤ β|v|²/d_T, which sums to 6B/(ρd_T).
- F_v minus the two projections in 𝓡 equals the middle projection of F_{v^g} plus the high projection of F_v. These two are orthogonal, and so are the two pieces of 𝓡. The reverse triangle inequality in the integrated space gives the second error.
- P_all ≤ K + B/ρ gives √P_all − √K ≤ √(B/ρ), the first error.

**(K19).** Put x = √(K/T) and y = √(𝓡/T). Then |x−y| ≤ η(T) + o(1), where
- the o(1) belongs to the mesh step and is uniform in the period, the train and t,
- η(T) = √(1/(ρT)) + √((12+6√(1+ρT))/(ρT)) → 0.

So the nested lower limits of x and y agree up to η(T) at fixed T, and agree after T → ∞. The square root is continuous and increasing on [0, ∞], so it commutes with these lower limits. Hence 𝓛(K/T) = 𝓛(𝓡/T). This is an equivalence, not a gain.

**Common witness and order of limits.** r, θ and the sets A_z depend on the mesh and period through β only. d_T depends on T only. So the return changes neither the tuple, nor the preparation, nor any subsequence, and it takes no joint limit. The mesh error disappears first and the T error last.

## 9. The consumers (K20)–(K21), SRC:386–407. HOLD

- **(K20).** Put (K17) into (5): (a + 1/ρ)B + (12+o(1))B/ρ = (a + (13+o(1))/ρ)B, with o(1) = 12672r³β⁻⁸. The loss stays 1 − S_n/S₀ at the fixed far row.
- **(K21).** K ≤ P_all and the second error of (K18) with B ≤ 1 give the bound. The lower limit in t and * of 𝓡/T carries over because the errors are uniform in the inner variables.
- **The one-duration test, SRC:404–406,** is (24) with the same k_*. A finite k_* is enough at full retention (PLAN:453).
- **SRC:407.** If the edge vanishes, V and S give a positive lower limit of B, and (8) then gives one for K/T. That would contradict 𝓛(𝓡/T) = 0. The step is conditional on N, V, S and that estimate. None of them is claimed.

## 10. Controls, attempts to break the inferences, adverse uses

### 10.1 The return's own controls, SRC:354–384. HOLD

- **Free field, SRC:356–366.** The eigenvalues are right. Each term of the sum is at most 2z/m, because sin²u ≤ 2(1−cos u) and λ_k ≥ 2z(1−cos(πk/m)). At most (m/2)√(θ/z) terms lie below θ. The product is √(zθ). K = 0 exactly, since the modes have independent posteriors.
- **Coexistence, SRC:368.** The strip |s| ≤ b has ordinary probability O_b(1/Z). Outside it the diagonal charge is at most sech² b, since c·E|v|² ≤ 1. So the strip carries a fixed fraction.
- **Hidden slow variable, SRC:370–375.** The inequality follows from ‖Πg − g‖² ≤ ‖d_β g‖²/θ for centred g.
- **Second proof of (K3) through one link, SRC:377.** The transverse variance is m₁/k, by one integration by parts. The covariance with the axis vanishes. (e·h)² + (x_i·h)² ≤ 1, k ≤ 6β and Jensen finish it.
- **Replica identity, SRC:379–384.** Correct. The factor ½ cancels the two equal diagonal terms in replica space.

### 10.2 Attempts to break an inference

| Inference tried | Control | Outcome |
|---|---|---|
| Drop different-link terms because each link passes | Hidden common sign (SRC §1) | Fails: the joint price is d times the diagonal one |
| Small ordinary probability means small cost | The same model (SRC:368) | Fails: a rare strip carries a fixed fraction |
| The paid band controls the whole variance | Gaussian arc with an almost critical well (mine, G4) | Fails: the variance is up to 670 M², the part above θ is 0.39 M² |
| A two-peaked conditional law breaks (K5), (K7), (K9) or (K11) | Frustrated circle chain (mine, G3) | They hold. 97 percent of the variance is slow, with first eigenvalue 0.0083 |
| Coherent links force a large price | SU(2) in 1+1 dimensions (mine, not preregistered) | Fails: the links of a row are coherent, yet the signed price is negative and tends to 0 like a |

The last three are GUIDE runs. **None of these models is in the matched Wilson class.** I found no counterexample in that class, and the return claims none.

### 10.3 Adverse uses, each at its pinned scope

| Statement | Verdict | What it may reject | What it may not reject |
|---|---|---|---|
| (K1), SRC:19–46 | HOLD | The inference in §3: one-link bounds, even integrated and along the resolvent, bound the joint price | K, or any claim about the Wilson law or a time sequence |
| Coexistence, SRC:368 | HOLD | "Small ordinary probability, so small weighted cost" | A proof that controls the weighted cost, or K |
| Hidden slow variable, SRC:370 | HOLD | Nothing. It is a lower bound for one projection | – |
| SRC:409, "J_r ≤ 6B/ρ alone loses a diverging factor" | HOLD | Closing (K17) with that bound alone | Other bounds on J_r, or the 𝓡 form |
| SRC:411, no rejection, no repair, no basis to cancel S | HOLD | – | – |

## 11. Scale and volume

- **Volume.** The constants in (K3), (K8), (K9), (K11) and (K13) do not involve N, L, j, n or Q. C in (K15) does not depend on the side. (K16) is per box.
- **Rarity is per link, not per row.** A fine, large row holds so many links that exceptional ones are expected somewhere in it. SRC:309 does not claim otherwise.
- **Physical width.** r grows like (β/log β)^{1/4}/22.6, and β grows like log(1/a). So ar → 0. In the free-field reading of the rates (ARGUED), the paid band lies above every fixed physical momentum, and all modes of fixed physical wavelength sit in P_<.
- **Where it has content (GUIDE arithmetic).** The mean rate of F_v is at most β|v|²/Var F_v, which was between 1 and 4 in my runs. So θ must be of order one before the band holds much of the variance. θ < 16, the top of the free lattice spectrum, needs r ≥ 6, so β ≈ 8·10⁹. θ < 1 needs r ≥ 22, so β ≈ 1.7·10¹². With the one-loop slope 11/(3π²) the second is log(1/a) ≈ 4.7·10¹². The statement is asymptotic, and it is sound as such.
- **At couplings that can be simulated the exceptional event is typical.** At r = 2 the threshold is 1/128 ≈ 0.008. The mean |Im P| in my runs was 0.71 at β = 2.3, 0.39 at β = 8 and 0.14 at β = 64.
- **The two estimates never meet.** (K12) needs r ≥ 30√β. (K17) needs r ≤ β^{1/4}. So at the radius of (K17), (K12) does not apply and (K11) is weaker than P_< ≤ P_all. SRC:409 warns against combining them, and rightly.

## 12. A second route to the paid band (mine, UNCHECKED, not used for the verdict)

The load-bearing step of the return is the paid band: (K9) with (K13) and (K16). I reconstructed it without spatial boxes. The route shares with SRC the identity (K4), the correction U, the two-step identity and (K15). It replaces the hats, the count of partners and the box shift by exponential weights and a pointwise bound on single links.

**Statement.** Fix an arc of length m, (x, R) and a frozen v. Let r ≥ 2 with r+2 < m, 0 < s ≤ 1, h = s/56, η = √s/15 and θ₁ = 4/r² + s. Call a spatial slot (k, i) *bad* if one of its six plaquettes has |1−P| > h. Let d be the periodic sup distance of base sites, and put ε_i = Σ_{k≤r} Σ_l e^{−2ηd(i,l)} μ((k,l) is bad). Then

  ‖1_{[θ₁,∞)}(𝓛_e)F_v‖² ≤ 2β Σ_i |v_i|² (1 + 32(1+32/s) ε_i).

**Proof.**
1. *Cut in time only.* Multiply layer k by cos t_k, with the t_k of SRC:191, and keep the whole space. Cross terms change only between neighbouring layers, by at most (π/2r)² ≤ 4/r². A slot has at most two such partners. So 𝒲(cos t·w) ≤ 𝒲(w) + (4/r²)‖w‖². Let 𝒲_r be the form (K4) of layers 1, …, r given the rest. As in (K9), with Y = ⟨b, (𝒲_r+s)⁻¹b⟩, the left side of the statement is at most 2μ(Y).
2. *Correct only the bad plaquettes.* Let V be the part of U that comes from plaquettes with |1−P| > h. It acts inside layers, and 0 ≤ V ≤ 32·1_bad. The part G from good plaquettes has 0 ≤ G ≤ 14h = s/4. Put D₀ = 𝒲_r + s and D₁ = D₀ + V. Then D₁ is β⁻¹∇*∇ + 2/β, plus the squared time differences with zeros at both ends, plus nonnegative plaquette matrices, plus s − G.
3. *Weighted bound.* Let p = D₁⁻¹b, g(i) = e^{−ηd(i,l)}, q = gp and φ_k = |q_k|. The weight does not depend on the configuration or on time, so it only affects the matrices inside a layer. After symmetrizing, a block between i and i′ is multiplied by cosh(η(d_i−d_{i′})), with |d_i−d_{i′}| ≤ 1. Each plaquette block has norm at most 1+7 = 8 and each slot has 12 partners. So the loss is at most 96(cosh η − 1) ≤ s/4. Kato's inequality gives, weakly on the configuration space,

  (−β⁻¹Δ_μ + 2/β + s/2)φ_k + 2φ_k − φ_{k−1} − φ_{k+1} ≤ √β|gv|·δ_{k1}, with φ_0 = φ_{r+1} = 0.

  The constant √β|gv| satisfies the reverse inequality. The weak maximum principle gives φ_k ≤ √β|gv| at every configuration. In particular |p_{kl}|² ≤ β Σ_i e^{−2ηd(i,l)}|v_i|².
4. *Two steps.* Y = ⟨b,p⟩ + ⟨p,Vp⟩ + ⟨Vp, D₀⁻¹Vp⟩ ≤ β|v|² + (1+32/s)⟨p,Vp⟩. After averaging over the frozen layers, ⟨p,Vp⟩ ≤ 32 Σ_{k,l} μ(1_bad |p_{kl}|²) ≤ 32β Σ_i |v_i|² ε_i. ∎

**What it confirms.** Take s = 1/r², so θ₁ = 5/r² ≤ 449/r², and the radius of (K17). By (K15), E ε_i = O(r⁴β⁶e^{−β/(25088r⁴)}) = O(β^{−3.4}). So each link has ε_i > β⁻¹ with probability O(β^{−2.4}). Restrict v to the other links. For that vector the band above θ costs at most (2+o(1))β|v|². With [β|v|²] ≤ 6B/ρ this is (12+o(1))B/ρ, the leading term of (K17). The exceptional set differs, since it uses ε_i and not p_z. So this confirms the paid band by a different mechanism. It is not a second proof of the literal display (K17).

## 13. Lean, scope and axioms

All runs used Lean 4.36.0 with -j1 -M 4000, one at a time, with 60 to 69 percent free memory and no other Lean process. No sorry and no native_decide.

**The author's file.** CutPrice.lean compiles with exit code 0. The output is identical to lean-003.log and to SRC:432–451. This is a rerun, not independent evidence. The description at SRC:415 is accurate. Two limits deserve a note: `resolventExpansion` checks scalars only, and `twoIncrements` checks two increments and not four. lean-002.log contains the failed proof and the `sorryAx` line that SRC:426 reports. lean-001.log has 16 lines, all contained in lean-003.log.

**My files** cover finite parts that the author's file leaves out.

| File | What the kernel checked | What it did not |
|---|---|---|
| GeomA.lean | By enumeration on 4³: each spatial link lies in 4 spatial plaquettes with 12 partners. On 5³: base sites in a plaquette are at most one apart. For even sides 2 to 24, per coordinate: multiplicity 2 and consistency under every reflection | A general side. The product over coordinates is by hand |
| Hats.lean | The two hat sums for r = 2 and 4. Line filling for even n ≤ 40. \|A₊\|+\|A₋\| = 2\|A\| on 8 cells | General r and n |
| Quat.lean | Over ℚ: the pair term, the four-increment square, 2 Im P·(b×c) ≤ s(\|b\|²+\|c\|²), and mixed block norm at most one | Real quaternions, geodesics |
| Steps.lean | Over ℚ: the price inequality of (K13), a discrete maximum principle of any length, the two-step identity for noncommuting symmetric 3×3 matrices, the root algebra of (K12) and (K18), the exponent, and the value of the trial law in §4 | Operators on Hilbert space |
| Route2.lean | Constants, weight symmetrization, time cut and shift budget of §12 | The analysis of §12 |

Nobody has kernel-checked the differentiation, the operator constructions, the measure identities, the limits or the November imports.

Final output of the author's file in my rerun, verbatim:

~~~text
'CutPrice.incidence' does not depend on any axioms
'CutPrice.localConstants' does not depend on any axioms
'CutPrice.localizationConstants' does not depend on any axioms
'CutPrice.tailConstants' does not depend on any axioms
'CutPrice.reserve' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.diagonalScaling' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.twoIncrements' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.temporal' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.latentPrice' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.spectralSquare' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.mixedLocalization' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.overlapSquare' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.absorb' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.resolventExpansion' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.localSlack' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.passToPrice' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.consumerConstants' does not depend on any axioms
'CutPrice.localizedPair' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.replica' depends on axioms: [propext, Classical.choice, Quot.sound]
'CutPrice.freeBridge' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

Final output of my files, verbatim:

~~~text
'GeomA.partners' does not depend on any axioms
'GeomA.baseSites' does not depend on any axioms
'GeomA.twoFold' does not depend on any axioms
'GeomA.consistent' does not depend on any axioms
'GeomA.quarter' does not depend on any axioms
'Hats.hats2' does not depend on any axioms
'Hats.hats4' does not depend on any axioms
'Hats.filling' depends on axioms: [propext]
'Hats.balance' depends on axioms: [propext]
'Quat.pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Quat.fourSquare' depends on axioms: [propext, Classical.choice, Quot.sound]
'Quat.le_of_sq' depends on axioms: [propext, Classical.choice, Quot.sound]
'Quat.sq_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'Quat.cross' depends on axioms: [propext, Classical.choice, Quot.sound]
'Quat.mixed' depends on axioms: [propext, Classical.choice, Quot.sound]
'Steps.price' depends on axioms: [propext, Classical.choice, Quot.sound]
'Steps.num_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'Steps.slope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Steps.below' depends on axioms: [propext, Classical.choice, Quot.sound]
'Steps.twoStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Steps.absorb' depends on axioms: [propext, Classical.choice, Quot.sound]
'Steps.roots' depends on axioms: [propext, Classical.choice, Quot.sound]
'Steps.exponent' depends on axioms: [propext, Classical.choice, Quot.sound]
'Steps.trial' depends on axioms: [propext, Classical.choice, Quot.sound]
'Route2.constants' does not depend on any axioms
'Route2.weights' depends on axioms: [propext, Classical.choice, Quot.sound]
'Route2.timeCut' depends on axioms: [propext, Classical.choice, Quot.sound]
'Route2.budget' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

## 14. Numerical guide

G1–G5 and their failure criteria were fixed before the runs, in check-2550/PREREGISTRATION.txt. G6 was added there later, before its own run. Agreement proves nothing.

| Test | Model | Outcome |
|---|---|---|
| G1 | (K1), equation for u solved directly, d = 2 to 64 | No failure. At d = 64: r = 0.4555 (limit 0.4591), joint price/d = 0.0818 (limit 0.0828), joint/diagonal = d |
| G2a | (K3) for SU(2) in 1+1 dimensions, exact character sums, from the Hessian of the marginal. Two incident plaquettes, so the bound is −β/2 per arc | No failure in 40 cases. Worst value −0.4962β. A closed form for two layers reaches −0.4996β at β = 1024, so the constant is sharp there |
| G2b | (K3) on actual SU(2) arcs in 3+1 dimensions with frozen end rows, own heat-bath code | No failure. Smallest one-arc reserve/β, against the bound 0.1667: 0.42 for equilibrium rows, 0.52 for Haar rows, 0.38 for cold rows (β up to 64) |
| G2b | Var F_v/(β\|v\|²) on the same arcs | At most 0.985 ± 0.034 in five test directions. These are not the resolvent directions of PLAN (3) |
| G3 | (K5), (K7), (K8) upper, (K9), (K11), (K14) on circle chains, 12 cases with 3 steps and 6 with 4 steps, plus 4 cases with two coupled links per layer | No failure. Variance by quadrature, by the one-form operator and by (K7) agree to six decimals |
| G4 | (K9), (K11), (K13) constants, Gaussian arc in 1+1 dimensions, r = 22, 15 cases | No failure. In the almost critical well the clean boxes stay below 0.81 M² and the dirty ones reach 15 M² |
| G5 | (K15) in two dimensions, exact character sums, 36 cases | **The failure criterion was met once**, at β = 64, N = 6, h = 1.2 |
| G6 | §12, slab and coloured plaquette matrices, 23 cases | No failure. The weighted bound breaks when η is far too large, so the test has power |

**The G5 flag.** The program took the 36-th root of a probability of about e^(−1594), which is zero in double precision. With the largest coefficient factored out, log P(one) = −44.61 and the logarithm of the root is −44.27, so the inequality holds. All 36 cases then hold with two quadratures.

**Not preregistered:** the decay test (combes.py), the 1+1-dimensional price run (ym2.py), k1_scale.py, last.py and scales.py. ym2.py found the signed price negative and of order 10⁻⁶, shrinking in proportion to a, while the degree bound of PLAN:329 grew from 0.7 to 3.5.

The one-form solver warned about singular matrices. A circle chain has harmonic one-forms (dimension 2, equal to its first Betti number), which SU(2) does not have. The source had weight below 10⁻¹⁸ on them.

## 15. Equivalence or strict weakening

SRC claims no strict weakening (SRC:411), so no separation test is due. What each statement is:
- **(K8) at δ = (1+ρT)^(−1/2)** and **(K19)** are equivalent reformulations of the K target. Under rule 13(d) neither is progress as a reduction.
- **P_< alone.** By (K8), P_< ≤ P_all ≤ K + B/ρ. So the K target implies 𝓛(P_</T) = 0. The converse also needs the exceptional term. No case in the matched class is known in which P_< is cheap and K is not, so nothing is shown strictly weaker here either.
- **(K17)** is a finite inequality. It is recorded at its own scope (§16).

## 16. The strongest usable result

PROVED in SRC, CHECKED here. **Premises.**
1. The defining SU(2) Wilson law on (ℤ/N)⁴ with N = 2L even, each plaquette once, β ≥ 1.
2. 1 ≤ n < L, 0 ≤ j < n, a > 0, ρ > 0 and S₀ > 0. Q is square integrable with values in a finite-dimensional real space and depends only on links strictly between rows 0 and L−n. f_j, u, h, v, r_j, B and K are those of PLAN (1)–(4).
3. r ≥ 2 even, r+2 < L−n+1, 4r < N, and θ = 449/r².

**Conclusions.**
- (a) D_i ⪰ (1+β/3)I at every cut configuration, and [β|v|²] ≤ 6B/ρ.
- (b) K = (P_all − D_paid)₊ ≤ P_< + 12B/ρ + 2112𝓔_r.
- (c) E p_z ≤ 144 C r⁴ β⁶ exp(−β/(8192r⁴)) for every box and arc, with C = c₀⁻⁴e⁴⁸ independent of N.
- (d) With the r(β) of SRC:309, once r(β) ≥ 2 and premise 3 holds: K ≤ P_< + (12 + 12672r³β⁻⁸)B/ρ + 2112r²J_r, and every exceptional set A_z has probability O(β⁻¹⁷).
- (e) For each T > 0, once θ < d_T: (K18).

No November statement is needed for (a)–(e). They are needed for β → ∞ uniformly in the period, hence for r → ∞ and (K19), and for the physical reading.

**Consumers.** (5) gives (K20) on the finite law. (K21) with (24)–(25) gives a mass bound only together with V and S at one common T and ρ on the same tuple. (K19) with (7)–(8) gives one only together with V, S and 𝓛(𝓡/T) = 0.

**It may not be used for:** a bound on Σ|v_iᵀM_il v_l|; decay of single covariance entries; a cost at a physical distance; a statement that exceptional links are cheap in the prepared direction; or a combination of (K12) and (K17) taken at different radii.

## 17. First failure and first outstanding step

- **First failure:** none.
- **First outstanding step:** the first term of 𝓡 in (K18). On the tuple used for V and S, and along the same nested subsequences, one needs
  (1/T)·[‖1_{(0,θ)}(𝓛_e)F_v‖² + ‖1_{[θ,d_T)}(𝓛_e)F_{v^e}‖²] → 0.
- **Alternative:** a finite bound u_T at one duration whose k_* in (K21) passes (24) with the V and S of that same duration.
- For the slow term nothing better than P_< ≤ P_all is known, not even at one duration. The exceptional term is a second, separate debt. Its only bound so far is 2112r²·6B/ρ, which diverges with the mesh.

## 18. The exact change under PLAN §3 (PLAN:229–239)

1. **Release.** This is the one check of row 2549. SRC may be used at the scope of §16. Briefs already cleared stay cleared.
2. **Progress.** Record §16 as a finite inequality with consumer (K20), direction (upper bound on K), scale (r steps, with ar → 0) and error. It is an input to the interface, not a gain at a physical scale. (K8) at δ(T) and (K19) earn no progress as reductions.
3. **Count.** Line K has used its one ordinary session of this allocation. The attempt leaves a checked usable lemma, so it does not count towards the ceiling of two attempts without one. Another K session needs a new decision.
4. **After the check.** This is a plain open return. The K target is unchanged. Its input list gains §16, with the named residual 𝓡, or P_< + 2112r²J_r. S keeps its original brief. When it starts is the lead's call (FINISH row 2550 has it wait for check 1c).
5. **Kills and repairs.** Nothing is refuted, no step is wrong and no method is ruled out. So there is no K1, K2 or K3, and no repair R. FINISH row 2542 gave run H no label in the same position, and I recommend the same.
6. **Adverse use.** Only as in §10.3. No rejection is authorized, so there is nothing to enter in test-registry.md. §§12 and 20 are quarantined.
7. **Exhaustion.** Not reached. Decide again after the verdicts on V and S.

PLAN (22) and (24)–(25) are not met. No band endpoint moves. No mass gap is proved.

## 19. Claim register

| SRC | Claim | Label there | Verdict | See |
|---|---|---|---|---|
| 3–9 | Proposed prompt, method, question | ARGUED | HOLD as choices, not results | – |
| 11 | Summary of what is controlled | PROVED, author only | HOLD, read with the exceptional term of (K17) | 7, 8 |
| 13 | Scope and sources | – | HOLD | 1 |
| 17 | Failure criteria | ARGUED | HOLD as criteria. No verdict on the order of work | 1 |
| 19–44 | (K1) | PROVED | HOLD, outside the Wilson class | 3 |
| 46 | What (K1) implies | ARGUED | HOLD | 3, 10.3 |
| 48–57 | Inputs, quantifiers, order of limits | CITED | HOLD | 1, 8 |
| 59–71 | (K2) and the force | PROVED | HOLD | 2.1, 2.2 |
| 73–89 | (K3) | PROVED | HOLD, second proof | 4 |
| 91–107 | (K4), (K5) | PROVED | HOLD | 5 |
| 109–126 | Correction U, (K6) | PROVED | HOLD | 5 |
| 128–139 | (K7) | PROVED | HOLD | 5 |
| 141–157 | (K8) and its reading | PROVED | HOLD | 2.5, 5 |
| 159 | Choice of δ; equivalent to the target | PROVED | HOLD | 5, 15 |
| 163 | Choice of the narrower test | ARGUED | HOLD as a choice | – |
| 165–216 | (K9), (K10) | PROVED | HOLD | 6, 12 |
| 218–237 | (K11), (K12) | PROVED | HOLD | 6 |
| 239 | Physical reading | PROVED | HOLD | 6, 11 |
| 241–286 | (K13), (K14) | PROVED | HOLD, second proof of (K14) | 7, 12 |
| 288–301 | (K15) | PROVED | HOLD, second proof | 7 |
| 303–325 | (K16), (K17) and their limits | PROVED | HOLD | 7, 11 |
| 327–345 | (K18) | PROVED | HOLD | 8 |
| 347–352 | (K19) | PROVED | HOLD, an equivalence | 8, 15 |
| 356–366 | Free control | PROVED, CITED | HOLD, outside the Wilson class | 10.1 |
| 368 | Coexistence control | PROVED | HOLD, outside the Wilson class | 10 |
| 370–375 | Hidden slow variable | ARGUED, inequality PROVED | HOLD | 10 |
| 377–384 | Two second calculations | PROVED | HOLD | 10.1 |
| 388–407 | (K20), (K21), conditional use | PROVED, CITED | HOLD, conditional where stated | 9 |
| 409 | Why it stops | ARGUED | HOLD | 11, 17 |
| 411 | Disposition | ARGUED | HOLD | 18 |
| 415–452 | Kernel scope, failed run, axioms | CHECKED (author) | HOLD, output reproduced | 13 |
| 454 | Bookkeeping | CHECKED (author) | No verdict; the files show nothing against it | – |
| 456 | RESULT line | – | HOLD | 0 |

No claim FAILS. K, V, S, (22) and a one-duration price are OPEN.

## 20. My own arguments, UNCHECKED

Nobody has checked these. No verdict above uses them, and they must not steer or reject anything before their own check. The second proofs in §§2.2, 4 and 7 are also mine, but they only confirm statements that the source already proves.

- **N1 (written proof, §12).** The paid band without spatial boxes. It also lowers the threshold from 449/r² to 5/r².
- **N2 (written proof, §7).** |p_k| ≤ M(1−k/(r+1)), sharper than (K14).
- **N3 (written proof).** Pairwise decay above θ. For any θ > 0 and η = arccosh(1+θ/30), |⟨b_i, (𝒲+θ)⁻¹ b_l⟩| ≤ (2/θ)e^{−ηd(i,l)} β|v_i||v_l|. Conjugate 𝒲 with e^{ηd}. Only mixed blocks change. A slot has at most 15 partners, seam included, so the loss is at most 15(cosh η − 1) = θ/2, and 𝒲 ≥ 0 does the rest. So the regularized price above θ has range of order r.
- **N4 (written proof, about line V).** r_j ≤ 3E|∇f_j|²/(βρa). This is A(A+c)⁻¹ ≤ A/c with (K3).
- **N5 (ARGUED).** The null-field step after (K5) needs only that the group has no harmonic one-form. That holds for every compact connected semisimple group, so central quotients cause no trouble at that step.
- **N6 (ARGUED).** The limit r ≲ β^{1/4} comes from treating U to first order: |Im P| ≤ 1/(32r²) against typical fluctuations of order β^(−1/2). A wider paid band needs cancellation in the first-order part of U. The paid number of scales, log r, is a vanishing share of log(1/a).
- **N7 (GUIDE).** In the model of (K1) at fixed c, the largest joint price over d is about 0.17·log(1/c), for c from 10⁻² to 10⁻¹⁰.
- **N8 (GUIDE).** In a Gaussian arc with an almost critical well the box price does grow like r²: Y/(M²r²) = 0.0085, 0.0084, 0.0092 at r = 24, 32, 40. So for a general frozen correction the factor r² on exceptional boxes is not an artefact.
- **N9 (GUESSED).** In the free theory M_il falls like β/d⁴ along a row, which is summable in three dimensions. If that is a fair guide, a failure of K would have to come from slow or coexisting configurations, not from ordinary fluctuations.

## 21. Process notes

- My working context was condensed during the run. Afterwards I re-read the brief, SRC in full, the parts of PLAN and C0 cited here, the November lines and all my logs. Every run number above comes from the logs.
- §12, its Lean file and G6 were added after that. The first versions of GeomA.lean, Hats.lean and Quat.lean failed to compile (one ran out of memory, two had type errors). Their logs are in check-2550/lean/failed/. No result rests on them.
- I removed the absolute folder path from two of my logs, chain.log and chess2d_probe.log. Nothing else in them was changed.
- Nothing was written outside this folder. No ssh, no network use, no subagent, no commit, no push, no post. No repository file was edited.

RESULT: PROVED by the author and CHECKED here on the finite periodic SU(2) Wilson law: (K2)–(K18) and (K20), that is, D_i ⪰ (1+β/3)I and K ≤ P_< + (12+o(1))B/ρ + 2112r²J_r with exceptional sets of probability O(β⁻¹⁷); (K19) and (K21) hold as limit statements under the November hypotheses; (K1) and the other controls hold outside the Wilson class. FAILED: no claim of the return fails; the return and this check fail to prove or refute K, (22) or a sufficient one-duration price, and (K19) is an equivalent reformulation, not progress as a reduction. First unproved step: sublinear cost in T of the slow projection ‖1_{(0,θ)}(𝓛_e)F_v‖² in (K18), together with the intermediate band on exceptional links, on the same nested subsequences as V and S, or a compatible finite bound at one duration. Decision under PLAN §3: K stays open with this checked input, S keeps its brief, no kill label, no repair, no endpoint moves, no mass gap proved.
