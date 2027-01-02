# Check of gap-irx-dobrushin-astra62.md (row 1912)

Checker: Claude Opus 5.5 (laptop subagent), 2026-11-29.
Target: library/gap-irx-dobrushin-astra62.md and ym4d-irx/ (author gpt-6.2-astra).
Status: DONE. One reading by one checker. Not committed.

## Plan

1. Read the target note in full, and the ym4d-irx/ code it cites.
2. Read the (IR-X) definition and the ledger caveat (gap-band-ledger-opus.md, rows 1751, 1834).
3. Read the agy failure (gap-crux-agy.md Section 3.3, gap-crux-agy-check-opus.md).
4. Read the Wilson strip and square rows 1843, 1854, 1885 and their checks, as needed.
5. Check items (1)-(5) in order. Write each finding here as it is made.
6. Recompute the decisive inequalities with exact rationals (scripts in irx-check-opus/).
7. Rerun ym4d-irx code with python3 -I from a scratch copy if feasible.
8. End with one VERDICT line.

## Findings

Sources read in full: the target note (379 lines), `ym4d-irx/StripBounds.lean`.
Read in the needed ranges: `gap-cont-ct4-fable.md` 3.1 and 3.3-3.5 (row 1751);
`gap-band-ledger-opus.md` caveat lines 33, 91, 148, 225; `gap-crux-agy-check-opus.md`
F4, F5, F9 (check 1909); `gap-strong-bigblock-astra62.md` 1-4 (row 1854);
`gap-band-carbon-check-opus.md` F7, F8, F10 and verdict (check 1894);
`carbon5/BandStrongEdges.lean` `upperStrict2L`, `bandStrongEdge_5041`, `data5041`;
`carbon5/RECEIPT-BandStrongEdges.md`.

Code rerun: `ym4d-irx/` holds one Lean file and no Python. There is no Lean on this
laptop (`lean`, `lake`, `elan` not found). So I could not run the author code. NOT RUN.
I wrote my own exact and float scripts under `irx-check-opus/` instead (item 4).

### Item 1. The class and its norm - HOLDS WITH CORRECTION (scope)

What (IR-X) needs (CITED, row 1751 section 3.3 (E) and 3.1 (X2)). An effective action
on the coarse torus is Phi = head + R. The head is a box of loop-class coefficients.
R = sum_X R_X has the norm ||R||_kappa = sup_link sum_{X ni link} e^{kappa|X|}
||R_X||_{C^2}. (E) asks: for Phi in D_IR on the torus n'^3 x u' with n' = 512 u',
X <= 512^3 u'^4 omega^{u'}. Here X(u) = log Z_0(u) - u lim_t t^{-1} log Z_0(t), and Z_0
is the average over the eight centre-twisted time gluings. The ledger (lines 33, 91)
records this as "not on file".

The note's class (section 1). A Wilson plaquette term at one beta >= 0 with fixed signs,
plus gauge-invariant R_X of any range, with norm (1): weight 2^{|X|} on
sup + |X| times the largest chord-Lipschitz constant. Additive constants count.

Findings.
- (1) bounds the two budgets as stated. PROVED (my rederivation): (1/2)osc_i <= delta_i,
  osc_u(Delta_j R_X) <= 2 delta_j R_X |Delta U_j|, and a link of X reaches another link
  of X in at most |X|-1 endpoint steps. Both orders of the sum in rho_s are bounded,
  because (1) uses max_j delta_j R_X. The girth refinements (only |X| >= 3, or >= 4,
  give non-constant terms) hold: a gauge-invariant function on a forest is constant
  (tree gauge). Exact factors: 1/24 and s^2/12 at girth 3; 1/64 and 3s^3/64 at girth 4
  (`irx-check-opus/exact_checks.py`).
- Inclusion of the chain's norm. PROVED here, missing from the note. Chord distance on
  the unit S^3 is at least 2/pi times geodesic distance. So the chord-Lipschitz constant
  is at most (pi/2) times the C^1 norm. Then the (1)-summand is at most
  2^k (1 + k pi/2) ||R_X||_{C^2} <= (2 + pi)^k ||R_X||_{C^2}. Hence
  ||R||_(1) <= ||R||_kappa for every kappa >= log(2 + pi), about 1.637. A row-1751 ball
  with that kappa lies in the note's ball of the same radius.
