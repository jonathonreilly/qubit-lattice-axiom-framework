# Refutation attempt D: is there a specific, untried next step in rows 2441-2587?

Started 2026-12-23. Status: IN PROGRESS (written as I go; the verdict section is filled last).

Reviewer's claim under attack: "In rows 2441 to 2587 of the log, no stopped line has a specific, untried
next step that would supply a missing infrared estimate. Nothing there deserves a long run."

I have not read review.md or any other file in work/.

(a) Verdict: pending.

## Working list of named, possibly untried steps (raw; to be sorted into (b), (c), (d))

W1. (MK-Phi) at b=3: Phi2[f](3D) <= Phi2[R_3 f](D), D>=2. opus56-attempt.md:39-47,55-67,109-116,131,143. b=3,D=2 untested.
W2. (SHEET) Phi_4(D;b) <= 8 D^2 Delta(D;b), 2D O(4) sheets. opus56-exercise-2537.md:81-113.
W3. Ultraviolet carry (A1)/S1d: seed needed at one coupling only. opus56-free-a.md:55-57 (that run ended for a reason outside mathematics).
W4. Exclude concentration of H_D on shrinking coupling intervals. opus56-angle-bound-check.md:374.
W5. Slice cumulant bound (E-b), M_E <= 0.01096 at b=s=17/20 on (Z/8)^3. cmtex-slice-r2.md sec. 9.3.
W6. Run 2453 last step: positive combination with mixed tests of orders two and three. ym4d-fresh-attack-astra63/CHECKPOINT.md.
W7. Run 2456 last step: separate random frames for successive readings. ym4d-method-transfer-astra63/CHECKPOINT.md.
W8. Run 2463 last step: quantitative SU(2) improvement of T61/T67. ym4d-method-transfer-1214-astra63/CHECKPOINT.md.
W9. Two-slab a/b last steps. ym4d-two-slab-astra63/, ym4d-two-slab-b-astra63/ CHECKPOINT.md.
W10. Cube-attack, link-cov, fresh-attack-b last steps (their CHECKPOINT.md files).
W11. F-reopened: test (26). plan-F-reopened-astra63.md:586. Repair F: size of chi_O. plan-repair-F-fable.md:192-222.
W12. Fourth moment of the plaquette-energy correlation at one band coupling. plan-2514-repair-T-fable.md:224.
W13. Neutral half theta^neu <= 1/2 at a band coupling up to 19/20. row 2495.
W14. Theorem S on R^2 x T^2 with twist; enlarge the torus. opus56-free-b.md sec. 12.
W15. Texts never dispatched: line B of plan 2553; U, N, R of plan 2579; H of plan 2583; X of plan 2583 (running).
W16. First unproved steps of the plan lines (log rows).


## Notes while reading (2026-12-23, dated entries)

N1 (W6, run 2453 last step). VERIFIED in the files: ym4d-fresh-attack-astra63/CHECKPOINT.md:652 "Seek a positive combination including
mixed tests of orders two and three to control the unbounded-shear alternative"; the target is B_* = sup_b b^-2 rho_2((0,b^2]) < infinity
(build.md:53206, purpose at 55165), without any pressure hypothesis. The run ended by a usage limit (row 2453). Row 2480 (Carbon) says the
bound is also true in Banks-Zaks theories and so cannot exclude a gapless phase; no later file cites the identities (3627), (3671)-(3678).
What I add (from build.md:53106-53117, 53671, 55109-55112): B_* < infinity bounds U_i at every scale, so W_n <= u at every n, so (3614)
holds at every n. Then Theorem 1731 loses its whole past hypothesis: ONE low value Pi(t) <= eps at one late t gives a gap. That is what
line A of plan 2498 was meant to supply. To be checked further: does a positive combination exist?
First analysis by hand: with the identities (3627), (3626), (3659), (3663), (3665), (3670), (3672), (3676), (3677) alone NO pointwise positive
combination exists (see scratch note later). New test kernels are needed.
N2 (W6, result of my own test; script work/refute-d/w6_linear.py, exact fractions). With the eleven relations the run derived
((3626),(3627),(3659)/(3670a),(3663),(3665),(3670b),(3672),(3676),(3677a,b)) no combination at one resolution is a nonnegative form:
large x forces <Xt,DX>, <U,DUt>, <U,FXt> to cancel; then no diagonal is left for the low-pass vectors, so all their couplings must cancel;
what is left ((3626),(3627),(3678)) has no |U|^2 term, so its couplings L, N, f to U must cancel, and everything vanishes (dimension 0).
The tests of orders two and three named in CHECKPOINT.md:652 are exactly the ones carried out in build.md sections 1077-1078. So the step
AS NAMED was done by the run before it stopped and does not close. What is left is "find further tests or combine all resolutions", which
is a programme, not a computation. The goal B_* < infinity stays open and plausible, but it holds in conformal theories too.

