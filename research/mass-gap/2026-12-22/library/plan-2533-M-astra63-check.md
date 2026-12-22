# Check of the row 2533 plan, run M (row 2543) — row 2544

Checker: Claude Opus 5.6, max effort, fresh session, not the author. Session start 2026-12-21.
INPUT = `LANE/library/plan-2533-M-astra63.md`. BRIEF = `LANE/committee-Y/BRIEF-2543.txt`. PLAN (also P) = `LANE/library/next-plan-2533-astra63.md`. HN = `LANE/library/plan-2533-H-astra63.md`. N = the November release files as INPUT binds them. h = log 2, d_* = 10h.

STATUS: complete. Verdict (§§1–10) written 2026-12-22T04:14:21Z, before I opened row 2536's check, FINISH rows 2536, 2541 and 2542, or row 2529's check. What I found in them afterwards is in §11 only.

**Labels.** Unless marked otherwise, a finding is CHECKED: re-derived by me in this session. PROVED marks a complete written proof given here. CITED means taken from the named file and line. A guide is numerical and proves nothing.

## 1. Verdict

**M is OPEN.** INPUT neither proves nor refutes it, and says so.

**Every displayed result, (2)–(14) and (16)–(19), HOLDS** at its stated scope, conditional on the imports in §3. I re-derived each one, by a different route where the table in §4 says so.

**One supporting paragraph FAILS: INPUT:229.** It says constant vertex gauges "preserve the history". In a nonabelian group they conjugate the revealed links. The forest statement survives with a corrected gauge. The last sentence, "The same argument works on any step joining two components", has no valid argument behind it, and I have a counterexample to it in a small SU(2) model (§12, N2, my own and unchecked). No displayed result uses this paragraph.

**Nothing in INPUT is progress under rule 13(d).** (14), read through (15)–(17), is equivalent to M when all windows are taken together. INPUT calls it an equivalent test and claims no weakening.

**BRIEF's fallback is not delivered either.** It asks for "a uniform rise on a nonempty specified subrange". (9) is a rise on a region of two joint readings (a, G). No Wilson phase is shown to visit that region, and INPUT:153 says so. The region also excludes all sufficiently early times, which is where run J was to supply its entry.

## 2. M's quantifiers, tested one at a time

| Point | Finding |
|---|---|
| Absolute or relative | M reads only the ratio d, so normalization and energy unit cancel. (14) and (17) are ratios at one physical time. (12) bounds a *normalized* weight at time 2t; INPUT:179 rightly draws no absolute late reading from it. No step converts one kind into the other. |
| Every visit | Kept. INPUT:153 says (9) must cover "**every** visit, including returns, or be supplemented there". (11) uses the closure of all visits in the window. |
| Wait | One n and one δ per window. A later improvement after each single visit is weaker than M: `eventualIsNotUniform` (§6) has unbounded readings, an improvement after every visit and no uniform wait. INPUT does not confuse the two. |
| Delayed return to radiation | Covered by (11)–(12), including a failure at an actual visit. My explicit spectrum with d(1) = 10.5h never exceeds 10.0h at any of the next 44 doublings, although it satisfies (1) (guide, §5). |
| Nonempty entry | Not supplied. The nonempty set in INPUT is a set of readings (a, G), not of visits. |
| Threshold | None is available, so the full window form is the right target. If a level T were supplied, one success of (14)'s test with 2L ≥ T already gives d ≥ T at one time (`oneVisitReachesLevel`). |

## 3. Imported, paid, and the direction of each implication

**Imported (CITED, not re-proved here).**

* The November declarations on one witness, with INPUT's order of limits: mesh at fixed period, refined period, train spacing, character localization, spatial difference. INPUT:36, 59–65.
* (1): the positive spin-two form of C and t¹⁰C(t) → Y₀ > 0. INPUT:38–44, P:29–50, P:122–126.
* The polynomial size of a mark, through the statement YM Work/D01:90–94 as a hypothesis. INPUT:243.
* The consumer: "H and unbounded d ⇔ gap" (P:68–106) and m_W/2 ≤ m_phys ≤ m_W (HN:327–363).

