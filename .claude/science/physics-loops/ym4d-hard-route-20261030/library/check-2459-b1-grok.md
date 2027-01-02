Grok 4.7, effort as launched, snapshot SHA-256 9f9e3d424bff95461ed86d92f9bd1d8935d7c62ac2efdf4e1ebe66d51768e033, not an audit.

Labels: PROVED means a complete written proof was checked here; CHECKED means this lane re-derived the step; CITED means taken from the snapshot or the pinned Lean tree without a full re-proof; GAP/FALSE are verdicts on the draft. No Lean replay: the scoped arguments use no new exact finite computation. No numerics.

Inputs not re-proved (used inside the scope): the block-kernel locality and equivariance (snapshot lines 21–36, CITED to RG/Patch.lean, RG/Block.lean, RG/History.lean at c1bb5a5); Wilson reflection positivity and the transfer spectral calculus (lines 47–128), except the pressure-monotonicity calculus at line 128, which was rechecked and holds; the conditional total-variation bound (74) (lines 1312–1445) and its inputs (13)–(52); the packet characteristic function (34)–(35) (lines 584–666); the local kernel (95)–(96) (lines 1711–1743). Where a scoped step only rearranges one of these, the verdict is conditional on that input.

# (91) and (92), lines 1592–1681

## (91) — HOLDS, given (74)

Statement, lines 1594–1599. For a represented SU(2) history with schedule condition S, at the actual top coupling β of each scheduled pair (P, N), with n = P d_N and f_β the Wilson pressure per lattice site,

0 ≤ A_β(n) := n^4 (f_β(n 1) − f_{β,∞}) ≤ C P^3 log(2P),

for every scheduled P and every sufficiently large N. Here f_{β,∞} is the infimum of f_β over all rectangles with integer sides at least 4, at that same β. C does not depend on P or N. The draft does not claim that C is independent of the fixed blocking level used in the proof, nor that β is matched across different scheduled periods. Both omissions are accurate (line 1599). The bound is on the top Wilson integral, not on a blocked partition function. It is explicit that the P^3 log P growth is too weak for the cube seed (54).

The proof (lines 1601–1652) was checked step by step.

- Collar density. The level-m marginal density of any set V of bonds, with respect to probability Haar, is the average of the product of the last-step noise densities on V only. Each noise density is at least exp(−O(b_{m+1})) everywhere, because the price lies in [0, 2]. Thus log p(v) ≥ −C_m |V| for every v, with C_m depending on the fixed level and not on P or N. CHECKED.
- Radius and errors. With r_h = ⌈b_h^{C_0}(√d_h + log(2P))⌉ and C_0 larger than the constant in (74), the summed reverse total-variation error is an arbitrarily small absolute constant, uniformly in P and in N > m. The dependence radius satisfies ρ ≤ C_m log(2P) and ρ < P/100 for late fixed m, uniformly in P, because ∑_{h>m} b_h^{C_0}/d_h → 0. CHECKED, using the shape of (74) only.
- Lift and local lemma. On the kP torus the periodic configuration multiplies the augmented weight by k^4. Interior refreshes and the 8^4 reverse-input updates each change the log ratio by a copy of a base change, because a radius-ρ factor meets at most one interior across a collar of width 4ρ. Bad-event dependence degree is at most 5^4(1+J'), including on the torus for every k ≥ 3. The symmetric local-lemma bound (lines 1639–1641) is the standard one and gives a factor exp(−O(k^4)) in the frozen integral, absorbed into the additive constant per cell. CHECKED.
- Unfreezing. Changing collar outputs changes only the last noise densities, by at most exp(O(|V|)) per cell. Integrating probability Haar produces log Z(kn 1) ≥ k^4 (log Z(n 1) − C_m(1+|V|)). CHECKED.
- Identification of the limit. Line 128 shows that, with the transverse spectrum fixed, t ↦ t^{−1} log ∑ λ_j^t is decreasing for t ≥ 2: if φ(t) = log ∑ λ_j^t and μ_j = λ_j/λ_0 ≤ 1, then (1/t) log(1+∑_{j>0} μ_j^t) has nonpositive derivative. So f decreases when any side increases. Therefore f(kn 1) decreases in k and its limit equals f_{β,∞}, not merely the infimum along cubes: any fixed rectangle is componentwise smaller than kn 1 for large k. Combined with |V| ≤ C_m P^3 log(2P) this is (91). CHECKED.

Uniformity in the cutoff holds because the collar is at the fixed level m. The top coupling β_N never enters the collar cost.

## (92) — HOLDS

Statement, lines 1656–1663. For the Wilson measure at the same β, on a rectangle r with even integer sides r_i ≥ n, and for 0 ≤ H_0 ≤ 1 supported on links with both endpoints in some box of side n/2,

E_r H_0 ≤ exp(A_β(n)) (E_{n 1} H_0)^{1/16}.

The argument (lines 1665–1679) uses only Wilson transfer and reflection positivity. It was re-derived.

Chessboard reflection across cuts, using E[F]^2 ≤ E[F ΘF] for a half-space function, produces ∏ K_i reflected copies, where K_i is the largest power of two with K_i(n/2) ≤ r_i. Thus K_i ≥ 2 and K_i > r_i/n. Compression one axis at a time uses Tr((DD*)^{K_i/2} T^{gap}) ≤ (Tr DD*)^{K_i/2} λ_0^{gap}, which holds because 0 ≤ T ≤ λ_0 I and the eigenvalues a_j of DD* satisfy ∑ a_j^m ≤ (∑ a_j)^m. The resulting power of Z(y') is exactly r_i/n, so the pressure factor is exp(V(y)(f(y')−f(y))). After four compressions the pressure increments telescope to at most f(n 1)−f(r) ≤ f(n 1)−f_{β,∞}, the prefactor V(r)/∏ K_i is at most n^4, and each compression contributes a square root, hence the exponent 1/16. CHECKED.

