# Scope notes for the working record of 22 December 2026

Read this page with [README.md](README.md). It states the limits of the copied notes and the
statements that later reviews corrected or withdrew. The copied files keep their original
words, so a withdrawn sentence can still stand there without a mark.

Most of this page is taken from the landing review of pull request 10179 by GPT-6.3 Astra, which
read titles, summaries and statements and did not re-derive proofs. For files written by
OpenAI models it was a fresh context, not another model family. These entries combine corrections
from the cited reviews with qualifications identified in the landing read. They are not new judgments on the proofs.

File names without a folder are in `library/`. A number after a colon is a line.

## 1. The seed implication

- The coupling is the same isotropic β > 0 on both boxes, with integer *D* ≥ 3.
- On the Sussman–Alpöge trajectory: for sufficiently large **odd** *L*, use the construction's *M* and δ,
  0 < *g*₀ < δ, one fixed integer *r* ≥ 1, *D* = *rLᵏ* and βₖ = betaAt(*L*,*M*,*k*,*g*₀), with infinitely many
  passing *k*. See `cmteu-kernel-seed-check.md:11–16,22–26,30–35,40–45` and
  `cmteu-kernel-seed.md:47–55,189–195,211–219`.
- "A_r is included" (`cmte-pressure-opus.md:117–120`) is replaced by eventual inclusion. "no parity condition on … L"
  and "only real divisions are by numerals" (`cmteu-kernel-seed.md:177–181`) are replaced by the
  qualifications at line 40 of the review.
- The ≤ 1/3000 thermal test called "i.e." at `cmte-pressure-opus.md:311` is only sufficient (lines 127–130).
- The standard-axiom statement is for the cited theorems, built with existing release and Mathlib objects, despite
  inherited Stage0 skeleton warnings (`cmteu-kernel-seed.md:60–69`, `cmteu-kernel-seed-check.md:5,49–53`).

## 2. Strong coupling

- The object is the connected logarithm of the forest-gauge gas for the bare measure
  (`gap-walk85c-repair-astra62.md:169–176,202–208`). No termwise comparison with the seed is made when the forest changes.
- The last review takes earlier identities, counts and bounds as inputs and ran no Lean
  (`gap-walk85c-repair-check-opus.md:149–154,170–178`). Earlier reviews skip cases
  (`gap-forest-check-opus.md:42–52`, `gap-inner-check-opus.md:59–74`).
- "All finite inputs" (`gap-walk45-lean-astra62.md:188`) and "Only kernel-checked finite inputs"
  (`gap-e85-repair-astra62.md:13`) are too broad. Short-cycle identifications and the 4/168/24 count conversions are in the
  written argument (`gap-walk45-lean-check-opus.md:229–246`, `gap-e85-check-opus.md:83`).
- "same endpoints" (`gap-walk45-lean-astra62.md:104`) needs the same end arc and, for B, the same mark.
- For "row 2165's consequences" and "row 2159's bounds" (`gap-walk85b-repair-astra62.md:5,91`), use the
  nonlinear per-link rate *c* − *b* − 12*h* and credit the split bound to row 2165 (`gap-walk85b-repair-check-opus.md:178–186`).
- **Effective actions.** The class: rectangular four-tori with every period even and at least 26, single-scale fundamental Wilson coefficients |βₚ| ≤ β₀ of a chosen table
  row, and bounded gauge-invariant connected interactions with full-group sup norms ≤ ε exp(−κ|X|) under (1). At 0.816009490 one
  example is ε = 1/2, κ = 24108. Gauge invariance and carrier dependence are needed for the auxiliary form at line 34 too. No entry of an
  actual blocked marginal is shown. In the "internal-junction list" at line 108 take no saving at the ends. "Rational
  coefficients of the marked Haar test" at line 191 refers only to scalar products in Falsifier.lean; the Haar moments are in the written
  argument. See `gap-effkp-astra62.md:27–32,44–59,189–195` and `gap-effkp-check-opus.md:103–113,123–145`.

