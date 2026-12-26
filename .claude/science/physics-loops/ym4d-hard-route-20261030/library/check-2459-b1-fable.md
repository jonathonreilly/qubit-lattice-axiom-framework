Provenance: Claude Fable 5.2 (claude-fable-5-2), subagent of the lead session, reasoning effort as launched by the lead (the setting is not visible to me); check of solution-snapshot.md, SHA-256 9f9e3d424bff95461ed86d92f9bd1d8935d7c62ac2efdf4e1ebe66d51768e033 (recomputed by me with shasum, matches; 3530 lines); not an audit.

# Check of FINISH row 2460, part B1

Scope (from B1/BRIEF.txt): pressure bound (91) and consequences (lines 1592-1681); extensive lower bound (105) (lines 1859-1955); cutoff-first result (110) and supporting bounds (lines 1956-2081); long-distance reverse estimate (117)-(125) (lines 2082-2225). Line numbers below are lines of solution-snapshot.md unless another file is named.

Labels: PROVED (complete written proof, by me, in this file), CHECKED (by me, reading the cited lines), ARGUED, GUESSED, CITED (file and line).

Status: complete for the scope. Each verdict is from one reading pass by one checker (me); the two results the brief singles out, (110) and (125), and the lower bound in (105) were read a second time from the snapshot before the RESULT line was written. No Lean job was run (no exact finite computation is used as a proof step). One floating-point toy check was run as a guide only (section 8).

## 0. What I read, and inputs I did not re-prove

Read in full: lines 1-254 (conventions, block cones, transfer, (1)-(12)), 255-374 ((13)-(19), repair lemma, start of the gas expansion), 500-823 ((29)-(42), the packet signal, (38)), 985-1059 ((54)-(55)), 1231-1310 ((67)-(73)), 1312-1591 ((74)-(90)), 1592-2225 (my scope plus the intermediate (93)-(104)). Not read: lines 375-499 (steps 3-7 of the signed-gas argument, (20)-(28)), 825-984 ((43)-(53)), 1061-1230 ((56)-(66)), and everything after line 2225. After line 2225 I looked only at four section headings (lines 2226, 2368, 2535, 2867) and four tag lines ((126) at 2235, (145) at 2543, (167) at 2826, (168) at 2853), to cite where the later claims are. I did not read the live folder.

Inputs from outside my scope that my scope uses, and that I did NOT re-prove (I read their statements and checked that my scope uses them in the stated form):

- I1. (74), lines 1316-1326, in its extended form with common fine-site pins and forward uniforms (lines 1484-1488, 1563, 1569). Used by (91) (line 1607), by (96) (lines 1734-1741), by (119) (line 2126). Its proof (lines 1328-1445) rests on (17)-(28), (43)-(52), which I did not read in full.
- I2. (35), line 613-617, in its LONG form with an arbitrary remote multiplier J_0 (proof lines 620-666, resting on (30), lines 540-552, and steps 3-7 of the gas argument). Used by (106) (line 1893). The author's shorter route (lines 668-680) does NOT give the arbitrary multiplier (the author says so at line 670), so (106) needs the long form.
- I3. (34), lines 599-608 (limits D(0) > D(4) > 0), used for c_0 > 0 in (106).
- I4. The construction facts: locality radius R_m and independence of block inputs (lines 23-33), equivariance of the step kernel under signed coordinate maps and gauges (lines 35, 1330), the forest gauge and the augmented density with uniforms (lines 1330, 1554-1561), last-noise density bounds (lines 225, 327-331, 1490, 1841). These rest on the cited Lean source. Of these I looked up only the equivariance clause and the definitions of the pullback and of translation (section 7, second hand through a fetch tool). The locality and independence of the block inputs, the forest gauge and the noise bounds I took from the draft.
- I5. (95)-(96) and (104), lines 1709-1743 and 1835-1856. These lie between my scope's sections. I read them and checked their logic step by step (section 3 below), because (105), (111), (112), (114) use them; they in turn rest on I1, (91), (92).

All verdicts below are therefore "given I1-I4". Nothing in my scope is unconditional: every result is under the represented SU(2) hypotheses with schedule condition S for a reference cube (appendix-A-definitions.md lines 9-30); the draft says so (lines 1594, 1861, 1958, 2084, 2205) and does not claim that such a history exists (line 19, "No existence proof of the history is being invoked here").

## 1. The pressure bound (91) and the comparison (92), lines 1592-1681

### (91), lines 1594-1599, proof lines 1601-1652

1. Statement. Precise. Quantifiers: one fixed late level m (line 1603), all P in the schedule, all N > m, the actual top parameter of the (P,N) cube on every rectangle in the infimum (line 1594); C = C'_m depends on m and on the history's constants, not on P or N (lines 1618-1621, 1650). f_{beta,infinity} is an infimum over Wilson partition functions on rectangles at the same beta, so no represented density is needed away from the (P,N) cube itself.

