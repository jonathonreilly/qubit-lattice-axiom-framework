# Check of library/gap-strong-cluster-astra62.md (row 1886)

Checker: Claude Opus 5.5 (this session). Source: lane branch HEAD 563f6efd4.
Status: complete.

## Plan

1. Read the note in full and the code in ym4d-strong-cluster/.
2. List every PROVED item.
3. For each: redo the finite exact numbers with exact rational arithmetic.
   Check each inequality chain step by step.
4. Check the divergence arguments: what diverges, on which tori, and why.
5. Check the conditional 1/125 claim and the U(1), 5D SU(2), K7 readings.
6. Run check.py (python3 -I, nice) and say whether it tests a load-bearing step.
7. Give a verdict per item, then a final VERDICT line.

## Findings

### F0. Replay of the supplied code

`ym4d-strong-cluster/check.py` ran with `nice -n 10 python3 -I -B`, path passed as an argument, from outside the
folder. All five checks print "passed". It took 0.12 s and about 18 MB. It re-tests contact counts and rational
inequalities. It does not test the small-support classification, the discovery-row maximization over all D, the
divergence logic, or the Bessel bounds. So it tests some load-bearing numbers, not the load-bearing arguments.
I wrote my own scripts below (different data structures) and did not reuse its functions.

### F1. Independent replays (exact arithmetic; scripts kept in my scratch area, outside the repo)

Three scripts, written from scratch, run with `nice -n 10 python3 -I`:

- `geom.py`, `pairs.py`: build cubes, cuboids and pairs as explicit plaquette sets. Links come from plaquettes.
  Order uses doubled centres. All counts are exact enumerations, not formulas.
- `supports.py`: exhaustive decision tree over the faces at each processed link, from a fixed root plaquette in
  Z^4. Mode `all`: every used link has degree at least two. Mode `reg`: degree exactly two. Pruning uses the size
  budget, a deficient-link bound, and the slab bounds F >= 4L+2 and F >= 2(sum of spans). I re-derived the slab
  bounds by hand (F6). So this check is independent of the note's case analysis, not of the slab lemma.
- `rat.py`: every threshold comparison with `fractions.Fraction`. Upper bounds for sinh, cosh-1 and e^x come from
  dominating geometric tails. Odd moments use pi > 25/8. All 100 comparisons pass.

Results that the note uses:

| Quantity | Note | Replay |
|---|---|---|
| Link contacts C-C, C-R, R-C, R-R (4D) | 79, 366, 122, 538 | 79, 366, 122, 538 |
| Strict predecessors | 39, 183, 61, 268 | 39, 183, 61, 268 |
| 5D cube-cube link contacts | 187 | 187 |
| Cubes touching a pair: D straight, D bent, E | 122, 114, 134 and 132 | K_D in {114,122}, K_E in {132,134} |
| D and E objects touching a cube | >= 1026, >= 3960 | 1050, 3972 |
| Earlier D, E at a cube root (median rule) | >= 513, >= 1980 | 525, 1986; no ties |
| Earlier cubes at a D, E root | >= 57, >= 66 | min 57, min 66 |
| Distinct supports of touching D, E | yes | yes |
| Face gas: cube face neighbours, shells at a cube | 19, 264 | 19, 264 |
| Earlier: cubes and shells at a cube root | 9, 132 | 9, 132 |
| Cubes face-touching a shell | 32, 28 | 32, 28 |
| Shells touching a shell | >= 210 | >= 396 |
| Shell root: earlier cubes, earlier shells | >= 14, >= 42 | >= 14, >= 187 |
| 5D: 31, 52/48, 732, >= 600 | as stated | 31; 52, 48; 732; >= 1148 |
| Supports with min degree 2, F <= 11, through a plaquette | 6, 10, 11 only; 4, 60, 66 | {6: 4, 10: 60, 11: 66} |
| Regular sheets through a plaquette, F <= 16 | K_F/3: 4, 60, <=666667, <=23333334, <=733333334 | 4, 60, 80, 1092, 2728 |
| Slice-count formula K_12, K_14, K_16 | < 2e6, 7e7, 2.2e9 | 1873420, 66998876, 2106891968 |

The exhaustive enumeration confirms the complete list through eleven faces. All 60 ten-face supports are regular.
The regular-sheet counts at 12, 14 and 16 (the size-16 run took 303 s, 19 MB) sit far below the slice bounds. So the table K_F is a valid, loose upper bound.