The remark that blocked observables are eligible when their cones fit in the box is a condition on later applications, not an extra claim in (92).

# (105), lines 1859–1955

## (105) — HOLDS, given (34), (35), (91), (92), (95)

Statement, lines 1861–1868. Under S, with a matched reference cube as in (104), for time length p ≥ P_0 and spatial periods M_i ≥ P_0, all multiples of four, at one top coupling β_N,

c V_s exp(−C p) ≤ log(Z(n)/λ_0^n) ≤ 2 log Z(n) − log Z(2n) ≤ C V_s,

with n = p d_N and V_s = M_1 M_2 M_3, uniformly in those lengths and in large N. The constants may depend on the fixed observation level m and on the reference.

Upper bound. e^{−p_i} = ∑ w_j^2 ≤ w_0 = λ_0^n/Z(n), because w_j ≤ w_0, so log(Z/λ_0^n) ≤ p_i. The comparison p_i ≤ C V_s is the slab mutual-information bound from the proof of (104) (lines 1841–1850), with the transverse volume in place of R^3. That proof was not re-derived; it is an input. The thin-slab bond count does not grow with p. CHECKED as an adaptation, not a re-proof of (104).

Lower bound, lines 1871–1944. The trace comparison itself was re-derived and holds:

- The normalized bits satisfy |u_i| ≤ 1/2, so |f_i| ≤ 2, and {F_J} is orthonormal in L^2(π). CHECKED.
- If q = ⟨v, A^r v⟩ and ‖v‖ ≤ 1, then q^k ≤ ⟨v, A^{rk} v⟩. CHECKED (Jensen on the spectral measure, with the missing mass put at eigenvalue 0).
- ∑_J ⟨v_J, A^{rk} v_J⟩ ≤ Tr(A^{rk}) ≤ Z(n)/λ_0^n, using orthonormality, that the conditional-expectation map is a contraction, and rk ≥ n. CHECKED. This is (108).
- log E ∏_i (1 + t f_i(X) f_i(Y)) ≥ ∑ E log(1 + t f_i f_i) ≥ b'(a t − 32 t^2) for 0 < t ≤ 1/8, by Jensen and log(1+z) ≥ z − 2z^2 on |z| ≤ 1/2. The calculus inequality was checked: its second derivative does not change the sign of the remainder on that interval. Hölder’s comparison with ∑_J t^{|J|} q_J and the choice t = ω^{k−1} then give log ∑ q_J^k ≥ (k b' a/2) ω^{k−1}. CHECKED.

The resulting constant is large. From lines 529 and 1912–1944, L = ⌊b_m^ε⌋ in coarse steps, the transfer distance is r = 2 L d_N/d_m fine steps, and k = ⌈n/r⌉ ≤ 1 + p d_m/(2L). The fixed ω is at most 1/8, so |log ω| > 2. Therefore the lower bound proved at line 1942 is of order

V_s exp(−Θ(p d_m / L)) = V_s exp(−Θ(p d_m / b_m^ε)),

and the C in (105) is at least a constant multiple of d_m/b_m^ε. Packaging it as e^{−C p} with C independent of p and N is correct for each fixed m. It is not correct for a C that stays bounded as m → ∞. This size is the input to the failures of (110) and (125) below.

