# Referee report B: Sections 2, 4, 5, 6, 7 and what Sections 0 and 1 say about them

File refereed: work/referee/attack-as-refereed.md (38475 bytes, 486 lines). Started 2026-12-23.
Referee: Claude (Opus 5.6), hostile reading. Section 3 is not covered (referee A has it).

Verdict words: HOLDS / HOLDS AFTER CORRECTION / FAILS. How I know: re-derived, computed, read only.
Scripts of mine: refB_lemmaP.py, refB_window_m.py, refB_weyl.py, refB_step.py, refB_freeze.c, refB_integrate.py; raw simulation output refB_runs.txt (all in work/referee/).

## Overview

Numbers with an R are sections of this report. All other section numbers are those of the refereed text.

| Item of the text | Verdict | How I know | Details |
|---|---|---|---|
| 2.2 Lemma P, statement and proof, constants 1/91 and 1/65 | HOLDS | re-derived, computed | R1.1 |
| 2.2 use of the three tools on one shape | HOLDS, with three side conditions to add | re-derived | R1.2 |
| 2.2 table: slab-purity, return-direction | HOLDS | computed | R1.3 |
| 2.2 table: window-energy | HOLDS AFTER CORRECTION | re-derived, computed | R1.3 |
| 2.2 "no earlier version" | FAILS | read | R1.4 |
| 2.1 return-direction, slab-purity, commuting-twist-square | HOLDS | re-derived / read | Part 2 |
| 2.1 window-energy | HOLDS AFTER CORRECTION | re-derived | Part 2 |
| 2.1 saturation-entropy, "the drift is zero" | FAILS | re-derived | Part 2 |
| 4.1 Proposition W | HOLDS | re-derived, computed | R3.1 |
| 4.2 table | HOLDS AFTER CORRECTION (0.605 is 0.604) | computed | R3.2 |
| 4.2 consequence | HOLDS AFTER CORRECTION | re-derived | R3.3 |
| 4 credit to row 705 | HOLDS, two omissions | read | R3.4 |
| 5.1 (CD_c) well posed | HOLDS AFTER CORRECTION | re-derived | R6.1 |
| 5.1 claims on U(1), Z_2, SU(N), 5D; 5.2 windows of c | HOLDS | re-derived, computed | R6.2 |
| 5.2 "Three things are missing" | FAILS for (iii); one input not listed | read | R6.3 |
| 5 and 0, credit, "dropped for a wrong reason" | FAILS | read | R6.4 |
| 5.3 code, pre-registered rule, outcome sentence | HOLDS | read line by line, own simulation | R6.5 |
| 5.3 table | HOLDS AFTER CORRECTION | own simulation | R6.5 |
| 6.1 | FAILS | re-derived, computed | Part 4 |
| 6.2, 6.3, 6.6 to 6.10 | HOLDS | re-derived or read only, see there | Part 4 |
| 6.4, 6.5 | HOLDS AFTER CORRECTION | re-derived, read | Part 4 |
| 7.1, 7.2, 7.3, 7.5 | HOLDS | re-derived | Part 5 |
| 7.4 | FAILS as written, easy repair | re-derived | Part 5 |

The most serious problems, in order, are in Part 11. Neither of the two results marked PROVED has a step that fails.
The first line of my sections, in the order of the text, that does not follow is in 2.1 (saturation-entropy): "For a free photon the drift is zero." The first one that matters for how the file is read is in Section 0, row 5: "was dropped for a wrong reason".

---

## Part 1. Section 2.2, Lemma P

**Verdict: the mathematics HOLDS (re-derived and computed). The surrounding text HOLDS AFTER CORRECTION (credit, and one table row).**

### R1.1 The proof, step by step (re-derived)

- *Slice, powers, normalisation.* (E4) reads (3/2) F(2u,(3u)^3) - F((3u)^4) <= 1/120. Take the axis of length 2u as time in the first term
  and one of the axes of length 3u as time in the second. Both terms then live on the same slice (3u)^3, with the same T:
  F(2u,(3u)^3) = log Tr T^{2u}, F((3u)^4) = log Tr T^{3u}. With t_0 the top eigenvalue, the vacuum parts are (3/2) * 2u log t_0 and
  3u log t_0. They cancel. This is the only place where a normalisation could have gone wrong, and it is right.
- log Tr (T/t_0)^{3u} >= 0 because the top eigenvalue contributes 1. So the left side of (E4) is at most (3/2) log(1+a). Right.
- P <= p_0 and P <= p_0^2 + (1-p_0)^2: right. The step "x < 1/2" uses P > 1/2, which the hypothesis gives.
- Numbers: 1 - e^{-1/91} = 0.0109290; x = 0.0054946; -(3/2) log(1-x) = 0.0082647 < 1/120 = 0.0083333. The sharp constant is 1/90.25,
  so 1/91 is the best integer (1/90 fails by this argument).
- With 1/85 instead of 1/120 the sharp value is 1/64.00, so 1/65 is right.
- Stress test (refB_lemmaP.py): 226291 random spectra that satisfy -log P <= 1/91; the largest left side found is 0.008166 < 1/120.
- I also re-derived the use of (E4) itself (free-b section 9: the passage from u to 2u, 4u, ... and from there to a gap on all cubes).
  Starting from 1/120 the iteration contracts; the record's looser constants are enough.
- Simple top eigenvalue: needed and true for the Wilson kernel (strictly positive continuous kernel on a compact space).

### R1.2 Can a tool stated "for four shapes" be used on this one shape?

**Yes.** Each of the three tools is a theorem about one symmetric kernel and one power. The four shapes enter only when the note adds the
four logarithms with weights 8, 4, 2, 1 to reach Phi <= 1/100. Nothing in the proofs couples the shapes. But three side conditions of
the notes have to be carried over, and Section 2.2 states none of them:

- return-direction works with the quarter transfer ("At periods divisible by four use the quarter transfer for A"). Here the period is
  2u, so **u must be even**.
