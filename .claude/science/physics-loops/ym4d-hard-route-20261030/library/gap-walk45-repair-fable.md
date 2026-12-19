# WALK-4/5 repair round (rule 13 (g)), author: Claude Fable 5.2

Target: full rooted Kotecky-Preiss for the bare Wilson SU(2) majorant M(S) of rows 2165/2169
at |beta| = 4/5, even rectangular 4-tori with all periods >= 26, row 2159's forest gauges.
Sources read in full: library/gap-sheet-astra62.md (row 2169, Codex, unchecked),
library/gap-inner-astra62.md (row 2165, Codex), library/gap-inner-check-opus.md (row 2166,
Opus check of 2165). Searched in library/gap-forest-astra62.md (row 2159) for the definitions
of S, Z, H. Scripts: ym4d-walk45/ next to this file.

(Sections 4-6 and the RESULT line carry the final statements.)

## 0. Repo check and credits

- CITED. The colour formula, the projected graph G and the two-colour walk bound are Carbon's
  (agy, row 2016) and Neon's (agy, row 2105) four colours as used in rows 2116-2119. The forest
  gauges, the retained-link count E'_s <= 7F/10, E'_u <= F and the exploration are row 2159
  (Codex gpt-6.2-astra), checked by row 2164 (Opus). The majorant M(S), the visit factors, the
  six-step middle kernel, the block price P = Z + UH/(1-2U) and the endpoint 0.782008 are row
  2165 (Codex), checked line by line by row 2166 (Claude Opus 5.5). Row 2169 (Codex, unchecked
  at the time of writing) supplies the constant rho = 154/225 at |beta| <= 4/5, the endpoint
  0.789687 and the K3 statement this round repairs. Nothing below uses row 2169's reference
  spectrum, its winding tilt or its 29-step cut.
- I did not search origin/main or the PR refs again; rows 2165 and 2169 record those searches
  and this round changes caps inside their method, not the method.

## 1. Falsifier first (rule W)

Question: with every written cap (D, the R_i, the marked counts in H, the visit factors)
replaced by an exact count, can x exp(-kappa P(x)) exceed r(4/5) for some x?

**PROVED (certified lower bound, no K3 on the method).** Any price of this block method has
P >= Z >= 48 x^6, because the twelve cube walks through a root have visit factors one, zero mark
and weight 4x^6 each (rows 2159, 2165). So the certified lower bound available against the
method is x exp(-48 kappa x^6). At x = 1/5, kappa = 7153/2250, it equals
(1/5) exp(-0.0097663...) > 0.19805 > 0.194872 > r(4/5). The cube term alone does not block.
Row 2169's K3 is a statement about its cap 2 D x^16 T (D = 6585990, T about 31 to 42 near the
optimum), not about the zero-mark returns themselves.

**PROVED (exact counts, section 2).** The exact rooted zero-mark counts per selected node at
lengths 6, 8, ..., 20 are 24, 4, 360, 2808, 22008, 184724, 1622976, 14039440. They
grow by a factor of 8 to 9 per two steps, against 25 for all returns. The cap 2 D x^16 T
charges them as if they grew by 25. Replacing that one cap by exact counts through length
2r-2 and a collision tail from length 2r with r = 10 moves Z at x = 0.1985 from 0.0081 (row
2169's formula) to 0.00333, of which the cube term is 0.00294. The same replacement in H (exact
per-mark maxima through length 12, collision bounds after that) moves H from 0.0215 to 0.0075.

**ARGUED (floating point, where the method itself stops).** With every tail set to its finite
exact part plus an extrapolated true tail (S about 0.079, H about 0.0066, Z about 0.0032 at
x = 1/5) the block price is about 0.0038 and x exp(-kappa P) is about 0.1976 = r(0.812). So
this block method stops near |beta| = 0.812 whatever the caps; the cube term 48 x^6 and the
charge kappa are what block there. This number is an estimate, not a certified bound.

So the falsifier does not kill the method at 4/5, and the term row 2169 named is a cap, not an
activity. The rest of this note replaces the caps and proves the rooted inequality.

## 2. Exact counts (scripts walk.cpp, crosscheck.py, bip.py)

