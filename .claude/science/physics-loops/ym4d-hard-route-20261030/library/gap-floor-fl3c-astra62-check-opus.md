# Check of gap-floor-fl3c-astra62.md (row 1803)

Checker: Claude Opus 5.5, row 1803 (gap-floor-fl3c-astra62-check-opus).
Object: library/gap-floor-fl3c-astra62.md, row 1799, gpt-6.2-astra max, author only.
Branch: claude/ym4d-hard-route, pulled at the start of this check.

## Plan

1. Read the FL3c note in full. Read FL3 and FL3b, their checks (1795, 1798),
   FLOOR.md and SU2.md.
2. Item 1: compare the QC3 map in the note with the account's QC3 (sa-index,
   then the primary text at revision 31a47c543775 if needed).
3. Item 2: check the weak-coupling growth theorem. Recompute the numbers with
   own exact code (scratch only).
4. Item 3: check the star-readout block, exactness, y' = y - 5/12, floor 1/2.
5. Item 4: recompute the circle and 5D values with own exact code.
6. Items 5 and 6: check the purity-budget conclusion and the RESULT/Ladder text.
7. Write verdicts and the RESULT line.

## Steps

### Step 1. Sources read

I read the FL3c note in full (174 lines, branch head 89257358d). I read
FLOOR.md and SU2.md in full, and the FL3b note's readout definitions (its (1)
and (7)) and the RESULT line of check 1798. I fetched the account file
YM4_sketch_500.tex at revision 31a47c543775 into a new empty directory under
/private/tmp/claude-501/ (outside the clone). I read lines 7049-7082,
7945-7990 and 8178-8199 of that file.

### Step 2. Item 1: the QC3 map

