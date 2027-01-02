# Check 0 of the row 2545 plan (FINISH row 2546)

Checker: Claude Opus 5.6, maximum effort, fresh session, not the author (author: gpt-6.3-astra).
Status: FINAL.

**Labels.** PROVED: complete written proof here. CHECKED: verified, with the checker named. ARGUED, GUESSED. CITED: file and line. **Verdicts.** HOLD, FAIL, OPEN. A HOLD on a conditional statement keeps all its conditions.

**Names.** PLAN is LANE/library/next-plan-2545-astra63.md. "PLAN:264" is line 264 of it, and "(9)" is its display (9). N is the November release, `_releases/OpenAI-YM-20261104/lean/YangMills`. r8 is LANE/library/cmtev-contract-r8.md. Other notes are in LANE/library. My files are in `check-2546/`.

## 0. Answer

**P holds. V, K, S and C are cleared for dispatch as written. R is not earned, because P has no defect.** I derived every proved display of PLAN again from the definitions and found no false step. V, K, S and (22) remain open. No endpoint moves and no mass gap is proved.

| Item | Verdict | What it may be used for |
|---|---|---|
| P, §5 of PLAN | HOLD | (5), (6), (9)–(21) on the finite periodic law; (8), (22), (24)–(25) as implications conditional on the November statements; (23) as a Gaussian control |
| V | HOLD, first job | An input. It gives a gap only together with K and S on the same tuple |
| K | HOLD | Independent job. It is not a formality: in a solvable Gaussian model V and S hold at arbitrarily small energy and only K fails (§7.2) |
| S | HOLD | Independent job. It does not follow from (6): an exact finite chain has Yₙ > 0 and Sₙ = 0 (§7.3) |
| C | HOLD | The one check of each return, including Rc and negative results |
| R | Text HOLD, not earned | Only after a checked K2 or K3 that meets PLAN:237 |

**For the lead.** §12 lists seven points to record. None blocks dispatch. Two matter most:
- Under rule 13(g), PLAN's limit of one repair must not be recorded as closing a second eligible line (point 2).
- The V author should see an on-file caution about gradient-form operators (point 7). A failure of V of that kind would say nothing against a gap.

**What the evidence is.** Written derivations for every step, second derivations of the key claims (§8.1), exact kernel checks of the finite parts (§9), and a numerical guide on small models (§8.2). The guide met one of its preset failure criteria once. I traced that to rounding with a 50-digit recomputation.

**Not verified.** The November construction. The truth of V, K, S and (22) on the Wilson phase. The analysis is not kernel-checked. The paper arXiv:2612.30552 was not opened.

## 1. The packet

- PROVED (byte comparison) · PLAN has SHA-256 c8f36d4e…1f8c5d, the value in ym4d-plan-2545/SHA256SUMS. The seven files in ym4d-plan-2545/briefs equal the fenced bodies of PLAN §2 byte for byte. Price.lean, Circle.lean, lean-01.log and lean-04.log match the manifest. Displays (1)–(25) occur once each, in order.
- PROVED (hash) · r8 matches the pin at GOAL.md:24.
- Order of work. I read PLAN, its files, the November declarations and the gate texts first, then derived the results below. I opened earlier checks to test PLAN's citations (§10), to compare assignments (§11) and to re-read the proof behind the detector (§2.5). No new argument of an earlier checker is used.
- The November statements are hypotheses here. Nothing in that construction was verified.

## 2. Target, witness, cuts, detector

### 2.1 Target against GOAL.md and r8

- HOLD · PLAN:20. The listed target agrees with r8:38 (compact connected groups with simple nonabelian Lie algebra, central quotients included) and r8:61–116 (one vacuum phase, cyclic gauge-invariant local fields, curvature identification, short-distance behaviour with a stress tensor and operator products, positive finite gap).
- HOLD · PLAN:20, end. Deferral of short-distance agreement at finite order is r8:88. An isolated particle is not required, by r8:93.
- HOLD · PLAN:22. SU(2) first is a step, not the target. r8:63 asks for every group, and PLAN says the others stay outstanding.
- HOLD · The consumer is a positive lower bound on the energy of the whole phase, node S1f of cmtev-skeleton-r1.md:89–99.
- HOLD · PLAN:24 fixes one construction, one matched run, one period sequence, its returned refinement and that hierarchy's selected character. r8:96 asks for the same single phase.

### 2.2 The finite law

- HOLD · PLAN:39. `wilsonEnergy` (N/WilsonLattice:25–27) sums 1 − Re tr U_p/(n+1) once per site and unordered plane. The density against product Haar probability is exp(−β·energy) (:29–33). For defining SU(2) this is PLAN's weight.
- HOLD, with a location PLAN leaves out · PLAN takes a time circle of 2L steps. The number of steps is period × denominator. It is even because 4 divides every period: N/CutoffTrajectory:35, reached through `MatchedRun.trajectory` (N/PerturbativeMatching:48). PLAN:24 does not list that file; plan-2524-D-astra63.md:17 does.
- HOLD · Support. Each insertion depends on links in a finite stencil that is fixed in lattice units (N/CorrelationHierarchy:19–22), while t/2 and the station positions are fixed physical distances. So for each fixed train, Q uses only links strictly between rows 0 and L−n once the mesh is fine and the period large. PLAN's quantifier, "eventual for each fixed train", is the right one.

### 2.3 The two diametric readings with the fixed train

PROVED, conditional on N. Fix physical U ≥ 0 and m = ⌊U/a⌋. Take the pair of rows −m and L−m.

1. *Mirror.* The site mirror about row −m fixes every spatial link in rows −m and L−m, since 2L ≡ 0. It exchanges the two open arcs together with their time bonds (N/LatticeFields:20–27, moved by `translate`, :55–57). Haar measure and the weight are invariant.
2. *Factorization.* Every plaquette lies in one closed arc. So, given the two cut rows, the two open arcs are independent. Q lies in the arc (−m, L−m).
3. Steps 1 and 2 give Y_m = Σ E[Q · conj(Q∘mirror)], summed over components. By `reflection` (N/LatticeFields:64–66) this is a finite moment of one reflected word: the central pair at t/2 and −2ma − t/2, station words at their positions, and mirrored adjoint words about −ma.
4. *Mesh.* `fixedPeriod` (N/FiniteVolume:37–42) is uniform over all lattice points near a compact set of separated configurations. So the roundings of t/2, m and the stations do no harm.
5. *Period.* `pointwise` (N/Existence:24–26) gives the unselected correlation.
6. *Train.* Translate by U. The central pair sits at ±(t/2+U). Each positive station word is its original word translated by U, and its negative partner is the reflected adjoint of that translated word. `trains` (N/Phases:45–48) gives ∫ |P(χ)|² ⟨central pair⟩_χ dμ(χ). The weight is the same for every U, because phase readings are translation invariant (N/VacuumReconstruction:96, 115).
7. *Selection.* Characters are separated, readings are continuous and the phase measure has full support. So |P|²dμ can be concentrated at the selected character. Then take the spatial difference limit.

The separation is t+2U. Hence S₀ = Y₀ →* C(t) and Yₙ →* C(t+2T).

- HOLD · PLAN:47, both normalizations, including "all offsets change by a common fixed amount on each side" and "the same weight".
- HOLD · PLAN:47: only Sₙ ≤ Yₙ is available. The pair (−n, L) is not diametric for n ≥ 1, so no mirror identifies Sₙ with a two-point function. PLAN makes no such identification.
- HOLD · No uniform convergence in j is used. (8) and (25) need limits only at j = 0 and j = n.

