# Check of drafts/push/2710.md: the word-loss criterion for the gap

Session of 29 December 2026, Claude Opus 5.6. Labels: PROVED, CITED, ARGUED, GUIDE, GUESS, FAILED.
"2710" is the paper under check. "The interface" is the set of statements of the November release (`_releases/OpenAI-YM-20261104/lean`) that it cites; I read those statements and ran nothing. Numbers in brackets are formulas of 2710, letters are mine.

**Notation of 2710.** Torus of period 2h, mesh a. W is a word of local fields at positive times, F = W − τ_1 W its difference with the translate by one time unit. X_t is the set of all spatial links at time t. d is a fixed physical integer. p_i = E[F | X_{−id}, X_h], v_i = E|p_i|², ℓ_i = v_i − v_{i+1}. N_j is the squared size of the prediction of τ_{jd}F from X_0 and X_h. Limits are taken in the order mesh, volume, distance. A phase is a character of the limiting mixture. The criterion is

(24) sup_k limsup_h limsup_a Σ_{i<k} R^{2i} ℓ_i < ∞ for every grid word F, with one R > 1 for all of them.

## Answer

1. **The criterion is right.** PROVED relative to the interface. Every formula on the list holds. No line fails, and no statement needs a correction. The interface states what the proof uses.

2. **For a given word, nothing in it is easier than the gap.** PROVED (Proposition A). The best R in (24) for the word F is exactly e^{d E_F}, where E_F is the lowest energy above the vacuum that the two-point function of F sees in any phase. So, up to the endpoint, (24) for F says neither more nor less than exponential decay of that two-point function at that rate. Only the constant C_F is free.

3. **The words can be cut down to one.** PROVED relative to the interface (Theorem B). Take the single field X = J_11 − J_22, a difference of two diagonal spatial components of the stress tensor. If (24) holds for this one word with *some* R > 1, every phase has a gap of at least log R/(2d). "One rate for all words" is not needed; a separate rate for each word would do, since this word is among them. The key estimate is an unlogged and unchecked theorem in our own record; I checked it and give a short version below. This does not make the problem weaker than the gap. It removes one quantifier.

4. **(32) and (33) ask for no less than the gap at any stage.** PROVED: the sum in (24) diverges for every visible massless field, checked directly on a free photon; a free massless field has the losses that any finite stage of (32) or (33) asks for, with suitable d or C_F; taken in full, (33) is the gap and (32) implies it. ARGUED: in (32) the coupling of order one sits in the response of F to a wall at distances beyond about 34 d. In (33) it is swallowed by the free constant C_F and comes back in "for all m".

## 1. Verdict on each formula

"Holds" means: I derived it again by hand, with the hypotheses named in 2710. Items marked ✓num were also tested numerically (GUIDE, `check-2710/guide.py`).