- window-energy needs D even, m >= 11 and m + 1 < D/4 (CHECKED there). With D = 2u this is m + 1 < u/2, so u >= 25.
- slab-purity itself works for every u >= 2. The tail delta <= 1/131072 is stated for even D >= 512 and beta <= (1/2) log D
  (coverage/anthropic.md, "Reflected slabs"). Here D = 2u, so it needs 2u >= 512 and beta <= (1/2) log(2u). The slab has
  (4u-3)*27u^3 <= 128 u^4 eligible links, which is the note's bound 2*2^j*D^4 at j = 2, so its constants carry over.

### R1.3 The table of new constants

| Row | Text | My value | Verdict |
|---|---|---|---|
| slab-purity | eps + delta <= 1/13.6 (old 1/54.8) | sharp 1/13.51 (old 1/54.78) | HOLDS, computed |
| return-direction | 184 Q~ <= 1, 66980 LQ <= 1 | sharp 183.002 and 66979.3 | HOLDS, computed; needs u even |
| window-energy | constant m^2/4.4, wD >= 11.8, "in the limit of large m, without error terms" | see below | HOLDS AFTER CORRECTION, re-derived and computed |

*window-energy.* The limit formula V_0 <= 1/cosh^2(sqrt(2/g)) is right. Two repairs. (a) m^2/4.4 goes with wD >= 4 sqrt(2*4.4) = 11.87, so
"wD >= 11.8" is slightly false (11.8 belongs to m^2/4.35, which misses 1/91). (b) No limit is needed. The note's own scalar inequality,
V_0 A_m^2 + S <= C x d S + (C/2)(1 - V_0), with d chosen so that C x d = 1, gives V_0 <= (C/2)/(A_m^2 + C/2) for each m
(refB_window_m.py). With C = m^2/4.4 this gives -log B <= 1/91 only for m >= 19 (at m = 11 it gives 1/85.2). Corrected row, which is then
PROVED and not ARGUED:

> window-energy, every m >= 11 with m + 1 < u/2: constant m^2/4.6 (with d defined by (m^2/4.6)(1+d)d = 1 and the weights a_i built from
> that d), which needs wD >= 12.2, D = 2u.

### R1.4 Credit: an earlier one-shape purity criterion is on record

Section 2.2 ends: "(The search that found no earlier version was one text search of the tool folder and the record.)" **An earlier version
exists, in a file that Section 4.1 says the author read.** critic141.md, section 2, line 43, after the criterion u(M;(2M)^3) <= d:

> "At even M it suffices instead to have F(2M)/F(M)^2 >= tau at that same spatial side."

with tau = .962 (M >= 64), .957 (M >= 1024), and on line 80 the same proof: "Purity is at most p and at most p^2+(1-p)^2." There F is the
heat trace on the slice (2M)^3, so this is a purity test on ONE transfer operator with target -log P <= 0.0387 = 1/25.8. That target is
weaker (easier) than 1/91, on a slice of ratio 2 instead of 3/2. For the three tools it gives eps + delta <= 1/7.2, 53 Q~ <= 1 or
5540 LQ <= 1, and wD >= 9.3 (computed).

So what is new in Lemma P is: the shape ratio 3/2, and validity for all u >= 2 instead of even M >= 64. Its size gain over critic141's test
is the one between (E2) and (E4) in free-b's own table (4.0 against 3.5). Corrected text for the end of 2.2:

> The idea of a purity test on one box shape, and the two-line proof, are in critic141.md, section 2 (target 1/25.8 on (M;(2M)^3), even
> M >= 64). New here: the ratio 3/2 with target 1/91, for every u >= 2.

and in Section 0, row 2.2: "Tools that test the purity ... may aim at 1/91 on one box shape" should carry the same credit.

---

## Part 2. Section 2.1, the five tools

General sentence of 2.1: "All five are blind to the gauge group: a weakly coupled photon violates the inequality each of them needs, by a
fixed factor at every scale." **HOLDS AFTER CORRECTION** (re-derived). It is right for the four box tools (the amount depends on beta or on
nothing, never on D). It is wrong for saturation-entropy, see below.

| Tool | Verdict | How I know | Remarks |
|---|---|---|---|
| window-energy | HOLDS AFTER CORRECTION | re-derived | (a) The heat-bath constant 2/w^2 and sqrt(384) = 19.6 are right, and 19.6/3.78 = 5.2 is right. (b) "the test needs wD >= 19.6" is too strong. That number comes from the full Poincare constant; the note says "Only this v is tested." What the text shows is that the route through the full Poincare inequality needs 19.6; whether the one function v needs it is not shown. The conclusion of the tool, 1 - B <= 1/1537, is already true for one oscillator when wD >= log 3073 = 8.03. (c) On the shapes with a doubled spatial side the photon has wD = pi, not 2 pi. The conclusion "a larger box than the criteria on file need" holds with room: here 5.2 is the short side, in free-b's (E0) row the short side is 3.3 |
| return-direction | HOLDS | re-derived from the note | 1 - P <= 2 Q~ and (1-P)^2 <= 8 L Q turn both conditions into 1 - P <= 1/1501 per shape, and 15/1500 = 1/100. "at least as strong as the brief's criterion at the same box" is right |
| slab-purity | HOLDS | read against the note | "relative accuracy 1/55, on four shapes" is the note's number (coverage/anthropic.md line 437: 3001 v^2 < 1, i.e. v < 1/54.78) |
| commuting-twist-square | HOLDS | read against the note | The note itself says that a slow invariant state is not seen |
| saturation-entropy | **FAILS in one sentence**, rest HOLDS | re-derived | see below |

*saturation-entropy.* Failing line: "For a free photon the drift is zero." The note's drift is the weighted mean of
v_i (E_i(2D) - 2E_i(D)), with E the expected action without its coupling, E = - d log R / d beta. For compact U(1) at weak coupling, log R = - ((3V-3)/2) log beta
+ const + O(1/beta): of 4V angles, V-1 are gauge and 4 are flat holonomies. So

  E_i(2D) - 2E_i(D) = [(6V-3) - 2(3V-3)]/(2 beta) = 3/(2 beta) > 0,