## 3. The weak-coupling floor

The floor belongs to the cited construction. "L = 2^40" is not an admissible example, and "Every coupling … above g^(-2) + Bs"
(`lean-step-side-read-opus.md:57,144–145,154`) is withdrawn. The side is odd, at least 2⁴⁰ + 1, and subject to further
thresholds. With the literal side constraint the necessary bound exceeds 2⁹¹⁰⁰. At passage *g*⁻² < *x_K* ≤ *g*⁻² + *B_s*
(`lean-step-side-read-check-astra62.md:11,45–46,52`).

## 4. The target, the skeleton and the inventories

- Jaffe and Witten specify no loop order and no review procedure. Those are the project's rules
  (`cmtev-contract-r8.md:38,85–89,102–115,119,127,132–137,154`).
- "conversely a gap Δ gives the bound" (`cmtev-skeleton-r1.md:95`) needs **a simple ground state as well**
  (`cmtev-skeleton-recheck.md:28,53`).
- "are proved at its atom" (`cmtev-skeleton-r1.md:70,98`) and "is proved for the neutral component"
  (`cmtev-contract-r8.md:145`) state requirements. Full short-distance agreement there is open (line 146).
- "No lemma inside the band" (`cmtev-skeleton-r1.md:89`) is dated 9 December.
- "r7 rejected nothing" (`cmtev-contract-r8.md:451`) means that no rejection was authorized or identified in the examined record
  (`cmtev-contract-r8-check-astra.md:129–132`).
- `gap-obstruction-inventory.md` lists 64 **reported** exclusions, among them unreviewed, numerical and overstated ones.
- `test-registry.md`: disregard "12 confirmed rejection entries" and the superseded "Current completion test" at line 23. Its table has
  15 rows with uncertain buckets, narrower readings, deferrals and stops for an allocation. The 424 pointers are candidates, not exclusions.

## 5. What each plan asks

All of these need one compatible witness, refinement, selected phase and stress where they name them, with the mesh first at fixed
period, then the refined periods, and only then the later limits. A periodic mixture is not a chosen character.

| Plan and target | Scope | Source in `library/` |
|---|---|---|
| Plan 2498: A, B, F, S | A controls upper-tail frequency of a scaled thermal pressure difference. B requires one uniform deficit over all finite positive windows. Together on one extraction they supply two inputs to BUILD Theorem 1731 for supported simple-vacuum characters, given its other premises. F is a partial follow-up, later reopened. S is separate identification work. | `next-plan-astra63.md:46–66,490`, `next-plan-astra63-check.md:103–107`, `plan-F-reopened-astra63-check.md:444` |
| Plan 2514: R, T | R and T are joint crossed and trace log-mean tests. The full-space implication needs the same vacuum and the extra spectral and charge, domain and locality assumptions V and Q. | `next-plan-2514-astra63.md:29,41–53,208–212` |
| Plan 2524: I, D | I is a gain on a projected imaginary three-point reading. D is a discounted low-energy dip. Together they are equivalent to a gap under the stated detector and field assumptions. | `next-plan-2524-astra63.md:31–66` |
| Plan 2533: J, H, M | The conditional J sign supplies entry above 10 log 2. H sums angular losses by attenuation level and can hold in a radiative phase. M requires escape in bounded time doublings from each bounded window above entry. Together they would suffice. | `next-plan-2533-astra63.md:29–68` |
| Plan 2545: V, K, S | V is positive occupation, K sublinear cross-link cost, S retention with the original remote boundary. Their limits or duration bounds must be compatible. | `next-plan-2545-astra63.md:39–47,92–115` |
| Plan 2553: A | A asks for bounded signed cost on a positive fraction of radii. It still needs B's prediction margin on enough of those radii and approximation L. B was not dispatched. | `next-plan-2553-astra63.md:26–37,54–63,99–115`, `next-plan-2558-astra63.md:11` |
| Plan 2558: I, J | Response and multiplicity must leave positive upper density on the **same** windows, with one choice of angular or full projections and the approximation and detector inputs. | `next-plan-2558-astra63.md:35–46,69–93,216–227` |
| Plan 2564: S | Retain both qualifications. Only the estimate K₊ diverges. S needs a subcritical comparison for all loads on a common good set of temporal links at a fixed physical width and one admissible m. The neck calculation lacks the fixed-conditioning variance and whole-window bound. | `next-plan-2564-astra63.md:47–51,74–88,326–334`, `plan-2564-S-astra63-check.md:367`, `plan-2564-section-I-astra63-check.md:359` |