| Formula | Verdict | Reason in short |
|---|---|---|
| (4), (5) ✓num | holds | Every face lies in one of the two arcs, so E[F_j given X_l, X_r] is the expectation given everything outside (l, r). A larger interval has a smaller outside, so projecting f or b on (X_{−d}, X_h) gives the same g. Translation by d gives E\|b\|² = N_{j+1}. Pythagoras gives (5). |
| (6) ✓num | holds | 0 and h are site planes, since the period is divisible by 4 and the mesh is 1/integer. Given both walls the two arms are independent mirror images. The same argument gives E[f̄_i f_{i+2}] = N_{i+1}, so the ratios N_{j+1}/N_j increase with j. |
| (7), converse | holds | (3) gives N_j − N_{j+1} = A_j − B_j ≥ N_j/2. Since ratios increase, a bound q at arbitrarily late j holds at every j, and weight at e^{−2dE} > q contradicts it. Converse: A_j ≥ N_j − N_{j+1} and B_j ≤ N_{j+1} ≤ e^{−2dm} N_j in the limit. It needs the gap in all phases, as the text says. |
| (8), (9) | hold | See 2.1. |
| (14) ✓num | holds | v_i ≤ N_i because [−id, h−id] lies in [−id, h]. Remote wall: see 2.3. |
| (16), (17), necessity | hold | See 2.4. |
| (18), (19), converse ✓num | hold | The coefficient of p_i − p_{i+1} in H_k is r^i, that of p_k is r^{k−1}. Converse at λ ≤ 1/4: (1 + λ/(1−2λ))² ≤ 9/4 ≤ 3·15/16. (20) holds too. |
| (21) | holds | See 2.4. |
| (24), converse | holds | v_j = v_k + Σ_{j≤i<k} ℓ_i ≤ N_k + R^{−2j} Σ_{i<k} R^{2i} ℓ_i. Take the limits at fixed k, then k → ∞. This is (17) with ρ = 1/R, so E ≥ log R/d. Converse from ℓ_i ≤ N_i and (9). |
| (25) | holds | The closed span of the scores is the complement of the functions of the two pins: an annihilator has zero weak derivative in every open link, and the group is connected. Hilbert space duality gives the formula. Complex p_i need complex test fields, as stated. |
| (26) ✓num | holds | E[p_i Z] = −E[V·∇p_i]. Only the wall X_{−id} moves p_i, and ∇p_i = −E[(F − p_i)∇S_+ given X, Y]. The two minus signs cancel. (27) holds too. |
| (28) ✓num | holds | p(s+b) is fixed by the links outside the slab, so E[p(s)Z] = E[(p(s) − p(s+b))Z]. The sum over a run telescopes to at most m v(0). The lower bound for v(s) on [0, A] uses (16) at one fixed accuracy. |
| (29), (30) ✓num | hold | The added scores span the complement of the functions of 𝓕_A; the rest is two nested projections. (30) uses ∇_X log p(X\|D) = −E[∇_X S given X, D]. |
| (31) | holds | Opposite links of one colour are conditionally independent, each lies in exactly one face containing a wall link, and its tilt is at most 6β. Within a slice a link shares faces with 12 others, so 13 colours suffice instead of 19. The constant c_0 is positive (numerically 1/4, attained at zero tilt). |

Remarks that change no statement:
- (33) gives back only half the rate: from R in (33) one gets E ≥ log R/(2d). The text says this implicitly through R' < √R.
- In 5.4 the uniform bound on R(O) for a raw token is stated directly as `budgets_at` in `YM/Next/UV_STRESS/Atom.lean`, line 72. The detour through accuracy 1 is correct but not needed.

Not asked for and not checked: (10)–(13), (15), (22), (23) and sections 2 and 7 of 2710. Statements with I_i in place of ℓ_i rest on (15).

## 2. The four steps that needed a slow look

### 2.1 From single words to the whole spectrum in every phase

PROVED relative to the interface. Six places where this could break, and why it does not:

1. *From the mixture to each phase.* On x = e^{−E} in [0,1] all moments of the spectral measure μ_{χ,W}, including the total mass, are continuous in the phase χ (`characterContinuity`). By Weierstrass the measures are weakly continuous in χ. If one phase had mass in the forbidden open interval, a bump function there would have positive integral on a neighbourhood of χ. That neighbourhood has positive weight (`fullSupport`), so the mixture would have mass there. Phases of weight zero are covered.
2. *No mass lost at infinite energy in (8).* The approximating measures are compact on [0, ∞]. An atom at ∞ would make C_χ(r) jump at r = 0, and C_χ is continuous there because W and its mirror image stay separated.
3. *Two different words.* For a test function g supported in the forbidden interval, |⟨v, g(H)w⟩|² ≤ ⟨v,|g|(H)v⟩⟨w,|g|(H)w⟩. Both factors tend to zero by weak convergence of the diagonal measures.
4. *From imaginary times to all ordered complex times.* The g-average of the tube function is holomorphic in each time and vanishes on the ordered imaginary times, an open set of iℝ^n. The identity theorem, one variable at a time, gives zero in the whole tube.
5. *To real times.* Averaging a product test over the common translation with g gives one Schwartz test, so `boundary` applies to it. This gives ν_v = 0 on the interval for every smeared word vector v. These are dense (W1).
6. *Zero energy.* On the forward cone E = 0 forces zero momentum, and `uniqueVacuum` leaves only the vacuum. The factor (1 − e^{−E})² therefore removes nothing but the vacuum.

Grid words suffice because grid positions are dense and C_χ is continuous in the positions.

### 2.2 Order of the limits