- Per-term gauge invariance: no loss. Averaging R_X over gauge rotations at the vertices
  of X keeps its support, does not raise sup or Lipschitz norms, and keeps the sum.
  The note should state this.
- Scope correction. The head in the note is the plaquette only. Every other loop class of
  a row-1751 head must sit in R. A single loop of length k with coefficient c costs about
  2^k (c + k c) per copy in (1). So the balls of radius 1/64 or 1/50 hold only tiny
  non-plaquette terms (the note's own adjoint example: |beta_A| <= 1/50000 at 11/25).
  Check 1909 F4 already warned that blocked actions at order-one coupling have polymer
  oscillation of order one (ARGUED there). So the class is the right type for (E), but
  whether any blocked action enters it is open. The note says so (ladder text, line 377).
- Period compatibility (section 5) is an extra hypothesis that row 1751's (E) does not
  list. It is needed: the note's (-1)^t example is correct (a period-dependent constant
  term of norm 2|c| breaks the t-limit while the law stays product Haar). See item 5.

Verdict item 1: HOLDS WITH CORRECTION. The norm and budgets are right. The note must
add the kappa >= log(2+pi) inclusion, say that non-plaquette head terms enter R, and
list period compatibility among the hypotheses that (E) gains.

### Item 2. The single-link Dobrushin ball - HOLDS

- K(omega) is check 1909 F4's kappa_vMF, an upper bound for the tilted slope a_11
  (they differ by (e^{2w}-1)^2/(8 sqrt3) >= 0). CITED (Lemma 3.3a, Theorem V, row 790).
- Influence C_uj = beta K n_uj + L_uj. PROVED (rederived). Field moves by at most
  beta n_uj t. Tilt change has oscillation at most 2 L_uj t. TV <= tanh(b/4) <= b/4.
  W1 <= 2 TV (chord diameter 2). Each link has six plaquettes with three other links.
  So the weighted column sums are at most 18 s beta K + rho_s.
- Direction. The recursion delta_j(Ph) <= (1-1/m) delta_j h + m^{-1} sum_u C_uj delta_u h
  needs the sum over updated sites u for a fixed input j, with w_u/w_j <= s^{d(j,u)}. The
  note uses exactly that sum (first entry of rho_s). Correct direction.
- (4) and the bounded Borel variant. PROVED (rederived): telescoping, interval variance
  bound osc^2/4, geometric series m/(1-q). The Borel profile osc(F)(6s beta+rho_s)/2 holds:
  the Wilson part has n(j,S) <= 6 and w_j >= 1/s when d(j,S) <= 1; the polymer part uses
  sum_u s^{d(u,j)} L_uj <= rho_s.
- Constants (3), exact: K(1/100) <= 0.255557 (my bound, sqrt3 >= 1.732),
  q <= 0.990835 < 997/1000. The note's coarser hand bound K < 257/1000 also holds.
  r <= 7/30 gives omega <= 7/720 and rho_s <= 0.019640 < 1/50 at girth 3.

Verdict item 2: HOLDS. PROVED given CITED Theorem V and Lemma 3.3a. Ball: beta <= 21/100,
radius 7/30 in (1), all periods >= 3, rate log(201/200).

### Item 3. Are all non-local couplings in the repaired strip? - HOLDS

This is where agy's Theorem 3.3 failed (check 1909 F4: child-to-sibling, child-to-root
and exterior-to-child polymer kicks priced at terminal cost only).

