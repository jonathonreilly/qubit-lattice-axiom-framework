# Check 0 of the row 2569 plan (FINISH row 2571)

Checker: Claude Opus 5.6, maximum effort, fresh session, not the author (author: gpt-6.3-astra).
Object: `library/next-plan-2569-astra63.md` (PLAN, 587 lines, SHA-256 starting d7d80fa63fbd3ca7) with `ym4d-plan-2569/`.
Paths: L = the staged lane, B = L/library, REL = the November release's `lean` folder, N = REL/YangMills. PLAN:n is line n of PLAN.
Labels as in the process appendix. "CHECKED" without a name means checked by me here. Nothing in the release was built or replayed.

## 1. Answer

**Verdicts**

| Part | Verdict | Scope |
|---|---|---|
| Theorem (1), with (2)–(16) | **HOLD** | on the November class N, the checked row 2524 lemmas and 2533-H (23) |
| (17)–(23), separately | **HOLD** | same class; nothing in (1) depends on it |
| "F is unproved on the actual vacuum" (PLAN:152, 195, 550, 587) | **FAIL on the published run**, subject to one check of my N3 | true only of N's public statement files |
| Count of E | **HOLD as round two, the last ordinary round**, with a log line (§6.1) | a judgment on the record; the opposite reading is stated |
| Count of P | **HOLD** as round two, the last | |
| Proved new Wilson input; demonstrated strict weakening | **none** in PLAN | PLAN says so too (PLAN:66, 550, 587) |

**Which jobs can be sent**

| Job | Send? | Hypotheses it rests on | Text |
|---|---|---|---|
| E | **Yes, now** | one matched run, its own refinement, selected character and stress. Consumers: row 2529 with I₁ (checked there), and (1) with P (holds here) | unchanged; log line of §9 |
| C(E) | after E returns | – | unchanged |
| P | **Not yet.** After C(E), if E is not refuted | (1) for its use; distinct from E (§6.2) | change two sentences first (§9) |
| C(P) | after P returns | – | unchanged |
| R, C(R) | only on one designated K2 or K3 finding | rule 13(g) | unchanged; gates apply when it is filled in |
| N | may be sent once, for N3 of §7 | needed before anyone uses finite growth as a premise; E does not wait for it | unchanged |
| L | no | done | – |

**The one finding that changes a text.** PLAN tells P's author that finite growth at one spacing would be a first real payment. On the published run that growth already follows, at every spacing, from operator bounds inside the release (§7, N3). For October SU(2) the same bounds were recorded in row 2296 and checked in row 2304, which PLAN does not cite. As written, P could spend its last ordinary round on something already available. What is missing is decay at late times: the best I can derive is l(t) = O(t⁴), and P needs l(t) bounded by a power of y(t).

**What this check does not give.** No bound on y or l at late times, no gap, no endpoint, no import paid.

## 2. Theorem (1), line by line

Premises used: N's phase axioms, tensor law, continued stress with `implements` for all fields, tube and boundary (N/VacuumReconstruction.lean:35–149, StressTensor.lean:57–91, CorrelationHierarchy.lean:117–152); nonzero short-distance stress; the curved-cutoff estimate (plan-2524-D-astra63.md:115–132, check:100–108); the compact charge argument (next-plan-2524-astra63.md:320–338, check:114–146); m_phys ≥ m_W/2 (plan-2533-H-astra63.md:327–363, check:635). I re-read these at source.

**Signs and rotation. HOLD.** N/VacuumReconstruction.lean:35–40 gives T₀ⱼ = i·(Euclidean T₀ⱼ), so D = i(∂₂T₀₃ − ∂₃T₀₂) is the continued W₂₃. Under the conjugating time reflection the factor i and the single time index each give −1, so Θ₀D = +D at the mirrored point. Under Θ₁ only the factor i changes sign, so Θ₁D = −D. F_n has 2n letters, so d_n carries no sign (Lean: `reflections`). Hence c(2t) = ∫e^{−2tE}dν₂₃ ≥ 0, and with 3c = C one gets y² = Y(2t)/(3·2¹⁰) (Lean: `pair_normal`).

**Density and positivity at one character. HOLD (PLAN:243–258).** Every suffix momentum q lies in the forward cone, so e^{−τq⁰} dominates |**q**| and gives a complex neighborhood of every real spatial point. A functional that vanishes on words with all points in x₁ < 0 therefore vanishes at all spatial points, then in the ordered tube, then on real words by the boundary limit. Only the selected character's own moments are used. Reflection positivity in x₁ comes from rotating to time.