Holds. Everything in (16)–(24) is used at a fixed finite k (or l, or j) first, then mesh → 0 at fixed period, then period → ∞, then k → ∞, and last the accuracy m → ∞. In (24) the supremum over k stands outside both limits, so nothing is interchanged. No uniformity in k is claimed or used. The Lean predicate `Order.late` (`YM/Extraction/Orders.lean`, line 47) is this same order: for all large periods, for all meshes fine enough depending on the period. Limits of the c_l need only a countable diagonal, because the pairings are bounded.

### 2.3 v_j → 0 without a gap

Holds, in the ordered limits only. v_j ≤ N_j, and by (9) lim N_j is the integral of e^{−2jdE}(1 − e^{−E})² over energies and phases. At E = 0 the second factor vanishes, at E > 0 the first tends to zero, and the total mass is finite, so dominated convergence gives zero. There is no rate.

At fixed h it is false in general: the fixed wall X_h keeps v_j ≥ E|E(F given X_h)|². This floor is at most N_i for every i with id < h (reflect in the planes −id and h−id), so it disappears once h → ∞ is taken before i → ∞. 2710 uses the claim only in this order.

### 2.4 Raw words replaced by bounded ones

Holds.

*Why it is needed.* The ordinary L² norm of the raw F diverges with the mesh. Only the reflection norm ‖P_{0,h}F‖ is bounded.

*(17) gives the gap.* Put c_l = lim E[(ΘU_m) τ_{ld}F]. Moving the translation to the left factor puts Θτ_{ld}U_m outside [−ld, h], so ordinary Cauchy–Schwarz gives |c_l| ≤ M_m √C_F ρ^l. Reflection Cauchy–Schwarz gives |Σ a_l c_l − ∫P dν| ≤ ε_m ‖P‖_{L²(ν)} for each polynomial P = Σ a_l x^l, hence c_l = ∫x^l g_m dν with ‖g_m − 1‖ ≤ ε_m. The Cauchy transform of g_m ν equals Σ c_l z^{−l−1} for |z| > 1. Both sides are analytic in {|z| > ρ} minus (ρ, 1], which is connected, and the series is analytic across the cut. So the jump vanishes and g_m = 0 on (ρ, 1], the point 1 included. This gives ν((ρ,1]) ≤ ε_m² → 0. The size of M_m never enters, and complex weights g_m do no harm.

*(21).* The tiling can be centred at any integer time s, because s is a multiple of the odd-subdivided cell size b_J. Word letters sit in cells with even indices, which are pure translates. Under either link plane ±b_J/2 a time index goes to ±1 − 2s/b_J − 2u, which is odd, with spatial indices still even. That is exactly one flip, hence exactly the conjugated copy that `copy_formula` prescribes. After telescoping, each of the at most l² terms has two factors ≤ δ and the rest ≤ K, where K is fixed before δ. Since Θ_+ τ_{b_J} = Θ_0, link reflection Cauchy–Schwarz moves the bound to the site plane. The bounded substitutes have a uniform sup bound at each accuracy, which is more than (16) asks.

## 3. The Lean fields

Read, not run. Paths are relative to `_releases/OpenAI-YM-20261104/lean/`. "Yes" means: the declaration states what 2710 uses.