Route A, section 2 (whole-block perturbation). PROVED (rederived). P_B in (6) is the exact
effective conditional law of the whole block. The nested strip is used only for the
Wilson factor P_B^0, which is local, so row 1854's rule applies to it unchanged. (7):
the identity (nu - nu')[(f-c)w]/nu(w) with c in the range of f, |f-c| <= D,
Lip_{d_v}(H) <= p (v_i >= 1), osc_B H <= 2b min(omega,p), then a TV step for the change
of H at fixed nu' with osc <= 2t sum_{u in B} L_uj. Both steps test the entire interior.
No child, sibling or root coupling can be missed, because none is eliminated. (8)-(10):
the profile argument is right; the polymer payment to u in B is charged n_u times and
uses sum_u s^{d(u,j)} L_uj (correct direction).

Route B, section 4 (path repair). PROVED (rederived). States are (link, chain of blocks
and pins). A transition i -> u goes up to the first partition that separates i and u,
then down to the singleton u. Such a partition always exists in the top block. So every
ordered pair (i, u) of free links has a transition, with polymer price E_iu = L_ui, at
every depth: sibling, root row, ancestor rows, deeper rows. The terminal is the full
continuation price z(u) from the new state, not a terminal-only cost. The recursive
justification (mixture matrix I - (I-L)/m', concatenation of member visits, increasing
limit of finite path sums) is row 1854's argument with L enlarged. Pins per input: a
parent-spoke input pins at its section and its polymer entries use the same pin; a
polymer-only input may use any pin. The Haar lift is valid for the effective law because
gauge rotations at vertices of Q move only block links and every R_X is gauge invariant.

Uniform bound z <= 12 over ALL states (needed because polymer jumps land anywhere).
PROVED. Paths inside the current subtree cost at most the section 3 physical caps (U, Y).
The first exit goes to a parent spoke with weighted price x l_i A (spoke) or x P (rung).
Induction from the root (caps W, lam W, Z) down gives J* = 36/5 per comparison weight.
One state class is not named in the note: an outward rung of a leaf child. Its bound is
Y + x O J* = 6.578 < 12, ratio 3.87 <= 36/5. Harmless omission.

Restoring E: (Ez)_i = sum_u L_ui z_u <= 12 sum_u L_ui <= 12 rho_1 v_i. This is the sum
over outputs u for a fixed input i (correct direction). z/(1-12 rho_1) is then a
supersolution of v + (M+E)z. (15) follows. The exterior polymer entrance is priced at the
full z(u) <= 12, so agy's gap (b) is closed. Applying the profile and cover count of (8)
to (15) gives (13).

Extension (17). PROVED. Per-step distance weights replace s^h: a Wilson step moves the base
by at most 1, a polymer jump by d(i,u). The bound (tau-1) M z = (tau-1)(z-v) <=
(31/5)(tau-1) v uses z <= (36/5) v and the exact identity z = v + Mz for the least
solution. The supersolution algebra checks.

Verdict item 3: HOLDS. Both routes include every coupling a non-local polymer creates.
Route A needs no nesting for the polymer part. Route B prices each polymer jump with the
complete continuation, including all later returns and re-entries.

### Item 4. The decisive inequalities, exact - HOLDS

Author code. `ym4d-irx/StripBounds.lean` is the only code. No Lean on this laptop, so
NOT RUN. The note itself says it has no kernel receipt. Its comparisons match the note
where I read them. Some hand steps of (16) (s^11 < 1001/1000, K(1/2000) < 251/1000,
(219/500)(251/1000) < 11/100) are not in the Lean file. They are in my script.

Independent exact recheck, `irx-check-opus/exact_checks.py` (python3 -I, Fractions only,
own encoding, e^y <= 1/(1-y), sqrt3 >= 1732/1000): 57 checks, 0 failures. Log
`irx-check-opus/exact_checks.log`. It covers (3); every row of (11)-(12); the event prices
0.381128 < 191/500 and 66/125; the directional ratios 191/200 and exactly 83/85 at N = 8
(the planar ratio has zero slack: 1.66/1.7 = 83/85); b = 400, D = 5008/5,
n_+/min(n v) = 160/153; the section 4 state bounds; (16): q_strip <= 0.989221 < 99/100;
box after (17): q* <= 0.996806, tau <= 1.001129; (20): q* <= 0.998549, tau = 1;
radius rows: r = 1/50 at 219/500 gives q* <= 0.999483 (margin 5.2e-4); r = 1/64 at 11/25
gives q* <= 0.998573 (margin 1.4e-3), tau <= 1.000576; (18): tau limit 306/305,
beta limit 3366/7625 = 0.441443; the (21) algebra; the paired tail inequalities; the
Carbon error term 46135/2^31 = 80/2^34 + 11520*2050/2^40; the adjoint examples.

Load-bearing test of the strip model (GUIDE, floats). `irx-check-opus/strip_model.py` is
my own implementation of row 1854's nested rule on the open N x N square. It solves the
nested path sums exactly (no constant caps) child by child, with each launch pinned at
its own section, enumerates every exterior face by type, and sums the prices.
- Event counts: 320 normal and 306 planar events at N = 8, equal to the note's
  4N^2 + 8N and 4N(N-1) + 8N + 2(N-1) + 4.
- At x = 11/100, v = 17/10: alpha_normal 0.7503-0.7509 and alpha_planar 0.7612-0.7699
  (best to worst pin and axis choice). Largest normal-source price 0.3233 < 0.382,
  planar 0.3884 <= 0.528. Root caps (n 3.375 <= 4, e 4.085 <= 4.8, o 4.078 <= 4.6),
  child subtree caps (3.526, 3.473 per l, rung 4.162 <= 4.4) and all-state bounds
  (max z 9.005 <= 12, max z/v 5.817 <= 36/5) sit below the hand caps.
- Cross-validation against a third implementation: at x = 0.1195, v = 1.73 my model
  gives 0.9913 (best choice) to 0.9985 (worst); check 1894 F6 found 0.992114 for the
  same Q8x8 1L case with its own code. The value lies inside my range.
- The model at x = 0.12 gives alpha > 1. So 11/25 sits about 0.04 in beta below where the
  one-link rule on Q8x8 stops. No conflict: the 0.4838 N = 8 edge of check 1909 uses the
  sharper two-link rule.
So the float model tests the load-bearing step (the Wilson coefficient 83/85 and the caps)
and agrees with it with wide margin. Floats are a guide only; the proof is the exact
supersolution.

Dual and transpose direction. Checked in every place: column sums for a fixed input in
(2) and (4); the block sum over B not containing j in (5) and (8); z_i = v_i + sum_u
C_ui z_u ("own cost plus what i disturbs") in (11)-(12) and section 4; the E bound sums
L_ui over outputs for a fixed input. All correct. The transposed (row) sums would not be
the right quantity, but here both orders of rho_s are bounded anyway.

Verdict item 4: HOLDS. Exact, independent, compute-verified in the repo (my script). The
author's Lean input remains without a kernel run.

### Item 5. (IR-X) for time-period families and 5041/10000

(19). HOLDS as a conditional lemma, PROVED given its stated hypotheses. Rederived:
truncation at k = floor(a/16) costs 16 n^3 r 2^{-a/16} in all; the theta-derivative of
t^{-1} log Z_z(t) is the mean of one anchored slice; blocks more than k+3 layers from the
cut have the same kernel for the short torus and for the long-torus marginal; bad blocks
are at time distance >= floor(a/2) - 2k - 5 >= a/4 from the slice (a >= 48 suffices, a >=
44 would); each contributes at most its oscillation D M s^{-a/4}; the sector average is
safe because the bound holds for every pair of sectors; a s^{-a/4} <= (8/log s) s^{-a/8}.
The constant C and Omega follow.

Scope corrections for (19):
- The hypothesis is EXACT agreement of all short terms (|X| <= k < t/2) across periods and
  sectors, with their additive constants. Exact blocking on tori of different periods gives
  period-dependent effective actions. They agree on short terms only if the chain builds its
  polymer representation from local data. No row shows this. So "compatible time-period
  families satisfy IR-X" is true as stated, but no blocked family is yet known to be
  compatible.
- Size (GUIDE, `irx-check-opus/ct4_size.py`): on the square rows C is about 5.9e10 and
  1 - Omega = 6.25e-6. The bound C 512^3 a^4 Omega^a <= h/2 needs a of about 1.8e7 coarse
  time steps. Finite and explicit, but large.
- Centre twists: the move "translate, then move the cut back" requires every short term to
  be carried to its translate by the centre change of variables. This is in the hypothesis
  list, so it is not a gap, but it is a condition on the chain.

5041/10000. HOLDS as an import, PROVED given CITED.
- (21) algebra PROVED (rederived and exact-checked): with u = br <= Delta/64,
  (1+6u)/(1-2u) <= 1 + Delta/7, additive 6u <= 3 Delta/32, s^h <= (1-Delta/8)^{-1},
  q_s <= 1 - Delta/2. Needs v_i <= 3, n_+/n_- <= 2, alpha_0 <= 1 - Delta in form (5).
- The Wilson input Q < 1: kernel-checked theorem `bandStrongEdge_5041` (receipt, Lean
  4.36.0, no axioms, file SHA-256 prefix 0eab55857a943cfc, which I recomputed). Check 1894
  F8 and F10: the bulk tables hold by independent code; v = 1.99983 <= 3; the walk majorant
  needed replacing (F7), and the corrected one has event cap 10.79 < 20. The error term in
  Q is the cap-20 term 46135/2^31, which I recomputed from `upperStrict2L`. CITED.
- The note's own hand tail (pairs rescaled by t = 5041/5100, collapse of pair visits to the
  unpaired majorant at y = 51/400): the two inequalities hold exactly. The collapse map is
  plausible but I did not prove its injectivity in full. ARGUED. It is not needed, because
  check 1894 F7 already supplies a valid majorant.