**Paid by INPUT.** Real analysis on the class (1), giving (2)–(14). A finite-lattice SU(2) estimate with iterated limits, giving (16)–(19). **Not paid:** any lower bound that uses the Wilson dynamics, an entry, a threshold, or a visit of the phase to the region (9).

**Both directions hold.**

* (3), (10), and the two ends of (8) as sharp bounds over the class (1).
* M fails on a window ⇔ the closure of its visits contains a pair with (11), window by window.
* M for all windows ⇔ (14) for all windows. Kernel-checked from the two bounds in (13), d(2t) ≤ 2d(t) and Archimedes (`allWindows`).
* The same with "at least 1/4 + η" in place of "at least 1/2", again for all windows together (`quarterMargin` with `allWindows`).

**One direction only.**

* Ψ(a,G) < 1/a ⇒ a one-step gain. Not necessary for a given spectrum (INPUT:132, 322–323).
* A trap ⇒ Ψ ≥ 1/a, and a trap ⇒ (12).
* (14) on [l,L] ⇒ M on [l,L]. The converse uses M on [l,56L]; INPUT:209 says so.
* (19): concentration ⇒ growth. No converse is claimed, and INPUT:310 shows why its proof gives none.
* Entry and M ⇒ d unbounded (`entryEscapes`). P:104 uses only this direction.

**Same phase, same limits: yes.** The selection sits inside every normalizing square, the displaced and undisplaced marks share one train up to translation, and all ratios are taken in the innermost limits at fixed physical time. Nothing is uniform in the physical time w at finite cutoff; INPUT:241 says so.

## 4. Line by line

| INPUT | Claim | My route | Verdict |
|---|---|---|---|
| 44 | d > 6h; d(t)/t ↓ m_W | Same scaling; mean of a decreasing slope over [t,2t] | HOLD |
| 51–78 | (2), (3) | Different: moment recursion and power series, 4.1 | HOLD |
| 82–96 | (4) and the orbit constants | Same substitution, redone | HOLD |
| 98–104 | Monotonicity, convexity, sign of (5) | Different: zero counting for Laplace transforms, 4.2 | HOLD |
| 106–111 | (6) | Different: Riccati equation of K₂/K₃, 4.2 | HOLD |
| 114–132 | (7), (8), sharpness, envelope strictly decreasing in G | Different for the sign; chords redone; linear program as guide | HOLD |
| 136–151 | (9), (10), the 16/a form | Redone; table recomputed | HOLD |
| 153 | At most three doublings; nonempty region | Redone. A region of readings, not of visits | HOLD |
| 155–157 | One spectrum, no later improvement | Redone; an explicit spectrum built | HOLD, on class (1) only |
| 160–179 | (11), (12), trap ⇒ Ψ ≥ 1/a | Redone; recursion in the kernel | HOLD |
| 183–198 | (13) | Redone; 120 random spectra as guide | HOLD |
| 200–211 | (14), the converse, the 1/4 margin | Different: abstract ordered-field proof in the kernel | HOLD |
| 216–227 | (15), the exact mean zero, the train weights | Redone | HOLD |
| 229 | Gains vanish on a forest | True, but not for the reason given, 4.4 | Reason FAILS, conclusion HOLDS |
| 229 | "any step joining two components" | 4.4 | FAIL |
| 231–278 | (16)–(18) | Redone with an explicit c = 1/4; guide for the size | HOLD, limit statement only |
| 243 | ‖F‖∞ ≤ M^{P₀} on the fine tail | Followed through the cited YM files | HOLD, given the D01 statement |
| 281–306 | (19) | Different: weighted squares, sharper constant, 4.5 | HOLD |
| 310 | Why the strip route stops | Redone: averaging over all translates keeps every displacement inner product and spreads the mass evenly | HOLD |
| 312 | The missing estimate | Compared with (13), (14) | Correctly stated |
| 317–323 | UV limitation, three spectra | Redone | HOLD |
| 325–334 | Table of controls | Read against the scope of (1) | HOLD as ARGUED |
| 336 | Consumer | Forward and backward steps matched to P and HN | HOLD, conditional |

### 4.1 (2) and (3) without the seven-dimensional sphere — CHECKED

Put I_k(t) = ∫₀^∞ p^k e^{−tE} E⁻¹ dp on one mass. Since p dp = E dE, one integration by parts in E gives I_{k+2} = −((k+1)/t) I_k′. By (1), C is a mixture of I₆.