2. Proof, step by step. CHECKED (by me).
- Line 1607. Box sides r_h = ceil(b_h^{C_0}(sqrt(d_h)+log 2P)); per-box error of the trial reverse draw C(P d_h)^4 exp(-b_h^{-C} r_h/3) from I1; at most (P d_h)^4 boxes; with C_0 > C and m late the level-h total is at most C d_h^8 exp(-9 sqrt(d_h)) (2P)^{-1}, summable in h, uniformly in P. HOLDS given I1.
- Lines 1609-1614. rho = 10^3 sum_{h>m} r_h/d_h <= C_m log 2P and rho < P/100 for late m, uniformly in P >= 4. The count 16 colours times (box + buffer) per level gives at most about 64 r_h/d_h per level; 10^3 is safe. HOLDS.
- Line 1621. log p(v_0) >= -C_m |V| for EVERY v_0: given level m+1 and tags the level-m links are independent with density >= a_m (line 225). HOLDS (needs N > m).
- Line 1623. Trial and truth share the level-m marginal, so the mean over v_0 of the conditional TV equals the joint TV <= eps_1; Markov gives a v_0 with conditional TV <= 2 eps_1. Integral of W at frozen collar = Z p(v_0). HOLDS.
- Line 1627. Pr_trial(|F-a|>1) <= 4 eps_1/(1-e^{-1}). HOLDS.
- Lines 1632-1637. On the k-fold cover with periodic inputs, tilde F = K F. Type-1 updates (one interior per cell): a summand of radius rho cannot read two interiors, because two interiors are separated by 8 rho; each change is a base change F(X',omega)-F(X,omega). Type-2 updates (reverse inputs in a cube of side P/8): the cube enlarged by 2 rho has side P/8+4 rho < P, projects injectively, and in each coordinate meets the interior range of one cell only (the part beyond a face lies within 2 rho < 4 rho of it, so in the collar). Old and new inputs in the enlarged cube are independent with the trial laws (fresh at earlier positions, initial at later ones, no base label twice). So each change has the law of a base change, and is bad (|change| > 2) with probability <= 2C eps_1. HOLDS.
- Lines 1639-1641. Given the (periodic) initial inputs, the conditional bad probability of an update is the same in every cell for each of the 1+J' types; each bad event is a function of fresh inputs attached to cells within max-distance one, so it is independent of the family of events at cell distance > 2; at most D = 5^4(1+J') neighbours. Markov and a union bound over the 1+J' types (not over cells) give initial inputs with F >= a-1 and all conditional bad probabilities <= p = x(1-x)^D. The lemma used is the standard Lovasz local lemma with all x_i = x; its hypothesis (mutual independence from non-neighbours) holds. Probability of no bad update >= (1-x)^{(1+J')K}. HOLDS.
- Lines 1643-1652. On that event tilde F >= K(a-1) - 2(1+J')K; the final inputs are i.i.d. with the lifted trial laws, so the frozen-collar integral is >= exp[K(a-C)]. Unfreezing: level-m links enter the augmented weight only through noise factors with price in [0,2], so a factor exp(+-C_m K|V|). Forward kernels on the cover are normalized, so the cover integral is the Wilson Z_beta(kn 1) at the same beta. f decreasing in each side (line 128) gives f(kn 1) -> f_infinity. HOLDS.

3. Verdict: (91) HOLDS, given I1 and I4. The consequence Delta_beta(n) <= 16 A_beta(n) (line 1599) HOLDS (monotonicity of f). The author's remarks that (91) is far too weak for (54) and involves no matching across periods (line 1599) are accurate.

### (92), lines 1657-1663, proof lines 1665-1679

1. Statement. Precise: r >= n 1 with even integer sides, Wilson at the same beta on both tori, 0 <= H_0 <= 1 reading links in a box of side n/2.

2. Proof. CHECKED (by me; I re-derived each inequality below from the draft's steps; the argument uses only Wilson reflection positivity through site planes and the transfer matrix).
- Dissemination (line 1665): K_i = largest power of two with K_i n/2 <= r_i, so K_i >= 2 and K_i > r_i/n. Each doubling needs occupied length <= r_i/2, true up to K_i copies. E[F theta F] >= (E F)^2. Result: E_r[product] >= (E_r H_0)^{prod K_i}. HOLDS.
- Compression (lines 1667-1677): numerator Tr((DD*)^{K_i/2} T^{r_i-K_i w}) <= (Tr DD*)^{K_i/2} lambda_0^{r_i-K_i w}; Tr DD* = Z(y') E_{y'}[F theta F] <= Z(y') E_{y'} F; lambda_0^n <= Z(y'). I recomputed the exponent: Z(y')^{K_i/2+(r_i-K_i w)/n}/Z(y) = Z(y')^{r_i/n}/Z(y) = exp{V(y)(f(y')-f(y))}. HOLDS.
- Composition (line 1679): the j-th volume is multiplied by prod_{i<j} K_i/2 <= prod_{i<j} r_i/n, giving at most V(r); increments are nonnegative and telescope to at most V(r)(f(n 1)-f_infinity); dividing by prod K_i and using V(r)/prod K_i <= n^4 gives exponent A_beta(n) and power 1/16. HOLDS.

