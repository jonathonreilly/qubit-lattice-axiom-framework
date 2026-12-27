# attack.md — gathering the twenty-two attacks on the gap

Started 2026-12-26. Author: Claude Opus 5.6. Status: survey written, main attack in progress.

Labels: PROVED (complete argument here, hypotheses listed), CITED (source named), ARGUED, GUIDE (numerical),
GUESS, FAILED (with the reason). "Claimed in NNNN" means: stated as proved in that file, not checked by me.

---------------------------------------------------------------------------------------------------

## 1. The twenty-two, one by one

C_0 = 3π²/11 = 2.6917 is the slope of log ξ in β. "Seed" = one box of one physical size with small purity defect
(drafts/one-coupling.md Theorems 1, 2, 10(b); drafts/new-tools.md §4).

| run | subject | more time? | exact next step |
|---|---|---|---|
| 2605 | finite computation of the box | **stop** | budget test A_{2d}³ ≤ (1.0316)³A_{3d}², 2≤d≤6, β≤5/2 needs the signs of the expansion across the crossover; no feasible evaluation is known |
| 2611 | enlarge a twisted torus | low | complete holonomy count for the two-circle target (signed permutations, half shifts, central extension), or control of the ≥ order n complex zeros of §115 |
| 2613 | correlation length at all couplings | low | one fully observed cut modulo its sign; (376) excludes a uniform conditional Poincaré inequality on hidden links |
| 2617 | gapless imitation of the local laws | **stop** (adversary finished; keep as obstruction) | products of two centred traces on a row, or a strictly local adversary |
| 2621 | power beyond 3/2 | medium | prove the integrated signed response (541); its pointwise form (537) should be dropped (ARGUED false when the box is ≫ ξ) |
| 2626 | RG step with a sign | **stop** | (204) or (243); the unqualified sign is excluded by its own §§3, 7 and by 2628 §§4, 12 and 2636 §10 |
| 2628 | windows of the cold box | **merge and stop** | only the count is needed (superseded by one-coupling Theorem 10(b)); remaining idea: heat trace after discarding cell interiors (§171) |
| 2630 | re-reading stopped lines | mostly stop | signed ordinary pair (329) with 11/(9π) < w ≤ 11/(6π); wider strips excluded in the file |
| 2631 | speed of the running | medium | a restriction on a light phase that does not need the scaled shear fourth moment (§102) |
| 2633 | six weak couplings | medium, lattice statement only | one passing box of the coupled-sheet model at large mixed couplings ((253), (276)–(277)) = neutral sector of coupled 2D O(4) sheets |
| 2636 | re-reading the record | low/medium | at one allowed large coupling bound the variation of the top density on [t,2t] relative to M_t^{-6} ((397)–(399)) |
| 2638 | boxes D against 2D | medium | sharpen the integrated speed bound (414)–(415) |
| 2640 | log-Sobolev | closed as a reduction | its missing (288) is supplied by one-coupling (T7'')/D.6, its target is contained in Theorem 10(b) there; only §§89–92 remain |
| 2654 | free choice | medium | averaged return integral (910), or the rank bound (1618) along scales; repair of the diagonal-RP cases (§823) |
| 2657 | analogue of the 2D O(n) proof | keep as the key obstruction | nearest-time requirement plus averaged observation test |
| 2658 | geometry of the orbit space | low | index-one / flat-limit problem §469 |
| 2659 | what the Wilson weight knows | **stop** (obstruction) | pairing of the remaining conditional means (§241) for (621) |
| 2660 | linearised links → plaquettes | **stop** | (797), §353; the gain is an ultraviolet effect (ARGUED) |
| 2661 | suppose there is no gap | **stop** | §120 |
| 2662 | crossing order one | low | the tiny peak of §121; matching to 12β–16β in §132 |
| 2663 | R²×T² with twist | low | strip deletion at a join (§114); enlargement by change of variables is excluded in §§110–112 |
| 2664 | what makes the parts forget | **stop** | the two common-wall factors of §108.2, only after the massless calibration (339)–(341) |