Setting as in rows 2116/2159/2165: selected colours {0,1}; nodes of G are the selected links;
each plaquette is an edge between its two selected sides; an arc is a directed plaquette; the
mark of an arc is the mod-2 sum of its two complementary sides. A transition a -> b is
nonbacktracking: head(a) = tail(b) and the plaquettes differ. Each arc has five successors and
five predecessors. Translations by 2Z^4 preserve colours, so there are 32 selected node
classes, 192 arc classes and 32 unselected link classes. The program runs all of them and uses
no other symmetry.

For an arc a write
- C(a,n): number of closed cyclically nonbacktracking words a_1...a_n with a_1 = a;
- N0(a,n): the same with zero total mark; R(l,h,n): number of such words with a_1 one of the
  12 arcs (6 plaquettes, 2 directions) through the unselected link l and with total mark h;
- Dord(a,r): number of ordered pairs of r-transition paths from a with the same end arc;
- D0(a,r): the same with equal marks as well.

**PROVED (computation, exact integers on Z^4).** `walk ord 23 12` gives C(a,n), n <= 23, and
Dord(a,r), r <= 12, by exact dynamic programming. `walk marked R` gives D0(a,r), r <= R, by
enumerating all 5^r paths, and N0(a,n), n <= 2R, by a meet in the middle join of the forward
paths from a with the forward paths from the reversed arc. `walk hvec 12` enumerates every
closed word of length <= 12 through each unselected link and groups them by mark. Marks are
compared through a fixed 64-bit XOR hash of link ids. Equal marks always give equal keys, so
each marked number printed is an upper bound for the exact count, and an upper bound is all
the proof uses. In hvec the zero mark is recognised exactly (a parity array), and merging two
nonzero marks can only raise a count vector.

Cross-checks (crosscheck.py), all passed:
- Per selected node (sum over its six out-arcs) the counts are the same at all 32 classes:
  C = 4, 168, 1428, 29440, 536620 at n = 4..12 and N0 = 24, 4, 360, 2808, 22008 at n = 6..14.
  These are row 2166's independent Python counts. The marked collision sum at r = 8 is 4809158
  and at r = 6 is 128950, also row 2166's and row 2159's numbers.
- The prefix/suffix identity of rows 2159/2165,
  sum_{a out of v} D(a,r) = 6*5^r + 16 sum_{i=2}^{r-1} (r-i) 5^{r-i-1} C_{2i}(v),
  holds with equality at every node class and every r <= 12 (ordinary) and r <= R (marked).
  The left side comes from path enumeration and the right side from the joins, two different
  data paths. A hash collision would break the equality, so none occurred.