3. Verdict: (92) HOLDS. With (91) it gives E_r H_0 <= exp(C P^3 log 2P) (E_{n1} H_0)^{1/16}, uniformly in the larger sides and in N. Note for later use: the prefactor is fixed only at fixed reference side; with the p-cube as its own reference it is exp(C p^3 log 2p), so every "sufficiently late" onset obtained through (92) depends on p.

## 2. The extensive lower bound (105) and (106)-(109), lines 1859-1955

### (105), lines 1861-1869

1. Statement. Precise. It is a statement about Wilson quantities only (Z and lambda_0 at beta_N on the torus with time length n = p d_N and spatial periods M_i d_N). Quantifiers: p >= P_0, M_i >= P_0, all multiples of four; c, C independent of p, M and of all large N; they depend on the reference cube and on ONE frozen late level m used in the proof (line 1900 "Fix a sufficiently late level m", line 1944 "m is now fixed"). Hypothesis: a represented reference cube of side P_0 at the same beta_N with S ("matched reference", line 1861). The statement does not display the dependence of c, C on the frozen level; that dependence matters in (110), see section 4, note 4c.

2. Proof.
- Middle inequality: Z(2n) <= lambda_0^n Z(n). CHECKED (one line).
- Upper bound C V_s (line 1869, by the proof of (104), lines 1841-1856): p_time <= 2 I(X;X') by (86) (lines 1507-1512, which I re-derived), and I(X;X') <= C V_s by the chain (87) (line 1495-1499, an identity), the one-site density bounds exp(+-b_h^C) (lines 1490, 1841), and (95). Windows have p-independent physical width, so the site count is C V_s d_h^4. HOLDS given I1, I4, (91), (92).
- (106), lines 1879-1895. On the reference cube both lines follow from (35) with J_0 the sign of the conditional deviation (I re-derived c_0 = e^{-D(0)}(double integral of cosh - 1) from the cosine product formula and mu_0^2 = e^{-D(0)}). This needs (35) with an ARBITRARY remote multiplier, i.e. input I2 in its long form. Adding the multi-level annulus Y costs O(exp(-c d_m^{1/3})) by the replacement argument of (96) (lines 1737-1741); I checked the telescoping (exact prefixes, replacement suffixes, Markov property across levels given the whole preceding link level). The interior kernel given Y is the same on every matched torus because the augmented weight is a product of local positive factors of read diameter < eta_m/10 (line 1721). Transfer of E|e(Y)| by (92) with the fixed reference cost exp(A) from (91) loses only a power 1/16. Given Y, inside and outside are independent, so the remote multiplier may be any bounded function of level-m links at distance >= 4 eta_m (outside the annulus, which ends at 2.5 eta_m). Passage to the stationary process by time length -> infinity. HOLDS given I1, I2, I3, I4, (91), (92).
- Lines 1900-1910. |u_i| <= 1/2, |f_i| <= 2 (I get 1.5/sqrt(0.75) < 1.74), E|u_i| = o_m(1) because E[sgn u_i(X_{<i}) | fields] is a bounded function of the other packets, which lie at distance >= 4 eta_m; E X_i Y_i = c_0/16 + o_m(1); (107) with a = c_0/32 for late m. Orthonormality of the F_J in L^2(pi) by descending conditional integration. HOLDS.
- Lines 1912-1925. Markov property of the fine stationary chain across the cut slices at +-L, separate block inputs, common contraction by time reflection; q_J = <C F_J, (T/lambda_0)^r C F_J> >= 0; (108): Jensen for a positive contraction (mass <= 1, atom at zero), Bessel plus contraction for the trace, r k >= n. HOLDS.
- Lines 1927-1944. The first display also uses Jensen (log E prod(1+z_i) >= E sum log(1+z_i)); the draft does not say so, the step is valid. Hoelder as displayed. With t = omega^{k-1}: (1/k) log sum q_J^k >= b' t (a - 32 t - omega) >= b' t a/2. I recomputed this. k <= 1 + p d_m/(2L) gives c V_s e^{-Cp} with C = (d_m/2L) log(1/omega), c = a/2. HOLDS.

3. Verdict: (105) HOLDS, given I1, I2 (long form), I3, I4.

### (109) and the remarks, lines 1946-1953

Hellinger affinity <sqrt g_1, T^{n/2} sqrt g_2>/sqrt Z(n) <= lambda_0^{n/2}/sqrt Z(n); TV >= 1 - affinity. A_{beta_N}(p d_N) >= log(Z(n)/lambda_0^n) >= c p^3 e^{-Cp} on cubes because f(infinity,n,n,n) = log lambda_0 / n^3 >= f_infinity. Verdict: (109) HOLDS given (105). The scope remarks at line 1953 are accurate: (109) is about product laws, a shifted law is not a product law, and (105) on cubes (V_s = p^3) is compatible with exponential forgetting.

## 3. Inputs between my scope's sections: (95), (96), (104), lines 1709-1743, 1835-1856

