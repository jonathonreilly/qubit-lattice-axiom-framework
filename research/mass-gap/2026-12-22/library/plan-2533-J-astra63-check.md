# Check 2541 — check 1c of the row 2533 plan: INPUT (run J, row 2539) against BRIEF-2539 for PLAN

Checker: Claude Fable 5.2, maximum effort, fresh session, not the author (author of INPUT: gpt-6.3-astra).
Started 2026-12-21; final proofread finished 2026-12-22 (UTC). This file is built up as the check proceeds; sections are added in the order the work is done.
Labels used throughout: PROVED (complete written proof here), CHECKED (by whom / by what), ARGUED, GUESSED, CITED (file and line).

Status line (updated in place): **COMPLETE. The claim register is section 8, the decision on the row 2538 item is 6.3, the dispatch consequence is 8.4, my own new arguments are section 9, and the result line is last.**

**Short answer.**
- **No claim of INPUT fails.** Its central claims hold, conditional on the imports it names: the shift cancellation (18), the ordinary graph value (22), `2U_2 + 3(V_2 - F_2) = -20 D_g C_A/pi^6`, `a = 10/33`, and `Y(2t) < Y(t)` with `d` strictly increasing at all sufficiently short physical times on the one matched witness.
- **How I know.** An independent exact computation (my own Wick enumeration from the raw Lagrangian monomials, general covariant gauge, all five invariants, my own integrals, my own kernel encoding) gives the same pole pair. A second independent computation of the one-loop pole of the open-index mark confirms the two non-routine ingredients of (18): the pole lies in the curvature span on shell and not off shell, and the stress multiplier vanishes at `D = 4` in every gauge. The algebra of (18) is in the kernel.
- **One label lowered.** INPUT section 3 (the analytic preliminaries) is labelled PROVED; I can confirm it as ARGUED. I found no gap in it. Not computed by anyone: the finite part of the three-point identity (17).
- **Row 2538's OPEN item:** INPUT closes it, at this conditional level (6.3).
- **Dispatch:** line J has used its two rounds and earns no repair; the entry may go to M at the scope of 8.4; H is unaffected. First unproved step: H on the matched law, then M. The imports are unverified and the entry has no effective onset time.
- **A number of mine, unchecked:** the finite shift is `s_* = 7 C_A x^2/(48 pi^2)`, so the uncalibrated two-point coefficient alone has the sign opposite to the physical one (sections 2 and 9).

## 0. Work log (short, updated in place)

- [started] folder inventory; output file created with the first write.
- [read in full] BRIEF (committee-Y/BRIEF-2539.txt), PLAN (library/next-plan-2533-astra63.md, all 495 lines), INPUT (library/plan-2533-J-astra63.md, all 435 lines), INPUT's Tensor.lean and Residue.lean and their logs.
- [read, premises only] November interface: PerturbativeMatching.lean, PerturbativeMatching/{GraphCoefficients,Correlations,Measurement}.lean; S+ note lines 1-75, 280-350, 400-420 and the S+ check register rows 1-30 (what (W) is and at which depth it was confirmed).
- [read later, on purpose] check 0 (row 2536), rows 2537 and 2538, the ledger rows 2533 and 2536 to 2541, rules 12 to 14: read only after my own verdict was fixed (section 3 records the verdict before that reading; section 6 records the reading).
- [done] (a) to (d) of the plan below; kernel files `Wick2541.lean`, `Pole2541.lean`, `Logic2541.lean`; replay of INPUT's two kernel files; sections 4 and 6 to 10 written; result line last.
- [plan of independent work] (a) my own two-loop computation of the bare stress two-point function: automated Wick contraction from the Lagrangian monomials, general covariant gauge parameter, all five invariants kept, full reduction of the integrals; tests fixed in advance: gauge-parameter independence, transversality, trace identity, vanishing double pole; (b) my own one-loop computation of the pole of the open-index mark F_ab.F_cd with two legs, to test INPUT's two-leg lemma and its prediction r_S(4)=0; (c) my own Lean encoding for the finite parts a proof uses; (d) line-by-line logic check of INPUT sections 1-8.


## 1. Independent recomputation of the ordinary graph value (INPUT section 7, equation (22))

**Method (mine, different from INPUT's).** INPUT works in Feynman gauge with five hand-listed graphs (X, Q, M', Z, self-energy), hand symmetry factors, a numerator restricted to three faces, and reduction of seven monomials by mean-value arguments. I did the following instead, in `check-2541/` (plain Python 3.9, exact `fractions`, no floating point, niceness 10, peak RSS under 30 MB):

- `ymwick.py`: the vertices are entered as the *raw monomials* of the Euclidean Lagrangian (one term for the cubic, one for the quartic, one for the ghost vertex; the operator `T_{mu nu} = F_{mu a}F_{nu a} - delta_{mu nu}F^2/4` expanded into its order-0, order-1 and order-2 pieces). All Wick pairings are enumerated by the program, so no symmetry factor, no relative sign between graph classes and no ghost-loop sign is typed in by hand (the ghost sign comes from a permutation parity).
- General covariant gauge: propagator `[delta - X p p/p^2]/p^2`, `X = 1 - xi` kept as a symbol (INPUT: Feynman gauge for the bare graphs).
- The full integrand is kept in all five invariants `A=K^2, B=(P-K)^2, C=L^2, H=(P-L)^2, E=(K-L)^2` (INPUT: three faces only).
- `twoloop_int.py`: every monomial `A^-a1 ... E^-a5` (any integer signs) is integrated exactly: product and nested cases by the one-loop tensor formula with Gamma functions, the all-positive case by the triangle rule. Values are exact Laurent series with rational coefficients; the only transcendental that can enter up to the orders kept is zeta(3), carried separately.

**Tests of the method, criteria fixed before running (all are guides to the correctness of my implementation, not proof steps).**

| test | expected | found |
|---|---|---|
| kite `F(1,1,1,1,1)` | `6 zeta(3)`, no pole | rational parts cancel exactly through `eps^1`; zeta(3) coefficient 6 |
| 6250 integration-by-parts identities (two independent families, indices in `[-2,2]^5`, orders `eps^-6..eps^4`) | all zero | 0 failures (`ibp_test.py`) |
| one loop, `<T T>` contracted with the momentum (three projections) | 0 (transverse) | 0 |
| two loops, same three projections, each gauge power `X^0,X^1,X^2` | 0 | 0 identically (each graph class alone is non-zero) |
| two loops, gauge dependence of `<T_{mn}T_{mn}>`, of the double trace and of `<F^2 F^2>` | coefficients of `X^1, X^2` vanish | vanish identically |
| trace identity `T_mm = (1-D/4) F^2` at one and two loops | double trace `= (D-4)^2/16 <F^2F^2>` | holds (`eps` and `11/3` against `4/eps` and `44/(3 eps^2)`) |
| double pole of bare `<F^2F^2>` at two loops over the one-loop pole | `11/3` (one-loop beta function) | `(44/3)/4 = 11/3` |

A first run failed these tests (non-zero double pole `-1/2`, non-transverse). Cause: my momentum routing accepted a special solution of the conservation equations (both loops carrying the same momentum). After requiring the line momenta to span the full loop space every test above passed. I record this because it shows the tests can fail.