### 2.4 The far row alone, (6)

PROVED. Write g_m = E[Q | X_m, row L−m]. Row L lies in the arc complementary to the one containing Q, so R is independent of Q given that pair. Hence f_m = E[g_m | X_m, R], which gives S_m ≤ Y_m. Also P_R Q = P_R f_m, which gives ‖P_R Q‖² ≤ S_m. By 2.3, limsup* ‖P_R Q‖² ≤ C(t+2U) for each fixed U. As U grows, C(t+2U) → 0 by dominated convergence, because ν has no atom at zero energy and e^{−tE} is ν-integrable.

- HOLD · (6), PLAN:84–90. P_R Q does not depend on j, so the estimate is uniform in j for a given Q.
- HOLD · The stated limit of (6), "does not control near-zero eigenvalues or the joint information lost". §7.3 gives an exact example of the second.

### 2.5 The whole-space detector

**Premises actually used** (PLAN:31–35, plan-2533-H-astra63.md:327–363):
1. Wightman axioms for the selected phase: positivity, spectrum in the forward cone, locality, unique vacuum, cyclicity of compactly smeared words.
2. A joint tempered tube and boundary value for all words.
3. The stress charges implement rotations and boosts on every smeared field, with the product rule on words (N/VacuumReconstruction:65–87).
4. The derivative rule, boost covariance and strong continuity.
5. A nonzero reading. If the curls vanish identically, the hole argument applies at every threshold and conflicts with nontriviality.

**The constant ½.** ARGUED, by a different geometry from the cited proof. Let 0 < e < m_W/2. For a bra with energy at most e and momentum within r of c, the frequency support lies in {ω ≤ e+r−|k−c|} ∪ {ω ≥ m_W}. Consider a hyperboloid (ω−ω₀)² = |k−k₀|² + s² whose two sheets avoid the gap between these sets. The upper sheet gives ω₀ + s ≥ m_W. The lower sheet, followed to large |k| in every direction, gives |k₀−c| ≤ e+r−ω₀, so ω₀ ≤ e+r. The top of the lower sheet is then ω₀ − s ≤ 2ω₀ − m_W ≤ 2(e+r) − m_W. This is negative exactly when e+r < m_W/2. So a strip around ω = 0 is free for all k.

I also re-read the parameter choice in the cited proof. L²+R² < (L+τ−l)² is solvable for large L because l < τ, and τ < R < M−τ needs 2τ < M < m_W. The same threshold results.

- HOLD, conditional on premises 1–5 · m_W/2 ≤ m_phys ≤ m_W, PLAN:31–34. The proof itself is CHECKED by row 2542 (Opus 5.5). The upper inequality is immediate.
- HOLD · "There is no assumption that the three curls generate all states", PLAN:35. Cyclicity of all compact words is used instead.
- HOLD · The negative Euclidean curl sum, PLAN:31. The continued mixed stress carries one factor i (N/VacuumReconstruction:37–40), so a product of two curls changes sign.
- HOLD · The attribution "Opus 5.5, rows 2525, 2529 and 2542", PLAN:26 (FINISH.md:2633, 2637, 2650).

## 3. The basic price: (9)–(16) and (5)

Setting. Fix a finite stage and 0 ≤ j < n < L. x denotes X_j, the spatial links of row −j. R is row L. Z_j is every other link, time bonds and R included. z is Z_j without R. All densities are smooth and positive on compact products.

### 3.1 What is held fixed, and what is averaged

| Object | Differentiated in | Held fixed | Averaged over |
|---|---|---|---|
| q_j, ∇log q_j, ∇²log q_j | x | all of Z_j | nothing |
| p_j, ∇log p_j, ∇²log p_j, D | x | R only | z |
| s = ∇log q_j − ∇log p_j | – | – | nothing; it depends on x, z, R |
| M = E[s⊗s \| x, R] | – | x and R | z |
| f_j, u, h, v | x | R | they depend on (x, R) only |
| f_{j+1} | never | – | depends on (X_{j+1}, R) only |
| W_v | divergence in x | all of Z_j | nothing |
| b, M° | x, in the law of X_{j−1} given (x, R) | X_{j−1} and R | the rest of the exterior, time bonds included |

R is never differentiated. It is a parameter in A, J, H and G.

**Nested or not.**
- σ(X_j, R) and σ(X_{j+1}, R) are **not** nested. What is true is f_{j+1} = E[f_j | X_{j+1}, R], by conditional independence. PLAN:269 says this correctly.
- σ(X_{j+1}, R) ⊂ σ(Z_j) is nested. (13) uses it.
- σ(X_j, R) ⊂ σ(X_{j−1}, X_j, R) is nested. The definition of b and M° ⪯ M use it.
- σ(R) ⊂ σ(X_j, R) is nested. (6) uses it.
- (X_n, row L−n) and (X_n, R) are not nested. 2.4 passes from one to the other by conditional independence.

### 3.2 Line by line

**(9), PLAN:264–269. HOLD.** PROVED. Given (X_j, R), the arc (−j, L) with its bonds is independent of the complementary arc. Q is in the first and X_{j+1} in the second. So E[Q | X_j, X_{j+1}, R] = f_j, and projecting on (X_{j+1}, R) gives E[f_j | X_{j+1}, R] = f_{j+1}. Then ⟨f_j, f_{j+1}⟩ = S_{j+1} and ‖f_j − f_{j+1}‖² = S_j − S_{j+1}. The locality of plaquettes behind this is kernel-checked on the 3⁴ torus (§9, `slices`).

**(10), PLAN:271–277. HOLD, with the plus sign.** PROVED. Let w(x, z) be the density of (x, z) given R, so p = ∫ w dz. Since q = w/∫w dx′, ∇log q = ∇log w. Then ∇log p = E[∇log w | x, R], so E[s | x, R] = 0. A second derivative gives

∇²log p = E[∇²log w | x, R] + E[∇log w ⊗ ∇log w | x, R] − ∇log p ⊗ ∇log p = E[∇²log q | x, R] + M.

On the product of spheres this is read along geodesics, so the covariant Hessian obeys the same formula. The force of plaquettes inside row −j is a function of x and cancels in s. Only the two temporal staple forces per link remain.

**(11), PLAN:279–285. HOLD.** PROVED. Each spatial link lies in four spatial and two temporal plaquettes with distinct edges (§9, `spatial_incidence`, `temporal_incidence`, `distinct_edges`). In one link, Re tr U_p/2 is the scalar product with a unit quaternion, also when the link enters inverted (`trace_is_dot`, `norm_mul`). Along a unit-speed great circle its second derivative is minus its value (`second_derivative`). So the ii block of ∇²log q lies between −6β and 6β, and D_i = (1+6β)I + E[(∇²log q)_ii | x, R] + M_ii ⪰ I + M_ii.
- The mean statement also holds. For a unit left-invariant field e, ∇_e e = 0 and Haar is invariant, so ∫ (∇²log p)(e, e) p = −∫ |e log p|² p ≤ 0.

**(12), PLAN:285–290. HOLD.** PROVED. For i ≠ l a mixed derivative of log q needs one plaquette containing both links. A temporal plaquette contains one link of row −j, so only spatial plaquettes count. Their sum U depends on x alone and passes through the conditional mean in (10).

