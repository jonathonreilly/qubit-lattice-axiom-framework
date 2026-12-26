# FINISH row 2150: (THICK) for the signed site-dilution route at beta = 1

Worker: Claude Fable (lead subagent). Research text, no audit or status grant.
Files: `ym4d-thick-fable/gap-thick-fable-2150.md` (this note), scripts in `ym4d-thick-fable/chk13/`.

Credit. The mechanism (VD) and its passage to the cubic seed are row 2144 (Codex, `library/gap-panel-astra62.md`).
The falsifier, the rank 13-19 census and the single-geometry bounds for the four-cube and the adjacent pair are row 2146 (Codex, `library/gap-dilution-check-astra62.md`).
The site gas (Proposition A) and (KP-site) are row 2147 (Claude Fable, `library/gap-vd-fable-2147.md`).
(ENT) is row 2148 (Codex, `library/gap-ent-astra62.md`).
The Lean consumer (`ym4d-term/GapChain/CubicSeed.lean`, line 154) is the release of Ethan Sussman and Levent Alpoge, with Claude and Codex.
I read rows 2144, 2147 and 2148 in full and the four-cube, adjacent-pair and totals sections of row 2146.

Labels: PROVED, CITED, ARGUED, GUESSED.

## 0. Written before any computation

### 0.1 Mechanism (one paragraph)

GUESSED (as a route; the inequality in it is proved in section 2). Expand each g_p = w_p - 1 in characters, g_p = sum_{n>=1} d_n r_n chi_n(U_p), d_n = n+1.
A thick activity is then a sum of Haar integrals I(S,n) = E prod_{p in S} chi_{n_p}(U_p) over labelled face sets.
Integrate every link. Each link e gives the orthogonal projector onto the invariants of the tensor product of the representations of the faces at e.
The lattice is bipartite (all periods are even). So each link has one even and one odd end, and I(S,n) is an inner product of an "even" and an "odd" vector indexed by the intertwiner labels of the links.
Cauchy-Schwarz gives |I(S,n)|^2 <= prod over sites v of N_v, where N_v is the Haar integral of prod chi_n(g_a g_b^-1) over the face corners (a,b) at v, with one group variable per link at v.
N_v depends only on the labelled vertex link at v. For a thin sheet N_v = d_n^(2-deg), and the bound is an equality.
At a link in three faces the labels must form an admissible triple with even sum, so one face has label >= 2 and pays r_2/3 instead of r_1/2 (0.013 against 0.120 at beta = 1). That is the smallness that a two-face link does not have.
The bound is a product over sites of a function of the local labelled link. It can be summed by the vertex-link exploration of row 2148.
It is not circular: it uses only Haar integrals of characters and one Cauchy-Schwarz. No interpolated measure, no exterior configuration and no clustering statement enters.
The known danger: the bound is exact on thin sheets, so it cannot give more than the true thin-sheet sum. Supports that are not induced spheres but carry thin sheets (sheets that touch themselves, and unions of cubes that touch at a site or a link) have no extra small factor at all.

### 0.2 Normalisations (fixed first)

CITED rows 2146/2147/2148, re-checked by script where stated. Haar on SU(2); second moment of a coordinate 1/4, tenth 21/512.
w(U) = exp(beta tr(U)/2)/H, H = 2 I_1(beta)/beta. r_k = I_{k+1}(beta)/I_1(beta). One cube: zeta = sum_{n>=1} (n+1)^2 r_n^6 = 4 r_1^6 + higher.

### 0.3 Falsifier criteria (fixed before computing)