- max_h R(l,h,10) = 232 and max_h R(l,h,12) = 1976 (row 2166's values); zero-mark R at
  n = 6..12 is 48, 8, 720, 5616 at every link class.
- Odd closed counts are zero through n = 23, and bip.py shows that the quotient of G on
  (Z/2)^4 is bipartite, so G is bipartite on every torus with all periods even. Only even
  lengths occur at any length.

New exact per-node values: C at n = 14..22 is 10214792, 201791412, 4074316800, 83958339444,
1759190873352; the ordinary collision sum at r = 12 is 48833590184422 (row 2165 used the cap
219315546593750; row 2166 measured 67346956378918 on the side-six torus); N0 at n = 16, 18 is
184724, 1622976 and (marked 11) at n = 20 is 14039440; the marked collision sums at
r = 9, 10, 11 are 31845214, 224190806, 1670408750. There are two arc types (128 and 64
classes); per arc D0(a,11) is 277767469 or 279669437 against 5^11 = 48828125 identical pairs.

**PROVED (count vectors per mark).** Over all unselected link classes and all nonzero marks h
the vectors (R(l,h,n))_{n<=12} have exactly two maximal elements (178 distinct vectors):
- n = 4: 2, n = 8: 32, n = 10: 144, n = 12: 1210 (marks carrying a flat four-cycle);
- n = 6: 16, n = 8: 16, n = 10: 232, n = 12: 1976.
In particular no mark carries both a four-step and a six-step word (row 2159 proved this by
hand), and the eight-step coefficient of H is 64, not 712. `walk hvec 14` extends both
vectors by n = 14: 10288 and 15456 respectively, still exactly two maximal vectors (946
distinct), and reproduces the zero-mark value 44016 = 2*22008 at every link class.

**PROVED (lifting, periods >= 26).** Midpoints of nodes move L1 distance at most 1 per
transition, and every side of a plaquette is within coordinate distance 1 of its other sides.
(a) A closed word of length n <= 24 on the torus lifts to a closed word on Z^4 (row 2166,
item 6). (b) Two r-transition paths from one arc that end at the same torus arc have lifted end
nodes within coordinate distance 2r of each other; for r <= 12 that is below 26, so the lifted
ends agree. (c) For r <= 11 every complementary link met by the two paths is within coordinate
distance 12 of the head of the start arc, so any two of them differ by at most 24 < 26 in each
coordinate and the projection to the torus is injective on them: the marks agree on the torus
if and only if they agree on Z^4. Hence on every allowed torus the ordinary quantities equal
the Z^4 values for n <= 24, r <= 12, and the marked quantities for n <= 22, r <= 11.

## 3. The three prices with exact finite parts

Notation of row 2165: y = |beta|/4, t_0 >= y/r, rho = (2/3) t_0 (the merge ratio
g(i+j)/(g(i)g(j)) at (1,1)), alpha = 1 - 3(1-rho)/625, w = 25x^2,
T = (1+w+w^2)/(1-alpha w^3), kappa = 2 + (7/10)(1+rho). Row 2165 (checked) takes t_0 = 25/24,
valid for |beta| <= 1: rho = 25/36, kappa = 1147/360. For |beta| <= beta_0 <= 1 one may take
t_0 = 1 + beta_0^2/24, by the same line of row 2165 (y/r <= 1 + beta^2/24); at beta_0 = 4/5
this is row 2169's rho = 154/225, kappa = 7153/2250. Both choices are certified below.

**PROVED (tail bound, the Cauchy-Schwarz split of rows 2159/2165 written per arc).** Let
n = 2r + k, k >= 0. Split a closed word a_1...a_n rooted at a = a_1 into the r transitions
a_1 -> ... -> a_{r+1}, the k transitions a_{r+1} -> ... -> a_{n-r+1} and the r transitions
a_{n-r+1} -> ... -> a_n -> a_1. The three pieces partition the n junctions. In (arc, mark)
space the number of words with a prescribed total mark h, weighted by the visit factors of
the middle junctions, is <u_B, K u_F>, where u_F counts forward r-paths from a, u_B counts
backward r-paths into a (shifted by h in the mark), and K is the weighted k-transition kernel.
|u_F|^2 = D0(a,r), |u_B|^2 = D0(abar,r) by arc reversal (abar is a reversed), and
|K| <= 5^k alpha^{floor(k/6)} by row 2165's six-step kernel (row 2166, item 3, including the
(arc, mark) cover). Hence, for every a and h,
  #words(a,h,n) <= sqrt(D0(a,r) D0(abar,r)) 5^k alpha^{floor(k/6)}
                <= (1/2)(D0(a,r) + D0(abar,r)) 5^k alpha^{floor(k/6)},
and the same with C, Dord when the mark is not prescribed. Only even k occurs, and
sum_{k even} (5x)^k alpha^{floor(k/6)} = T. At k = 0 this is plain Cauchy-Schwarz, which I
also use length by length where no exact count is available.

**PROVED (rootings, as in row 2159 "Pricing a prescribed nonzero mark" and row 2165).** A walk
that is a j-fold power has weight 4x^n/j. At a selected node v it has 2m rooted words starting
with an out-arc of v (m = visits per primitive period); at an unselected link l it has 2i
rooted words among the 12 arcs through l (i = incidences per primitive period).
- S: mass with visit multiplicity at v is 2 sum_{a out of v} C(a,n) x^n; incidence mass at l
  is 2 sum_{a through l} C(a,n) x^n and must be at most 2S.
- Z: zero-mark walks through v cost at most 2 sum_{a out of v} N0(a,n) x^n; through l they
  have even incidence >= 2, so they cost at most sum_{a through l} N0(a,n) x^n.
- H: walks with a prescribed nonzero mark h; pick l in h; odd incidence gives
  mass <= 2 R(l,h,n) x^n.