### F2. Hamilton-path necessary condition (note, "A necessary condition"): HOLDS

Penrose's partition gives phi(G) = (-1)^(n-1) times the number of Penrose trees. A Hamilton path from the root has
singleton levels. So no same-level edge and no second edge to the next level can be added. It is a Penrose tree
with an empty interval. Hence |phi| >= number of Hamilton paths from the root. Labelled occurrences allow repeats,
and M counts the polymer itself (79 = 1 + 18 + 60). Summing paths over orderings cancels 1/(n-1)!. So the rooted
order-n term is at least (M^(n-1) 1)_i, and Mv >= v gives terms bounded below. The unrooted log carries 1/n, so it
diverges like the harmonic series. On a finite torus each order is a finite sum. So "diverges" means: the sum of
absolute values of the cluster-expansion terms of log Z, at these activities, is +infinity. The partition
polynomial is finite. The note says this.

The KP-failure lemma also holds. KP gives a_X >= sum |z_Y| e^(a_Y) >= e sum |z_Y| a_Y. Self-incompatibility makes
every a_X > 0. On a finite torus a minimizer of a_X / v exists. Then Mv > v/e is a contradiction. The test uses the
standard form sum |z_Y| e^(a_Y) <= a_X. Variants with an extra e^(d(Y)) are stronger, so they fail too.
163/60 > 19/7 (1141 > 1140) gives 7/19 > 1/e.

### F3. Cubes and cuboids, t >= 3/8 and the cuboid-only remark: HOLDS

Link sets: every link of a 1x1x1 or 2x1x1 box lies on its boundary, so incompatibility is "closed boxes share a
link". The counts and the predecessor matrix are confirmed (F1). Sphere activities: h = sum_{j>=1} (j+1) r_j chi_j
with r_j = I_{j+1}/I_1. I re-derived this from int e^{bx} chi_n dU = 2(n+1) I_{n+1}(b)/b. Each face in two faces per
link gives one label and d_j^2 r_j^F, so c >= 4t^6 and s >= 4t^10. t = I_2/I_1 = <x>_b, and dt/db = Var(x) > 0.
So lower bounds at b_0 hold for all b >= b_0. The Bessel bounds follow from R_n = b/(2(n+1) + b R_{n+1}) and
R_{n+1} >= 0. The rows at t = 3/8 with v = (15,23), the cuboid-only bound at t = 5/11, and t > 5/11 at b = 107/50
all pass exactly (rat.py). The cuboid-only statement is about a hypothetical regrouping. It is correctly scoped.

### F4. Finite-box test with earlier neighbours (large-volume divergence): HOLDS

Each step checks:
1. If the absolute series of the full gas converges on the torus, it converges for any finite subfamily D with
   activities -w, 0 < w <= |z| (domination). The series in lambda has radius >= 1 and converges absolutely at
   lambda = 1. So exp(series) = Q_D(-lambda w) on [0,1], and Q_D > 0. Every term has sign -1 (Penrose sign times
   (-1)^n).
2. Deletion gives p_D(v) = w_v Q_{D-N[v]}/Q_{D-v} in (0,1). -log(1-p_D(v)) is the sum of |terms| of clusters that
   use v. So p_D(v) increases with D.
3. Q_{D-N[v]}/Q_{D-v} is a product of 1/(1-p) >= e^p over earlier neighbours, deleted in decreasing order. At each
   deletion the strict past of u is still present. Monotonicity and induction give G_{h+1} = exp(L G_h).
4. exp(x) >= ex gives G_h >= (e rho)^h v/max v. The exact amplification checks pass: 3e/8 > 1 + 1/64,
   (1+1/64)^64 >= 2; e(371/1000) > 1 + 1/128, (1+1/128)^128 >= 2.
5. The midpoint rule: all K values are even (114, 122, 132, 134; 28, 32). A pair's position lies strictly between
   its two middle touching cubes. A touching cube cannot tie with it. Point inversion through a cube centre maps
   the lattice to itself and reverses order about that centre. So exactly half of the touching objects precede.
   The replay finds no ties and the stated predecessor counts (F1).
6. Embedding: supports fit a box of side two, contacts move centres by at most two per coordinate, and 512 (or 768)
   steps stay inside a box of side below 4096. No wrap-around contact can occur inside such a box.

