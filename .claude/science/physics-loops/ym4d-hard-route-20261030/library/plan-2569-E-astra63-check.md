# Row 2575: check C of run E (row 2574)

Status: FINAL. Checker: Claude Opus 5.6, maximum effort, fresh session, not the author (author: gpt-6.3-astra). 2026-12-23 UTC.

**Paths.** LANE = `./.claude/science/physics-loops/ym4d-hard-route-20261030`. INPUT = `LANE/library/plan-2569-E-astra63.md`. BRIEF = `LANE/committee-Y/BRIEF-2574.txt`. PLAN = `LANE/library/next-plan-2569-astra63.md`, check 0 = its `-check.md` (row 2571). D28 = `LANE/library/plan-2524-D-astra63.md` (row 2528). 2514-R and 2514-T = `LANE/library/plan-2514-R-astra63.md` and `plan-2514-T-astra63.md`. N = `_releases/OpenAI-YM-20261104/lean/YangMills`, Y = its sibling `lean/YM`. "INPUT:284" means line 284.

**Symbols.** X(t) = y(t)² = t¹⁰c(2t) is the squared normalized curl reading, and E is the claim liminf X(t) = 0 as t → ∞. Z = X/t². With t_j = t_*2^j, octave j is [t_j, t_{j+1}] and z_j is the supremum of Z on it. ρ is the positive spin-two measure in mass squared s. B(t) = −t⁷a′(t)/8, where a is the centered time-time stress pair. I_T = ∫_T^∞ Z dt/t. A "floor" is an added density ε ds, that is, radiation of fixed strength. θ_λ = (λ¹⁰−1)/(λ¹⁰+1).

**Verdict words.** HOLD means that I re-derived the statement on paper under its listed assumptions (CHECKED, this checker). Where the Lean kernel covers part of it, the theorem is named. Imported results stay CITED, with the status of their own checks.

## 1. Verdict and dispatch

**E is OPEN.** INPUT neither proves nor refutes it, and says so.

1. Every displayed result of INPUT, (1) to (27), holds at its stated scope. The only FAIL is one supporting sentence (INPUT:284), which gives a wrong reason for (8). (8) itself holds and nothing uses the sentence. Corrected wording is in section 8.
2. The certified total at late times did improve, on the selected vacuum of every SU(2) matched choice. Before: X(t) = o(t²). Now also Σ_j z_j < ∞, so each range [t_n, t_{2n}] contains a whole octave on which X(t) = o(t²/log t). This is a gain on the total signal at arbitrarily large scales, not a short-distance gain.
3. The gain rests on no new fact about the Wilson law. It follows from the positive spectral formula (1) and from ρ((0,1]) < ∞, both already on file.
4. A radiation floor of any fixed strength passes every bound in INPUT on the two-point reading. It has X(t) = 15πε at all t and gives equality in (2).
5. Still unpaid: two powers of t in X, less that logarithm. The first unproved step is limsup_n Σ_{j<n} r(t_j,2) = +∞, with r from (18). It is equivalent to E.
6. The two attacks on this remainder (INPUT §3 and §4) are complete and different from each other, and neither lowers the bound. The stop under PLAN:194 is justified.

| Job | Send? | Reason |
|---|---|---|
| P | **Yes, next** | E is open and not refuted, which is the branch of PLAN:196. Use the corrected text of check 0 §9 (section 9 below) |
| C for P | after P returns | PLAN:196 |
| R | **No** | no failed step with one precise changed obligation (section 8) |
| Second E, or "Continue" for E | **No** | round two was the last ordinary round, and rule 3's exhaustion condition is met |
| N | not needed for P | nothing in section 11 may be used as a premise |

## 2. Sources, premises and binding

| Source | SHA-256 |
|---|---|
| INPUT | `59437a38e935365aa30423b95311840843c12214dfb1360e35d61dae04d065a3` |
| BRIEF | `b64606baef2f7c403b780d5daac2cafc5ce752251ecac188fee8230499074d03` |
| PLAN | `d7d80fa63fbd3ca7b5c014fb91c91eae23c80b47c996726408c9de5c886c5384` |
| check 0, staged copy without its section 7 | `af1ef86f79a81aaf8bcdfccb11ab477901d90e4898e952d7476cc9950d21d241` |
| D28 | `dfddc6647870c23f8060145b61ee1c6b59bf949ad0632391c2ec8ae41e6711b0` |
| author's `E.lean` | `99c2e69d25a1104cfcbfb2b63b9bc18f1fa464ea417f47a0bcf8692cb126f832` |