Average cos(p·x) over the ball with weight 1 − |x|²/r². The coefficient of (−1)ⁿ(|p|r)²ⁿ is 15/((2n+1)!(2n+3)(2n+5)). By the recursion, I_{6+2n} = (−1)ⁿ·7·9⋯(2n+5)·((1/t)d/dt)ⁿ I₆. The identity `weightedAverage`, proved for every n, turns the product of the two into 1/(2ⁿn!). So the average equals Σₙ (r²)ⁿ/n! · (d/d(t²))ⁿ C(t) / C(t). That is the Taylor series of C(√(t²+r²))/C(t) for r < t. Both sides are real analytic in r, so the identity holds for all r, in particular at r = √3 t.

The uniform ball multiplies the n-th coefficient by 1 + 2n/5, which is D + rD′/5. The sphere multiplies it again by 1 + 2n/3 (`averageOperators`). With r² = 3t² this gives the factor 3/20 (`uniformReading`).

### 4.2 The signs behind (5), (6) and (8) without determinants — CHECKED

For real c₀,…,c₃ put f(x) = c₀K(4,x) − 8c₁K_u(4,x) + c₂K(1,x) + c₃K(16,x) = ½∫v²e^{−x/(4v)}H(v)dv, with e^{4v}H(v) = c₀ + 8c₁v + c₂e^{3v} + c₃e^{−12v}.

The second derivative of the last expression has at most one zero, so H has at most three sign changes. In the variable 1/(4v), f is a Laplace transform of a density with at most three sign changes. Dividing by an exponential and using Rolle's theorem once per sign change shows that a nonzero f has at most three zeros on [0,∞), counted with multiplicity, with a zero at x = 0 counted once. The density decays like the inverse fourth power of that variable, which allows the derivatives needed at x = 0.

* With c₃ = 0 or c₂ = 0 the same count gives at most two zeros. So the graphs of A and B over y meet a line at most twice. As A/y → ∞ and B decreases to 0, both are strictly convex. Dropping one more term gives strict monotonicity.
* Take c₃ = −1 and let p = c₀ + c₁y + c₂A touch B at k and meet it at 6. Then c₂ is a ratio of two positive convexity gaps. The three zeros are used up, p − B → +∞, and a double zero does not change the sign. So B < p away from the contacts. This is the upper half of (8).

For (6), an orbit has C_m(w) ∝ w⁻³K₃(mw), so g = 6 + xr with x = wm and r = K₂/K₃. Here r′ = r² + 5r/x − 1. For ρ = 1 − 5/(2x) the slope exceeds the right side by 35/(4x²) (`riccatiBarrier`). If r were below ρ anywhere, ρ − r would grow at least exponentially, but both are bounded at infinity. With K₂ < K₃ for the other side, x − 5/2 ≤ xK₂/K₃ ≤ x, which is (6).

### 4.3 The truncation (16)–(18) — CHECKED

The per-link algebra is f − N₀R = f(1 − DR) + (N − N₀)R with N = Df. I checked these points separately.

* cos²(u/2) ≤ e^{−u²/4} on [0,π], so c = 1/4 is an explicit choice.
* Beyond θ = 1/K the first scale with 2ʲθ ≥ 1 has 2ʲθ ≤ max(2,π), and A_* is exactly what is needed to pay (B+K)θ (`tailExponent`).
* The degree is of order KJ (`kernelDegree`).
* The error is relative to the exact gain V, plus a remainder that beats the O(M³) links at fixed period. The estimate is uniform over histories.

**Practical limit (guide).** With c = 1/4 and B/K = 2.23 the averaged error e^{Bθ} − 1 is still 0.54 at J = 48, that is at 1 + log M ≈ 2⁴⁸. So (16) is a statement about the limit and gives nothing at an attainable cutoff. INPUT claims no rate, so this is not an error.

### 4.4 INPUT:229 — FAIL in part

**The text.** "For any prefix spanning a forest the gains vanish there. Independent constant vertex gauges on the previously disconnected components preserve the history and the gauge-invariant mark, and Haar-randomizing one of them makes the joining link independent uniform conditionally on the history and the mark. The same argument works on any step joining two components."