| Used for | Declaration | States it? |
|---|---|---|
| One family, mesh 1/integer, period divisible by 4 | `YangMills/WilsonLattice.lean` 35–57; `CutoffTrajectory.lean` 30–39 | yes |
| Translations, reflection with conjugation, for all fine meshes | `LatticeFields.lean` 55, 62–66 | yes |
| Point limits at fixed period along the full mesh sequence, rounded sites included | `FiniteVolume.lean` 37–42, `fixedPeriod` | yes |
| Volume limit, for every increasing sequence of volumes, on a refinement | `Existence.lean` 24–26, 41–46 | yes |
| Phases: compact metric space, probability mixture, full support, continuity of separated readings | `CorrelationHierarchy.lean` 38, 123–134 | yes |
| Every continuum label comes from a lattice token; adjoints match | `CorrelationHierarchy.lean` 122–123; `LatticeFields.lean` 77–80 | yes |
| Tube, Euclidean points, slice bound, boundary values, in every phase | `VacuumReconstruction.lean` 92–136 | yes. `sliceGrowth` bounds the tube uniformly in all real positions, which is stronger than needed |
| Positive energy, unique vacuum, cyclicity, covariance, in every phase | `Wightman.lean` 228–245, through `PhaseSource.axioms` | yes |
| The selected phase is not one-dimensional | `CorrelationHierarchy.lean`, `TraceTest`, `shortDistance` | yes, for the selected phase only, as 2710 says |
| Bounded substitute for one letter at each accuracy | `YM/MergeProof/South/FinalG.lean` 48, `inTime`; `YM/Next/UV_STRESS/Atom.lean` 31–37, `Origin` | yes, for real basis tokens; complex tokens by linearity |
| Its hypotheses for this very family | `YM/FullVolume/Cross.lean` 65–75 (`tabs`, `scrim`, `again`) | yes |
| Chessboard bound for different factors, subadditivity | `YM/Cells/Certificate.lean` 14–25 | yes |
| Centred tiling with link faces; copies are translates or flips | `YM/Cells/Packing.lean` 29–35; `Tiling.lean` 67–72, 157, 222–227 | yes |
| Odd subdivision, even number of cells | `YM/Lattice/Scale.lean` 69, 85 | yes |
| Raw tokens are gauge invariant, continuous, of finite range | `YM/Source/Construction.lean` 103–126 | yes |
| The public family is this family | `YangMills/WilsonProof/PublishedLattice.lean` 11–26; `PerturbativeMatching/NativeLattice.lean` 12 | yes |
| *For Theorem B:* one stress tensor, separated translation identity, divergence, tensor law, full O(4) covariance, in every phase and in the mixture | `YangMills/StressTensor.lean` 59–91, `StressWardLaws`; `Existence.lean` 35, `ward` | yes |

One definition I did not open: `Issue.trail`, which names the coupling path of the run. The release itself applies the substitute lemma to this same family in `YM/FullVolume/Forge.lean`, lemma `ahead`, so the identification type-checks there if the release compiles.

## 4. Is anything in it easier than the gap?

### 4.1 Word by word: no

For a grid word F let ν_F be the finite measure of (9), including the factor (1 − e^{−E})² and the average over phases, written in the variable x = e^{−dE} on [0,1]. Let x_F be the top of its support and E_F = −(log x_F)/d, with x_F = 0 and E_F = ∞ if ν_F = 0. So E_F is the lowest energy above the vacuum that F sees in any phase. The limsup in h always runs along the refinement of volumes that defines ν_F. Let m_* be the infimum over all phases of the spectrum of H above zero.

**Proposition A (PROVED relative to the interface).** For each grid word F:

(a) limsup_i (limsup_h limsup_a v_i)^{1/(2i)} = x_F = e^{−dE_F}.

(b) The bound (24) for this F holds for every 1 < R < e^{dE_F} and fails for every R > e^{dE_F}. In particular, if E_F = 0 it fails for every R > 1.

(c) The supremum of the R that work for all grid words at once is exactly e^{d m_*}.

*Proof.* Write v_i^* for the iterated limsup of v_i.
(a) v_i ≤ N_i gives v_i^* ≤ ∫x^{2i} dν_F ≤ x_F^{2i} ν_F([0,1]). If the limsup in (a) were σ < x_F, choose ρ with σ < ρ < x_F. Then (17) holds with this ρ and some C_F, and 2.4 gives ν_F((ρ,1]) = 0. This contradicts the definition of x_F.
(b) If R x_F < 1, then ℓ_i ≤ N_i gives the bound ν_F([0,1]) Σ (R x_F)^{2i}. If (24) holds for F with R, then (17) holds with ρ = 1/R, so x_F ≤ 1/R.
(c) By (b) the supremum is e^{d inf_F E_F}. By (9) every E_F ≥ m_*. By 2.1 a common lower bound on the E_F is a lower bound on the spectrum in every phase, so inf_F E_F ≤ m_*. ∎

So the step from the two-point function to a prediction with a fixed far wall loses nothing at the level of rates, and gains nothing. What the wall formulation does buy is its form: one ordinary measure, an upper bound on a sum of conditional variances, an arbitrary constant for each word, and no count of states.

### 4.2 The words: one is enough

2710 says after (24): "Having a different R_F > 1 for each word does not give this proof." That is right about its proof, but the conclusion holds all the same. The words include one made of the stress tensor, whose charge generates the time translation of every other word, and for that one word some R > 1 is enough.