Meaning and family. For 4D SU(2) Wilson with b >= 3/2 the result is: on every four-dimensional torus whose four
periods are all at least 4096 (any rectangular shape), the absolute Mayer series of log Z for the elementary
link-connected polymer gas is +infinity. It is a finite-volume statement on each such torus, not only a limit. It
says nothing about log Z itself, about the gap, or about a regrouped gas. The proof uses only three species with
lower bounds on their activities, so it also holds for every b >= 3/2 (t increases with b).

### F5. Pairs of cubes: KP from 4/3, large tori from 3/2, periods >= 10 from 20/13: HOLDS

E activity: with the common link fixed, each cube integral is gauge invariant at an endpoint, hence constant. So
z_E = c^2 > 0. D is a regular ten-face sphere (straight and bent); I checked that every link has degree two. The
mod-two argument for distinct supports is correct: a nonzero 3-cycle needs at least seven unit cubes, also on a
torus with periods >= 10. The replay confirms distinct supports. The bounds "at least 9 K_T objects of type D and
30 K_T of type E" and the double count 9 x 114 = 1026, 30 x 132 = 3960 are valid lower bounds (actual 1050, 3972).
All three row tests pass exactly at 4/3, 20/13 and 3/2. The predecessor rows (39c, 513s, 1980c^2), (57c,0,0),
(66c,0,0) hold. The 20/13 statement holds on every torus with all periods >= 10. The 3/2 statement holds on every
torus with all periods >= 4096.

### F6. Face-cumulant gas: exactness, forest cancellation, walls at 7/4, 2 and 21/10: HOLDS

- Exactness. z_S is the joint Haar moment of (h_p), p in S. Moment-cumulant inversion gives z_S = sum_pi prod k(B).
  Summing over S gives Z as a hard-core gas of face-disjoint sets. Two blocks may share links. Correct.
- Forest joins. Let S = S1 + S2 with common links forming a forest F. For gauge-invariant f (the S1 product with
  arbitrary sources), E[f | U_F] is constant: gauge U_F to the identity; the private links of S1 absorb the gauge
  by Haar invariance. Then E[fg] = E[f] E[g] for all sources, the log splits, and the mixed coefficient k(S) is
  zero. A multi-sheet forest union is a forest join of (earlier sheets) + (last sheet). So all forest joins cancel.
- k(S) = z_S on a regular connected sheet: a proper nonempty face subset has a singly incident link (else it is
  closed under adjacency), so every nontrivial partition contains a zero moment. Correct.
- Nonzero k(S) is link-connected and has no singly incident link: a face with a private link is Haar-independent
  of the rest and has mean zero. Correct. So the slab lemma and the classification apply to the face gas.
- Counts 19, 264, 32, 28, >= 210, and predecessors 9, 132, >= 14, >= 42 are confirmed (F1).
- Exact rows at 7/4 (KP), t^2 >= 1/5 (paths) and b = 2 (predecessors) pass. bR_3 >= b^2/(8+b^2/10) gives 10/21 at
  b = 2, t >= 68/157; (68/157)^3 > 13/160 holds by 50309120 > 50308609.
Meaning: for b >= 2 the absolute Mayer series of the face-cumulant gas is +infinity on every torus with all periods
>= 4096; for b >= 21/10 on every torus with all periods >= 10. KP of the standard form fails from 7/4.

### F7. Full bare polymer estimate, KP at b <= 1/6: HOLDS

- Split h = o + v. Both have Haar mean zero. |o| <= s|x| by convexity of sinh, |v| <= u since 1 <= c_0 <= cosh b.
  The centre flip U_l -> -U_l forces an even number of o-faces at each link. Correct.
- Peeling. Integrate links in processing order. At link l the remaining faces through l are exactly those found
  there (plus the root at the first link). Hölder and Haar invariance give s^j M_j u^k, uniformly in the other
  links. Correct.
- Kraft sum. Sum D = 3F+1 because a face is "known" at its three later links, the root at all four. With weights
  A^D X^j Y^k M_j the ratio integral/weight is (X/A) q^F or (Y/A) q^F after the improved root row. Correct.