**(13), PLAN:292–306. HOLD.** PROVED. Let v depend on (x, R).
- E[W_v | Z_j] = −∫ div(q v) dx = 0. Here **all** of Z_j is fixed.
- W_v = ∇*_p v − s·v, so E[W_v | x, R] = ∇*_p v.
- f_j is a function of (x, R), and f_{j+1} is a function of Z_j. So ⟨f_j, ∇*_p v⟩ = E[f_j W_v] = E[(f_j − f_{j+1}) W_v].
- ‖W_v‖² = ‖∇*_p v‖² + E(s·v)² − 2E[(∇*_p v)(s·v)]. The last term is zero by (10). The middle one is E vᵀMv.

**Domains, PLAN:308. HOLD.** PROVED. Let v and g = ∇*_p v be square integrable, with g distributional. For almost every R, ∫ g φ p dx = ∫ v·∇φ p dx for all smooth φ; a countable dense family fixes one null set of R. For fixed exterior take φ = q/p. It is smooth and bounded, and ∇(q/p) = (q/p)s. The result is ∫ (g − s·v) q dx = 0, which is E[W_v | Z_j] = 0. The field in (3) qualifies, because ∇*_p v = f − cu is square integrable.

**(14), PLAN:310–315. HOLD.** PROVED. From f = h + cu and h = Au, r = ⟨f, h⟩ = ‖h‖² + c⟨u, Au⟩ and ⟨u, Au⟩ = E vᵀDv. The multiplier λ/(λ+c) lies in [0, 1), so 0 ≤ r ≤ S_j.

**(15), PLAN:315–321. HOLD.** PROVED. By (13), ‖W_v‖² = ‖h‖² + Σ_i E v_iᵀM_ii v_i + k. By (11) the diagonal sum is at most E vᵀDv ≤ r/c, and ‖h‖² ≤ r. The remark with max(1, 1/c) is also right.

**(16), PLAN:321–327. HOLD.** PROVED. Cauchy–Schwarz in the direct sum over j and over components gives (Σr_j)² ≤ Σ‖f_j − f_{j+1}‖² · Σ‖W_j‖². The first sum telescopes to S₀ − Sₙ. No orthogonality between different W_j is used. If the total cost is zero then every r_j is zero; my kernel statement `aggregate` includes that case.

**(5), PLAN:74–79. HOLD.** PROVED. Replace Σk_j by its positive part and multiply (16) by a/(nS₀²). The left side is naB². The right side is (1 − Sₙ/S₀)[(a + a/c)B + K], and a/c = 1/ρ.

### 3.3 Sign and scope of each force term

| Term | Sign | Where it is used | Status in P |
|---|---|---|---|
| M_ii, one link | ⪰ 0 | bounded by D_i − I in (11) | paid, for every configuration |
| k_j, different links | any sign | kept with its sign in (15) and (16) | unpaid |
| [Σ_j k_j]₊ | ≥ 0 | positive part after expectation and after the sum over j | unpaid; it is K |
| forces inside row −j | – | cancel in s | free |
| M − M°, invisible to X_{j−1} | ⪰ 0 | dropped in (17) | not charged |

### 3.4 Volume, mesh, inverses, components

- HOLD · No link number enters (5), (16), (17), (20) or (21). β enters only through D, hence through r, v and k. The mesh enters through a and n. The constants are uniform in the period.
- HOLD · Inverses. D⁻¹ exists because D ⪰ I. (A+c)⁻¹ and H^{−1/2} exist because c > 0. No inverse of A, no inverse covariance and no Poincaré constant is used.
- HOLD · Components. S, r, k and all pairings are summed over the three curls and over real and imaginary parts. D, M and M° come from the measure, so they are the same for every component.
- HOLD · Bounds used only at a finite stage (smoothness, bounded densities) enter no limit.

### 3.5 The range of K already paid, PLAN:329

HOLD. PROVED. M ⪰ 0, so 2|v_iᵀM_il v_l| ≤ v_iᵀM_ii v_i + v_lᵀM_ll v_l. In a symmetric set of ordered pairs with maximum degree d, each diagonal term is counted at most d times after the factor ½. The set therefore costs at most d·E vᵀDv ≤ d·r_j/c, which is dB/ρ after the normalization of K. If d = o(ρT), K/T changes by o(1), because the positive part is 1-Lipschitz.
- HOLD · "All pairs within a fixed number of lattice steps" qualify, since d is then a fixed number.
- HOLD · A ball of fixed physical radius need not qualify. Its degree grows like a⁻³.

## 4. The selective price: (17)–(22)

**Definition of b, PLAN:336–342. HOLD.** PROVED. Let π(y | x, R) be the law of X_{j−1} given (x, R), with j ≥ 1. Then ∇_x log π = E[∇log w | y, x, R] − ∇log p = E[s | X_{j−1} = y, x, R] = b. All time bonds and all other rows are integrated. M° ⪯ M is conditional Jensen.
- *Gauge directions.* Transform x at the vertices of row −j. Time bonds at those vertices are Haar variables that have been integrated, and the rows X_{j−1} and R do not change. So π(y | x, R) is invariant and b kills infinitesimal gauge directions at row −j. HOLD, PLAN:342. This does not use the false statement of run M, line 229, about constant gauges and whole histories; PLAN:342 says so.

**(17), PLAN:344–353. HOLD.** PROVED. By (9) one step earlier, f_j(x, R) = ∫ f_{j−1}(y, R) π(y | x, R) dy. Differentiate in x with R fixed: ∇f_j = E[f_{j−1} b | x, R]. Since E[b | x, R] = 0, f_{j−1} may be replaced by f_{j−1} − f_j. Pair with v and use Cauchy–Schwarz.
- The loss is S_{j−1} − S_j, one step earlier than in (13), as PLAN:351 says. The sum over 1 ≤ j < n telescopes to S₀ − S_{n−1}.
- For the v of (3), ⟨∇f_j, v⟩ = ⟨f_j, Au⟩ = r_j.
- No divergence term appears, because f_j itself is differentiated and v is not.

**(18)–(19), PLAN:355–368. HOLD.** PROVED. With J = D^{−1/2}∇ and H = JJ* + c, J*(JJ* + c)⁻¹J = A(A + c)⁻¹. Therefore ‖y‖² = r_j, and v_y = D^{−1/2}H⁻¹Jf = D^{−1/2}J(A + c)⁻¹f = v. For any z, ⟨∇f, v_z⟩ = ⟨y, z⟩ and E v_zᵀM°v_z = ⟨z, Gz⟩/c. Insert these in (17).

**(20), PLAN:368–375. HOLD.** PROVED. Take z = 1_{[0,Λ]}(G)y. Then ⟨y, z⟩ = ‖z‖² and ⟨z, Gz⟩ ≤ Λ‖z‖², so ‖z‖² ≤ (S_{j−1} − S_j)Λ/c. Sum over j and divide by nS₀. The same G acts on each component, and the components add.

**(21), PLAN:375–381. HOLD**, also without the 1/n. PROVED. Σ_{1≤j<n} ⟨y, Gy⟩ = cΣ E vᵀM°v ≤ cΣ_{0≤j<n} E vᵀMv, where the added term j = 0 is nonnegative. The diagonal part is at most Σr_j and the rest is at most c[Σk_j]₊. Divide by nS₀ and use c/a = ρ.