Let J_ab be the Euclidean stress tensor of the interface (`T.stress`, grade 4), the same labels in all phases. Let X = J_11 − J_22 with 1, 2 two spatial axes, W_X the insertion at spatial point 0 and time s_0 > 0 on the grid of 5.4 of a lattice token that represents X, and F_X = (1 − τ_1)W_X. The token is one fixed combination of letters of grade 4 for all meshes and volumes, but the interface names it only after the limit T is fixed (`T.project`, `represents`). ARGUED: up to renormalization it is the difference of plaquette energies (P_13 + P_10) − (P_23 + P_20), with 0 the time axis. This belongs to the three-dimensional representation of the hypercubic group on traceless diagonal tensors, as X does, and that representation occurs only once among the gauge invariant fields of dimension 4.

**Theorem B (PROVED relative to the interface).** If (24) holds for the single word F_X with some R > 1 at some integer d, then H has no spectrum in (0, log R/(2d)) in any phase. Conversely, if no phase has spectrum in (0, m), then (24) holds for F_X for every R < e^{md}. In the notation above, m_* ≤ E_{F_X} ≤ 2 m_*.

*Source.* The idea and the key estimate (step 4) are Theorem 2 and Corollary 2 in `record/ym4d-method-transfer-1214-astra63/transfer.md`, lines 301–470. That session was cut off on 16 December. Its result is not in the log and had no check. It uses statements of the October release. I went through that proof and found it correct. Below is a shorter version on the November statements.

*Proof.* The converse is Proposition A(b). For the first part put μ = log R/d.

**Step 1, one channel.** By Proposition A, ν_{F_X} has no mass at energies in (0, μ). By 2.1(1) this holds in each phase. Fix a phase χ from now on and write S for its Euclidean correlations.

**Step 2, all components.** Let Ψ_ab(p) be the vector-valued spectral distribution of T_ab applied to the vacuum, T the Minkowski stress. It is supported on the closed forward cone. The energy weight of W_X is e^{−2s_0E} times the spectral measure of T_11 − T_22, so Ψ_11 − Ψ_22 = 0 on 0 < E < μ. Rotations preserve E, so all traceless symmetric spatial components vanish there. A boost of small rapidity ±η along axis 1 changes energies by at most the factor e^{η} and turns T_11 − T_22 into cosh²η T_11 ± 2 sinh η cosh η T_01 + sinh²η T_00 − T_22. This vanishes on 0 < E < e^{−η}μ for both signs. The odd part gives Ψ_01 = 0, and the even part minus Ψ_11 − Ψ_22 gives Ψ_00 + Ψ_11 = 0. Conservation, E Ψ_00 = Σ_j p_j Ψ_j0 up to signs, then gives Ψ_00 = 0. Let η → 0. All Ψ_ab vanish on 0 < E < μ. At E = 0 only the vacuum is left. So with 𝓙 = J − ⟨J⟩ every vector made by one insertion of 𝓙 on the vacuum has energy at least μ. By O(4) covariance the same holds when any direction of R⁴ is used as Euclidean time.

**Step 3, two bounds on real configurations.**
(U) For labels in a bounded set and a fixed minimal distance c, |S| is bounded on all configurations, whatever their size. Some direction separates the projections of all pairs by at least c_1(n)c. Rotate it to the time axis (`covariance`), order the points (`permutation`) and use `sliceGrowth`, which is uniform in the real positions. The rotated labels stay in a bounded set of a fixed finite-dimensional space (`continuous`, compact group), and S is multilinear in them.
(D) Let e be a unit vector and let the word V lie in {z·e ≤ q − 1}. If y·e ≥ q + 1, then |S(𝓙_ab(y) V)| ≤ K e^{−μ(y·e − q − 1)}, where K depends on the labels and on the minimal distance in V, not on the position or size of V. Reason: with e as time and {z·e = q} as reflecting plane this is ⟨u, e^{−(y·e−q−1)H} w⟩. Here w comes from one 𝓙 at height 1 and has energy at least μ by step 2, and ‖u‖² is a correlation of V with its mirror image, bounded by (U). If two points of V have the same projection on e, as happens in step 4, tilt e slightly to a direction that separates all projections and let the tilt go to zero. The bounds are uniform and S is continuous at separated points, so the estimate survives. So does the holomorphic extension used in step 4, as a locally bounded limit of holomorphic functions.