T1 (per-support bound). For a support g let B(g) = sum over labelled face sets (S,n) with vertex support exactly g, vertex-connected, of prod d_n r_n prod_v N_v^(1/2).
The claim is |zeta(g)| <= B(g). A certified value or lower bound of |zeta(g)| above B(g) on any of: one four-cube, a four-cube plus a cap, two four-cubes sharing a three-cube (the 2x2x2x2 and 2x2x2x3 boxes are the first and the third), at beta in {7/10, 1}, kills the bound.
T2 (exactness). On thin label-one sheets the bound must give 4 r_1^A for a sphere (one cube: 4 r_1^6). If not, the derivation is wrong.
T3 (budget, the decisive test). Let L(a) = sum over all site polymers g containing 0 of |zeta(g)| e^(a|g|) at R = 1.
(KP-site) needs L(a) <= a for some a > 0. I compute a certified LOWER bound L_low(a) from supports whose activity is known exactly with its sign
(single cubes, two cubes sharing a square, and unions of two or three cubes that meet only at sites or links, where the moment factorises).
If L_low(a) > a for every a > 0, then (KP-site) is false at that coupling, whatever bound is used for the other supports, and the named inequality (THICK inside the budget) cannot hold. That is a kill of the criterion (K3 for the route, not a refutation of (VD)).
The same test is run for the weaker Fernandez-Procacci form L(a) <= e^a - 1.
T4 (control). All activities at beta = 7/10 must be smaller than at 1.
T5 (counts). The enumeration must give 32 cubes through a site and 36 classes of two cubes sharing a square (432 rooted).

## 1. Falsifier results (computed after section 0)

Scripts are in `ym4d-thick-fable/chk13/`. Run each with `python3 -I -B`. One process at a time.
`clusters.py` (integers), `links.py` (integers and fractions), `budget.py` (part 1 fractions, part 2 floats), `fourcube.py`, `cubecap.py` (exact 6j squares, float sums), `beta0.py` (floats). Outputs: the `.out` files next to them.
No Lean was written in this row. These are external computations by one author with one program each. They are not kernel-checked and not independently reviewed.

### 1.1 Counts (T5). PROVED by enumeration (integers).

- Cubes through a site: 32. Classes of two cubes sharing a square: 36 (432 rooted). T5 passes.
- A cube touches 134 other cubes: 18 share a square, 116 share only a link or a site.
- Unions of two cubes that share exactly a link: 120 classes, 14 sites, 1680 rooted. That share exactly a site: 112 classes, 15 sites, 1680 rooted. Every one has exactly 12 induced faces and 2 complete cubes.
- Unions of three cubes, connected, pairwise sharing at most a link, with exactly 18 induced faces and 3 complete cubes: 416, 3704, 5856, 3328 classes at 19, 20, 21, 22 sites (rooted 7904, 74080, 122976, 73216). Candidates with extra induced faces or cubes were left out, so these are lower counts of the family.

### 1.2 Activities that are known exactly with their sign

PROVED (Proposition C, section 2.3): for the unions in 1.1, zeta(g) = zeta(cube)^2 and zeta(cube)^3. PROVED: zeta(two cubes sharing a square) >= 4 r_1^10 (expand Z = E w K_5^2 in the seam label a and the cap labels b, c; the terms with a = 0, b = 0 or c = 0 are 1 + 2 zeta(cube) + sum_{b>=1} d_b^2 r_b^10, and all other terms are nonnegative fusion coefficients times positive numbers).
Exact rational lower bounds (`budget.out`): r_1 >= 0.240193723870, zeta(cube) >= 7.6815428e-4, 32 zeta(cube) >= 0.02458094 at beta = 1; r_1 >= 0.171533044266, zeta(cube) >= 1.0189411e-4 at 7/10. T4 passes.
These supports are not induced spheres. A union at a link has a link in four faces (thick). A union at a site has only two-face links but a pinched site. Their activities carry no small factor beyond the product of the cube activities.

### 1.3 Budget test (T3). PROVED (exact rational lower bounds of L).

L_low(a) = 32 zeta_c e^(8a) + 432 (4 r_1^10) e^(12a) + 1680 zeta_c^2 (e^(14a) + e^(15a)) + zeta_c^3 (7904 e^(19a) + 74080 e^(20a) + 122976 e^(21a) + 73216 e^(22a)) <= L(a).

| a | L_low(a), beta = 1 | a - L_low(a) | L_low(a), beta = 7/10 |
|---:|---:|---:|---:|
| 1/20 | 0.043137 | 0.006863 | 0.005007 |
| 2/25 | 0.056506 | 0.023494 | 0.006396 |
| 1/10 | 0.067862 | 0.032138 | 0.007534 |
| 1/8 | 0.085673 | 0.039327 | 0.009252 |