- Scope: planar periods >= 2^40 + 2, others >= 6; radius (1-Q)/(64b) with b = 6N^2 + 2N,
  about 6e-31; rate log(1 + (1-Q)/(8(N+3))), about 3e-17. Vacuous in size, valid as a
  statement.

Verdict item 5: HOLDS WITH CORRECTION. (19) is PROVED only for exactly period-compatible
families; that hypothesis is open for any scale chain and must appear wherever the result
is quoted. 5041/10000 is PROVED given CITED (Carbon Lean receipt plus check 1894), with
radius about 6e-31.

## Other notes

- Section 5 uniqueness and infinite volume: read, no error found, not rederived in detail.
  Not load-bearing for the endpoints.
- Section 2 constants as a second route at 11/25: (21) with Delta = 2/85, b = 400, h = 11
  gives r = 1/1088000, s = 1 + 1/3740 (exact). This route does not use section 4.
- Labels in the note: PROVED where it says PROVED, with the corrections above. The
  conditional extensions (agy coefficients 0.4838 and 0.5065) are correctly ARGUED.

## Summary

| Item | Verdict | Label |
|---|---|---|
| 1 class and norm | HOLDS WITH CORRECTION | PROVED (norm facts); scope: plaquette head only, kappa >= log(2+pi) inclusion missing, RG entry open |
| 2 single-link ball | HOLDS | PROVED given CITED Theorem V, Lemma 3.3a |
| 3 all couplings in the strip | HOLDS | PROVED (both routes) |
| 4 decisive inequalities | HOLDS | PROVED, exact recheck in repo; author Lean NOT RUN |
| 5 (IR-X) and 5041 | HOLDS WITH CORRECTION | (19) PROVED given exact period compatibility (open for any chain); 5041 PROVED given CITED |

Files: `irx-check-opus/exact_checks.py` (+ `.log`), `irx-check-opus/strip_model.py`
(+ `strip_model_*.log`), `irx-check-opus/ct4_size.py` (+ `.log`).

VERDICT: HOLDS WITH CORRECTIONS - effective-action strong endpoints survive for 4D SU(2) at fixed lattice coupling and fixed plaquette signs: single link beta <= 21/100 with radius 7/30 in norm (1) (periods >= 3); the repaired anisotropic strip (all non-local couplings now included; exact recheck passes) beta <= 219/500 with radius 1/50 and beta <= 11/25 with radius 1/64 (two planar periods >= 10, others >= 6, rate log(20001/20000)), every beta < 3366/7625 with some positive radius; large square 5041/10000 with radius about 6e-31 (planar periods >= 2^40+2, CITED Carbon Lean plus check 1894); the (IR-X) bound (19) holds only for exactly period-compatible families, which no scale chain is yet shown to produce; the ball admits only a plaquette head plus tiny other loops, and entry of any blocked action is open.
