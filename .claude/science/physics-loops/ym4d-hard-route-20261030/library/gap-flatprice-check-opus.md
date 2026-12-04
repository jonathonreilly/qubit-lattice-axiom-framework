# Check of row 2130 (gap-flatprice-astra62), FINISH row 2132

Checker: Claude Opus 5.5 (cross-provider; the note's author is Codex gpt-6.2-astra).
My scripts are a separate implementation from the note's `check.py`. They do not import the
lane's `graph.py` or `check.py`. They rebuild the colouring, the X/Y orientation, every
plaquette word and every transport from the definitions in row 2116 (sfsheet-repair lines 68-86).

Sources read in full or in the stated ranges: `library/gap-flatprice-astra62.md` (144 lines,
in full); `ym4d-flatprice/check.py` and `check.txt` (in full); `library/gap-exercise-fable-2128.md`
sections 4, 7 (W2) and Step 7 to 8.3; `library/gap-sfsheet-repair-astra62.md` lines 40-130;
`library/gap-seed1c-astra62.md` lines 30-60 (the B_U convention of row 2120).
Not checked (outside this brief): `FlatPrice.lean`; the cutoff equation (5), its table, (6), and
the "largest coupling" section.

Scripts (all exact integer or Fraction arithmetic, run with `python3 -I -B`):
- `ym4d-flatprice-check/flux_build.py` -> `flux_build.out` (item 1; whole 12^4 torus, both colour pairs, 101 s).
- `ym4d-flatprice-check/box_rowsum.py` -> `box_rowsum.out` (item 2; all 24 root arcs, k = 1..11, full and boxed).
- `ym4d-flatprice-check/box_rowsum_t.py` -> `box_rowsum_t12.out` (cross-check of item 2 by a second phase route), `box_rowsum_t8.out` (extension, flux pi/4).
- `ym4d-flatprice-check/scalars.py` -> `scalars.out` (certified r(1), s, the margins, 1/9, 96/125).
- `ym4d-flatprice-check/rp_chain_guide.py` -> `rp_chain_guide.out` (scope of reading C in item 3; exact LP vertices).

## Item 1. The constant-flux exterior: HOLDS

**PROVED (exact computation, `flux_build.py`).** On the whole 12^4 torus at t = pi/6, separately for
both colour pairs {0,1} and {2,3}, using quaternions with components in Z[sqrt3] (stored doubled,
every halving asserted exact):

- Every plaquette has exactly two selected links. Walking the square from X_v towards Y_v reaches
  Y_w and then X_w along w. So every plaquette word has the form g_v A g_w^{-1} B, with X->Y
  orientation and like sides joined. The word equals the walked holonomy exactly. R_wv is the
  inverse (transpose) of R_vw on every edge. The graph is 6-regular.
- Increasing-axis plaquette flux index (units of pi/6): {1} in every plane with axis xor 1 or 2,
  {0} in both xor-3 planes.
- 4-cycles of G (brute-force search of all closed non-backtracking 4-walks): exactly N = 12^4,
  exactly two through every node, each with one common physical endpoint z. That endpoint is the
  same side (X or Y) for all four nodes. The cycle transport y -> L y R has the word on the
  centre side exactly equal to 1 (L = 1 when the centre is X, R = 1 when it is Y). The other word
  has real part exactly -1/2, so its class angle is 4t = 2pi/3. All eight perimeter links are
  complementary. The selected axes at every centre have xor 1 or 2.
- x_v = u_v (oriented X->Y) satisfies (A_U x)_v = (2 + 2 sqrt3) x_v exactly at all 41472 nodes.
  The phases R_vw x_w / x_v at a node are, as (plane xor, angle index): (1, +1), (1, -1), (2, +1),
  (2, -1), (3, 0), (3, 0). This is exactly the multiset 1, 1, e^{it}, e^{-it}, e^{it}, e^{-it},
  the same at every node.
- With the row 2120 convention (B_U f)_{vw} = sum_{y ~ w, y != v} R_wy f_wy, put P_vw = x_w and
  Q_vw = -R_wv x_v. The exact identities B P = lambda P + Q and B Q = -5 P hold on all 248832 arcs.
  So psi = sP + Q has B psi = s psi exactly when s^2 - lambda s + 5 = 0, as the note states.

The 24^4 field of the note is the pull-back of this 12^4 field, because the link phases depend on
z only mod 12 and the colours only mod 2. So every local identity above holds on 24^4.
Periodicity "as written" requires periods that are multiples of the denominator of t/(2 pi). The
note states this.

**PROVED (scalars.py).** r(1) is in [0.2401937239, 0.2401937239] (certified Fractions, so
6/25 < r(1) < 1/4). s is in [4.3017965243, 4.3017965243]. r s > 51/50, and
(r s)^11 - 8 r^11 >= 1.4333 > 1. These agree with the lead's floating values (s = 4.3018,
r s = 1.0333, 1.433).