- Rows. I computed every row, not only the three named ones (rat.py). 4D, A=33/40, X=3/7, Y=3/80, upper moments
  from pi > 25/8: odd parity D=1..5: 0.9944, 0.5939, 0.3391, 0.1758, 0.0699; even D=2..6: 0.9933, 0.7073, 0.5199,
  0.3965, 0.3153; D=1 even (empty forbidden) 0.6078; odd root first row 0.6004. The maxima are where the note says.
  All are below the stated caps.
- s <= 36/215 and u <= 6/431 are the exact geometric-tail bounds at 1/6. q < 23/33, C < 4/11, (23/33)^12 < 1/75,
  e^(101/100) < 14/5, and q e^l < 1 all pass exactly.
- Small supports. The classification through eleven faces holds (F1 enumeration and the hand proof, which I
  re-read: slice graphs have min degree two, so at least four edges and never five; each end needs a face;
  span L costs 4L+2; the unit 4-cube and span-two cases are as stated). Five distinct faces of a <= 11-face set
  are Haar-independent because every nonempty subset has a singly incident link. Bounds H_b <= 2/11,
  int|h| < b/2, 720 (14/5) 66^-5 and 24 (14/5) 5 24^-6 pass. Total KP load per root face < 1/12.
Verdict for the estimate itself: HOLDS on every 4D torus with periods >= 10, centre signs allowed.

### F8. Transfer gap 1/300 and neutral purity > 457/625 through b = 1/6: HOLDS (given the cited transfer identity)

The rooted KP bound summed over roots gives a marked log sum <= C x (6Vm) with C < 4/11. The time cover works:
a cluster of total size < 4m misses a slab mod m, so it lifts injectively. Tails cost e^(-4 eta m) = e^(-m/300).
Then 0 <= g(m;B) <= (48/11) V m e^(-m/300). Positivity of T makes (lambda_i/lambda_0)^m <= e^g - 1. Letting
m -> infinity at fixed B gives lambda_1/lambda_0 <= e^(-1/300). Purity: I read `lean/gapchain/GapChain/Purity.lean`
lines 25-29. Purity is tr(P0 T^(2u)) / tr(P0 T^u)^2 with u = side/512 and P0 the average of the eight centre
translations. The Perron vector is centre invariant, so purity >= e^(-2g). With V = (512m)^3, 2g < 2^31 m^4
e^(-m/300) (96/11 < 16). It decreases for m > 1200. At m = 2^15 it is below 2^-18 < 1/4 < log(4/3) < log(625/457).
All checks pass. The note states that this is at a fixed bare coupling, not on the calibrated trajectory.

### F9. Regular sheets at b <= 3/5 (54/1000) and b <= 4/7 (13/500): HOLDS WITH CORRECTION

- Activity: one common label by Schur; the split complex is a connected closed surface, chi <= 2, so
  |z_S| <= sum_j (j+1)^2 r_j^F <= (401/100) t^F for F >= 6, b/6 <= 1/10. The geometric bound passes exactly.
- Parity: a regular sheet is a mod-two 2-cycle. It is a sum of cube boundaries (six faces each), so F is even. The
  enumeration finds only even sizes.
- Slice count: I re-derived V_k = boundary(H_0 + ... + H_k) mod two from the cycle condition at horizontal links.
  The vertical-link condition follows from boundary^2 = 0. The 4-cube cycle space has 2^7 elements (rank of the
  cube-boundary map is 8 - 1). Placements 4(L+1)^4, 36 and 108 square positions, the empty / cube-boundary cases and
  the seven even level subsets are correct. My own evaluation of the formula gives 1873420, 66998876, 2106891968
  (F1). Exact enumeration gives far fewer sheets (F1). The bounds hold.
- Tail: the cited C5 bounds sum 5^(1-F) <= 1 per root face. The adjacent-pair version (sum 5^(2-F) <= 1 with both
  faces known) is not C5 as printed. It follows from the same Kraft lemma K2: start the decoder with both faces
  discovered; the shared link has D = 2 and closes for free; every other face is found once at D = 1. So it holds.
- Correction C2. The tail bound "(401/100)(1/5 + 12/25)(5t)^18 e^(18 l*)" bounds a sum over all F >= 18 by its
  F = 18 term. This is valid only because the Kraft weights sum to at most one and 5 t e^(l*) < 1, so the supremum
  of (5 t e^(l*))^F sits at F = 18. The note does not state this condition. It holds: 5 t e^(l*) < 0.79 at 3/5 and
  < 0.85 at 13/20 (exact check). Add the sentence.