Of the 34 files in the author's `sources.sha256`, 31 match the staged copies. The other three are explained: `BRIEF.txt` in this folder is the brief of this check (the author's hash equals BRIEF), `FINISH.md` is a later version, and check 0 is staged here without its section 7.

I read INPUT in full and the release statements it cites. The release was read, not built.

| Binding | Finding |
|---|---|
| Family | HOLD. INPUT:19 quantifies over every defining-SU(2) construction, MatchedRun and increasing period sequence, and keeps that tuple. No special vacuum is chosen, so a later P result on any such tuple is compatible |
| Phase | HOLD. The selected character throughout. Its localization uses full support and continuity (N/CorrelationHierarchy:124–132) and the train law (N/Phases:43–48) |
| Signs | HOLD. T₀ⱼ = i·(Euclidean T₀ⱼ), so D = i(∂₂T₀₃ − ∂₃T₀₂) in Euclidean components is the Minkowski curl at both points, and c(2t) ≥ 0 |
| Normalization | HOLD. Contracting the covariant spin-two projector at arbitrary momentum gives ½·s·n·(k₂²+k₃²) for one curl component and (2/3)n² for the time-time pair, n = \|k\|². The angular average of the first is s·n²/3, as in (1). Kernel: `covariant_curl`, `covariant_time` |
| Limit order | HOLD. Mesh, then period, then train separation and character, then spatial increments, then physical time. The averaging in (16) stays inside the mesh step. No step exchanges physical time with a cutoff |
| Scale range | (2), (5): all 0 < T < U and all integers a ≤ b. (21): all a > 0 and integers m ≥ 2. (25): only a below an onset that depends on the order k |
| Paid inputs used | (1) and ρ((0,1]) < ∞ (2514-T check:194–200, D28 check:58–80). Simultaneous plaquette cost (2514-R:185–202, check C10). Polynomial mark size (2514-R:297–302, check C15). Mesh limits of differences (N/PerturbativeMatching/VolumeLimits:67–85). I re-read these and did not redo them |
| N3, N4 of check 0 | not used by INPUT (only INPUT:13, "No N3 or N4") |

## 3. What changed in the bound, and what is unpaid

Put R_j = log(X(t_*)/X(t_j)), for X(t_*) > 0.

| | Before (D28:335–362) | After INPUT (5)–(8) | Needed for E |
|---|---|---|---|
| Every late t | X = o(t²) | X = o(t²) | – |
| Sum over octaves | none | Σ z_j ≤ (2⁹/log 2)·[B(t_{−1}) − B(∞)] | – |
| Best octave in [t_n, t_{2n}] | X = o(t²) | X = o(t²/log t) on all of it | X → 0 along one sequence |
| In R_j | R_j + 2j log 2 → ∞ | Σ_j exp(−R_j − 2j log 2) < ∞ | limsup R_j = ∞ |

E needs the whole deficit 2j log 2 at infinitely many j. INPUT pays a little more than log j of it, for at least one j in each [n, 2n). The paid share tends to zero.

**Effect on the consumers: none yet.** Row 2529 with I₁, and theorem (1) of PLAN with P, both need y itself to become small at some late time. Even on the good octaves the new bound allows y to grow almost like t/√log t.

**New proved input: none.** INPUT:135 states that the gain comes from an existing premise, and that is right. My section 11 (C1) shows more: finiteness of I_T is equivalent to ρ((0,1]) < ∞. **Strictly weaker sufficient input: none separated,** and INPUT claims none (INPUT:135, 430). The target in INPUT:304 is an equivalent form of E, not a weakening.

## 4. Line by line, with the second route used

**4.1 Premises and (1), INPUT:17–32. HOLD.** See the binding table. The localization at INPUT:24 works for a character with no atom, because each reading is continuous in the character and the mollified denominators are positive. The null part has numerator p_μp_νp_ρp_σ and drops out of the curl. Kernel: `scalar_drops`.

**4.2 Floor, INPUT:34–42. HOLD.** *Second route:* G(z) = ∫₀^∞ u^{z−1}I(u)du = (15π/8)Γ(z)Γ(z+3), from the Beta integral and the duplication formula. Hence A = G(2)/3 = 15π. The kernel confirms the integer values n = 1..12 (`mellin_integers`, `constants`). The remarks on mixtures and on a decoupled translating factor are correct and are used only to limit scope.