Not in my scope; read and checked because (105), (111), (112), (114) use them. CHECKED (by me) at the level of each stated step:
- (96), lines 1727-1741: first stage by (74) with pins (source one site, pins Z_near, target at distance >= u_h, so exponent b_h^{-C} d_h^{2/3}); higher levels by the replacement telescoping at widths d_k^{-1/2}. HOLDS given I1.
- (95), lines 1715-1725, 1743: common kernel L(X_i | Z_near, Y); pins at distance <= 2u_h read inside or Y, pins beyond read outside or Y (read radii < u_h/10); integrand g(Y,Z_near) in [0,1] transferred by (92); conditional Jensen. HOLDS given (96), (91), (92), I4.
- (104), lines 1841-1856: one-site density bounds exp(+-b_h^C), relative entropy <= 4 b^C TV, sum over C R^3 d_h^4 groups, A = sum_j 16^{-j-1} Delta(2^j R d_N) (I checked this identity). HOLDS given (95), I4.
Constants in (95) depend on the reference side through the factor exp(A_beta(P_0 d_N)) and the power 1/16 in (92).

## 4. The cutoff-first result (110) and (111)-(116), lines 1956-2081

### (111), lines 1971-2013

1. Statement. Precise: Q the joint law of all levels on the torus (p, M), q its level-m two-slab marginal, q' = (sigma_1)_2 q, alpha_0 = 1 - d_TV(q,q'), dR/dQ = min(q,q')/(alpha_0 q) on the observed arrays, N > m.
2. Proof. CHECKED (by me).
- D(R||Q) <= log(1/alpha_0); R-observed law <= q/alpha_0 and <= q'/alpha_0. HOLDS.
- Line 1984-1989. I re-derived -2 log int sqrt(dP_1 dP_2) <= D(P'||P_1) + D(P'||P_2) (Jensen under P'). With P_1 = Q_{XX'}, P_2 = R_X x R_X', P' = R_{XX'} and the Hellinger bound of (109) (valid for every product law): log(Z/lambda_0^n) <= I_R(X;X') + log(1/alpha_0). HOLDS.
- (112), lines 1993-2005. Sequential factorization; tree values are independent Haar with ratio one; each reduced-group conditional in numerator and denominator is a mixture of L(X_j | full U_{h-1}, own previous groups[, opposite groups]) because lower-level records are conditionally independent of level h given the whole U_{h-1}; Z_near (radius 2u_h) lies in the own level-(h-1) window (enlarged by 6u_h); both are within the mean error of (95) of the same near kernel. int f |log(f/g)| <= (1+2 b_h^C) int |f-g| re-derived. Count O(V_s d_h^4). HOLDS given (95), I4.
- Lines 2007-2013. Chain rule for the increase of I_R; replacing R by Q in the denominator adds two nonnegative conditional relative entropies; R <= Q/alpha_0. HOLDS. Remark: because dR/dQ is a function of the level-m records, R(. | Z) = Q(. | Z) for h > m, so the R/Q terms are zero, and "2 log(1/alpha_0)" in (111) can be "log(1/alpha_0)". The draft's bound is weaker and valid.
3. Verdict: (111) HOLDS given (105), (95), I4.

### (113)-(115), lines 2016-2049

- (114), lines 2022-2029: Markov chain through two raw shells of thickness 4 lattice steps (no plaquette reads both sides), separate block inputs, data processing; reconstruction of the shells as in (104) with O_{m,p}(D_0 d_h^4 sum 1/L_i) groups. HOLDS given (95), I4.
- Lines 2031-2036: TC_Q by the chain rule; TC_R <= log(1/eta) + (TC_Q+1)/eta. I re-derived it (negative part of log rho has Q-mean <= 1/e). HOLDS.
- Lines 2038-2043: I_R(A*;B*) = sum_j I_R(A^j;B^j) + TC_R(C) - TC_R(A) - TC_R(B), re-derived; omitted variables cost <= C_m |O| (conditional density bounded by exp(C_m|O|)). HOLDS.
- (115) by translation invariance of min(q,q') under simultaneous integer translations and J D_0 <= V_s. HOLDS.

### Reflection step and (116), lines 2052-2077

CHECKED (by me), every step:
- Local limits q_inf, r_inf along a subsequence with N and M_min both tending to infinity: block densities are equicontinuous and bounded above and below uniformly in N > m and M by the last noise (line 43, line 2054). HOLDS given I4.
- Spatial reflection positivity of the blocked two-slab law for functions of observed links beyond the buffer b_* (depends on m only): given the fine links in the two fixed planes, the two halves are independent, block inputs are disjoint, the step kernel is reflection-equivariant, so E[F theta F] = E[G theta G] >= 0 with G = E[F | U_N]. Passes to local limits and to L^2. HOLDS given I4.
- A tau-invariant f in L^2(q_inf) is measurable on the buffered half-space (translate local approximants); theta f is also tau-invariant because theta tau theta = tau^{-1}; g = f - theta f satisfies theta g = -g, so -||g||^2 >= 0. HOLDS.
- dr_inf/dq_inf is bounded and tau-invariant, q_inf is theta-invariant, so r_inf is theta-invariant. For q'_inf = s_* q_inf (s = (sigma_1)_2) the same holds with theta' = s theta s^{-1}, by conjugation (I checked: f tau-invariant implies f o s tau-invariant since s commutes with tau). theta' theta is the identity on slab one and translation by 2 on slab two (I computed 2 + x). With simultaneous invariance, slab one is separately invariant under translation by 2. HOLDS.
- (116): mean ergodic theorem gives conditional independence of A^1 and B^1 given the invariant sigma-field I_Y of the column process, for each finite window B^1 (including B^1 = B^1(k)); I_Y is in the past; I(A^1;B^1) <= I(A^1; past) <= H_k - k h = o(k) by decreasing increments. HOLDS.
- (113): in (115) send k to infinity, then L_2, L_3. The constant C_{eta,m,p,g_0} does not depend on the L_i. HOLDS.

### (110), lines 1958-1965, conclusion lines 2079

1. Statement. Precise, with these readings fixed by the text: time period p from the schedule, top and step parameters frozen to those of the p-cube at each N (line 714, line 1958), shift by one physical unit, level-m slabs of half-width p/16, liminf over ALL sequences with M_min and N both tending to infinity, m late with onset allowed to depend on p, constants C(p), c(p) unspecified unless one reference cube serves all p.
2. Proof. Dividing (111) by V_s and using (113) along a subsequence with alpha_0 -> alpha_* > 0 gives c e^{-Cp} <= C e^{-c d_m^{1/3}}/alpha_*. HOLDS.
3. Order of limits. A lower bound on the joint liminf gives the same bound for both iterated orders: for M with M_min >= K, liminf_N delta(M,N) >= inf{delta(M',N'): M'_min >= K, N' >= K}, and symmetrically. So "including the order N first" (line 1965) HOLDS.
4. Notes.
- 4a. Uniformity in the cutoff: the result is a liminf; it gives, for each eps, a K with delta >= bound - eps whenever N >= K and M_min >= K. No rate in M or N is claimed or proved.
- 4b. The raw-slab corollary (lines 1965, 2079): raw slabs of fractional half-width a < 1/4 dominate level-m slabs of smaller half-width by the product-kernel argument (1); (110) for those; then m to infinity at fixed p. HOLDS.
- 4c. The constants c, C of (105) inside (111) must be those of one frozen level, not of the observation level m; with C = (d_m/2L) log(1/omega) at the observation level the bound would be void. The text says "Take constants for the chosen reference" (line 1984) and (105) is stated without m, so the proof as written is correct; the dependence is implicit.
- 4d. With the p-cube as its own reference, every constant coming through (92) carries exp(C p^3 log 2p), so the onset in m grows with p. (110) therefore gives no bound at one fixed level m_* along an unbounded set of p. The author says this (line 1965, last two sentences).
Verdict: (110) HOLDS, given I1, I2 (long form, through (105)), I3, I4.

## 5. The long-distance reverse estimate (117)-(125), lines 2082-2225

### (117), lines 2084-2092

1. Statement. Precise: fixed represented reference cube of side P_0; any torus with four sides r'_i >= P_0 divisible by four, same beta_N and same step parameters as the reference; pins Z = (any set C of level-h site groups, any set H of U_{h-1} links); source i not in C with every unobserved coarse base at distance >= s; target D at distance >= s; the bound is a mean over the true values of the pins, uniform in volumes, pin pattern and N >= h, for all late h; constants depend on the reference.
2. Reduction, line 2092. s < 5u_h: trivial after enlarging C. 5u_h <= s < 1: both conditionals within the error of (95) of the near kernel, and exp(-c d_h^{1/3}) <= exp(-c d_h^{1/3} s). HOLDS given (95).

### (118), lines 2096-2111

Chessboard estimate for the Wilson law on a torus with an even number of unit cubes per side (reflection positivity through site planes, functions of closed cubes; the standard estimate, re-proved in the draft at lines 293 and 2107), then for each disseminated pattern the compression step of (92) with groups of width P_0/2 (an even number of unit cubes). I recomputed the exponents: pressure cost V(r) A/n_0^4 = M A/P_0^4, retained power prod(K_i/2) >= M/(16 P_0^4), M-th root gives (118). Forward random inputs are averaged first, on disjoint reads (line 2111). Verdict: (118) HOLDS given (91) for the boundedness of A.

### (119)-(120), lines 2114-2140

- (119): per-box error C(P_0 d_k)^4 exp(-c b_k^{-C} sqrt(d_k)) from I1 with nearby pins as pins and distant pins in the target; at most P_0^4 d_k^2 boxes per level; the sum over k >= h is below exp(-10 d_h^{1/3}) for late h. Averaged over supplied data, as the text says. HOLDS given I1.
- Coordinates: I re-derived that, given the pins, the density of z = (trial inputs, unobserved V') against product reference is proportional to W/v: the marginal normalizer of (V', X_C) cancels against the normalizer of the conditional. HOLDS.
- (120): read radius C sum_{k>=h} d_k^{-1/2} from 16 colours and box sizes sqrt(d_k) fine steps per level. HOLDS.

### (121)-(123), lines 2143-2175

- "Costly" is a function of the pair (z,z') on N_x and the local pins, symmetric under cell exchanges. HOLDS.
- (122): Pr_trial(|L - c| > eps_h/2) <= C delta*/eps_h from (119) (TV <= delta* gives E_trial|e^{L-c}-1| <= 2 delta*); every mixed choice and its switch have the product law; the count of mixed choices is the absolute constant 2^{|N_x|}; E g_x <= 2 delta* by replacing the inputs on N_x and contraction. HOLDS.
- (123): the retained cells have the same in-unit position, so one offset puts every read neighbourhood inside its own unit cube; (118) applies with eps = C delta*/eps_h = C exp(-9 d_h^{1/3}); the resulting rate is about 9 d_h^{1/3}/(16 P_0^4) per cell. HOLDS given (118), (91).
- (121): given the pins and both exteriors, the law on the neighbourhoods factors over neighbourhoods and copies (range of the log factors, product reference); conditional costly chance <= m_x + g_x(z) + g_x(z'); expand, keep the most numerous type (at least a third), apply (123), sum 3^{|E'|} terms; |E'| >= |E|/K_0^4. HOLDS.

### (124) and the percolation step, lines 2177-2201

- Bayes formula for the restoring signs; Walsh expansion with even sets of diameter <= 2; |c_B| <= eps_h when B contains an interior non-costly cell (I re-derived c_B = (1/2) E[(G(sigma)-G(sigma^x)) chi_B]). HOLDS.
- Random-cluster representation with many-body edges: given signs, edges independent with activation probability <= 1 - exp(-2|c_B|) <= 2 eps_h for small edges; given edges, signs uniform on the constraint set, which is invariant under flipping a whole component because every active edge is even and lies in one component. HOLDS.
- Flipping the components that meet the source cells exchanges the two source values and fixes the first target list, on the event of no connection to target or non-interior cells; so the mean TV on the left of (117) is at most the connection probability. HOLDS.
- Path count: at least c_1 K_0 s steps; either half the departures costly (probability <= 2^k exp(-c d_h^{1/3} k/2) by (121)) or at least k/(2D') distinct active small edges (probability <= (1+D)^k (2 eps_h)^{k/(2D')}); at most C 625^k paths. D and D' are absolute but very large (D up to 2^{624}, D' <= 81), so "late h" here means d_h^{1/3} far above 10^5; that is allowed by the statement. HOLDS.