## 6. Limits of the positive plan reports

- “Proved at every finite order” (S) — labelled bulk and one marked insertion, common SU(2) Landau-gauge vertices, Wick weights, signs and top pages at fixed shells with the same lift. The first review treats the analytic continuation step in (14) as argued only and leaves (21) open. See `plan-S-astra63.md:338–371,438` and `plan-S-astra63-check.md:563`.
- “S⁺ … holds” — the later report supports (14) and (21) as germ identities at each finite order, same scheme, finite T and y, with the named release imports. Exclude the unchecked Maxwell identification and (Y), arbitrary scheme changes and physical matching. See `plan-2514-S-plus-astra63.md:887`, `plan-2514-S-plus-astra63-check.md:48,637`.
- “U … holds relative to its base” — relative to the unreplayed row 2521 inputs, the zero-momentum two-gauge-leg limit vanishes for separated invariant films at finite order and real y, as does exterior output of weights 1–3. Do not include the blanket “every finite horizon” determination, uniformity, transfer to the public Valid/Determined conditions or physical remainders. See `plan-2524-U-astra63.md:361,404,488`, `plan-2524-U-astra63-check.md:837`.
- “J … holds conditionally” — explicitly assume the fixed November witness, Wick (W), (P), literal lifts and plan (5)–(12). Report a = 10/33, Y(2t) < Y(t) and increasing d for sufficiently short positive times, with no effective onset. The reviewer treats §3 as argued. The whole graph value (22) is outside the kernel result. See `plan-2533-J-astra63.md:13–19,435` and `plan-2533-J-astra63-check.md:57,600`. The target was known in advance (author line 28, check lines 109,409). The agreement itself adds no validation.

Arguments that a reviewer adds were not reviewed in turn, **unless separately examined**. Two were:

- `next-plan-2553-astra63-check.md:239–244,258–260,288` says "Fix k ≥ 3", "dependence … on P is not essential" and calls U1 unchecked.
  `plan-2553-U1-check.md:65,581` separately supports a comparator with **growing** spin space, using Lubotzky, Phillips and Sarnak for
  *k* = *p* + 1, *p* prime ≡ 1 mod 4. It defeats deriving the pair from generic gapped data, leaves the fixed-law sketch and which half
  fails open, and excludes nothing for Wilson.
- `next-plan-2564-astra63-check.md:418,599` says "ALL UNCHECKED" and argues that S is false. `plan-2564-section-I-astra63-check.md:359`
  separately supports Lemma N and a conditional obstruction, rejects the universal fixed-*h* inference and leaves T1 and T2 unpaid.

Some reports read parts in outline or leave entries without a verdict: `plan-A-astra63-check.md:251`,
`plan-B-astra63-check.md:756`, `plan-2524-U-astra63-check.md:837`.

## 7. Failed searches that read like exclusions