**Limits. HOLD.** Mesh, then period, then character, then derivatives at separated points, then n → ∞, then the infimum over r, then t. No step exchanges the last three. PLAN's warning about sending r to infinity at fixed n (PLAN:48, 548) is right: that order gives a lower estimate only.

**Both ends of the row, (6). HOLD (PLAN:262–275).** For a word X with all points in x₁ < 0 and the row at x₁ = r > 0, ‖AⁿX‖² = ⟨G_nF_n⟩ with G_n = (Θ₀X_n)X_n. Cauchy–Schwarz in x₁ gives ‖AⁿX‖⁴ ≤ d_n·⟨(Θ₁G_n)G_n⟩, and the last factor equals ‖e^{−2ntH}|(Θ₁X)X⟩‖² ≤ ‖|(Θ₁X)X⟩‖². The end cost is therefore independent of n.

**Root and liminf. HOLD.** A is symmetric on the invariant span of all positive-time words, so m_j = ‖A^jv‖ satisfies m_j² ≤ m_{j−1}m_{j+1}, hence m₁^{n+1} ≤ m₀ⁿm_{n+1}. With (6) the end cost enters once and disappears in the root of order 4n (Lean: `ratio`, `root_step`, `ends_cost_once`, over any ordered commutative ring). d_n has 4n letters, so the exponent 1/(4n) is right.

**All required vectors. HOLD.** A does not preserve the span of the end words, since it adds a letter at x₁ > 0. That is harmless: the powers are taken in the span of all words and the bound is needed only for v in the dense end span. If Ā is the bounded extension from there, ⟨u, AX⟩ = ⟨Āu, X⟩ for all words X, so A = Ā* everywhere. Translation removes r, and then the infimum over r may be taken. This gives (2) and y ≤ l.

**Back to compact transfers, (7)–(8). HOLD (PLAN:282–297).** P_bW(0)P_b is defined as P_be^{tH}A_te^{tH}P_b, so its norm is at most e^{2tb}‖A_t‖. This is exponential in b. No polynomial energy bound is used anywhere in §§5.4–5.9; polynomials enter only through cell counts and Lorentz matrix entries, which are kinematical. The two-letter block formula is used only for tests with compact Fourier support, and the cutoffs are removed under absolute bounds on the tested blocks.

**Charge and locality, (11). HOLD.** With v = x_ie_j − x_je_i, integrating −|x|²/2 against W_ij gives x_iT₀ⱼ − x_jT₀ᵢ. Acting on M_ac = ∂_cT₀ₐ, tensor part and derivative part together, the rotation sends W_ik(0) to W_jk(0) with coefficient +1 for all distinct i, j, k (Lean: `curl_rotation`, for arbitrary M). The orbital term vanishes at the centre. The cutoff (10) equals one near the closed causal cone, so only locality is used to remove it. Its norm is R⁵ up to a fixed factor.

**Fourier estimate (12). HOLD**, and re-derived by a different route in §4.

**Intermediate spectrum, (13). HOLD (PLAN:333–373).**
- *Up to u + λ*: 2‖g_R‖₁x(u+λ)² ≤ CR⁵x(u+λ)².
- *From there to a fixed B*: the time transfer is at least λ, so the modified test costs C_NR⁵(Rλ)^{−N}, and the blocks cost ε²e^{4δB}.
- *Above B, including nearly null transfers*: for a unit cell at (h, **k**) with D₀ = 1 + h − |**k**| take b = √(h/D₀) and U = bD₀ = √(hD₀). The cell and the exterior unit band both land below CU, because b ≤ bD₀ (Lean: `cell_boost`). The curl changes under the boost, but it expands in a basis taken from the Lorentz orbit with coefficients at most Ch^p, and each basis element costs Cεe^{C′δU} by (8). The cutoff gives e^{−c₂U}(Rh)^{−L}. Choosing 2C′δ < c₂ leaves a convergent sum. A boost to the exact rest frame is never needed.
- *Sharp bands*: enlarge the exterior by ξ < λ/2.

**Shrinking bands and iteration, (16). HOLD (PLAN:377–392).** u_{j+1} + λ_j = u_j and R_jλ_j = 2^j. R_j⁵ = 4⁵·B₀^j with B₀ = 2¹⁰, and N = 20 is exactly what cancels B₀^{2j}; N = 19 already fails at j = 1 (Lean: `charge_cost`, `tail_exact`, `tail_minimal`, `normalise`, `stays`). So B₀^jx(u_j) stays bounded and x(1/2) = 0.