Verdict: (117) HOLDS given I1, I4, (91), (92), (95).

### (125), lines 2205-2221, and the quantifier remark, line 2223

1. Statement. Precise, including the proviso: all p >= P_0 use ONE reference history's top and step parameters at each N; m fixed and late with onset independent of p; liminf over all joint sequences; constants C_m, c_m independent of p.
2. Proof. CHECKED (by me).
- Widths w_h = p d_h^{-1/6}, sum over h > m at most p/16 for late m, uniformly in p. HOLDS.
- (112) with (117) at s = w_h/2: pins = coarse links within s and the own previous groups; target = all other coarse links and the opposite groups; numerator and denominator conditionals are intermediate mixtures (their sigma-fields lie between sigma(pins) and sigma(pins, target, lower levels), and lower levels drop out given the whole U_{h-1}); mean TV difference <= 2C exp(-c p d_h^{1/6}/2); count C V_s p d_h^4. HOLDS given (117).
- Sum over h > m: C V_s exp(-c p d_m^{1/6})/alpha_0 after absorbing p d_h^4 b_h^C (uses p >= 4). HOLDS.
- (113) at fixed p, m; then c e^{-Cp} <= C exp(-c p d_m^{1/6})/alpha_*, with (c, C) on the left from (105) at the fixed reference and frozen level, independent of p and m. Taking c d_m^{1/6} > C gives (125). HOLDS.
3. Order of limits: joint liminf, hence both iterated orders (same argument as in section 4, item 3).
4. Line 2223 (author's check of quantifiers): accurate as a statement of scope. See section 7 for the Lean citation.
Verdict: (125) HOLDS, given (117), (105), (113), hence given I1, I2 (long form), I3, I4.

## 6. What my scope establishes as a whole

All statements below are conditional on a represented SU(2) history with schedule condition S on the reference cube (appendix-A-definitions.md lines 9-30). The draft does not show that such a history exists (line 19). So these are statements of the form "for every construction that meets the appendix's hypotheses with S", not unconditional counterexamples.

Readings of the brief's variant (BRIEF.txt line 19: fixed physical shift, spatial periods to infinity):
- R1, space first at each fixed N and P, then N: refuted by (38), lines 716-723. NOT in my scope; I read it but did not check it.
- R2, cutoff first or joint limit, fixed time period p, rectangles using the p-cube's own top and step parameters (any coupling schedule): (110) gives liminf TV >= 1 - C(p) exp(-c(p) d_m^{1/3}) for every level m >= m_0(p), and limit one for raw Wilson slabs of fractional half-width below 1/4. This refutes the variant at each fixed p for late enough m. It does NOT refute it at one fixed level m_* along an unbounded set of periods, because m_0(p) and C(p) are not controlled in p. The author states the same limitation (line 1965).
- R3, any order of the spatial and cutoff limits, one fixed late level m, all p >= P_0, with top and step parameters of one reference cube used for every p: (125) gives liminf TV >= 1 - C_m exp(-c_m p). This refutes the variant's bound exp(-kappa P) for every kappa > 0 and every unbounded set of periods, for every sufficiently late m_*. It covers the brief's literal calendar top b_N (BRIEF.txt line 10) when the step parameters are also period-independent, or when the rectangles are defined with the reference step parameters.
- R4, period-dependent step (or top) parameters, cutoff first, one fixed level, unbounded p: NOT covered by my scope. The draft claims it in its later sections ((126)-(168), lines 2226-2866, ending in (168) at line 2853); outside my scope, not checked.

Order of the three limits. In every result of my scope the time period p is fixed while M_min tends to infinity, jointly with N or in either iterated order. The period varies only afterwards ((125), uniform in p >= P_0) or not at all ((110)). No result covers spatial periods tied to the time period.

What "the variant" means here. The rectangles are the author's extension (lines 714 and 2205): the Lean history is given on cubes (line 714, "specified on cubes"), and the represented hypotheses are assumed for one cube only (line 714, "No representation theorem on rectangular tori is presumed"). So the object is: the Wilson weight and the same local block rules on the torus p x M_1 x M_2 x M_3, with the top and step parameters of a named cube (the p-cube in (110), one reference cube in (125)). The brief (BRIEF.txt line 19) does not define the field on rectangles, so this is one admissible reading, and the author states it.

Level. (110) and (125) are for every sufficiently late fixed level m. They say nothing about early levels. The brief asks for m_* "large but constant" (BRIEF.txt line 11), so this matches the brief.

The main half-period cube statement (BRIEF.txt lines 15-17): my scope says nothing for or against it. (91) and (104) bound the pressure defect by C P^3 log 2P and C R^3, which is far from the seed (54); (105) on cubes gives log(Z/lambda_0^n) >= c p^3 e^{-Cp}, which tends to zero and is compatible with exponential forgetting; (110) and (125) need M_min to infinity. The author says the same (lines 1599, 1953, 2223).

Comparison with the author's scope statements: lines 1599, 1953, 1965, 1967, 2214, 2223 and checkpoint-snapshot.md line 5 ("cutoff-first or joint spatial-UV limit at fixed p too", "No claim unconditionally identifying a realized Lean history") agree with what I find. I found no overclaim inside my scope. Two points the text leaves implicit and a reader could miss: the lower bound in (105), and therefore (110) and (125), needs (35) with an arbitrary remote multiplier (the long proof through (30)), not the shorter route of lines 668-680; and the constants of (105) used in (111) are those of one frozen level.

## 7. The Lean citation inside my scope (line 2223: RG/History.lean 192-231)

CITED, second hand: I queried the pinned files through a web fetch tool that returns a model-written answer with short excerpts, not the verbatim file; line numbers below are that tool's approximations. I did not clone or build anything.
- RG/History.lean (about lines 205-231, structure Selected and its neighbours): the coupling is a field of the representation indexed by (N, p, m); the clause named starts sets the top evaluation to the bare law at the coupling with indices (N, p, N); the clause named reaches fixes the coupling at level 0 to the calendar's bar for every p; the band and running clauses bound the coupling uniformly in p; the clause named path_shared equates only the path data across periods; the transfer clause applies the step operator at the coupling with indices (N, p, m+1). The tool found no clause equating couplings at different periods for m > 0, and none equating the top coupling to the calendar value. This agrees with the author's remark at line 2223 and with line 19.
- Equivariance of one block step (used in my scope at lines 2049 and 2060-2062, and through I4). RG/History.lean, structure BlockControl (appendix-A-definitions.md line 30 cites L111-125; the tool's line estimates varied): the clause named symmetric states, for every signed map s and every coarse site b, that the step density at (pull s (ratio.embed b) U, pull s b V) equals the step density at (U, V); the clause named gauge is the analogue for gauge maps at embedded sites. Space/Index.lean (about lines 23-26, 62-66): a signed map is a coordinate permutation with sign flips, with no translation part. Lattice/Path.lean (about lines 110-140): affine s b x is s.act x + b; pull s b U reads U at the affinely moved base point in the rotated direction; translate b U sends the edge (x, i) to U (x + b, i); the theorem pull_one states pull 1 b U = translate b U. Wilson/Symmetry.lean (about lines 91-100): law_pull and law_translate state that the Wilson law is preserved by pull s t and by translate t. Lattice/Scale.lean (about line 22): block_odd requires every block factor to be odd.
- Consequence, ARGUED from those excerpts: with s = 1 the symmetric clause is covariance of one step under every coarse lattice translation, and with a sign flip it gives the reflections about coarse sites. One physical unit is a whole number of steps on every level, so the translation by one physical unit and the reflection at zero act on every level and commute with every step. This is what lines 35, 2049 and 2060-2062 use.
- Status of this section: CITED second hand (tool-written excerpts), not CHECKED against the verbatim files; line numbers are approximate. Not looked up: the product structure and locality of the block randomness (RG/Patch.lean, RG/Block.lean), which the reflection-positivity step (line 2060) and the Markov steps (lines 1912, 2027) also need. Those stay inside I4.

## 8. Computations

- No exact finite computation is used as a proof step in this check, so no Lean job was run.
- One floating-point toy check, a guide only and not a proof step: B1/scratch/toy92.py tests the one-dimensional analogue of (92), E_r H_0 <= exp(A(n)) (E_n H_0)^{1/2} with A(n) = log Z(n) - n log lambda_0, on 4000 random positive semidefinite transfer matrices and site-product observables. Largest observed log(lhs/rhs) = -0.28 (claim: <= 0). It agrees with my re-derivation of the exponents in (92).


## 9. Attempts to break (110) and (125), and the outcome

Each item is a way the two results could fail. All were CHECKED (by me) against the snapshot lines named. None broke the result.

1. Constants of (105) taken at the observation level m instead of one frozen level. Then C in exp(-Cp) would grow like d_m/L and (110), (125) would be void. The proof takes the constants "for the chosen reference" (line 1984); (105) is a statement on Wilson quantities with no observation level in it (lines 1861-1867, 1944). No break.
2. Joint liminf against iterated limits. A bound on the joint liminf bounds both iterated orders (section 4, item 3). The proof of (113) and line 2079 work along an arbitrary sequence with N and M_min both tending to infinity. No break.
3. Hidden use of the representation on rectangles. On rectangles the proofs use only Wilson reflection positivity and the transfer operator, the local block rules, and the transfer by (92) of one local error function at a time (lines 1743 last two sentences, 2111, 2172). No break.
4. The common part R when alpha_0 is small. (113) needs alpha_0 >= eta > 0; line 2079 passes to a subsequence where alpha_0 tends to its positive upper limit. If the upper limit is zero the claim is immediate. No break.
5. Separate translation invariance from two reflections (lines 2060-2062). I recomputed the composition: on slab two, x goes to x + 2. The step needs theta-invariance of q_inf, reflection positivity for blocked observables beyond a buffer, and the bound r_inf <= q_inf/eta and its shifted form. It does not need ergodicity or uniqueness of a phase. No break, given I4.
6. From separate invariance to o(k) information (lines 2064-2075). Mean ergodic theorem, conditional independence given the invariant sigma-field, which lies in the past of the column process, and decreasing entropy increments. No break.
7. (117) used in (125) at s = p d_h^{-1/6}/2 < 1. Covered by the reduction at line 2092 through (95). No break.
8. (121): events in two conditioned copies bounded by one unconditioned copy. m_x and g_x are functions of a single true history (line 2158); after averaging over the pins each copy has the true law (line 2174); (118) is applied to one copy. No break.
9. Uniformity in the cutoff. The pressure constant in (91) and the constants in (95), (105), (117), (119) are uniform in N (lines 1594, 1861, 2086, 2126); the level-m densities are equicontinuous uniformly in N (line 2054). (110) and (125) are liminf statements: for each eps there is K with the bound minus eps for all N >= K and M_min >= K. No rate in N or M is proved or claimed.
10. Parameter matching. (95), (118), (119) identify a local conditional expectation on the large torus with the reference function only when the top and step parameters agree (lines 2086, 2111, 2120). With period-dependent parameters (125) does not apply. The author says so (line 2223). This is a limit of scope, not an error.

ARGUED, not a proof step: the two results agree with the expected picture. At infinite spatial volume the correlation between the slabs carries information proportional to the volume, so a relative shift is detected with probability tending to one.

RESULT: No failing step found inside the scope; every verdict is CHECKED by me by reading, one checker, not an audit. (91) HOLDS. (92) HOLDS. (105) HOLDS, with (106), (107), (108), (109) HOLDS. (110) HOLDS, with (111), (112), (113), (114), (115), (116) HOLDS. (117) HOLDS, with (118), (119), (120), (121), (122), (123), (124) HOLDS. (125) HOLDS under its stated matching of top and step parameters to one reference cube. All verdicts are conditional on inputs I did not re-prove: I1 = (74) with pins and uniforms (lines 1316-1326, 1484-1488, 1563, 1569), I2 = (35) in its long form with an arbitrary remote multiplier (lines 613-666; the short route at lines 668-680 is not enough for (106)), I3 = (34) (lines 599-608), I4 = the construction facts from the Lean source (equivariance and translation read second hand only; locality of block randomness not looked up), and on the existence of a represented SU(2) history with condition S, which the draft does not prove (line 19). First unproved step for this scope: I1, first used at line 1607. What the scope establishes, conditionally: with the time period p fixed and the spatial periods sent to infinity, jointly with the cutoff or in either order, the fixed-shift distance has liminf >= 1 - C(p) exp(-c(p) d_m^{1/3}) for all levels m >= m_0(p) when the rectangles use the p-cube's own parameters ((110); limit one for raw slabs; no bound at one fixed level along unbounded p), and liminf >= 1 - C_m exp(-c_m p) for every late fixed level m and all p >= P_0 when every p uses one reference cube's top and step parameters ((125)); in that reading the variant's bound exp(-kappa P) fails for every kappa; period-dependent step parameters at one fixed level are not covered by this scope (the draft's later sections, (126)-(168) at lines 2226-2866, not checked here); the scope says nothing for or against the main half-period cube statement, and the author's scope statements (lines 1599, 1953, 1965, 2223) agree with this.