**First unsupported inference (PROVED).** A constant gauge g maps a revealed link v to gvg⁻¹. This equals v exactly when g commutes with v (`constantGaugeIff`), and it does move links in SU(2) (`constantGaugeMovesLinks`). So the history is not preserved, already on a tree with one link.

**Least repair (PROVED).** On a tree component, let V_x be the transport from the vertex x to the root and use g_x = V_x h V_x⁻¹. This fixes every revealed link for every h and any group (`covariantGaugeFixes`). As h runs over Haar measure, so does g_x. So the joining link is uniform given the history, the conditional mean of the mark cannot depend on it (`treeStepHasNoGain`), and the gain is zero. The forest sentence is therefore true.

**The last sentence.** The repaired gauge exists only if h commutes with every holonomy of its component. If both components carry a loop with noncentral holonomy, no such free h exists. The gauge-invariant reading Re(aUbU⁻¹) then depends on U at fixed a, b (`jointGaugeInvariant`, `jointDependsOnLink`). N2 in §12 turns this into a positive gain in a small reflecting SU(2) model. For INPUT's own mark on the four-dimensional torus I show only that no reason for vanishing has been given.

**Reach.** Nothing in (15)–(19) or (14) uses the paragraph. INPUT:310 mentions only that forest terms can be removed, and that is true. Repaired wording: "covariantly constant vertex gauges on a tree component … any step in which at least one of the two components is a tree".

### 4.5 (19) without total variation — CHECKED

Let a_j be the block norms to the right of the best strip and b_j those to its left, with b₀ = a₀ and Π = a₀². For 0 ≤ ρ ≤ 1, summing (a_{j+1} − ρa_j)² ≥ 0 on each side bounds the overlap 1 − J of v with its translate. Optimizing over ρ gives Π² + (1−J)² ≤ 1 when J ≤ 1, which implies Π² ≤ 2J for every J (`stripBound`, `inputForm`). This confirms INPUT's inequality by another proof with a better constant. The sharper form is my own addition, listed in §12.

I also checked the bookkeeping around it. A translation acts unitarily on the coefficient vector because the law of the reveal order is translation invariant and the column rule is covariant. The period limit must come first: on a short circle a uniform vector has J = 0 and Π > 0.

## 5. Attempts to falsify

All of this is numerical guide work. No verdict rests on it. Scripts and logs are in `check-2544/`.

| Target | Test | Outcome |
|---|---|---|
| (6), (8), table INPUT:343–348 | Own Bessel integrals, linear program over masses (`orbit.py`) | All printed digits reproduced. The program's maximum meets Ψ to five or six digits in six cases |
| (5) | 60 random minors | All negative |
| §3, no later gain | Explicit spectrum: a = 2^10.5, G = 12.3, soft part, one atom, UV tail (`spectra.py`) | d(1) = 10.5h, best later value 10.0h over 44 doublings |
| (12) | Same spectrum, j = 2,…,19 | Holds |
| (13) | 120 random spectra, direct radial integration | All margins positive |
| (18) | W-average of e^{Bθ} − 1 (`kernel18.py`) | Tends to zero, very slowly (4.3) |
| (19) | 20000 vectors on the line (`strip.py`) | No violation; geometric sequences reach equality in the sharper form |
| INPUT:229 | Reflecting SU(2) model, exact formula and 2·10⁶ samples per link (`dumbbell.py`) | The conditional reading moves from +0.012 to +0.051 with the joining link. The last sentence fails |

At d = 10h exactly, a row missing from INPUT's table, y_a = 12.103, G_c = 11.844, and (9) needs G ≥ 12.070. Radiation has G = 10 there. That is how far outside the test the early times are.

**Two of my own tests were wrong first.** The first run of `spectra.py` reported a later gain. My quadrature had missed a peak at small mass; after rescaling the variable the gain disappeared (bad log kept). A first test of (19) used a short periodic circle, which is outside INPUT's order of limits; redone on the line. Neither is evidence against INPUT.

## 6. My Lean encoding and its trust boundary

Five files in `check-2544/`, Lean 4.36.0, `-j1 -M 4000`, `import Std` only. Before each job no other Lean process was running and 67 percent of memory was free. No `sorry`, no `native_decide`, no added axiom, every final log ends with exit 0.