The transfer (106) from the reference cube to the stationary process on a larger spatial torus uses (35) for the value of the conditional means (the remote multiplier is the sign of the conditional deviation; both packets sit inside the ball of radius η_m = d_m^{−1/3}, since L/d_m ≪ d_m^{−1/3}), and uses (92) only to move an already small error. That direction is valid: (92) upper-bounds the L^1 error, and the expectation of the conditional expectation is then within o_m(1) of the same constant. CHECKED, assuming (35) and (95).

## (109) — HOLDS, given (105)

Lines 1946–1951. For the joint law Q_0 of two opposite raw spatial slices and any product v_1 ⊗ v_2,

d_TV(Q_0, v_1 ⊗ v_2) ≥ 1 − exp(−c V_s e^{−C p}).

The affinity ∫ √(dQ_0 d(v_1⊗v_2)) equals ⟨√a, T^{n/2} √b⟩/√Z(n) ≤ λ_0^{n/2}/√Z(n), because the half-period slice density is T^{n/2}(x,y)^2/Z and T is self-adjoint. Singular parts of v_i do not contribute. With the author’s normalization d_TV = 1 − ∫ min, the affinity upper bound gives (109). CHECKED. The side remark A_β(p d_N) ≥ c p^3 e^{−C p} is the same trace excess: n^4(f(n 1) − lim_{T→∞} f(T,n,n,n)) = log(Z/λ_0^n). CHECKED.

Line 1953 is correct that (105) and (109) do not project out spatially invariant information and do not by themselves answer the half-period cube. The distance to every product can go to 1 while the distance to a spatial shift of the same joint law stays small.

# (110) and lines 1956–2081

## (111), (112), (114), (115), (116) — HOLDS, given (95) and (105), and they do not force (110)

(111), lines 1976–1982, is a correct chain, re-derived:

- log(Z/λ_0^n) ≤ −2 log Aff(Q_0, v_1⊗v_2) whenever the affinity is at most λ_0^{n/2}/√Z, which it is for the marginals of any reweighting.
- For P' the law of the slices under R, D(P' ‖ Q_0) ≤ log(1/α_0) because dR/dQ ≤ 1/α_0, and D(P' ‖ v_1⊗v_2) = I_R(X; X'). Jensen’s inequality −2 log ∫ √(dP_1 dP_2) ≤ D(P'‖P_1)+D(P'‖P_2) was checked. CHECKED.
- Summing the level increments, the conditional Kullback–Leibler pieces of D(R‖Q) telescope to at most log(1/α_0), and the replacement of R-conditionals by Q-conditionals is nonnegative. The mean absolute log in (112) is at most (1/α_0) times an expectation under Q, which (95) and the bound e^{±b_h^C} make O(V_s d_h^4 b_h^C exp(−c d_h^{1/3})). The sum over h is O(V_s α_0^{−1} exp(−c d_m^{1/3})). CHECKED.

(114)–(115), lines 2018–2048. Shell information is at most the information of two raw shells; the shell bond count is the face area, O(D_0 ∑ L_i^{−1}) times a fixed time length. Total correlation of the separated rectangles adds at most one such term per rectangle. The comparison TC_R ≤ log(1/η) + η^{−1}(TC_Q+1) holds: relative to the product of the Q-marginals, E_R(log ρ)_+ ≤ η^{−1} E_Q(log ρ)_+ and E_Q(log ρ)_− ≤ 1 because −t log t ≤ 1/e on (0,1], while the change from Q-marginals to R-marginals only decreases the upper bound. CHECKED.

(116), lines 2064–2075. Columns of length two match the translation by two units obtained by composing a reflection with a shifted reflection (lines 2060–2062). That composition was checked: θ on both slabs, conjugated by a unit shift of the second slab only, composes to the identity on the first slab and a translation by two on the second. Shift-invariance of the joint law of the column process with B^1, conditional independence given the invariant σ-field, and the Cesàro theorem for the convergent increments of differential entropy give I(A^1; B^1) = o(k) at fixed transverse sides. CHECKED, given spatial reflection positivity of the blocked limit in the form already used at lines 772–781.

(113), lines 2018–2020 and 2077, follows by sending k → ∞ and then L_2, L_3 → ∞. HOLDS on any sequence with α_0 ≥ η > 0, with constants allowed to depend on η, m and the fixed time period p.

## (110) — FALSE

Statement, lines 1958–1965. For the unit spatial shift, fixed time period p, and all sufficiently late fixed m,