**(22), PLAN:383–389. HOLD** as a sufficient condition with V and S. PROVED. (20) with Λ = ηρT gives B·P_η ≤ ηT/(na). If m_W = 0, V and S give 𝓛B ≥ β₀ > 0 (§6). Then limsup_T limsup_t limsup* P_η ≤ η/β₀, which tends to zero with η. That contradicts (22).
- HOLD · The comparison with K. If 𝓛B > 0 and K holds, the fraction of Σr_j above the threshold is at most (B + ρK + 1/n)/(ηρTB). It vanishes along the small-price subsequences. The omitted j = 0 term is at most 1/(nB). So the limit in (22) is one.
- HOLD · The warning at PLAN:389. At bounded Λ the left side of (20) is at most Λ/(ρna), which vanishes as T grows, with or without a gap.
- OPEN · (22) on the Wilson phase. PLAN:391 says so.

## 5. The periodic control (23), PLAN:396–427

HOLD, outside the Wilson class as PLAN states. PROVED, by writing each mode as a Gaussian process on a circle instead of by the lattice recurrence.

1. *Covariance.* V(d) = (z^d + z^{2L−d})/(1 − z^{2L}) = cosh(E(P/2 − τ))/sinh(EP/2) with τ = da. Applying the precision (diagonal 1+z², neighbours −z) to V gives 1 − z² at the origin and 0 elsewhere, so w = √(1−z²)·x has covariance V.
2. *Metric.* The conditional precision of x is 1+z² and the marginal precision given R is σ⁻². So M = 1+z²−σ⁻² and D = 1+M = 2+z²−σ⁻². PLAN's three formulas hold.
3. *Spatial operator.* On the centred linear function the eigenvalue is λ = 1/(Dσ²). Here σ² = Var(w | R)/(1−z²), (1−z²)/a → 2E and σ⁻² → 0, so D → 3 and λ/a → 2E/(3·Var(w | R)).
4. *Period.* Row −j and row L are at distance P/2 − s. Their covariance cosh(Es)/sinh(EP/2) vanishes uniformly for s in [0, T], and V(0) = coth(EP/2) → 1. So λ/a → 2E/3, the multiplier tends to 2E/(2E+3ρ), and the squared prediction tends to γ²e^{−(t+2s)E}.
5. *Sum over modes.* Mode i contributes at most γ_i²V(0) ≤ γ_i² coth(½), because PE_i ≥ 1 for i ≤ ⌊P⌋. Dominated convergence gives (23). The same limits for both far rows give Sₙ/Yₙ → 1.
6. *Different links.* The coordinates are independent, so M is diagonal and K = 0.
7. *Late t.* The weights γ_i²e^{−tE_i}∫₀ᵀe^{−2sE_i}ds concentrate at E → 0, where the multiplier vanishes. So the ratio tends to 0 at each fixed T, however small the soft coefficients are. With finitely many modes the ratio is at least the smallest multiplier.

What the control shows: with K = 0 and Sₙ/Yₙ → 1, V fails exactly when arbitrarily light modes are occupied. What it does not show: anything about a gauge theory, a train or a selected phase. PLAN:402 and 429 say this.

## 6. Limits: the three tails in (7), then (8), (24), (25)

### 6.1 How the tails combine

𝓛 is a nested lower limit: star limits inside, then t, then T.
- V and S are lower bounds on **whole** tails. There are α, σ > 0 with this property: for all large T, then all large t depending on T, liminf* of the ratio exceeds α (respectively σ).
- K is needed on a **subsequence** only. For each ε there are arbitrarily large T, then arbitrarily large t, with liminf* K/T < ε.
- These are compatible. Choose T and t beyond the thresholds of V and S along the subsequence of K. No diagonal or joint limit is taken.

### 6.2 (8), PLAN:102–107. HOLD

PROVED, conditional on N.
- *Tilt.* Let m_W = 0 and ε > 0. For t > t₁, the mass of e^{−tE}dν above ε is at most e^{−(t−t₁)ε}C(t₁), and C(t) ≥ e^{−tε/2}ν([0, ε/2]) with ν([0, ε/2]) > 0. So the tilted law concentrates at zero and C(t+2T)/C(t) → 1 for fixed T.
- *Lower bound on B.* S_j does not increase, by (9), so F ≥ Sₙ/S₀ = (Sₙ/Yₙ)(Yₙ/S₀). Also B = (Σr_j/ΣS_j)·F. Hence V and S give 𝓛B > 0.
- *Price.* (5) gives K/T ≥ (na/T)B² − (a + 1/ρ)B/T. With B ≤ 1, a → 0 and na/T → 1 this is (8). Taking t → ∞ and then T → ∞ gives 𝓛(K/T) ≥ (𝓛B)² > 0, against K.

So V, K and S on one tuple give m_W > 0, and then m_phys ≥ m_W/2 > 0. No bound on how slowly energies approach zero is used. No number for the mass results. Both facts are stated at PLAN:107.

- HOLD · The slack remark, PLAN:109, is sufficient as stated: with p the product of the two fractions, p²T → ∞ and K/T = o(p²) contradict (8).
- HOLD · PLAN:109 makes no strict-weakening claim about (7).

### 6.3 One duration, (24)–(25), PLAN:432–453. HOLD

PROVED, conditional on N.
- *Root.* 𝒫(x) = (v² + v/(ρT))x² + (k − v/(ρT))x − k, with v = v_*, k = k_*. The leading coefficient is positive, 𝒫(0) = −k ≤ 0 and 𝒫(1) = v² > 0. If k > 0 the product of the roots is negative, so there is one positive root, in (0, 1). If k = 0 it is 1/(1+ρTv).
- *Reading.* At fixed T, C(t+2T)/C(t) → e^{−2Tm_W}. This is the tilt argument applied to E − m_W. Put x = s_* e^{−2Tm_W}. The nested lower limits of Sₙ/S₀ and B are at least x and v_*x.
- *Limit point.* (B, Sₙ/S₀) lies in a compact square. Follow the small-price subsequence at each level while keeping the eventual lower bounds. Some limit b ≥ v_*x satisfies b² ≤ (1−x)(k_* + b/(ρT)). Only 1 − Sₙ/S₀ ≤ 1 − x is used, not equality.
- *Conclusion.* The nonnegative solutions b form an interval starting at 0, so v_*x is a solution and 𝒫(x) ≤ 0. Hence x ≤ x_*, m_W ≥ (1/2T)·log(s_*/x_*), and the detector halves this. It is positive exactly when 𝒫(s_*) > 0.
- HOLD · PLAN:111–115 is the same condition. PLAN:453: at s_* = 1, 𝒫(1) = v_*² > 0, so any finite k_* works.
- HOLD · The three numbers must hold at one common T and ρ and on one tuple, with t → ∞ still taken. PLAN:453 says this. Bounds at different durations do not combine.

The algebra of the last two steps is kernel-checked for rational inputs (§9, `interval`, `one_duration`).

## 7. The three trials

### 7.1 Product law

- HOLD · PLAN:255. On d independent spheres with signal ∏x_i¹ the eigenvalue is 3d, and ‖h‖² + c‖∇u‖² = λ/(λ+c)·‖f‖² = r. The cost has no factor d.
- *Mine, with time coupling.* PLAN's product test has β = 0, so nothing passes between rows. I took d independent Gaussian chains with one-step factor z, infinite period and the multiplicative signal. Then S_j ∝ z^{2dj}, D = 1+2z², K = 0, and the one-row bound r² ≤ loss·‖W‖² becomes, for every c,

  1 − z^{2d} ≥ d(1−z²) / (d(1−z²) + 2z²).

  With y = z² this is y^{d−1}(d − (d−2)y) ≤ 2. The left side increases in y and equals 2 at y = 1, so it holds for every d and is asymptotically sharp up to a factor 2 for slow chains. No factor d is lost or gained.