## Item 2. The boxed violation of (EE-b): HOLDS

**PROVED (hand check of the note's argument).** The eigenvector argument is sound:
(B^k psi)_f = s^k psi_f. ||psi_f|| is the largest arc norm: sqrt(s^2 + 1 - 2 s cos t) on adjacent
arcs is larger than s - 1 on parallel arcs. So s^k ||psi_f|| <= (sum_g ||(B^k)_fg||_op) max||psi||,
which gives an operator-norm row sum >= s^k. HS >= op, so the bound covers Lemma T's
Hilbert-Schmidt convention.

The extremum argument for the box also holds. Q = [-10,11]^4 with w = (0, e_i). After j steps
each signed coordinate extremum has moved by at most j. Leaving Q at step 11 requires 11
consecutive extensions of the same signed extremum. Only 5 of the 8 signed coordinates can be
reached in 11 steps at all, and the note's bound of 8 is safe. Each lost path changes the row sum
by at most 1 in op norm, by the triangle inequality. So the boxed row sum is at least
s^11 - 8 at k = 11 and at least s^k for k <= 10.

**PROVED (exact computation, `box_rowsum.py`; second phase route `box_rowsum_t.py 12` gives
identical numbers).** All transports in this exterior have the form y -> l y r with l, r in the
commuting family exp(i pi n/6). So every k-step block is diagonal on H = C + Cj, as
(c1, c2) in Z[zeta_12]^2, and its norms are explicit. I propagated the exact rows for all 24 root
arcs: both colour pairs, both selected axes at the origin, all six incoming arcs. The minimum over
roots of r(1)^k times the boxed row sum, with certified rational lower bounds throughout:

| kind | k | op | HS | HS/2 | max lost paths |
|---|---:|---:|---:|---:|---:|
| adjacent | 1 | 1.2010 | 2.4019 | 1.2010 | 0 |
| adjacent | 5 | 1.8321 | 3.5511 | 1.7755 | 0 |
| adjacent | 9 | 1.8232 | 2.8589 | 1.4295 | 0 |
| adjacent | 10 | 1.8634 | 2.8257 | 1.4129 | 0 |
| adjacent | 11 | 1.9118 | 2.8315 | 1.4158 | 1 |
| parallel | 11 | 1.8148 | 2.6924 | 1.3462 | 1 |

The full table for k = 1..11 is in `box_rowsum.out`. Every entry is > 1, for every k <= 11, both
arc kinds and all three norm conventions. That includes the normalized HS/2, which the note's
eigenvector argument alone does not cover; here only the exact computation covers it. Exactly
one path leaves the box at step 11 for every root arc, within the note's bound of 8 and equal to
its script's count of 1.

**Quantifier.** "No 4-cycle in the box is delta-flat" holds for every delta < 2pi/3. Item 1 shows
that one word of every 4-cycle is exactly 1. So centre -1 would need d(1, -1) = pi <= delta, and
centre +1 needs d(H_z, 1) = 2pi/3 <= delta. With open balls the exterior is also rough at
delta = 2pi/3. The row sum is local, so the violation holds on every even torus with periods
>= 24 and on Z^4, not only on 24^4. A side remark: at k = 1 every exterior violates (EE-b), since
5r(1) > 1. The content of the counterexample is that it violates (EE-b) for all k <= 11 at once.
r(beta) increases, so the same exterior violates (EE-b) at every beta >= 1.

**Extension tried, negative (PROVED, exact; `box_rowsum_t.py 8` -> `box_rowsum_t8.out`).**
I tested whether a rougher exterior of the same family covers all delta < pi. At t = pi/4,
every 4-cycle has H_z = -1 exactly, while its other word is 1. In W2's equal-sign reading that
cycle is rough for every delta < pi. But r(1)^k times the boxed row sum falls below 1: for adjacent
roots it is 0.8269 (op) at k = 7 and 0.3686 (HS) at k = 11. So this exterior satisfies (EE-b) at
k = 11 and does not extend the kill. Item 3's reading question is therefore not closed by (EE-b).
The spectral threshold of the constant-flux family is 4t* = 2.286 rad (GUIDE, floating; from
r(1) s(t*) = 1). Rational fluxes between pi/6 and t* are covered only by the note's equation (3).
I did not certify them.

## Item 3. The (EE-a) failure for 2pi/3 <= delta < pi: HOLDS AFTER CORRECTION (state the reading of "sites")

**PROVED (hand check, standard).** Site-reflection positivity of the Wilson measure on an even
torus holds. The reflection x_j -> 2z_j - x_j has two fixed hyperplanes through sites (z_j and
z_j + L_j/2). Every plaquette lies in one closed half. Halve the weights of the plaquettes in the
fixed planes. Integrate the two open halves conditionally on the fixed-plane links. Each
unnormalized form is then the integral of |half-integral|^2. For SU(2), tr(H_1) = tr(P (theta P)^{-1})
= sum_ab P_ab conj((theta P)_ab), where theta includes complex conjugation and the reflected path
has the same fixed endpoints z +- e_i. So E[h tr(H_1)] = sum_ab E[F_ab theta F_ab] >= 0, with
F_ab = sqrt(h(H_2)) P_ab. sqrt(h(H_2)) is theta-invariant because H_2 lies in the fixed
hyperplane x_j = z_j (its square is in the (i,k) plane through z + e_i). The same argument with
the x_k reflection gives E[tr(H_2)] >= 0. The pointwise bound tr/2 <= (1+a) 1_J - a holds for
closed and open J. It gives mu(J_2) >= a/(1+a), then mu(J_1 and J_2) >= a mu(J_2)/(1+a)
>= (a/(1+a))^2, which is 1/9 at a = 1/2 and increases in a. The argument does not use beta. It
holds for every beta >= 0 and every even torus.

**Centre-sign reading.** This matches W2. W2 says "both of its SU(2) holonomies (the X-side and
Y-side words of row 2116) within angle delta of the centre with equal signs". That means there
is an eps in {+1, -1} with both words within delta of eps. The centre-side word of every 4-cycle
is exactly 1, and this is structural: the four nodes of C_z share the centre as the same-side
endpoint, so those paths have length zero for every exterior. So for delta < pi, flatness of C_z
is exactly d(H_z, 1) <= delta, i.e. tr(H_z)/2 >= cos(delta). This is what the note uses (no
factor 2). The quaternion-angle convention (Haar density 2 sin^2 t/pi on [0, pi]) agrees with
W2's p(delta).