**4.3 (2)–(4), INPUT:44–104. HOLD.** Three second routes.
- *Bessel form.* With a = √u: I₁ = πaK₁(2a), I₃ = (3π/2)a²K₂(2a), I₅ = (15π/4)a³K₃(2a). Then 4I = 20I₃ + 15uI₁ is the recurrence aK₃ = aK₁ + 2K₂, and L(L−6)I = 4uI follows from (aⁿKₙ(2a))′ = −2aⁿKₙ₋₁(2a). Kernel: `bessel_kernel`, `bessel_radial`.
- *Tonelli instead of differentiation.* Let Φ(x) = ∫_x^∞ I(u)du. Then (6I + 5uI₃)/8 = Φ/4, so I_T = (1/6)∫Φ(T²s)dρ(s) and B(T) − B(∞) = I_T + ¼∫Φ(T²s)dρ₀(s). This is (2) with its exact surplus, and it needs no boundary term.
- *Covariant tensor sum.* At arbitrary **k**, six times the spin-two numerators of H, A and K are 4n²+10ns, 4n² and 4n². So 3H−2A−K = 5ns, and the scalar and null shells cancel. Kernel: `covariant_cost`, `scalar_drops`. The author's proof boosts along one axis.

The radial identity at INPUT:81–87 is also right: d/dr[r⁷e^{−2tE}] = (7r⁶ − 2tr⁸/E)e^{−2tE}.

**4.4 (5)–(8) and INPUT:137. HOLD.** c is nonincreasing, so Z(v) ≥ 2⁻⁸Z(t) for v in [t/2, t]. Each supremum is therefore paid by two neighbouring octave integrals, and C = 2⁹/log 2 is right, including the values between grid points. In (6), n octaves contain ⌊n/h⌋ ≥ n/(2h) disjoint runs, and the least run gives the claim, uniformly over the chosen interval. On that interval log(t/t_*) ≤ 2n log 2, which gives the stated o(t/√log(t/t_*)). (7) and (8) follow from (5). Kernel, as complete finite statements in any ordered commutative ring: `octave_sum`, `quiet_run`, `half_runs`, `late_gain`. The atomic example at INPUT:137 gives g_jz_j ≥ I(1)/3, as claimed.

**4.5 (9)–(11), INPUT:147–189. HOLD.** Every side of the torus is the period times the denominator, and 4 divides the period (N/CutoffTrajectory:35), so the two-row cut exists. Given the two rows, the open halves are independent mirror copies, and the plaquettes inside the rows are common factors. The exchange σ preserves Haar measure because, for fixed tree variables, it only permutes translated Haar links. It exchanges the marks by gauge invariance (N/CorrelationHierarchy:16–22) and translation (N/LatticeFields:55–57). (10) is an identity on each two-point orbit, also at fixed points. *Second route:* sums over orbit lists of any length, in the kernel (`orbit_response`, `orbit_mean`).

**4.6 (12), INPUT:191–202. HOLD, given 2514-R (11).** In the tree frame each link of the enlarged cube is a loop filled by boundedly many plaquettes, so |Δ| ≤ C_st·β·ΣH_p. With α = 1/(8C_st) the first bound is 2514-R (11). Its condition, log β divided by the side bounded, follows from the logarithmic running. The second bound is Markov's inequality. The measure contains no marks, as INPUT stresses.

**4.7 (13)–(15), INPUT:204–242. HOLD.** For (13): Schwarz on the cut, then ‖e^{−aE} − e^{−bE}‖ ≤ ∫_a^b ‖tEe^{−tE}‖dt/t and f(a) ≤ f(t/2) for t ≤ b ≤ 2a. The constants 2·2⁴ and 10·2⁸ are right. *Second route for (14):* for one exponential f = e^{−2tE} both sides depend only on TE. Their Mellin transforms are the case f = t^{−p}, p > 8, where the two lines become p(p+1) = 72+(9+p)(p−8) and 100−20p+p(p+1) = 12+(p−11)(p−8). Uniqueness of the Mellin transform gives every E, and (14) is linear in f. Kernel: `power_laws`. (15) is Schwarz applied to the derivative of a squared norm.

**4.8 (16)–(17), INPUT:244–274. HOLD.** I rechecked five points.
- The translated cubes are disjoint, so one use of 2514-R (11) covers all N₀ of them.
- Conditional Jensen and Markov give failure probability at most e^{−N₀}.
- At least half the indices survive (kernel: `half_good`), so the weights are at most 2/N₀. Then η₁ = sech²(L₁)/2 follows by Markov.
- The translation error is O(m₀^{−1/2}): O(√m₀) steps, each O(1/m₀) in cut norm. Uniformity over intermediate positions follows because N/PerturbativeMatching/VolumeLimits:77–80 covers arbitrary convergent grid sequences.
- The omitted cuts cost at most C₄m₀^{C₅}e^{−N₀/2}.

All weights depend on the cut only, so both mirror halves can use them. (17) is the orbit identity after centering. Kernel: `centered_response`.