and the drift is 3 v/(2 beta), positive, at every D. (This is the same count as in row 1028, D(n;beta) = (3/2) log beta + O(1) for U(1).)
Corrected text:

> For a weakly coupled photon the drift is positive but only 3v/(2 beta), the same at every D. So positivity of the drift separates
> nothing; what is needed is a lower bound that does not go to zero with 1/beta, at the scale where the defect is of order one.

The note itself asks for "a uniform drift", which is the right form. The correction matters because a reader of the present text would think that
"drift > 0" already distinguishes SU(2) from U(1).

*Fairness.* I found no unfair description. The remark "It is the only one of the five that is a statement about the flow" is right.

---

## Part 3. Section 4, Proposition W and what follows from it

### R3.1 The proposition

**Verdict: HOLDS (re-derived, and computed with my own code, refB_weyl.py, which shares nothing with weyl_datum.py).**

- *Formula.* I started from the other side: H = sum over two species and k in Z^3 of w_k n_k with w_k = 2 pi |((k_i+1/2)/L_i)|, trace with
  antiperiodic time. Then log Tr e^{-TH} = 2 sum_k log(1+e^{-T w_k}), and the heat-kernel image sum gives back the formula of the text with
  the same prefactor V/pi^2.
- *Poisson step.* sum_n (-1)^n e^{-n^2 L^2/s} = (sqrt(pi s)/L) sum_j e^{-pi^2 (j+1/2)^2 s/L^2}: right. The three factors give pi^{3/2} s^{3/2}/(L_1L_2L_3), which cancels V up
  to T: right. The time integral int s^{-3/2} e^{-a^2/s - b^2 s} ds = (sqrt pi/a) e^{-2ab} with a = nT, b = w_k/2: right.
  The interchange of sum and integral is absolutely convergent for n_4 != 0.
- *Trace form.* The splitting n_4 = 0 / n_4 != 0 gives F* = -T E_0 + (that sum), with E_0 finite and independent of T. Vacuum simple because
  no w_k is 0 (all momenta are half-integer). Smallest w_k on a cube: 2 pi sqrt(3)/(2D) = pi sqrt(3)/D. Right.
- *Closed form.* theta_4^4 = 1 + sum (-1)^n r_4(n) q^n; the Dirichlet series of (-1)^{n+1} r_4(n) is 8(1-2^{1-z})(1-2^{2-z}) zeta(z) zeta(z-1).
  Checked by hand on the Euler factor at 2, and numerically at z = 4, 5, 6. At z = 2 the factor (1-2^{2-z}) zeta(z-1) tends to log 2, and
  8 * 1 * (1/2) * log 2 * pi^2/6 = (2 pi^2/3) log 2. So F* = (2/3) log 2 = 0.4620981204. My numerical value: 0.462098120373 for three
  different split points.
- *"Torus datum".* All conditions of the definition in 4.1 hold: symmetric in the four sides, trace of the T-th power of a positive operator
  for each choice of the time axis, integer multiplicities, simple top. Checked numerically: scale invariance and the symmetry under exchange
  of T with a side, to 1e-12.

One fact used by the criteria is missing from the list in 4.1: the log of the top eigenvalue grows at most linearly in each side
(critic141.md section 2: "The bounded action gives at most linear growth, hence the limiting slope"; row 705 uses it too). F* has it, so
nothing breaks. It should be added to the list.

### R3.2 The table

| Entry | Text | Mine | |
|---|---|---|---|
| (E0) | 6.931 | 6.931472 | ok |
| (E1), (E3) | 2.657 | 2.656913 | ok |
| (E2) | 2.911 | 2.911008 | ok |
| (E4) | 0.639 | 0.638515 | ok |
| S(b;b^3) | 0.0732 | 0.073235 | ok |
| S at r = 1.2, 1.4, 1.6 | 0.197, 0.428, 0.838 | 0.196698, 0.428261, 0.838124 | ok |
| S at r = 1.5 | **0.605** | **0.604472** | should be 0.604 |
| crossing with the value 1 | "up to about 1.65" | r = 1.6556 | ok |

(computed)

### R3.3 The consequence

**Verdict: HOLDS AFTER CORRECTION (re-derived).** Does the datum really rule out every criterion of the kind described? For the numbers that
come from the Weyl datum, yes: F* is in the class, it has no gap (excitations pi sqrt(3)/D on the cube of side D), and its one-box
value is the same at every scale; so a theorem with threshold c >= that value would prove a false statement about F*. But the sentence in the
text mixes two data, and for (E1) to (E4) the smaller number is the other one:

> "No theorem ... can have c at or above the smaller number in its row."

1. "Two vacua (F = log 2)" is **not a torus datum as defined in 4.1**: its top eigenvalue 1 has multiplicity two, and 4.1 asks for a simple
   one. In row 705 the datum is the four-dimensional Ising model at large J, where the two top levels are split by an exponentially small amount
   and S < 1 + eps; the absence of a gap there is PROVED GIVEN "(P1) and (P2), both RECALLED" (lead note, line 10 of that file: long-range order, and that it closes the gap on cubes). So for (E1) to (E4) the ceiling has that weaker grade.
2. Because the Ising values only approach log 2 (or 1), the right word in those rows is "above", not "at or above".

Corrected text:

> For (E0) and for S(b;b^3): no theorem of this kind can have c at or above the Weyl value (PROVED). For (E1) to (E4) the two-vacua value is the smaller one. F = log 2 itself has a double top
> eigenvalue, so take instead F_eps(L) = log(1 + exp(-eps V)), eps > 0. It is a torus datum with a simple top, its gap on the cube of side L is eps L^3, and for eps -> 0 its one-box values tend to the two-vacua
> values from below while D times the gap tends to 0. So no theorem "one-box value at most c implies a gap of at least kappa/D", with a fixed kappa > 0, can have c at or above the two-vacua value (PROVED). For theorems
> that promise only some gap, the bound is row 705's (4D Ising model at large J), with "above" in place of "at or above", PROVED GIVEN two recalled facts.