liminf_{M_min→∞, N→∞} d_TV(q, (σ_1)_2 q) ≥ 1 − C(p) exp(−c(p) d_m^{1/3}),

with the concrete choice C(p) = C e^{C p} and c(p) = c > 0 available when one reference cube serves every p, and with the raw-slab limit equal to 1, including the order N first.

Failing step, line 2079. Dividing (111) by V_s and using (113) gives, along a subsequence with α_0 → α_* > 0,

c_{105} exp(−C_{105} p) ≤ C α_*^{−1} exp(−c d_m^{1/3}),

hence α_* ≤ C exp(C_{105} p − c d_m^{1/3}). The draft writes this as C e^{C p} e^{−c d_m^{1/3}} and treats the C in the exponent as harmless once m is large, because exp(−c d_m^{1/3}) decays in m.

That C is C_{105}(m) from (105). The proof of (105) supplies no constant smaller than Θ(d_m / b_m^ε). Compare the exponents:

C_{105}(m) p ≥ Θ(p d_m / b_m^ε), while the reconstruction saves only Θ(d_m^{1/3}).

For every m ≥ 1 and every p ≥ 4 one has p d_m / b_m^ε ≫ d_m^{1/3}, since b_m = β̄ + g_G log d_m and d_m ≥ 3^{m−m_0}. Making m later, which the sentence “all sufficiently late fixed m” allows to depend on p (line 1965), makes C_{105} larger, not smaller. The upper bound on α_* produced by the argument is enormously larger than 1.

A bound α_* ≤ (a number bigger than 1) does not imply

d_TV ≥ 1 − C(p) exp(−c d_m^{1/3})

with a right-hand side that tends to 1, nor with any positive right-hand side coming from these constants. The same comparison is what the raw-slab sentence at the end of line 2079 sends to the limit in m. That limit is not justified: the defect does not tend to 0.

No counterexample to the displayed inequality is given here. The proof does not establish it, and the named constants make the last step false.

The supporting bounds (111)–(116) are not the failure. They leave an error per unit volume of order exp(−c d_m^{1/3}), and (105) produces a signal per unit volume of order exp(−Θ(p d_m/b_m^ε)), which is smaller than that error.

# (117) through (125), lines 2082–2225

## (117) — HOLDS, given (74), (91), (92)

Statement, lines 2086–2092. On rectangles with sides at least P_0, at the reference top coupling and the reference step parameters, the mean total variation between the conditional law of one reduced site group given the near pins and given those pins plus arbitrary data at physical distance at least s is at most C exp(−c d_h^{1/3} s), for late h, uniformly in the volume, the pins and N ≥ h.

The short-distance reduction to (95) is valid because exp(−c d_h^{1/3}) is stronger than exp(−c d_h^{1/3} s) for s < 1. For s ≥ 1 the disagreement estimate was checked in pieces:

- (118), lines 2098–2109. Chessboard dissemination followed by the compression of (92) gives the product bound with room exp(A/P_0^4) and exponent 1/(16 P_0^4). A from (91) is O(P_0^3 log P_0), so the pressure factor is a constant depending only on the reference. CHECKED.
- (119)–(120). The sampler error sums the bounds from (74); b_k^{−C} √d_k dominates d_k^{1/3}, so the total variation on the reference cube is at most exp(−10 d_h^{1/3}) for late h. The read radius O(∑ d_k^{−1/2}) is o(1). CHECKED as a sum, assuming (74).
- (121)–(123). Under product reference the costly-exchange probability has expectation O(δ_h^*/ε_h) = exp(−9 d_h^{1/3}). Two copies within total variation g of reference obey P(costly) ≤ m_x + g + g'. Expanding the product, keeping the most numerous of the three factors, and applying (118) absorbs 3^{|E|} into exp(−c d_h^{1/3} |E|) for late h. CHECKED.
- (124) and the path count, lines 2178–2201. Even faces are invariant under flipping a component, so the sign law is preserved by the swap that exchanges the source and fixes the target. A connection of length s needs Θ(K_0 s) steps. Half the steps costly costs exp(−c d_h^{1/3} k) by (121); otherwise Θ(k) light edges each cost at most 2ε_h = 2 exp(−d_h^{1/3}), which beats (5^4)^k. CHECKED.

The constant C may depend on the fixed reference, as stated. The estimate is uniform in the larger periods.

## (118), (119), (120), (121), (122), (123), (124)

These are the steps inside the proof of (117), at the lines cited above. Each HOLDS on the same inputs as (117). (124) is the character expansion of an even function of the signs and holds as an algebraic identity.