**4.9 (18)–(20), INPUT:276–304. HOLD, except one sentence.** The one-step bound gives r ≥ −4 log λ, which agrees with D28 (21). (20) is equivalent to d_* ≥ θ_λ, not only necessary (kernel: `criterion`). The rounding cost 2¹⁰ at INPUT:304 is right. *The sentence, FAIL as written:* INPUT:284 says that the one-step bound "summed on doublings" gives (8). Summing it gives only R_j ≥ −4j log 2, which allows X(t_j)/4^j = 4^j (kernel: `one_step_only`). (8) comes from (5), as INPUT:129 itself says.

*The finite example at INPUT:302* was not in the author's kernel file. I built it completely for λ = 2 and bias d₀ = 1/2: three cuts with weights 1/4, a₂−b², 3/4−(a₂−b²) and (u,v) = (2,2b), (0,1), (0,0), one sign, and an independent mirror sign. The kernel verifies positive weights, all three products of (9), the response (10), E(1−d²) = 3/4, and D/S = 1023/1025 = θ₂ for radiation. For the density s^{−1/2} it gives D/S = 511/513 < θ₂. Kernel: `model_radiation`, `model_wrong_sign`, `biased_sign`. The controls in `model_controls` show that these tests can fail.

**4.10 (21)–(23), INPUT:306–337. HOLD.** *Second route:* the filter as explicit integer polynomials. The full sum is x^J coefficient by coefficient for J = 1..9 (`filter_full`), the truncated one is not (`filter_control`), and the norms are at most 7ⁿ (`cheb_norm`, `filter_norm`). The tail bound uses cosh(z/2)^{2J} ≤ e^{Jz²/4} at z = 2n/J. In (22), n²/J = n/(m−1), which gives the error 2m⁻². (23) is a rearrangement, and |W−1| is (21) applied to the constant.

**4.11 (24)–(26) and INPUT:368. HOLD.** (24) is the triangle inequality with Σ|p_j| ≤ 7ⁿ. (25) follows from the shape-derivative estimate, whose constant is uniform in the character and in the field vector (N/PerturbativeMatching/Correlations:47–55). The two spatial derivatives supply the missing a². (26): the alternating functional gives (1−1/e)^ℓ on the target and at most (m−1)^{−ℓ} on each monomial. With ℓ = ⌊log m⌋ the norm grows faster than any power of m. INPUT:368 is correctly limited to fixed order k.

**4.12 (27) and the flat pair, INPUT:370–395. HOLD at the scope of positive covariant two-point laws.** *Second route:* from the closed form, G has simple poles at 0, −1, −2 and double poles from −3 on. The double zeros of K(2−z) cancel all of them, and simple zeros would not. The affine-hull argument for finitely many constraints is right, since the constraint vectors tend to 0. Both densities are nonnegative.

**4.13 Checks and stop, INPUT:397–432. HOLD.** The kernel scope stated there is accurate. About 16 percent of the text explains obstructions, within the footer's limit of a fifth. The criterion of the first test is stated before its calculation (INPUT:15).

## 5. Advertised errors

| Lines | Error claimed | Verdict | Reason |
|---|---|---|---|
| 38, 42 | O(t¹⁰e^{−mt}) from the gapped part | HOLD | c_rest(2t) ≤ e^{−mt}c_rest(t) |
| 58 | no error of either sign in (2) | HOLD | the surplus is exact, 4.3 |
| 237 | boundary terms vanish | HOLD | 0 ≤ τ(t) ≤ (2⁹/e)·Z(t/2) |
| 251, 262–265 | O(m₀^{−1/2}) and C₄m₀^{C₅}e^{−N₀/2} | HOLD | mesh step only; constants depend on the experiment and the period |
| 318 | 2m¹⁰X(a)e^{−n²/J} | HOLD | both tails of 2J fair signs |
| 324 | O(m⁻²) at fixed a, times up to O(a√(m log m)) | HOLD | L₂ = 12 log m |
| 330, 335 | 2m⁻², and \|W−1\| ≤ 2m¹⁰e^{−n/(m−1)} | HOLD | 4.10 |
| 343, 352 | (24), (25) | HOLD | k fixed first, then a small |
| 366 | δ ≤ 2m⁻¹² | HOLD | from (22) |
| 370–389 | flat beyond every power, with derivatives | HOLD | all poles cancelled, Gaussian decay of K |

## 6. Register

"Unpaid" is the first step missing between the claim and E.