Definitions used (price.py computes them from the program output, max over all classes):
  S_n = max( max_v 2 sum_out C(a,n), max_l sum_through C(a,n) ),  n < 24,
  DS  = max( max_v sum_out [Dord(a,12)+Dord(abar,12)], max_l sum_through Dord(a,12) ),
  Z_n = the same with N0, n < 2r;  DZ = the same with D0(.,r),
  HC_n = 2 max_l sum_through D0(a,n/2), 12 < n < 2r, n even;  DH = 2 max_l sum_through D0(a,r),
  S(x) = sum_{n<24} S_n x^n + DS x^24 T,
  Z(x) = sum_{n<2r} Z_n x^n + DZ x^{2r} T,
  H(x) = max over the two maximal vectors V of sum_{n<=12} 2 V_n x^n
         + sum_{12<n<2r} HC_n x^n + DH x^{2r} T,
  U = S - 48x^6,  P = Z + UH/(1-2U).
S and Z have the same shape as row 2165's (its 2 D_12 and 2 D are my DS and DZ). In H the
supremum over h of a sum over n is at most the maximum over count vectors of the short part
plus the sum of the suprema of the later terms. The subtraction U = S - 48x^6 is row 2165's:
S_6 = 336 = 2*168 contains the 48 from the twelve cube walks, which have zero mark.

With r = 10 (marked10.out): S_4..S_22 = 8, 336, 2856, 58880, 1073240, 20429584, 403582824,
8148633600, 167916678888, 3518381746704; DS = 97667180368844; Z_6..Z_18 = 48, 8, 720, 5616,
44016, 369448, 3245952; DZ = 448381612; HC_14, HC_16, HC_18 = 3072312, 19236632, 127380856;
DH = 896763224.

## 4. Full rooted KP at |beta| = 4/5

**PROVED (given the cited checked rows 2159/2164 and 2165/2166; new inputs: sections 2-3).**
On every rectangular 4-torus with all periods even and >= 26, every plaquette sign, every
real |beta| <= 4/5, every forest gauge of row 2159 (its one-colour forest, translates and
maximal-tree extensions) and every retained root e,

  sum_{S retained-connected, e in E'(S)} M(S) exp((a+b)|E'(S)|) < a,
  x = 3971/20000,  c = a + b = 493/100000,  b = x^14,  a = c - b > 0,
  pop prices s = rho c, v = c, rho = 154/225.

Proof. Row 2165's final inequality (checked in row 2166, item 7) needs four things: prices
S, Z, H that bound the three walk masses with the visit factors kept; 2U < 1; P + b < P_0 = c;
and r(beta) exp(kappa P_0) <= x. The first is section 3. The other three are exact rational
comparisons (certify_all.py, Fractions throughout): at x = 3971/20000, rho = 154/225,
  T = 66.9442..., S = 0.15169837..., Z = 0.00333125..., H = 0.00754784...,
  U = 0.14875761..., P = 0.00492958... < 0.00493 - x^14,   2U = 0.2975... < 1,
  r(4/5) <= 0.194871275760 < 0.195462381673 <= x exp(-kappa P_0)
(Bessel series with a geometric tail for r; degree-7 alternating truncation for the
exponential). r is increasing in |beta| (row 2165), M is sign-blind (row 2166, item 1). QED.

The same certificate passes with row 2165's own checked constants rho = 25/36,
kappa = 1147/360 (valid for |beta| <= 1): x = 3971/20000, c = 494/100000 gives
P = 0.00493145... and x exp(-kappa c) >= 0.195449409 > r(4/5). So the 4/5 statement does not
depend on anything in row 2169.

Margin: 5.9e-4 in the fugacity (0.3 percent). The old K3 comparison is reversed because
Z(0.19855) = 0.003331 against row 2169's 0.0081 at the same x.

## 5. Beyond 4/5: the endpoint of these prices

Same proof with r = 11 (marked11.out: Z_20 = 28078880, DZ = 3340817500, HC_16, HC_18,
HC_20 = 19236632, 127380856, 896763224, DH = 6681635000) and the n <= 14 count vectors
(hvec14.out). All lifting conditions of section 2 hold at r = 11.

**PROVED (same dependencies as section 4).** Full rooted KP for M(S), same tori, signs and
forest gauges, for every real |beta| <= 80361/100000:
  x = 1987/10000, c = a + b = 4773/1000000, b = x^14, a = c - b,
  t_0 = 1 + beta_0^2/24 at beta_0 = 80361/100000, rho = (2/3) t_0 = 0.684605...,
  kappa = 2 + (7/10)(1+rho) = 3.179223..., s = rho c, v = c.