**Result (CHECKED by me, exact rational arithmetic, logs `check-2541/run_feynman_diag.log`, `check-2541/run_general.log`).** In units of `D_g/(4 pi)^{D/2}` at one loop and `g^2 D_g C_A/(4 pi)^D` at two loops, with `P^2 = 1` and my per-loop normalisation (which differs from INPUT's by a factor `1 + O(eps^2)` per loop and so cannot change the two pole coefficients):

- one loop, `<T_{mn}T_{mn}>`: `1/eps - 1/2 + eps/2 + ...` (INPUT, for twice this: `2 t_0 G = 2/eps - 1`; agrees);
- two loops, `<T_{mn}T_{mn}>`: double pole `0`, simple pole **`-10/9`**, finite part `73/27 - 12 zeta(3)`; independent of the gauge parameter.

INPUT's table gives `(0, -20/9)` for twice the contraction. **Agreement.** The ratio of logarithm coefficients is `2 * (-10/9) / 1 = -20/9`, hence `eta = -(20/9) C_A/(4 pi)^2 = -5 C_A/(36 pi^2)`, which is INPUT (22).

Status of this item: the ordinary graph value in (22) is CHECKED by a second, independent exact computation. It is not a kernel theorem in either file set; what the kernel does and does not certify is in section 5.

**Cross-check of INPUT's intermediate table (guide).** `check-2541/replay21.py` pushes INPUT's seven orbit sums and its self-energy formula through *my* integral evaluator. It reproduces every weight in INPUT (21) and every row of INPUT's residue table: central `(-22/3, -170/9)`, single outer `(4, 9)`, opposite pair `(0, -11/3)`, self-energy `(10/3, 34/3)`, sum `(0, -20/9)`. `check-2541/diag2.py` computes the self-energy class from my own Wick engine (gluon loop `(19/6, 32/3)` plus ghost loop `(1/6, 2/3)`, for twice the contraction): `(10/3, 34/3)`, equal to INPUT's analytic value `4 Pi t_0 (I_0 - 2 I_1 + I_2)`.

## 2. Direct test of the open two-leg lemma and of `r_S(4) = 0` (INPUT sections 4 to 6)

INPUT's key claim (18) rests on (16), and (16) rests on the lemma of section 4: the one-loop pole of the open mark `O_{ab,cd} = F_ab . F_cd`, in its use between two remote free curvatures, is a combination of two linearised curvatures. INPUT proves the lemma by a gauge-variation argument and then deduces `r_S(4) = 0` from the Ward identity. I tested both statements by a calculation that uses neither (`check-2541/open1.py`, `open2.py`, log `run_open2.log`; exact rationals; same Wick engine, extended to external legs; ultraviolet pole by large-loop-momentum expansion and angular average at `D = 4`; general covariant gauge with `X = 1 - xi`).

Criteria fixed before running: (i) the gluon self-energy pole must come out as `(13/6 - xi/2)(p^2 delta - p p)`; (ii) the pole of the 1PI vertex of `O_{ab,cd}`, reduced modulo `p_i^2` and `p_i . e_i` (what a leg ending in a remote curvature at separation kills), must lie in the span of the four curvature bilinears `S1 = f_ab f_cd`, `S2 = delta_ac f_bm f_dm` (antisymmetrised), `S3 = (delta_ac delta_bd - delta_ad delta_bc) f_mn f_mn`, `S4 = f_ac f_bd - f_ad f_bc`, each symmetrised in the two legs; (iii) vertex plus leg at `D = 4` must give `0` for the traceless stress contraction and `11/3` for the scalar contraction, in every gauge.

Found (units `a/eps`, `a = g^2 C_A/(16 pi^2)`, relative to the tree vertex):

- (i) self-energy pole `(5/3 + X/2)(p^2 delta - p p)`, i.e. `13/6 - xi/2`. Pass.
- (ii) the vertex pole has 92 monomials at `X^0` and 8 at `X^1`; off shell it is **not** in the span (it contains equation-of-motion and gauge terms); on shell it **is** in the span, exactly, with `c1 = -2 - X/2`, `c2 = 7/6`, `c3 = -1/12`, `c4 = -2`. Pass. This is the statement of INPUT's lemma in its stated use.
- (iii) stress contraction: vertex `c1 + (D-2) c2 + c4` at `D = 4` equals `-5/3 - X/2`; plus the leg `5/3 + X/2`: total `0` in every gauge. Scalar contraction: vertex `c1 + 2(D-1)c2 + D(D-1)c3 + c4` at `D = 4` equals `2 - X/2`; plus the leg: `11/3` in every gauge. Pass. So `r_S(4) = 0` holds without appeal to the Ward identity, and `r_P(4) = -11/3` is the known coefficient.

**New number (mine; see section 9, to be checked later).** The slope in `D` is gauge independent: `d/dD [c1 + (D-2)c2 + c4] = c2 = 7/6`. Hence `r_S(D) = -(7/6)(D-4) = (7/3) eps` and

`s_* = lim r_S(D)/eps = 7/3` in units `x^2 C_A/(16 pi^2)`, i.e. `s_* = 7 C_A/(48 pi^2)`.

INPUT leaves `s_*` unevaluated and only says it may not be set to zero. With this value INPUT (18) predicts the two raw entries separately:

`U_2 = (eta + 2 s_*) U_0 = (-20/9 + 14/3)(C_A/(16 pi^2)) 72 p = +11 D_g C_A/pi^6`, and `V_2 - F_2 = -s_* V_0 = -14 D_g C_A/pi^6`,

so that `2U_2 + 3(V_2 - F_2) = (22 - 42) D_g C_A/pi^6 = -20 D_g C_A/pi^6`, which is INPUT (J). Consequence worth recording: **the raw two-point coefficient alone has the opposite sign** (`U_2/U_0 = +22/9` in units `a`). PLAN's warning "A sign inferred from U alone is suspect" (PLAN:273) is therefore not a formality here: without the Ward calibration the predicted sign of `a` would be wrong.

**Additional known-answer test of my engine (guide).** From my bare two-loop `<F^2 F^2>` (poles `44/3`, `190/3` over the one-loop `4/eps + 4`) the renormalised scalar correlator has logarithm coefficient `1 + (73/3) a`, `a = g^2 C_A/(16 pi^2)`; for three colours this is the classic `1 + (73/4) alpha_s/pi` of the scalar gluonic correlator without quarks, and the non-local `log/eps` terms cancel exactly (`88/3 - 88/3`). This is a recollection of a published number used only as a guide to the correctness of my implementation; it is not an input to anything below.

## 3. My verdict from the primary sources (written before reading check 0, rows 2537 and 2538, or any FINISH row)

Sources used for this section: BRIEF, PLAN, INPUT, INPUT's two Lean files and logs, the November interface files named in section 0, the S+ note (statement (W) and its prescription, lines 27-72, 285-326, 403-420) and my own computations of sections 1 and 2. Nothing else.

**What INPUT has to deliver.** PLAN (9) reduces J's signed asymptotic to one number, the sign of `2U_2 + 3(V_2 - F_2)` for the raw order-two coefficients of the prescription (W) (Landau-type heat line, fixed four-axis marks, loops counted in `D`, one-loop minimal subtraction of every one-mark and no-mark part). INPUT claims the value `-20 D_g C_A/pi^6`, so `a = 10/33`.

**My reconstruction of the chain (ARGUED by me; each link then tested).**

1. *Raw coefficient as a limit of an open-index object.* The (W) subtraction of a one-mark part is linear in the mark's polynomial, and the S+ note (plan-2514-S-plus-astra63.md:62) says the pole is taken "with its open slots ... after its internal traces and before any new trace in the quotient". So for a mark `sum_{l <= 4} F_al.F_bl` the subtracted graph is the four-axis sum of the open-index subtracted tensor. That tensor is regular coefficient by coefficient in its delta-tensor expansion, so its four-axis sum and its `D`-trace have the same limit. This is INPUT's first paragraph of section 5 and I agree with it. It is the step that removes the worry of PLAN 5.5 ("a dimensionally continued contraction over extra axes ... can change a finite piece"): the change is real, it is the number `s_*`, and it is the same number in `U` and in the calibration.
2. *The traced pole is a multiple of the free mark* (INPUT section 4, (16)). Needed only "in use": both legs of the insertion end on remote linearised curvatures. I did not follow INPUT's gauge-variation proof here; I computed the pole tensor (section 2). [Added later: the proof was followed step by step afterwards, see 4.4.] Off shell it is not of that form; modulo `p_i^2` and `p_i.e_i` it is, exactly. HOLD by independent computation.
3. *Bare translation identity (17).* The standard dimensionally regularised Ward identity for `T^D = delta F^2/4 - F F` (all sums in `D`), with the gauge-fixing part of the stress exact under the odd derivation. I checked INPUT's algebra `delta I = -int (d_a v_b) T^D_ab` by hand and its consequence at the two-point level by computation (transversality and gauge-parameter independence of the bare two-loop tensor, section 1). I did not compute a three-point function. HOLD at the level of a standard theorem plus those two tests.
4. *(18).* From (16) and (17): `F_D(R_2) - V_D(R_2) = (r_S(D)/eps) V_D(B_0)`; regular left side and `V_0 = 96p != 0` force `r_S(4) = 0`; then `F_2 - V_2 = s_* V_0`, `U_2 = U_2^bare + 2 s_* U_0`, and the two `s_*` cancel in `eta`. Pure algebra once 1-3 hold; I redid it. The prediction `r_S(4) = 0` is confirmed by my direct one-loop computation in every covariant gauge (section 2), which did not use (17). HOLD.
5. *Ordinary graph value (22).* Bare `2<T_mn T_mn>` two-loop poles `(0, -20/9)` against the one-loop `2/eps`. Reproduced independently (section 1): `(0, -10/9)` against `1/eps` for the single contraction. The factor 2 between a two-loop pole and its logarithm, the spin-two reconstruction (full contraction multiplier `D^2 - D - 2 = 10`, no non-local part of the double trace at these orders: I find the double trace `eps` at one loop and `11/3` at two loops, so it is finite), and the loop and colour factors give `eta = -(20/9) C_A/(16 pi^2) = -5 C_A/(36 pi^2)`. HOLD by independent computation.
6. *Colour and coupling normalisation.* INPUT uses the bracket and metric of the measured frame; `oneLoopBeta` in the release (FormalConversion.lean:13-20) is `11 casimir/(48 pi^2)` with `casimir = sum ||[E_i,E_j]||^2/D_g` in the same metric. So `C_A` cancels in `a = -eta/(2 b_0) = (5/36)(48/22) = 10/33` for every simple group. HOLD.
7. *Section 8.* Given `a > 0`, PLAN (10) gives the three limits; taking each scaled error below half its positive limit gives the boxed inequalities for all sufficiently short times. No little-oh is differentiated in INPUT; the differentiation was done once in PLAN (10)-(11) on the shape variable. HOLD conditional on PLAN (9)-(11).

**Verdict (before reading earlier assessments).** I find no error in INPUT's central claims. On my reading:

- (22) is correct as an ordinary graph value: **CHECKED** by my independent exact computation (different derivation, different implementation, general gauge).
- (18) is correct as a statement about the prescription (W): its algebra is **PROVED** given (16) and (17); (16) is **CHECKED** in its only non-routine ingredient (the two-leg lemma and `r_S(4) = 0`) by my direct computation; (17) is a standard identity which INPUT proves in outline and which I tested only at the two-point level.
- Hence (J), `a = 10/33`, and the consequences of section 8 hold **conditionally** on: (a) the November matched witness and its matching and shape clauses, (b) the S+ statement (W) with (P) and the literal lifts, as premises, (c) PLAN (5)-(12) as confirmed by check 0.
- The part of INPUT whose label I would lower is section 3 (removal of the upper heat cutoff, the parameter estimates, the continuation rules, the smeared test). INPUT labels it PROVED. It is a dense outline of standard facts (ultraviolet poles only from a single short circuit at this order, strict infrared decay at separated marks, scaleless integrals vanish, a regular integrand on a compact shell has the four-dimensional limit). I checked its counting arguments (the two circuit topologies, the long-suffix exponent `4b - 2k` and its three borderline cases) and found them right, but I did not verify every estimate, and nothing in either kernel record touches it. My label for section 3: **ARGUED** (no gap found, not independently proved). The S+ note (plan-2514-S-plus-astra63.md:405, its section 7) already claims the commutation of the two removals "on these renormalized analytic extensions" as part of (W); to that extent section 3 re-derives an imported premise rather than adding a new unpaid one.
- A sign check that matters: with my value `s_* = 7/3` (units `x^2 C_A/(16 pi^2)`) the raw `U_2/U_0` is `+22/9`, of the opposite sign to `eta = -20/9`. INPUT's insistence that a stand-alone use of the two-point logarithm in (9) would be unjustified is therefore not excess caution. The physical sign rests on (18), not on (22) alone.

Agreement with `10/33` is not counted as support anywhere above: the value was a prediction before INPUT and before my computation. What I count is (i) the internal tests of section 1, all fixed before running and one of them failed by my first, wrong, run; (ii) the fact that my pole computation of section 2 confirms a consequence of INPUT's Ward argument that I did not put in.


## 4. INPUT line by line

"INPUT:n" is line n of `library/plan-2533-J-astra63.md`; "PLAN:n" of `library/next-plan-2533-astra63.md`; "0:n" of check 0, `library/next-plan-2533-astra63-check.md`; "S+:n" of `library/plan-2514-S-plus-astra63.md`. For each block I say what is claimed, what I did, and my label. "No error found" is a report of my reading, not a label.

Order of work, stated exactly. The verdict of section 3, every computation and test listed in 4.11, the kernel files of 5.1 to 5.3 and a first complete reading of INPUT were done before I opened check 0, rows 2537 and 2538 or the ledger. The notes below were written out afterwards. At that time I read INPUT a second time in full, went through its section 3 again step by step (4.3), and added the pointers to check 0, to rows 2537/2538 and to the ledger. The reading of the earlier assessments changed no finding (section 6).

### 4.1 Preamble and INPUT section 1 (INPUT:1-28)

- INPUT:1-9 (expert prompt, choice of question, the Clay citation). Nothing below uses them. Read, not checked; the Clay PDF was not fetched again.
- INPUT:11 and INPUT:24, the falsifier. Two criteria fixed in advance: no change for the free control, and no change of the predicted sign under a finite change of the bare stress accompanied by the same change of its calibration. Both are applied to the projection `U (V/F)^2` that carries the claim. PROVED again by me: `(U, V, F) -> (z^2 U, w^2 V, z w^2 F)` leaves `U (V/F)^2` unchanged and the row shifts `(2s, 2w, s + 2w)` cancel in `eta` (kernel: `calibration`, `rowShift`, section 5.4). The free control is PLAN (7): `C = 72p/t^10`, so `d = 10 log 2` exactly (CITED 0:101, where it is derived twice).
  The criterion can fail: the uncalibrated `U` alone is not invariant under `S -> zS`. With my value of `s_*` (section 2) the uncalibrated `U_2/U_0` is `+22/9`, opposite in sign to `eta`. So the falsifier discriminates between the calibrated and the uncalibrated reading, and the calibrated one passes.
- INPUT:17, the contract. (a) Round count "attempt two, the last": agrees with the dispatch record in `FINISH.md:2647` (row 2539, item (ii)) and with 0:257 and 0:396. (b) Inputs taken from PLAN: (5)-(12) and the equivalence of (13) with `a > 0`. This is exactly the list at 0:396. The cited ranges 0:86-123, 0:340-359, 0:407-414 are check 0's section 7, its register 12.2 and its "Not verified" list. Correct. (c) (W), (P) and the literal lifts are taken as premises, the same condition under which check 0 holds PLAN:371-386 (0:105, 0:350). The pointers into the S+ check are right: its lines 64-73 contain "Confirmed at depth B: (W)" (line 66) and the uncertified imports (line 68); 263-267 is its paragraph on (W); 376-382 are its register rows 18 to 24, i.e. (P) to (W).
- INPUT:19-24. `U_0 = 72p`, `V_0 = F_0 = 96p`, `eta = U_2/U_0 + 2(V_2 - F_2)/V_0`, `a = -eta/(2 b_0)`: these are PLAN (7) and (9) (PLAN:336, PLAN:396), held by check 0 (0:101, 0:111). No new claim.
- INPUT:26, the guide. CHECKED by me as a guide only: I recomputed the two numbers from the stated formula in floating point: `d - d_* = 2.30300143e-05` and `d(2t) - d(t) = 3.37981369e-07` at `L = 96`, `a = 10/33`; they equal `J-2539/guide.log` to the printed digits. The log also shows the free control at the `1e-16` level and the uncalibrated excess `-1.0462e-4`. The guide is synthetic: `10/33` is put in. It tests bookkeeping and nothing else, as INPUT says.
- INPUT:28. The row 2537/2538 lines are cited correctly (2537:26-52 is its section 2; 2538:13-88 its section 1; 2538:76-84 the sufficient test and the list of missing proofs). I did not fetch the paper. I confirmed by reading INPUT sections 2 to 8 that no published graph value is an input: the number `-20/9` enters only through INPUT's own section 7.

### 4.2 INPUT section 2 (INPUT:31-48)

- INPUT:40, the count of integrations. PROVED again: the legs number `2n + j + 2 p_B` (marks, extra legs, bulk vertices), so `|E| - p_B = n + j/2`; a two-leg subtraction at order two leaves the order-zero quotient with `n`. Hence one factor `rho` on the bare order-two graph relative to its counterterm (S+:62: "The factors e^{-2zy} are not attached to loops inside an already computed counterterm"). Since `rho(0) = 1`, this factor matters only where the bare coefficient has a pole.
- INPUT:42-46, notation. `P^D = F^2/2` is the sum over `a < b`; `T^D_aa = (D - 4) F^2/4`. Checked.
- INPUT:48, the unpacking of (W). CHECKED by me as a reading of S+ at the cited lines: the interaction terms; the lines `u (q^2 delta - q q^t) e^{-u q^2} du`, whose `u`-integral is the Landau propagator; the scalar ghost line; the factor `e^{-2zy} = e^{eps (gamma_E - log 4 pi)}` per integration, which is the usual modified minimal factor; the Wick factorials; (P) for singletons. NOT checked, because it is the import: that the November `graphCorrelation` is this object. That is (W) itself, held at depth B by the S+ check (its lines 66 and 382), which also lists the release lemmas behind the marks as certified by nobody (its line 68).

### 4.3 INPUT section 3 (INPUT:51-85), labelled PROVED by INPUT

This section carries the passage from the letter of (W) (finite part at a finite upper heat length, then removal of that length) to ordinary continued integrals with the usual rules. I followed it step by step on the author's route.

Re-derived by me, PROVED:

- INPUT:53, the classification. Total order two equals the total excess of degrees over two, so after suppressing bivalent vertices there is one four-valent vertex (two circuits at one vertex) or two trivalent ones (three paths, or a bridge with a loop at each end, which is zero by `f^{aab} = 0`). A connected part of order `j` with `l` loops has `2 + j - 2l` external legs (from `sum deg = 2v + j` and `l = e - v + 1`). With `j <= 2`, `l >= 1`: rank zero would be a whole component, rank one is a one-leg colour zero, so only `(j, l) = (2, 1)` with two legs survives, and two such parts cannot coexist or nest. This is the single-subtraction rule at this order, and it agrees with S+:66-71 (parts are one-particle irreducible with `omega = H - d(w) >= 0`; here `omega = 2`).
- INPUT:53, the tadpole: `int_0^T u^{-D/2} du` has no pole at `D = 4` and tends to zero with the upper length. Correct.
- INPUT:59 and INPUT:63, the pole: degree `omega = 2` in the external momenta, simple, independent of the upper length; the radial integral of the Taylor term of degree `j'` is `R^{j'-2+2 eps}/(j'-2+2 eps)`, so only `j' = 2` has a pole and its residue does not depend on `R`. Correct.
- INPUT:61, uniqueness of the short circuit: in both surviving topologies the union of two distinct cycles is the whole graph, which contains a path joining marks; the cycle with the larger maximum would violate its own bound. Correct.
- INPUT:65-69, the long end. For `k` long lines isolating `b` components without a mark the exponent is `2k - 4(k - b) = 4b - 2k` at `D = 4` (one constraint per isolated component, `r^2` per line in the measure `dr/r`, `r^{-4}` per free momentum). I checked every case that is not negative outright: `b = 1, k = 1` needs a bridge (absent); `b = 1, k = 2` is saved by the two differentiated ends at the marks, or needs a self-loop at a trivalent vertex (colour zero); `b = 2, k = 4` (both cubic vertices isolated, joined by a double line) is saved by the differentiated ends at the marks; a bivalent counterterm vertex with `k = 2` is saved by its two momentum powers; the quartic tadpole is covered. I also counted the two-loop graphs directly in position space (both bulk points at distance `R`): `R^{-8}` for the crossed graph and `R^{-4}` for the self-energy graph. Strict decay holds, and stays strict for `D` near four.
- INPUT:81-84, the angular weight `pi^{(D-1)/2}/Gamma((D-1)/2) u^{(D-3)/2} ds du`. Correct.

Read, found standard, NOT re-derived (my label for these: ARGUED):

- INPUT:57-59: after extraction of the leading monomials the determinant is a positive unit on each ordered sector and the normalized matrices have bounded derivatives of every fixed order in the ratios. This is the standard sector factorization of the two graph polynomials. It is stated, with a sketch (Cauchy-Binet, one greedy minor), not carried out.
- INPUT:63 and INPUT:71: the Taylor remainders and the "integrable majorants uniformly on the circle ... for any fixed number of shape derivatives" in sectors where short and long lengths occur together. Stated from the separate short and long counts; the joint estimate is not written out.
- INPUT:76-80: the rules (line contraction by `-d/du`, scaleless integrals zero, routings, staged Gaussian integration, traces equal to `D`), with the auxiliary-power device for doing one parameter at a time. These are the standard rules of dimensionally continued parametric integrals; the proof given is an outline.
- INPUT:81, the extension of the Gaussian-smeared identity to compactly supported axial test functions by Fourier inversion with polynomial bounds. Outline.

Assessment. I found no error and no step that I believe to be false. The label PROVED is more than the page supports for the four items just listed; ARGUED is the label I can confirm. Two remarks limit what this costs:

1. Part of the section restates an import. S+:405 claims, as part of the derivation of (W), "the order in the definition, first regularPart at finite T, then irRemoved, and even commutation on these renormalized analytic extensions", and adds "We do not commute the two limits on separate pole graphs". The S+ check holds this at depth B (its register row 22, line 380; its line 259: the limit is "locally uniform on a small disc in z, with position derivatives on compact separated sets"; its line 261: "Proved on the renormalized sums only").
2. What INPUT needs beyond that import is the convergence of the bare graph and of the counterterm graph separately, at this order, and the rules of INPUT:78-80 for the limits. For the first there is a short argument (mine, ARGUED, listed in section 9 as N7): the counterterm coefficient is a fixed tensor independent of the upper length and bounded on a small circle `|eps| = delta`; the order-zero circuit through separated marks converges uniformly there; so the bare graph, being the difference of the renormalized sum and the counterterm graph, converges uniformly on that circle as well.

Nothing in either kernel record touches this section, and no computation of mine tests it directly. What my computations do test is its output: the rules of INPUT:78 are the rules my integrator uses, and the results satisfy tests that those rules could have failed (section 1).

### 4.4 INPUT section 4 (INPUT:88-121)

- INPUT:90, the statement of the open two-leg lemma. CHECKED by an independent exact computation (section 2): the one-loop pole of the 1PI vertex of `O_{ab,cd}` with two legs has 92 monomials at `X^0` and 8 at `X^1` (`X = 1 - xi`); off shell it is not in the span of the four curvature bilinears; modulo `p_i^2` and `p_i . e_i` it is, exactly, with `c = (-2 - X/2, 7/6, -1/12, -2)`. This is the lemma "in this use", in every covariant gauge, including the Landau point `X = 1` that (W) uses.
- INPUT:92-117, the proof. I followed it and found no error: (14) is the one-loop 1PI functional in an external field, with no ghost cycle through a purely gauge mark; under `delta A = R_A lambda` both Hessians are conjugated and only the gauge-fixing operator changes, by `M a = x [a_mu, d_mu lambda]`; (15) is correct (differentiate `J' R_A = 0`; multiply `G^{-1}` into `R_A B`); the term with `Y R_A` carries the free field equation of the external leg; the term with `O'' R_A B` has a logarithmic loop whose pole is a constant multiple of the identity acting on `d lambda`, and `O'_0(A)[d lambda] = 0`; a leg that ends in a remote linearized curvature is coclosed and harmonic away from that end; subtracting a gradient with a linear and a quadratic polynomial removes the value and the symmetric first derivative at the mark, so only the two antisymmetric derivatives survive. The computation above shows both halves of this picture: equation-of-motion and gauge terms are present off shell and absent on shell.
- INPUT:119, the caution on dimension (residue traces equal four, leg contractions equal `D`, no identity special to four vectors used). Consistent with my computation, which keeps all external indices and momenta symbolic.
- INPUT:121, the bulk pole and its allocation. CHECKED: the self-energy pole is `(5/3 + X/2)(p^2 delta - p p^t)` (section 2); the `p p^t` part is annihilated by a leg ending in a curvature; the `p^2` part reproduces the line; a circuit through `n` bivalent marks has `n` lines, so half a line correction per end is one line correction per mark. The Wick multiplicities (both orders of the two open slots against the `2!`) are right; my Wick engine counts them by enumeration and reaches the same totals.

### 4.5 INPUT section 5 (INPUT:124-166)

- INPUT:126, the first paragraph. This is the step that removes the difficulty named at PLAN:452 and at 2538:84 (a four-axis index sum against a continued one). PROVED again by me in section 3, link 1: the (W) pole is taken at open slots before any new trace (S+:62), the subtracted open tensor is regular coefficient by coefficient, so its four-axis sum and its `D`-trace have the same limit. The sentence "This reasoning would fail for the unprepared graph" is right and important: for the unsubtracted graph the two traces differ by `(D - 4)` times a pole.
- INPUT:128-134, (16). PROVED again by me given the lemma: on a symmetric traceless test the trace of the pole tensor over the second index pair is `[c1 + (D - 2) c2 + c4]` times the free mark (the `delta_ac` terms drop); on the scalar it is `[c1 + 2(D - 1) c2 + D(D - 1) c3 + c4]` times the free scalar; the same numbers occur wherever the mark sits, because the pole is a local replacement at the mark. For the three lists: flux, `v_S + 2 v_P + 3` line corrections; scalar pair, `2 v_P + 2`; curl pair, `2 v_S + 2`; with one line correction per mark this is (16). "No values for the two multipliers have been assumed": true of INPUT. My values: `v_S(D) + leg = (7/6)(D - 4)` and `v_P(4) + leg = 11/3`, both independent of the gauge parameter.
- INPUT:138-150, the odd derivation and the independence of the gauge parameter. The algebra is right (`s^2 = 0`; completing the square in `b`; traceless Jacobians; `<sX> = 0` order by order as a Wick identity). CHECKED by computation at the two-point level: in a general covariant gauge the coefficients of `X^1` and `X^2` of the bare two-loop `<T T>` vanish identically for every projection I formed (section 1), and the sums `v_S + leg`, `v_P + leg` do not depend on `X` for any `D` (section 2). So the use of Feynman gauge for the bare graph next to Landau gauge in (16) is confirmed where I could compute it.
- INPUT:152-164, (17). The derivation is the standard translation identity of the dimensionally continued theory: the Lie derivative commutes with `s`, the gauge-fixing part is exact, the field Jacobian is scaleless, and `delta I = -int (d_a v_b) T^D_ab` (checked by hand, with the sign). The probe: `d_b v_b = 0` by antisymmetry, `v = e` where `chi = 1` (from `d_a (y_a e_b) = D e_b` and `d_a (y_b e_a) = e_b`), so `(D - 1)^{-1}` is the right factor. It is the radial instance of PLAN's probe (PLAN:302-306 allows any smooth `chi` equal to one near 0 with support in the ball of radius 1/2), so the choice is inside PLAN's scope.
  What I tested: (i) the pole-level consequence `r_S(4) = 0`, by direct computation that does not use (17) (section 2); (ii) the same identity with a stress in the place of the scalar pair, i.e. transversality of the bare two-point tensor, exactly in `D` at two loops and in each gauge power (section 1). What I did not test: the finite part of the three-point relation itself. No three-point function was computed by anyone.
- INPUT:164, last sentences: PLAN's flux is defined through rotated off-diagonal marks (PLAN:308-320); INPUT uses the contraction with the symmetric traceless gradient. These agree because the limiting (W) expressions are tensors under rotations of the four axes (delta tensors and positions only), and because a traceless contraction does not see the trace part. PROVED (short, re-derived).
- INPUT:166. Transversality and the trace identity: confirmed by computation (section 1: three momentum projections zero; double trace equal to `(D - 4)^2/16` times the scalar correlator at one and two loops).

### 4.6 INPUT section 6 (INPUT:169-190)

- INPUT:171-183, (18). Given (16) and (17) this is algebra, redone by hand and stated for the kernel (`ward`, `shift18`, `shift18_div`, section 5.4): `F_D(R_2) - V_D(R_2) = (r_S(D)/eps) V_D(B_0)`; the left side is regular and `V_D(B_0) -> 96p != 0`, so `r_S(4) = 0`; then `F_2 - V_2 = s_* V_0`; then (16) on the curl pair shows that the bare separated reading is regular and `U_2 = U_2^bare + 2 s_* U_0`; the two `s_*` cancel in `eta`. HOLD. The remark that `s_*` may not be set to zero is right: I find `s_* = 7 C_A/(48 pi^2)` in units of `x^2` (section 2; my number, section 9).
- INPUT:185-190, the tensor reconstruction. PROVED again: the first structure has double trace zero and full contraction `(D - 1)D - 2`; the second has double trace `(D - 1)^2`; the double trace of the bare tensor is `(D - 4)^2/16` times the scalar correlator, which I find equal to `eps` at one loop and `11/3` at two loops in the units of section 1, hence finite, hence local after multiplication by the cleared projectors. With the vanishing double pole of the full contraction the ratio of logarithm coefficients of the full contraction is the ratio for the spin-two structure. The curl is formed at arbitrary spatial momentum; nothing is read at zero spatial momentum.

### 4.7 INPUT section 7 (INPUT:193-333)

- INPUT:202-220, the pairing rule (19) and the vertices. (19) re-derived: twice the norm of `-M + delta tr M/4` is `2 M.M + (D/8 - 1)(tr M)^2`. The cubic weight `-x d_i A_j . [A_i, A_j]` and the quartic grouping checked by hand.
- INPUT:227-239, (20) with its symmetry factors and signs. These are typed by hand in INPUT and are not covered by its kernel files (section 5.1). I did not re-derive each factor separately. I reached the same total without them: my engine enumerates all Wick matchings of the raw monomials (372 for two cubic vertices, 24 for the quartic, 10 for the ghost pair, 36 + 36 for one cubic mark, 6 for two cubic marks), and the kernel recomputes each of them (section 5.2).
- INPUT:241-249, the self-energy multiplier `Pi = (3D - 2)/(2(D - 1))`. CHECKED: my engine gives the self-energy class `(10/3, 34/3)` for twice the contraction, gluon loop `(19/6, 32/3)` plus ghost loop `(1/6, 2/3)`, equal to INPUT's `4 Pi t_0 (I_0 - 2 I_1 + I_2)` (section 1).
- INPUT:254-268, the numerator, the reduction to three faces, the orbit table, `t_0`. The reduction is consistent with my integrator, which keeps all five invariants: a product-type integral with a missing line is scaleless, cancelling two lines of one loop or of one side is scaleless, cancelling `A, H` or `B, C` leaves the sunset. `t_0 = (64 - 56D + 12D^2)/32 = 1 - 5 eps/2 + ...` and `2 t_0 G = 2/eps - 1` agree with my one-loop `1/eps - 1/2`. The seven orbit sums, pushed through my integrator with the weights (21), give every row of INPUT's residue table (`replay21.py`, section 1).
- INPUT:270-282, the kernel certificate. Replayed (section 5.1). The coding bound (`b = 2^64`, exponents `i + 4j + 16l`) is argued in the text and its arithmetic part is the theorem `coding`; I did not re-derive the bound of 650 summands.
- INPUT:287-311, the integrals and the weights (21). The bubble formula, the two expansions, `I_1/I_0 = -eps/(2 - 3 eps)`, `I_2/I_1 = 1/3` checked by hand; the weights reproduced by `replay21.py`.
- INPUT:313-333, the residue table and (22). CHECKED independently: sum `(0, -20/9)` against my `(0, -10/9)` for the single contraction; the factor two between a two-loop pole and its logarithm; `-(20/9) C_A/(4 pi)^2 = -5 C_A/(36 pi^2)`. Kernel: `Pole2541.twoLoop`, `numbers`.

### 4.8 INPUT section 8 (INPUT:336-361)

- INPUT:338. `144 p eta = -20 D_g C_A/pi^6` and `a = 10/33` (kernel arithmetic: `Pole2541.numbers`). The same `C_A` in the colour contraction and in `b_0`: the release defines `oneLoopBeta` as `11 casimir/(48 pi^2)` with the Casimir of the same bracket and metric (FormalConversion.lean:13-20; 0:109 reaches the same conclusion). "For every simple group with the stipulated matched witness": the scope is stated correctly; no existence for another group is inferred.
- INPUT:340-345. `Y/Y_0 = 1 + eta g_t^2 + O(g_t^3) = 1 - 10/(33 L) + o(1/L)`: PLAN (8), (9) with the matching clauses as hypotheses. The error has two sources, both imported: the uniform remainder `A |g_r|^{N+1}` of the matched expansion, and `g_r sqrt(2 b_0 log(1/r)) -> 1`. The second is a limit without a rate, so no onset time can be extracted. INPUT says so.
- INPUT:346-359. The three limits are PLAN (10) (PLAN:402-409) with `a = 10/33`, held by check 0 (0:113). The step from limits to the boxed inequalities is elementary and correct: each scaled quantity is eventually above half its positive limit; `Y(2t)/Y(t) = exp[-(d - d_*)]`. I re-derived the three leading terms from `Y = Y_0 (1 - a/L)`: `a h/(L(L - h))`, then `-d/dL`, then the shift `L -> L - h`. No little-oh is differentiated in INPUT; the differentiation is PLAN's (10)-(11), on the shape variable with the frame frozen.
- INPUT:361, scope. Correct as written: the result is the entry consumed at PLAN:54-66 and short-time growth, on the same witness; nothing on late visits, H, M, a gap or an endpoint; no strict weakening is claimed.

### 4.9 INPUT section 9 (INPUT:364-435)

Replayed: both kernel files, exit status 0, sixteen axiom lines identical, hashes equal (section 5.1). The description of what the kernel covers (INPUT:388) is accurate and does not overstate. The scratch Python files and their logs are declared outside the proof; I did not read them. INPUT:366 reports two failed text edits and one refused process query; these are process events and affect no claim.

### 4.10 The J items of the check text

| Item | Finding |
|---|---|
| sign | Bare two-loop simple pole negative against a positive one-loop pole; hence `eta < 0`, `a > 0`, `Y` below `Y_0` and rising to it as `t -> 0`, `Y(2t) < Y(t)`, `d > d_*`. Each step checked. The sign of the uncalibrated raw `U_2` is the opposite one (my `s_*`). |
| order | First non-zero correction is order `x^2` (two loops). Order one is zero by parity of the pairings (0:106). The remainder is `O(g^3)`. |
| first surviving graph contribution | At order `x^2`: two bulk cubics (crossed graph and gluon self-energy), bulk quartic, ghost loop, one cubic mark with one bulk cubic (two placements), two cubic marks. The quartic part of a mark pairs only into a tadpole. The double pole cancels; the simple pole `-20/9` is the first surviving term. Same class list in INPUT and in my enumeration. |
| Ward normalization | (17) and (18). The calibration removes exactly the finite term `2 s_*` that the four-axis mark carries. Without it the sign would be read wrongly. |
| projection | Curl at arbitrary spatial momentum; the scalar structure is finite and local at this order (and is annihilated by the curl in any case, 2538:33). |
| scheme dependence | None in `eta`: invariant under rescaling of both marks, under a coupling substitution with unit linear term, under the factor `rho`, and independent of the gauge parameter (computed). A change of the unit of time shifts `L` by a constant and changes nothing at order `1/L`. |
| actual errors | `o(1/L)` without a rate; three eventual inequalities with an unspecified `tau`. No numerical error bar exists or is claimed. |
| dyadic entry | `d(t) > d_*` for every `0 < t < tau`, more than the one entry PLAN:54 asks for. |
| scope of the growth statement | `d` strictly increasing on `(0, tau)` on the one witness; no statement beyond `tau`, none uniform in the witness. |

### 4.11 Attempts to falsify, with their outcomes

| Assertion (INPUT lines) | Test that could have failed | Outcome |
|---|---|---|
| (22), value `-20/9` (313-331) | independent exact computation, different rules of bookkeeping, general gauge | agrees; my first run, with a routing bug, failed the preset tests and did not agree |
| double pole zero (321) | same | zero |
| gauge independence of the bare graph (150) | coefficients of `X`, `X^2` | zero identically |
| transversality (166) | three momentum projections at two loops | zero identically |
| two-leg lemma (90) | membership of the computed pole in the span | not a member off shell, a member on shell |
| `r_S(4) = 0`, a consequence of (16)-(17) (176) | direct sum of vertex and leg poles | zero in every gauge |
| scalar multiplier (128) | must reproduce the one-loop coefficient `11/3` | `11/3` in every gauge |
| self-energy multiplier (247) | my engine's self-energy class | equal |
| weights (21) and residue table (301-321) | INPUT's orbit sums through my integrator | every row equal |
| calibration invariance (24) | uncalibrated reading | not invariant; calibrated reading invariant |
| limits to inequalities (346-359) | direct expansion of `Y_0 (1 - a/L)` and the guide numbers | agree |
| my integrator | 6250 integration-by-parts identities, kite value, `11/3`, `73/4` | all pass |

No assertion of INPUT failed a test. The assertions I could not put to a computational test are those of INPUT section 3 (analytic regularity) and the finite part of the three-point identity (17).

## 5. Kernel record and trust boundary (Lean 4.36.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9)

(Sections 5.1 to 5.3 were written before section 4; section 5.4 after it.)

### 5.1 INPUT's two files, replayed

Copies of `J-2539/Tensor.lean` and `J-2539/Residue.lean` were run in `check-2541/input-replay/` (nothing was written in the staged folder). SHA-256 of both copies equal the values in INPUT section 9 (`fffa1f33...e43725`, `eb5dc0ba...f9c57`). Memory gate 66 percent free before each; exit status 0 for both; 3.3 s and 0.5 s; the sixteen `#print axioms` lines are identical to INPUT's `tensor.log` and `res2.log` (compared by `diff`). Neither file contains `native_decide`, `sorry`, an `axiom` declaration, `unsafe` or `implemented_by`; proofs are `decide +kernel` and `grind`. CHECKED by me.

What those files certify, read from the source: `Tensor.lean` contracts the hand-written vertex products of INPUT (19)-(20) and evaluates the result on three coordinate faces only (`A,H` with `B=C=E=0`; `B,C`; `E`), by Kronecker substitution, against typed polynomials. `Residue.lean` is first-order jet arithmetic in `eps` on typed coefficient lists and typed weights. So INPUT's kernel record covers: the numerator on the three faces, the regrouping, and the arithmetic of the pole table. It does not cover: the symmetry factors and signs in (20) (typed weights `6, -6E, -24H, 8AH`), the reduction to three faces, the integral weights (21), or the self-energy formula. INPUT says this itself in section 9. My computation of section 1 reaches the same pole pair without any of those four inputs.

### 5.2 My own encoding

Two files, `check-2541/lean/Wick2541.lean` and `check-2541/lean/Pole2541.lean`, prelude only (no `import`), every theorem by `decide +kernel`. They are a port of my Python engine, not of INPUT's files, and share nothing with them: raw Lagrangian monomials and enumerated Wick matchings instead of typed graphs with typed weights; all five invariants instead of three faces; Gamma-function table for every monomial instead of seven typed weights.

**Part A, `Wick2541.lean` (73 theorems).** For each class of the order-`g^2` expansion of the bare `256 <T_mn T_mn>` (Feynman gauge) the kernel enumerates the matchings, routes the momenta, evaluates colour and the ghost sign, contracts the Lorentz indices and compares the resulting Laurent polynomial in `A, B, C, H, E` and `D` with a literal table, by Kronecker substitution (base `2^40`, exponents shifted by 2, radix 6, powers of `D` in separate slots). The literal tables are produced by my Python engine and are untrusted hints; the kernel recomputes every chunk.

| class | vertices | weight | matchings (connected) | theorems |
|---|---|---|---|---|
| free | `T0 T0` | 1 | 2 (2) | `count_free`, `free_0_2` |
| v3v3 | `T0 T0 V3 V3` | 1/2 | 372 (360) | `count_v3v3`, 47 chunks of 8 |
| v4 | `T0 T0 V4` | -1 | 24 (24) | `count_v4`, 3 chunks |
| gh | `T0 T0 VGH VGH` | 1/2 | 10 (8) | `count_gh`, 2 chunks |
| t1a, t1b | `T1 T0 V3`, `T0 T1 V3` | -1 | 36 (36) each | `count_*`, 5 chunks each |
| t1t1 | `T1 T1` | 1 | 6 (6) | `count_t1t1`, `t1t1_0_6` |

`assemble1` and `assemble2` state that the free class, and the sum of the 63 order-`g^2` chunks, equal the grouped tables `lit1`, `lit2`. The text of those two tables is byte-identical in the two files (checked by script; SHA-256 of the block `5d37f2c7...75aa1228`).

**Part B, `Pole2541.lean` (6 theorems).** Exact fractions and truncated Laurent series (six terms, exact through that relative order). `bubble`: `G(1,1) = 1/eps + 2 + 4 eps + 8 eps^2`. `kite`: `F(1,1,1,1,1)` has no pole; its nested part starts at `eps^-3` with coefficient `-1` (so the value is `6 zeta(3)`). `oneLoop`: `256 <T_mn T_mn> = 256/eps - 128 + O(eps)`. `twoLoop`: no `eps^-4, eps^-3, eps^-2` term and simple pole `-2560/9`, with the nested part starting at `eps^-3` or later, so that the transcendental factor `tau = 1 - 6 zeta(3) eps^3 + ...` cannot enter below `eps^0`. `numbers`: `2(-2560/9)/256 = -20/9`, `/16 = -5/36`, `(5/36)/(2 * 11/48) = 10/33`, `144 * (-5/36) = -20`, `-(1/66)(-20) = 10/33`. `split`: with `s_* = 7/48`, `(eta + 2 s_*) 72 = 11`, `-s_* 96 = -14`, `2*11 + 3*(-14) = -20`.

**Runs.** Memory gate before each run: 66 percent free (`wick.pre`, `pole.pre`). One job at a time, `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 <file>`.

| file | SHA-256 | exit | wall time | peak resident memory |
|---|---|---|---|---|
| `Wick2541.lean` | `0b3174ec17442fa463908807ed8fe0621a6c926f17c3ece0727316aba53bd354` | 0 | 154 s | 2.28 GB |
| `Pole2541.lean` | `8d6aaf4f7f53b21a9919913921eb484dab01da3a657f73e35e8e19b68d031f21` | 0 | 2.3 s | 0.63 GB |

Failures and controls, reported plainly:

- First full run of `Wick2541.lean` (`wick_attempt1.log`): 72 of 73 declarations accepted, the last one (`assemble2`) reported `(deterministic) timeout at isDefEq, maximum number of heartbeats (200000)`. This is the elaborator's allocation counter, which also counts kernel allocations made inside one command. I added `set_option maxHeartbeats 0` (an elaborator resource limit; it changes nothing the kernel accepts) and reran the whole file; the table above is the rerun.
- A first trial with chunks of 40 matchings passed but peaked at 3.6 GB resident memory (`wick_try2.log`), close to the 4000 MB limit; I reduced the chunk size to 8.
- Negative controls (must fail, and do, with `(kernel) application type mismatch`): `neg_pole.lean` (pole `-2561/9` instead of `-2560/9`); `neg_wick1.lean` (one literal coefficient changed by one unit); `neg_wick2.lean` (two index slots exchanged in one term of the order-`g` operator).
- No `native_decide`, no `sorry`, no `axiom`, no `import`.

**Trust boundary of my encoding.** The kernel certifies: (a) that the stated enumeration, colour, sign, routing and contraction rules, applied to the stated raw monomials, give the literal integrand; (b) that the stated Gamma-function table, applied to that integrand, gives the stated Laurent coefficients; (c) the final arithmetic. It does not certify, and these remain written mathematics or tests:

1. that the raw monomials, the weights `1/2, -1, 1/2, -1, 1` of the exponential series, the omission of same-vertex pairings (massless tadpoles) and of disconnected matchings are the Feynman rules of the bare theory at this order (standard; the quartic part of the operator pairs only with a tadpole);
2. that any admissible routing gives the same integral (shift invariance), and that a coefficient-wise identity follows from the Kronecker identity (coefficient bound in the header of `Wick2541.lean`: every coefficient below `2^33`, base `2^40`; exponent range checked by the engine itself);
3. that the one-loop tensor formula in the header of `G` and the two reductions (`Fprod`, `Fnest`) and the triangle rule are true statements about the integrals. These are tested, not proved, by `check-2541/ibp_test.py` (6250 integration-by-parts identities, 0 failures), by the kite value, by the gauge and transversality tests of section 1 and by the `73/4` test above;
4. everything analytic: that the bare pole pair controls the separated coefficient, (16)-(18), and the passage to the measured theory.

Gauge-parameter independence and transversality are in exact rational Python only (section 1), not in the kernel. The one-loop open-index computation of section 2 (`r_S(4) = 0`, `s_* = 7/3`) is in exact rational Python only; `split` certifies arithmetic that starts from `7/48`, not the number itself.

### 5.3 Verbatim `#print axioms` output of my files

`check-2541/lean/pole.log`:

~~~text
'Pole2541.bubble' depends on axioms: [propext]
'Pole2541.kite' depends on axioms: [propext]
'Pole2541.oneLoop' depends on axioms: [propext]
'Pole2541.twoLoop' depends on axioms: [propext]
'Pole2541.numbers' depends on axioms: [propext]
'Pole2541.split' depends on axioms: [propext]
~~~

`check-2541/lean/wick.log` (73 lines, all identical in form):

~~~text
'Wick2541.count_free' depends on axioms: [propext]
'Wick2541.free_0_2' depends on axioms: [propext]
'Wick2541.count_v3v3' depends on axioms: [propext]
'Wick2541.v3v3_0_8' depends on axioms: [propext]
'Wick2541.v3v3_8_16' depends on axioms: [propext]
'Wick2541.v3v3_16_24' depends on axioms: [propext]
'Wick2541.v3v3_24_32' depends on axioms: [propext]
'Wick2541.v3v3_32_40' depends on axioms: [propext]
'Wick2541.v3v3_40_48' depends on axioms: [propext]
'Wick2541.v3v3_48_56' depends on axioms: [propext]
'Wick2541.v3v3_56_64' depends on axioms: [propext]
'Wick2541.v3v3_64_72' depends on axioms: [propext]
'Wick2541.v3v3_72_80' depends on axioms: [propext]
'Wick2541.v3v3_80_88' depends on axioms: [propext]
'Wick2541.v3v3_88_96' depends on axioms: [propext]
'Wick2541.v3v3_96_104' depends on axioms: [propext]
'Wick2541.v3v3_104_112' depends on axioms: [propext]
'Wick2541.v3v3_112_120' depends on axioms: [propext]
'Wick2541.v3v3_120_128' depends on axioms: [propext]
'Wick2541.v3v3_128_136' depends on axioms: [propext]
'Wick2541.v3v3_136_144' depends on axioms: [propext]
'Wick2541.v3v3_144_152' depends on axioms: [propext]
'Wick2541.v3v3_152_160' depends on axioms: [propext]
'Wick2541.v3v3_160_168' depends on axioms: [propext]
'Wick2541.v3v3_168_176' depends on axioms: [propext]
'Wick2541.v3v3_176_184' depends on axioms: [propext]
'Wick2541.v3v3_184_192' depends on axioms: [propext]
'Wick2541.v3v3_192_200' depends on axioms: [propext]
'Wick2541.v3v3_200_208' depends on axioms: [propext]
'Wick2541.v3v3_208_216' depends on axioms: [propext]
'Wick2541.v3v3_216_224' depends on axioms: [propext]
'Wick2541.v3v3_224_232' depends on axioms: [propext]
'Wick2541.v3v3_232_240' depends on axioms: [propext]
'Wick2541.v3v3_240_248' depends on axioms: [propext]
'Wick2541.v3v3_248_256' depends on axioms: [propext]
'Wick2541.v3v3_256_264' depends on axioms: [propext]
'Wick2541.v3v3_264_272' depends on axioms: [propext]
'Wick2541.v3v3_272_280' depends on axioms: [propext]
'Wick2541.v3v3_280_288' depends on axioms: [propext]
'Wick2541.v3v3_288_296' depends on axioms: [propext]
'Wick2541.v3v3_296_304' depends on axioms: [propext]
'Wick2541.v3v3_304_312' depends on axioms: [propext]
'Wick2541.v3v3_312_320' depends on axioms: [propext]
'Wick2541.v3v3_320_328' depends on axioms: [propext]
'Wick2541.v3v3_328_336' depends on axioms: [propext]
'Wick2541.v3v3_336_344' depends on axioms: [propext]
'Wick2541.v3v3_344_352' depends on axioms: [propext]
'Wick2541.v3v3_352_360' depends on axioms: [propext]
'Wick2541.v3v3_360_368' depends on axioms: [propext]
'Wick2541.v3v3_368_372' depends on axioms: [propext]
'Wick2541.count_v4' depends on axioms: [propext]
'Wick2541.v4_0_8' depends on axioms: [propext]
'Wick2541.v4_8_16' depends on axioms: [propext]
'Wick2541.v4_16_24' depends on axioms: [propext]
'Wick2541.count_gh' depends on axioms: [propext]
'Wick2541.gh_0_8' depends on axioms: [propext]
'Wick2541.gh_8_10' depends on axioms: [propext]
'Wick2541.count_t1a' depends on axioms: [propext]
'Wick2541.t1a_0_8' depends on axioms: [propext]
'Wick2541.t1a_8_16' depends on axioms: [propext]
'Wick2541.t1a_16_24' depends on axioms: [propext]
'Wick2541.t1a_24_32' depends on axioms: [propext]
'Wick2541.t1a_32_36' depends on axioms: [propext]
'Wick2541.count_t1b' depends on axioms: [propext]
'Wick2541.t1b_0_8' depends on axioms: [propext]
'Wick2541.t1b_8_16' depends on axioms: [propext]
'Wick2541.t1b_16_24' depends on axioms: [propext]
'Wick2541.t1b_24_32' depends on axioms: [propext]
'Wick2541.t1b_32_36' depends on axioms: [propext]
'Wick2541.count_t1t1' depends on axioms: [propext]
'Wick2541.t1t1_0_6' depends on axioms: [propext]
'Wick2541.assemble1' depends on axioms: [propext]
'Wick2541.assemble2' depends on axioms: [propext]
~~~

### 5.4 Decision-bearing statements in the kernel (`check-2541/lean/Logic2541.lean`)

Added after section 4. Prelude only, no `import`; algebra by `grind` over an arbitrary commutative ring or field, decision logic by `decide`. `grind` is a tactic: it builds a proof term, and the kernel checks that term like any other (no compiled code is trusted; the axiom lines below show only the three standard axioms, and neither `sorryAx` nor a compiler-trust axiom). Memory gate 67 percent free (`logic.pre`); SHA-256 `88e750b73323aebaa770218f3fddcf4343f32943b18224bd5ce9c10f33aa5dac`; exit status 0; 3.3 s; peak resident memory 0.42 GB. (This is the second run. The first, of a file identical except for a wrong line pointer in two comments, `FINISH.md:71` for `FINISH.md:70`, also exited with status 0 and the same ten lines; I corrected the comments and ran the file again so that the recorded hash is that of the file on disk.)

What it states:

- `shift18`, `shift18_div`: from `F2 - V2 = s V0` and `U2 = Ub + 2 s U0`, the combination `U2/U0 + 2 (V2 - F2)/V0` equals `Ub/U0` (cross-multiplied in any commutative ring; with divisions in any field, `U0, V0 != 0`). This is the algebra of INPUT (18).
- `ward`: from (16) for the flux list and for the scalar pair and (17) at orders zero and two, `RF - RV = rS e B0V`. This is the first display of INPUT section 6.
- `calibration`, `rowShift`: the two invariances of INPUT:24.
- `sufficient2538`: the algebra of the sufficient test of row 2538 (2538:76-82): local changes `S -> (1 + s g^2) T`, `P -> (1 + w g^2) P` and the reference translation identity give `(U2 - Ud) V0 = 2 (F2 - V2) U0`.
- `jOrdinaryAttemptsEnd`, `jEarnsNoRepair`, `ruleIsNotVacuous`, `repairCanBeEarned`: rule 13(c) and PLAN rule 6 read literally, applied to line J (section 7.4).

Trust boundary: the kernel checks the algebra for arbitrary ring elements, and the decision functions on the stated field values. That the quantities of INPUT satisfy the hypotheses, and that the record of line J has the stated field values (two rounds, no lemma at a named coupling in the band, no failed step), are inputs from sections 4 and 7. Negative control `neg_logic.lean` (shift `s U0` in place of `2 s U0`): rejected, exit status 1.

~~~text
'Logic2541.shift18' depends on axioms: [propext, Classical.choice, Quot.sound]
'Logic2541.shift18_div' depends on axioms: [propext, Classical.choice, Quot.sound]
'Logic2541.ward' depends on axioms: [propext, Classical.choice, Quot.sound]
'Logic2541.calibration' depends on axioms: [propext, Classical.choice, Quot.sound]
'Logic2541.rowShift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Logic2541.sufficient2538' depends on axioms: [propext, Classical.choice, Quot.sound]
'Logic2541.jOrdinaryAttemptsEnd' does not depend on any axioms
'Logic2541.jEarnsNoRepair' depends on axioms: [propext]
'Logic2541.ruleIsNotVacuous' does not depend on any axioms
'Logic2541.repairCanBeEarned' depends on axioms: [propext]
~~~

## 6. The earlier assessments, read after sections 1 to 3 and 5.1 to 5.3

**Marker.** Up to this point I had read, of earlier assessments of PLAN or INPUT, only what my own footer says (that rows 2537 and 2538 predict `a = 10/33`, that row 2538 left the match OPEN, that check 0 exists and found no failing claim) and the first 200 characters of the ledger rows around 2533 to 2541 from one search made after section 3 was written. For the import (W) I had read the register of the S+ check (rows 1 to 30), to learn at which depth (W) is held; that is an assessment of an import, not of INPUT. I then read in full: check 0 (417 lines, its section 11 absent from the staged copy), row 2537's note (116 lines), row 2538's check (268 lines), the ledger rows 2533 and 2536 to 2541, rules 12 to 14 (`FINISH.md:69-71`), and the S+ check at the lines INPUT cites.

**I was not blind to the target.** The value `10/33` was in my footer before I computed anything. What protects my computation against steering is stated in sections 1 to 3: the tests were fixed in advance and do not involve the target (gauge independence, transversality, trace identity, vanishing double pole, the coefficients `11/3` and `73/4`); no symmetry factor or relative sign is typed in by hand; and the one failure (a routing bug) was found by those tests and repaired by a structural change, not by adjusting a factor.

### 6.1 Check 0 (row 2536)

- It holds PLAN (5)-(12) and the equivalence of (13) with `a > 0`, conditional on the November statements, and leaves (13) OPEN (0:119, 0:356). INPUT takes exactly these as inputs. I did not re-verify them (they are the checked inputs of this run); incidentally I re-derived the arithmetic of (9), the leading terms of (10) and the properties of the probe, and they agree.
- It names the missing step: "relating the paper's D-dimensional stress to the raw four-axis mark S, including finite evanescent parts, or evaluating V_2 - F_2" (0:122). INPUT takes the first route: (16)-(18) relate the two without evaluating either `s_*` or `V_2 - F_2`. My section 2 evaluates them.
- It guessed the value `-20 D_g C_A/pi^6` conditionally on the identification (0:122). Same number as INPUT and as my computation.
- Its decision (0:396): J is round two, the last ordinary attempt. Agrees with INPUT:17 and the ledger.
- It assigns to this check the rule 14(b) check of a two-round end of J, "limited as in section 10.4" (0:305, 0:399). Carried in section 7.4.

Nothing in check 0 conflicts with my sections 1 to 5.

### 6.2 Rows 2537 and 2538

- Row 2537 reads `a = 10/33` from a published formula and argues the identification with PLAN's reading in four steps. Row 2538 holds the continuum value from two further published calculations and marks the identification OPEN, the first unsupported step being that Ward normalization "cannot match two prescriptions" (2538:9, 2538:17, 2538:74).
- Row 2538 rests the continuum number on three published calculations. INPUT section 7 and my section 1 are two further determinations, made separately and neither using a published graph value: `Y_pert/Y_free = 1 - (5 C_A/9)(g^2/(4 pi^2))`, the same as 2538:42 with `K/B = 5 C_A/9`.
- Row 2538's warning that the continuation of the index sum "can multiply a subdivergence by an evanescent factor and leave a finite insertion" (2538:84) is borne out: that insertion is `s_*`, and I find it non-zero.

### 6.3 Does INPUT close the item that row 2538 left OPEN?

The item (ledger row 2538): "OPEN: that the plan's own coefficients match it (a sufficient test is given: the normalized shift of the shear entry equals 2(F_2 - V_2)/V_0)". Row 2538 lists what a proof must supply (2538:84). Against that list:

| Required by 2538:84 | Where INPUT supplies it | My check |
|---|---|---|
| bulk action, coupling and field conventions through this order | INPUT:40-48 | reading of S+ confirmed (4.2); the identification with the release is the import (W) |
| changes of Wick lifts, subgraph extensions and finite subtractions reduce to common local changes on the two separated readings and on the three-point shell, with derivatives | INPUT:53-71, 126-134, formula (16) | counting re-derived; (16) re-derived given the lemma; analytic preliminaries ARGUED (4.3, 4.5) |
| decoupling of equation-of-motion, gauge-fixing, ghost or exact insertions | INPUT:90-121, 138-150 | lemma confirmed by direct computation, off shell and on shell; gauge independence confirmed by computation (4.4, 4.5) |
| the evanescent factor times a subdivergence | INPUT:126, 176-177 (`s_*`) | confirmed and evaluated: `s_* = 7 C_A/(48 pi^2)` (mine) |
| the same shear factor in the flux and in each curl slot | (16), the count `m` | re-derived (4.5) |
| the relation itself | (18) | algebra PROVED, kernel `shift18`, `sufficient2538` |

**Decision: yes, INPUT closes it, at the conditional level at which the whole of PLAN section 5 is held.** Precisely: on the premises (W), (P) and the literal lifts, the normalized shift of the shear entry equals `2(F_2 - V_2)/V_0`, so `eta` equals the ordinary continuum coefficient. Status of the closing argument: its algebra is PROVED; its two non-routine ingredients (the open two-leg lemma and `r_S(4) = 0`) are CHECKED by my independent exact computation; its graph value is CHECKED by my independent computation and kernel files; its analytic preliminaries (INPUT section 3) are ARGUED, with no gap found; the finite part of the three-point identity (17) rests on the standard derivation and was not computed. The item should no longer be carried as OPEN. It should be carried as HOLDS conditionally, with the two depth remarks just made.

INPUT's agreement with the predicted value is not what closes it, and I do not count it. What closes it is (18), which contains no number, together with two computed facts that the prediction does not contain (`r_S(4) = 0` in every gauge; the pole tensor lies in the curvature span exactly on shell).

## 7. Hypotheses, implications, use, counts

### 7.1 Imported and paid

Imported, and verified by nobody in this run (INPUT says so at INPUT:17 and INPUT:361):

1. The November statements: existence of the matched witness, its Ward action, the matching and shape clauses, the stress clause, the coupling normalization `g_r sqrt(2 b_0 log(1/r)) -> 1`.
2. (W) of the S+ note with (P), at the depth of its one check (B), including the claim at S+:405 on the order of the two removals; and the release lemmas behind the marks, which that check lists as certified by nobody.
3. The literal lifts and label premises of PLAN:371-386.
4. PLAN (5)-(12) and the equivalence of (13) with `a > 0`, as held by check 0.

Paid by INPUT and checked here:

5. The identification of the Ward-calibrated combination with the ordinary coefficient, (16)-(18).
6. The ordinary coefficient, (22).
7. Hence the value of (13) and `a = 10/33`.

Paid by INPUT, confirmed here only as ARGUED: the analytic preliminaries of INPUT section 3 beyond what item 2 already asserts.

Not paid by anyone: an onset time `tau`; uniformity over witnesses; anything at a named coupling or length.

### 7.2 Implications, with direction

| Statement | Direction | Basis |
|---|---|---|
| (13) and `a > 0` | both ways | PLAN (9); 0:357 |
| sign of `eta` and sign of `U_2^bare` | both ways (they are equal up to the positive `U_0`) | INPUT (18) |
| sign of `eta` and sign of the raw `U_2` | neither way: `U_2/U_0 = eta + 2 s_*` | INPUT (18); with my `s_*` the signs differ |
| `a > 0` implies `d(t) > d_*` for all small `t` | one way; an entry does not give the sign (a later order, or a late time, could pay it; 0:119) | PLAN (9), (10) |
| `a > 0` implies `d` increasing on `(0, tau)` | one way | PLAN (10), (11) |
| a gap implies an entry | one way; a gap does not imply `a > 0` (0:247) | PLAN section 1.3 |
| entry, M and H together, and a gap | both ways; so the package earns no progress as a reduction (0:68, PLAN:68) | check 0 |

INPUT claims no strict weakening (INPUT:361), and I find none to test: the result is a value, not a weaker sufficient input.

### 7.3 Is the outcome useful in the same phase with the same limits?

Yes, at its scope. The statement is about the one matched run, period sequence, refinement, character and Ward action of PLAN:29, with PLAN's order of limits; the time `t` moves only after all of them (0:34). Its consumer is the entry of PLAN:54-66: it makes M non-vacuous on that witness and supplies the lower end of the one finite window that M would have to cross if H is paid. It is of no use for H, for any late time, or at any named scale, and it moves no endpoint.

One sharpening that costs nothing: the bare entry (one `t` with `Y(2t) < Y(t)`) needs only PLAN (8)-(9) and the value of `a`, by the telescoping argument of 2538:86; the two growth statements need PLAN (10)-(11) in addition. If (10)-(11) were ever withdrawn, the entry would survive.

### 7.4 Round count, kill labels, repair, weakening

- **Round count.** Two: PLAN section 5 as round one, this run as round two (PLAN:258, "Count §5 and J as rounds one and two conservatively"; `FINISH.md:2647`; 0:257). INPUT:17 states it correctly. The pointer "FINISH.md:2644-2647" is to rows 2536 to 2539 and is right.
- **Kill labels.** INPUT claims none and reports no failure. I find none of K1 to K3: no counterexample to the target or to a premise of the method (K1), no wrong step (K2), no failed style (K3). PLAN:259: "An unpaid estimate alone is none of K1–K3"; INPUT leaves no unpaid estimate inside J.
- **The two-round end.** Text: `FINISH.md:70`, rule 13(c): "two rounds of a line without a proved lemma at a named coupling in the band end that line"; PLAN:258: "Two rounds of a line without a proved lemma at a named coupling in the band end ordinary attempts. No added alternative for a continuum or running-family lemma"; PLAN:259: "K4 is the two-round end, leaving the mathematical question live". Scope: ordinary attempts on J's text, on the matched witness, in this allocation. Application: two rounds; INPUT's result is a continuum statement at short physical time and is not a lemma at a named coupling in the band. So ordinary attempts on J are at an end (`jOrdinaryAttemptsEnd`; the rule is not vacuous, `ruleIsNotVacuous`). I confirm this application, as check 0 asked this check to do (0:305), with these limits: it rejects nothing in INPUT; it does not remove M's clause "including an actual entry" or rule 3's "including direct entry" (0:277), which the checked entry now serves; and the line ends on a conditional result, not on a failure. Whether the lead writes this end down as K4 is a matter of wording in the ledger; nothing depends on it.
- **Repair.** Not earned from J. PLAN:259 requires a checked K2 or K3, or a K4 whose last failure qualifies; here the last round has no failure (`jEarnsNoRepair`; the rule can say yes, `repairCanBeEarned`). There is also nothing to repair: the target of the line was reached conditionally.
- **Strict weakening.** None claimed; none to test.

### 7.5 Decision-bearing uses, pinned

| # | Exact text and place | Scope | Application | Kernel | Ruling |
|---|---|---|---|---|---|
| 1 | "This is ordinary J attempt two, the last" (INPUT:17) | line J, this allocation | no third ordinary J round | `jOrdinaryAttemptsEnd`, `ruleIsNotVacuous` | Correct. Limits as in 7.4. |
| 2 | "A standalone use of that logarithm in (9) would be unjustified" (INPUT:38); "one is not entitled to set s_* ... to zero" (INPUT:176-177) | the raw prescription (W), order two | adverse to one method: reading the sign from the two-point logarithm without the calibration | `shift18` (the raw and the calibrated coefficients differ by `2 s`) | Allowed as a caution, and INPUT does not need it for its result. As a rejection of that method it would need a non-zero `s_*`; the only evaluation is mine (section 2) and is unchecked. An unconfirmed obstruction rejects nothing; nothing here has to be rejected. |
| 3 | "It supplies no rule for late visits to any strip" and "No conclusion on a gap or on a band endpoint" (INPUT:361) | the result of this run | limits the use | none (analytic) | Correct. |
| 4 | "No unpaid replacement for J is being proposed"; "no claim ... of any strict weakening" (INPUT:361) | rule 13(d), PLAN rule 2 | no reduction is recorded as progress | none | Correct. |
| 5 | "predict 10/33 and give the sufficient shift test" (INPUT:28), a test that originated with a checker (row 2538) | comparison only | INPUT proves the relation itself and does not use the test as a step | `sufficient2538` | No use before check. The algebra of the test is confirmed here; its hypothesis of finite local mark changes is replaced in INPUT by (16), where the scalar change has a pole. |
| 6 | "I use no independent new claim from check 0" (INPUT:17) | check 0's C1 to C3 | none are used | none | Confirmed by reading; INPUT's staged copy did not contain them. |
| 7 | PLAN:256, "If only J lands, keep the H and M slots"; "If H gives K and J gives entry, specialize M there" | dispatch after this check | see 8.4 | none | Applies as written. |

No use in INPUT rejects a route, and this check rejects none.

## 8. Claim register

HOLD: I derived or reproduced the statement at the stated scope, or followed the author's proof step by step with the result confirmed by an independent computation; the depth is given. Every HOLD about the matched phase is conditional on the imports of 7.1. OPEN: not established by INPUT and this check together. **No row is FAIL.**

### 8.1 Register

| # | INPUT lines | Claim | Verdict | Depth and basis | First unsupported line | Least correction |
|---|---|---|---|---|---|---|
| 1 | 11, 24 | falsifier: free control constant; `U (V/F)^2` invariant under `(z^2, w^2, z w^2)`; row shifts cancel | HOLD | PROVED again; kernel `calibration`, `rowShift` | none | none |
| 2 | 26 | guide numbers | HOLD as a guide | recomputed; no proof value | none | none |
| 3 | 17 | contract: round two, inputs (5)-(12) and (13) iff `a > 0`, premises (W), (P), lifts | HOLD as readings | citations checked against check 0, the ledger, S+ and its check | none | none |
| 4 | 19-23 | `U_0, V_0, F_0, eta, a` | HOLD | PLAN (7), (9), held by check 0 | none | none |
| 5 | 40 | `n + j/2` integrations; one relative factor `rho` | HOLD | PROVED again | none | none |
| 6 | 48 | unpacking of (W) into bare rules | HOLD as a reading of S+ | CHECKED by me against S+ | none | none; (W) itself is an import |
| 7 | 53 | order-two topologies; only two-leg one-loop parts; no simultaneous or nested subtraction; tadpole | HOLD | PROVED again | none | none |
| 8 | 55-71 | pole simple and independent of the upper length; strict decay on every long suffix; convergence on a small circle; same finite parts in either order | HOLD, at the depth ARGUED | counting, exponents and all borderline cases re-derived; sector regularity and joint majorants read, standard, not re-derived | 57-59 (bounded derivatives of the normalized matrices), used decisively at 71 | relabel as ARGUED, or write the joint majorant for the finite list of order-two sectors; the conclusion also follows from S+:405 plus remark N7 |
| 9 | 76-85 | rules on bare graphs; smeared test; angular weight | HOLD, at the depth ARGUED | angular weight re-derived; rules standard; outline | 79-81 | as row 8 |
| 10 | 90-119 | open two-leg lemma | HOLD | proof followed; statement CHECKED by independent exact computation, general covariant gauge | none | none |
| 11 | 121 | bulk pole, one line correction per mark | HOLD | re-derived; self-energy pole computed | none | none |
| 12 | 126-134 | open subtraction makes the four-axis sum and the `D`-trace agree in the limit; (16) | HOLD | PROVED again given row 10 | none | none |
| 13 | 138-150 | odd derivation; independence of the gauge parameter; Feynman gauge for the bare graph | HOLD | algebra checked; CHECKED by computation for the two-point tensor and for the pole multipliers | none | none |
| 14 | 152-164 | (17), with the radial probe | HOLD | standard derivation, algebra and probe checked; consequences tested (`r_S(4) = 0`; exact transversality); three-point finite part not computed | none found | none |
| 15 | 166 | transversality; trace identity | HOLD | CHECKED by computation | none | none |
| 16 | 171-183 | **(18)** | **HOLD** | PROVED given rows 12 and 14; kernel `ward`, `shift18`, `shift18_div` | none | none |
| 17 | 185-190 | tensor reconstruction; the double trace is local at these orders | HOLD | PROVED again; double trace computed (`eps`, `11/3`) | none | none |
| 18 | 195-249 | vertices, the list (20) with weights and signs, `Pi` | HOLD | total reproduced by enumeration without typed factors; `Pi` CHECKED; individual factors of (20) not re-derived one by one | none | none |
| 19 | 254-282 | numerator, three faces, orbit table, coding | HOLD | kernel files replayed; table reproduced through my integrator; coding bound read, not re-derived | none | none |
| 20 | 287-311 | integrals and weights (21) | HOLD | reproduced | none | none |
| 21 | 313-333 | residue table; **(22)** | **HOLD** | CHECKED by independent exact computation; kernel `Wick2541`, `Pole2541` | none | none |
| 22 | 338 | **(J)**: `2U_2 + 3(V_2 - F_2) = -20 D_g C_A/pi^6`, `a = 10/33`, every simple group with a stipulated witness | **HOLD, conditional** | rows 16, 21; kernel arithmetic | none | none |
| 23 | 340-345 | `Y/Y_0 = 1 - 10/(33 L) + o(1/L)` | HOLD, conditional | PLAN (8), (9); matching clauses as hypotheses | none | none |
| 24 | 346-359 | the three limits; the boxed inequalities for all `0 < t < tau`; growth on `[t, 2t]` | HOLD, conditional | PLAN (10), (11) held by check 0; limit-to-inequality step PROVED again | none | none |
| 25 | 361 | scope: entry and short-time growth only; no late-time rule; no weakening; downstream H then M | HOLD | read against PLAN:54-68 | none | none |
| 26 | 366-433 | verification record | HOLD | replayed, hashes equal, output identical | none | none |
| 27 | 28, 333 | agreement with the published shear value | HOLD as a reading; no evidential weight | not fetched by me | none | none |
| 28 | 435 | result line: "PROVED in writing conditional on ..." | HOLD, with one label lowered | rows 8, 9 are ARGUED, not PROVED | 57-59 | say "PROVED in writing, the analytic preliminaries of section 3 ARGUED" |
| 29 | not claimed | an onset time `tau`, a rate for the `o(1/L)`, uniformity over witnesses | OPEN | INPUT:359 says so | n/a | none |
| 30 | not claimed | H and M on the matched law; a gap | OPEN | INPUT:361 | n/a | none |

### 8.2 First unsupported inference, and the least repair

On a strict reading the first inference that the page does not fully carry is INPUT:57-59: that after extraction of the leading monomials the normalized matrices have bounded derivatives of every fixed order in the sector ratios, from which INPUT:63 and INPUT:71 draw Taylor remainders and uniform integrable majorants where short and long lengths occur together. The statement is a standard fact about parametric integrals in ordered sectors and I believe it; it is asserted with a sketch. Least repair, any one of: (a) lower the label of INPUT section 3 to ARGUED and keep everything else; (b) write the joint estimate for the finite list of order-two sectors (two topologies, at most six lines); (c) rest the removal of the upper length on the import S+:405 together with the three-line remark N7 of section 9, and keep INPUT:76-80 as the standard rules. None of these changes a number or a sign.

I found no unsupported inference after section 3: sections 4 to 8 of INPUT hold as written, given section 3.

### 8.3 First unproved physical step

Inside J: none remains at this order, on the imports. Downstream, in PLAN's order: **H on the matched law** (PLAN:55-60, `sum_k h_k < infinity`), then M (PLAN:61-66). Upstream: the imports of 7.1, first among them the existence and the matching clauses of the November witness. No onset time exists for the entry.

### 8.4 Exact permitted use, and dispatch consequence

Permitted use, verbatim scope: *on the one matched run, period sequence, returned refinement, character and Ward action of PLAN:29, with PLAN's order of limits, and conditional on the November statements, on (W), (P) and the literal lifts, and on PLAN (5)-(12): `2U_2 + 3(V_2 - F_2) = -20 D_g C_A/pi^6`, `a = 10/33`, and there is a `tau > 0`, not effective, such that for every `0 < t < tau`: `Y(2t) < Y(t)`, i.e. `d(t) > 10 log 2`, and `d` is strictly increasing.*

It may be used as the entry that PLAN:54-66 consumes: to make M non-vacuous on that witness, and as the lower end of the single finite window of M's finite version once a checked `K` exists. It may be quoted as the checked value of (13).

It may not be used: at any named time, length or coupling; for any late visit; as evidence for H, for M or for a gap; on another witness, phase or order of limits; as a statement about the raw `U_2` alone; as a change of the yardstick. Agreement of `10/33` with the published value may not be cited as independent support. My own numbers of section 9 may not be used before their own check.

Dispatch consequence:

1. Line J: ordinary attempts are complete. The return is HOLD, conditional; under PLAN rule 2 it pays J's minimum conditionally ("A real entry for the matched stress would pay J's minimum"; "An analytic calculation conditional on a matching axiom stays conditional"). No third J round, no repair.
2. H (row 2540) is unaffected; it does not use INPUT.
3. M: this result has now had its one check, so under PLAN:151 ("No unchecked result goes into the next prompt") it may be given to the M author at the scope above. The finite version of M needs, in addition, a checked `K` from H; without it M runs on "its unconditional window brief" (PLAN:151; PLAN:256: "If only J lands, keep the H and M slots").
4. I see no trigger of PLAN rule 7: the result is the planned outcome of J and does not change which proof to buy. That judgment is the lead's.
5. The ledger item of row 2538 ("OPEN: that the plan's own coefficients match it") can be recorded as HOLDS conditionally, by INPUT (18) as checked here (6.3).
6. Section 9 lists my new arguments. Under PLAN rule 4 they need their own check (by the other provider at top effort) before any use; none is needed for the verdict above.

## 9. My own new arguments and numbers, separated for later checking

None of these is used in the verdict on INPUT, except where stated as a test that INPUT passed. Each is CHECKED only by me unless marked otherwise.

- **N1. The value of `s_*`.** `s_* = (7/3) x^2 C_A/(16 pi^2) = 7 C_A x^2/(48 pi^2)`, from `r_S(D) = -(v_S(D) + leg)` and `v_S(D) + leg = (7/6)(D - 4)`, gauge independent (section 2; exact rational Python, `open2.py`, `run_open2.log`). The kernel theorem `Pole2541.split` certifies only the arithmetic that starts from `7/48`.
- **N2. The separate raw entries.** `U_2 = +11 D_g C_A/pi^6` and `V_2 - F_2 = -14 D_g C_A/pi^6`, hence `2U_2 + 3(V_2 - F_2) = 22 - 42 = -20` in those units. The raw two-point coefficient alone has the sign opposite to `eta`.
- **N3. The open pole tensor.** On shell, in units `a/eps` relative to the tree vertex: `c1 = -2 - X/2`, `c2 = 7/6`, `c3 = -1/12`, `c4 = -2`, `X = 1 - xi`; off shell the pole is not in the curvature span. Gluon self-energy pole `(5/3 + X/2)(p^2 delta - p p^t)`.
- **N4. A reading of `s_*`.** On a projection that is traceless on every index pair the structures `S1` and `S4` contribute equally, so that projection has pole coefficient `c1 + c4 + leg = -7/3`, gauge independent; with the vanishing of the stress coefficient `c1 + c4 + 2 c2 + leg = 0` this gives `c2 = 7/6` again. So `s_* = 2 c2` in units `a = x^2 C_A/(16 pi^2)`, and `c2` is minus one half of the pole coefficient of the fully traceless part of `F_ab . F_cd`. The three independent contractions are then `11/3` (scalar), `0` (stress), `-7/3` (fully traceless). GUESSED, from memory and not looked up: the published one-loop spectrum of two-gluon operators contains the values `-11/3` and `7/3` in the ratio `-7/11`, which would match. I did not fetch a source; this sentence is a pointer for the later checker, not a citation.
- **N5. A picture of (18).** In (W) the off-diagonal four-axis mark needs no counterterm at order two (`v_S(4) + leg = 0`, and a sum over fixed axes commutes with the pole projection). The raw `U_2` is therefore the bare two-point coefficient of the four-axis mark, and that mark differs from the continued stress by the extra-axis components, whose one-loop part is `(D - 4)` times a pole: `S^(4) = (1 + s_* x^2) T^D` at separated points to this order. ARGUED.
- **N6. Bare two-loop numbers in a general covariant gauge.** For the single contraction `<T_mn T_mn>`, in my normalisation (per loop `Gamma(1 + eps) Gamma(1 - eps)^2/Gamma(1 - 2 eps)` divided out): one loop `1/eps - 1/2 + eps/2`; two loops, no double pole, simple pole `-10/9`, finite part `73/27 - 12 zeta(3)`. For `<F^2 F^2>`: `4/eps + 4`; two loops `44/(3 eps^2) + 190/(3 eps)`. The finite parts depend on that normalisation; the pole statements used in this check do not.
- **N7. Removal of the upper length for the bare graph.** The counterterm coefficient is independent of the upper length (S+ check, its line 62) and bounded on a circle `|eps| = delta`; the order-zero circuit through separated marks converges uniformly there; the renormalized sum converges uniformly on the disc (S+:405, held at depth B); hence the bare order-two graph converges uniformly on the circle, and the Laurent coefficients of the limit are the limits of the Laurent coefficients. ARGUED. It does not prove the rules of INPUT:78-80 for the limit.
- **N8. The kernel encoding of section 5.2**, as a recomputation with its own trust boundary (items 1 to 4 there). It is a computation that originated with a checker.
- **N9. The reading of rule 13(c) in 7.4**: that the two-round end of J rejects nothing in INPUT and earns no repair.

## 10. Process record

- **Files.** Everything I created is `check.md` and the contents of `check-2541/`. I modified nothing else. INPUT's two Lean files were copied into `check-2541/input-replay/` and run there; the copies are byte-identical to the staged originals (compared again at the end), and nothing was written into the staged folders. I removed one scratch file of my own (`t0.lean`, a Lean smoke test). Superseded scratch still present: `gen_lit.py`, `lit_data.lean.inc`, `lean/wick_test.lean`, the `*_try*.log` and `wick_attempt1.log` files.
- **Not done, by instruction.** No ssh. No subagent. No edit to any repository, no commit, no push, no post. Nothing was fetched from the network (my folder holds no downloaded file): the published papers were not read by me, and every statement about them above is marked as a reading by INPUT, by check 0 or by row 2538, or as my recollection.
- **Privacy.** This file and my scratch folder were searched at the end for home-folder paths, volume paths and the machine name: none found.
- **Lean.** `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 <file>`, one job at a time, memory gate checked before each recorded run (66 to 67 percent free). No `native_decide`, no `sorry`, no axiom declaration in any file of mine. Final runs: `Wick2541.lean` (73 theorems, 154 s, 2.28 GB), `Pole2541.lean` (6 theorems), `Logic2541.lean` (10 theorems), and the replay of INPUT's two files (16 theorems). All exit status 0.
- **Python.** Pure Python with exact `fractions`, no numerical library, `nice -n 10`, `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`. Peak resident memory of the largest run 28 MB (`run_general.log`), run times of seconds.
- **Failures and corrections of mine, all reported above.** (1) A wrong constant in the nested-integral signature, found by the kite test. (2) A routing that accepted a rank-deficient solution; the first run failed the preset tests (double pole `-1/2`, simple pole `-5/9`, not transverse; its log is kept as `check-2541/run_feynman_full.log`); fixed by requiring full rank. (3) The elaborator's heartbeat limit on the last theorem of the first full kernel run; fixed with `set_option maxHeartbeats 0` and a full rerun. (4) A first chunking that peaked at 3.6 GB; reduced. (5) One wrong line pointer in section 3 of this file, corrected in place. (6) A mislabel in a printout, not fixed: in `check-2541/run_feynman_diag.log` the line `T1V3` shows one of the two placements of the cubic mark, i.e. half of that class, while the totals count both (for the full contraction: `7/4 + 7/6 + 1/12 - 2(3/2) + 0 = 0` and `229/36 + 91/36 + 1/3 - 2(71/12) + 3/2 = -10/9`).
- **Not verified by this check.** The November construction and every statement of it. (W), (P) and the label premises beyond reading them. PLAN (5)-(12) beyond what check 0 records. The estimates of INPUT section 3 in full. Any three-point function. The published papers. Whether H or M holds.
- **Continuity.** My working context was condensed three times during this run. The third time fell in the final proofread, after every section had been written; after it I re-read this file from 5.1 to the end, made four wording changes that alter no finding (the pin PLAN:273 in section 2; a bracketed later note in section 3, link 2; the date in the header; one sentence on `grind` in 5.4) and this paragraph, and ran the script comparison again (three hashes equal to the files on disk, all 89 axiom lines present, the staged files of INPUT untouched, no home path, volume path or machine name in this file or in the scratch folder). On the earlier two: sections 1 to 3 and 5.1 to 5.3 were written before the second condensation and were not re-derived after it. After it I re-read this file and INPUT in full, PLAN:52-68, 135-151, 248-264, 286-332 and 446-456, my brief, and the logs `run_open2.log`, `run_general.log`, `run_feynman_diag.log` and `run_feynman_full.log`, which show the numbers quoted in sections 1 and 2; I compared by script the axiom lines quoted in 5.3 and 5.4 with the log files (all present) and the three file hashes with the files on disk (equal); and only then wrote sections 4 and 6 to 10. Statements in those sections about what my earlier computations showed rest on sections 1, 2 and 5 of this file and on those logs.

RESULT: Check 1c by Claude Fable 5.2, not the author. No claim of INPUT fails. HOLD, conditional on the November statements, on (W), (P) and the literal lifts as premises and on PLAN (5)-(12) as held by check 0: the shift cancellation (18), the ordinary graph value (22), 2U_2 + 3(V_2 - F_2) = -20 D_g C_A/pi^6, a = 10/33, and Y(2t) < Y(t) with d strictly increasing for all sufficiently short physical times on the one matched witness. PROVED here: the algebra of (18) and of the calibration (also in the Lean 4.36.0 kernel), the order-two counting, the step from PLAN (10) to the inequalities. CHECKED by me through an independent exact computation (own Wick enumeration, general covariant gauge, own integrals; own kernel encoding, 89 theorems, plus the replay of INPUT's 16): the pole pair (0, -20/9), the open two-leg lemma on shell and its failure off shell, r_S(4) = 0 in every gauge, gauge independence and transversality of the bare two-loop tensor. ARGUED only: the analytic preliminaries of INPUT section 3 (label lowered from PROVED; no gap found); not computed: the finite part of the three-point identity (17). INPUT closes the item that row 2538 left OPEN, at this conditional level. FAILED: nothing in INPUT; my own first run failed its preset tests because of a routing bug and was repaired. Line J has used its two rounds and earns no repair; the entry may be given to M at its stated scope; H is unaffected. First unproved step: H on the matched law (PLAN:55-60), then M; upstream the imports remain unverified, and the entry has no effective onset time. My new numbers (s_* = 7 C_A/(48 pi^2) in units of x^2, raw U_2 = +11 and V_2 - F_2 = -14 in units D_g C_A/pi^6) need their own check before any use. No endpoint moved; the mass gap is not proved.