| # | Claim | INPUT lines | Verdict | Assumptions | First failure or unpaid step | Consequence |
|---|---|---|---|---|---|---|
| 1 | Binding, selection, (1) | 17–32 | HOLD | N as cited; rows 2519, 2529 | none | all later items live on the selected vacuum |
| 2 | Floor control, A in (0,∞) | 34–42 | HOLD | positive spectral data | none; A = 15π | positivity alone cannot give E |
| 3 | (2), (3) | 46–87 | HOLD | (1), polynomial growth, ρ((0,1]) < ∞ | weight t⁻² | finite late sum |
| 4 | (4) exact spin-two cost | 89–104 | HOLD | same | same | scalar loss isolated |
| 5 | (5) octave suprema | 108–114 | HOLD | (2), c nonincreasing | same | total bound at all late scales |
| 6 | (6) quiet runs | 116–123 | HOLD | (5) | saving is only logarithmic | one octave per [t_n, t_{2n}] |
| 7 | (7) and its sharpness | 123–127, 137 | HOLD | (5); atomic measures | same | no better gain sequence from ρ alone |
| 8 | (8) | 129–135 | HOLD | (5), X(t_*) > 0 | about 2j log 2 − log j | compare section 3 |
| 9 | (9) cut products | 149–161 | HOLD | reflection, ordered limits | none | exact finite formulas |
| 10 | Exchange σ and (10) | 163–178 | HOLD | gauge invariance, disjoint cubes | none | exact action response |
| 11 | (11) | 178–189 | HOLD | (9), (10) | sign of D − θS | E becomes a signed question |
| 12 | (12) | 191–202 | HOLD | 2514-R (11), running of β | none | bare cost uniform |
| 13 | (13) | 204–227 | HOLD | (9), (2) | absolute values, weight t⁻² | no sign information |
| 14 | (14), (15) | 229–242 | HOLD | (1), (5) | same | sizes and variation only |
| 15 | (16) | 244–265 | HOLD | (12), mesh limits, 2514-R (16) | none | uniform denominators, error vanishes at the mesh step |
| 16 | (17) | 267–274 | HOLD | (10), (16) | signed pairing with p₊ | the exact place where the sign is needed |
| 17 | (18), (19), one-step bound | 278–292 | HOLD | (9) | component along the projected mark | E ⇔ limsup Σr = +∞ |
| 18 | "Summed on doublings I get (8)" | 284 | FAIL as written | one-step bound only | gives only R_j ≥ −4j log 2 | none: (8) holds by (5); correct the sentence |
| 19 | (20), Schwarz is not enough | 294–300 | HOLD | (17) | alignment | first attack does not decide one interval |
| 20 | Finite example | 302 | HOLD | orbit law, (16), (9) only | not a gauge law | that inference is invalid |
| 21 | Grid form of the target | 304 | HOLD | c nonincreasing | the target itself | equivalent to E |
| 22 | (21) | 310–321 | HOLD | (1) | none | late reading from earlier ones |
| 23 | (22), (23) | 323–337 | HOLD | (21) | sign of the sum in (23) | E as a signed sum over [a, 2a] |
| 24 | (24), (25) | 339–354 | HOLD | matched run, fixed k | factor m¹⁰7ⁿ | no useful late bound |
| 25 | (26) amplification | 356–366 | HOLD | sup-norm errors on E ≥ 0 | not a bound on the true remainder | the uniform-error reading fails |
| 26 | Fixed orders cannot pay | 368 | HOLD at fixed k | release quantifiers | growing k not decided | same |
| 27 | (27), flat pair | 370–395 | HOLD | positive covariant two-point laws | no field algebra | short-distance asymptotics cannot decide E |
| 28 | Kernel report | 399–428 | HOLD | – | analysis not in kernel | section 10 |
| 29 | Exhaustion | 430 | HOLD | PLAN:194 | – | K4 for ordinary rounds |
| 30 | **E on the Wilson vacuum** | 9, 432 | **OPEN** | – | limsup Σ_{j<n} r(t_j,2) = +∞ | P goes next, E stays a target |
| 31 | INPUT claims no new Wilson input and no strict weakening | 135, 430 | HOLD, none found | – | – | improved bound, no new input |

## 7. Adverse tests: evidence and exact scope