### Links between the runs (which one supplies or ends which)

- L1 (supplies). 2640 stops at (288): p_N(M_0;h) ≤ p_{K_0}(M_0;h)+δ/2 for the one shape that is not a cube. This is the
  two-cutoff comparison (T7'') of drafts/one-coupling.md, D.6. (Being checked; see the log.)
- L2 (ends). 2657 (§§190–198, (419)), 2659 ((669)–(671)), 2654 (§§824–842), 2661, 2617, 2662: a change of the one-link
  law of relative size about a² can hide a massless field. Together they end every argument that uses the local
  law only approximately, with an accuracy worse than about a² per link.
- L3 (ends). 2640 §78: cubes alone cannot decide. So a proof that only uses boxes with four equal sides at many scales cannot
  be completed without one non-cubic shape.
- L4 (ends). 2664: every coupling of the straight and the exchanged closing changes ≥ c(n/D)³ patches; ends coupling proofs of purity.
- L5 (ends). 2626 §§3, 7 + 2628 §§4, 12 + 2636 §10: end the unqualified Migdal–Kadanoff sign.
- L6 (ends). 2654 §823: diagonal reflection positivity is false on ordinary periodic cubes. Every result that quotes it on such
  cubes has to be withdrawn (in 2654 itself: (733)–(736), Theorem 157, parts of §§348–354, 728–753; 2617 line 8437 agrees).
- L7 (same statement). 2621 (541), 2638 (415), 2636 S1 are one open statement: a bound −∂_β log m ≤ K at couplings of order one.
- L8 (unused input). None of the twenty-two uses the cutoff-uniform bound (K-unif) of the row 2615
  (record/ym4d-opus56-free/snapshots/unwind-20261224.md), which is true for SU(2) at every fixed physical size, relative to
  the November release, and false for U(1).

---------------------------------------------------------------------------------------------------

## 2. Main attack (interim notes, saved so that nothing is lost; to be replaced by the checked text)

### 2.0 What the reading showed (interim)

1. **Lemmas of the third kind exist already.** "Uses the non-abelian measure, at a fixed physical size or through couplings of
   order one, false for a photon": the cutoff-uniform cross ratio bound (K-unif) (row 2615); in the twenty-two: 2633 (68), (173),
   (174) (full 4D Wilson measure on the face of six weak couplings); 2657 §12 (35)–(36) (one step layer); 2654 Theorem 309; 2628 §2;
   2660 §§340–348. They are false for a *bare* U(1) photon.
2. **They are all compatible with an emergent photon.** For (K-unif) this can be said in one line (checked by me): compact U(1) on a
   lattice whose spacing is one *physical* unit, at fixed large β, has log CR ≤ Cβ|𝕋| for every pin (a change of the pin changes only
   the plaquettes that touch that slice, each by at most 2β), is reflection positive and homogeneous, and has a massless photon
   (CITED: Fröhlich–Spencer 1982, Guth 1980). So (K-unif), in the form in which it is proved, says only that the monopoles are not
   at the cutoff. It cannot exclude a photon that appears at the scale 1/Λ.
3. **L9 (ends).** The open statement (F30) of record/library/opus56-free-d.md §8 (area law in the 01-plane, uniform in the transverse
   volume, from the decay of the charged fields alone, "whatever the neutral variables do") is ended by 2633 §§35, 81, 83–92: with the
   transverse orbits held fixed, the odd energy per length is ≤ C exp(−ηK²N) (N = number of transverse sites). The reason is the
   collective centre sign of all sheets. The missing step is to integrate the transverse (neutral) links.

## Log
- Step 1 (done): read the 22 briefs and the opening summaries of all 22 attacks.
- Step 2 (done): read the parts of the drafts on which the choice depends (new-tools, one-coupling, no-gap-account, unwind).
- Step 3 (done): table and links written.

RESULT: OPEN — the table is written, the main attack is not finished; next step is to combine (K-unif) with the counts of the twenty-two.
