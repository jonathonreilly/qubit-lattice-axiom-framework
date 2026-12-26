# FINISH row 2147: the signed site-dilution bound (VD) at beta = 1

Worker: Claude Fable (lead subagent). Research text, no audit or status grant. Files: `ym4d-vd-fable/gap-vd-fable-2147.md` (this note), scripts in `ym4d-vd-fable/chk11/`.

Credit. The mechanism (VD), its passage to the cubic seed and its first tests are row 2144 (Codex, `library/gap-panel-astra62.md`). The falsifier and the rank 13-19 census are row 2146 (Codex, `library/gap-dilution-check-astra62.md`). The Lean consumer chain (`ym4d-term/GapChain/CubicSeed.lean`, line 154) is the release of Ethan Sussman and Levent Alpoge, with Claude and Codex. I read rows 2144 and 2146 in full and `CubicSeed.lean` lines 1-200. I did not re-derive their censuses.

Labels: PROVED, CITED, ARGUED, GUESSED.

## 0. Written before any computation

### 0.1 Mechanism (one paragraph)

GUESSED. The mechanism I try is a hard-core gas in SITE variables. For a site set g let zeta(g) be the vertex-connected part of the normalised partition function: Z(P(Y)) = sum over families of pairwise disjoint site sets g_1..g_n inside Y of prod zeta(g_i). Then zeta(g) is the signed sum of all Haar moments E prod_{p in S} (w_p - 1) over face sets S with vertex support exactly g, and zeta does not depend on Y. The logarithm is the usual cluster series of this gas, and D(X) is the sum of the clusters with vertex union exactly X. If the rooted sum of |zeta(g)| R^|g| e^(a|g|) over g containing a fixed site is at most a for some R > 1, then the absolute bound sum_{X contains 0, |X| = k} |D(X)| <= C rho^k holds with rho = 1/R. For thick sets the hope is that zeta(g) is small because all face sets with the same vertex support are summed with their signs before any absolute value, and because a thick set has few embeddings per site. This is not one of the ruled-out exterior-uniform methods: every link is integrated against Haar measure, no exterior configuration is fixed, no bound is taken uniformly in complementary links, and the activity of g is an exact number that depends on g alone. The known danger is entropy: for thin (surface-like) sets the vertex support fixes the face set, there is no cancellation, and the method needs the number of closed surface supports per site to grow slower than 1/r_1 = 4.16 per site.

### 0.2 Normalisations (fixed first)

CITED (row 2146, re-checked by script below where stated). Haar on SU(2) is the uniform unit quaternion; second moment of a coordinate 1/4, tenth 21/512. w(U) = exp(beta tr(U)/2)/H, H = 2 I_1(beta)/beta. r_k = I_{k+1}(beta)/I_1(beta). One cube: D = log(1 + sum_{n>=1} (n+1)^2 r_n^6) = 4 r_1^6 + higher.

### 0.3 Falsifier criteria (fixed before computing)

F1. A certified lower bound on |a_k(V)|/|V| at beta = 1 for a sequence of ranks that forces limsup of the k-th root above a claimed rho kills that rho. A certified rate >= 1 refutes the route (K1).
F2. Finite-rank form. For a named family G of geometries at rank k in {20, 24} I compute the family subtotal S_k(G) per site with rational intervals. A subtotal is NOT the full signed coefficient. It can kill a claimed rho only if the family is the complete census at that rank. Otherwise I report it as "family subtotal" and the effective rate (S_k / a_{k-4})^(1/4) as a guide.
F3. Entropy form. If an exactly enumerated family has subtotals S_{4j+4} = N_j d_j with N_j counted exactly and the ratio N_{j+1} d_{j+1} / (N_j d_j) is certified above 1 for the largest two j computed, I report "entropy danger" for that family; if all terms of the family have one sign and the family is closed under the census, that is K1.
F4. Control: the same numbers at beta = 7/10 must be smaller than at 1. If the control is larger, the code is wrong.
F5. The enumeration must reproduce row 2144/2146's exact multiplicities 4 (one cube), 36 (two cubes), 420 (three-cube chains) per site. If not, the code is wrong and no number from it is reported.