| Test | Evidence | What it excludes | What it does not say |
|---|---|---|---|
| Floor ε ds (36–42) | closed form | any proof of E that uses only positivity, (1), growth and the bounds on the reading (2)–(8), (13)–(15), (21)–(24) | nothing about the SU(2) law |
| Atoms with Σ1/g_j < ∞ (137) | direct | a better gain sequence in (7) from local finiteness alone | no optimality for Wilson |
| Finite orbit model (302) | kernel, λ = 2; general algebra `biased_sign` | the inference "orbit law, (16) and the products (9) give the sign" | not a lattice gauge law; the true sign is undecided |
| Densities s^{−γ}, 0 < γ < 1 (302) | scaling, X ∝ t^{2γ}; kernel for γ = 1/2 | an upper bound on X from the same data | same |
| Amplification (356–366) | (26) | recovery of a late reading from [a,2a] with errors bounded only in sup norm | not a lower bound on the actual signed remainder |
| Fixed-order matching (368) | release quantifiers | payment by (25) at any fixed order | orders growing with m are not decided |
| Flat pair (370–395) | (27), Mellin poles | deciding E from short-distance asymptotics to all fixed orders plus finitely many readings | no matched algebra or higher Wilson moments |

None of these is a counterexample to E on the Wilson vacuum. Each may be used only against the inference in its third column.

## 8. Kinds of failure, labels and repair

- **False statement:** none among INPUT's results. The sentence at INPUT:284 gives a wrong reason for (8), which is true. No K1.
- **Broken proof:** none, since (8) is proved from (5) at INPUT:129. No K2.
- **Spent methods:** two, each K3 at the scope of section 7. (i) Getting the sign from the orbit law with uniform action cost. (ii) Reading late times from short ones with uniform or fixed-order errors.
- **Resource stop:** none. The run took one session of 29 minutes, but PLAN:194 counts completed attacks, not minutes, and both were completed.
- **E:** K4 for ordinary rounds (rows 2528 and 2574), a judgment under FINISH rule 13(c) and PLAN:193–194. The target stays OPEN. K4 does not close it.

**Repair: none designated.** FINISH rule 13(g) makes a K4 whose last failure was K3 formally eligible for one repair by a different model. PLAN:197 also requires one precise changed obligation and a surviving estimate that pays for it. I looked for one in each attack.
- *First attack.* The survivors are (16) and (17). The changed obligation would be a signed lower bound on the pairing of the centered response with p₊ whose sum is unbounded. That is E again, and text R excludes "the same unpaid estimate" (PLAN:176).
- *Second attack.* The survivor is (21). ARGUED: even if constants grew only factorially with the order, the best truncated remainder would be a power of a. (26) amplifies by exp(c(log m)²) with m ≥ 1/a, which is larger. The flat pair shows that short-distance data of this kind cannot decide E at all.

The one repair right on E therefore stays unused. It would need a finding that this check does not have.

**Corrected wording, INPUT:284.** Replace "Summed on doublings I get (8)." by "Summed on doublings this gives only R_j ≥ −4j log 2. The stronger statement (8) comes from (5)."

## 9. Dispatch under PLAN §3

**P goes next** (PLAN:196). The condition of check 0, that E is not refuted, is met. Conditions for sending it:

- *Text.* Text P with the corrected sentence of check 0 §9 for PLAN:152, and rule 4 with the corrected sentence for PLAN:195. In the footer: at most about a fifth of the run on obstructions, and the criterion of the first test stated before it is run.
- *Witness.* Each defining SU(2) matched choice, with constants that may depend on it. INPUT fixes no special choice, so nothing narrows it.
- *What P may use from INPUT:* the HOLD items of section 6 at their scopes. *What they do not give P:* smallness of y. On the quiet octaves a bound l ≤ K·y^α would give only l = o((t/√log t)^α). Theorem (1) still needs E. Only inf l(t) = 0 would finish without it.
- *Not to be used by P:* section 11 below, and N3 or N4 of check 0.

**Not permitted by this check:** R, another E round, or a new sufficient condition for E in place of E.

**After P and its check** the packet's author slots are used, and PLAN:198 calls for a new decision. If one of the free runs still going (row 2570) returns a result on the crux, the same rule applies earlier.

**Registry** (`test-registry.md` has no entry for E, and still none for the K4 on M of row 2544). Suggested line: "Line E of the row 2569 plan, late dip: round one row 2528, round two row 2574. T-06 (rule 13(c),(g)) with PLAN:193–194, checked by row 2575. K4: ordinary attempts end. E stays OPEN. Last failures: two K3 at the scopes of row 2575 section 7. No repair designated."

## 10. Kernel work and its exact scope

**Author's file, replayed.** `check-2575/AuthorE.lean`, identical to `E.lean` by hash. Lean 4.36.0, exit 0. The 19 axiom lines are identical to INPUT:409–427 (`author-1.log`). It checks ring identities behind (2)–(4), (10), (11), (14), (17), (20), the filter recurrence, the finite difference for (26), the coefficient step, and the octave sum. It does not check the integrals, the probability estimates, the example at INPUT:302, the choice of vacuum, or E.