### 7.2 Collective force

- HOLD · PLAN:257. At the equators the joint term is 81, the diagonal allowance 72 and the full allowance 144. My kernel file derives these from the two-point posterior of the sign. Equality occurs at eight links.
- HOLD · Its scope. It is a pointwise statement about dropping the joint term. It says nothing about an integrated cost for the v of (3).
- *Mine, integrated.* Take N coordinates whose collective mode has stiffness gN and one-step factor z, with the other modes independent between rows. Then D = 1+2gz² does not depend on N, and r²/‖W‖² = S(1−z²)/(1+z²) while the loss is S(1−z²). So the one-row bound holds for every N, within a factor 2 of equality. Without the different-link term it fails as soon as N > 2 + 1/(gz²).

| N (z = 31/32, c = 1/8, n = 12, g = 1; exact rationals) | left of (5) | right of (5) | right without K |
|---|---|---|---|
| 1 | 0.0167 | 0.0633 | 0.0633 |
| 16 | 0.4198 | 1.0561 | 0.3174, violated |
| 256 | 0.7480 | 1.8221 | 0.4236, violated |

  At one-step energy 10⁻⁴, c = 0.01, n = 200 and N = 10⁴ (floating point) the V ratio is 0.985, Sₙ/S₀ = 0.961 and K/T = 47.6. In this Gaussian class V and S hold at arbitrarily small energy and only K fails. **K cannot be treated as a formality.**

### 7.3 Information available only jointly at two boundaries

*Mine, exact.* A ring X₀–M–F–R–X₋ₙ of two-bit rows with strictly positive weights (agreement 9 : 1), and Q = (−1)^{σ+τ} at row M. X₋ₙ sees only σ, and F (row L−n) sees only τ. The values are S₀ = 256/625, Yₙ = 4096/15625, Sₙ = 0, and each single boundary predicts 0 (kernel-checked, §9).
- So (6) and P do not imply S. The far row alone may predict nothing while all of Yₙ is joint information. PLAN:90 and 199 say exactly this.
- The chain is not homogeneous in time, so it is a logic test, not a counterexample to S.

## 8. Second representations, and a numerical guide

### 8.1 Two other derivations of the key claims

**Dual form of (13)–(16).** PROVED. The best prediction of f_j from Z_j is at least as good as the one from (X_{j+1}, R). So

loss_j = ‖f_j − f_{j+1}‖² ≥ E Var(f_j | Z_j) = sup { 2E[f_j W] − E W² : E[W | Z_j] = 0 }.

W = τW_v is admissible for every real τ, which gives 2τr_j − τ²‖W_v‖² ≤ loss_j. Optimizing over τ gives the one-row bound, zero cost included. Choosing one τ for all rows gives (16). This route needs neither f_{j+1} explicitly nor Cauchy–Schwarz over rows.

**Kernel form of (9) and (17).** PROVED. Integrate the time bonds and let 𝖳(x, y) be the resulting one-step kernel, with 𝖭_j = 𝖳^{L+j} and 𝖮_j = 𝖳^{L−j}. The law of (X_j, R) is proportional to 𝖭_j(x, R)·𝖮_j(x, R), and f_j = (𝖳^j Q̂)(x, R)/𝖭_j(x, R), where Q̂ is the kernel of the marked arc from row 0 to row L.
- (9) is the associativity 𝖳·𝖳^j = 𝖳^{j+1}.
- π(y | x, R) = 𝖳(x, y)𝖭_{j−1}(y, R)/𝖭_j(x, R), so b = ∇_x log 𝖳(x, y) minus its mean. The outer factor 𝖮_j cancels. This shows directly why (17) charges only the inner neighbour.

### 8.2 Numerical guide

GUIDE only; no number here is a proof step. The models and failure criteria F1–F5 were written before the runs (`PREREGISTRATION.txt`). Added later, so not preregistered: the random Gaussian couplings, the 12-link SU(2) run, the 50-digit recomputation, the ordered limits for (23), and the runs of §15. The data path differs from PLAN's. In the U(1) runs M is computed from the temporal plaquette angles themselves and then compared with the Hessian formulas (10) and (12). Residuals are relative to each row and each far value.

| Model | Worst residual of the identities | Result for the inequalities |
|---|---|---|
| U(1), one plaquette, β = 1.5, 4, 8, and two runs with slow modes | (10), (12): 3e-12 at β = 1.5, 2e-11 at 4 (1.5e-9 on the coarser grid), 3e-11 in the slow runs, 2e-7 at 8 (6e-6 on the coarser grid); (13) ≤ 3e-11; (17) ≤ 2e-12 (2e-9 on the coarser grid at β = 4), but 3e-6 at β = 8 (8e-5 on the coarser grid); (19) ≤ 2e-7, but see below for β = 8 | (5), (11), (15), (16), (17), (20), (21) hold in every run |
| U(1), two plaquettes sharing a link, 7 links | (12): 3e-8 → 5e-11 and (17): 9e-7 → 2e-9 under refinement | the same inequalities hold; (19) and (20) were run on the coarser grid only |
| SU(2), one plaquette, 4 or 12 links, up to β_t = 40 | (9), (13), (17) ≤ 2.3e-12 | (5), (16), (17), (21) and the one-row bound hold; (11) in the radial direction, with min(D − 1 − M) = 2.35 to 2.93; (18)–(20) were not run for SU(2) |
| Gaussian rows, exact rationals, 12 random cases, non-symmetric couplings, two-component marks | exact | no violation of (5), (6), (9)–(17), (21) |
| (23), mesh limit first (first-order extrapolation), then P = 960 | – | 0.16995, 0.05464, 0.04592 against 0.16991, 0.05460, 0.04587 at (t, T) = (2, 1), (10, 1), (10, 4) |

Readings:
- The single-row bound is close to sharp. loss·‖W‖²/r² lies between 1.03 and 2.03 over the 66 U(1) rows and between 1.12 and 1.96 over the 50 SU(2) rows.
- Example of (5) and of the summed (17): SU(2), β_t = 40: 0.0256 ≤ 0.2133 and 0.0372 ≤ 0.0398.
- k_j was negative in all 116 gauge rows, well above rounding: k_j/‖W_j‖² lies between −0.21 and −0.024 in the U(1) rows (`u1-ksign.log`), and k_j divided by the same-link term lies between −0.19 and −0.009 in the SU(2) rows. This is **not** a hint for K. These systems have one or two plaquettes, and §7.2 gives exact positive cases.
- The right side of (23) falls 0.216, 0.055, 0.0065, 0.0007 at t = 1, 10, 100, 1000. Three modes alone stay above 0.1818.

**Criterion F1 was met once and then resolved.** At β = 8 the residual of (19) was 0.21 on the 81-point grid and 0.82 on the 101-point grid, so refinement made it worse. The discretized H has norm about 10¹³ there. I recomputed (18)–(20) with separate code, with H^{−1/2} from its own diagonalization and r from a direct solve. At 50 digits the residuals of (19) are below 3e-37 on three grids; the same code at 16 digits gives up to 3e-3. The largest ratio in (20) is 0.0295 in both. The grid error of (17) falls 6e-3, 3e-4, 1e-5 on 41, 61 and 81 points. The failure was rounding, not (19) (`spectral-hp.log`). Criteria F2 to F5 were not met.