## 1. Falsifier results (computed after section 0)

Scripts: `ym4d-vd-fable/chk11/chain_d.py` (output `chain_d.out`), `ym4d-vd-fable/chk11/chains_count.py` (output `chains_count.out`). Run with `python3 -I -B`. Rational and integer arithmetic only, outward rounding on a 10^-140 grid, Bessel series tails, atanh series with remainder for logarithms. No Lean was written in this row. These are external exact computations by one author with one program each; they are not kernel-checked and not independently reviewed.

### 1.1 Chain differences d_j (row 2146's transfer operator)

ARGUED (rational enclosures; the truncation error term is row 2146's operator bound, which I use and did not re-prove). d_j is the site difference of a chain of j-1 cubes (j complete square columns), rank 4j.

| j | rank 4j | d_j at beta = 1 | d_j at beta = 7/10 |
|---:|---:|---:|---:|
| 2 | 8 | 7.67859406e-04 | 1.01888920e-04 |
| 3 | 12 | 2.26444076e-06 | 8.30595241e-08 |
| 4 | 16 | 6.67563490e-09 | 6.77067820e-11 |
| 5 | 20 | 1.96799372e-11 | 5.51918421e-14 |
| 6 | 24 | 5.80169429e-14 | 4.49901671e-17 |
| 7 | 28 | 1.71035386e-16 | 3.66741725e-20 |

Each enclosure has lower and upper endpoints that agree to all digits shown. Agreement with rows 2144/2146: 4 d_2 = 3.07144e-3 (their rank 8), 36 d_3 = 8.1520e-5 (rank 12), 420 d_4 = 2.8038e-6 (their chain part of rank 16), 192 d_5 = 3.779e-9 (their rank-19 part). r_1(1) = 0.240193723870, r_1(7/10) = 0.171533044266. The ratio d_{j+1}/d_j is 0.002948 at 1 and 0.000815 at 7/10.

### 1.2 Exact count of simple cube chains

PROVED by enumeration (integers; one program). A simple chain of m cubes is a site set X in Z^4 that is the union of unit 3-cubes c_1..c_m, consecutive cubes share a square, consecutive seams are distinct, |X| = 4m+4, X has exactly 5m+1 induced plaquettes and exactly m complete 3-cubes. Translation classes (equal to the count per site on a torus with periods above the diameter):

| m cubes | rank 4m+4 | classes per site |
|---:|---:|---:|
| 1 | 8 | 4 |
| 2 | 12 | 36 |
| 3 | 16 | 420 |
| 4 | 20 | 4380 |
| 5 | 24 | 41436 |

F5 passes: 4, 36 and 420 are rows 2144/2146's multiplicities. The program also found 24 three-cube sets with a repeated seam; these are row 2144's books (6 * C(4,3) = 24). Sets with a repeated seam (600 at m = 4, 5112 at m = 5) are not in the family and are not priced here.

ARGUED: D(X) = d_{m+1} for every simple chain. Reason (row 2146's three-cube argument, extended): each new cube adds four new sites, so it meets the older cubes only inside its seam square. Each seam square shares at most two of its four links with other seams, so it keeps a private link and its holonomy is independent with law w. The non-seam faces of each cube form a connected disk or annulus with private interior links, so a cube with a missing site peels completely. A complete cube gives a conjugation-invariant kernel between its two seam holonomies, and its restriction to class functions is T for opposite and for adjacent seams. Integration from a leaf then gives the same run partition functions Z_j as for the straight chain. I did not write this step out for every bend pattern; it is the same step row 2146 proves for m = 3.

### 1.3 Family subtotals at ranks 20 and 24 (criterion F2)

| rank | family | per-site subtotal, beta = 1 | beta = 7/10 |
|---:|---|---:|---:|
| 20 | simple chains of 4 cubes, 4380 d_5 | 8.6198e-08 | 2.4174e-10 |
| 24 | simple chains of 5 cubes, 41436 d_6 | 2.4040e-09 | 1.8642e-12 |

Guide numbers at beta = 1: (subtotal_24 / subtotal_20)^(1/4) = 0.409; (subtotal_20 / a_16)^(1/4) is about 0.40 with row 2146's a_16 in [3.06, 3.37]e-6. At 7/10 the first ratio is 0.296. F4 passes (the control is smaller).

PROVED (given 1.2's ARGUED identity): the chain family has no entropy danger. A chain step has at most 17 choices (18 neighbours of a cube, minus the cube it came from), so N_{m+1} <= 17 N_m, and 17 * 0.002948 = 0.0501 < 1. The asymptotic per-site rate of the family is at most 0.0501^(1/4) = 0.4731 at beta = 1 and 0.343 at 7/10. Criterion F3 does not fire.

### 1.4 What the falsifier did NOT do

These subtotals are not the full signed coefficients a_20 .. a_24. I did not make the complete census at rank 20 or above. Not priced: a solid four-cube with one cap (rank 20), the corner- and edge-deleted subsets of the 2x2x2x3 box (ranks 20-23), cube trees with a three-seam cube, sets with repeated seams, closed chains, and closed surfaces that are not unions of cubes (for example area-18 spheres at rank 20). Row 2146's bound for the full 2x2x2x3 box (|D_24| < 2.354e-6 each, four per site) is larger than the chain subtotal at rank 24, so the chain family is not shown to be the leading part there. Verdict under 0.3: F1 not fired, F3 not fired, F4 and F5 pass, F2 gives family subtotals only. Nothing certified here is a lower bound on |a_k|, so no rho is killed and no rho is confirmed.

## 2. Proof attempt

### 2.1 Proposition A (site gas reduction). PROVED.

Put g_p = w_p - 1, so E g_p = 0 over any link of p. For a site set g define
zeta(g) = sum over face sets S inside P(g), vertex-connected, with vertex support exactly g, of E prod_{p in S} g_p.
(a) zeta(g) depends on g only. (b) For every Y, Z(P(Y))/H^|P(Y)| = sum over S inside P(Y) of E prod_S g_p, and the moment factorises over the vertex-connected components of S, because components with disjoint vertex sets have disjoint links. So the normalised partition function is the hard-core gas of pairwise disjoint site polymers g inside Y with activities zeta(g). (c) Suppose that for some R >= 1 and a > 0, for every site x,

  sum over g containing x of |zeta(g)| R^|g| e^(a|g|) <= a.   (KP-site)

Then the cluster series of log Z converges absolutely for every Y (Kotecky-Preiss; CITED, the rooted-tree proof is written in row 2146), f(Y) is the sum of the cluster terms whose polymers lie in Y, and D(X) is the sum of the cluster terms with vertex union exactly X. A cluster with union X has sum of |g_i| at least |X|. Hence

  sum over X containing 0 with |X| = k of |D(X)| <= a R^(-k),  and |a_k(V)| <= a |V| R^(-k)/k.

This is the strong (absolute) form of the named inequality with rho = 1/R. It is a reduction. Its input (KP-site) at beta = 1 is NOT proved below, so by rule 13 (d) this proposition is tooling, not progress.

### 2.2 The ceiling of (KP-site) from single cubes. PROVED (given 1.1).

A site lies in 32 unit 3-cubes and zeta(cube) = e^(d_2) - 1 = 7.6815e-4 at beta = 1. The cube terms alone need 0.024581 R^8 e^(8a) <= a. The maximum of a e^(-8a) is 1/(8e) = 0.045985. So (KP-site) can hold only for R <= 1.0814, that is rho >= 0.9247. Any rate below 1 is enough for the seed, so this is not a kill. It shows that this style cannot give row 2144's rate 4/5.

### 2.3 Proposition B (sphere supports: the entropy obligation). PROVED.

Let X be a site set whose induced plaquette complex is one closed connected surface of sphere type with A faces (every link in exactly two faces; then |X| = A + 2). If Y is a proper subset of X, some face is missing, a neighbour face then has a private link, and peeling removes the whole connected surface. So f(Y) = 0, and D(X) = f(X) = log(1 + sum_{n>=1} (n+1)^2 r_n^A) (two-dimensional gluing; CITED rows 2140/2146). This is positive and at least log(1 + 4 r_1^A). Let s_k be the number of translation classes of such X with |X| = k. All these D(X) have the same sign. Therefore:

- the absolute bound with rate rho needs limsup s_k^(1/k) <= rho / r_1, that is < 4.1633 at beta = 1 (and < 5.83 at 7/10);
- (KP-site) needs the same, because zeta(X) = e^D(X) - 1 exactly for these X.

Call this obligation (ENT): the number of induced closed-sphere site supports of size k per site in Z^4 grows slower than 4.1633^k. GUESSED true. I have no proof. The lane's certified surface count is the exact return rate 5 of row 2118, which is above 4.1633; this is the same number that stops the two-colour walk method at 4/5. Site labelling does not lower it: for a thin surface the vertex support fixes the face set, so there is no signed resummation to use. The examples at hand are far below the threshold (cube chains: at most 17 per four sites, 2.03 per site), but an example is not an upper bound.

For the signed coefficient a_k the sphere terms could in principle be cancelled by other supports of the same rank. Nothing in rows 2144/2146 or here suggests such a cancellation, and I do not claim one.

### 2.4 What is missing, stated exactly

To prove the named inequality by this route one needs, at beta = 1, both:
(ENT) above, with a certified count; and
(THICK) a bound on |zeta(g)| for supports with links in three or more faces (solid four-cubes sharing three-cubes) that is summable against their embedding count inside the remaining budget of (KP-site), which after the cube terms is at most 0.021 at R = 1.

I proved neither. For (THICK) the only inputs are row 2146's single-geometry bounds (one four-cube, two adjacent four-cubes), which do not sum over a growing family. I did not find a tree-graph or log-moment inequality that bounds the Mobius difference of log Z on a thick set by a product of local factors without first fixing or bounding exterior links; every such bound I tried needs clustering of the interpolated measure, which is the statement being proved.

### 2.5 A remark on the consumer. ARGUED.

`CubicSeed.lean` line 154 needs only the one-sided bound cubicDefect(beta, q, n) <= (q - 1)/81 with q >= 256, n even, n >= 3 (read at lines 148-160 of the file). The other side is free: for a positive transfer operator, Tr T^(qn) <= (Tr T^n)^q in each direction, so the defect is nonnegative. The needed side is still the gap statement (a thermal sum on a spatial torus of side at least 256 n), so this does not weaken the target.

## 3. Status

- Named inequality at beta = 1: NOT proved. Not refuted. No certified lower bound on any |a_k| at rank 20 or above was obtained.
- Kill kind for this row's proof style (absolute site-polymer Kotecky-Preiss, Proposition A): K3. The style needs (ENT), a surface-support count below 4.1633 per site, and the best certified count in the lane is 5. The target stays open.
- New certified numbers: d_5, d_6, d_7 at both couplings; chain multiplicities 4380 (rank 20) and 41436 (rank 24); chain-family subtotals 8.62e-8 and 2.40e-9 per site at beta = 1; chain-family rate at most 0.4731.
- Not done: complete rank-20 census; any Lean; any independent check. The identity D = d_{m+1} on bent chains is ARGUED, not written out case by case.
- Yardstick: no change. Strong endpoint 7/10. No lemma inside the band.

RESULT: killed (K3 for the absolute site-polymer style; the row proved no lemma), coupling beta = 1, no rate established (this style is capped at rho >= 0.9247 and needs the unproved surface-entropy bound 4.1633), family even rectangular 4-tori with periods >= 26; (VD) itself is neither proved nor refuted.