**Step 4, the stress between two words.** Let B be a word at strictly positive distinct times and A its reflected adjoint. Move A to A_L by −L in time and B to B_L by +L. Claim: uniformly for |s| ≤ 1,

(1) ∫_{R³} |S(𝓙_00(𝐱, s) A_L B_L)| d³x ≤ e^{−μL + o(L)}.

For a spatial unit vector e put f(z) = S(𝓙_00(z e, s) A_L B_L).
- *Strip.* f is holomorphic for |Im z| ≤ D := L − 1 and at most K(1 + L + |z|)^k there. The interface continues only the times. But its tube function is the Fourier–Laplace transform of the boundary distribution `surface` (2710 §3, the argument for (8)). In the successive differences the Fourier transform is tempered and supported in a product of closed forward cones (W0), so the transform also converges for imaginary spatial shifts smaller than the time gaps, and this defines the extension. Only the two gaps next to 𝓙 receive such a shift, and both exceed L − 1 by a fixed amount. For the polynomial bound multiply the exponential by a smooth cutoff that is 1 near the support and 0 beyond distance 1/(1 + L + |z|) from it. Off the support the exponential then grows by a bounded factor only, and the derivatives of the cutoff cost powers of 1 + L + |z|. (A cutoff of fixed width would cost e^{O(L)} and ruin the estimate.)
- *Half-planes.* Let b − 2 be the largest spatial norm of a point of B. By (D) with e as time, and then with −e, f extends holomorphically to |Re z| > b with |f(z)| ≤ K e^{−μ(|Re z| − b)}. The extensions agree with the strip on the real axis.
- *Maximum principle* for f(z) exp(μ√(z² + D²)) on the set |z| < L² with |Im z| < D or |Re z| > b. The root is cut along the imaginary axis beyond ±iD, outside this set. On |Im z| = D, |Re z| ≤ b the root has modulus O(√L). On |Re z| = b, |Im z| ≥ D its real part decreases in |Im z|, so it is O(√L) as well. On |z| = L² the set lies in |Re z| > b for large L, the real part of the root is at most |Re z| + 1, because one of |√(z²+D²) ∓ z| is at most D²/|z|, and the bound e^{−μ(|Re z| − b)} on f cancels the growth. So the product is at most K(1 + L)^k e^{K√L} on the boundary, and |f(x)| ≤ K(1+L)^k e^{K√L − μ√(x²+D²)} for real |x| < L². For |x| ≥ L² use (D). Integrate over all directions e. This proves (1).

**Step 5, the charge.** Let η(s) be a smooth monotone function, 1 for s ≤ −1 and 0 for s ≥ 1, and φ(y) = η(y_0) κ(y/ϱ) with κ a smooth cutoff that is 1 near 0. For large L and then ϱ, φ is 1 near the points of A_L and 0 near those of B_L. Sum the translation identity (`translation`, b = time; stated for the first slot, so use `permutation`) over the points of A_L with small windows, and replace the sum of the windows by φ. The difference vanishes near all points, so by `divergence` it contributes nothing. Replacing J by 𝓙 changes nothing, since ∫∂_aφ = 0. The derivatives of κ live at |y| ~ ϱ and give zero as ϱ → ∞ by (D) with e = y/|y|. What remains is the term with η′. With w the vector of B,

∫ E e^{−2LE} dμ_{χ,B}(E) = −∫ η′(s) ∫ S(𝓙_00(𝐱, s) A_L B_L) d³x ds ≤ e^{−μL + o(L)}.

Mass of μ_{χ,B} on a compact part of (0, μ/2) would make the left side larger than e^{−(μ−δ)L} for some δ > 0. So there is none.

**Step 6.** This holds for every word B with distinct positive times. By 2.1(3)–(6) H has no spectrum in (0, μ/2) in the phase χ. ∎

The factor 2 cannot be improved in general (CITED, same source): in a free massive scalar theory X creates only pairs, so E_{F_X} = 2m.

**Consequences (PROVED relative to the interface).** Each test of 2710 needs to be run for the one word F_X only:
- (3) at arbitrarily late fixed lags j gives a gap ≥ log 2/(4d);
- (18) for all k gives a gap ≥ log r/(2d);
- (33) for some R > 1 gives a gap ≥ log R/(4d).