T3 does NOT fire: L_low(a) < a at these a, so these supports alone do not refute (KP-site). (The same holds for the Fernandez-Procacci form, whose right side is larger.)
What the table fixes: at beta = 1 every other support, weighted with e^(a|g|), must fit in at most 0.0321 at a = 1/10 (0.0393 at a = 1/8, 0.0069 at a = 1/20).
The unions of two cubes use 0.0085 at a = 1/10. That is about twice the two-cube sphere term (432 zeta_12 e^(12a) is about 0.0041 with the true zeta_12 = 2.858e-6) and it is the largest item after the single cubes.

### 1.4 The four-cube (T1, T2). ARGUED (exact 6j squares; float sums; label cutoff).

On the four-cube every link lies in three faces, so every invariant space has dimension at most one and |I(S,n)| = prod_v N_v^(1/2) = prod_v |6j_v| exactly (section 2.1). The 6j symbol at a site has the six face labels at that site as entries.
T2: 6j^2 with labels (1,1,0;0,0,1) is 1/2 and (1,1,2;1,1,2) is 1/36, as expected; a thin label-one sheet with 14 faces on 16 sites gets 4 r_1^14 and a thin torus with 16 faces gets r_1^16. T2 passes.

| beta | labels <= | B(four-cube) | thin part | thick part |
|---:|---:|---:|---:|---:|
| 1 | 2 | 4.646241e-07 | 4.088422e-07 | 5.578190e-08 |
| 1 | 3 | 4.646296e-07 | 4.088422e-07 | 5.578740e-08 |
| 7/10 | 2 | 3.902127e-09 | 3.667499e-09 | 2.346278e-10 |
| 7/10 | 3 | 3.902129e-09 | 3.667499e-09 | 2.346305e-10 |

The thin part is 48 spheres of area 14 and 3 tori of area 16 (labels one and two, plus label three in the last rows). With labels <= 3 there are 5,527,748 labelled sets with full support. Labels above 3 are not included; the step from 2 to 3 changes the seventh digit.
So zeta(four-cube) lies in [thin - thick, thin + thick] = [3.53e-7, 4.65e-7] at beta = 1, up to the label cutoff (thin terms are positive; the signs of the thick terms were not computed).
Comparison with row 2146 (CITED): D(four-cube) is in [3.00e-7, 6.09e-7] at beta = 1. ARGUED conversion: D = zeta - 48 zeta_12 zeta_c + 24 zeta_c^3 - 96 zeta_L zeta_c + (terms below 3e-9) = zeta - 1.05e-7, with zeta_12 = 2.858e-6. So row 2146 gives zeta(four-cube) in [4.05e-7, 7.14e-7].
T1: the bound B = 4.646e-7 is above the lower endpoint 4.05e-7. No violation. The two enclosures meet in [4.05e-7, 4.65e-7], so nearly all thick terms on the four-cube are positive: there is no useful cancellation inside this support.

### 1.5 The four-cube plus a cap (20 sites). ARGUED (same method, labels <= 2).

The cap is a five-face disk on one square p0. Its interior links are integrated exactly; at the four seam sites N_v = (1/d_b) sum over c in a (x) b of 6j^2 with the label of p0 replaced by c (a is the label of p0, b the cap label).
B = 2.658e-09 at beta = 1 (thin part 7.94e-10 = 28 spheres of area 18; thick part 1.864e-09). At 7/10: B = 5.581e-12 (thin 1.852e-12, thick 3.728e-12).
Here the thick part is larger than the thin part. It is dominated by unions of the cap cube with a 14-site sheet of the four-cube (for example 4 r_1^12 times 4 r_1^6 is 1.1e-10 per configuration). These are again products with no small factor.
No certified value or lower bound of |zeta| exists for this support (row 2146 stops at rank 19), so T1 cannot fire here. B is an upper bound of |zeta| by Proposition V.

### 1.6 Two four-cubes sharing a three-cube (the 2x2x2x3 box). NOT DONE.

The eight shared sites have vertex links with four-valent rays (the complete graph on five rays minus one edge). N_v then needs recoupling sums that I did not program. Row 2146 has only the upper bound |D_24| < 2.354e-6 (CITED), no lower bound. So T1 was not run on this support.

### 1.7 Verdict of the falsifier