| File | SHA-256 (first 16) | What the kernel checked |
|---|---|---|
| `A_spatial.lean` | 95990349ec581bad | (2), (3) at every order, the barrier for (6), the finite-law majorant behind (8), (9), three doublings, the failure at the radiation reading |
| `B_trap.lean` | b2fc3a187d6ec8ff | (11) iterated, (12) at every j, the polynomial bound in (13), the constants in (14), "no later gain" at every later step |
| `C_windows.lean` | 47cb33f27b3ec1e1 | (14) ⇒ M per window, M on [l,56L] ⇒ (14), the all-window equivalence, entry and M ⇒ unbounded d, one use of a threshold, the quantifier control |
| `D_strip.lean` | 1f1b81ba63cf5ba5 | The strip step of (19) with the sharper constant |
| `E_links.lean` | 0302898fe2e8a8cc | Degree and tail arithmetic of (18), which gauges fix a tree link, the joining-link dependence, the round count |

Most statements are over an arbitrary linearly ordered field, with every quantifier written out. INPUT's own file fixes numerals and checks polynomial identities; it contains no quantifier over visits, waits or windows.

**Not covered by the kernel**, and resting on the written proofs: the Laplace and Bessel representation, zero counting and Jensen, compactness of the closure in (11), Haar and conditional-expectation facts on SU(2), the order of limits, the mark size, and every November or YM statement.

Verbatim output of my five final logs:

```text
'Check2544.weightedAverage' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.averageOperators' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.uniformReading' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.riccatiBarrier' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.orbitGain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.majorant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.contactValue' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.interpolationSign' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.oneStep' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.band' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.threeDoublings' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.uvTestFails' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.criticalWeight' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.thinRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.powPos' does not depend on any axioms
'Check2544.trapPowers' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.softWeight' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.taylorBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.displacementConstants' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.noLaterGain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.retentionBeatsTrap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.spat_esc' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.climb' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.esc_spat' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.allWindows' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.entryEscapes' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.oneVisitReachesLevel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.quarterMargin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.eventualIsNotUniform' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.halfLine' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.optimise' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.stripBound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.inputForm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.neighbourSum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.kernelDegree' depends on axioms: [propext, Quot.sound]
'Check2544.tailExponent' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2544.constantGaugeIff' does not depend on any axioms
'Check2544.covariantGaugeFixes' does not depend on any axioms
'Check2544.treeStepHasNoGain' does not depend on any axioms
'Check2544.constantGaugeMovesLinks' does not depend on any axioms
'Check2544.jointGaugeInvariant' does not depend on any axioms
'Check2544.jointDependsOnLink' does not depend on any axioms
'Check2544.mCount' does not depend on any axioms
```

**The author's file.** I reran `Escape.lean` (SHA-256 e6d8c762…9c9e, as INPUT states). Exit 0, and its 11 axiom lines equal the block at INPUT:354–366. This confirms the log only; it is not an independent check. INPUT:352 describes its coverage correctly.

## 7. Failed methods, pinned

| Text | Exact scope | Finding |
|---|---|---|
| Positivity does not give M. INPUT:30, 155–157, 321 | Positive spin-two spectra with t¹⁰C(t) → Y₀ > 0 | CONFIRMED. The ideal endpoint is in the kernel for every later step (`noLaterGain`, `retentionBeatsTrap`), and an explicit spectrum is in §5. It also excludes one wait for the whole class. It says nothing about a Wilson phase. |
| The two-average one-step test cannot cover early visits. INPUT:317 | Any witness with (1). There is t₁ > 0 with aΨ(a,G) > 1 for all t < t₁ | CONFIRMED. (a,G) → (2¹⁰,10), Ψ is continuous, and the radiation law is not the two-mass extremizer, so (8) is strict there (`uvTestFails`). Guide values at that point: aΨ = 7.2 where the test needs less than 1, q = 0.549 where (9) needs 127/128. |
| The same test fails late on a thin soft tail. INPUT:323 | The one spectrum dρ₂ = e^{−1/s}ds | CONFIRMED (`criticalWeight`, `thinRatio`). M holds there, so this is a loss of the test, not of M. |
| A bound on the modulus of the spatial average cannot give (9). INPUT:151 | The test (9) only | CONFIRMED. At G ≥ 12.07, (2) gives U ≤ −0.81 D, a signed statement. |
| No converse to (19) from its proof. INPUT:310 | The Hilbert-space data used in that proof | CONFIRMED as ARGUED. It rejects nothing: a strip lower bound is still a legitimate sufficient target. |