## (125) — FALSE

Statement, lines 2204–2214. If every rectangle in the fixed-shift experiment uses one reference history’s top and step parameters, then for every sufficiently late fixed level m,

liminf_{M_min→∞, N→∞} d_TV(q^M_{p,N}, (σ_1)_2 q^M_{p,N}) ≥ 1 − C_m exp(−c_m p)

for all p ≥ P_0. The draft says this is a negative answer for the fixed-shift, infinite-space variant even when N goes first (line 2214).

Failing step, lines 2216–2222. The widths w_h = p d_h^{−1/6} do sum to at most p/16 for late m, uniformly in p, and (117) does turn the error in (112) into

C V_s α_0^{−1} exp(−c p d_m^{1/6}).

(113) applies at each fixed p. The comparison with (105) then yields

α_* ≤ C exp(C_{105}(m) p − c p d_m^{1/6}).

Line 2222 says: take m so large that c d_m^{1/6} > C. The C available from (105) is Θ(d_m / b_m^ε), and

d_m^{1/6} > Θ(d_m / b_m^ε)

is false for every m, by a factor d_m^{5/6} / b_m^ε → ∞. The same quantifier problem as in (110) applies, and it is worse because the saved rate is only d_m^{1/6} per unit time rather than a pure d_m^{1/3} in the exponent. The sentence does not become true by letting m depend on p.

Lines 2224–2224 correctly say that (125), (110) and (38) are estimates for M_min → ∞ and say nothing about an equal-period cube. That scope sentence is right; the negative conclusion those estimates were supposed to carry is not proved.

# What the scope establishes

Proved in this scope, on the stated inputs:

- A cutoff-uniform bound of order P^3 log P on the top Wilson pressure defect of the scheduled cube, at that cube’s own top coupling (91), and the local Wilson comparison (92) with exponent 1/16.
- A trace excess log(Z/λ_0^n) of order between V_s exp(−Θ(p d_m/b_m^ε)) and V_s for a torus of time p and spatial volume V_s (105), hence a distance to every product measure of the two central slices tending to 1 as V_s → ∞ (109).

Not proved in this scope:

- Any lower bound tending to 1, or even any lower bound bounded away from 0 uniformly in the cutoff, for the unit-shift total variation when the spatial periods tend to infinity. Both (110) (joint or cutoff-first, fixed p, late m, and the raw limit obtained by letting m grow) and (125) (fixed m, N first, all p ≥ P_0, matched step parameters) fail at the comparison of (105) with the reconstruction error.
- Anything about the main half-period cube. (91) is too weak for (54), as the draft says at line 1599. (105) and (109) do not remove translation-invariant shared information, as the draft says at line 1953. Line 2224 correctly excludes the equal-period cube from (110) and (125).

The author’s statements at lines 1965 and 2214 claim those two negative answers. The checkpoint snapshot’s sentence that the cutoff-first or joint spatial-ultraviolet limit at fixed p follows is not supported by (110) or (125). The checkpoint also cites a later bound (168), which is outside this lane and was not read.

Order of limits left open by this scope: spatial periods to infinity and the cutoff to infinity, in either order or together, at a unit shift; and the equal-period half-shift with the cutoff sent to infinity first. The spatial-first unit-shift claim (38) was not in the re-proof range.

(106), (107) and (108) are the steps inside the lower bound of (105), at lines 1884–1923. Each HOLDS on the same inputs as (105). (108) is the trace comparison re-derived above. (107) is the uniform diagonal correlation E f_i(X) f_i(Y) ≥ a > 0 for late fixed m, which is (106) plus |f_i − X_i| ≤ C|u_i| and E|u_i| = o_m(1).

RESULT: (91) HOLDS given (74); (92) HOLDS; (105) HOLDS given (34), (35), (95), with C of order d_m/b_m^ε; (106), (107), (108) HOLD on those inputs; (109) HOLDS given (105); (111), (112), (113), (114), (115), (116) HOLD and do not force a small overlap; (110) FALSE at line 2079 (the overlap upper bound exceeds 1 because C from (105) is Θ(d_m/b_m^ε), so C p ≫ d_m^{1/3}); (117)–(124) HOLD given (74) and (91); (125) FALSE at lines 2221–2222 (c d_m^{1/6} > C is incompatible with that same C). The scope gives a surface Wilson pressure bound and a trace excess too small to beat its own reconstruction error. It does not refute the fixed-shift variant in the cutoff-first, joint, or N-first orders, and it says nothing about the half-period cube.