The criteria (E0) to (E4) do promise a gap "of order 1/(size of the box)" (free-b, line above its table), so the elementary datum F_eps covers them and the PROVED mark can be kept for all rows after this change. (re-derived; the approach from
below checked numerically)

*The GUIDE sizes* ("(E4) from about 3.5 to about 2.2-2.6, D in (E0) from about 3.3 to about 2") **HOLD as GUIDE** (computed). My own dilute gas (glueballs
3.78 and 5.6, strings with E(b)^2 = b^2 - 2 pi/3, refB_step.py) gives 3.54 -> 2.37 for (E4) and 3.18 -> 1.81 for (E0). At the lower ends the gas is no longer dilute, so
these are rough. The last sentence ("cannot make the box weakly coupled") is fair for criteria that use only the listed facts; it says nothing about criteria that
use the centre, the twists or the group.

### R3.4 Credit to row 705

**HOLDS, with two omissions (read only).** "Row 705 introduced this idea and used two data: two degenerate vacua, and a compact Gaussian
field" is accurate, and so are the numbers 0.32, 0.58, 0.93, 1.15. Missing: (a) in row 705 those four numbers are GUIDE, not PROVED; the
text puts them beside proved ones without saying so. (b) free-b section 7 already has a scale-invariant free datum with an even smaller excited sum:
free twisted gluons on sheared period lattices, 0.04 to 0.06 at aspect 1, with the conclusion "so no threshold valid for the whole class can be met at weak coupling" (line 495).
It is on another family of periods, so it does not make Proposition W redundant, but it is the closest predecessor and an earlier draft
of the author (attack-v3) quoted it.

---

## Part 4. Section 6, item by item

| Item | Verdict | How I know |
|---|---|---|
| 6.1 better constants in one-box criteria | **FAILS** as written (two numbers) | re-derived, computed |
| 6.2 thin twisted torus, withdrawn in favour of free-b's Theorem W | HOLDS | read only |
| 6.3 estimate (H) | HOLDS (ARGUED is the right mark) | read only |
| 6.4 (MK-Phi)_b | HOLDS AFTER CORRECTION | re-derived, read against the source |
| 6.5 the 2D engine in 4D | HOLDS AFTER CORRECTION (wrong lemma named) | partly re-derived |
| 6.6 speed-limit route tight | HOLDS | re-derived |
| 6.7 trial maps | HOLDS as ARGUED | read only |
| 6.8 convexity of log S_D | HOLDS | re-derived |
| 6.9 gap on thin tori, Coulomb phase in 4D | HOLDS as ARGUED | re-derived |
| 6.10 analyticity in the size | HOLDS | re-derived |

**6.1.** Failing line: "cutting the doublings into infinitesimal steps gives a threshold of about 1/70 against 1/85 in Theorem 36, about 5% in the side (ARGUED)."
(a) Theorem 36 **is** the infinitesimal-step version: its proof takes u = 1+h, v = 1-eta with h, eta, h/eta -> 0 (transfer.md, from equation (309) on). (b) I derived the limit myself. With
g_x = log(1 + sum of the x-th powers of the excited weights) and e_x = -dg_x/dx, one step changes r F(T;(rT)^3) - F((rT)^4) by h r [3 g_1 + 4 e_r - e_1]. The worst case is one single excited
level, and the zero of the bracket is then exactly equation (307). At r = 3/2 this is **1/84.83**, not 1/70 (refB_step.py; 300000 spectra with several levels give nothing smaller than 1/84.73).
The value would be 1/63 if only three enlargements had to be paid instead of four, but four are needed. (c) No calculation for 1/70 is in the file or in its earlier drafts. (d) Even if 1/70 were true, it would
change the side in (E4) by 1.5%, not 5% (3.448 -> 3.396 in my gas). Corrected text:

> With the present method nothing is left: Theorem 36 already takes infinitesimal steps, and 1/84.8 is where that argument stops.

The general conclusion of 6.1 (little to gain) is right, and is stronger after the correction.

**6.2.** The credit is right: Theorem W of opus56-free-b.md is that statement.

**6.3.** The three reasons are on file as stated: next-plan-2583-astra63.md lines 651 to 667 is a finite-state nearest-neighbour model in four dimensions,
symmetric under exchange of the axes, in which (R) holds and (H) fails ("H fails there"). The trivial bound of order D^3 log beta is right.

**6.4.** The definition of R_b and the loss (b^2-1)/(3b^2) = 0.25 against kappa log 2 = 0.2575 are right (re-derived). But the item reports only half of what
the cited file says. "there is no contradiction" is true for the leading weak-coupling rate only. opus56-attempt.md, which the author read in full, counts the
losses against measured couplings in its section 5.2 and finds the opposite sign: "map too fast, 2.7 standard errors" (16 -> 8), "map too fast, 11 standard
errors" (8 -> 4), and "(2) with b = 2 is expected to fail for large D near beta = 2.4 to 2.7". Corrected text, to be added:

> At leading order there is no contradiction for b = 2. At beta = 2.4 to 2.7 there is numerical evidence against b = 2 (opus56-attempt.md, section 5.2,
> GUIDE); b = 3 survives.

The last part (a proof must use the Wilson form) is conditional on Proposition V, which is itself PROVED GIVEN a published statement (rows 712, 717). The text says
"conditional", which is right.