The second row is the only one that should steer work. **Permitted application:** (8)–(10) must not be the only tool for windows that include visits earlier than t₁. It does not exclude the test at later times, longer waits, or further data.

## 8. Round count, K labels, repair, weakening

**Rule texts used.** FINISH.md:70, 13(c): "two rounds of a line without a proved lemma at a named coupling in the band end that line". P:258: "H and M each get one, with prior content overlap charged if found … If M is counted with D, it gets at most D's remaining round." P:259: "An unpaid estimate alone is none of K1–K3."

**Rounds.** M has one round of its own, row 2543. It proves no lemma at a named coupling in the band: (16)–(19) live on the running matched trajectory, and P:258 allows no substitute for that.

**Overlap with D (row 2528): found.** Both use the same positive curl reading on the same kind of witness, the same cut and train (INPUT:59 cites D:226–249), exact-history link gains, and the same one-link tilt (INPUT:257 cites D:304–310). Even the gauge sentence is inherited from D:293, where it is applied to a tree. The targets differ. D asks for an absolute smallness of low-energy weight at isolated late scales. M asks for relative growth after every visit.

**Overlap with B (row 2502): not found.** B concerns the fraction of scales occupied by a thermal pressure on a box. INPUT uses neither its observable nor its tools.

**Result.** One older round, D's, is properly charged. That makes two rounds without such a lemma, so ordinary attempts on this line end with label **K4** (`mCount`). If the lead chose not to charge it, M's one allotted run would still be used. Both readings give the same instruction now: no further ordinary M run in this allocation. The mathematical question stays live.

**K labels.**

* The missing estimate at INPUT:312: none of K1–K3.
* INPUT:229: a wrong, correctable step (K2 type). It is not a kill, because nothing depends on it.
* (8)–(10) as the only tool for all visits: a K3-type limit on that one style. INPUT already changed style, to (14)–(17), and ended at the open estimate.

**Repair: not eligible.** The last failure is the unpaid estimate, so a K4 end does not qualify under 13(g). P:259 also requires "a concrete change, a surviving estimate and a specified consumer" and excludes an "unspecified open residual". The one wrong step is repaired in 4.4 and restores no consumer.

**Strict weakening: none claimed, none found.** (14) is equivalent to M over all windows, and so is the version with 1/4 + η. The strip bound is only sufficient. P:255 says that an equivalence "earns no progress".

## 9. Claim register

| Claim | Status | First unsupported inference | Least repair |
|---|---|---|---|
| (1) and its use | HOLD as an import | none in INPUT; not re-proved | — |
| (2), (3) | HOLD | none | — |
| (4)–(6) | HOLD | none | — |
| (7), (8), sharpness | HOLD on class (1) | none | — |
| (9), (10) | HOLD, sufficient only | none | — |
| Nonempty region | HOLD for readings, not for visits | none; INPUT:153 states the limit | — |
| No later improvement, 155–157 | HOLD on class (1) | none | — |
| (11), (12) | HOLD | none | — |
| (13) | HOLD | none | — |
| (14), both directions | HOLD; the converse needs all windows | none | — |
| (15)–(17) | HOLD for defining SU(2), innermost limit | none, given the mark size | — |
| (18) | HOLD | none; no usable rate | — |
| INPUT:229, forest | Conclusion HOLD, reason FAIL | "Independent constant vertex gauges … preserve the history" | Covariantly constant gauges on a tree |
| INPUT:229, any joining step | FAIL | "The same argument works on any step joining two components" | Require one component to be a tree |
| (19) | HOLD, one direction | none | — |
| INPUT:310 | HOLD as ARGUED | none | — |
| UV limitation, 317 | HOLD, conditional on (1) | none | — |
| Three spectra, 321–323 | HOLD as spectra | none | — |
| Table, 325–334 | HOLD as ARGUED | none | — |
| Consumer, 46 and 336 | HOLD, conditional on M, H and entry | none | — |
| Equivalent test, no weakening | HOLD | none | — |
| M on the Wilson phase | **OPEN** | the lower bound at INPUT:312 | a new estimate |
| Entry, threshold, occupied window | **OPEN** in INPUT | not attempted as paid | — |