- Numbers: short cost 0.01675 < 17/1000, tail 0.03442 < 37/1000 at 3/5; total 0.02474 < 13/500 at 4/7; t <= 4/27
  and t <= 17/120 from the Bessel upper bound. The F = 10 entries "7", "4", "13" in the three lists are loose upper
  bounds (true values about 1.04, 0.64, 1.98). They are valid.

### F10. Forest-split unions and the three-disc family at b <= 4/7: HOLDS

Factorization: the last sheet's private links integrate to a gauge-invariant function of the forest, hence a
constant equal to its isolated activity. Induction gives z_S = product of sheet activities. Tree sum: with node
weight |z_Y| e^((a+eta)|Y|), a = 1/36, the test sum_{Y ~ X} |z_Y| e^((2a+eta)|Y|) <= (13/500)|X| < a|X| gives the
tree bound e^(a|X|). So sum over unions touching T of |z_S| e^((a+eta)|S|) <= 13|T|/500. This is the weight the
a = 1/36 KP needs (polymer weight e^((a+eta)|S|), budget a|T|). The note's bookkeeping is consistent. The three-disc
integral: each five-face disc has coefficients d_j r_j^5, so |z| <= ||h||_inf ||f||_2^2 <= ||h||_inf (401/100) t^10.
180 pairs per link and e^(11 l*) < 2 give < |T|/50000. The open estimate and 13/500 + 1/50000 + 1/800 < 1/36 are
correct. The open estimate is correctly labelled open.

### F11. Face-cumulant budget to 13/20 and the conditional 1/125 claim

- Regular sheets at b <= 13/20: t < 4/25 (exact). Through-plaquette counts are K_F/3 by the double count
  (2F links, six faces and four links per site); the replay confirms 4 = 12/3 and 60 = 180/3. Short sum < 64/10000,
  tail < 406/10000, total < 47/1000. **HOLDS** (with C2 above).
- Eleven-face family: a nontrivial partition of 11 faces into nonzero blocks needs two blocks of at least six
  faces, so k = z. 66 per plaquette (replay: 66). Cost < 1/100000. **HOLDS.**
- "All forest joins cancel": **HOLDS** (F6).
- Conditional: if sup_p sum over the remaining S (all have F >= 12, by the replayed classification) of
  |k(S)| e^(l*|S|) <= 1/125, then 47/1000 + 1/100000 + 1/125 < 1/18. KP with a = 1/18 holds in the face gas. Nonzero
  k(S) obey the four-faces-per-slab bound, so the time cover works, and lifted cumulants equal the originals for
  sets that do not wrap. The gap 4/1800 = 1/450 and the purity bound follow as in F8. **HOLDS WITH CORRECTION C1:**
  the note states the open bound "at b = 13/20". The regular and eleven-face charges are uniform for 0 < b <= 13/20
  (t and e^b increase with b). The remaining cumulants are not shown monotone in b. To give the whole range up to
  the edge 0.65, the hypothesis must hold at every b in (0, 13/20]. As written it gives the gap and purity at
  b = 13/20 only (and at any b where the bound is separately proved).

### F12. Fundamental-label majorant: HOLDS (as scoped)

The quaternion moment formula, the pairing coefficient 1/(m+1)!, the corner count V' <= 4F/3 and the Catalan
factors 1, 2, 5 are correct. The forced limits 5A^6 <= 1 and 5AX <= 1 give A^3 X <= 5^(-4/3) and t^3 <= 1/1250.
t >= 12/97 at b = 1/2. This rules out only that weight family. The note says so.

### F13. U(1): HOLDS

M_j(circle) = (j+2) M_j(SU2)/2: I checked j = 1..6 by direct integrals. (3/2) sinh(1/9) <= 36/215 and
cosh(1/9) - 1 <= 6/431 exactly, so the 4D rows and q carry over, including the odd root. Short-support bound
int|h| < 1/12 and the cube bound pass. The centre flip -1 is in U(1), so the parity rule holds. The converse:
t_U >= b/(2 + b^2/4) = 4/9 at b = 1 and 158 (4/9)^6 > 1. The face-gas wall at 6/5 passes. Remark: the purity card is
SU(2)-specific. For U(1), "neutral" must mean invariance under all centre translations. The Perron vector is
invariant, so the bound holds for that projector.