T1: no violation (four-cube: pass with the bound 15 percent above the certified lower endpoint; cap: vacuous; box: not run). T2, T4, T5 pass. T3 does not fire.
The falsifier did not kill the per-support bound. The kill in section 3 comes from summability.

## 2. What is proved

### 2.1 Proposition V (vertex Cauchy-Schwarz bound). PROVED.

Setting: a face set S on an even torus (or in Z^4), labels n_p >= 1, I(S,n) = Haar integral of prod_{p in S} chi_{n_p}(U_p). For a site v, give each link e at v a group variable g_e and put

  N_v(S,n) = integral of prod over the corners of S-faces at v (face p, links e, e' of p at v) of chi_{n_p}(g_e g_{e'}^-1).

Claim: N_v >= 0 and |I(S,n)|^2 <= prod over sites v of N_v(S,n). If every link lies in at most three faces of S (more generally, if every link has an invariant space of dimension at most one), equality holds.

Proof. The lattice is bipartite. Orient every link from its even end to its odd end. For a face with corners v0 (even), v1, v2, v3 in cyclic order, U_p = U_01 U_21^-1 U_23 U_03^-1, so with a unitary irreducible D = D^(n_p),
chi(U_p) = sum over i0..i3 of D(U_01)[i0,i1] conj(D(U_21)[i2,i1]) D(U_23)[i2,i3] conj(D(U_03)[i0,i3]).
The index i_k sits at the corner v_k. It is shared by the two links of p at v_k, and exactly one of these two links carries the conjugate. Each link factor has its first index at the even end and its second at the odd end.
Integrate a link e. The integral of the tensor product over the faces at e of D or conj(D) is the orthogonal projector T_e onto the invariants of that unitary representation. Write T_e = sum_k phi_{e,k} (even-end indices) conj(phi_{e,k}) (odd-end indices) with an orthonormal basis of invariants.
Then I = sum over k = (k_e) of prod_{v even} A_v(k) prod_{w odd} conj(B_w(k)), where A_v contracts the phi_{e,k_e}, e at v, along the corner indices at v, and B_w does the same at w. A_v depends only on the k_e with e at v.
Cauchy-Schwarz in the sum over k: |I|^2 <= (sum_k prod_{v even} |A_v|^2)(sum_k prod_{w odd} |B_w|^2). Each link has exactly one even end and one odd end, so both sums factorise over sites.
At a site v, sum over (k_e) of |A_v|^2 is the contraction of the projectors T_e, e at v, with themselves along the corner pattern. Undo the integrals: it is the integral over one variable g_e per link at v of the product over corners of sum_{i,i'} D(g_e)[i,i'] conj(D(g_e')[i,i']) = chi(g_e g_e'^-1). This is N_v. The same holds at odd sites.
If all invariant spaces have dimension at most one the sum over k has one term and Cauchy-Schwarz is an equality. QED.

Consequences. (a) |E prod_{p in S} g_p| <= sum over labels n >= 1 of prod_p d_{n_p} r_{n_p} prod_v N_v(S,n)^(1/2), and |zeta(g)| <= B(g) (T1's B).
(b) Thin sheets: if the labelled vertex link at v is a disjoint union of cycles of lengths l_i with constant labels n_i, then N_v = prod d_{n_i}^(2 - l_i) (convolve the characters around each cycle). For a closed thin sheet with label n, A faces and Euler characteristic chi this gives d_n^chi r_n^A, the exact value (CITED rows 2140/2146). One cube: 4 r_1^6.
(c) Three-face links: the labels must be an admissible triple with even sum, so one label is at least 2; the site factor is a 6j symbol.
(d) The bound uses only Haar integrals of characters. It is not circular.
It was NOT summed over thick supports here. The summed form needs the one-vertex sums of prod d r N_v^(1/2) over all labelled vertex links, with the Euler-type bookkeeping that thin sheets already need (a completed site still carries the factor d_n). I did not do this.

### 2.2 Lemma M (all thin sheets with one link cycle per site). PROVED (finite input by own enumeration, `links.py`).

Let N_A be the number of face sets S through a fixed site with A faces such that every link is in zero or two faces, S is connected across links, and the vertex link at every site of S is one cycle. No inducedness and no condition on the genus. Then N_A <= (437690574/214358881) (11/3)^A < 2.05 (11/3)^A.
Proof. Use row 2148's exploration, but reveal only the faces at processed sites (do not add induced faces). At the root choose the full link cycle C; weight x^|C|. At each later step take the first unprocessed site v next to a processed site across an edge of S. The known link edges K at v are the faces at v revealed so far. K lies in the true cycle and contains a two-edge path (both faces at the edge to the processed neighbour are known). If K is the whole cycle there is one continuation of weight one. Otherwise the continuations are cycles C containing K, with weight x^(|C| - |K|).
`links.py` enumerates all 2766 simple cycles of the ray graph (32, 102, 288, 640, 960, 744 at lengths 3 to 8) and every proper subset K of a cycle that has a ray of degree two. At x = 3/11 the largest sum over C of x^(|C|-|K|) is 1771353/1771561 < 1 (two-edge path with opposite ends: 5, 16, 36, 56, 48 completions with 2 to 6 new faces). The root sum is 437690574/214358881.
Each face is revealed once, so a finished history has weight x^A, histories and sheets correspond one to one, and the total weight of finished histories is at most the root sum. QED.
The two exact rows and the cycle counts agree with row 2148's table (its first two rows; 32, 102, 288, 640, 960, 744). At x = 2/7 the same worst sum is 135764/117649 > 1, which is why row 2148 needs inducedness for 7/2.
At beta = 1: (11/3) r_1 = 0.8807 < 1. So the rate statement of (ENT) extends to all thin one-cycle sheets (induced or not, any genus) with rate 0.881 instead of 0.841. Sheets with two link cycles at a site (pinched) are not covered.

### 2.3 Proposition C (unions of cubes at sites and links). PROVED.

Let g be a union of two or three cubes, connected, pairwise sharing at most a link, with P(g) equal to the union of the cube boundaries (12 or 18 faces). Then zeta(g) = zeta(cube)^2 or zeta(cube)^3.
Proof. A face set S in P(g) with a nonzero moment has no link in exactly one face. A cube shares at most two links with the other cubes. The six faces of a cube stay connected across its other (private) links, because the face-adjacency graph of a cube is four-edge-connected. At a private link the second face is forced. So S contains a whole cube boundary or none of it. Support exactly g forces all cubes. So S = P(g) is the only term.
The common links of one cube with the rest are at most two links, a forest. By row 2144's gauge argument the moment factorises. Repeat for the remaining pair. QED.

## 3. The kill (K3) at beta = 1

### 3.1 What (THICK) contains. ARGUED from sections 1 and 2.

zeta(g) sums E prod_S g_p over ALL face sets S with vertex support g. For a support that is not an induced sphere the leading terms are:
(i) thin sheets whose vertex set induces extra faces (the two-cube sphere, the 48 spheres of the four-cube, sheets that touch themselves). Each has the full weight d^chi r_1^A and a positive sign;
(ii) unions of smaller polymers that meet at sites or links (section 1.2). They have product weights and a positive sign;
(iii) labelled sets with a three-face link. These do have a small factor (a label >= 2), and Proposition V prices them.
On the four-cube (i) is 88 percent of B and the certified comparison in 1.4 shows almost no cancellation. On the four-cube plus cap (ii) is the larger part.
So the sum of |zeta(g)| over thick supports is, to leading order, the generating function of all thin sheets and of all touching unions. A per-support bound cannot be smaller than that, and the mechanism of 0.1 gives smallness only for (iii).

### 3.2 The binding family and the arithmetic. PROVED (grid of exact rational lower bounds, `budget.py` part 1).

Every bound of my form is: exact activities for supports with fewer than k0 sites, and for larger supports a per-support bound times a count. On thin sheets the per-support bound is exact, so the only loss is the count. The certified counts are k s_k <= 3 (7/2)^(k-2) (row 2148, induced spheres) and Lemma M.
Take the most favourable case: all supports with at least k0 sites are induced spheres, priced by row 2148, even k only:
tail(k0, a) = 12 (7 r_1/2)^(k0-2) e^(a k0) / (1 - (7 r_1 e^a / 2)^2).
At beta = 1, for k0 = 20, 40 and 60: L_low(a) + tail(k0, a) > a for every a > 0 (400-point grid on (0, 1/5) with F(a_i) > a_(i+1), exact fractions, lower bounds of exp; the tail diverges before a = 1/5; least margins 1.83, 0.083, 0.018).
So with exact data below 60 sites this form still fails at beta = 1.
Guide (floats, `budget.out` part 2): the form first fits at k0 = 76 with the constant 7/2 and at k0 = 126 with 11/3. The reason is the prefactor: the rate 0.84 (or 0.88) times e^a is close to one, and the sum must be below about 0.03, not merely finite.
Binding family: thin label-one sheets and touching unions of cubes with 20 to about 76 sites (126 without inducedness). An exact census of these is out of reach (the count bound at 76 sites is 3 (7/2)^74).
The statement in the brief that (ENT) settles the sphere part "at rate 7/8" is true as a rate. It does not put the sphere part inside the (KP-site) budget: with c >= 4 the sum over k >= 14 of 3 c (7/8)^(k-2) is above 19, against a budget of 0.03.

### 3.3 Largest coupling where the form closes. ARGUED (floats, `beta0.out`); not a lemma.

With the known exact supports and the tail from k0 (rate 7/2 | rate 11/3), the thin-sheet part fits (KP-site) up to:
k0 = 16: beta 0.71 | 0.67. k0 = 20: 0.77 | 0.74. k0 = 24: 0.82 | 0.78. k0 = 30: 0.87 | 0.83.
These are ceilings of the thin part only (unknown exact terms below k0 are set to zero, and the 11/3 column uses the same prefactor 12). Row 2146's census covers ranks up to 19, so k0 = 20 is the honest reach: about 0.74.
I do NOT claim (KP-site) at 0.74. Three inputs are missing: the summed Proposition V for labelled sets with three-face links, pinched sheets, and the exact activities of all supports with 16 to 19 sites. So this row proves no lemma inside the band.

### 3.4 What would change the verdict. GUESSED.

At beta = 1 with exact data below 20 sites the form closes if the number of thin sheets (and touching unions) with k sites through a site is at most 3 mu^(k-2) with mu <= 2.6 (guide: margin 0.0006 at 2.6, 0.016 at 2.5, negative at 2.8). The certified constants are 7/2 and 11/3. Cube chains grow at 2.03 per site (row 2147). I have no bound below 7/2.

## 4. Status

- Named inequality (THICK inside the (KP-site) budget at beta = 1): NOT proved. Killed for my form (K3). (KP-site) itself is not refuted: the certified lower bound of its left side is 0.0679 at a = 1/10.
- (VD) at beta = 1: neither proved nor refuted.
- PROVED here: Proposition V (vertex Cauchy-Schwarz bound, exact on thin sheets and on three-face links); Lemma M (all thin one-cycle sheets grow at most 11/3 per face); Proposition C (touching unions of cubes have product activities); the counts in 1.1; the budget table 1.3; the grid statement in 3.2.
- ARGUED here: B(four-cube) = 4.646e-7 and 3.902e-9, and zeta(four-cube) in [3.53e-7, 4.65e-7] at beta = 1; B(four-cube plus cap) = 2.658e-9 and 5.581e-12; the conversion of row 2146's D to zeta; the tables in 3.2 (guide part) and 3.3.
- NOT DONE: the 2x2x2x3 box (1.6); signs of thick terms; labels above 3; the summed form of Proposition V; pinched sheets; any Lean; any independent check.
- Open items by name: (a) one-vertex sums of prod d r N_v^(1/2) over labelled vertex links with a three-face link; (b) a thin-sheet count with growth at most 2.6, or an exact census far beyond 19 sites; (c) the activities of supports with 16 to 19 sites.
- Yardstick: no change. Strong endpoint 7/10. No lemma inside the band.

RESULT: killed (K3) for "exact small supports plus per-support bound times count" at coupling beta = 1; no rate established; binding family: thin label-one sheets and touching unions of cubes with 20 to about 76 sites, where the per-support bound is exact and the certified counts (7/2, 11/3) leave a prefactor far above the 0.03 budget; the thin part alone would fit up to about beta = 0.74 with exact data below 20 sites, not claimed as a lemma.