**Constants. HOLD.** δ, K and s_* depend on the fixed functions g and h, the dimension and the tensor representation. The Ward normalization fixes the size of the stress. Nothing depends on the witness, t, r or the word length. The vector-dependent constant in (6) drops out in the root.

**Whole space, §5.9. HOLD.** The vanishing vacuum leg gives m_W ≥ a/2, and 2533-H (23) gives m_phys ≥ a/4 = δ/(4t), which is η = a_*/4. That step needs `implements` on every field, and the nonzero short-distance stress to exclude a vanishing curl measure.

**The four tests**

| Test | Outcome |
|---|---|
| Free radiation | y is a positive constant and l is a finite constant by scaling. P holds, E fails, no gap is claimed. Consistent with (4) |
| Invisible translating sector | a stress acting on one tensor factor cannot rotate the other, so `implements` fails and only the visible factor gets a conclusion. With the full stress, a gapless factor keeps l ≥ κ |
| Very thin soft weight, density e^{−1/s} | E holds with no gap. Then (4) forces l ≥ κ at every spacing, so P must fail. E alone is not enough |
| Rare high moments | value M with probability p: the pair gives M√p and the 4n-th root tends to M. PLAN uses l only as an upper control, never a finite moment, so the direction is right |

## 3. Distinct verdict on (17)–(23): HOLD

- **Split (19).** U = (1−m)U + mV + m(U−V) is an identity.
- **Multiplier deformation, (20).** Shifting the frequency by iσH_E along x costs at most Ce^{Cσ²H_E}(1+H_E) in the error function, because its argument moves by O(σH_E^{1/2}). The wave gains e^{−σH_E|x|}. For |x| ≥ ρ and σ small in terms of ρ the gain wins, uniformly in E ≥ 1, since H_E ≥ E. The fourth root in the denominator is what makes this work. Nothing is claimed at x = 0. Numerical guide: §4.
- **Causal cutoff, (21).** The commutator is supported in |**z**| ≤ |z₀|, where χ = 1. With d = 8 the kernel argument stays at least c√(1+z₀²) from the origin.
- **(22).** Same contour as (12), now with the gain e^{−c₀EH₀} from (20). It absorbs the growth allowed by k ≤ w + C₀E.
- **Spacelike product, (18).** Low cells: polynomial times e^{CδE}. High cells: D₁ = E + h − |**k**|, U₁ = √(hD₁), and the exterior costs E√(h/D₁) ≤ U₁ because E ≤ D₁.
- **Simultaneous Euclidean pair (PLAN:491–508).** For v > C₁ + 2 the sum over unit energy intervals converges. The identification with the word at equal imaginary times goes through the one-variable boundary value at distinct spatial points. It is needed and it is done.
- **From one pair to all n.** d_n = ‖BⁿΩ‖² ≤ ‖B‖^{2n} for a bounded operator B. That is where exponential growth comes from. It does **not** come from the fixed-order bounds: N/VacuumReconstruction.lean:119–124 chooses its constants after n and the label list, and PLAN says so (PLAN:546).
- **(23), forward.** F and a gap give p(s) ≤ 3p(s₀)e^{−m(s−s₀)}. With (17), l decays exponentially, while y(t) ≥ c_bt⁵e^{−bt}. Any α with αb < m/L gives P, and E follows from the gap.
- **(23), backward.** E and P make l small at some t; l small at one t gives F and, by (1), a gap.
- **(24).** HOLD; it uses only (3) and the block form of A_t.

**If only this part failed**, these would remain: (1)–(16), (24), the use of E and P as sufficient inputs, and all of E's text. Lost would be the statement that E and P cost exactly F beyond a gap, the fixed aspect ratio (PLAN:531), and the proof that a gap together with F implies P.

## 4. Second derivation of the decisive estimate (12)

**PROVED (mine; complete proof here; not checked by another model).** For p = 1, R ≥ 1 and |**λ**| ≤ |λ₀| + C₀, and for every derivative order j,

|∂^jĝ_R(λ)| ≤ C_jR^{5+j} exp(−c[w^{2/3} + √(w(w−k)₊)]), with w = |λ₀| and k = |**λ**|.

This implies (12), because √((1+w)(1+(w−k)₊)) ≤ 3 + 3w^{2/3} + √(w(w−k)₊). PLAN allows p = 1 (PLAN:314). The source proof shifts the time contour ball by ball. This one deforms a different variable, after both Gaussian integrals are done exactly.