The account's QC3 (lines 7976-7987) is, for odd L >= 3, centred blocks
B(y) and a positive coarse bond c = (y, y + L e_mu):
Z_x = U(y,x) U([x,x']) U(x',y') U[c]^{-1} with x' = x + L e_mu, and
M(U)(c) = exp[L^-4 sum_{x in B(y)} log Z_x] U[c]. Here U(y,x) is the contour
mean (QC1, QC2) over the coordinate-ordered shortest paths. The outline (lines
7063-7066) gives the domain Dom(c) = {varpi_c < c L^-2} and two cruder
covariant rules off it: the arithmetic mean of intrinsic logarithms of the
Y_{x,Gamma,Gamma'} when none equals -1, and else M(U)(c) = U[c].

The note's description matches this. All L^4 sites of B(y) are starting sites
(L^-4 weight). The reference is the straight coarse transport U[c], which the
map restores. The note's phrase "closes ... against its reference transport"
hides that each closed word also contains the two contour means U(y,x) and
U(x',y'). The note's next sentences and QC15 (lines 8178-8189) make this
clear: the two contour terms are sigma_a(y) and -sigma_a(y'), a coarse
gradient. QC16 (lines 8191-8199) gives the pivot coefficient L^-3 I_3,
because exactly L of the L^4 segments contain the pivot bond. The note's
"L^{1-d}" is the d-dimensional equal-start analogue; the account states only
d = 4. The circle, 3D and 5D maps are the note's own analogues, not the
account's.

The proof does not use the off-chart rules beyond boundedness of s and gauge
covariance (equation (4)). When the patch loss A_patch is small, every
plaquette in the double blocks is near one, so varpi_c is small and the
analytic rule applies. Hence the off-chart rules are covered.

Verdict item 1: HOLDS. Labels: CITED with lines, matched to the primary text.
Small wording point: the closed word is U(y,x) U([x,x']) U(x',y') U[c]^{-1},
not "segment against reference" alone.

### Step 3. Item 2: the weak-coupling growth theorem

**Own exact enumeration (python3 -I, fractions; script rows.py in a scratch
directory outside the clone).** For (d, L) = (3,3), (4,3), (5,3), (4,5),
(3,5) the script builds the linear QC3 coarse-curl functional on fine links
from QC15 itself, with the contour terms sigma_a over all distinct
coordinate-ordered paths. It then checks:

- the tent row w (weights tent(i) tent(j) / L^d on L^(d-2) transverse slices)
  satisfies D^T w = (coarse curl functional). TRUE in all five cases. So the
  sigma terms cancel exactly, as the note says.
- ||w||^2 equals (1), kappa_d(L) = L^(4-d) (2 + L^-2)^2 / 9. TRUE.
  Example: d = 4, L = 3 gives 361/729.
- each six-face row v_j satisfies D^T v_j = 0 (Bianchi). TRUE.
- ||v_j||^2 = 6u, <w, v_j> = u, <v_i, v_j> = u. TRUE.
- w - (t+5)^-1 sum v_j represents the same functional and has norm
  5u/(d+3), equation (2). TRUE. Example: d = 4, L = 3 gives 1805/5103.

A second script (ratios.py) checks the three rational comparisons for every
odd L from 3 to 201: (7/5) kappa < 1/2 in 4D, (5L/4) kappa < 2/5 in 5D,
(3/(2L)) kappa < 2/3 in 3D. All TRUE. The general-L argument in the note
(bound (2 + L^-2)^2 by 361/81) is correct by hand.

**Margins.** In 4D the bound gives Y'/y_0 >= 1/(2 kappa). For L = 3 this is
5103/3610 = 1.4136 with the cube correction, and 729/722 = 1.0097 without it.
The claim r = 7/5 needs the cube correction. As L grows the bound tends to
63/40. These are lower bounds: the true leading value is 1/(2 w P w^*) per
orientation, which this check did not compute.

**The analytic part, (3) to (7).** I read every step. The chain is: Wilson
Gaussian limit gives r beta e(r beta) -> m/d (rank of exact curvatures per
plaquette is 2/d); Jensen with a positive tilt gives beta a' <= (m/2) kappa;
then a' < e(r beta) when r kappa < 2/d, and the decreasing Wilson curve reads
Y' > r beta/4. Points I checked:

- Tree-gauge bounds: max |U_e - 1|^2 <= C B A_box by Cauchy-Schwarz along at
  most dB faces; ||X||^2 <= C B^(d+1) ||DX||^2 (crude but sufficient).
- Off-chart tail: exp(-beta A/2) <= exp(-beta A/4) exp(-c beta eta^2/B) and
  the Haar mass is one, so the tail is below exp(-c beta^(1/2)/B). This
  beats G_B >= exp(-C B^d log beta) since B is of order (log beta)^2.
- Gaussian coordinate tail: b_B C B^(d+1)/(beta eta^2) = O(B^(2d+1) beta^-1/2)
  -> 0.
- Taylor errors: l2 norm at most C eta B^((d+1)/2) ||DX|| -> 0.
- Tilted determinant: the nonzero spectrum of T_I P T_I^* equals that of the
  tilted form after K^(1/2) scaling; -log(1 - lambda z) <= lambda z/(1 -
  lambda K_0) on [0, K_0]. Correct.
- The improved row (2) may replace w in the trace bound, since any row that
  represents the same functional on range(D) gives the same T_I D.
- Marked reading: the mean mark is at least one, so a'_marked <= E[H_p].
- Orientation balance: all orientations are selected at each selected base
  point, so translation invariance gives the orientation-averaged loss.
- Equation (4) covers all three QC3 rules (Step 2).

I found no gap. The circle check through PS8sel is CITED and UNVERIFIED here;
the theorem does not use it.

**Quantifiers.** Fixed odd L >= 3, d = 4, SU(2), the bare Wilson input at
beta, coarse periodic rectangles with sides n_i >= 3 ceil((log beta)^2),
either plaquette fit of row 1796 (unmarked mean loss, or loss weighted by
1 + s(U_square(p))/2, each matched to the unmarked bare curve on the coarse
torus). "Sufficiently weak" means beta >= beta_*, where beta_* exists but is
not explicit. It depends on L, d, the patch constants C_* and K_0, and the
o(1) rates. The note states this correctly.

**Real effect or fit artefact.** It is an artefact of the readout. The QC3
output at weak coupling is Gaussian with per-plaquette variance (m/2) w P w^*
/ beta. The bare Wilson curve has (m/d)/beta. Averaging over L^4 paths lowers
the loss, and the Wilson fit reads a lower loss as a larger coupling. No
physical running is measured: the 4D one-loop flow would change y by O(log L)
per step, not by a factor. The note says the same ("loss of the required
leading calibration"). The theorem is a statement about the pair (QC3, fit),
not about QC3 as a block map.

Verdict item 2: HOLDS. Label PROVED by hand (author only); the exact
algebraic inputs (1), (2) and the comparisons are confirmed here by an exact
enumeration; the analytic limit argument is read line by line, not
machine-checked.

### Step 4. Item 3: the star-readout block

**Definition.** Coarse vertex coordinate 3j + s (s in {-1,0,1}) goes to fine
3bj + s. Each positive coarse bond is the ordered fine path product along its
axis. On each marked bond (a to a + e_1, a in (3Z)^d) the map then runs the
unit-time negative gradient flow of B = q^-1 sum_{p contains u} s(V_p)^2 in u,
with the rest v of the star fixed. The readout (9) is
-1/(4q) times the second t-derivative of log p(exp(tT), 1) at t = 0.

**Own exact geometry check (geom.py).** For d = 3, 4 (b = 2, 3) and d = 5
(b = 2): coarse paths have disjoint fine links; spacings are 1 and 3b - 2;
f(a + s) = ba + s for all s in {-1,0,1}^d; every coarse star bond maps to one
unit fine bond; the star has 1 + 3q bonds; distinct marked stars have
disjoint vertices. All TRUE. So the coarse marked star at a is an exact copy
of the fine marked star at ba, and ba is again a marked position.

**Exact block.** The map is a fixed deterministic Borel map (path products,
then a diffeomorphism of one bond per star). Its output law is the exact
pushforward. Positivity and smoothness pass through the path products (solve
one link per path, product Haar preserved, compact integration) and through
the diffeomorphism. Gauge covariance holds at retained vertices; gauges at
intermediate vertices cancel in the products. The block is covariant only
under translations by three coarse units, as the note says. HOLDS.

**Bare value.** At v = 1 exactly q plaquettes depend on u, each equal to u or
u^-1. So p(exp(tT), 1) = C exp(q beta cos t) and Y = beta/4 at every volume.
HOLDS.

**Identity y' = y - 5/12.** At v = 1, B = (1 - cos t)^2 and
dt/ds = -2(1 - cos t) sin t = -t^3 + t^5/4 + ... My exact series script
(star_exact.py, fractions, Picard iteration) gives the time-one map
t - t^3 + (7/4) t^5 and inverse h(t) = t + t^3 + (5/4) t^5. Since h is odd,
h''(0) = 0, so the pulled-back log density keeps its second derivative at 0.
The Jacobian against Haar is h'(t) (sin h / sin t)^(m-1) = 1 + (m+2) t^2 +
O(t^4). Its log has second derivative 2(m+2) at 0. Hence (11),
Y' = Y - (m+2)/(2q). For d = 4, SU(2) (m = 3, q = 6): 5/12. HOLDS.

The pushforward statement at v = 1 holds for any density in the class,
including correlated distant stars, because the star is copied exactly and the
flow fixes v. So Y_k = y_0 - 5k/12 exactly at every depth, for every
admissible torus. The identity holds for all y, not only y >= 1/2.

**Floor.** The decrement 5/12 lies in [3/32, 1/2], so y >= 1/2 gives
y - 1/2 <= y' <= y - 3/32 and y' > 0. The first reading below 1/2 is at step
1 + floor(12(y_0 - 1/2)/5). Checked by hand. HOLDS. The floor 1/2 is a choice
that fits the S2 format; the identity itself needs no floor.

**Side claims.** The flow decreases every angle in (0, pi), so s(u) is
pointwise non-increasing and its conditional mean stays below the bare value;
the tail bound exp[-q beta(cos(eps/2) - cos eps)] / Haar(B_{eps/2}) is
correct. So at the depth where Y crosses 1/2, the marked link is still very
close to one. Flow time tau multiplies the decrement by tau: my exact script
confirms this for tau = 1/2, 1, 3.

**Float guide (star_float.py, RK4 flow, numeric inverse, finite differences;
not a proof step).** At beta = 8: d = 4 SU(2) gives Y' = 1.5870 against
1.5833; d = 4 U(1) 1.7537 against 1.7500; d = 5 SU(2) 1.6912 against
1.6875; d = 3 U(1) 1.6286 against 1.6250. The offsets (about 0.004) match the
finite-difference step size.

Verdict item 3: HOLDS. Label PROVED by hand (author only); the identity and
geometry are confirmed here by exact scripts.

### Step 5. Item 4: the Haar-Jacobian claim, circle and 5D

My exact series (star_exact.py) gives the decrement (m+2) tau/(2q):

| case | m | q | decrement (tau = 1) | note's value |
|---|---|---|---|---|
| 4D SU(2) | 3 | 6 | 5/12 | 5/12 |
| 4D U(1) | 1 | 6 | 1/4 | 1/4 |
| 5D SU(2) | 3 | 8 | 5/16 | 5/16 |
| 3D U(1) | 1 | 4 | 3/8 | 3/8 |
| 5D U(1) (not in note) | 1 | 8 | 3/16 | - |
| 3D SU(2) (not in note) | 3 | 4 | 5/8 | - |

All four of the note's values match. The note's "In each case ... in
[3/32, 1/2]" is true for its four cases; 3D SU(2) (5/8) is outside, and the
note does not claim it.

**Source of the decrement.** The script splits (log J)''(0) = 2(m+2) into
6 from h'(t) (the radial compression of the flow) and 2(m-1) from the polar
Haar factor (sin h / sin t)^(m-1). For the circle the Haar factor is flat
and gives zero; the whole decrement comes from h'. So "Haar Jacobian" is
correct only in the sense "Jacobian of the flow with respect to Haar
measure". For SU(2) 3 of the 5 units come from the flow and 2 from the Haar
curvature. The claim that the decrement is the same mechanism in U(1) and in
5D HOLDS: in all cases it is the change-of-variables factor of a fixed
diffeomorphism on one link, with size set by the chosen loss (8) and flow time.
It involves no blocking of fluctuations.

Verdict item 4: HOLDS AFTER CORRECTION. Correction: say "the Jacobian of the
star flow against Haar measure (radial part 3 tau, plus (m-1) tau from the
SU(2) polar factor)", not "Haar Jacobian". Label: the values are PROVED (by
hand in the note; exact series here); the reading "no physical content" is
ARGUED (Step 6).

### Step 6. Item 5: locality, the moderate floor and the purity budget

The claim has two parts.

(a) "Locality alone permits a moderate floor." The star block is a fixed,
local, gauge-covariant, exact block with a local readout, and it has the
two-sided step with floor 1/2 (Step 4). So the no-gos of rows 1793, 1796 and
the QC3 part of 1799 do not follow from locality. As an existence statement
this HOLDS (PROVED by the construction).

(b) "No physical gain for the purity budget log(625/457)." This is ARGUED. I
agree with it, for four reasons that the body supports:

1. The readout follows one fine link that is never blocked. The coarse
   marked star is a copy of a fine star at every depth. Y sees no coarse
   fluctuation.
2. The decrement is a design parameter. Flow time tau gives tau(m+2)/(2q)
   (checked exactly for three values of tau), so any positive constant, and
   hence any floor, is available.
3. The same decrement appears for 4D U(1), which has no asymptotic freedom,
   and for 5D SU(2), where the classical coupling grows by a factor L per
   step. A readout that decreases by the same rule in all three cannot track
   the physical running.
4. At the crossing of 1/2 the marked link is still close to one (Step 4), so
   "Y below 1/2" does not mean the field is at order-one coupling.

The budget (1/2) log(625/457) (CONT rung CT4 route, see the lane's direction
files) needs a bound on the physical sector or transfer data after order-one
steps on the action reached from Wilson. The star readout gives no bound on
that action, so it pays nothing toward the budget. This remains ARGUED: it is
a reading of what the readout measures, not a theorem that no local readout
can help. The note's GUESSED line (a self-calibrated local observable might
still serve) is correctly labelled.

Verdict item 5: HOLDS (part (a) PROVED; part (b) ARGUED and correctly
labelled).

Spot check of the account citations in "The coupling used in the account":
RF6 (sketch 20266-20272) and RF23 (20760-20779) match the note's paraphrase.
CA-I 3808-3832 and 4136-4207, CA-II 27042-27118 and CA-III 98620-98668 were
not fetched: UNVERIFIED here. They do not carry any proved statement of the
note.

### Step 7. Item 6: RESULT and Ladder update against the body

- RESULT sentence 1 (QC3, Y' > (7/5) y_0, both fits, weak coupling):
  proved by the body. It omits two quantifiers the body states: coarse
  periods n_i >= 3 ceil((log beta)^2), and beta_* not explicit. Not an
  overclaim, but the ladder row should carry them.
- RESULT sentence 2 (y' = y - 5/12 from y_a = 1/2, local star readout):
  proved by the body. The identity holds at every y.
- RESULT sentence 3 (the account's floor stays open): correct.
- Ladder update, "The star's decrement comes from its Haar Jacobian": needs
  the correction of item 4 (flow Jacobian against Haar; the circle part is
  all from the flow, none from Haar curvature). The same wording is in the
  FLOOR.md FL3c row ("a Haar-Jacobian effect").
- FLOOR.md FL3c row says "QC3 with Wilson plaquette fits FAILS". The body
  proves a failure of the pair (QC3, Wilson plaquette fit) as a two-sided
  step, caused by the readout calibration. Proposed wording: "QC3 read by a
  Wilson plaquette fit has no two-sided step: Y' > (7/5) y_0 at beta >=
  beta_* (not explicit) on coarse tori with sides >= 3 ceil((log beta)^2);
  the cause is the fit's calibration, not QC3 itself".
- Labels. "PROVED (FL3c)" is an author-only hand proof; the note's Evidence
  paragraph says so. No script or Lean file for row 1799 is in the lane (git
  ls-files shows only the note). The note's exact enumeration is not landed.
  The scripts of this check are in a scratch directory outside the clone and
  are not repository evidence.

Verdict item 6: HOLDS AFTER CORRECTION (no claim beyond the body; the
Haar-Jacobian wording and the missing quantifiers must be fixed in the
Ladder update and the FLOOR.md row).

## Summary of labels

- PROVED (author, hand), confirmed here by exact scripts: (1), (2), the
  rational comparisons, the star geometry, (10), (11), the decrement values.
- PROVED (author, hand), read line by line here, not machine-checked: (3) to
  (7), the general-periods extension.
- CITED, checked against the primary text: QC1-QC3, QC15, QC16, the outline's
  off-chart rules, RF6, RF23.
- CITED, UNVERIFIED here: PS8sel circle limit, row 1143 section 7 (checked
  elsewhere), CA-I, CA-II, CA-III ranges.
- ARGUED: no physical gain for the purity budget.
- GUESSED: a self-calibrated local observable might serve S3.

RESULT: (1) QC3 definition HOLDS (matches QC1-QC3, QC15-QC16 and the outline's two off-chart rules at 31a47c543775; 3D/5D maps are the note's analogues); (2) weak-coupling theorem Y' > (7/5) y_0 HOLDS for both row-1796 plaquette fits, 4D SU(2), every odd L >= 3, beta >= beta_* (exists, not explicit), coarse sides >= 3 ceil((log beta)^2); (1), (2) and comparisons exact-checked, margin 5103/3610 at L = 3 needs the cube correction; the growth is a fit-calibration artefact, not physical running; (3) star block HOLDS: exact deterministic block, geometry exact-checked, y' = y - 5/12 at every y and depth, floor 1/2 by choice; (4) HOLDS AFTER CORRECTION: values 5/12, 1/4, 5/16, 3/8 recomputed exactly, but the decrement is the flow's Jacobian against Haar (circle: all from h', none from Haar curvature), not a "Haar Jacobian"; (5) HOLDS: moderate floor PROVED by construction, no gain for log(625/457) ARGUED and correctly labelled (decrement tunable by flow time, same in U(1) and 5D, link still near one at the crossing); (6) HOLDS AFTER CORRECTION: no claim beyond the body, but the Ladder update and FLOOR.md row need the Jacobian wording and the torus and beta_* quantifiers; author-only, no landed script or Lean file.