**6.5.** The estimate "a colour frame costs at least c V/beta in direct energy" is plausible and I could rebuild the idea (two links on different plaquettes,
independent given the rest, each with spread of order 1/beta). The attribution "probably Lemma MASS of the record" is **wrong**. Lemma MASS (gap-boundary-q.md, 6.2)
is an upper bound on the second variation along frame directions. The lower bound on the cost of a frame is **Lemma FR** (gap-pinned-cell-gauge-max.md, 7.3) together
with Lemma NAB (iii); the checked form is E sum_l |D_l n|^2 >= V/(23544 beta^2) (gap-short-step-check-opus.md, line 123). The author's c V/beta is stronger by a factor
beta and is not on file; it stays ARGUED. It would follow from the record's own line lambda_x >= e_2/tr M if tr M is given its typical size 1/beta in place of the bound tr M <= 6 used there (one needs a lower bound
on E sqrt(e_2) of order 1/beta, for example from Lemma NAB and a fourth-moment bound). Section 9 names both lemmas, so this is a slip and not a missing credit.

**6.6.** plan-2583-X-carbon-check.md section 7 says what the text says: alpha < 1/1310 and ceilings 0.867, 1.575, 2.173 at window ratios 1.25, 1.5, 1.75, all below
1/kappa = 2.6917. The reason for the failure of the attempted refutation is right: with the two-loop term, d beta/d log(1/a) approaches its limit from below.

**6.8.** With S_D = exp(-c D e^{-beta/kappa}), log S_D is concave in beta. Right.

**6.9.** On T^2 x R^2 the photon holonomy is a compact boson. With fundamental charge 1 (W charge 2) and the minimal monopole, the two operators have dimensions e^2/pi and
pi/e^2, product 1; the self-dual point is 1 < 2, so one of them is always relevant. Right, as a heuristic.

**6.10.** In a strip of half-width pi/8 in log L the harmonic measure gives the small-box data the weight (l_0/L)^4 at size L, so the two-constants theorem needs a precision
of order exp(-c (L/l_0)^4). Right. The half-width pi/8 is the l^1 bound of cube-attack-2567-carbon.md, line 239, for four equal arguments.

## Part 5. Section 7, item by item

| Item | Verdict | How I know |
|---|---|---|
| 7.1 q = L^{-2n} gives c < (1+n/2)/kappa | HOLDS | re-derived from (A3) of row 1332. The citation "B-carbon.md, line 214" is right for the file in record/ym4d-exercise-1208/committee-snapshot/carbon/; a file of the same name in carbon2/ has something else on line 214. Give the path |
| 7.2 sign of the trace anomaly gives (BDD-Delta) | HOLDS | re-derived. This is Proposition MB with (MONO-Delta) of gap-phys-seed.md, line 357; it also needs the base bound (BASE-Phi) there. Section 9 credits it, Section 7 should too |
| 7.3 upper limit on the speed | HOLDS | re-derived |
| 7.4 unbounded datum | **FAILS** as written | re-derived |
| 7.5 slab area law | HOLDS (the argument is complete; the mark could be PROVED) | re-derived |

**7.4.** Failing line: "Delta = (n_1+n_2+n_3+n_4-3) log 2 (plaquette Ising model at zero temperature) satisfies the facts listed in 4.1." At zero temperature
e^F = 2^{n_1+n_2+n_3-3} * 2^{n_4}, so in time direction 4 the top eigenvalue is 2 and has multiplicity 2^{n_1+n_2+n_3-3}. The list in 4.1 asks for a **simple** top
eigenvalue. Corrected text:

> ... is the limit, as the temperature goes to zero, of data that satisfy the facts listed in 4.1 (at every positive temperature the kernel is strictly positive and the top
> eigenvalue is simple).

This is the same slip as in the table of 4.2 (two vacua).

**7.5.** The signs eps(x_1,x_2) drop out of every plaquette except those in the (1,2) plane, where eps(x_1,x_2) eps(x_1+1,x_2) appears. For each x_2 this is an Ising chain in x_1 with
coupling beta sum_y (1/2) tr U_12(x_1,x_2,y), of size at most beta l^2, and the chains for different x_2 are independent given the rest. The loop contains the product of
eps at the two ends for each of its rows, so each unit of area gives a factor tanh of size at most tanh(beta l^2). Bounded couplings make the end effects vanish, so it holds in every
infinite-volume state. Complete.

---

## Part 6. Section 5, the comparison with the 2D chiral model

### R6.1 Is (CD_c) well posed?

**HOLDS AFTER CORRECTION (re-derived).** Four things are missing, and two of them make the statement false as printed.

1. *"exponential decay" must mean the untruncated two-point function <(1/2) tr(g_0^{-1} g_x)> in infinite volume* (or: a unique Gibbs state). For a finite group the
   truncated correlations decay exponentially in the ordered phase too. Read that way, the left side of (CD_c) is true at large b, the 4D theory is deconfined there, and (CD_c) is false
   for every finite group.
2. *"(or SU(N))" is too wide.* If the centre of G acts trivially in the defining representation, the Wilson loop is screened by gluons and has a perimeter law already at strong
   coupling (standard, recalled), while the 2D model decays exponentially there. Example: G = SO(3) inside SU(3), small beta. So (CD_c) is false for such G. The condition "the centre of G acts without invariant vector in
   the defining representation" repairs it. Every non-trivial closed subgroup of SU(2) satisfies it.
3. *Wilson loop in the defining representation, infinite volume.* Should be said.
4. *Quantifiers.* For which G and which beta? The table uses "for all beta, one constant c for all G in the list". For G = SU(2) alone the left side is true at every b (posted theorem), so (CD_c) for
   SU(2) alone is logically the same as "4D SU(2) has an area law at every beta", for every c > 0: the constant c means nothing and the premise does no work. The statement has content only
   as a theorem uniform in G, or in the quantitative form of 5.2. The text never says this. It should, because it decides what a proof attempt would have to use.

Corrected statement:

> **(CD_c)** For every compact G in U(N) whose centre has no non-zero invariant vector in C^N, and every beta > 0: if the 2D model with b = c beta has
> |<(1/N) Re tr(g_0^{-1} g_x)>| <= C e^{-m|x|} in infinite volume, m > 0, then the infinite-volume 4D theory has an area law for the Wilson loop in the defining representation.

### R6.2 The claims on U(1), Z_2, SU(N) and five dimensions

