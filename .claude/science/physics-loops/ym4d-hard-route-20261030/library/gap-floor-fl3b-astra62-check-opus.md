# Check of gap-floor-fl3b-astra62 (row 1796) — row 1798

Checker: Claude Opus 5.5, laptop lead subagent, cross-provider check of a
gpt-6.2-astra max author run. Author only; hand arguments. This check is one
reader, not an audit.

## Plan

1. Read the note in full, then the context: row 1793 note, its check (row
   1795), rows 1766 and 1770 notes, ladders FLOOR and SU2.
2. Check the definitions: whole-face kernels (3), Poisson kernel (3a),
   Wilson-matched readout (1), joint coordinate (7), nonlinear means (8),
   logarithmic mean (9).
3. Check the no-finite-repeat-threshold theorem per family and readout, with
   exact quantifiers.
4. Check the explicit depths (6) and (10).
5. Recheck the two tree constructions of the hard uniform example with exact
   code outside the clone.
6. Check the U(1) and 5D statements.
7. Check the QC3 scope claim.
8. Compare RESULT with body. Labels per item. Final RESULT line.

## Steps

### Step 1 (done). Reading

Read the note (196 lines) in full at the pulled head of
`claude/ym4d-hard-route`. Read ladders FLOOR and SU2, FL3 (row 1793)
equations (1)-(6) and its circle section, the RESULT of check 1795, the
pivot lemma and (4.3) of `support-envelope.md`, and the SA index rows for
QC3, QC15 and QC16 (`sa-index/chunk-07.md` lines 199, 217, 218). I did not
open the SA TeX itself; the QC citations rest on the index and on check 1795,
which read them.

Plan for step 5: exact integer scripts in a new scratch directory outside
the clone. They test (a) disjointness of the (8) stencils and of all
descendant dependency sets, (b) the {0,3}-digit offsets and the no-shared-
plaquette property of the retained links, (c) the mark of (7) at side four,
(d) simplicity and length of lifted loops for random trees and random face
choices, (e) the composed-tree rule and the entry-distance bound of (6a).
Separate exact rational scripts test every numerical constant.

### Steps 2-4 (done). Definitions, theorem, depths: read line by line

Hand re-derivation of each step; results in the items below.

### Step 5 (done). Exact geometry scripts

Scratch directory `/private/tmp/claude-501/fl3b-check-1798/` (outside the
clone, `python3 -I`, integer arithmetic and `fractions` only):

- `stencil8.py`, `stencil8core.py`: side-four stencils of (8) on the torus
  of period 4^(k+1). Cases (d,k) = (2,1), (2,2), (2,3), (3,1), (3,2), (3,3),
  (4,1), (4,2), (5,1). All pass: no repeated bond in a stencil; stencils of
  distinct positive edges are disjoint at every level; bare dependency sets
  of distinct links of one level are disjoint; middle and detour children
  never read a marked bare link; the marked links of each final edge are the
  2^k positive bonds on its straight segment at offsets with base-four digits
  in {0,3}; no plaquette holds two retained links (2048 retained links at
  (4,2), 1152 at (3,3)); the bonds of the mark plaquette of (7) at block
  coordinates (1,...,1) read no retained link.
- `face3.py`: random spanning trees (random DFS) in every cube at every level
  and random face choices; (d,b,k) = (2,2,2), (2,2,3), (2,3,2), (3,2,2),
  (3,3,2), (4,2,2), 6 to 300 samples each. Every lifted 2x1 rectangle and
  every lifted plaquette, after free reduction, is a simple closed fine loop.
  Every rectangle has length at least 2b^k + 2 (smallest seen: 18 at
  (2,2,2), bound 10). In every sampled plaquette the run inside the cube of
  x + e_i has at least t edges, t the entry distance of (6a). Each macro
  link reduces to a simple path with exactly one crossing of the macro face.
  The per-level choices compose bijectively onto the fine face bonds, for
  d = 2,3,4, b = 2,3, k = 1,2,3.
- `compose3.py`: the second construction. For (d,b,k) = (2,2,2), (2,2,3),
  (2,3,2), (3,2,2), (3,2,3), (3,3,2), (4,2,2), the union of level-one tree
  edges and the bare crossings of all higher tree edges inside a macro cube
  has n^d - 1 edges, stays in the cube, has no cycle and is connected. Every
  incident macro link word (both orientations) runs inside the cube along
  the unique path of this joined tree from the bare root. My first run of
  this script reported failures. The cause was my own orientation error for
  incoming links; after the fix all cases pass.