1. *Formula.* ĝ_R(λ) = R⁵ĝ₁(Rλ). Put Ω = Rw, K = Rk and Θ̃(ζ) = ζ⁻¹∫h(v)e^{ζv²}dv. Writing the step 1_{|**z**|²−s² ≤ v²} as a Laplace integral on Re ζ = 1/2 gives
 ĝ₁ = −(1/(2√π))·(1/2πi)∫dζ Θ̃(ζ)(π/(1−ζ))^{1/2}(π/ζ)^{3/2}(3/(2ζ) − K²/(4ζ²)) e^{−N}, N = Ω²/(4(1−ζ)) + K²/(4ζ).
2. *Contour.* Move to ζ = 1/2 − β|η|/R + iη with a fixed β ≤ 1/4. No singularity is crossed, since ζ = 0 and 1 are real and the contour meets the real axis only at 1/2. Repeated integration by parts in v gives |Θ̃| ≤ C_M(1+|ζ|)^{−M}e^{min(Re ζ, 0)} on the contour, for every M. Put θ = |η|/R.
3. *Where Re ζ = −a ≤ 0.* Here θ ≥ 1/(2β), |η| ≥ 2 and 4a ≤ |η|. Then
 Re N = (Ω²/4)·(η²−a−a²)/[((1+a)²+η²)(a²+η²)] + ((Ω²−K²)/4)·a/(a²+η²),
 and the first fraction is at least 3/(16η²) (Lean: `laplace`, `laplace_bound`). If k > w, the second term is at least −w²/(64θ²) − C(C₀). So Re N + a ≥ w²/(32θ²) + βθ − C, which is at least cw^{2/3} − C.
4. *Inside the cone.* If w ≥ k the second term is at least w(w−k)a/(5θ²). For θ ≥ 1/β one has a ≥ βθ/2, and with βθ/2 this gives c√(w(w−k)). For smaller θ, w²/(32θ²) ≥ β²w²/32 already suffices.
5. *Where 0 ≤ Re ζ ≤ 1/2.* Re N ≥ R²w²/(8(1+R²θ²)) ≥ w²/(8(1+θ²)) ≥ c_βw².
6. *Prefactors.* The factor K²/(1+η²) is paid by K²Re ζ/(4|ζ|²) for θ ≤ 1/(4β), and is at most C(w+C₀)²/θ² otherwise, which half the exponent absorbs. Each λ-derivative costs R times factors of the same kind. Everything is uniform in R ≥ 1. ∎

**Numerical comparison (floating point; a guide, not a proof step).** `guideA.c` computes ĝ₁ from the source's time contour and from step 1. The 85 points with |ĝ₁| > 10⁻¹³ (R = 1, 2, 4, 8; w ≤ 40) agree to 5.8·10⁻⁶. The fail line was fixed first: on k = w+1 the envelope must fall by at least the factor 0.7345 between w = 10 and 40. The ratios were 1.1·10⁻⁴, 2.7·10⁻⁶, 1.6·10⁻⁶ and 2.6·10⁻⁸ for R = 1, 2, 4, 8. In `guideA2.log` the local rate in √((1+w)(1+(w−k)₊)) stays above 1.7 for w ≤ 80 and does not drop as R grows. For (20), `guideB.c` gives the kernel in four directions for E = 1, 2, 4, 8; two contours agree to 8·10⁻⁹ and its preset fail line is not reached either.

## 5. What the Lean code checks

**CHECKED in the Lean 4.36.0 kernel.** The author's `Rows.lean` and `Iteration.lean` (SHA-256 4bddaecd…, 6e56d2f2…) exit 0 on copies here, with the axiom lists printed in PLAN:566–582. They check integer and natural-number identities, boost and contour algebra in a commutative ring, and that an abstract sequence obeying the normalized recurrence is zero under an explicit divergence premise. They check no Hilbert space statement, continuation, spectral claim, Fourier estimate or physical inequality, and not the recurrence itself. PLAN says this correctly (PLAN:563).

My file `check-2571/Check2571.lean` has its own statements. New relative to the author's: the end-cost step (`ratio`, `root_step`, `ends_cost_once`), the curl rotation for all index triples, the reflection signs, and the two algebra lemmas of §4. It is algebra only, with the same limits. No `sorry`, no `native_decide`. Output (linter warnings omitted, full text in `check2571-1.log`):