**Other failures.** The first U(1) runs at β ≥ 4 overflowed and stopped; I normalized the kernel and did not keep those logs. My first residuals were scaled by S₀, which can hide errors in later rows. All gauge runs were repeated with relative residuals; the old logs are in `absolute/`. The first collective scan used a ring too short for its energy (`gauss-D2.log`) and was repeated on a long ring (`gauss-D3.log`). My first right sides for (23) stopped at 4000 modes (`ring-E.log`), which shifted the fourth digit; the table uses 10⁶ modes (`ring-E-limits.log`).

## 9. Exact finite work in the Lean 4.36.0 kernel

**The author's files.** Price.lean and Circle.lean were rerun: exit 0, output identical to lean-01.log and lean-04.log. The scope stated at PLAN:458 is accurate. In particular `Price.incidence` checks only the arithmetic 2·(4−2)+2 = 6, not the geometry, and `Circle.aggregate` assumes positive total cost. PLAN says both. lean-02.log and lean-03.log are the two disclosed failed Circle attempts.

**My files**, written independently. Each was run alone (`-j1 -M 4000`), with no other lean process and 65 percent of memory free (`lean-preflight.log`). No `sorry`, no `native_decide`.

| File | What the kernel checked |
|---|---|
| CheckA | On the 3⁴ torus, by enumerating all 486 plaquettes: each of the three spatial links at the origin lies in exactly four spatial and two temporal plaquettes. Every plaquette has four distinct edges. Spatial plaquettes stay in one row; temporal ones use one spatial link in each of two adjacent rows and two bonds of the lower row. |
| CheckB | Quaternion identities behind (11): the second derivative along a unit circle is minus the coordinate, the trace is a scalar product for a link or its inverse, and staples are unit. Also the sign test 162 > 144 with 162 ≤ 144+144 and equality at eight links, all in doubled units. |
| CheckC | One periodic Gaussian system with a collective force (ring of 12, N = 64, z = 4/5, c = 1, n = 2) from its full covariance: the covariance column, regressions, telescoping (9), the force covariance against (10), (14), the one-row bounds (13) and (17), and (5). (5) becomes false when K is dropped. |
| CheckD | For any finite list of rows with rational data: (Σr)² ≤ (Σloss)(Σcost), zero cost included. The interval property and the implication 𝒫(s) > 0 ⇒ x < s behind (24)–(25). |
| CheckE | The ring of §7.3: S₀, Yₙ, Sₙ and the two single predictions. |

Axiom output, verbatim:

~~~text
'CheckA.spatial_incidence' does not depend on any axioms
'CheckA.temporal_incidence' does not depend on any axioms
'CheckA.distinct_edges' does not depend on any axioms
'CheckA.slices' does not depend on any axioms
'CheckB.second_derivative' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckB.trace_is_dot' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckB.norm_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckB.sign_test' does not depend on any axioms
'CheckC.column' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckC.normal' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckC.telescoping' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckC.hessian' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckC.price' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckC.collective' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckD.sq_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckD.pairStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckD.sums_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckD.aggregate' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckD.interval' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckD.one_duration' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckE.s0' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckE.yn' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckE.sn' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckE.singles' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**Not kernel-checked, by the author or by me:** differentiation, the measure identities, the operator constructions, the real-variable inequalities and limits, the general-lattice geometry (only 3⁴ was enumerated), the November imports, and any statement about a gap. Sections 2–6 are written arguments.

**Failed attempts on file** (`failed/`). A first combined file ran out of kernel memory. Two first versions of CheckD had a wrong lemma call and a missing hypothesis, 0 ≤ 1/(ρT). None is used.

## 10. Citations

I opened each cited location in the staged record.

- HOLD · Checks quoted by PLAN: next-plan-2524-astra63-check.md:253–312; plan-2524-D-astra63-check.md:249–264, 458; plan-2533-H-astra63-check.md:635; plan-2533-M-astra63-check.md:355 (including the partial failure at run M, line 229); plan-2533-J-astra63-check.md:600 (Fable 5.2, with its hypotheses).
- HOLD · Competing lines at PLAN:141: plan-A…check.md:251, plan-B…check.md:756, plan-F-reopened…check.md:444, plan-2514-repair-T-fable-check.md:207–225, plan-2524-I…check.md:592, prior/openai-dec-methods-astra63-check.md:474. PLAN uses them for ranking only.
- HOLD · Records at PLAN:139–140: gap-solve34-check-opus.md:37–38, 73; gap-solve35-check-opus.md:297; prior/arxiv-scan-2026-12-21-astra63.md:413–441; FINISH.md:73, 2603, 2604. The figures 2^2800, 0.816009490, 0.8165, D ≥ 10⁹ and 19/20 are quoted correctly and are not combined.
- HOLD · "No repair of those lines is earned", PLAN:134, matches FINISH.md:2649, 2650 and 2652.
- HOLD · opus56-attempt.md, opus56-largen-attack.md and sources150i.md are labelled unchecked by PLAN, correctly.
- NOT VERIFIED · arXiv:2612.30552. I did not open the paper. The lane's scan of 2026-12-21 cites it at lines 9, 43 and 51. PLAN uses it only for ranking.

## 11. Are V, K and S fresh assignments?

HOLD at their exact scope. This compares assignments on file; it is not a novelty verdict. A text search of the library found no earlier target of the form V, K or S.

| Earlier attempt | What it asked for | Specific difference |
|---|---|---|
| Row 1298, gap-solve34-astra62.md:19–63, divergence bound | A bound on a stationary three-row chain. It pays derivatives of the testing field or restricts the field. | P uses the actual periodic pair law at one far row, has no derivative cost, and lets v depend on the whole row and on R. |
| Row 1298, :425–456, inverse covariance test | A Poincaré constant over **all** gauge-invariant functions, with the inverse of the full force covariance | V weighs one prepared vector in a diagonal metric. No constant over a function space, no inverse covariance. |
| Row 931, Theorem V (gap-direction-check-astra.md:60–88) | Worst-case static constant times a supremum of force covariance | V and K are averages over the actual law, for one signal. |
| Rows 941, 947, 968: (FC), (GC), (LSI-J-seed) | Contraction or log-Sobolev bounds for all functions on a seed box at β 2.3–2.6 | V, K and S have no box, no fixed bare β and no seed as consumer. |
| Row 1315 | A gap of a cap/base comparison chain | No comparison chain is used. |
| Resampling criterion of the 2026-12-21 scan, :413–441 | A gap for resampling boxes | Not an input. Only the advice to keep signed cross terms is used. |
| Run M, rows 2543–2544 | A gain from spatially displaced marks with bounded waits | No displacement and no waits. |
| Run H, rows 2540 and 2542 | A bound on the angular cost of the curl | A different quantity, with no conditional law of a row. |
| Run D, plan-2524-D-astra63.md:260–270, display (14) | The rate d. It names the far gain D_f = S_Y − S_O. | At T = t/2, Sₙ/Yₙ = 1 − D_f/S_Y. D set no target for this ratio. Record the link; it is not a second round of D. |

- Row 2337: the gates apply and are met (§12). Row 2340: PLAN is the plan ordered by row 2545, not a committee phase. Row 2491: one check, which is this one. Row 2544: the previous allocation is exhausted and asks for a new decision. Row 2545: no dispatch before this check.
- Owner's brief, BRIEF-2545.txt:31 and 57–60: changes to working habits are allowed, no base replay, no small bare-coupling increments, and run texts say what and why. V, K and S comply.
- V, K and S are first attempts. P has used its own slot. The counts of J, H, M, D, R, T and the other earlier lines stay as recorded.

