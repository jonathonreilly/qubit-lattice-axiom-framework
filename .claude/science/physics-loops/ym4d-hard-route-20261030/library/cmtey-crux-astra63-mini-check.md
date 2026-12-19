# Check 2496: row 2486 return (cmtey-crux-astra63-mini.md)

Checker: Claude Opus 5.5 (Claude Code agent), 2026-12-18. Brief: ~/ym4d-lead/check-2496/BRIEF.txt.
Input: LANE/library/cmtey-crux-astra63-mini.md (827 lines) and LANE/ym4d-cmtey-crux-astra63-mini/
(Entrance.lean, Scale.lean). LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030,
clone HEAD 444361ce9 (17f4ff74c is an ancestor). Definitions from LANE/committee-Y/BRIEF-2486.txt,
section "THE MEASURE, THE FAMILIES AND THE FORMS OF THE ESTIMATE".

Status: complete. Sections 0-11 and the RESULT line written 2026-12-18.

## 0. Lean replay (done first)

Both files copied byte-identically (SHA-256 Entrance.lean 1d2be37b...df41, Scale.lean 3688689c...0f85) to my own
folder (SSD)/lean-replay/check-2496/ on the Mac mini, which showed 69% free memory. Each was run with
the direct Lean 4.36.0 toolchain binary (`lean --version`: 4.36.0, commit 611c117bfaf7), `lean -j1 -M 4000 <file>`.
Both exited 0, with no error or warning lines. Verbatim output:

```text
'Entrance.stopped' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.caps' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.adjoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.geometry' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.cells' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.footprint' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.ordinary' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.components' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.rooted' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.cellClass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Entrance.fold' depends on axioms: [propext, Classical.choice, Quot.sound]
```
```text
'Scale.spatial' depends on axioms: [propext, Classical.choice, Quot.sound]
'Scale.thermal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Scale.scales' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Fourteen theorems. No sorryAx and no Lean.ofReduceBool (no native_decide). Every statement is a closed rational or
natural-number comparison, proved by `decide +kernel`. None states a lattice, Haar or analytic fact. What each one
certifies, and whether it is the inequality the text needs, is checked in section 2.

## 1. Faithfulness: what the return claims PROVED (my words, with quantifiers)

"L<n>" is line n of LANE/library/cmtey-crux-astra63-mini.md. Phi_2(D;beta) is the brief's form:
16 log Z_beta(D^4) - log Z_beta((2D)^4), untwisted, unnormalized SU(2) Wilson weight, probability Haar on each link.

R1 (L69-L91, L255-L275). For every beta with 0 <= beta <= 8165/10000 and every even D >= 10^9:
|Phi_2(D;beta)| <= 128 C D^4 e^{-D/160000} < 1/1000, C = 458/10^5. The partition functions are the full ones:
every electric sector, every multiplicity, all gauge-invariant states. The proof also gives the rooted Kotecky-Preiss
inequality (11) on every rectangular torus whose four periods are even and at least 10^9, and absolute summability
of the logarithm with weight exp((4N_p+M)/160000) and bound 4CV. The same fold bound holds for densities in the class
(2)-(3) with "compatible" small labels on the two tori (L271). Family: none. The return says so (L91, L292): the
coupling is fixed and no SA cutoff is reached. CITED inputs (the return labels them): p = 26315/10^6 and
Q = 1607/1000 (row 2186, checked by row 2187); P < c0 and 1 - 2U > 1/11 (rows 2165, 2186, 2194; Price.lean).

R1a (L29-L67). Equation (1): for any set A of selected vertices and any start v, the weighted sum of oriented paths
that end in A with no internal vertex in A is at most 4 t0 6x [1 + Q(1 - rho)]. At w = 1.001x this price is below
15/2. The unrestricted sum from one vertex at w is below 10000. Scope: even tori of minimum period 26 or more.

R1b (L111-L115). Potentials with ||K_X||_inf <= e^{-52n}/2 on vertex-connected sets of n cells satisfy (3) with
zeta = 10^-14. R1c (L105-L109). Adding xi_p chi_2, |xi_p| <= 1/1000, to each normalized Wilson factor keeps (2).

R1d (L279-L286). Implication only. If, at infinitely many admissible k, Z_beta(n^4) = c_n Z'_{n/L^k} for n = D, 2D,
D = r L^k (example r = 10^9), with Z' a positive compatible integral in the class (2)-(3) on the coarse tori, and
16 log c_D - log c_{2D} <= 1/200 (12), then SeedSA holds at r.

R2 (L298-L475). For all sufficiently large beta (constants not explicit), on a periodic spatial torus tiled by cubes
of side q, q of order beta^5, with at least two cubes per direction: a projection P, a tensor product of one local
projection P_q, with log rank P_q <= C_sigma q^3 beta^-sigma for sigma < 1/16 (13), and sigma < 9/32 in (39).
P commutes with gauge averaging and with representatives of the three centre flips. For every t >= ceil(beta^2)+1,
(14): Tr((1-P)T^t)/Z_t <= eps_N = (N/q^3) e^{-beta q^3}, and 1 - t eps_N <= Tr((PTP)^t)/Z_t <= 1. Also the operator
bound (23) and the eigenvalue sandwich (1-delta_tau) lambda_i <= lambdahat_i <= lambda_i. On SA, for fixed admissible
data, any fixed r and all late k, with D = r L^k, beta = beta_k, q = L^{ceil(5 log_L beta)} and
z = D^4 q^-3 e^{-beta q^3}: (24) log(1-16z) <= Phi_2(D;beta) - Phihat_2 <= -16 log(1-z), where
Phihat_2 = 16 log Zhat_D - log Zhat_{2D} and Zhat_n = Tr[(P T_{n^3} P)^n] on physical states (all eight sectors).
Family: SA, aligned (a = L^-k, beta = beta_k at every volume). Side: the SA physical side D = r L^k.

R3 (L487-L764). For the homogeneous Wilson SU(2) law on spatial n^3 times time s, n >= beta, s >= 3, all large beta:
(26) per-site mean of the minimum over gauges of the summed squared spatial angles <= C_xi beta^{-1+xi}; (27); (28);
the volume formula (30); (32); (31) |log Z_s - log I_s| <= C_nu V beta^-nu for every nu < 3/8, V = n^3 s;
(37)-(38) g_t <= C_nu N beta^{-3nu/4} for t >= ceil(beta^{nu/4}); h(D) <= 2 C_nu (2D)^3 beta^{-3nu/4};
(40) for m -> infinity with m <= beta^eta, eta < 3/32: m^3 J_m/N -> pi^2/8 and m^3 g_m/N -> pi^2/15 (I evaluated the
return's constant A; these are the constants of row 1153 (5)); (41) c u^3 <= Pr{|1-U_p| <= u/sqrt(beta)} <= C u^3.

R4 (L777-L784). K3 model: Wilson SU(2) plus one common bit with cost e^{-beta^2} per vertex. It keeps every bound of
R2-R3 and its fold tends to 15 log 2 at the physical D. The return says that it changes the model.

Verdict on faithfulness: the RESULT line (L827) and the summary table (L13-L17) match the body. Family, side,
cutoffs, coupling, sector, multiplicities and field domain are stated correctly. Three precision points; none changes
a bound:
(i) R1 needs even periods of at least 10^9. The yardstick in FINISH.md line 73 is for even periods of at least 26.
    An endpoint statement taken from R1 must carry the period condition.
(ii) R2 and R3 hold "for all sufficiently large beta" with constants that are not explicit. On SA this means "for all
    late k" with no explicit first k.
(iii) The return used the lane at 640f934b4 (2026-12-18), a descendant of the staged 5938b3f25 that FINISH row 2486
    names. This does not change the mathematics.

## 2. Load-bearing steps

Method. I re-derived each step from the return's text and the cited lane files that I read in full
(gap-inner-astra62.md, gap-walk85c-repair-astra62.md, gap-effkp-astra62.md, gap-solve5-astra62.md section 14,
gap-solve6-astra62.md lines 27-107) and lines 90-108 of gap-walk85c-repair-check-opus.md (row 2187). I rebuilt every
constant in exact rationals in Python (scratch/constants.py, output scratch/constants.out). That is a different
implementation from the author's Lean. Floating-point values below are labelled GUIDE and are not proof steps.

### 2.1 R1: the bare and perturbed fold through beta = 0.8165

(1) First entrance. CHECKED line by line. Put F_j = Q + 1/(1-rho) - B_j. If I_{j+1} = 1, then
rho F_{j+1} <= F_{j+1} - 1 because F_{j+1} >= 1/(1-rho); this needs B_{j+1} <= Q, which is the cited bound on
outstanding first returns at positive ages. Hence E_j[rho^{I_{j+1}} F_{j+1}] <= F_j - p_j <= t F_j, and
(5x)^{j-1} rho^{sum I} F_j is a nonnegative supermartingale when 5xt <= 1. At most one event succeeds per step (a first
return names the most recent earlier visit). Each success is a distinct excess internal visit. The terminal vertex
carries no success, because time zero has no event and no internal vertex is in A. Then prod g(m_z) <= rho^{sum I}.
The path law is 1/(6 5^{l-1}). Optional stopping at the first hit of A, capped at N, and monotone convergence give
the sum <= 4 t0 6x F_1/F_min = 4 t0 6x [1 + Q(1-rho)]. HOLDS given p and Q (CITED). Row 2187 section 6 reports
Q_14 = 1.6062811 <= 1607/1000 and first-return probability 0.026345 >= p at h = 14; it also states that the step
E[rho^I F_{i+1}] <= F_i - p_i "follows as in row 2182". So the supermartingale is prior; the new part is the stopping
at a first entrance, which removes the factor 1/(1-5xt) of about 441 from the price.
Unrestricted sum at w: the geometric bound 4t0 6w[1+Q(1-rho)]/[rho(1-5wt)] HOLDS (one endpoint return dropped at cost
at most 1/rho). Exact values: 5xt = 0.99773, 5wt = 0.99873, price at w = 7.4607 < 15/2, unrestricted 8570.9 < 10000.

Holes (L123). CHECKED. Phases sum_i z_i/N_i on midpoints; holes of axis i in the arc of radius 1/16 about i/4.
Different axes: phase gap at least 1/8, while midpoints within l1 distance 50 differ in phase by at most
50/min N_i; so 1/8 + 50/min N_i < 1/4 separates them. Same axis: at most 101^3 lines within transverse distance 50 and
at most 101 forbidden positions per assigned hole; at least N_i/8 - 1 candidates. This needs N_i >= 8(101^4 + 2),
about 8.3 x 10^8; Lean `geometry` checks it at N_i = 10^9 and it is monotone in N_i. Colour-0 classes are
vertex-disjoint cycles, so the fixed links (one hole removed per line) form a forest. HOLDS.

(6) Footprint. CHECKED. Every face has exactly one side of each colour, and an occupied link outside D_* meets at least
two occupied faces: colour 1 gives at most F/2 links, colours 2 and 3 at most F. Selected links outside D_* are colour
1 plus holes. Face centres through different holes are at least 51 - 1 = 50 apart in l1 (centre to side midpoint is
1/2). The graph on F centres and m carrier midpoints has steps of length at most 1; twice a spanning tree has length
at most 2(F+m-1) and visits the H chosen centres, so 50H <= 2(F+m-1) when H >= 2. HOLDS.

Cube saving J (L222-L234). CHECKED. Each face lies in four elementary 3-cubes. If n > 0 then p_C <= 2(n-1)
(n <= 4: binomial(n,2); n = 5: 8; n = 6: three colour-0 edges, at most one a hole, so at most 10 retained), so the
number of cubes with n > 0 is at most 4F - (sum p_C)/2. A retained link of face degree j lies in at least 4j - p_e
such cubes. p_e <= binomial(j,2) - (j-3)_+ <= 1 + 11(j-2)/4 (j = 2..6: 1, 3, 5, 8, 12; Lean `cells`).
Minimum at j = 2 gives 7 w_e + w_u/2, slope (5/4)w_e + (11/8)w_u > 0. Subtracting w_u per first link is an upper
bound on the true subtraction because w_s < w_u. HOLDS.

(10). CHECKED. Per selected link outside D_*: C + rho C - 7w_s - w_u/2 = s. Per complementary link: 2C - 15w_u/2 = u.
Per carrier link: at most 2C. With (6) the total is at most YF + s + (2s/50 + 2C)m, and 2s/50 + 2C = 0.00934 < 1/40.
HOLDS. Y = 0.0098204 (row 2186 had Y_orig = 0.0104320 with footprint 7/10).

(2) Bessel class. CHECKED. I_j = (z/2)^j A_j/j!, so a_j j!/2^j = (z/4)^j A_{j+1}/A_1 <= (z/4)^{j-1} I_2/I_1 since A_j
decreases in j. I_2/I_1 increases in z (tilted mean). r_j = z/(2(j+1) + z r_{j+1}) and I_4/I_3 <= z/8 give
I_2/I_1 <= z/(4 + z^2/(6 + z^2/8)). At z = 0.8165 this is 0.19868162 < R = 0.198682 (margin 3.8e-7), and
z/4 = 0.204125 < R t0 = 0.2041944. Signs: (-1)^j. HOLDS for all |beta| <= 0.8165. GUIDE: the true ratio at 0.8165 is
0.19868103, so R has 9.7e-7 room; z/4 <= R t0 holds up to z = 0.81678.
Adjoint addition (R1c). CHECKED: A_3 <= 1 + (a/4)/(1 - a/10) (term ratio a/((n+1)(n+4)) <= a/10 for n >= 1),
A_1 >= 1 + a/2 + a^2/12, a = z^2/4; total 0.040506 < R^2 t0 = 0.040570. I_3/I_1 increases in z. HOLDS.
Visit-weight compatibility: R < x(1 - y + y^2/2 - y^3/6) <= x e^{-y}, y = Y + d (alternating Taylor), margin 2.45e-6.
So K >= F traversals at R pay exp((Y+d)F) against the tables at x. The tables, x, t0 and g are unchanged. HOLDS.

(7) Insertion components. CHECKED. Residual paths of a component have both ends in A and no internal visit in A;
(1) at w from each vertex of A, halved for orientation, gives exp((15/4)|A|) by the exponential series. Toggles cost
at most 2 per complementary carrier link, and 2 < e^{15/4}. Tree children: at most m_X start points times the
unrestricted bound 10000 times zeta, so the child list costs exp(10000 m_X zeta). Induction closes by
15/4 + 1/40 + 1/10 + 10000 zeta < 4 and (3). Footprint localization: m + 4l <= 8000 exp[(1/10 - 1/160000)m + l/2000]
and w/x >= e^{1/2000}. The counting majorant is invariant under even translations (the colouring has period 2; the
holes do not enter the majorant); averaging over an orbit of V/16 links gives 16 x 4 x 8000 x zeta = 5.12e-9 < 10^-8.
HOLDS.

(8) Mixed blocks. CHECKED. From `ordinary`: 32x^6 U/(1-2U) <= P + subtractions < c0 + 40x^8 + 3728x^12 < 1/100 and
32x^6 > 1/500, so U/(1-2U) < 5 and 1 - 2U > 1/11. Then sum_j j eta (2U+eta)^{j-1} <= eta/(1/11 - eta)^2 = 1.21e-6
< 2e-6. HOLDS given the cited form of P (row 2186, read).

(9) and (11). CHECKED. The exploration, the merge factor rho at exposed selected links, the cube-atom exclusion n_e f
and the duplicate-cube saving h L(E) follow rows 2182, 2186, 2194 (walk85b-repair lines 67-92, 125-141 cited by the
return; I read the 2186 and 2194 versions in full). Seed: e^s(P + delta) <= (c0 + delta)/(1 - s) = 0.0045684
< C - b = 0.00457 (margin 1.6e-6); rho c0 + delta < rho C (margin 2.1e-5); 12h + b < C; 4R^6 >= h because
R > b0/(4t0). HOLDS.

(4) Fold. CHECKED. Kruskal grouping bounds each connected-graph coefficient by the number of spanning trees; the rooted
tree series is at most e^{a(T)} by (11). The log coefficients are those of the marker polynomial, which does not
depend on the forest or the holes. A monomial of weight W < D has a connected link union; it lifts in exactly 16 ways
to (2D)^4 with the same coefficient, and every small monomial upstairs projects injectively. The per-plaquette factor
e^{-beta} 2 I_1(beta)/beta cancels in the fold. The tails are 16 x 4C D^4 e^{-D/160000} + 4C (2D)^4 e^{-D/160000}
= 128 C D^4 e^{-D/160000}; log10 of this at D = 10^9 is -2678.6, and it decreases for D > 640000. HOLDS.

(5) Cell class. CHECKED. Seven cells read a link (the link and its six plaquettes). A cell has at most
4 x (8 + 24) = 128 vertex neighbours. A depth-first tour of a spanning tree has 2(n-1) moves, each to a neighbour,
so at most 7 x 16384^{n-1} sets; m_X <= 4n; the sum is at most 7/(e^36 - 16384) <= 7/((8/3)^36 - 16384) = 3.2e-15
< 10^-14. HOLDS.

(12) Implication. CHECKED. log Z = log c + log Z', and |fold of log Z'| < 1/1000 by (4) on the coarse tori, whose
sides r and 2r must be at least 10^9 (hence the example r = 10^9). 1/200 + 1/1000 + 17/10000 < 1/100 covers errors
of 1/10000 in each logarithm (Lean `fold`). HOLDS.

Lean statement-to-text map (all CHECKED against the text): `stopped` = 5wt < 1, price < 15/2, unrestricted < 10000;
`caps` = hi(0.8165) < R, beta/4 < R t0, h < 4R^6, R < x lowExp(Y+d); `adjoint` = R1c; `geometry` = hole count at
10^9 and axis separation; `cells` = p_C and p_e tables; `footprint` = 12h + b < C, w_u/2 < w_s <= w_u, s, u > 0,
(1+2/50)s + u + 15w_u/2 + C < 1/40 (implies 2s/50 + 2C < 1/40 since u + 15w_u/2 = 2C); `ordinary` = the U bound;
`components` = (7), (8) constants; `rooted` = the seed inequalities; `cellClass` = (5); `fold` = the tail at 10^9 and
the (12) allowance. Each Lean statement is the inequality the text uses. No Lean theorem states an analytic fact; the
return says so (L788).

Verdict R1: HOLDS at the stated scope, given the CITED walk inputs. I did not redo the walk enumerations of rows
2165, 2186 (p, Q, P < c0, the length-118 tables); row 2187 (Claude Opus 5.5, the same model as this checker) checked
them at even periods >= 26, which contain the periods >= 10^9 used here.

### 2.2 R2: the local spectral projection and (24)

(15). CHECKED. S = MKM; A_0 keeps the plaquettes wholly inside the cube's open vertex box and the outgoing links
without magnetic weight; the omitted faces are O(q^2), each with action at most 2, so e^{-B} <= W <= 1 with
B = C_0 beta q^2. Their inside links are outgoing links (initial site on the boundary layer) or links tangent to a
boundary face, so no strictly interior site is touched and H commutes with every multiplier. HOLDS.

(16). CHECKED. A is positive semidefinite (positive convolutions between multipliers). The kernel of HA_0 lies in
[e^{-C_1 beta v}, 1]. With phi the top eigenfunction, |phi| <= 1/lambda pointwise, so 1 = int phi^2 <= int phi/lambda
and int phi >= lambda; <1, A^{j-2} 1> >= lambda^{j-2} <1,phi>^2 by positivity of the spectrum. HOLDS.

(17)-(18). CHECKED at main-step level. This is the short-time argument of row 1151 section 14 (gap-solve5-astra62.md
L423-L458, read here) at explicit sizes: periodic-to-open loss O(m beta/q) per site, comb trees in boxes of side
h' = ceil(beta^gamma), the Gaussian chart and the time determinant e^{s omega}(1 - e^{-s omega})^2, mode sum
O((h'/m)^3) per box. The per-site bound O(m^-3 + m log(2+beta)/h' + m beta/q) = O(beta^-sigma) for sigma < 1/16
follows with 4 sigma/3 < gamma < 1/12. I did not re-derive the chart Taylor constants line by line; the return cites
their check in gap-solve5-check-opus.md L65-L142, which I did not read. HOLDS at that level.

(19)-(20). CHECKED. Counting: N_E <= e^{mE} Tr (A/lambda)^m, and mE/v = m/sqrt(beta) is smaller than beta^-sigma.
Rank of (20) at most dim L_q x l x (dim M)^l; the added log rank per site is O(beta^2 log beta / q) = O(beta^-3 log
beta). (20) uses no data from the large box. Invariance under interior gauges, under cube vertex rotations and
outgoing-endpoint rotations, and under the seam sign flips: CHECKED. HOLDS.

Polynomial replacement, rightmost-low grouping, (21) and (22). CHECKED. The Taylor error of exp through order
p_* = ceil((beta v)^2) on exponents bounded by 2B is at most e^{4B}(2B)^{p_*+1}/(p_*+1)!, far below
e^{-(beta v)^{3/2}}; it is applied while all kernels are nonnegative. In the expansion of A = A_lo + A_hi, every term
with a low factor lies in (20) after grouping at the rightmost low factor (the last column A_lo(., y) lies in L_q);
the all-high term has norm at most 2^{l+1} e^{-E(l-1)} lambda^l e^{C_2 beta v}. (21) follows from W >= e^{-B} and (16).
Orders in (22): B l/(beta v) = O(beta^2/q) -> 0 and E(l-1)/(beta v) of order beta^{1/2} -> infinity, so the ratio is
at most e^{-beta v} for large beta. HOLDS.

(14). CHECKED. First part: for commuting projections 1 - prod P_q <= sum (1 - P_q), and the conditional ratio is
uniform in the conditioning data. Second part: PTP and T^{1/2} P T^{1/2} have the same nonzero spectrum;
0 <= T^{1/2} P T^{1/2} <= T gives the upper bound by min-max; Jensen in each eigenvector's spectral measure and
Bernoulli give the lower bound Z_t - t Tr((1-P)T^t). HOLDS.

(23) and the eigenvalue sandwich. CHECKED. HOLDS; it holds in each of the eight electric sectors since P commutes with
their projections.

(24). CHECKED. t eps_N = D (D^3/q^3) e^{-beta q^3} = z on D^4 and 2D (8D^3/q^3) e^{-beta q^3} = 16z on (2D)^4.
On SA, beta_k grows like k log L, so q = L^{ceil(5 log_L beta_k)} divides D = r L^k, D >= 2q, D >= l + 1 and
16z < 1 for late k. HOLDS for every fixed r and all late k.

Verdict R2: HOLDS at the stated scope (all sufficiently large beta, constants not explicit).

### 2.3 R3: frames, the Gaussian comparison and the diagnostics

(27). CHECKED: halving one electric coupling lowers the normalized convolution in positive-operator order because the
eigenvalues I_{j+1}(beta)/I_1(beta) increase in beta (products of increasing ratios I_{h+1}/I_h); the scalar ratio
is bounded. HOLDS. (28). CHECKED: rectangle as a moment of nu_j/lambda_i with weights summing to one; Jensen;
(27) gives the plaquette mean >= 1 - C/beta; Bernoulli. HOLDS.

(29) and (26). CHECKED at main-step level: nested grids with K to 2K children; multilinear weights; the marking test
whose first term has no factor growing with K; ball perturbations of radius 1/8 at marked coarse vertices, with
E|F|^-2 bounded because the inverse square is integrable on the four-dimensional ball; e_0 <= 4(C_*/K^2)^J +
C_K beta^-1 K^2 sum C_*^{j-1} with J = floor(log_K sqrt(beta)). This gives beta^{-1+xi}. I did not re-derive every
constant in the swap and marking estimates. HOLDS at that level.

(30). CHECKED. Jacobian: the stated derivative D_X f and the sine factors. Upper volume bound: the set of minimizing
pairs is closed (minimum over a compact orbit of a continuous function), so the area formula applies without a
measurable selection; at a minimum B_X is the Hessian, hence positive semidefinite, its trace is at most its dimension
(H_e <= I and the cross term is colour-skew against a colour-scalar L_0^-1), so |det B_X| <= 1 by AM-GM. Lower side:
injectivity on the chart max|X_e| <= d with walls 2b apart, ||B_X - I|| <= C(d^2 + bd), log det >= -C N d^2,
det L_0 >= det L_root e^{-CN/b}. HOLDS.

(32). CHECKED: (1/2) log det(I + K*K) <= ||K||_1 with K = B D_-^{-1/2}, rank-one terms per rotation difference with
bounded L^+_xx (three-dimensional Green diagonal); the R = I maximum by the Fock factorization and the Schatten-Hoelder
trace inequality. HOLDS.

(31). CHECKED. Lower side: walls with b = ceil(beta^{2/5}), the Sidak product bound for the simultaneous small event
(proof given in the return is the standard one), per-site cost O(log(2+beta)/b + d^2 + beta d^3 + beta^-2)
= O(beta^{-2/5} log beta). Upper side: Gibbs-Jensen log Z <= E_mu[psi - beta A] + log int e^{-psi}; the
sample-dependent net list and deletion set are paid by sum_B (2+beta)^{-4|B|} <= (1 + (2+beta)^-4)^{6V} and at most
exp(C V log(2+beta)/l^3) lists, l = ceil(beta^{1/8}); the sharper temporal remainder
R_p' <= C(a_1^2 + a_1 a_2 + a_2 |k_x - k_y|) (CHECKED by the exponential product expansion) gives E sum R_p' <= C l A_*;
per-site error O(log(2+beta)(beta^-3/8 + beta^{-3/8+xi} + beta^{-3/4+xi} + beta^-2) + beta^{(-1+xi)/2}). So
nu < 3/8 overall. HOLDS.

(37)-(39), h(D). CHECKED: (31) at s = m and 2m gives the oscillator sum with error 4 C N m beta^-nu; with
m = ceil(beta^{nu/4}) all terms are O(N beta^{-3nu/4}); g decreases in t. (39): the added per-site costs are
O(beta^{-3nu/4}) when nu < 1/2. h(D) = 2 g_D - g_{2D} <= 2 g_D on spatial (2D)^3. HOLDS. At SA sides
(2D)^3 beta^{-3nu/4} diverges, as the return says (L738).

(40). CHECKED: m^4 beta^-nu -> 0 when 4 eta < nu < 3/8; Riemann sums, the small-ball and tail bounds as in row 1153.
A = (6/(2 pi)^3) int f(|u|) du = pi^2/8 and (A/2) sum 2^{-4j} = pi^2/15. HOLDS.

(41). CHECKED. Conditional plaquette density on S^3 (or S^1) proportional to e^{v.x}, |v| <= 6 beta, so the density
is at most C beta^{d'/2}; along great circles (log p)'' >= -6 beta (mixture: the extra term is a variance); a cap of
angular radius C_0/sqrt(beta) at 1 has probability >= 1/2 by (27); a point with p >= c beta^{d'/2}; a gradient bound
C sqrt(beta) there from the upper bound and semiconvexity; integration along geodesics of length O(1/sqrt(beta)).
Finite subgroups: the convolution is |G|^-1(I + O(e^{-c beta})), positive, and nonidentity plaquettes have
exponentially small probability. Lower companion to (26): the chord of a plaquette is at most the sum of its four link
angles in any frames. HOLDS.

K3 spectator. CHECKED: P tensored with the two constant-bit vectors keeps (14) and (24) exactly; log Z changes by at
most log 2 <= C_nu V beta^-nu; u_beta D^4 -> 0 at the SA scale, so the fold gains 16 log 2 - log 2 = 15 log 2 in the
limit. HOLDS as a model statement outside pure Haar Wilson.

Verdict R3 and R4: HOLD at the stated scopes. Constants are not explicit.

No step of the return FAILS. I found no line that needs a correction of a bound.

## 3. Scale

- R1, R1a-R1c: bare coupling at most 0.8165, that is strong coupling, 4.9 x 10^-4 above the checked strong end
  0.816009490. Sides: every even D >= 10^9, no upper limit. Neither SA nor October has a cutoff at this coupling
  (SA unit-scale inverse coupling is at least 2^1600; October beta(a) -> infinity). The number exp(3 pi^2 beta/11)
  is about 9 at beta = 0.8165 and has no meaning there. R1 reaches no family cutoff.
- R1d, (12): stated at the SA physical side D = r L^k, but it is a condition, not a bound.
- R2, (24): SA physical side D = r L^k at beta_k, every fixed r, all late k. Its inputs live on power-of-beta cubes
  (q of order beta^5) and short auxiliary times of order (beta^gamma/log beta)^{1/4}. At physical scale it proves an
  approximation of Phi_2 by Phihat_2, not a bound on either.
- R3: (31) holds at every n >= beta and s >= 3, physical sizes included, with error extensive in the four-volume.
  (38) holds at every time t >= beta^{nu/4} with error extensive in the spatial volume. h(D) <= 2C_nu(2D)^3
  beta^{-3nu/4} diverges at SA sides. (40) is a short-time statement, m <= beta^eta, eta < 3/32. (41) is local.
- R4: physical D at large beta, in a changed model.

## 4. Novelty and strength

Searches (this check; lane at clone HEAD 444361ce9, library/*.md and FINISH.md):
- "first entrance | first hit | hitting time | optional stopping": no use in a Kotecky-Preiss price. Hits are
  unrelated (geo-4/geo-5 shortest paths, gap-expclust Green functions, reflection arguments). Row 2194 priced open
  paths by unrestricted sums A = 6000 (gap-effkp-astra62.md L102-L113). The supermartingale itself is prior (rows
  2182, 2186; row 2187 section 6).
- "8165": only FINISH rows 2486 and 2496, and an unrelated 0.81650 (= sqrt(2/3)) in gap-solve15-check-opus.md.
- Hole separation: row 2159 places holes at midpoint distance greater than three on periods >= 26
  (gap-forest-astra62.md L29-L37). No separation of order 50 and no footprint 1/2 + 2/50 is on file.
- "log rank | local projection | boundary histor": gap-solve7 uses "log rank" for a different object (an inserted
  moment perturbation). No local tensor-product spectral projection is on file.
- "small ball" and plaquette small-ball laws: none on file.
Outside work (external-watch-2026-12-12.md, outside-port-2026-12-12.md and its -check and -check2, read): no outside
source proves a full expansion above 0.3626 in the team's beta (Bhattacharjee et al., S1); the -check (row 2444,
L142) records a partial bound at 0.866528 for one polymer family of S1 only. The outside thread at 8e6059353
(research/mass-gap/ym4d-20261215/followup/heat19.md, OpenAI GPT-6.2 Codex heat worker, 15 December 2026,
unreviewed, read in full) compresses the transfer with a global total-degree cutoff, rank [C beta^{3/2}]^{2N+1},
and absolute excess errors (H19.7)-(H19.8); the return describes it accurately (L312). The weak-coupling free-energy
method is credited to Chatterjee by the return and by rows 1151 and 1153. I did not compare nu < 3/8 with the error
rate in Chatterjee's published theorem (not read in this check).

Free-field tests. CITED from BRIEF-2486 lines 244-265: a massive free field at fixed m r passes the seed (rows 2326,
2328, 2329); free massless fields and Maxwell fail the November form (2567) at every size (rows 2468, 2475), and
Maxwell has transverse one-photon states on (2D)^3 with box energy below pi (row 2334). I did not re-read those rows.
- (12) and (25) are equivalent to the seed on SA (below), so they inherit its behaviour: a free massive field passes
  the seed and a free massless field or Maxwell fails it. Neither is weaker than the seed.
- The proved statements (24), (31), (38), (40) hold in the same form for Gaussian massive and massless analogues: the
  comparisons are Gaussian, and the factorization and trace inequalities do not see the low spectrum (the return says
  so at L774). So none of them can carry the seed alone. The return's K3 test makes the same point in its own model.

Strength of each open input against the forms:
- (12): equivalent to E(r) on SA up to a fixed enlargement of r. Proof: (12) with (4) on the coarse tori gives
  Phi_2 <= 1/200 + 1/1000 + 17/10000 < 1/100. Conversely, E(r) on infinitely many k gives, by the propagation of
  row 2080 (checked by row 2206), Phi_2(2rL^k) <= 7/1000 and Phi_2(4rL^k) <= 343/10^5 < 1/200, and the trivial
  factorization c_n = Z, Z' = 1 (empty label list, zero head; allowed by (2)-(3)) gives (12) at 4r. With Z' = 1 the
  coarse side plays no role, so the example's r = 10^9 is no restriction.
  [rule 14 (b): this verdict could be used to deny progress credit; its exact text needs two checks by providers
  other than the author at highest effort.]
- (25): equivalent to E(r) on SA up to the factor 2 in r. (25) at r gives E(r) by (24). E(r) gives
  Phi_2(2rL^k) <= 7/1000 by row 2080, then Phihat_2 <= 7/1000 - log(1 - 16z') <= 1/100 + 16 log(1 - z') for late k by
  (24) at 2r, since z' -> 0. [rule 14 (b), as above.]

## 5. Band statement

R1 and R1b-R1c are proved statements strictly inside the band: 0.816009490 < beta <= 0.8165.
- Coupling: bare beta in (0.816009490, 0.8165]; also every head in class (2), which includes all normalized Wilson
  factors with |beta| <= 0.8165, plus the adjoint addition and potentials ||K_X|| <= e^{-52n}/2.
- Scale: any even D >= 10^9 at that fixed coupling; strong coupling; no SA, October or November cutoff.
- Scope: the full untwisted bare fold, all sectors and multiplicities; the class version needs compatible labels.
- What it tells apart from SU(2): no listed theory. R1 states nothing about weak U(1), weak 5D SU(2), the finite
  subgroups (which order at weak coupling, row 780 ARGUED), the twins, slabs or spectators; they differ from SU(2)
  at weak coupling or in geometry, where R1 says nothing. GUESSED, not checked: an expansion of the same kind also
  converges at bare coupling 0.8165 for compact U(1) and for the finite subgroups. The return's separation remarks
  (L772) concern the method (quaternion pairing, four colours, 4D incidence), not the conclusion. The proof does use
  quantitative SU(2) facts at this coupling (the Bessel ratio bound, the quaternion pairing), as BRIEF-2486 lines
  268-270 ask of a proof at a fixed intermediate bare coupling.
- Consumer: none in the SA, October or November chains. It changes the bare strong yardstick, but only on even
  periods >= 10^9: for even periods from 26 up to that size the checked end stays 0.816009490. FINISH.md line 73
  records the owner's 2026-12-05 retarget of the strong side to effective-action Kotecky-Preiss; R1b (per-cell decay
  52 against row 2194's 24108, head up to 0.8165) is in that direction, and its entry condition is (12), which is
  seed-equivalent (section 4). [rule 14 (b) for "no consumer".]
R2 (24) is a proved statement at a family's physical scale (SA). It is an approximation; it tells nothing apart from
SU(2); its only consumer is through (25). R3 (31), (38) also hold at physical sizes, with extensive errors; no
consumer.

## 6. Selectivity

The return claims separation only in its "Separation tests" (L770-L775) and at (41). Checked:
- Method scope of (1) to (4): quaternion Haar pairing, self-duality, four colours, 4D incidence. Correct as a
  statement about the method. The circle has a different contraction; a finite subgroup fails the sphere pairing at
  some order (the polynomial vanishing on the group has positive Haar integral); a 4-colour straight-line colouring
  cannot exist in 5D (10 links per site, 8 per four colours). None of this separates the conclusion (4) from those
  theories at the same bare coupling.
- (2)-(3) admit weak plaquette weights but no large local beta, thin hot slabs or coexistence perturbations. Correct.
- (15)-(24): "not selective between a massive and a massless low spectrum". Correct (section 4).
- (26): needs a four-real-dimensional averaged frame with finite E|F|^-2; in two real dimensions (U(1)) the inverse
  square integral diverges logarithmically. Correct, and the return does not claim a different phase from it.
- (41): separates SU(2) (exponent 3) from U(1) (exponent 1) and from finite subgroups (probability -> 1), on the same
  tori, by local dimension. It does not separate SU(2) from weak 5D SU(2) (same exponent by the same proof with eight
  incident plaquettes; ARGUED here), from coexistence twins, thin slabs or a decoupled spectator (unchanged law at each plaquette).
  It is not used in any step toward a form.
- Decoupled spectator: R4 shows that every proved bound of R2-R3 survives a spectator that destroys the seed.
Verdict: the separation statements HOLD as scoped. No step toward a form uses a property that fails for weak U(1),
weak 5D SU(2), the finite subgroups of rows 780, 783, 843, the twins of rows 1948/1953, a thin slab or a spectator.
[rule 14 (b) for any use of this verdict to deny credit.]

## 7. Consumer

- (12) => SeedSA (row 2344's form) on aligned SA, fixed r with coarse sides >= 10^9, via (4) on the coarse tori.
  Implication CHECKED. Phase: none selected (full trace). Field domain: all gauge-invariant states, all eight sectors.
  Still needed: (12) itself, seed-equivalent.
- (25) => SeedSA via (24). Implication CHECKED. Same phase and domain. Still needed: (25), seed-equivalent.
- Row 2245 (October): no October version is given; it would need an October analogue of (24) or (12).
- Row 2281 (N(r)): no neutral-only route; both routes need the full untwisted trace.
- Row 2468 (November cube test): not addressed by the return.

## 8. Deliverable table: one row per PROVED claim

| # | Claim (return lines) | Scope | Scale reached | Verdict | First failing line or correction |
|---|---|---|---|---|---|
| 1 | (1) first-entrance price <= 4t0 6x[1+Q(1-rho)]; price at w < 15/2; unrestricted at w < 10000 (L40-L67) | even tori, minimum period >= 26; any target set | walk statement, no coupling | HOLDS given CITED p, Q (rows 2186/2187) | none |
| 2 | Holes at midpoint distance > 50; fixed colour-0 links a forest (L123) | even periods >= 10^9 (needs about 8.3 x 10^8) | lattice geometry | HOLDS | none |
| 3 | (6) footprint 1/2 + 2/50 (L127-L133) | polymers on those tori | - | HOLDS | none |
| 4 | Cube saving J and (10) (L222-L247) | same | - | HOLDS | none |
| 5 | (2) at abs(beta) <= 0.8165; adjoint addition abs(xi) <= 1/1000 (L95-L109) | each plaquette | - | HOLDS | none |
| 6 | (7) <= 10^-8 and (8) <= 2 x 10^-6 (L158-L195) | class (2)-(3) | - | HOLDS given CITED P < c0, 1 - 2U > 1/11 | none |
| 7 | (9) rooted bound and (11) rooted Kotecky-Preiss (L197-L261) | even periods >= 10^9, heads (2), labels (3) | strong coupling | HOLDS given the same CITED inputs | none |
| 8 | (4): abs(Phi_2(D;beta)) <= 128 C D^4 e^{-D/160000} < 1/1000, 0 <= beta <= 0.8165, even D >= 10^9; class version with compatible labels (L86-L91, L263-L277) | bare unnormalized SU(2) Wilson, full untwisted trace | strong coupling, any even side >= 10^9, no family cutoff | HOLDS given CITED walk inputs | No correction to the return. For the record: the endpoint 0.8165 holds on even periods >= 10^9 only |
| 9 | (5) cells with norm <= e^{-52n}/2 satisfy (3) (L111-L115) | potentials on vertex-connected cells | - | HOLDS | none |
| 10 | (12) implies SeedSA (L281-L286) | aligned SA, coarse sides r, 2r >= 10^9 | SA physical side, as a condition | HOLDS (implication) | none |
| 11 | (13) and (39) log rank; (14) relative trace bounds (L298-L310, L733-L737) | all sufficiently large beta; tori tiled by q-cubes, q of order beta^5 | power-of-beta cubes | HOLDS (constants not explicit) | none |
| 12 | (23) and the eigenvalue sandwich (L439-L456) | same; each electric sector | - | HOLDS | none |
| 13 | (24) (L460-L475) | SA, fixed admissible data, any fixed r, all late k | SA physical side D = r L^k | HOLDS | none |
| 14 | Seed implies Phihat_2 <= 1/100 - log(1-16z) (L481) | SA | SA physical side | HOLDS | none |
| 15 | (27), (28) (L498-L514) | homogeneous Wilson, periodic tori | local | HOLDS | none |
| 16 | (29) and (26) (L489-L539) | n >= beta, s >= 3 | physical sizes | HOLDS at main-step level | none |
| 17 | (30) volume formula, upper and lower (L541-L576) | slices, n >= beta | - | HOLDS | none |
| 18 | (32) (L605-L627) | Gaussian comparison | - | HOLDS | none |
| 19 | (31) abs(log Z_s - log I_s) <= C_nu V beta^-nu, nu < 3/8 (L578-L714) | n >= beta, s >= 3, large beta | physical sizes; error extensive in V | HOLDS | none |
| 20 | (37), (38), (39), h(D) <= 2C_nu(2D)^3 beta^{-3nu/4} (L716-L738) | n >= beta; t >= beta^{nu/4} | physical sizes; extensive; diverges at SA sides | HOLDS | none |
| 21 | (40) short-time limits (L740-L747) | m <= beta^eta, eta < 3/32 | short times | HOLDS | none |
| 22 | (41), finite-group comparison, lower companion to (26) (L751-L764) | large beta, periods >= 3 | local | HOLDS | none |
| 23 | K3 spectator: bounds kept, fold -> 15 log 2 (L777-L784) | changed model (outside pure Haar Wilson) | SA physical D, large beta | HOLDS | none |
| 24 | Separation-scope statements (L770-L775) | method scope | - | HOLDS as scoped | none |

No claim FAILS. No claim needs a correction of a bound.

## 9. Novelty verdict per new input

- N1, first-entrance pricing (1): (a) proved (given p, Q) and new in the lane. Reason: no stopped or first-entrance
  price on file; row 2194 used the unrestricted A = 6000. It is a new tool, not an input to a form.
- N2, separated holes and footprint (6): (a) proved and new; a refinement of row 2159's placement (distance > 3,
  periods >= 26) to distance > 50 at periods >= 10^9.
- N3, bare fold (4) through 0.8165: (a) proved (given the cited walk inputs) and new; no outside full expansion above
  0.3626 (team beta) is on file. It moves the bare strong end on even periods >= 10^9. It is not progress toward a
  form: fixed bare coupling, no family cutoff. [rule 14 (b)]
- N4, effective-action class (2)-(3) with zeta = 10^-14, cells e^{-52n}/2, adjoint addition: (a) proved and new; it
  strengthens row 2194's class (24108 to 52, head 0.816009490 to 0.8165) on periods >= 10^9. Entry into the class is
  N5.
- N5, terminal-action condition (12): (c) equivalent to E(r) on SA up to a fixed enlargement of r (section 4).
  [rule 14 (b)]
- N6, local spectral projection (13), (14), (20), (23), (24): (a) proved and new in the lane. The outside thread
  heat19 (OpenAI GPT-6.2 Codex heat worker, 2026-12-15, unreviewed) has an earlier global compression with rank
  exponential in N log beta and absolute excess errors; the local version with log rank o(N) and relative trace
  errors is different. It is a tool; its open input is N7.
- N7, (25): (c) equivalent to E(r) (SeedSA) on SA up to the factor 2 in r (section 4). [rule 14 (b)]
- N8, frames and global Gaussian comparison (26)-(32): (a) proved; an improvement of rows 1151/1153 (error beta^-nu,
  nu < 3/8, against beta^{-1/4} log^{3/2}; any s >= 3 against s <= beta^{1/4} boxes). Method credited to Chatterjee;
  not compared with his published rate. Reaches no form: the h(D) bound diverges. [rule 14 (b)]
- N9, (37)-(39): (a) exponent improvements, 3/16 to below 9/32 (thermal density, row 1153 (4)) and 1/16 to below
  9/32 (rank). Reaches no form.
- N10, (40): (a) extension of row 1153 (5) from m << beta^{1/16} to m <= beta^eta, eta < 3/32. Same limits.
- N11, (41): (a) proved and new in the lane as a written statement; the phenomenon (U(1) is one-dimensional, finite
  groups freeze at weak coupling) is classical. No consumer.
- N12, K3 spectator: not new. BRIEF-2486 lines 259-262 list it as on file: a decoupled two-state factor (rows 2214,
  2334, 2434), and "a factor c per connected torus adds 15 log c"; the return's limit 15 log 2 is that case with
  c = 2. Outside, the same point is S2 Proposition 7.70 (Bhattacharjee, Bhattacharya, Lockwood, Romanov, Sessford,
  Singha Roy; Zenodo 5.2.0, 2026-11-13, per outside-port-2026-12-12.md L124). [rule 14 (b)]
No open input of the return is checked strictly weaker than a form.

## 10. First unproved step

The return's OPEN step (L818-L822), verbatim in content: for fixed admissible SA data, a fixed positive integer r
and infinitely many k such that, at D = r L^k and the common beta_k,
16 log Zhat_D - log Zhat_{2D} <= 1/100 + 16 log(1 - D^4 q^-3 e^{-beta_k q^3}),
with Zhat_n = Tr[(P T_{n^3} P)^n] on physical states and q = L^{ceil(5 log_L beta_k)}. This is (25). It is the form
E(r) (SeedSA, row 2344) on SA, up to the factor 2 in r and a slack that tends to zero (section 4). The other route's
open condition (12) is also E(r) up to a fixed enlargement.

## 11. What this check did not do

- I did not redo the walk enumerations behind p, Q, P < c0 and U (rows 2165, 2186); row 2187 checked them (FINISH
  row 2187: own tables, own exact-rational price), and row 2197 checked row 2194 relying on them. Rows 2187, 2197 and
  this check are all Claude Opus 5.5, so they are not independent of each other on those inputs.
- (17)-(18) and (29) were checked at main-step level; the chart Taylor constants and the swap/marking constants were
  not re-derived one by one. gap-solve5-check-opus.md L65-L142 was not read.
- I did not read Chatterjee's published paper, rows 780, 783, 843, 1948, 1953, 2080 or 2206 (used as CITED by
  their record descriptions in the brief and in outside-port-2026-12-12.md), nor any committee report or other check
  of this return.
- Floating-point Bessel values (scratch/bessel_guide.out) are GUIDES only.

RESULT: Every PROVED claim of row 2486 HOLDS at its stated scope; none FAILS and no bound needs correction. (4) HOLDS given the cited walk inputs of rows 2165/2186/2194 (checked by rows 2187 and 2197, not redone here): |Phi_2(D;beta)| <= 128 C D^4 e^{-D/160000} < 1/1000 for the bare unnormalized SU(2) Wilson measure at every 0 <= beta <= 0.8165 and every even D >= 10^9, also for the class (2)-(3) with cells e^{-52n}/2 (row 2194 had 24108); this is a proved statement strictly inside the band, (0.816009490, 0.8165], at strong and fixed bare coupling and at no SA, October or November cutoff, and it moves the bare strong end to 0.8165 only on even periods >= 10^9 (0.816009490 stays for periods 26 to 10^9). (24) HOLDS at the SA physical sides D = r L^k for every fixed r and all late k (constants not explicit), with log rank (39), sigma < 9/32; (31) HOLDS for n >= beta, s >= 3 with error C_nu V beta^-nu, nu < 3/8; (26)-(41) and the K3 spectator HOLD; the Lean 4.36.0 replay of the 14 arithmetic theorems shows only propext, Classical.choice, Quot.sound, and an independent exact-rational rebuild reproduces every margin. The new proved tools (first-entrance pricing (1), separated holes (6), the local spectral projection (13)-(23), the frame and Gaussian comparison (26)-(32), the diagnostic (41)) are new in the lane, but none is progress toward a form: no open input is checked strictly weaker, (12) and (25) are each equivalent to E(r) (SeedSA) on SA up to a fixed enlargement of r (rule 14 (b) applies to these verdicts), and no step toward a form tells SU(2) apart from weak U(1), weak 5D SU(2), finite subgroups, twins, slabs or a spectator. First unproved step: (25), 16 log Zhat_D - log Zhat_{2D} <= 1/100 + 16 log(1 - D^4 q^-3 e^{-beta_k q^3}) at D = r L^k for one fixed r and infinitely many k, which is the SA seed E(r) up to the factor 2 in r and a vanishing slack.