**My file.** `check-2575/Check2575.lean`, SHA-256 `46f9939f749b213c2f8bac329b6732a2668826829b86584ecdf1d0c41dd99020`, 37 theorems, exit 0, no `sorry`, no `native_decide`. The statements differ from the author's.

| INPUT | My theorems | What the kernel checks |
|---|---|---|
| (1)–(4) | `bessel_kernel`, `bessel_radial`, `covariant_cost`, `covariant_time`, `covariant_curl`, `scalar_drops` | algebra, given the Bessel recurrences; tensor sums at any momentum |
| (5)–(8), 284 | `sum_mono`, `octave_sum`, `sum_split`, `sum_blocks`, `least_index`, `copies_le`, `term_le`, `quiet_run`, `late_gain`, `half_runs`, `one_step_only` | full finite forms, any length, any ordered commutative ring |
| (10), (17) | `total_congr`, `orbit_response`, `orbit_mean`, `total_linear`, `centered_response` | any finite list of two-point orbits |
| (14) | `power_laws` | both identities on every power law |
| (16) | `half_good` | the index count only |
| (20), 302 | `criterion`, `biased_sign`, `model_radiation`, `model_wrong_sign`, `model_controls` | the equivalence; the complete finite example for λ = 2 |
| (21) | `filter_full`, `filter_control`, `cheb_norm`, `filter_norm` | explicit polynomials: J ≤ 9, k ≤ 14, J ≤ 8 |
| (27), A, constants | `mellin_integers`, `constants` | integers n ≤ 12; arithmetic |
| my C2 | `laguerre_moment`, `laguerre_norm` | ℓ ≤ 9 only |

**Outside the kernel:** every integral and limit, conditional expectations on the Wilson law, 2514-R (11), the release, the selection of the character, and E.

`check2575-2.log`, verbatim:

~~~text
'Check2575.bessel_kernel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.bessel_radial' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.covariant_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.covariant_time' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.covariant_curl' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.scalar_drops' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.power_laws' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.total_congr' depends on axioms: [propext]
'Check2575.orbit_response' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.orbit_mean' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.total_linear' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.centered_response' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.biased_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.sum_mono' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.octave_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.sum_split' depends on axioms: [propext, Classical.choice, Quot.sound]
Check2575.lean:222:0: warning: automatically included section variable(s) unused in theorem `Check2575.sum_blocks`:
  [LE R]
  [LT R]
  [IsLinearOrder R]
  [LawfulOrderLT R]
  [OrderedRing R]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [LE R] [LT R] [IsLinearOrder R] [LawfulOrderLT R] [OrderedRing R] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
'Check2575.sum_blocks' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.least_index' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.copies_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.term_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.quiet_run' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.late_gain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.half_good' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.criterion' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.half_runs' depends on axioms: [propext, Quot.sound]
'Check2575.model_radiation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.model_wrong_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.model_controls' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2575.filter_full' does not depend on any axioms
'Check2575.filter_control' does not depend on any axioms
'Check2575.cheb_norm' does not depend on any axioms
'Check2575.filter_norm' does not depend on any axioms
'Check2575.mellin_integers' does not depend on any axioms
'Check2575.constants' does not depend on any axioms
'Check2575.one_step_only' depends on axioms: [propext, Quot.sound]
'Check2575.laguerre_moment' does not depend on any axioms
'Check2575.laguerre_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

## 11. My own new arguments. Unchecked; not premises for any job

**C1. (2) and the old premise are the same information.** Φ(x) = ∫_x^∞ I du = (15π/4)x²K₄(2√x) is positive, decreasing, at most Φ(0) = 45π/4, and decays exponentially in √x. Since I_T = (1/6)∫Φ(T²s)dρ(s), and ρ has polynomial growth, I_T < ∞ if and only if ρ((0,1]) < ∞. The verdict "no new input" does not depend on C1: INPUT derives (2) from the old premises.

**C2. Amplification for any combination of earlier times, not only polynomials.** Let ν be a finite signed measure on [a, κa], T = ma, 1 < κ < m, with |∫e^{−sE}dν(s) − e^{−TE}| ≤ δe^{−aE} for all E ≥ 0. Then for every ℓ ≥ 0, ‖ν‖ ≥ r^{−ℓ}(2^{−ℓ−1} − δ) with r = (κ−1)/(m−1).
*Proof.* Put v = (T−a)E, multiply by the Laguerre polynomial L_ℓ(v)e^{−v} and integrate. Use ∫₀^∞ L_ℓ(v)e^{−(1+x)v}dv = x^ℓ/(1+x)^{ℓ+1} and ∫|L_ℓ|e^{−v}dv ≤ 1.
*Consequence.* For κ = m^θ with θ < 1 and δ = m^{−12}, the norm is at least exp(c(1−θ)(log m)²). A window of times that ends a factor m^{1−θ} before T loses more than every power of m.