**Correction needed: the reading of X.** W2 says "for every finite set X of **sites**" and "every
4-cycle of G that **meets** X". W2's own price count (one free holonomy and (2 I_1(1))^6 per site)
uses physical sites. The note proves the kill under two readings:
- (A) X is a set of nodes of G. One node meets two cycles, and the bound is 1/9.
- (B) A physical site carries only its centred cycle C_z. The bound is 1/3.

A third reading is the literal incidence one:
- (C) C_z' meets site z if one of its selected links has z as an endpoint.

Under (C), five cycles meet one site (checked: C_z in plane (i,j), C_{z+-e_i} in plane (i,k),
C_{z+-e_j} in plane (j,l), all four axes used). The note's one-node bound does not cover (C).
A three-reflection RP chain does exist: x_i or x_j for C_z, then x_k for C_{z+-e_i} with C_z on
the fixed plane, then x_l for C_{z+-e_j} with the first three on the fixed plane. With the best
degree-one positive-definite minorants (exact LP, `rp_chain_guide.out`; ARGUED, my construction)
it gives only (1/3)(1/12)^2 = 1/432 at a = 1/2. It reaches 1/50 only for a above about 0.87.
So under reading (C) the note does not prove (EE-a) false on [2pi/3, pi). This does not save
(EE): it is a gap in coverage, not a proof of (EE-a). See item 2's extension for how the gap
closes without (EE-a).

The note's "nearest centre" alternative is not W2's reading, but its claim is right. Under that
convention the pi/6 exterior is rough for every delta, because the nearest centres of 1 and of
angle 2pi/3 differ. The same boxed exterior then kills (EE-b) on the whole range.