~~~text
'Check2571.reflections' depends on axioms: [propext]
'Check2571.curl_rotation' depends on axioms: [propext]
'Check2571.cancel_pos' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2571.pow_nonneg'' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2571.mul_le_mul'' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2571.ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2571.root_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2571.ends_cost_once' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2571.radius' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2571.cell_boost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2571.normalise' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2571.stays' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2571.laplace' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2571.laplace_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2571.pair_normal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2571.tail_exact' depends on axioms: [propext, Quot.sound]
'Check2571.tail_minimal' does not depend on any axioms
'Check2571.charge_cost' depends on axioms: [propext, Quot.sound]
~~~

## 6. Choice, count, gates and adverse uses

### 6.1 E: round two of the late dip, and the last ordinary round

- Row 2528 asked for D and left the isolated dip, which is E, open (FINISH:2636). Row 2529 records "D round one, so no K4" (FINISH:2637). PLAN:193 counts E as round two at most.
- **PLAN does not mention a later charge.** Plan 2533 rule 5: "If M is counted with D, it gets at most D's remaining round" (next-plan-2533-astra63.md:258). Check 2544 then found overlap with D and charged D's round to M: "That makes two rounds" and K4 (plan-2533-M-astra63-check.md:236–244; FINISH:2652).
- **Two readings.** (a) The charge limits M only. (b) D and M are one line with both rounds used, and E would be a third.
- **My verdict is (a).** The check drew its consequence for M alone, "no further ordinary M run", and row 2544 says "Ordinary attempts on M end". E and M are different inequalities: spectral density min(s,1)ds makes C(t) fall like t⁻¹², so E holds while the loss per doubling tends to the constant 12 log 2 and M fails (next-plan-2533-astra63-check.md:82, re-derived). Reading (b) would count each of the two runs twice.
- **This is a judgment, and E's clearance rests on it.** If the lead adopts (b), PLAN:193 requires holding E for a decision.
- **A second omission, which does not stop E.** Rows 2216 and 2322 were two rounds on "local stress at large separation", parked by row 2337 Q2 "for current models" (cmteq-owner-decisions-neon.md:22–29, 80). That was 2026-12-07; gpt-6.3-astra came online on 2026-12-11 (FINISH:2545). The stated reason, "no gap consumer", no longer applies. Run D was cleared and sent after that decision (next-plan-2524-astra63-check.md:541, 554; row 2528). The older target was stronger: row 2322's input ∫(dρ₀+dρ₂)/s < ∞ implies E by dominated convergence, and dρ₂ = ds/log(1/s) near zero satisfies E without it.

### 6.2 P: round two of repeated insertions, and the last

PLAN's §5 is round one. P is a different question from E: Maxwell satisfies P and not E, and the thin density e^{−1/s} satisfies E and then must violate P by (4). Rows 2296 and 2304 bound words with many insertions using short-distance constants. They are not attempts at P, but they settle F.

### 6.3 Repair

One R and C(R), only on a designated K2 or K3 finding, by a different model from the author: this matches rule 13(g) (FINISH:70). Opus 5.6 repairing an Astra result qualifies. An open result or a K1 earns none.

### 6.4 Gates and rules

| Item | E | P |
|---|---|---|
| G1′: Maxwell, weak U(1), coexistence, hidden spectator named | pass | pass |
| G2: no blocked quantity; not stronger than the target | pass, a gap implies E | pass: a gap with F implies P, as PLAN discloses, and no gapped comparator without F is on file |
| G3: no fixed physical size | pass | pass |
| One proof brief per wave | met | met |
| 13(a) one inequality with its range; 13(c) kill rule | met | met |
| 12(e), 13(b): criterion fixed in advance; 12(f): 20 percent cap | control named, but no fixed criterion and no cap | same |

The earlier texts J, H and M carried the last line's items (next-plan-2533-astra63.md:191, 207, 223). They belong in the logistics footer; the texts can stay as they are. The gates can defer a job, not close a route (next-plan-2524-astra63-check.md:471–479).

### 6.5 Adverse uses

- The table of alternatives (PLAN:79–83) makes scheduling choices and closes nothing. The cited checks support it at the stated scopes.
- PLAN:82 passes over row 2514 because Q is "absent from the reconstruction statement". That is true of the public statement. On the published run the polynomial band bound in Q item 1 (next-plan-2514-astra63.md:350) does follow from the release's operators (§7, N3). Closability, affiliation with a local net and cyclicity are still missing, so the choice stands.
- "No repair of S" and "no renewal of the three-point or attenuation windows" agree with the ends recorded at FINISH:2635, 2652 and 2676. Row 2568 found no K1, no K2 and no eligible repair.
- The rare-moment control (PLAN:216) only forbids an inference from low moments. Its scope is right.
- Nothing in PLAN uses an adverse test to end a line. Contract r8:55 still asks for two providers before such a use, while row 2491 set one check (FINISH:2599). Which one governs is recorded as open (next-plan-2524-astra63-check.md:764–765) and does not matter here.