| Claim | Verdict | How I know |
|---|---|---|
| U(1): 1.1199 / 1.0111 = 1.108 | HOLDS | both numbers are the accepted ones (recalled, 1.1199(1) and 1.0111331); ratio 1.1076 |
| Z_2: 1 by self-duality | HOLDS | re-derived; it needs that the self-dual point is the only transition, which is known in 2D and numerical in 4D |
| SU(N), N >= 5: no condition | HOLDS as a belief | the text says "believed" |
| five dimensions: expected false | HOLDS | 5D SU(2) has a Coulomb phase at large beta (numerics), the 2D model has none |
| "The Migdal-Kadanoff recursion treats the two models identically" | HOLDS, with a remark | re-derived: one 4D step by b is one 2D step by b^2. So the recursion pairs the side l in 4D with l^2 in 2D and would give sigma = const * m_2D, first power. At equal coupling that is false for SU(2) at large beta (e^{-pi beta} against e^{-5.38 beta}). So the recursion supports the pairing of the phase diagrams and does **not** support the quantitative form with m_2D^2 in 5.2 |
| "A quantitative form is sigma(beta) >= const m_2D(c beta)^2, in lattice units" | HOLDS AFTER CORRECTION | re-derived: false for beta -> 0, where sigma = log(4/beta) and m_2D^2 = log^2(4/(c beta)). Say "for beta >= beta_0", or put min(1, m_2D^2) |
| windows 1.285, 1.713, 1.999 | HOLDS | computed: 1.2852, 1.7136, 1.9992 (with 1/kappa = 2.69171 and rate pi) |
| "tolerance 7/3" | not explained | it comes from the decision inequality of next-plan-2583 with the factor 1 + alpha, alpha = 4/3, where it is a hope and not a result. Say so or drop it |

### R6.3 What is missing (5.2)

**The list "Three things are missing" is wrong in both directions.**