## 10. First unproved step, permitted use, dispatch

**First unproved physical step.** On one matched Wilson witness in its selected phase: for each window [l,L] above 10 log 2, find N and η > 0 such that every visit t, including arbitrarily late ones, has some 2 ≤ i ≤ N with J_{r_L}(2ⁱt) ≥ 1/4 + η. For defining SU(2) the same quantity is lim_* 𝓘_n(F)/(2S).

**Permitted use.**

* (2)–(14): on any witness that meets the imports, for any simple group in the November setting, at fixed physical times.
* (8)–(10): as a sufficient one-step test at a visit where a and G are known. Not as a statement about a window in d.
* (15)–(17), (19): for defining SU(2), only in INPUT's order of limits, with no rate and no uniformity in w.
* INPUT:229: only for prefixes that are forests, with the repaired gauge.

**Not permitted.** Citing INPUT as evidence that the Wilson phase escapes, as progress on M, as an entry, or as any part of a gap.

**Dispatch.**

1. M has not landed. The clause "If only M lands" (P:256) is not triggered.
2. No further ordinary M run and no repair slot from this return.
3. With J, H and M returned and this check done, the author slots of the row 2533 plan are used and none is left but an unearned repair. That is "allocation exhaustion" (P:260), so the next step is a new decision.
4. If a later plan returns to this question, its text should ask for the estimate above, carry the corrected gauge sentence, and not rely on (8)–(10) for early visits.
5. Nothing here rejects a route.

## 11. After the verdict: the earlier assessments

Sections 1–10 were frozen at 2026-12-22T04:14:21Z (`check-2544/verdict_written_at.txt`, copy `check_verdict_before_assessments.md`). I then read row 2536's check (P0) at the cited lines and its §10.3, FINISH rows 2529, 2536, 2541 and 2542, and row 2529's check where it treats D §5. **No verdict above changed.** After the freeze I edited only wording in §§1–10: the labels paragraph, three phrases that said "new" where I meant "my own", one digit count, and a remark in 4.2 on the zero at x = 0. Row 2536's checker is the same model as I am, so its agreement with me is not independent evidence.

**INPUT's citations of P0 are accurate.** Lines 25–35, 54–75, 99–101 and 319–338 say what INPUT:38, 46, 59 and 336 use them for. P0 rows 8, 9 and 16 agree with §3: only the forward implication from M and entry is used, the package is equivalent to the gap, and M is OPEN.

**The count: one difference of emphasis, same result.** P0 §10.3 (its lines 253–267) names **B** as M's nearest older relative, because both ask that a reading not stay in a finite positive window. My §8 looked at the measured quantity and the tools, and there the overlap is with **D**. P0 line 84 also records that M's unpaid step is "the same kind of dynamical input that D's own row estimate lacked". Both readings charge at most one older round, and the consequence in §8 is the same.

**A correction that reaches back to D.** Row 2529's check marks D's tree remark HOLD (its line 303). The conclusion, zero gain on the links of a tree, is right. The reason at D:293 is the same constant-gauge argument and needs the same repair as in 4.4. D uses the tree only "if desired", so no result of D changes.

**Run J.** Row 2541 reports that J's entry holds, conditional on the November statements, (W), (P), the literal lifts and P (5)–(12), at all sufficiently short times and with no effective onset. J's boxed inequality (J:354–358) also gives d(2t) − d(t) > 0 there. Three consequences for M:

* Entry is supplied at that conditional level, so windows just above d_* are not empty.
* The UV limitation in §7 costs less than it seems: J itself gives a gain at wait one at the early visits that (8)–(10) cannot reach (N3 below, unchecked).
* J says that it "supplies no rule for late visits to any strip". That is exactly where M remains open.

**Run H.** Row 2542 confirms that no threshold is supplied. The full window form therefore remains the target.

## 12. My own new arguments — separate, unchecked, not used in the verdict

**N1. Sharper strip bound (PROVED in writing; the algebraic step is in the kernel).** In the setting of (19), Π² + (1 − J_α)² ≤ 1 whenever J_α ≤ 1. Equality holds for a_j = ρ^{|j|}, normalized. The step is in 4.5 and `stripBound`; the limits are INPUT's.