**C3 (ARGUED). Nothing in INPUT §3 separates SU(2) from U(1).** (12), (16) and (17) use a compact group, Haar measure, reflection, the pressure bound, locality and mesh limits. The same estimates would hold for weakly coupled compact U(1) with such limits. An argument that proves E must use some fact that fails there, as G1′ of BRIEF already demands.

**C4. (6) has the best possible rate on positive spectral data.** Let ε_n → 0 and 1 ≤ h(n) ≤ n be prescribed. Choose n_k with Σε_{n_k} < ∞ and disjoint blocks [n_k, 2n_k). For n = n_k put an atom of mass ε_n·h/(2n) at s = t_j^{−2} for every h-th octave j of the block. The total mass is finite. Every run of h octaves inside [t_n, t_{2n}] contains an atom, so sup Z ≥ I(1)·ε_n·h/(6n) on it. So the o(h/n) for Z in (6) cannot be replaced by any prescribed rate ε_n·h/n on the strength of (1) and local finiteness alone.

## 12. Numerical guides (floating point unless stated; never a proof step)

All logs are in `check-2575/`.

| Script | Result |
|---|---|
| `guide_kernels.py` | Bessel forms agree with quadrature to 4·10⁻¹⁵; Φ, G and A to at least 8 digits |
| `guide_section2.py` | no violation of (2), (5), (13), (15) on test measures; equality in (2) for the floor. **Its preset identity test printed FAIL:** error 3.5·10⁻⁷ against a limit of 10⁻⁷ |
| `guide_ident.c` | written to find the cause of that FAIL: the same identities reach 4·10⁻¹⁵ when the quadrature is refined, so the cause was my coarse grid |
| `guide_filter.py` | exact rationals, m = 3, 5, 8: tail mass, error, 2/m², coefficient bound and (26) all consistent |
| `guide_flat.py` | with double zeros (27) agrees on the contour lines Re z = 0.6, −1.5, −3.5, −5.5, except that the last line loses digits to cancellation at larger t (2 percent at t = 0.5, 10⁻⁴ at t = 0.3); with simple zeros it breaks beyond the double pole at −3; Φ(100)/A = 1.00002 |
| `guide_swap.c` | random SU(2) links in four dimensions: σ is an involution, exchanges the marks to 2·10⁻¹⁴, changes only boundary faces; \|Δ\|/(β·ΣH) stays below 0.46 as links approach the identity. Random links, not the Gibbs law |

## 13. Not verified

- The release was read, not built. Its theorems, including Y/Work/D01, are CITED.
- 2514-R (11) and (16), the spectral formula (1) and theorem (1) of PLAN are used at the scope of their own checks.
- No computation here samples the actual Wilson measure.
- The count of E as round two is taken from check 0.
- That no repair exists is not proved. I found no candidate that meets PLAN:197.

## 14. Run record

- Lean: three jobs, one at a time, each after `pgrep -x lean` showed none running, with 75 percent of memory free each time. Flags `-j1 -M 4000`, version 4.36.0. Author's file: exit 0. My file: run 1 with 34 theorems, exit 0; run 2 added two controls and `half_good`, 37 theorems, exit 0. Sources, hashes and logs of both runs are kept.
- Numerics: single-threaded, `nice`, small. One preset test failed, as reported in section 12. The two C programs were built with `clang`; I removed the binaries and kept the sources and logs.
- No ssh, no other agent, no network, no commit, push or post. Nothing outside this folder was written.

RESULT: CONFIRMED on paper, line by line, with second derivations and at their stated scopes: INPUT (1)–(27), in particular the summable late total (5), a full octave with y(t) = o(t/√log t) in every range [t_n, t_{2n}] (6), the controlled Wilson exchange (16)–(17), and the reconstruction (21)–(23), for the selected vacuum of every SU(2) matched choice. FAILED: neither E nor its negation is proved; the two attacks on the remaining two powers of t do not lower the bound (two K3 at exact scope, no K1, no K2), and one unused supporting sentence (INPUT:284) fails as written and needs correcting. No new Wilson input and no strict weakening; a radiation floor of any fixed strength passes every bound on the reading. DISPATCH: P next, with check 0's corrected text; no repair and no further ordinary round on E, which stays OPEN. First unproved step: limsup_n Σ_{j<n} r(t_j,2) = +∞ for the actual paired Wilson response, equivalent to E.