## Item 4. Scope: HOLDS AFTER CORRECTION

- **The note's conclusion.** The RESULT line of row 2130 says: K1 for the literal (EE) at
  beta = 1, with c <= 1/50, and K3 for the relaxed-node split under W2's own kill rule. This
  HOLDS under readings (A) and (B) of item 3.
  - delta < 2pi/3 (closed balls; delta <= 2pi/3 with open balls): the explicit exterior violates
    (EE-b). This needs no reading of X.
  - delta >= 2pi/3: (EE-a) is false under readings (A) and (B).
  - The K3 label for the relaxed-node split follows W2's rule. The spectral test fails for every
    delta that the (EE-a) falsifier admits.
- **Correction.** Under reading (C), the K1 is established only for delta < 2pi/3. It is likely
  also established up to about 2.29 rad through equation (3), which I did not check. On the rest
  of [2pi/3, pi) the literal (EE) is not refuted by the note. The pi/4 extension does not help.
  The note should say which reading of "sites" and "meets" its kill uses. "On the untwisted 24^4
  torus" is narrower than what is proved: the (EE-b) violation is local (every even torus with
  periods >= 24, and Z^4), and the RP bound holds on every even torus.
- **What the counterexamples also kill.**
  - (EE-b) in operator, Hilbert-Schmidt and normalized HS/2 block norms, with any theta < 1, at
    every k <= 11, at every beta >= 1, boxed or periodic. For the periodic kernel the op row sum
    is >= s^k for every k.
  - (EE-b) under the nearest-centre convention, for every delta < pi.
  - W2's spectral kill rule, at every admitted delta.
  - Any (EE-a) variant at delta >= 2pi/3 that prices one node's two cycles with c < 1/9, or one
    centred cycle per site with c < 1/3. This holds at every beta >= 0, with open or closed balls,
    because the RP bound does not use beta.
- **What stays open.** These variants are not touched by the counterexamples.
  - A split with a different roughness notion. The killing exterior is abelian and
    measure-zero: all xor-3 plaquettes and all zero-flux loops are flat. A rough set that tests
    longer loops or xor-3 faces, or that is defined by Haar- or Gibbs-typicality, would exclude
    it. Lemma T is a Haar-mean statement, and an annealed or mean form of (EE-b) is untouched.
    Any such split needs a new (EE-a) price.
  - Exact node weights (row 2128 route R2). The weights change the kernel on paths that revisit
    nodes, so the B_U^k row sums here do not apply. Not computed.
  - Reading (C) of (EE-a) for delta in about [2.29, pi). Heuristically the five-cycle event has
    probability near 0.8^5 under a nearly Haar law, so it is very likely false there as well. This
    is not proved.
  - The note's positive claim at beta <= 96/125. I checked only its arithmetic (r(96/125) <=
    0.18745 < 3/16, 2(15/16)^11 = 0.9834 < 1). The conditional-density argument reads as sound
    (ARGUED); its (EE-b) half is uniform in U and trivial.

## Labels
PROVED: items 1 and 2 by exact computation in my independent build, and the RP argument of
item 3 by hand. CITED: the B_U convention of row 2120 and the colour/orientation rules of row 2116.
ARGUED: the reading-(C) RP chain constant and the 96/125 conditional-density argument.
GUIDE: the threshold 2.286 rad.

RESULT: HOLDS AFTER CORRECTION.
- The pi/6 constant-flux exterior, its eigenvector (lambda = 2 + 2 sqrt3, s = 4.3018) and the
  B_U eigen-relation are exact.
- r(1)^k times the boxed row sum exceeds 1 for every k <= 11, every root arc and every norm
  convention (minimum 1.20 in op norm, 1.35 in HS/2). (EE-b) fails for all delta < 2pi/3.
- The RP bound 1/9 (one node) and 1/3 (one centred cycle) is correct in W2's common-centre
  reading, for every beta >= 0.
- Correction: the (EE-a) kill must state its reading of "sites" and "meets". Under the literal
  incidence reading (five cycles per physical site) the note's bound does not apply, and the
  literal (EE) at beta = 1 stays unrefuted for delta in about [2.29, pi). A t = pi/4 exterior does
  not close this: it satisfies (EE-b) at k = 11.
- Open: other roughness notions (Haar- or Gibbs-typical, longer loops), exact node weights (R2),
  and reading (C) at large delta.