N3 (links W6 to stopped plan lines; to be verified further). VERIFIED text: plan-2569-P-astra63.md:11 "They imply P if the pair amplitude
is bounded on a late tail. Neither that boundedness nor inf l = 0 is established." The pair amplitude is y(t) = t^5 sqrt(c(2t)); bounded y
on a late tail is the same as B_* < infinity (positive Laplace transform of rho_2, my remark). So the target of run 2453 IS the missing input
of line P of plan 2569 (first unproved, :605), and it also gives H of plan 2533 (H <=> d bounded or gap, 2533-H-check N6) and removes the
past hypothesis of Theorem 1731. The Carbon check of P refused a repair with "bounded y(t) or (8.8) asks for a two-point dip bound stronger
than or equivalent to E" (plan-2569-P-carbon-check.md:266). For bounded y this reason is wrong: bounded y holds in every conformal theory,
E (liminf y = 0) fails there. No text I have seen connects these three lines with run 2453.
Also VERIFIED: (8.2)/(8.8) of plan-2569-P (lines 405-409, 502-507): in a gapless phase y(t) >= c' exp(-C' sqrt(1+log(t/t_*))) at every late t,
so one sequence of dips slightly deeper than that gives a gap with no further input.

### N4. Run 2453, scale averaging: first stage only (dated 2026-12-23)
- What the record tried: combinations of its relations (3626)-(3678) at ONE resolution Q. By N2 no such combination is a nonnegative form.
- What I looked at: the same relations added up over many resolutions with constant weights. The exterior amplitudes are common to all Q, so the single-Q obstruction of N2 does not apply as it stands.
- Script `refute-d/rblock.py`, floating point, 161 values of x from 0.03 to 316. First block only (exterior amplitudes set to zero). Best weighted smallest eigenvalue on the unit ball of weights: +0.187 (at x = 3.55). So this first necessary block CAN be made positive.
- NOT done: the second stage, the coupling to the exterior amplitudes. No conclusion about the full form. My follow-up was cut off by a safety filter and I did not resume it.
- Status: GUIDE, one numerical block, unchecked by anyone else. It proves no bound.

### N5. The untested case b = 3, D = 2 of opus56-attempt.md (line 116), run on 2026-12-23
- Criteria written first: `refute-d/PREREG-b3D2.md`. Program: unchanged copy of `record/opus56-attempt/mc.c`. Logs `refute-d/b3D2-wilson.log`, `b3D2-map.log`; table by `refute-d/b3D2.py`.
- Phi2, one standard error, integral on the Wilson side started at beta = 2.0:

| beta | Wilson, side 6 | b = 3 map, side 2 | map - Wilson |
|---|---|---|---|
| 2.00 | 0 (start) | 53.3(0.3) | 53.3 |
| 2.25 | -1.1(3.4) | 67.1(0.5) | 68.3(3.5) |
| 2.50 | 31.1(4.3) | 74.6(0.5) | 43.5(4.3) |
| 2.75 | 47.9(4.6) | 81.9(0.5) | 34.1(4.6) |
| 3.00 | 56.8(4.9) | 83.4(0.6) | 26.6(4.9) |

- No violation. The kill rule was not met. A pass proves nothing; it only removes the cheapest way to refute the candidate. Status GUIDE.

### N6. Run 2467 (row 2467, `record/ym4d-fresh-attack-b-astra63/`): the most important find (2026-12-23)
- VERIFIED: the run was independent of run 2453, stopped only on a usage limit, was never resumed, and no later row of FINISH.md mentions it (search rows 2467-2600). No plan line 2498-2583 cites it.
- VERIFIED: the row says its outputs up to the stop are relayed. That is wrong for the main file. `build.md` ends at section GD (line 15104, last text 15122). `CHECKPOINT.md` lists sections up to NJ. The Lean files of the later sections are there (ImpactEuler GS, TraceLoss JL, RadialAdjoint JY, NullBracket KS/KU, FlatSign, PlaneLog, MatrixVirial), and `build.md` mentions none of them. No file in the record holds the proofs of GE to NJ. The same defect: row 2465 (`ym4d-two-slab-b-astra63/`), where `solution.md` ends at section 131 and the checkpoint reaches section 210.
- VERIFIED: what the checkpoint claims there, author only, unchecked:
  - line 93, GE-GI: given free Maxwell limits of two- and three-stress functions at short distance, rho_2(0,s] <= C s for all s. That is B_* < infinity of run 2453, (3504).
  - line 94, GJ-GK: an exact decreasing quantity; in a gapless phase every infrared sequence has a finite nonzero conformal curl limit.
  - line 96, GR-GS: a positive sum rule. Its end value is 4 c_uv 31/18; an infrared conformal sector costs at least 4 c_ir times a number between 1/3 and 31/18.
  - line 98, GT-GW: the bound with a uniform constant; gap iff the positive integral I equals 31 c_uv/18, "even within numerical c_min/3"; one time-separated curl test is enough. "No dynamical Wilson estimate yet."
- So the bound that run 2453, line H (2533) and line P (2569) lacked is claimed as proved, conditionally, in a parallel run that nobody opened.
- My reading: 1/3, 11/18, 31/18 are the ratios a/c of free scalar, spinor and vector. The sum rule has the form a_UV - a_IR >= 0. This fits known physics (from memory), which makes the claims plausible. It is not a check.
- VERIFIED: what the present part of `build.md` states with a proof (author only, unchecked): (FO.1), lines 13871-13897. Under BI.1 the dimensionless shear grows slower than any power: t^10 Q_L(t) = o(t^eps). The plan lines worked with y = o(t). Line 13897 says that the endpoint itself (exponent one) is left open there. GE-GI claims it.