Exact values (certify_all.py, cert_endpoint.out): T = 74.3529..., S = 0.16414696...,
Z = 0.00316394..., H = 0.00676264..., U = 0.16119283..., P = 0.00477266... < c - x^14,
2U = 0.3224 < 1, r(beta_0) <= 0.195705830482 < 0.195707601244 <= x exp(-kappa c).
At 4/5 the same prices leave the larger margin 8.4e-4 (cert_45_r11.out).

**ARGUED (floating-point scan, endpoint.py).** For these displayed prices the optimum over x is
near x = 0.1987 and the largest passing coupling is about 0.803618; at 80362/100000 the
certificate with the same x and c fails. I did not bracket the optimum in exact arithmetic.

Where the remaining slack is, at x = 0.1987:
- Z = 0.003164: the cube term 48x^6 is 0.002954; the zero-mark tail from length 22 is 0.00009.
- UH/(1-2U) = 0.001609: U = 0.161, of which the finite part (n <= 22) is 0.060 and the
  Cauchy-Schwarz tail DS x^24 T is 0.104; H = 0.00676, of which 4x^4 is 0.00623.
- **OPEN (improvement, not needed for 4/5).** The ordinary tail starts at length 24 because
  longer closed words can wind around a period of 26. Starting it at 2l > 24 needs a count of
  winding words and winding collisions (row 2169 proposes a tilt bound for this; unchecked,
  not used here). By the estimate in section 1 the whole method stops near 0.812, so this is
  worth at most about 0.008 in beta.

## 6. Status of each statement

- PROVED here (author only, no independent check yet): the exact counts of section 2 as upper
  bounds (walk.cpp), the lifting statement, the per-arc tail bound and the price definitions of
  section 3, the rational certificates of sections 4 and 5.
- CITED, checked by the named rows and not re-derived here: |H(S)| <= M(S) and the forest
  identity (2159/2164, 2166 item 1); visit factors and merge ratio (2166 item 2); the six-step
  kernel and its norm on the (arc, mark) cover (2166 item 3); the block price
  P = Z + UH/(1-2U), cube removal and rho per acquired block (2166 item 4); the final KP
  inequality with kappa (2166 item 7); E'_s <= 7F/10, E'_u <= F (2159 (1), 2164). Row 2166
  itself cites rows 2116-2119 for the singlet projector and the slot factorials.
- Used from row 2169 only: t_0 = 1 + beta_0^2/24 in place of 25/24. It is one line from row
  2165's own inequality y/r <= 1 + beta^2/24, and section 4 also certifies 4/5 without it.
- Not done: no Lean replay; no second implementation of the r = 9, 10, 11 collision counts
  beyond the prefix/suffix identity (which ties them to the join counts, and through
  n <= 14, r <= 8 to row 2166's independent Python values); the optimum bracket of section 5.
- No K1: nothing here bounds the actual activities from below. No K3 on the method at 4/5:
  section 1. Row 2169's K3 stands for its own price and is repaired by replacing the cap
  2 D x^16 T (and 4 D x^16 T in H) with exact zero-mark and per-mark counts and a collision
  tail from length 20 or 22.
- Scope limits are those of row 2166 item 9: periods >= 26 and even, real beta, forest
  gauges; a majorant statement; no continuum or mass-gap claim.

RESULT: new endpoint |beta| <= 80361/100000 = 0.80361 for full rooted KP of M(S) (bare Wilson SU(2), every even rectangular 4-torus with periods >= 26, every sign, row 2159's forest gauges); WALK-4/5 is PROVED (a = 493/100000 - x^14, b = x^14, x = 3971/20000, margin 5.9e-4; also with row 2165's checked constants), not refuted (no K1), and the method is not killed at 4/5 (row 2169's K3 was a cap, repaired by exact zero-mark counts to length 20 and marked collisions at r = 10, 11); first unproved step: none inside the 4/5 proof, which rests on the checked rows 2159/2164 and 2165/2166 plus this note's author-run exact counts (walk.cpp, not yet independently replayed); beyond 0.8036 the first open step is the ordinary collision tail past length 24 (winding), and the block method itself stops near 0.812 (estimate).