- `consts.py`: every rational constant of the note (list in item C and E).
  All pass. It also prints a float guide (not a proof) for the Bessel ratio
  bounds behind (4): I_2/I_1 <= exp(-1/(1+t)) and I_1/I_0 <=
  exp(-1/(1+2t)) on a grid in (0,60); both margins are negative.

These are scratch checks by one reader. They are not Lean and do not count
as the compute verification needed to land a proof note.

### Steps 6-8 (done). Group and dimension statements, QC3, RESULT

See items F, G, H.

## Item A. Definitions

**A1. Whole-face kernels (3). HOLDS.** The family is: a product over coarse
links of probability kernels; each has conditional fundamental first moment
sum_h c_{e,h} P_h(U) with sum |c| <= 1; trees, roots and coefficients are
fixed before the fine field is sampled (they may depend on the step and on
the input law); higher moments are free. Central rotations enter only
through their scalar first moment, so their law must not depend on the
configuration. Scope remark (not an error): a soft pin whose stiffness
depends on the configuration, for example a Gaussian pin exp(-a|V - A|^2)
around the arithmetic face mean A, has first moment m(|A|) A/|A|. This is
not linear in the transports, so it is not in (3). The name "whole-face" fits
(3a) and the uniform draw. The family (3) also holds single-transport rules,
for example the straight product of row 1793 (b = 2, comb tree, one bond).

**A2. Poisson kernel (3a). HOLDS (re-derived).** The density
(1 - |A|^2)/|V - A|^p with p = 4 on S^3 and p = 2 on S^1 is the Poisson
kernel of the unit ball for normalized surface measure. Its first moment is A
because coordinates are harmonic. I re-derived the note's series route:
sum rho^n chi_n = (1 - 2 rho cos + rho^2)^-1, and d/d rho of rho times it is
(1 - rho^2)/(...)^2 = sum (n+1) rho^n chi_n; the chi_1 coefficient gives mean
rho. Left and right unit rotations are isometries of R^4, so the kernel is
covariant. It is a product over coarse links. It is in (3) with
c_{e,h} = b^-(d-1).

**A3. Readout (1). HOLDS (re-derived).** e(0) = 1, e' = -Var(S)/P < 0, and
e(t) <= -log Z(t)/(tP) because log Z(t) = -P int_0^t e and e decreases. On
the ball of angle eps, |1 - U| = 2 sin(theta/2) <= theta, so
s(U_p) <= (4 eps)^2/2 = 8 eps^2. Links per plaquette is 2/(d-1) <= 1. This
gives e(infinity) = 0 and the bound e(64) <= 59/256 < 15/64, hence (2) in
both groups and d = 3, 4, 5. The coordinate equals y_0 on bare Wilson.

**A4. Joint coordinate (7). HOLDS, with two remarks.** Weights lie in [1, 2],
so a_A >= a/2. With e(256) < 25/256 < 15/128, Y_A < 64. Remark 1: Y_A is a
functional of the joint law of one step (preceding field and output), not a
function of the reached action alone. The readout of an input is the value
computed at the step that made it. This is coherent along the chain used in
the proof. Remark 2: because any weights in [1, 2] give a_A >= a/2, the
failure of Y_A follows from the failure of a(nu). Thus (7) is not an
independent test of readouts of the integrated fields. It only shows that a
bounded fine reweighting does not escape.

**A5. Means (8) and logarithmic mean (9). HOLDS.** Covariance of (9):
P_i P_0^-1 is a loop at a and conjugates under a gauge change; the chart
r > 0 and the principal logarithm are conjugation invariant; the off-chart
rule P_0 is covariant. The small-t example gives exp(w_i t T). Stencil
disjointness and the {0,3}-digit structure HOLD (exact script, item D, and
by hand: perpendicular bonds share a plaquette only through a common vertex,
which forces offsets 0 or 4^k - 1). Extension (ARGUED, not claimed by the
note): the conditional argument also allows a central rotation whose law
depends on the middle and detour data, since those data are conditioned.

## Item B. The no-finite-repeat-threshold theorem

**HOLDS** for each family and readout, with these exact quantifiers:

- Fixed before the coupling and the boxes: a finite floor y_a and a finite
  maximum decrement D >= 0. Only the lower half (y' >= y - D) is used.
- Class: any class that holds bare untwisted periodic Wilson at arbitrarily
  large y_0 and the exact image of each member under the block rule. The
  representation of the action does not matter (remainders unrestricted).
  The readouts are of the exact integrated law; normalizing masses are kept
  but are not used by the response tests (periodic sector only).
- Block rules, (3): any sequence of members of (3) at each step: any fixed
  trees and roots, any coefficient vector with l1 norm <= 1, any
  conditional law with that first moment, including hard face draws, the
  Poisson kernel (3a), central rotations of any fixed stiffness (soft or
  hard), and schedules mixed independently of the field. Not covered:
  configuration-dependent stiffness or any rule whose first moment is
  nonlinear in the transports.
- Block rules, (8): side four, two raw end bonds, any covariant Borel M of
  the displayed middle and detour paths (per link, per level, law-dependent),
  times an independent central rotation of any fixed law.
- Readouts: (1) and (7) for both families; the explicit scalar
  max(0, 1/a_A - 1) for both; the subtracted Hessian Y_H at V = 1 for (8)
  only (|Y_H| < 1/256 in 4D, < 1/128 in 5D SU(2); upper bound < 1/32 on the
  4D circle); any local readout bounded on a fixed TV neighbourhood of
  product Haar whose bare value exceeds every multiple of log(2 + beta), for
  (8) only.
- Dimensions and groups: SU(2) in d = 4, 5; U(1) in d = 3, 4, 5 for the
  plaquette readouts.

The induction is correct: k = O(log(2 + y_0)), so y_0 - kD > max(y_a, C)
for large y_0; every input stays above the floor; the bound y_k <= C
contradicts y_k > C. The upper bounds are uniform in the box, so they pass to
any bulk limit. The proof uses only upper bounds on the readout, so the
missing circle lower bound does no harm. The pivot estimate (4) is CITED
(row 1145 (1), from SA GL3, checked in row 1146; circle bound from row 1793,
upheld by check 1795); I only float-guided it.

**B1. Lifting a loop. HOLDS.** For a simple coarse cycle the coarse links
are distinct, so the conditional mean of the ordered product is the ordered
product of the means (adjoints for reversed links). The root stems cancel to
the tree path in each cube. The reduced loop is simple and visits the same
cubes in order. Reduction before the next step keeps first moments enough.
The rectangle length bound 2 b^k (actually 2 b^k + 2) HOLDS; the period-four
wrap-around distance is b^k (L - 3) + 1 >= b^k + 1. Script check in item D.

**B2. Pivots and (5). HOLDS.** Greedy deletion leaves at least n/(6d-5)
plaquette-disjoint bonds. Given the rest, each has a translated central
Wilson density with t <= 2(d-1) beta. The means enter the ordered product
one at a time, so the operator norm gives exp(-n/((6d-5)B)). The rectangle
step s(AB) <= 2 s(A) + 2 s(B) and the site average give
a >= (1 - e^-4)/4 > 15/64.

**B3. Means, (10). HOLDS.** Given all other bare links and rotations, each
final link is a fixed matrix times a central convolution of 2^k - 2
independent Wilson factors; final links are conditionally independent. So
the conditional mean of each final link has norm <= tau, and
|E[r(V_p) | data]| <= tau^4. The mark of (7) is measurable in the data
(exact script). Y_E and Y_A are far below 16 at k_M.

## Item C. Explicit depths (6), (10) and the example

**HOLDS.** b^k >= 2(6d-5)B gives exponent >= 4 in (5), and e^-4 < 1/16.
2^k - 2 >= 6B gives tau <= e^-6 < 1/256, since (8/3)^6 > 256. Table forms:
4D SU(2) B = 1 + 24 y_0, 4D U(1) B = 1 + 48 y_0, 5D SU(2) argument
50(1 + 32 y_0): all agree with (4) and beta = 4 y_0. Example b = 4,
y_0 = 1024: k_F = 10, k_M = 18, drops of at least 96 and 56 for Y_A: exact.
The finite-band statement "floor > y_0 - (k-1) D" HOLDS. The value 113/15
and tau^4/(1 - tau^4) HOLD. The bare explicit readout grows like
beta/log beta for beta >= 1 (eps = 1/(16 sqrt beta) gives 8 eps^2 = 1/(32
beta) and ball mass > 2^-17 beta^-3/2): HOLDS.

## Item D. The two tree constructions (hard uniform example)

**HOLDS (exact scripts, step 5, and by hand).** First construction: the
level-by-level lift gives a simple fine loop through the same cubes.
Second construction: joining child trees by the selected crossings of the
parent tree gives a spanning tree of the macro cube; each macro link is the
tree path from the bare root, one fine crossing, and the tree path to the
next bare root. The fine crossing is uniform on the macro face because the
per-level choices compose bijectively. In (6a) the entry distance t is
uniform on {0,...,n-1}, the run in the cube has at least t edges, and
(1/n) sum e^(-t/H) <= (1 + H)/n since e^(1/H) - 1 >= 1/H. Equation (3a) has
the same first moments as the uniform draw, so by B1 it has the same
plaquette expectation at every depth. Note: (6a) is not used in the theorem.

## Item E. (11), total variation, Hessian (12)

**HOLDS.** (n+1)^2 <= 4^n gives u; n(n+1)^2 <= 4 * 8^(n-1) gives the
score sum <= (4032/961) tau < 24 tau at tau = 1/256 (exact). TV <= r u / 2
and the choice tau_0 = min(1/256, eps/(8r)) give TV <= eps (exact). The
smooth positive density follows from one end descendant per final link by a
Haar-preserving product change of variables. On bare Wilson Y_H = beta/4 =
y_0. Equation (12) is row 1793 (3) applied to a gauge-invariant mixture of
products of translated central factors with (11); the output law is gauge
invariant because M is covariant and bare Wilson is invariant. Constants:
135/50176 < 1/256 (4D), 27/5120 < 1/128 (5D), circle 2025/200704 < 1/32
(exact). The circle constant-wave argument HOLDS: every candidate path of
(8) gets the same phase, which passes through M as an endpoint gauge change.
Row 1793 (3), (5), (6) are CITED and were upheld by check 1795.

## Item F. U(1), 5D and 3D statements

**HOLDS.** 4D compact U(1): the same induction with its own B excludes a
bounded decrement. 5D SU(2): y' >= b y - D implies y' >= y - D for y >= 0, so
it is also excluded. 3D U(1): (2) holds for d = 3 (2/(d-1) = 1) and (5),
(10) hold with 6d - 5 = 13. Beta = 0 remarks are trivial and correct. The
reading "the obstruction is loss of information in the block, not a response
of SU(2)" is ARGUED, and it is the right reading: the 4D U(1) Coulomb phase
and 5D SU(2) do not flow to strong coupling, yet the same families force the
readout down. Twisted-sector and 5D mass identities in the (X3) paragraph:
CITED (rows 1751, 1752, 1785); UNVERIFIED here; not used by the response
tests.

## Item G. QC3 scope

**The statement "QC3 stays open" HOLDS.** Neither family contains QC3, so
the theorem says nothing about QC3.

What separates QC3 (from the SA index, QC3 at outline 7976-7987, QC15-QC16
at 8178-8199; CITED, I read the index, not the TeX): QC3 is a hard map. It
exponentiates the arithmetic mean of the closed logarithms of all
starting-site transports and restores the straight reference.

1. Not in (3). PROVED here, with a correction to the note's argument. The
   note compares QC3 with one face draw that matches the tangent. That shows
   only that this one draw differs. A full proof: on the Cartan family where
   only the central pivot is exp(tT), QC3 gives exp(lambda t T),
   lambda = L^-3, for all small t (the commuting computation is exact,
   whether or not the reference uses the pivot). Each tree transport crosses
   the pivot at most once, in either direction. So any member of (3) has
   first moment alpha I + beta exp(tT) + gamma exp(-tT) there. A central
   rotation of fixed law with mean kappa would need
   kappa exp(i lambda t) = alpha + beta e^(it) + gamma e^(-it) on an
   interval. Exponentials with distinct frequencies are linearly
   independent and lambda is not in {0, 1, -1}. So kappa = 0. Thus QC3,
   with any pin of nonzero mean, is outside (3). (With a zero-mean pin the
   output has zero first moment and is trivially covered; that case is
   irrelevant.) The circle case is the same.
2. Not in (8). (8) needs bonds that enter the output as raw group factors
   (tangent coefficient one) and are read by nothing else. QC3 spreads each
   bond over the block; the pivot has coefficient L^-3 (QC16, CITED). So the
   conditional central-convolution step of (10) has no marked bonds. (8) is
   also defined only at side four, QC3 at odd L.
3. The mechanism of both proofs is the same: a long fine loop (3) or a chain
   of 2^k raw bonds (8) carries a perimeter-type factor exp(-length/B)
   from the bare Wilson pivots. QC3 averages every bond, so this factor does
   not appear. A floor for QC3 needs control of its joint nonlinear response
   on the reached actions, as the note says. Row 1793's moderate floor for
   QC3 stays GUESSED.

The ARGUED paragraph (classical head, pin strength, bad plaquettes do not
change (5) and (10)) HOLDS; it is in fact covered by the quantifiers of B.

## Item H. RESULT and ladder against the body

**HOLDS (does not claim more than the body proves).** The RESULT names (3)
with (3a), (8) with the integrated plaquette readouts, the Hessian for (8)
only, and leaves QC3 open. All match the body. Two precision points, not
overclaims: (i) "whole-face kernels (3)" should read "linear-first-moment
face kernels (3)", since (3) holds single-transport rules and excludes
configuration-dependent pins; (ii) the quantifiers (fixed y_a and D,
unbounded bare y_0, any class holding bare Wilson and its exact images)
should be stated. Proposed wording: "For fixed y_a and D, no class holding
bare SU(2) Wilson at all large y_0 and its exact images admits
y' >= y - D above y_a, for any sequence of linear-first-moment face kernels
(3) (Poisson kernel (3a) included) or side-four means (8) with two raw end
bonds, read by (1), (7) or, for (8), the subtracted Hessian. QC3 is in
neither family; its floor remains open." The ladder line for SU2 S3 is
accurate. The evidence line is accurate: author only, hand arguments, no
Lean, no review before this one.

The repo-search table (rows 1-13) is CITED context; I did not re-open the
PR 10114 and PR 10141 line ranges; UNVERIFIED and not load-bearing.

## Provenance

One reader: Claude Opus 5.5, laptop lead subagent, at the pulled head of
`claude/ym4d-hard-route`. The author is gpt-6.2-astra max (row 1796), so
this is a cross-provider read. Hand re-derivation of each step plus exact
scratch scripts (item D, step 5). No Lean. The Bessel bounds in (4) are
CITED and only float-guided. Labels: definitions and theorem PROVED (author)
and HOLD here; QC3 non-membership in (3) PROVED here; QC3 non-membership in
(8) ARGUED from the CITED QC16 coefficient; QC3 floor GUESSED (open).

RESULT: definitions (3), (3a), (1), (8), (9) HOLD; (7) HOLDS (a step-joint functional; any weights in [1,2] give a_A >= a/2, so it adds no independent escape); no-finite-repeat-threshold theorem HOLDS for each family and readout with quantifiers fixed y_a and D, bare untwisted Wilson at unbounded y_0, any class holding its exact images (remainders unrestricted, sector masses exact but unused), (3) = any fixed-tree fixed-coefficient l1<=1 linear-first-moment product kernel with fixed-law central pins (hard, soft, Poisson; configuration-dependent pins excluded), (8) = side-four covariant Borel means with two raw end bonds and fixed-law central pins, readouts (1), (7), max(0,1/a_A-1) for both, Hessian (|Y_H|<1/256 4D, <1/128 5D, circle upper <1/32) and TV-local readouts for (8) only; depths (6) and (10) and the b=4, y_0=1024 example HOLD (exact); both tree constructions HOLD (exact scripts, 7 cases each); (11), TV and Hessian (12) HOLD (constants exact; row 1793 (3), (5), (6) CITED, upheld by check 1795); U(1), 5D, 3D statements HOLD ((X3) twisted-sector identities UNVERIFIED, unused); QC3 open HOLDS AFTER CORRECTION (QC3 is in neither family; the note's one-draw tangent comparison does not prove exclusion from (3), the frequency-independence argument here does; exclusion from (8) ARGUED via CITED QC16); RESULT of the note HOLDS (no overclaim; wording "linear-first-moment face kernels" and explicit quantifiers proposed).