### 6.6 Owner instructions and recent rows

Consistent with rows 2337 Q5, 2340 and 2491. Rows 2564–2568 used up their allocation, so a new plan was due. None of row 2570's three free runs has a return in the staged record. If one brings a crux result, PLAN:198 (rule 7) and row 2340 call for a new decision before the next job goes out.

### 6.7 Which mathematical premises of the schedule hold

| Premise | Holds? |
|---|---|
| E and P together give a gap | yes, by (1) |
| E has a consumer without (1) | yes, with I₁ (row 2529) |
| E and P test different things | yes (§6.2) |
| Finite growth at one spacing would be a payment | **no** on the published run |
| P may cost more than a gap | in general by exactly F, by (23). On the published run F is available (N3, unchecked), so there P given E has exactly the strength of the gap. P is not the easier half, which supports sending E first |

## 7. My own new arguments, isolated

None of these is used in the verdicts of §§2–3. None has been checked by another model.

**N1.** The second derivation in §4. Use: confirmation of (12) only.

**N2. Why the bands must shrink. PROVED.** An inequality F(Ls) ≤ CF(s)² for all s, with CF(s₀) < 1, gives only F(Lⁿs₀) ≤ C⁻¹(CF(s₀))^{2ⁿ}. For L > 2 the function F(s) = C⁻¹exp(−s^κ), κ = log 2/log L < 1, satisfies it with equality. So a one-step quadratic bound at a fixed ratio does not exclude thin spectrum near zero. PLAN's shrinking bands do. Use: explanation only.

**N3. F holds at every spacing on the published run. PROVED from the release's lemmas, which are CITED (read, not built).**

*Statement.* Take the hierarchy that `publishedRun` returns for any increasing period sequence, and any of its characters. There are C > 0 and an integer A, depending on the group and the run but not on t, r, n or the character, with
 p(t) ≤ 2C·min(1,t)^{−A} and d_n(t,r)^{1/(4n)} ≤ 2C(2/min(1,t,2r))^A for all t, r > 0 and n ≥ 1.

*The witness.* `publishedRun` is `issued.runs` (N/WilsonProof/PublishedLattice.lean:11–12; REL/YM/Integration/WilsonGraphPaperCorrelations.lean:124–127). Its refinement returns `YangMills.hierarchy V.pupil.last V.pupil.P` (N/WilsonProof/NativeSupport/ContinuumConstruction/PreElectedPublication.lean:48–52). That function takes F : `Final C p S`, and its correlation at character i is read on the table `F.α.ensemble i` (N/WilsonProof/Hierarchy.lean:10–28; REL/YM/OPE/Eye/Views.lean:26). `matchedRun` is proved for this run (N/WilsonProof/Construction.lean:95).

*The operators.* For every such F, `almanac` supplies at every character a chamber on that same table and a `Spread`: bounded operators place(d,w) that prefix the word w in a slab of width d (REL/YM/EveryPhase/Pack.lean:117–119, 157–194; REL/YM/OS/Slabs.lean:101–104). `Almanac.copy` bounds them by C^m(m/r′)^{Am} for m letters of bounded degree and size, with mutual and wall distances at least r′ ≤ 1. C and A do not depend on the character (Pack.lean:202–206; Slabs.lean:21–22, 109). Joining slabs is composition (Slabs.lean:118–121). Derivatives of a letter are again letters (REL/YM/Phase/Mixture.lean:142; Slabs.lean:157–162).

*Proof.* D is i times the difference of two letters of degree 5. The slab of width 2t with D at its middle time acts on every word vector exactly as A_t, by `reads`. The Gram construction is unique up to a unitary, so p(t) ≤ 2C·min(1,t)^{−A}. The slab of width 2t holding the pair (Θ₁D)D at x₁ = ∓r is a sum of four two-letter words. Call it Q; then ‖Q‖ ≤ 4C²(2/min(1,t,2r))^{2A}. Composing 2n copies gives the whole array, so d_n = ⟨Ω, Q^{2n}Ω⟩ ≤ ‖Q‖^{2n}. Take the 4n-th root. ∎

*What does not suffice.* The whole-word bound `phase_cap` (REL/YM/Work/B11.lean:60–73) grows like n^{An}, so its roots diverge. The composition step is essential.