## 12. Gates, counting, release, strict weakening

| Rule | Application in PLAN | Verdict |
|---|---|---|
| G1′ (cmteq-owner-decisions-neon.md:66) | V names its mechanism and says where Maxwell, weak four-dimensional U(1), coexistence and a hidden spectator should fail. P, K and S name the interface gap they close. R inherits its original's header. | HOLD |
| G2 (:67) | None is a named restatement (low block, (BI), H4, cylinder tail), a seed attack or a trace sandwich. | HOLD |
| G2, "stronger than target in a comparator" | No **checked** comparator is on file for V. My N1 (§15) bears on it, but it is unchecked and may not be used. | OPEN, does not block |
| G3 (:68) | ρ is a unit. No physical side or onset is assumed. | HOLD |
| One proof brief per wave (:69) | One author at a time. | HOLD |
| 13(a), 13(b) | One named inequality each, at a named scale. A cheap test with preset criteria comes first. | HOLD |
| 13(c), two rounds | PLAN:235 keeps two rounds as a ceiling, with "a checked usable lemma" where the rule says "a proved lemma at a named coupling in the band". | HOLD as a permitted change; record it |
| 13(d), r8:49–50 | PLAN:234 asks for the forward implication, separation in the same class, and the restored consumer. PLAN claims no strict weakening. | HOLD |
| 13(g), K1–K4 | The labels agree with the rule. The packet has at most one repair. | HOLD with the reading in point 2 below |
| 12(e), GUIDE row first | Replaced by a preregistered test inside each run. | HOLD as a permitted change; record it |
| 12(f), 12(g), 12(h) | About one fifth on obstructions, a check for every negative result, direction of each guide stated. | HOLD |
| 14(a)–(d), row 2491 | One non-author check per adverse use, pinned scope, reopening in registry order. | HOLD |

**What P earns.** P is credited at its scope: a proved finite inequality with a named consumer (r8:53–54). It is not progress on the crux under 13(d), because V, K and S are all open and none is shown weaker than the gap. PLAN:234 and 488 say this.

**Adverse uses I tested.**
- The common-force test, PLAN:257. HOLD for rejecting any argument that drops the joint term on single-link information alone. It is no evidence against K.
- (20) against demanding a macroscopic share of nS₀ at bounded G, PLAN:389. HOLD.
- (23) as a control. HOLD for rejecting a proof of V that would apply unchanged to independent Gaussian modes. It rejects nothing about gauge theories.
- PLAN:136–142 ranks routes. It rejects none of them, and PLAN:142 says so.

**Points for the lead. None blocks dispatch.**
1. Record that rule 3 (PLAN:235) replaces the separate GUIDE row of 12(e) and rewords the lemma clause of 13(c), for this allocation, under BRIEF-2545.txt:31.
2. PLAN:237 awards at most one repair in the packet. That is an allocation limit. Under 13(g) a second line with a checked K2 or K3 stays eligible and must not be recorded as closed.
3. PLAN:235 lists "J, H, M, D, R or T". Lines A, B, F and I are missing. No job targets them, so this is clerical.
4. The one-fifth cap on obstruction work is in PLAN §3, not in the run bodies. Staging PLAN with each brief is enough.
5. r8:55 and 87 still speak of two checking providers. FINISH.md:2599 set one. This matters only for a rejection under (S).
6. Add N/CutoffTrajectory:30–39 to the imports at PLAN:24, for the even time circle (§2.2).
7. Stage gap-lsivac-max.md:350–357 and 392–403, with its check gap-lsivac-check-astra.md:148–150, for the V author. V's operator is in gradient form. Row 941 reports, at GUIDE level only, that gradient-form constants can see a barrier that a single time step jumps. PLAN does not cite this. It is no objection to dispatch. It means that a failure of V of this kind would say nothing against a gap.

## 13. Claim register

| PLAN lines | Claim | Verdict | Checked in |
|---|---|---|---|
| 9, 14 | Keep the Clay target; no gap on cutoff states enters V, K or S | HOLD (ARGUED framing) | 2.1 |
| 16 | P is proved; the three estimates in (7) are open | HOLD | 3–6 |
| 20–24 | Target, SU(2) first, November statements as hypotheses only | HOLD | 2.1, 2.2 |
| 26–35 | Curls, detector, nonzero reading | HOLD, conditional | 2.5 |
| 39 | Weight, preparation, support | HOLD; add one location | 2.2 |
| 41–47 | (1), order of limits, two diametric readings, Sₙ ≤ Yₙ | HOLD, conditional | 2.3 |
| 49–55 | (2), diagonal paid, mean of D | HOLD | 3.1, 3.2 |
| 57–72 | (3), (4), effect of changing ρ | HOLD. For κ ≥ 1, λ/(λ+κc) ≥ κ⁻¹λ/(λ+c) | 3.2 |
| 74–79 | (5) | HOLD | 3.2, 8.1 |
| 84–90 | (6) and its limits | HOLD; the limit is conditional | 2.4, 7.3 |
| 92–100 | (7): V, K, S | **OPEN**, all three; quantifiers well posed | 6.1 |
| 102–107 | (8) and the conditional gap | HOLD, conditional | 6.2 |
| 109 | Slack; no strict weakening claimed | HOLD | 6.2 |
| 111–115 | One-duration summary | HOLD, conditional | 6.3 |
| 119–130 | Order, sessions, overlap, cap | HOLD | 12, 14 |
| 134 | Record of J, H, M; no repair earned | HOLD | 10 |
| 138–142 | Ranking of alternatives | HOLD as labelled (ARGUED, no rejecting force) | 10, 12 |
| 231–239 | Rules 1–7 | HOLD with points 1–5 | 12 |
| 252–257 | Tests; product; common force | HOLD | 7.1, 7.2, 9 |
| 264–290 | (9)–(12) | HOLD | 3.2, 9 |
| 292–308 | (13), domains | HOLD | 3.2 |
| 310–327 | (14)–(16) | HOLD | 3.2, 8.1 |
| 329 | Paid range of K | HOLD | 3.5 |
| 336–353 | (17), gauge directions | HOLD | 4, 8.1 |
| 355–381 | (18)–(21) | HOLD | 4 |
| 383–389 | (22) suffices with V and S; comparison with K | HOLD | 4 |
| 391 | (22), K, V, S not proved | HOLD; they are **OPEN** | – |
| 396–427 | (23) | HOLD, outside the Wilson class | 5 |
| 429 | Expected behaviour of other controls | HOLD as labelled (expectations) | 12 |
| 434–453 | (24), (25), s_* = 1, k_* = 0 | HOLD, conditional | 6.3, 9 |
| 458–486 | Scope and axioms of the author's kernel files | HOLD | 9 |
| 488–490 | Handoff and RESULT line | HOLD; accurate | – |

No claim FAILS.

## 14. Dispatch verdicts

**P. HOLD.** Usable as a cleared dependency at its exact scope: (5), (6) and (9)–(21) on the finite periodic SU(2) Wilson law, (23) as a Gaussian control, and (8), (22), (24)–(25) as implications conditional on N.