- **Item (iii) is not missing.** "(iii) A rate for the 2D mass close to the one-loop rate" is a theorem of the very paper that 5.1 cites for the gap. prior/gap-2don-proofs-read-opus.md, line 207 (the author lists
  this file as read in full): "Theorem 1.1: there are beta_0, 0 < c < C with c sqrt(beta) e^(-pi beta) <= m_lat(beta) <= C sqrt(beta) e^(-pi beta) for beta >= beta_0, where m_lat is the **full** transfer gap".
  prior/gap-o4-pinned-cell-read-opus.md, line 206, says the same, and line 218 of the first file reports the exact asymptotic constant in a later paper. The normalisation is the same (weight exp(beta s.s')).
  **FAILS** (read only).
- **An input is not listed.** The window comes from Theorem T of row 1332. That theorem has other open hypotheses beside the lower bound on the gap; the row ends: "OPEN: (UNIV-K) in rate form, the infrared carry". The comparison would
  replace the infrared carry. The ultraviolet carry (UNIV-K) with rate q^K, q = L^{-2}, stays open, and the "tolerance 3/2" is exactly a statement about that q. So the list should read:

> Missing: (i) the comparison itself, in the quantitative form; (ii) the step from an area law to a gap on tori, including the sectors without electric flux; (iii) the ultraviolet carry (UNIV-K) of row 1332 at rate L^{-2K}.
> Not missing: the rate of the 2D mass, which is Theorem 1.1 of the posted O(4) paper.

(i) and (ii) are described fairly. "neither has the record (gap-skeleton-max.md, line 408; rows 1053-1115)": line 408 is right ("no proof idea exists"); rows 1053 to 1115 are about the anisotropic bridge (2D O(4) sheets inside the 4D
lattice), not about this comparison (read only; I read seven rows of that range).

### R6.4 Credit and the words "dropped for a wrong reason"

**FAILS as credit, and misleading in Section 0 (read only).** The comparison is on record as **(DF2)**, gap-skeleton-max.md, lines 163 to 173 (item B8 of row 669), the same file whose line 408 the text cites. It has there: the statement
<W(C)>_{4,b} <= C exp(-c m_2(b)^2 Area(C)) with the O(4) model; the reason ("The Migdal-Kadanoff recursion of the d = 4 gauge theory is the recursion of the d = 2 sigma model"); the comparison of the exponents 5.38 and 6.28; and the tests: "U(1) test. Passed ...
Z_2 ... The comparison is true in every known case." The record set it aside for two other reasons: nothing lowers the dimension by two, and "the gap of the d = 2 O(4) model is open as well".

So Section 0's sentence "The comparison ... was dropped for a wrong reason. It passes U(1)" describes only the author's own first note. A reader of the record will take it as a correction of the record, which had the
U(1) test right (up to the constant). What is really new here, and is worth saying: (a) at equal coupling the comparison is false for U(1) in the window 1.0111 < beta < 1.1199, which the record overlooked, so a constant c >= 1.108 is needed; (b) the
second reason of the record is gone, since the O(4) gap is now a posted theorem with the sharp rate; (c) the test on four finite groups. Corrected text for Section 0:

> The comparison "4D gauge theory against the 2D chiral model" is on record as (DF2) (row 669, B8). It was set aside because nothing is known that lowers the dimension by two and because the 2D gap was then open. The
> second reason has gone. New here: U(1) forces a change of coupling c >= 1.108, and a pre-registered simulation finds no obstruction from four finite subgroups of SU(2). The key inequality still has no proof idea.

### R6.5 The simulation (5.3): code, logs, rule, outcome

**Verdict: the outcome sentence HOLDS, and my own runs make it stronger. The table HOLDS AFTER CORRECTION: its 4D entries for 2T, 2O and 2I are 2 to 3% too high, one published value is missing, and one promised validation was not run.**

*Code (read line by line, and rerun).* I looked for errors in sub.c that could fake a coincidence of the two transitions: group closure and orders (2, 4, 8, 24, 48, 120), quaternion product and conjugate,
the six staples of a link in 4D and their orientation, the plaquette energy, the normalisation of beta in the two models (both weight exp(beta (1/2) tr)), the draw from the heat bath, the random generator, the
half/half start, the specific heat. **I found no error.** A scratch copy of the program reproduces the logged values. My own program (refB_freeze.c: other generator, element lists written out by
hand, integer multiplication tables, Wolff clusters in 2D) agrees with it, for example 2I in 2D at b = 6.0, L = 64: 1-e = 0.0937(1) against 0.0941.

*Rule.* PREREG.md, sub.c and the binary carry the same time stamp (15:18:39) and the first log ended at 15:20:03. This fits "written down before any run" and cannot prove it. The kill rule (1.30 and 1.72) was applied as written, with the
definition of beta_c written there. One departure is not disclosed: PREREG.md says "Validation: Z2 must give 0.4407 in both", but Z_2 was never run in 2D (only Z_4 in 2D and Z_2 in 4D). I ran it: xi/L falls with L at 0.440 and rises at 0.445, so it passes. One gap in
coverage: the statement under test there is "for every closed subgroup G of SU(2)", and the dihedral family was left out without a word. The number of sweeps, the seeds and the errors are not recorded in the logs.

*A weakness of the method that the text sees only in part.* The 2D end point is taken as the peak of the specific heat. That is not the end of the disordered phase. The text says so for 2O and 2I ("may be shifted"). It does not say how far the method can be off in the case that matters most. **For U(1), the one group with a known ratio above 1, this method gives the wrong side:** in my run
with Z_32 (which stands for U(1)) the peak is at b = 0.97 at L = 64, while the disordered phase ends at 1.12. The pre-registered method would have returned 0.97/1.01 = 0.96 for U(1), and would have missed the 1.108 that the text calls the binding condition. So a pass of that
test said less than it seemed. I therefore repeated it with a quantity that has no such bias: the second-moment correlation length over L, at L = 32, 64, 128. It falls with L in the disordered phase and rises (or stays, for a massless phase) beyond it.

*4D.* The half/half start drifts further down with L than the table shows. For 2I: 5.93 (L=6), 5.84 (8), 5.755 (10), 5.68 (12); for 2O: 3.26 (6), 3.25 (8), 3.21 (10), 3.185 (12). I fixed the 4D points by equal free energies (integral of the action from beta = 0 on the
unfrozen branch and from beta = infinity, where the free energy is 6 beta - 3 log|G| per site, on the frozen one; refB_integrate.py). The largest boxes of the half/half method agree with it.

| Group | 2D end, text | 2D end, mine (xi/L) | 4D end, text (L=8) | 4D end, mine | ratio, text | ratio, mine |
|---|---|---|---|---|---|---|
| Q_8 | 1.24 | 1.245(5), first order | 1.22-1.26 | 1.238(3) | 0.98-1.03 | 1.01(1) |
| 2T | 2.22 | 2.22(1) | 2.18-2.20 | 2.155(5) | 0.99-1.03 | 1.03(1) |
| 2O | 3.30 | 3.25(1) | 3.24-3.28 | 3.186(5) | 0.99-1.04 | 1.02(1) |
| 2I | 5.9-6.2 | 5.77(3) | 5.80-5.85 | 5.66(1) | 0.99-1.07 | 1.02(1) |
| binary dihedral, order 12 | not run | 1.47(1) | not run | 1.49(1) | | 0.99(1) |
| binary dihedral, orders 16 to 128 (like N(U(1))) | not run | 1.485(10) | not run | 1.51(1) | | 0.98(1) |
| Z_5, Z_6, Z_8 | not run | about 1.05, 1.11, 1.12 (recalled, my xi/L agrees) | not run | 0.99(1), 1.005(5), 1.005(5) | | 1.06, 1.10, 1.11 (each +-0.01) |

(computed; the errors are my grid spacings and not statistical errors. Raw output: refB_runs.txt. The dihedral numbers are from the group of order 32; the coarse scan shows no difference between orders 16 and 128.)

So the sentence "the binding condition is the one from U(1), c >= 1.108" was **not supported by what the author ran** (the dihedral groups and N(U(1)) are subgroups of SU(2) and were left out), but it is **right**: with every type of closed subgroup covered, the
non-abelian ones lie between 0.98 and 1.03 and the largest ratios are the cyclic ones, which tend to the U(1) value.

*Published values.* "published 4D value ... Q_8: not found" is wrong. It is **1.15(15)**, arXiv:2201.09625, Table IV (also 2.15(15), 3.20(10), 5.70(20) for 2T, 2O, 2I), and it is in the record: gap-brainstorm-max.md, line 235, a file the text cites for another
line. The other three values, 2.24(8), 3.26(8), 5.82(8), are in arXiv:2005.14221 as stated (section II, quoted there from Alexandru et al., arXiv:1906.11213). My 4D points agree with the newer set within its errors. Against the older set they are 1, 1 and 2 standard errors low.

*Two sentences to change.* "A shift of 10% in either direction would not change the outcome" is true for the kill rule (1.30) but not for the sentence before it (1.07 plus 10% is above 1.108). "The peak moves down as L grows" should add: the peak is not the end of the
disordered phase, which my runs put at 3.25 and 5.77. "a pass proves nothing" and "It says nothing about SU(2) at weak coupling" are right and should stay.

---

## Part 7. What Sections 0 and 1 say about these parts

| Line | Verdict | How I know |
|---|---|---|
| 0: "The mass gap is not proved here, and neither end of the open range of couplings has moved" | HOLDS, and it is the honest headline | re-derived item by item |
| 0, row 2.2 (Lemma P, PROVED, "Constants only") | HOLDS AFTER CORRECTION: name critic141.md section 2 as the source of the one-shape purity test | read |
| 0, row 4 ("A free Weyl fermion limits every one-box criterion that uses only torus data", "a small addition to row 705") | HOLDS AFTER CORRECTION: add "for (E1) to (E4) row 705's two-phase model gives the lower limit; the Weyl fermion improves only (E0) and shapes with r < 1.65" | computed |
| 0, row 5 ("dropped for a wrong reason. It passes U(1) and a pre-registered simulation test") | FAILS as credit, see R6.4 for the corrected text | read |
| 0, row 5 ("The one group-blind route I know whose non-abelian input is a posted theorem. Its key inequality has no proof idea") | HOLDS | read |
| 1, A1 ((R) fails for SU(N >= 5) on the Wilson axis) | HOLDS, given the recalled numerics; next-plan-2583 section 5.11 itself shows that (R) fails at a first-order transition | read only |
| 1, A2, A3, A5 | HOLDS | read only |
| 1, A4 | HOLDS; here the words "My first verdict" are clear, unlike in Section 0 | read |
| 1, A7 ("small gains only") | HOLDS; with the present method there is no gain left at all (Part 4, 6.1) | re-derived |

## Part 8. Is anything misleading about how much was achieved?

The headline is not misleading, and the marks "Constants only", "a corrected verdict and not a step", "a pass proves nothing" are fair. Four things make the result look larger or newer than it is:

1. Section 0, row 5, reads like a correction of the record. The record had this comparison, with the same reason and the same U(1) and Z_2 tests.
2. "The search that found no earlier version" at the end of 2.2, when the earlier version is in a file the author cites two sections later.
3. "It passes ... a pre-registered simulation test on four finite subgroups". The method of that test cannot see the one violation of c = 1 that is known (it would give 0.96 for U(1) instead of 1.108), so the pass was weaker evidence than it sounds. (My runs, without that bias and with all types of subgroups, do confirm it.)
4. The table of 4.2 and the sentence below it put two vacua beside the Weyl fermion as if both were PROVED torus data.

Three things are undersold: the 2D mass rate is a theorem and not a missing input (R6.3); item 7.5 is a complete proof; the window-energy row can be proved for every m >= 11 (R1.3).

## Part 9. Citations checked

Right: free-b table and section 9; critic141.md section 2 as the source of (E2); row 2463 Theorem 36 (1/85); row 705; gap-skeleton-max.md line 408; plan-2583-X-carbon-check.md section 7; next-plan-2583 lines 651 to 667; opus56-attempt.md (definition of R_b); Proposition V (rows 712, 717); BR-2;
rows 677, 737, 1011, 1017 (its "equivalent" holds given (BDD-Delta)), 1032, 2535; gap-mini-seed2-fable.md L83; cube-attack-2567-carbon.md L239; gap-phys-seed.md (MONO-Delta); gap-brainstorm-max.md L655; gap-assume-opus.md item 72; gap-measured-assumptions-opus.md a10;
gap-crux-carbon3.md Theorems 2.1 and 2.2; gap-mini-free-fable.md 3.5; arXiv:2005.14221.

Wrong or incomplete: Lemma MASS in 6.5 (should be Lemma FR with NAB (iii)); B-carbon.md without its path in 7.1; gap-skeleton-max.md without lines 163 to 173 in 5; row 1332 without its open hypothesis (UNIV-K) in 5.2; opus56-attempt.md without its section 5.2 in 6.4; the published Q_8 value in 5.3;
rows 1053 to 1115 as a source for (CD_c) in 5.2 (they are about another bridge); row 1016 in Section 9, "ten families, all fail" (its cross-check says the route is "unresolved, not closed").

## Part 10. What I did not check

Section 3 (other referee), Section 8, most of Section 9. The proofs of cited theorems: Theorem T, the discretisation part of Theorem 36, the posted O(4) paper (I read the record's digests, not the paper). The GUIDE masses. In my simulation the errors are grid spacings; I did not
propagate statistical errors, and the 4D points for the dihedral groups rest on the half/half method (stable from L = 6 to 12), not on free energies. New files that appeared in work/subgroups after 15:44 (PREREG2.md, cons.c, u1.c and others) are not part of the frozen copy and I did not read them.

## Part 11. The most serious problems, in order of importance

1. **Section 5 misstates its own position.** (a) The comparison, its reason and its U(1) and Z_2 tests are on record as (DF2), gap-skeleton-max.md lines 163 to 173; "dropped for a wrong reason" is true only of the author's own first note. (b) Missing item (iii), the 2D mass rate, is not missing: it is
   Theorem 1.1 of the posted paper, quoted in a file the author read in full. (c) A really missing input, the ultraviolet carry (UNIV-K) of row 1332, is not listed. (d) (CD_c) as printed is false for G in SU(N) with trivially acting centre (SO(3) in SU(3)), and for G = SU(2) alone it is
   logically the same as the area law it should prove.
2. **Lemma P has a predecessor** with the same two-line proof (critic141.md, line 43 and line 80), contrary to the closing remark of 2.2.
3. **Item 6.1 is wrong:** infinitesimal steps give 1/84.8, which is Theorem 36, not 1/70; and 1/85 to 1/70 would be 1.5% in the side, not 5%.
4. **A degenerate top eigenvalue is overlooked twice** (two vacua in 4.2, the plaquette Ising datum in 7.4). As printed, the ceilings for (E1) to (E4) rest on a datum outside the class. The datum log(1 + exp(-eps V)) repairs this in three lines (R3.3).
5. **The simulation of 5.3 is sound but its estimator is biased,** one promised validation was not run, the 4D values for 2T, 2O, 2I are 2 to 3% high, and the sentence on the binding condition was not covered by the runs. My independent runs confirm the outcome: ratios 0.98 to 1.03 for all types of non-abelian closed subgroups.
6. **2.1, saturation-entropy:** "For a free photon the drift is zero" is false for compact U(1); it is 3v/(2 beta).
7. **6.4 leaves out** the cited file's own evidence against b = 2 at beta = 2.4 to 2.7.
8. Small: 0.605 should be 0.604; wD >= 11.8 should be 11.87 (or use m^2/4.6 and 12.2); return-direction needs u even; Lemma MASS should be Lemma FR.

**No step fails in the two results marked PROVED, Lemma P and Proposition W,** and none of the problems above touches the headline of Section 0.