**N2. A joining step with positive gain (PROVED in writing for this model only).** One row has vertices x₁, x₂, a loop link a at x₁, a loop link b at x₂ and a joining link U. The next row is a copy a′, b′, U′, with time links V₁, V₂. Take product Haar on SU(2) and weight e^{β·(sum of the real parts of the three vertical plaquettes)}. The mark is F = Re(a′U′b′U′⁻¹), which is gauge invariant.

* A change of variables in the second row removes V₁, V₂ and leaves F unchanged.
* Given (a,b,U), the links a′, b′, U′ are then independent. The normalization does not depend on (a,b,U), so a, b, U are independent and uniform.
* With c₁ = I₂(β)/I₁(β) and c₂ = I₃(β)/I₁(β), E[F | a,b,U] = c₁²[a₀b₀ − c₂ **a**·(R_U **b**)].
* Reveal a and b first. The gain at U is c₁⁴c₂²|**a**|²|**b**|²/3, positive for every β > 0 and noncentral a, b. Its Haar average is (3/16)c₁⁴c₂².

This refutes the last sentence of INPUT:229 as a statement about gauge-invariant marks and joining steps. It does not decide the size of that gain for INPUT's curl mark on the four-dimensional torus.

**N3. J covers the early visits (PROVED in writing, conditional on J:354–358).** Let a = 10/33 and let τ < 1 be J's time, so that d(2t) − d(t) ≥ ah²/log³(1/t) for t < τ. Fix d_* < l < L and let τ_l = inf{t : d(t) ≥ l}, which is positive because d(0+) = d_*. A visit to [l,L] at t < τ has t ≥ τ_l, so its gain at j = 1 is at least ah²/log³(1/τ_l) > 0. Hence, given J, M on a window holds if and only if it holds for the visits with t ≥ τ. The time τ is not effective.

**N4. (19) for every compact group (ARGUED).** Define Π with the exact conditional increments of the mark instead of the polynomial columns. The increments telescope exactly, are linear in the mark and are translation covariant. The proof of (19) then runs without (16), without a mark-size bound, and without restricting to SU(2).

## 13. Run record

**Lean.** My first version was a single file. It ran past the tool's ten-minute limit on one overloaded `grind` step, and I stopped it. It also had encoding errors of mine: private lemma names, a missing cast, nonlinear arithmetic. I split it into five parts, which now run in under four seconds each. The draft and its log are kept (`Check2544_draft1.lean`, `run1_stopped.log`). Jobs were run one at a time.

**Numerics.** One BLAS thread, nice 10, own scratch folder. Two faulty tests of mine and their repairs are described in §5. At q = 127/128 the sharp bound guarantees a gain between 1.35 and 1.93 across 10h < d ≤ 11h, against the claimed log(4/3) ≈ 0.29, so (9) is safe but far from tight (guide).

**Not verified.**

* The November and YM statements, as instructed, including the size bound's source statement.
* (23) of HN, H's criteria and J's calculation. I take these from their own checks.
* The gain of INPUT's own mark at a joining step on the four-dimensional torus.
* INPUT's Python guides were read, not rerun. My guides are separate code.

No repository was edited and nothing was committed, pushed or posted. No subagent was used. All files are in `check.md` and `check-2544/`.

RESULT: M stays OPEN. HOLD, conditional on the stated imports: INPUT's (2)–(14) and (16)–(19), including the all-window equivalence of M with (14), re-derived here, with the algebra and the visit, wait and window quantifiers checked in my own Lean 4.36.0 files. FAILED: one unused paragraph, INPUT:229. Constant vertex gauges do not preserve a nonabelian history; the forest conclusion survives with covariantly constant gauges on a tree, and the extension to any joining step is unsupported and false in a small SU(2) model (my own counterexample, unchecked). No progress under rule 13(d), no strict weakening, no entry or threshold in INPUT, no repair earned, no further ordinary M run in this allocation. First unproved step: on the selected Wilson phase, a lower bound above 1/4 by a window-uniform margin, within bounded waits after every visit including arbitrarily late ones, on the normalized displaced link gains of (15)–(17).