### F14. Five-dimensional SU(2): HOLDS

All 5D rows D = 1..8, both parities, are below one (max 0.9168 at D = 1, odd). The odd-root first row is below one,
so C = (X+Y)/A = 13/30. q <= 1/2, e^(6l) < 14/5, load 8 (13/30) 2^-6 (14/5) < 1/6. Gap 4 eta = 1/300. Purity:
2g < 2^41 m^5 e^(-m/300), tiny at m = 2^16. Converse 748 (12/35)^6 > 1 with 187 contacts (replayed). Face-gas
counts 31, 52, 48, 732, >= 600 (replay >= 1148) and the rows at t^2 >= 1/6, b = 15/8 pass.

### F15. K7: HOLDS

The ladder README defines the weight exp(beta_F x + beta_A (4x^2 - 1)/3), so alpha = 4 beta_A/3. Nonnegative
character coefficients follow as stated. r_1 = E_nu[y tanh(by)] with nu ~ cosh(by) e^(alpha y^2) rho(y); its
alpha-derivative is a covariance of two increasing functions, so positive. Replacing e^(alpha y^2) by 1 + alpha y^2
lowers r_1 by likelihood-ratio order. Z'' = Z - 3Z'/b (the 4D radial equation for I_1(b)/b) and
Z''' = (1 + 12/b^2) Z' - 3Z/b are correct. The two tilt inequalities pass exactly. The positive region:
e^(2/109) - 1 <= 1/54 (tight; needs the cubic Taylor term), rows, q = 1/2, C = 3/16, load < 1/6, gap 1/6.

### F16. Anisotropic control example: HOLDS

With zero temporal coupling the transfer is |psi><psi|, rank one, purity one. A single spatial cube has
activity >= 4 t(b)^6 > 1 for large b. Repeated copies alone make the absolute log diverge (sum c^n/n). The spectator
factor is exact.

## Summary of verdicts

| Item labelled PROVED | Verdict |
|---|---|
| Hamilton-path necessary condition; KP-failure lemma | HOLDS |
| Cube/cuboid divergence at t >= 3/8; cuboid-only remark | HOLDS |
| Finite-box predecessor test | HOLDS |
| Link gas: KP fails from 4/3; absolute series diverges from 3/2 (all periods >= 4096) and from 20/13 (all periods >= 10) | HOLDS |
| Face-cumulant gas exact; forest joins cancel; KP fails from 7/4; divergence from 2 (>= 4096) and 21/10 (>= 10) | HOLDS |
| Full bare polymer KP at b <= 1/6, all sizes, centre signs | HOLDS |
| Gap >= 1/300 and purity > 457/625 on (512m)^3, m >= 2^15 | HOLDS (given the cited transfer identity, as labelled) |
| Small-support list through eleven faces | HOLDS (exhaustive replay) |
| Regular sheets at 3/5 and 4/7 | HOLDS WITH CORRECTION C2 (state 5 t e^(l*) < 1 for the tail) |
| Forest-split unions and three-disc family at 4/7 | HOLDS |
| Face budget at 13/20: regular sheets, eleven-face branches | HOLDS (with C2) |
| Conditional: 1/125 per plaquette from twelve faces gives edge 0.65 | HOLDS WITH CORRECTION C1 (hypothesis needed at every b <= 13/20) |
| Fundamental-label majorant obstruction | HOLDS (scoped to that certificate) |
| U(1) positive region b <= 1/9 and walls at 1 and 6/5 | HOLDS |
| 5D SU(2) positive region b <= 1/16 and walls at 3/2 and 15/8 | HOLDS |
| K7 walls and positive region | HOLDS |
| Anisotropic control example | HOLDS |

Not checked here: the CITED edges (0.50212..., 219/500), the CITED Sussman-Alpoge lines, and the GUESSED series
radius. They are not PROVED claims of this note. No Lean run exists for this note. The note's own replay and mine
are scripts, so the proof status rests on the hand arguments, which I checked line by line.

VERDICT: HOLDS WITH CORRECTIONS - every PROVED step and number checks out by hand and by independent exact replay; the only corrections are that the conditional 1/125 bound must be assumed at every b <= 13/20 to give the 0.65 edge, and the regular-sheet tail needs the unstated (true) condition 5 t e^(l*) < 1.