*Earlier record.* For October SU(2), row 2296 states the slab bound, the single-letter cost Kr^{−A} and the composition of padded blocks (cmtej-mixed-growth.md, equations (2)–(4)). Row 2304 checked it (C1–C4 HOLD). The cited November files lie on the import path of N/WilsonProof/Construction.lean (`imports.py`).

**N4. Consequences on the published run. PROVED given N3, (1) and (17)–(23).**
- *Rate.* W is a curl, so for t > 1, A_t = ±i(e^{−(t−1)H}[P₂, X₃]e^{−(t−1)H} − e^{−(t−1)H}[P₃, X₂]e^{−(t−1)H}), where X_j = e^{−H}T₀ⱼ(0)e^{−H} is bounded by N3's argument. Since |P_j| ≤ H, p(t) ≤ 4 max_j‖X_j‖/(e(t−1)), and (17) gives l(t) = O(t⁴). For comparison, y(t) = o(t) is on file.
- *Equivalence.* F drops out of (23): a gap ⟺ E and P ⟺ inf l = 0 ⟺ t⁵p(t) falls below s_* at one t.
- *Band bound.* ‖P_bW_ij(0)P_b‖ ≤ 2e²Cb^A for b ≥ 1, from (8) with t = 1/b. This is the polynomial bound in Q item 1, and nothing more of Q.
- *Not obtained.* Any smallness at late times. This is no crux progress under rule 13(d).

*Permitted use before a check.* The pointer in §9, which asks P's author to verify it. Using N3 or N4 as a premise needs the plan's text N once, by gpt-6.3-astra.

## 8. Register

| # | Claim | PLAN lines | Verdict | First failed or unpaid step | Consequence for dispatch |
|---|---|---|---|---|---|
| 1 | Signs, normalization, y² = Y(2t)/(3·2¹⁰) | 35–48 | HOLD | – | – |
| 2 | Density, reflection positivity at one character | 243–258 | HOLD | – | – |
| 3 | End words cost a constant independent of n, (6) | 262–275 | HOLD | – | – |
| 4 | Root 1/(4n), liminf, bound on all vectors, (2), y ≤ l | 221–227, 275 | HOLD | – | – |
| 5 | d_n ≥ c(2t)^{2n}, roots nondecreasing | 277 | HOLD | – | a finite n gives only lower bounds |
| 6 | Compact transfers and two-letter blocks, (7)–(8) | 282–297 | HOLD | – | – |
| 7 | Charge identity, (11) | 301–321 | HOLD | – | – |
| 8 | Fourier estimate, (12) | 323–328 | HOLD, second derivation §4 | – | – |
| 9 | Intermediate spectrum, (13)–(15) | 333–373 | HOLD | – | – |
| 10 | Shrinking bands, (16), and (3) | 229–233, 377–392 | HOLD | – | – |
| 11 | Whole space, (1) and (4) | 61–66, 235, 396–398 | HOLD | – | P may be sent after C(E) |
| 12 | Universal constants | 64–66, 229, 392 | HOLD | no numerical value, as stated | not a table test |
| 13 | (17)–(22) | 401–508 | HOLD | – | – |
| 14 | (23), both directions; fixed aspect ratio | 512–531 | HOLD | – | – |
| 15 | (24) | 540–544 | HOLD | – | – |
| 16 | Fixed-order bounds give no rate | 546 | HOLD | – | – |
| 17 | F unproved on the actual vacuum; F as a first payment | 152, 195, 550, 587 | **FAIL on the published run**, subject to one check of N3. HOLD for N's public statements alone | the release's slab operators and row 2296 were not consulted | correct P before it is sent (§9) |
| 18 | "Infinite growth at every spacing" as a possible outcome | 529 | HOLD for the abstract class; excluded on the published run by N3 | – | none |
| 19 | (S)-type, three-point and attenuation work not renewed | 79–83, E's G2 | HOLD | – | – |
| 20 | Q absent, so 2514 is not resumed | 82 | HOLD at its stated scope | affiliation, closability, cyclicity | none now |
| 21 | E is round two at most | 193 | HOLD as a judgment, reading (a) of §6.1 | PLAN omits check 2544's charge, and rows 2216, 2322, 2337 Q2 | send E; log the reading |
| 22 | P is round two and distinct | 193 | HOLD | – | last ordinary round |
| 23 | R at most once, on K2 or K3 | 95, 197 | HOLD | – | – |
| 24 | Gates G1′, G2, G3 | 128–130, 144–146 | HOLD (table §6.4) | 12(e), 12(f), 13(b) items missing from the texts | footer |
| 25 | E on the Wilson vacuum | 54 | **OPEN** | loss of every fixed radiative floor at late times; on file y = o(t) | the job |
| 26 | P on the Wilson vacuum | 55–59 | **OPEN** | an upper bound on l at late times; here l = O(t⁴) on the published run, unchecked | the later job |
| 27 | I₁, the other partner of E | 70, 93 | **OPEN** | row 2529 | none |
| 28 | Proved Wilson input or strict weakening in PLAN | 550, 587 | none claimed, none found | – | no crux progress, rule 13(d) |