The first line is, in substance, Corollary 3 of the same file (there as a sign test at four separations on finite tori). New here is only the link to the wall losses: for F_X it is enough that *some* R > 1 works in (24) or (33).

### 4.3 Finite stages: none implies a gap

**PROVED.** Let N_0, …, N_K be the values of a word with spectral measure ν. For x < 1 close to 1 the measure ν + εδ_x changes each of them by at most ε. So no finite list of strict inequalities between the N_j, supported only by the spectral representation, excludes arbitrarily light states. The ratios N_{j+1}/N_j increase with j, so a good ratio at one distance says nothing about larger ones.

**PROVED (2710 §6.2, checked).** In the other direction, take a finite list of words with nonzero limiting norm. As d → ∞, lim N_1 → 0 for each of them, gap or not. So (3) at lag j = 0 and (18) at any fixed k, with any C > 1, hold for all large d in every theory of the interface. For fixed k the sum in (24) is finite in any case. This does not extend to (3) at late lags: for a massless field with a t^{−8} two-point function the ratio N_{j+1}/N_j tends to (j/(j+1))^{10} as d → ∞, which exceeds 1/4 from j = 7 on.

**Open point, not needed.** (18) at k = 1 for all words is A_j ≥ N_j/C. By (5) and (7) this would already be the gap if the far-wall loss B_j were small against N_j. I could not derive B_j → 0 from reflection positivity. It is true for the free photon. This is the reason (3) must test both losses.

## 5. The massless field, and where the strong coupling sits in (32) and (33)

**The sum diverges for a visible massless field.** PROVED: if some word sees energies down to zero in some phase, E_F = 0, and by Proposition A(b) the sum in (24) is infinite for every R > 1. If light is seen only by words whose thresholds E_F tend to zero without reaching it, then for each R > 1 some word has an infinite sum. By Theorem B the word F_X alone then already has E_{F_X} = 0, and its sum is infinite for every R > 1. *Free photon, direct computation (PROVED).* Take F = F_12(0, t_0) − F_12(0, t_0+1) in the free Maxwell field on the torus of side 2h. Each mode is an oscillator of frequency ω = |k|, and its prediction from the two walls follows the classical path: E[q(t) given q(−s), q(h)] = [sinh(ω(h−t)) q(−s) + sinh(ω(t+s)) q(h)]/sinh(ω(h+s)). As h → ∞ the far wall drops out and the coefficient of q(−s) tends to e^{−ω(t+s)}. The mode sum is dominated by that of N_i, so v_i and N_i have the same limit. With τ = t_0 + id this limit is (1/6π²)∫_0^∞ k³ e^{−2kτ}(1 − e^{−k})² dk = π^{−2}[(2τ)^{−4} − 2(2τ+1)^{−4} + (2τ+2)^{−4}] ≈ (20/π²)(2τ)^{−6}. Hence ℓ_i ≈ (15d/8π²) τ^{−7}, and R^{2i}ℓ_i → ∞ for every R > 1. GUIDE: for t_0 = d = 1 the partial sum stays within one percent of N_0 for hundreds of steps and passes 2N_0 only at k = 358 for R = 1.05 and at k = 2332 for R = 1.01.

**(32).** At fixed k and a fixed list of words this is true with or without a gap once d is large (4.3), apart from the separate question whether the chosen trial fields catch the loss. Its content is one d for all words, or, for one word, all k at one d. PROVED for the power law t^{−8} of X in a free massless field, second difference t^{−10}: one step d loses the required quarter of N_0 only while t_0 < 34 d, since (1 + d/t_0)^{10} ≥ 4/3 is needed (t_0 and d large against the unit step in F). For F_12 the limit is t_0 < 20 d. ARGUED for the interacting theory: at distances where the coupling is small the same power law holds up to logarithms. So perturbation theory would give the inequality for t_0 well below 34 d, and would contradict it beyond, as long as t_0 is still short. Only a mass can save it there. Hence 34 d must reach the distance where the coupling is of order one. By (29) an upper bound on the price may use compensation confined to a distance of order d from the wall, which can be much shorter than 34 d. So the strong coupling need not sit in the price B_i. It sits in the response a_i, the covariance between the word and the force on a wall at distance 34 d and more. The two-session rule of §7 (first the price, then N_0/4 at k = 1 at the preassigned d) therefore decides nothing for the word X at t_0 < 34 d: a free massless field has the loss that the rule asks for.

