# Row 2347 check: the sparse Haar Wilson inequalities of row 2346

Status: complete.

Checker: Claude Opus 5.5 (Claude agent on the laptop, fresh session). Brief: `~/ym4d-lead/prompts/cmteu-check-sparse-haar.txt`, carried out as written. Source under check: `LANE/library/cmteu-sparse-haar.md` at commit 2c6d3dbb3c5255d9ac9987af9c42fa2bd5632b0a (the file is unchanged since that commit; equation numbers below are the source's). LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`. I re-derived each decisive step from the pinned release definitions before reading the source's version of it. I did not use the author's quadrature. No other model checked this note.

## Verdicts

| Claim | Verdict | Basis |
|---|---|---|
| (2) local log density for the whole log weight, including the minimized action | HOLDS | PROVED on paper from three release statements (below) |
| (1)–(3) continuation from the cold interval to full Haar | HOLDS, constants as stated | PROVED on paper |
| 1a. Window b <= n <= eta b^(5/4), from (4)–(6) | HOLDS | PROVED on paper |
| 1b. Window b <= n <= eta_1 b^(4/3), from (15)–(17), and n = 8bL | HOLDS | PROVED on paper |
| 1c. Row 2338 scalar allowance on the same K | HOLDS | CITED row 2338 Claims 2–3; b is chosen above its threshold |
| 2. Unbounded sides, at most rho n marks, everything else pinned | HOLDS | PROVED on paper |
| 2'. Extension with the other marks on matched cold-arc laws (lines 201–205) | HOLDS | PROVED on paper |
| 3a. Low orders j <= J_* of the Moebius sum (9) | HOLDS | PROVED on paper from (7), (8), (10) |
| 3b. Uniform decay of (14) under arbitrary full-Haar deletions would suffice | HOLDS as an implication. The hypothesis is open | PROVED on paper |
| (14) proved bound | HOLDS with its explicit loss e^(C_1 m) in m = abs(S)+2; it does not give 3b's hypothesis | PROVED on paper |
| (12) and the matched-states paragraph | Outside the verdict (no verdict uses them) | not checked |
| Pressure identity and the 8/1000 location | HOLDS (identity); location stated below | PROVED on paper |

No equation fails. I found no step that needs a changed constant, and no loss of uniformity in n, k or b beyond what the source itself states. The dependence on g0 is real: b depends on g0 through W'. The claims state this order.

## Sources read (release 3932084a9b82fc79466b4a2faad9ec032b637445)

The release checkout from row 2343 is in my session scratch (`cmteu-check-coarse-links/sa-release`, `git rev-parse HEAD` = the pin). All paths begin at `YM4 Lean/YangMills/Construction/`.

- ClusterExpansionOfAStep/FieldsOnATorus.lean 32–33 (probability Haar), 39–49 (holonomy; curvature = norm of holonomy minus 1; IsCold s W: every curvature < s, strict), 63–68 (perturb, mixedDeriv), 75–77 (OffsetInBox, BondOffsetInBox: both the source offset and the target offset lie in the box).
- ClusterExpansionOfAStep/EffectiveDensityOfAStep.lean 10–17 (weightRate = rt/2^10; weight m = max(1, (m/n1)^16000) exp(weightRate m) >= exp(a m); centered f n y U = f n y U - f n y 1), 19–22 (FieldsAgreeNear), 29–51 (ColdExpansion: form, local_density with bound p.E/p.weight m, k <= 2 including k = 0), 230–238 (HasExpansion: one f for all sides).
- ClusterExpansionOfAStep/FamiliesAtConstantCurvature.lean 9–26 (IsCurvatureFamily, local_density with C/l.weight m, k <= 2).
- ClusterExpansionOfAStep/SharesAreACurvatureFamily.lean 10–21 (LevelSharesFormCurvatureFamily: for T admissible, y >= T.floorMin and every t, the family levelShareFamily T.coupling T.side (t+1) is a curvature family with C_sh = weightGrowthSup T.rt T.n1 * maxOfFirstFour T.N, and on cold V with n >= T.n0 the sum of its centered values is actionAtLevel T.coupling T.side (t+1) univ V).
- TheStatementsProvedTogether/FromThirdOrderOfTheStepProof.lean 120–121 (theorem level_shares_curvature_family, no hypotheses in its statement).
- ClusterExpansionOfAStep/ParametersOfARenormalizationStep.lean 71–89 (stepParameters copies coupling, side, threshold, rt, n1, E, n0, B from T; weight does not depend on y), 90–126 (Admissible: sigma_pos, sigma_one: 0 < sigma <= 1; L odd; fits).
- ClusterExpansionOfAStep/LumpsOnATorus.lean 52–78 (partitionFn, bondKernel exp(s Re(Wbar V^-1))/partitionFn(s norm Wbar) with s = coupling * x, averagedKernel = (1/abs BC(W)) sum over B of the product over all bonds, kernelImage).
- Record: LANE/library/cmter-check-flat-flow.md (row 2338, Claims 1–3), LANE/library/cmteu-check-coarse-links.md (row 2343: deletion identity, one-bond bound, expansionAlongFlow, mixedDeriv of order 0).

## The test: independent integration against periodic repetition (PROVED; arithmetic Lean-checked)

Take f(u) = 1 + eps c(u), c = Re tr u/2, 0 < eps < 1. Under probability Haar, c has the semicircle law on [-1,1], so E c^(2j) = Cat_j/4^j and odd moments vanish. Sixteen independent copies give (int f)^16 = 1. One repeated copy gives int f^16 = sum_j C(16,2j) eps^(2j) Cat_j/4^j > 1 (Jensen; strict because c is not constant). At eps = 1/2 the value is 76404753291/2^31, about 35.6 (Lean: repeated_value, repeated_gt_independent).

Carried through the tile comparison (4). For a product density w_n(v) = prod_e f(v_e) with no interaction, the large density is X(v) = prod over large marks of f(v_e), and the tile product is Y(v) = prod over tiles i of w_n(v restricted to tile i) = X(v). So int X = int Y = (int f)^(16 (n/b)^4). A comparison only on periodic lifts (all sixteen tiles equal) would instead integrate to (int f^16)^((n/b)^4). Equation (4) compares X(v) and Y(v) at every large configuration v, with each tile carrying its own values. Its right side integrates against the product Haar of all (2n/b)^4 large coordinates, and int Y = W_n(A_n)^16 exactly. So (4) concerns the actual independent integral. It passes the test. Row 2343 Claim A (periodic lifts only) does not.

## (1): the last bond kernel (PROVED)

Fix k >= 1, p = T.stepParameters y, x' = x_(k-1), D' = flowFunctional at k-1 on side nL. By LumpsOnATorus.lean 60–78,
F_n(V) = int D'(W) abs(BC(W))^(-1) sum_(B in BC(W)) prod_c K_c(W,B;V_c) dW,
with K_c = exp(s Re(m_c V_c^(-1)))/partitionFn(s norm m_c), s = h = coupling * x', m_c = contourMean(W,B,c), norm m_c <= 1. The base B is chosen once per W and is shared by every bond factor. Write V = (v_S, 1). For each (W,B), prod_c K_c(V) = prod_c K_c(1) * prod_(e in S) exp(h[Re(m_e v_e^(-1)) - Re m_e]). Divide by F_n(1) > 0. Then
w_n(v_S,1) = E_P exp(h sum_(e in S) [<m_e,v_e> - <m_e,1>]),
with P(dW,B) = D'(W) 1_{B in BC(W)} abs(BC(W))^(-1) prod_c K_c(W,B;1) dW / F_n(1), a probability law on (previous field, base). Each volume has its own law. For a unit v, Re(m v^(-1)) = Re(m conj v) = m_0 v_0 + m.v, a real-linear function of the four coordinates of v. Bounds: abs(<m,v> - <m,1>) <= 2 norm m <= 2, so e^(-2h abs S) <= w_n <= e^(2h abs S). The step bound x_(k-1) <= x_k + 2B (expansionAlongFlow, CITED row 2343) and x_k <= W' (row 2338) give h <= H = coupling (W' + 2B) on K.

Strip domination per changed occurrence. Put v(z) = cos(z t) + u sin(z t), 0 <= t <= pi, u unit imaginary. The linear extension gives <m,v(z)> = m_0 cos(zt) + (m.u) sin(zt). For z = s + i r: Re<m,v(z)> = cosh(r t)[m_0 cos(st) + (m.u) sin(st)], and the bracket has absolute value at most (m_0^2 + (m.u)^2)^(1/2) <= 1. So for abs(r) <= 2 each changed factor has modulus at most exp(h(cosh(2 pi) + 1)). The integrand is entire in z and is bounded on compact strips uniformly in (W,B), so the pinned expectation is entire (dominated convergence and Morera). Unchanged occurrences contribute 1. This uses the joint measurability of the kernel integrand in (W,B), which the release supplies through kernelImage and MassOfTheFlow (CITED; I did not re-derive it).

Cold interval. For real z in [0,tau], tau = sigma/(8 pi), each changed link is within angle pi tau = sigma/8 of 1, so norm(v - 1) = 2 sin(angle/2) <= sigma/8. A plaquette holonomy is a product of four unit quaternions; norm(abcd - 1) <= sum of norm(each - 1) because left multiplication by a unit is an isometry. So every curvature is at most sigma/2 < sigma. The field is cold in the strict sense of IsCold. Admissible gives 0 < sigma <= 1, so tau < 1.

## (3): propagation from [0,tau] to z = 1 (PROVED; one-line route note)

Let g = X - Y, entire, real on R, abs(g) <= M on abs(Im z) <= 2, abs(g) <= eps on [0,tau]. Nodes x_i = i tau/d, 0 <= i <= d. Lagrange basis at 1: abs(l_i(1)) = prod_(j != i) abs(1 - x_j)/abs(x_i - x_j) <= (d/tau)^d/(i!(d-i)!). Sum over i: (d/tau)^d 2^d/d! <= (2e/tau)^d = P^d, using d! >= (d/e)^d. Remainder: g real and smooth on [0,1], so g(1) - p_d(1) = g^(d+1)(xi)/(d+1)! prod(1 - x_j) with xi in [0,1]; Cauchy on the radius-2 disk about xi (inside the strip) gives at most M 2^(-(d+1)).

Put x = log(M/eps)/log(2P), d = floor(x), theta = log 2/log(2P). Then P^d eps <= P^x eps = eps (M/eps)^(1-theta) = M^(1-theta) eps^theta, since log P/log(2P) = 1 - theta and P > 1. And M 2^(-(d+1)) < M 2^(-x) = M^(1-theta) eps^theta. So abs(g(1)) <= 2 M^(1-theta) eps^theta. Route note: the cruder estimate P^d eps <= M 2^(-d) gives the constant 3, not 2. The step through P^d <= P^x is needed for 2. The source's text is compatible with it. Degree zero (x < 1): abs(g(1)) <= eps + M/2 <= 2 M^(1-theta) eps^theta, since (M/eps)^theta = 2^x < 2. The cases eps = 0 and eps > M are as stated.

Logs. On [0,tau] both weights lie in [e^(-2Hq), e^(2Hq)], so abs(X - Y) <= e^(2Hq) abs(log X - log Y) <= e^(2Hq) E_0 = eps. At z = 1 both weights are >= e^(-2Hq) (real and positive), so abs(log X(1) - log Y(1)) <= e^(2Hq) abs(g(1)) <= 2 e^(2Hq) M^(1-theta) e^(2Hq theta) E_0^theta <= 4 exp(Hq(2 + 1 + cosh 2pi + 2)) E_0^theta = 4 e^(C_1 q) E_0^theta, with C_1 = H(5 + cosh 2pi). This uses M >= 1 and theta <= 1. Only the weights are continued; real logs are taken only on the real axis where the weights are positive. No zero-free region is needed.

Integration. If the cold bound is uniform in the target values, X(1) <= e^delta Y(1) and Y(1) <= e^delta X(1) hold at every target configuration, with delta the right side of (3). Integrating against any common positive measure of finite nonzero mass gives the same bound on the log ratio of the integrals. A measurable choice of (t_e, u_e) exists (t = arccos v_0, u = imaginary part normalized, a fixed axis at plus or minus 1). The Haar cap near -1, E_eps = {angle > pi - eps}, has mass (2/pi) int_(pi-eps)^pi sin^2 t dt > 0, so restricting the common measure to caps on any marks keeps the bound. This is the legitimate use of a positive-measure cap near -1. Verdict on (1)–(3): HOLDS; no constant changes.

## (2): which source facts give the whole-log local density (PROVED from CITED statements)

1. expansionAlongFlow (row 2343) gives HasExpansion p k x_k D_k, hence one f with ColdExpansion p k x_k D_k f for every side n >= p.n0. ColdExpansion.form: on cold U, log w_n(U) = -x_k actionAtLevel(coupling, side, k, univ, U) + sum_z centered f n z U.
2. level_shares_curvature_family (FromThirdOrderOfTheStepProof.lean 120–121) at t = k - 1 (positive depth k >= 1 is needed here): on cold U with n >= T.n0, actionAtLevel T.coupling T.side k univ U = sum_z centered share(n,z,U), and the share family has the order-0 local_density bound C_sh/weight(m).
3. stepParameters copies coupling, side, threshold, rt, n1, n0 from T (ParametersOfARenormalizationStep.lean 71–89). So the action, the cold threshold, the side bound and weight are the same objects in 1 and 2.

Put d(z,U) = centered f n z U - x_k centered share(n,z,U). Then log w_n(U) = sum_z d(z,U), and d(z,1) = 0 by centering. The order-0 clause of both local_density statements (k = 0 is allowed; mixedDeriv of order 0 is the value, row 2343 step A7) gives, for cold U, U' on sides n, n' >= n0 that agree on the radius-R bond box about z, z' with 2R + 2 < min(n,n'):
abs(d_n(z,U) - d_n'(z',U')) <= (p.E + x_k C_sh)/weight(R) <= C_d e^(-aR), C_d = p.E + W' C_sh, a = rt/2^10.
It applies on one torus (n = n') and across tori. Without fact 2 the action term -x S(U) has no local decomposition and only centered f is controlled. Note: BondOffsetInBox requires both endpoints in the box. So agreement is needed only on bonds whose source is within R, and a mark at sup distance > R from z is not seen. All margins below use this.

## Claim 1a: the window b <= n <= eta b^(5/4) from (4)–(6) (PROVED)

Tiles. Large torus side 2n; in each coordinate the two intervals start at -b/2 and n - b/2. Reduction mod n maps each of the sixteen tiles bijectively onto the small torus and its marks onto A_n. Each large mark has its own value. Take R_b = b/8 (b is a multiple of 8L). At a large site z in tile i compare with the site pi(z) of the small field built from tile i. If the box about z stays in tile i, the two boxes have the same values (the small box is the injective image, since 2R_b + 1 < n). If it crosses a face in coordinate i, every source in it has that coordinate within 2R_b + 1 of the face coordinate, which is -b/2 mod b; since 2R_b + 1 < b/2 (Lean: tile_margin), no source in it is a mark. The same holds for the small box mod n because b | n. So both fields are 1 there. Thus E_0 = C_d (2n)^4 e^(-ab/8) on [0,tau] for log X - log Y, X = w_2n, Y = prod_i w_n^(i). Each side has q = (2n/b)^4 changed occurrences. (3) and the integration step give (4).

Window. With eta = (theta a/[512(1 + C_1)])^(1/4) and n <= eta b^(5/4): (2n/b)^4 <= 16 eta^4 b, so C_1 (2n/b)^4 <= theta a b/32, and (2n)^4 <= 16 eta^4 b^5. Then (4) <= 4 (16 C_d eta^4 b^5)^theta e^(-3 theta a b/32), which is (5). A b satisfying (5) exists by exponential decay. eta b^(1/4) >= 16L puts n = 8bL and 16bL in the window. Side conditions: n >= b >= L n0 >= n0, 2R_b + 2 < n (Lean: box_b). Order: table, g0, then W', k0 >= K0, then H, C_d, C_1 (g0-dependent) and a, theta (table only), then b, then any aligned n in the window, in any order with k in K = {k >= max(1,k0)}. HOLDS.

## Claim 1b, 2, 2': cold mixing, rank telescoping and (17)

(15) PROVED. For four cold choices at e != f with any common cold background: at each site y let the farther of e, f be at distance s_y > R_y = floor(s_y/2) (s_y >= 1 because sources are distinct; Lean: box_split_lt). Changing only the farther coordinate, for each of the two values of the nearer one, costs at most C_d e^(-a R_y) by (2) on one torus (2R_y + 2 < n for n >= 8, Lean: box_split). Sum over y: e^(-a s_y/2) <= e^(-a D/8) e^(-a d(y,e)/4), and the lattice sum gives C_2 = 2 C_d e^a sum_v e^(-a abs(v)/4). So T_ef = C_2 e^(-a d(e,f)/8). Also (8) for general groups, by the same argument with sum over sources of the nearer group.

Conditional laws. In the Gibbs law with density e^(L_n) relative to the product of the cold reference laws, the log likelihood ratio of the conditional at i under a change at j has oscillation in v_i at most T_ij. So the normalized ratio lies in [e^(-T), e^T] and the total variation is at most 1 - e^(-T) <= c_ij = e^(T_ij) - 1 <= A_0 e^(-2 gamma d(i,j)), A_0 = e^(C_2) - 1, 2 gamma = a/8 (convexity on [0,1]). With b chosen so that A_0 sum_(u != 0) e^(-gamma b abs(u)) <= 1/2, every weighted row sum on the grid is at most 1/2 (minimum-displacement representatives of grid sites are b times distinct nonzero lattice vectors).

Heat-bath coupling. Start from mu (f = a_f) times mu' (f = b_f); random-site heat-bath updates with the maximal coupling of the two conditionals keep the marginals mu and mu'. The new disagreement probability at i, given that i is chosen, is at most c_if + sum_j c_ij p_j (triangle inequality in total variation, changing f and then each differing coordinate). With Q = max_i e^(gamma d(i,f)) p_i: e^(gamma d(i,f)) c_if <= A_0 and sum_j c_ij e^(gamma d(i,j)) e^(gamma d(j,f)) p_j <= Q/2. So Q_new <= (1 - 1/(2 abs S)) Q + A_0/abs S, and the bound tends to 2 A_0. At each finite time the pair is a coupling of (mu, mu'), so the limit bound applies to the expectations. No limiting coupling is used.

(16) PROVED. G_e = int exp[L(v_e,.,v_f) - L(1,.,v_f)] d lambda_e lies in [e^(-2H), e^(2H)], and its oscillation in coordinate i (i in S or i = f) is at most e^(2H) T_ei (mean value theorem on the exponent). E_mu G_e is the insertion ratio. So abs(log ratio(a_f) - log ratio(b_f)) <= e^(4H)[T_ef + 2 A_0 sum_i T_ei e^(-gamma d(i,f))] <= C_4 e^(-gamma d(e,f)), using d(i,f) >= d(e,f) - d(e,i). With the row condition, C_4 <= 2 e^(4H) C_2, which does not depend on b. Integrating f is a convex combination of fixed-value ratios with weights Z(1,v_f) > 0. This is (14) uniformly in every cold-arc background.

What (16) gives. (i) Two full-Haar insertions among any number of cold-background links: the background-averaged normalized weight is of form (1) under the tilted probability law, with strip and lower bounds only from the two distinguished links (q = 2). On [0,tau], (16) with point measures bounds the mixed log difference by C_4 e^(-gamma d). (3) then gives 4 e^(2 C_1) C_4^theta e^(-theta gamma d(e,f)) pointwise in the two target values, including both at -1 and restricted to caps. HOLDS. (ii) On an already full-Haar background: nothing. (15) needs every background link cold, because (2) is a statement on cold fields only. A hot background link must itself be continued, which costs e^(C_1) per link in (3). This is exactly why 3b's hypothesis is open.

Rank telescoping (PROVED). Fix t in [0,tau]; all marks are Haar mapped to v(t), others pinned. With iid uniform ranks, log I_A(k,n;t) = sum_e E d_e(S_<e). Truncate S_<e to the ball of radius R = floor(n/16) about e: adding the far marks one at a time costs at most sum over grid points at distance > R of C_4 e^(-gamma d) <= C' e^(-gamma R/2) (a Z^4 sum, b-free). Couple the ranks in the two balls (bijective under pi since 2R < n). On the matched selected set T and its lift, the cold tile comparison of (7) (all marks within R < n/8 of the root, the other fifteen tiles compared with identity fields; Lean: cluster_margin) bounds the pointwise log difference by C_d (2n)^4 e^(-aR), whatever abs(T) is, and the same bound passes to the integrals. Apply it to T and T + root. Summing over the (2n/b)^4 large roots accounts for the factor sixteen: 16 log I_A(n;t) is the sum over large roots e' of the small-root term at pi(e'). Result: abs(16 log I_A(k,n;t) - log I_A(k,2n;t)) <= C_5 n^8 e^(-alpha n), alpha = min(gamma/32, a/16) = a/512, with C_5 built from C_4, C', C_d, H and absolute lattice sums. C_5 and alpha are fixed before b; b only has to satisfy the row condition, which does not feed back into C_5.

(17) PROVED. I_A(k,n;z) = int w_n(v(z)) dHaar(v) is entire (strip domination, Fubini), real positive on R with the bounds of (1); likewise I_A(k,n;z)^16, both with q = (2n/b)^4 occurrences. Apply (3)'s interpolation to g = I_A(k,2n;z) - I_A(k,n;z)^16 with E_0 = C_5 n^8 e^(-alpha n). At z = 1, v(1) = v. So abs(Delta_A) <= 4 e^(C_1 (2n/b)^4) (C_5 n^8 e^(-alpha n))^theta.

Claim 1b HOLDS. With eta_1 = (theta alpha/[32(1+C_1)])^(1/3) and n <= eta_1 b^(4/3): C_1 (2n/b)^4 <= 16 C_1 eta_1^3 n <= theta alpha n/2, so abs(Delta_A) <= 4 C_5^theta n^(8 theta) e^(-theta alpha n/2) <= 1/1000 for n >= b by the choice of b. eta_1 b^(1/3) >= 16L includes n = 8bL with (8L)^4 small and 16 (8L)^4 = (16L)^4 large independent Haar links (Lean: marks_small, marks_large, marks_sixteen). The scalar row 2338 allowance holds on the same K because b >= max(n_A(g0), n_1) (CITED row 2338 Claim 3: abs A(k,n) <= C_* n^4 e^(-a_* n) for L | n, n >= n_A(g0), k >= K0; decreasing in n).

Claim 2 HOLDS. For S_n in A_n with m_n marks and S_2n = pi^(-1) S_n, the mixing, (16) and rank argument run on the subsets: removing sites only lowers row sums, and the rooted balls of pi^(-1) S_n project bijectively onto those of S_n. The number of large roots is 16 m_n <= (2n/b)^4, so the same C_5, alpha serve. (17) with q = 16 m_n and m_n <= rho n, rho = theta alpha/[32(1 + C_1)], gives 16 C_1 m_n <= theta alpha n/2 and abs fold <= 4 C_5^theta n^(8 theta) e^(-theta alpha n/2), uniformly on K and all aligned n >= b. This is only for pi^(-1) S_n upstairs; another upstairs set is not covered.

Claim 2' HOLDS. With the other marks drawn from laws supported on the arcs {v(t) : 0 <= t <= tau} and matched under pi: divide each entire weight by its own z-independent baseline (distinguished marks pinned at 1). The quotient is of form (1) under a tilted probability law, with 16 m_n changed occurrences. On [0,tau] the cold fold of the joint integral and of the baseline each obey C_5 n^8 e^(-alpha n) (same rank argument), so the quotient's fold is at most 2 C_5 n^8 e^(-alpha n). (3) and adding back the baseline fold give C_5 n^8 e^(-alpha n) + 4 e^(16 C_1 m_n) (2 C_5 n^8 e^(-alpha n))^theta.

## Claim 3: low orders and the conditional (PROVED)

(7): one box. Marks within n/8 of a small site, lifted once; one tile centred there; the other fifteen tiles compared with identity fields; R = floor(n/16) (Lean: box_n16, cluster_margin). E_0 = C_d (2n)^4 e^(-a floor(n/16)), q = j. HOLDS, pointwise in target values and after Haar or cap integration.

(8): two groups on one torus. HOLDS as shown under (15), with C_2 as stated and abs(U) <= j.

Matching in (9)–(10). Join sources at distance <= t = floor(n/(128 j)). A connected small j-set spans less than n/8 along any tree, has exactly sixteen connected lifts (one per lift of a root; cycles of length < n cannot wind), and every connected large set projects injectively (two points with one image differ by n in some coordinate, which a path of length < n cannot do). Large sets that are disconnected, including those with a repeated image or with a connected image, are counted with the disconnected sets. For a disconnected set, subtracting log W(T cap U) + log W(T cap V) sums to zero against the Moebius signs because the other group is nonempty (alternating binomial sums vanish; finite instances Lean-checked as alt_sums). The remaining terms obey (8) with D > t. Counting gives (10) with c = a theta/1024 up to floors, and (11). For J_* = floor(lambda sqrt(n/log 2n)) with lambda^2 < c/4 (the source's lambda < sqrt(c/8) is sufficient), the exponent (4j+4) log 2n + Cj - cn/j increases in j and at J_* is at most (4 lambda - c/lambda + o(1)) sqrt(n log 2n). HOLDS, same b, all k in K, unbounded aligned n.

(14) proved bound: 16 e^(C_1 m)(C_2 m)^theta exp(-a theta d(e,f)/(16 m)), m = abs(S) + 2, by splitting the component of e (edge length d/(2m)) in the four weights with (8). HOLDS. It depends on m, so it is not the uniform hypothesis.

3b, the implication. Assume abs(d_e(S+f) - d_e(S)) <= C e^(-gamma d(e,f)) for all grid subsets S on both tori, uniformly in n and k in K (full-Haar deletions, other marks pinned). Rank telescoping on the full-Haar system, truncation at R = ceil((12/gamma) log n): per-root error C' e^(-gamma R/2) <= C' n^(-6). Matched balls: (7) with j <= (2R+1)^4 + 1, twice, costs 8 e^(C_1((2R+1)^4 + 1)) [C_d (2n)^4 e^(-a floor(n/16))]^theta, which is exp(O((log n)^4) - a theta n/16). Times (2n/b)^4 roots, both tend to 0. So Delta_A -> 0 along aligned n, uniformly on K, and (13) is paid for large n. HOLDS as an implication. The hypothesis is not proved anywhere in the source or in my check; (16) gives it only for cold-arc backgrounds.

## If only the cold-mixing argument (15)–(17) failed

Survive: (1)–(3), (2), (4)–(6) with Claim 1a (the b^(5/4) window, still containing n = 8bL and 16bL), (7), (8), (10), (11), Claim 3a, (14)'s m-dependent bound and the implication 3b. Fall: Claim 1b (the b^(4/3) window), Claim 2, Claim 2', and the two-insertion bound in an extensive cold background.

## Outside the verdict

(12), the matched-states paragraph and the T_n - T_2n display (lines 117–135, beyond the cap statement for (7)–(8)) are not used by any verdict above. I did not check (12)'s normalization or label integral. The cap use of (7)–(8) is in the verdict and needs only measure restriction.

## Pressure identity and where 8/1000 suffices (PROVED)

MassOfTheFlow (CITED) gives int F_n dHaar = Z_n = Z_(beta_k)(n L^k) > 0, F_n(1) > 0, and W_n(A_n) >= e^(-2H abs A_n) > 0. So B_A = Z/(F(1) W_n(A_n)) > 0 and log Z = log F(1) + log W_n(A_n) + log B_A on each torus. Applying delta f = 16 f(n) - f(2n): delta log Z = delta log F(1) + Delta_A + delta log B_A. By row 2343's identity, B_A = W_n(all)/W_n(A_n) = E_(P_A)[prod_(c not in A) Q_c] under the A-tilted law. The winding control in the source (B_A = 2 on each torus, delta log B_A = 15 log 2, Delta_A = 0) is consistent with this identity and shows that the complement can carry the whole fold.

Where an upper bound delta log B_A <= 8/1000 suffices for the entrance delta log Z <= 1/100: for fixed g0, at every k in K and every aligned n with b <= n <= eta_1 b^(4/3) (in particular n = 8bL and n = 16bL, and the sub-window n <= eta b^(5/4) if only 1a is used), because there abs(delta log F(1)) <= 1/1000 and abs(Delta_A) <= 1/1000. Only an upper bound is needed. With S_n in place of A_n (Claim 2, abs S_n <= rho n, pi^(-1) S_n upstairs) the same split holds at every aligned n >= b on K, with B_S = Z/(F(1) W_n(S_n)); that complement is all but at most rho n links. No estimate of either complement is claimed here. Row 2338 records (ARGUED, CITED) that the total target is expected to fail at cold sides in the perturbative range; nothing here changes that.

## Lean and numerics

No release declaration was built or replayed. I found no compiled release; row 2306 records that it cannot be imported on the Mini. Release statements are CITED by file and line at the pin.

Lean 4.36.0 kernel on the Mac mini, core Lean only, `omega`, `decide` and proof terms; no sorry, no native_decide. File `cmteu-check-sparse-haar/SparseHaarArith.lean`, SHA-256 0bf3498af4b9e9ab53e4d85018baea011f2bd48f2363b818cf9ea16288c954df, folder "/Volumes/SANDISK SSD/lean-replay/r2347". Free memory before the run: 56% (check), 57% (at launch). `lean -j1 -M 4000`, rc 0, 4.5 s wall. Verbatim output (`cmteu-check-sparse-haar/sparsehaar.out`):

```text
'SparseHaar.volume_ratio' depends on axioms: [propext]
'SparseHaar.marks_small' depends on axioms: [propext]
'SparseHaar.marks_large' depends on axioms: [propext]
'SparseHaar.marks_sixteen' depends on axioms: [propext]
'SparseHaar.tile_margin' depends on axioms: [propext, Quot.sound]
'SparseHaar.box_b' depends on axioms: [propext, Quot.sound]
'SparseHaar.box_n16' depends on axioms: [propext, Quot.sound]
'SparseHaar.box_split' depends on axioms: [propext, Quot.sound]
'SparseHaar.box_split_lt' depends on axioms: [propext, Quot.sound]
'SparseHaar.cluster_margin' depends on axioms: [propext, Quot.sound]
'SparseHaar.catalan_values' does not depend on any axioms
'SparseHaar.repeated_value' does not depend on any axioms
'SparseHaar.repeated_gt_independent' does not depend on any axioms
'SparseHaar.row_sums' does not depend on any axioms
'SparseHaar.alt_sums' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Scope: (2n)^4 = 16 n^4; (8bL)/b = 8L, 2(8bL)/b = 16L, (16L)^4 = 16 (8L)^4; 2(b/8) + 1 < b/2 for 8 | b; 2(b/8) + 2 < n for 8 <= b <= n; 2(n/16) + 2 < n; 2(s/2) + 2 < n for s <= n/2, n >= 8; n/8 + 2(n/16) + 1 < n/2 for n >= 16; Catalan numbers 0..8; the eps = 1/2 test numerator 76404753291 > 2^31; sum_i C(d,i) = 2^d for d <= 24 (the Lebesgue-sum identity); alternating binomial sums vanish for 1 <= m <= 24 (finite instances of the Moebius cancellation). Everything analytic (interpolation, (2), mixing, telescoping) is a hand proof.

Floating point (guide only, `cmteu-check-sparse-haar/guide.py`, `guide.out`; nice, one BLAS thread): the test value 35.5787 at eps = 1/2 and 1.3234 at eps = 1/10 against 1; semicircle moments 1/4, 1/8 by quadrature; the Lebesgue sum at 1 lies below (2e/tau)^d for tau in {0.05, 0.01}, d <= 20; the inequality abs g(1) <= 2 M^(1-theta) eps^theta holds for g = sin(wz), w in {1, 3, 10}.

## What I proved on paper

The test and its passage through (4); (1) with strip, cold-interval and lower bounds; the interpolation inequality and (3) with constant 2 and C_1 = H(5 + cosh 2pi); (2) from three CITED release statements; (4)–(6); (7); (8); (9)–(11) and J_*; (14)'s m-dependent bound; 3b's implication; (15); the total-variation, coupling and (16) steps with C_4 <= 2 e^(4H) C_2; the rank telescoping with alpha = a/512 and b-free C_5; (17); Claims 1b, 2 and 2'; the pressure identity.

RESULT: All checked claims of row 2346 HOLD as hand proofs from the pinned release; no equation fails and no repair is needed. Proved: (2) for the whole log density from ColdExpansion plus level_shares_curvature_family at positive depth; (1)–(3) with the stated constants; Claim 1 on b <= n <= eta b^(5/4) by (4)–(6) and on b <= n <= eta_1 b^(4/3) by (15)–(17), including n = 8bL with (8L)^4 and (16L)^4 independent full-Haar links, with row 2338's allowance on the same K (b chosen after g0); Claim 2 for abs(S_n) <= rho n with pi^(-1) S_n upstairs, and its cold-arc extension; Claim 3 low orders through J_*; and the implication from background-uniform decay of (14) to (13). If only the cold-mixing argument failed, the b^(5/4) window, (7)–(11) and the implication survive, and the b^(4/3) window and Claims 2, 2' fall. The first unproved step is unchanged: a bound on (14) uniform under arbitrary earlier full-Haar deletions (equivalently the signed higher-order sum (13) on the full grid at unbounded sides), and separately an upper bound of 8/1000 on the complementary fold delta log B_A on the window. Lean receipts cover integer facts only; no release declaration was replayed.