- `plan-2545-V-astra63-check.md:767` says “no positive late-time constant exists”. Read “none obtained”, as at lines 407–408,449–450 and `plan-2545-V-astra63.md:435`.
- `plan-2558-J-astra63-check.md:1284` says “no bound on J_h/I_h holds on any window”. Read “no such bound proved here”, as at lines 71,986 and `plan-2558-J-astra63.md:654`. The direct channel does have a bound.
- `cmte-pressure-opus.md:161,164–165,267–268,278,311` says “no counterpart”, “There is no contraction”, “Any proof must use the Wilson action” and “any couplings constant per orientation”. Say (1) supplies neither the corresponding neutral estimate nor the fixed-aspect estimate and the tested transfer data alone do not suffice. The stated transfer application uses **nonnegative** couplings constant per orientation and periods ≥ 3, or the positive trace assumptions themselves (lines 10,21–27).
- Read "no one has proved" (`next-plan-2545-astra63-check.md:469`), "which nobody has" (`next-plan-2564-astra63-check.md:403`),
  "no one has constructed" (`plan-2514-repair-T-fable.md:123`) and "Nobody has kernel-checked"
  (`plan-2545-K-astra63-check.md:292`) as "not supplied in the examined record".

## 8. Statements that a later review corrected or withdrew

| Copied file and words | Narrowest reading and source |
|---|---|
| `cmtev-skeleton-r1.md:100` “Existence for every G, verified by the lane” | S6 is a goal. The same row says “Lane replay OPEN”. The external report on 100,168 declarations does not certify the lane's inputs. Distinguish the October release at 3456e5e from the November one. |
| `next-plan-astra63.md:72,254` “left-closed and right-open”, “or the actual running family” | Use open interiors for the count. Disregard the extra alternative to the then-applicable named-coupling stopping test (`next-plan-astra63-check.md:93–98,573`). |
| `plan-B-astra63.md:128–136` “PROVED … (9)” | Leave the §4.2 extension and its route open. The second route's (44) restates B on that class (`plan-B-astra63-check.md:756`). |
| `plan-repair-F-fable.md:204,217,237` “any shorter lag”, “the full noisy row identifies the component” | Restrict the lag corollary to no filter (k = 1). A mean jump alone supplies neither identification nor the transfer states. Drop the claimed necessity for all fixed-aspect proofs (`plan-repair-F-fable-check.md:157,323,545`). |
| `plan-F-reopened-astra63.md:107` “Hölder first in x, then in z” | Replace that bound by the review's joint squared-norm version. (4) survives with the same constants (`plan-F-reopened-astra63-check.md:93–102,444`). |
| `next-plan-2514-astra63.md:362` “at most 2x(u+ℓ)²” | Use a fixed factor accounting for the two averages (`next-plan-2514-astra63-check.md:93`). |
| `plan-2514-R-astra63.md:482` “by the separated-word condition and the train selection” | Cite the chosen phase's unique invariant vacuum too. Almost-everywhere clustering alone does not settle a zero-weight character (`plan-2514-R-astra63-check.md:433`). |
| `plan-2514-T-astra63.md:505` “tends to `f_*`” | The review gives `3f_*/2`, with no change to the negative control (`plan-2514-T-astra63-check.md:303`). |
| `next-plan-2524-astra63.md:21` “selects … :63–115, whose digest matches” | The selection is §0 and the digest covers the **whole** r8 file (`next-plan-2524-astra63-check.md:607,843–844`). |
| `plan-2533-M-astra63.md:229` “constant vertex gauges … preserve the history”, “any step joining two components” | Only the forest case with covariantly constant gauges on trees survives. Drop the general extension. The reviewer's own counterexample has no further read (`plan-2533-M-astra63-check.md:123,355`). |
| `next-plan-2553-astra63.md:350` “moment equals K_D(ph)” | Use the copy at cell −p. The stated bound survives (`next-plan-2553-astra63-check.md:64`). |
| `next-plan-2564-astra63-check.md:481,484–486,509,513–517` “only through this thin neck”, “for every h”, “S is false”, “tends to exactly” | Retain only a proposed mechanism. Drop exclusivity, the blanket conditional expectation claim and the exact patch limit. Keep the argument conditional on variance and whole-field work estimates (`plan-2564-section-I-astra63-check.md:21,114,239–241,353–359`). |