**(33).** For one word, (33) with some R > 1 is equivalent to E_F > 0 (PROVED: from (33) v_m^* ≤ C R^{−2m} at dyadic m, so v_i^* ≤ C R^{−i}; conversely ℓ sums are at most N_m). For m ≤ M it is empty: take C_F = N_0 R^{2M}. So C_F swallows every distance up to and beyond the one where the coupling becomes of order one, and the strong coupling returns in "for all m". The proposed recursion v(2m) − v(4m) ≤ q^m [v(m) − v(2m)] shows the place. For a massless field the ratio is a constant, 2^{−10} for X and 2^{−6} for F_12. The recursion therefore says something new only when q^m < 2^{−10}, that is m > 6.9/log(1/q). The best possible q is e^{−2dE_X}, where E_X is the threshold of F_X. Then the first informative doubling is at md ≈ 3.5/E_X, already in the long-distance regime. No doubling at shorter distance tests anything.

**Does either ask for less than the gap at any stage?** No. A free massless field has the losses that each finite stage asks for, with suitable d or C_F. Taken in full, (33) is equivalent to a positive threshold in the channel of the word, and for all words with one R, or for X alone, to the gap. (32) for all k implies (18), hence the same threshold, and asks for more, because the chosen trial fields must also catch a fixed share of the loss.

## 6. Hostile reading of this file

1. *The first step that is not proved here or in 2710* is the bounded substitute for a raw letter, `inTime`, for the physical family. (16), and with it (24) ⇒ gap, Proposition A and step 1 of Theorem B, rest on it. If it failed, the two-loss test (3), (7) of 2710 §3 would survive, because it does not use (16), and so would its version for X alone, because steps 2 to 6 do not use (16) either. I read the declaration and its use in the release and ran nothing.
2. Theorem B needs in addition the separated translation identity `ward` in every phase. If that failed, the criterion for all words and Proposition A would stay.
3. The weakest line of my first version was the polynomial bound in the strip of step 4. Cone support alone does not give it. The width of the cutoff matters, as now stated. `transfer.md`, paragraph "ordered tube and polynomial control", has the details.
4. The statements on where the strong coupling sits in (32) and (33) are ARGUED. They use the short-distance power law with small logarithmic corrections. No theorem here uses them.
5. (24) is a statement along the chosen refinement of volumes, and the gap it gives is for the phases of that refinement. If the limsup is taken over all periods, (24) gives the gap along every refinement, and the converse then needs the gap along every refinement.
6. Theorem B reduces the number of words, not the difficulty. What is left is the decay of one correlation function at distances where nothing is known.

**Referee.** One fresh subagent read Proposition A and Theorem B without my reasoning (sections 4.1, 4.2 and the sub-steps they use). Verdict: holds with repairs, no statement, rate or constant changes. It asked for: the case ν_F = 0; the refinement along which h runs; the token chosen after T; equal projections on e in step 3(D), which I had found myself in the meantime; uniformity in the labels; the reason for the polynomial bound in the strip; the arc |z| = L²; `permutation` in step 5. I checked each point and all are now in the text. It did not check sections 1, 3, 4.3 and 5.

## 7. Log

- 00:02 started; 2710 read in full; formulas done by hand twice; interface files read; Lean look-up done.
- By-products found: Proposition A; one-word reduction (search of the record: transfer.md, Theorem 2, unlogged); proof of that theorem checked.
- Numerical guide run (`check-2710/guide.py`, `photon_stage.py`, `thresholds.py`; at most 170 MB).
- Nothing outside `attack.md` and `check-2710/` was created or changed.
- Sections 1-6 written; own hostile reading done (one missing limit argument in step 3(D) added, one false sentence in 4.3 on late lags corrected).
- One fresh referee on Proposition A and Theorem B: holds with repairs; repairs made (section 6).

RESULT: PARTIAL (one-word criterion, Theorem B) - relative to the November interface the criterion of 2710 holds as written, and word by word it is exactly exponential decay of that word's two-point function, so nothing in it is easier than the gap, but (24) for the single stress word X = J_11 - J_22 with some R > 1 already gives a gap of at least log R/(2d) in every phase; the next step is (33) for this one word, starting at the first doubling that a free massless field fails.