**V. HOLD, cleared as written.** The target is well posed and open, and it is the right first job.
- A proof of V is an input. It gives a gap only together with K (or (22), or the finite price of (24)) and S on the same tuple.
- A refutation on one witness removes that witness. A refutation on every matched witness is K1 for V and ends (7) and (24)–(25) in this metric. It would not be evidence against a gap, because no one has proved that a gap implies V. The brief does not say otherwise.
- A lower bound that vanishes at late t, or that shrinks with the bare coupling, does not count. The brief and PLAN:100 say so.

**K. HOLD, cleared as written.** Open and not a formality (§7.2).
- Bounds on k_j of either sign may be used, but only the positive part after the sum over j counts.
- A refutation of K leaves (22) and a finite price at one duration available.
- K alone does not exclude radiation. The brief says so.

**S. HOLD, cleared as written.** Open, and not implied by (6) (§7.3).
- A positive fraction in the tails suffices. Equality is needed only for the "any finite price" option at one duration.
- A refutation of S ends the use of a far row that stays put. It leaves (5) intact.

**C. HOLD, cleared as written**, as the one check for each outside return, for Rc, and for any negative conclusion. It asks for a different derivation, exact kernel work with its scope, and a separate place for new arguments. That meets rule 14(b) as amended by row 2491.

**R. Text HOLD; not earned now.** P has no defect, so there is nothing to repair. Dispatch R only after a checked K2 or K3 that satisfies all of PLAN:237: one identified false implication, a proved surviving estimate, a precise altered claim, an author different from the original one, and then Rc.

## 15. My own arguments, UNCHECKED

Nothing in this section was used for a verdict. Each item needs its own check before any use.

**N1. V is not implied by a gap in the abstract class of (5).** ARGUED, with a GUIDE. Take one S³ link per row, weight exp(βx·y) between rows and exp(uβ(x·e)²) on a row, infinite period. There are two wells at ±e, and one time step can jump between them. The odd state then relaxes at the rate 1−z of jumps, but the gradient-form operator A sees the barrier. With ρ equal to the model's own mass (c = 1−z), r/S is:

| β | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| u = 1 | 0.315 | 0.197 | 0.128 | 0.081 | 0.052 | 0.033 | 0.021 | 0.013 |
| u = 2 | 0.181 | 0.066 | 0.018 | 0.0044 | 0.00095 | 0.00019 | | |

Here K = 0 (one link), Sₙ = Yₙ and the gap is fixed, yet the V ratio falls. Whether the matched Wilson signal ever rides on such a variable is not addressed. My first hand estimate of the rate, e^{−uβ}, was wrong. Files: `jump.c`, `jump-N1.log`. It extends the on-file remark in point 7 of §12.

**N2. An inequality for S.** ARGUED, short proof. Let Uₙ = ‖E[Q | X_n, row L−2n]‖², with Q between rows 0 and L−2n. Then **Yₙ² ≤ Sₙ·Uₙ** and Yₙ ≤ Uₙ. Proof: mirror about row −n, which exchanges row L and row L−2n. Then Yₙ = E[Q·conj(Q∘mirror)], and Q∘mirror lies in the arc (−L, −n). Given (X_n, R) the two factors are independent, so Yₙ = ⟨E[Q | X_n, R], E[Q∘mirror | X_n, R]⟩. The second vector has squared norm Uₙ. Consequence: Sₙ/Yₙ ≥ Yₙ/Uₙ, so an upper bound on Uₙ/Yₙ would give S. An exact rational test on 59 symmetric Gaussian systems found no violation. It found none in 60 non-symmetric ones either, so the test does not show that the symmetry is needed.

**N3. Where K can cost anything.** ARGUED. By (10) and the bound |vᵀ∇²log q v| ≤ 18β|v|² (gap-solve34-astra62.md:25),

E vᵀMv ≤ E vᵀ(∇²log p)v + 18β E|v|².

Suppose β E|v|² ≤ κ⁻¹ E vᵀDv on the directions used. Then the last term adds at most 18B/(κρ) to K, which is harmless as T grows. What remains is the part where log p is **convex** along v, as with several competing states of a row, or where D is much smaller than β.

**N4. The free massless field satisfies K.** ARGUED. For the flat Gaussian field log p is concave and D ≥ 1 + (2/3)β, because longitudinal modes alone contribute that much to M_ii. By N3, K ≤ 27B/ρ, so K/T → 0. Its soft transverse modes have vᵀMv ≈ 2β|v|², while M_ii ≈ 0.86β on average (lattice sum, floating point), so k > 0 there. If S also holds for that field, (8) forces V to fail there. This agrees with PLAN:429.

**N5. A weaker slack condition.** ARGUED. Keep the factor B in (5). With p the product of the V and S fractions and K/T = o(p²), p·T → ∞ already suffices. PLAN:109 asks for p√T → ∞.

**N6. A variational form of r.** ARGUED. r = min_g { ‖f − g‖² + c⁻¹ E⟨∇g, D⁻¹∇g⟩ }, attained at g = cu. So r/S is small exactly when f is close to a function with spatial energy far below ρa. This restates V and earns nothing by itself.

## 16. Process notes

- **One write outside the folder.** I wrote one small temporary file to the system temporary directory and removed it at once. Everything else is inside this folder.
- **One public web search** was made, with no private data. It did not return arXiv:2612.30552.
- My working context was condensed during the run. Afterwards I re-read PLAN in full, reopened the November declarations, gate texts, rules, contract lines and rows cited in §§2, 10, 11 and 12, reran my Lean files, and took every number in §8 from the logs.
- No subagent, no ssh, no commit, no push, no post. No repository file was edited.

## 17. Shortest safe order, and the first unpaid inequality

1. Record this check and the seven points of §12.
2. **V**, by gpt-6.3-astra. Then **1c**: Claude Fable 5.2 with text C.
3. **K**, by gpt-6.3-astra, on its original brief. It may start while 1c runs, with no unchecked V return staged. Then **2c**: Claude Opus 5.6 with text C.
4. **S**, by gpt-6.3-astra, on its original brief. It may start while 2c runs, on the same terms. Then **3c**: Claude Fable 5.2 with text C.
5. At most one **R** with **Rc**, only if earned under PLAN:237.
6. A new decision. The interrupts of PLAN:236 can bring it forward.

One author at a time. One Lean job and one heavy numerical job at a time.

**First unpaid physical inequality: V.** For one matched SU(2) witness, a fixed ρ > 0, n = ⌊T/a⌋ and the prepared predictions f_j = E[Q | X_j, R],

liminf_{T→∞} liminf_{t→∞} liminf* [ Σ_{j<n} ⟨f_j, A_j(A_j + ρa)⁻¹ f_j⟩ / Σ_{j<n} ‖f_j‖² ] > 0,

or a lower bound v_* at one duration that meets (24)–(25) together with bounds for S and K on the same tuple.

RESULT: PROVED (written proofs, rederived here): the finite periodic Wilson inequality (5) with its costs (9)–(21), the far-row bound (6), the Gaussian control (23), and, conditional on the November statements, (8), the sufficiency of (22) with V and S, and the one-duration implication (24)–(25). The Lean 4.36.0 kernel checked only finite incidence, algebra and exact examples. Dispatch: V, K, S and C HOLD as written, R HOLD as text but not earned; order V, K, S with one author at a time and one check each. What failed: no claim of PLAN. NOT PROVED, here or in PLAN: V, K, S and (22) on the matched Wilson phase. My arguments N1–N6 are unchecked and used for nothing. First unproved step: V, a positive iterated lower limit for the occupied spatial fraction in (7), or a compatible one-duration bound. No strict weakening, no endpoint moved, no mass gap proved.