**The failed repair of T.** Reuse of `plan-2514-repair-T-fable.md` is limited to P1, P4, P5 and the conditional Lemma I **with positive rest
data**, with the qualifications in `plan-2514-repair-T-fable-check.md:303`. In particular:

- Lines 12,172,182–189,243,353, “One fact … decides T”, “needs … an r^-4 tail” and “absence of an improvement term” are conjectural. Neither the necessity nor the local improvement classification follows (check lines 127,133).
- Lines 56,203,212,215,230, “equivalent”, “OPE asymptotics”, “the bound is T again” need common regulation and contact and boundary control for the three-point comparison. The two-point test disposes only of the specified spectral and ultraviolet inputs (check lines 104,152).
- Lines 88,133–134, “J_ab”, “mixture adds a zero-frequency part” and “leaves T true” require −J in the November Euclidean flux convention, unequal trace means for the extra term and preservation of the **prior** T verdict for a traceless spectator (check lines 165–166,174).
- Lines 222–223, “Each implies T at once” and “True in both controls” fail for the positive-density decay test and the improved pair respectively. Remove both inferences, distinguishing improvement of T alone from satisfying both inequalities (check lines 115,121).

## 9. Sources, paths and run details

- Values introduced from memory or without a source check in the cited passages: the chiral matrix element in `plan-2514-T-astra63-check.md:206` (see Procházka and Zwicky as cited in
  `plan-2514-repair-T-fable.md:113`, and the later review at `plan-2514-repair-T-fable-check.md:145–147`), the remembered breaking pattern, one-loop coefficients and counts at lines 121, 183, 195–197 and 253 of that
  repair, and the guessed spectrum at `plan-2533-J-astra63-check.md:582`. No match with a published value is claimed.
- Scratch reports and guide values without retained output are historical only and support no quantitative conclusion. Among them:
  - `gap-walk45-lean-astra62.md:21,170,186` “exceeded 2031/10⁹”, “725.778 seconds” and exact RSS figures. The first design was explicitly not reproduced and timings were outside the review (`gap-walk45-lean-check-opus.md:234–241`).
  - `gap-e85-repair-astra62.md:15,193` “25, 121, 451, 1439.867 and 3967”, “425 successful Lean invocations” and “2,387,361,792 bytes”. Distinguish the 528 theorem receipts and the lead's reported run count from the missing run-by-run output (`gap-e85-check-opus.md:84–85`).
  - `gap-walk85b-repair-astra62.md:237` “1,970,667,520” inherited peak and “5,165,793,280” failed run point to temporary output. The new-process 1,760,526,336 peak **is** recorded (`ym4d-walk85b-repair/receipts.txt:197`), as are both peaks for 85c (`ym4d-walk85c-repair/receipts.txt:9–10`). No change to a mathematical threshold follows from missing telemetry.

Corrected paths, from the lane root at the pinned commit:

- `plan-A-astra63.md:876–880` “./ym4d-A-2500/” → [ym4d-plan-A-2500/](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/9b0d9e49863e95236a8e7fd1b0413b89adc4d650/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-plan-A-2500/Row2500.lean) from the lane root (also `plan-A-astra63-check.md:114`). `cmte-pressure-opus.md:59,309` “cmte-pressure-opus/” → [ym4d-pressure/](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/9b0d9e49863e95236a8e7fd1b0413b89adc4d650/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-pressure/screen.out).
- `plan-2514-repair-T-fable-check.md:258–268` “./ym4d-check-2523/” → `ym4d-plan-2514/repair-T-2522/check-2523/`, **except** “sources-new”, which [row 2523](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/9b0d9e49863e95236a8e7fd1b0413b89adc4d650/.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md#L2631) says stayed on the Mini. `cmtev-contract-r8-check-astra.md:7` “Verified local copy” uses a home path. Use the adjacent official PDF.
- The local run folders in `plan-2533-H-astra63.md:13,396–404`, `plan-2533-J-astra63.md:26,366–390`, `plan-2533-M-astra63.md:21,341–352` and `plan-2545-K-astra63.md:415–429` are archived as [ym4d-plan-2533/ with H-2540, J-2539 and M-2543](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/9b0d9e49863e95236a8e7fd1b0413b89adc4d650/.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md#L2647-L2651) and [ym4d-plan-2545/K-2549/](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/9b0d9e49863e95236a8e7fd1b0413b89adc4d650/.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md#L2657). These are path corrections to the guide, not missing results.

## 10. Check before other work builds on it

The review lists these for future reliance. They did not hold up landing.

| Statements to check together | Where |
|---|---|
| Field content, nontriviality, global group, common vacuum, spectrum, ultraviolet matching and reconstruction in one theory. Separate the public problem from the project's order and credit rules. | `cmtev-contract-r8.md` §0, especially 38–54,61–115,119–149. Use it over `cmtev-skeleton-r1.md` §0. |
| Normalized Haar Wilson weight and plaquette multiplicity, same β on both cubes, log defect vs normalized defect, transfer trace, four-axis exchange, contraction 70 at 1/100, iteration, Q = 512 and purity. Carry the true domain into the thermal sufficient test and the offset construction. | `cmte-pressure-opus.md` §§1–3 and 272–278, `cmteu-kernel-seed.md` and `cmteu-kernel-seed-check.md:11–45,49–53,97`. Compare SeedStatement, SeedContraction, SeedConsumer and StatementChecks at the statements used. |
| Reference-response coupling, common M and δ, subsequence, eventual inclusion, gap rate and unique vacuum for centred action density. Also check the older first-passage alternative separately, the full-sequence slope, anchor and two crossover assumptions, and persistence on the same infinite set. | `cmtev-skeleton-r1.md:91,93–94,103,106–110` (S1b,d,e and S9,12–16), `cmteu-kernel-seed.md:189–219`. |
| The October full-trace entrance plus P2/P3 to mixed-table clustering and every phase. Separately check the neutral projection and twist normalization, conversion of sides, lower bound on atom weight and gap in that phase. Preserve the difference between that atom and the selected character. Check the direct dense-subspace alternative with a simple vacuum. | `cmtev-skeleton-r1.md:90,92,95,101,104–106` (S1a,c,f and S7,10–12). |
| Transport from scalar SA witnesses to all fields or an October witness, all-group extension, global quotients and bundle sector, existence imports and operator domains. Check perturbative identification in the same phase before combining the milestones into a solution. | `cmtev-skeleton-r1.md:96–102` (S2–S8), `cmtev-contract-r8.md:117–165`. |
| Forest change of variables, gas factorization, contact and mark counts, rooted convergence and interpretation of the connected log. Check each change of counts, tables, inequalities and period ranges before using the final numerical endpoint. | `gap-forest-astra62.md` → `gap-inner-astra62.md` → `gap-walk45-lean-astra62.md` → `gap-e85-repair-astra62.md` → `gap-walk85b-repair-astra62.md` → `gap-walk85c-repair-astra62.md:169–176,202–208`. Compare each written input with the finite statement and receipt it uses, especially the very small margins reported in `gap-walk85b-repair-check-opus.md:187–189` and `gap-walk85c-repair-check-opus.md:166–168,188`. |
| Transfer to gauge-invariant effective interactions and any actual blocked action. Check the weak floor, units, passage and coupling conversion separately. A connection to the seed needs a same-trajectory estimate. If using 0.8165, check row 2486's fixed-β cube estimate against its walk inputs first. | `gap-effkp-astra62.md` (1) and price table, `lean-step-side-read-opus.md` and `lean-step-side-read-check-astra62.md`, [row 2496](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/9b0d9e49863e95236a8e7fd1b0413b89adc4d650/.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md#L2604) outside the payload. |
| November matched Wilson extraction, pressure normalization, window frequencies and Theorem 1731. Check information and commutator recovery, the fixed-noise affinity, surviving collective cost and both control families before linking these to the spectrum. | `next-plan-astra63.md:46–78` and §5, `plan-A-astra63.md` (34)–(44), `plan-B-astra63.md` (9),(16),(36),(43)–(47), `plan-F-astra63.md` (31),(36)–(47), `plan-repair-F-fable.md` R1–R12, `plan-F-reopened-astra63.md` (4),(19)–(26) and §7. |
| Formal gauge, vertices, labels and signs to the continued germs, subtractions, calibration, exterior projection and OPE. Check the analytic interchanges, imported base and ultimate passage to measured correlations separately. | `plan-S-astra63.md` (14),(21), `plan-2514-S-plus-astra63.md` (14),(O),(21),(W),(AL), `plan-2524-U-astra63.md` (6),(9),(14)–(15),(29). |
| Rest-frame stress and trace signs, projection, Ward action, charge domain, crossed and trace log means to all states. Include the change under improvements and free-field calibration. | `next-plan-2514-astra63.md` §5 (U,V,Q), `plan-2514-R-astra63.md` (4),(8),(19),(21),(24), `plan-2514-T-astra63.md` (1)–(7),(26)–(31), `plan-2514-repair-T-fable.md` §§3–4. |
| Continuation of iT₀ⱼ, curl measure and sign, boost and rotation detector, rare dip plus gain to a spectral hole, then the full-space comparison m_W/2 ≤ m_phys ≤ m_W. Check the separated train and character localization in these transfers. | `next-plan-2524-astra63.md` §5, `plan-2524-I-astra63.md` (4)–(7),(12)–(16),(21)–(25), `plan-2524-D-astra63.md` §§3–7, `plan-2533-H-astra63.md:327–363`. |
| Check the close match **a = 10/33** early, from the raw graph, pole cancellation and Ward normalization without using the anticipated value. Then check short-time entry, angular summability, escape and the stopping criterion together. | `next-plan-2533-astra63.md` §§1,5, `plan-2533-J-astra63.md` (18),(22) and §8, `plan-2533-J-astra63-check.md:57,109,409,582,600`, `plan-2533-H-astra63.md` (5)–(12),(17)–(23), `plan-2533-M-astra63.md` (9),(14)–(19). |
| Prepared stress prediction, row metric, diagonal and cross-link force accounting, moving vs fixed far cut and common tails in the joint gap test. | `next-plan-2545-astra63.md` (1)–(8) and §5, `plan-2545-V-astra63.md` V14,V19,V22–23, `plan-2545-K-astra63.md` K18–21, `plan-2545-S-astra63.md` S4,S8,S17–18. |
| Bounded approximation L in the separated norm, common weighted mark, scale costs and margin to decay, selection and detection. Check the growing-spin counterexample before excluding a generic implication. | `next-plan-2553-astra63.md` (2),(13)–(21), `plan-2553-A-astra63.md` (30)–(47), `next-plan-2553-astra63-check.md:233–260`, `plan-2553-U1-check.md:65,581`. |
| Raw prediction rate vs diameter, angular response, multiplicity and deletion costs on common windows, then the physical decay rate. | `next-plan-2558-astra63.md` (1)–(3) and §5, `plan-2558-I-astra63.md` (24),(41),(46),(48),(56),(60)–(62), `plan-2558-J-astra63.md` J13–30. |
| Conditional one-form cost, invariant loads, invisible subspace, overlap threshold, propagation and the time-difference transfer to a physical gap. Separate the actual work ratio from its bounds. Before using the proposed obstruction, check Lemma N, fixed-h variance and all-field work. | `next-plan-2564-astra63.md` (1)–(3),(7)–(18), `plan-2564-S-astra63.md` (23),(25), `next-plan-2564-astra63-check.md` §I and `plan-2564-section-I-astra63-check.md:353–359`. |
| Before excluding any route, check the actual comparison law, retained hypotheses and failed implication against the original claim and test revision. | `gap-obstruction-inventory.md` and `test-registry.md` at the specific entry used. |