K labels: none assigned. No repair is triggered by this check: entry 17 is a record correction with no failed proof step behind it.

## 9. Smallest corrected wording

**P, PLAN:152.** Replace "If the full comparison resists, a first real payment would be finite exponential growth of the entire specified array at one physical t,r, uniformly in length in the sense needed in PLAN." by:

~~~text
Check first whether the release's slab operators already give finite exponential growth of the array on your witness: YM/OS/Slabs.lean:101-121, YM/EveryPhase/Pack.lean:157-206, and for October rows 2296 and 2304. If they do, finiteness at a fixed t,r is not a payment. If the full comparison resists, a first real payment is then a bound on l(t), after taking the length root, that holds at arbitrarily late t and grows more slowly in t than those operators give.
~~~

**Rule 4, PLAN:195.** Replace "Finite growth at one spacing would pay for an actual heat-damped insertion, with its constants, but would leave smallness open." by "Finite growth at one spacing pays only on a witness where the release's slab operators do not already give it. Late-time smallness stays open either way."

**Rule 2, PLAN:193, one line for the log.** "E is round two on the late dip; row 2528 was round one. Check 2544 charged that round to M for M's count only. Rows 2216 and 2322 sought a stronger local stress estimate and were parked by row 2337 Q2 for the models of that date. None of them is counted as a round on E."

**Footers of E and P.** "Limit work explaining obstructions to about a fifth of the run. State the criterion of the first test before running it."

**Registry.** test-registry.md has no entry for the K4 on M (row 2544). Rule 14(c) asks for one. Suggested scope: M only.

**If text N is sent for N3.** Decisive questions: is A_t the slab operator of width 2t on the chamber of the published run; does composing 2n pair slabs give d_n; are C and A fixed before n; does `publishedRun` return a hierarchy built from a `Final`.

E's text, C, R, N and Continue need no change.

## 10. Not verified

- The November release was read, not built. Its internal lemmas are cited as stated.
- For the imports from rows 2524 and 2533 I re-read statements and proofs at the cited lines and re-derived (12). I did not recheck all of 2533-H (23); its check stands (check:635).
- N1–N4 are mine and unchecked.
- The numerical tables are floating point and cover w ≤ 80 and E ≤ 8 only. For the light cone, a saddle estimate suggests a leading rate of about 0.595w^{2/3} at R = 1. The measured slopes lie above it and are still falling at w = 80, so the table does not confirm that constant.
- I did not audit the whole register for older rounds. I searched for late-time stress, growth with word length, and the slab operators.
- The count of E is a reading of the record, not a theorem.

## 11. Run record

- Lean: three jobs, one at a time, each after `pgrep -x lean` showed none running. Free memory before them was 46, 45 and 49 percent. Flags `-j1 -M 4000`, version 4.36.0. All three exited 0 on the first run.
- Numerics: three small C programs, one thread, `nice`. None failed.
- Scratch folder `check-2571/`: `Check2571.lean`, `check2571-1.log`, copies and logs of the author's two files, `guideA.c`, `guideA2.c`, `guideB.c` with logs, `imports.py`, and `check-working-notes.md` (my notes during the run; they say 17 theorems, the correct number is 18).
- No other agent, network access, commit, push or post. No file outside this folder was changed.

RESULT: PROVED on paper by the author and confirmed line by line here, conditional on the November premises and the checked row 2524 and 2533 lemmas: small growth at one spacing gives a full gap (1), a gapless phase keeps a universal lower bound on growth at every spacing (4), and separately the comparison (17)–(23); the decisive Fourier estimate (12) has a second derivation. FAILED: only PLAN's statement that finite growth F is unproved on the actual vacuum and would be a first payment for P; on the published run it follows from the release's own slab operators (my argument N3, needing one check), so two sentences must change before P is sent. DISPATCH: send E now, as round two and the last ordinary round, logging the count; P only after C(E) with the corrected text. No new Wilson input, strict weakening, endpoint or gap. First unproved step: E, that liminf y(t) = 0 at late times on the selected Wilson vacuum; after it P, an upper bound on l(t) at late times.
