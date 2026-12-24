> Row 2637, snapshot of 2026-12-24T17:55Z of a run that is still going. Author: Claude Opus 5.6 at max effort. NOT CHECKED by another model.

# kernel-rate: a power rate in the cutoff for the prescribed kernels and arrays (hypothesis H7)

> **Repairs after the referee report (work/referee/KR_report.md: PASS, no fatal point, no step of the proof fails), added by the main worker, 24 Dec 2026.**
> 1. (2.12, section 9) The conditions printed in H10 of RT are weaker than (s3) here. Under H10 the prefactor is bh_K^{6 nu} (<= bh_K^{0.06}) for K >= K_1, not bh_K^{2 nu}; proof in the report, 4.2. A = 3 in RT and the exponents in TC stay as they are.
> 2. (Lemma 2) Gr_i and h are not periodic, so only their sup bounds on the strip are claimed. Nothing else is used.
> 3. (2.13) From contractions 1/4 alone one gets C(1+K-m)^2 4^{-(K-m)}. The stronger conditions printed on p.90 (contractions 1/16 and 1/40) give C 4^{-(K-m)}; proof in the report, 5.1.
> 4. (Section 0) Read "rho = 2 - eta" for "every rate rho < 2".
> 5. The referee adds a proof (5.2, his own, not refereed) that decay by 4^{-1} per step is already enough at every place where TC and RT use H7. So for the arrays condition (s2) is not needed there at all; the nonlinear contraction constant C*_j still needs it.
> 6. By-product (5.3): input (A1) of all-couplings.md follows for the schedules S(i,j) from (S4) and Theorem K, so it no longer rests on Lemma 59.1 of the text.

Author: worker (Claude, Opus 5.6), 24 Dec 2026. Status: complete (sections 0-9), one own second pass, NOT refereed. The wording and the page/line numbers of the quotations were checked by script (`kernel-rate/check_quotes.py`).
Everything here is RELATIVE to "the text" = OpenAI, "Continuum Yang-Mills theory", 15 Nov 2026 = `canli/nov15-text/cym.txt`, quoted as [p.N, l.M] (l = line of cym.txt).
The text's own estimates were not checked. TC = `canli/canli-two/TWO_CUTOFFS.md`, RT = `work/notes/rect-two-cutoff.md`.

## 0. Result in short

**(H7) holds, relative to statements of the text, with every rate rho < 2**, for schedules that satisfy the one extra requirement (s2) which TC and RT already make.
The factor (1+K) is not needed. No constant depends on the number of steps of one type.

Notation (2.0): N >= K >= m; M_{m,K} = a_m/a_K; e(M) = (1 + log M) M^{-2}; "stage constant" Lam(j) = depends only on the smoothing index j, its neighbours, and L(j).

(s2) For one fixed 0 < eta <= 1:  C_step(j) <= L(j)^{eta/2} for all j. Here C_step(j) is the largest of the constants, fixed before L, that stand in front of L^{-2}, L^{-4}, L^{-2}
     in the r_3-, r_4-, r_2-linear part of one step, for both transitions from j.

**Theorem K.** Let the schedule satisfy (s2). For all N >= K >= m (N = infinity allowed), in the exponential norms of the text:
 (a) metrics of level m (unmodified, modified, their inverses, and l = (H - c_d)^{1/2}):   |X^N_m - X^K_m| <= C_{J_m} e(a_m/a_K);
 (b) linear kernels of the step m -> m-1 (A_0, T, Psi, M, N, C_3^{1/2}):   |X^N_m - X^K_m| <= Lam(J_m) e(a_m/a_K);
 (c) arrays r_{2,m}, r_{3,m}, r_{4,m}, in the path norm (18.1) with the text's own working rate sigma_{J_m}, and the numbers alpha_m:
       |r^N_{q,m} - r^K_{q,m}|, |alpha^N_m - alpha^K_m|  <=  (130/eta^4) max_{m<=j<=K} (Lam(J_j) L_j^2)^3 (1 + 2R_{3,*} + 2R_{4,*})(J_K) (1 + Ups_K)(1 + max_{m<=j<=K} Ups_j) (a_K/a_m)^{2-eta}.
**Corollary (H7).** If in addition the delays of the schedule make the stage factors small powers of bh_j (condition (s3) in 2.12), then (c) is <= bh_K^{2 nu} (a_K/a_m)^{2-eta}: H7 with rho = 2 - eta.
For the schedule S* of RT (H10: eta_j = 1/(10j), J_0 >= 5): rho = 2 - 1/50.

Label: PROVED relative to the quoted statements of section 1. Some of these are prose, not displayed formulas: section 3 lists them (R1-R6). The estimate that was missing,
"one classical or loop step is Lipschitz in the linear kernels with a stage constant" (TC, Read-off 2), is proved here (2.5-2.10); it is no longer a read-off.

**Why it works.**
1. The text proves convergence with a detour: fixed periods, Taylor jets on meshes, normal families [p.205-206]. This detour is where the rate gets lost. It is not needed. The classical arrays are fixed LINEAR lifts of explicit symbols
   on the infinite lattice, (9.22) minus base terms; the loop array is a fixed linear lift of an explicit momentum integral, (9.27) with (9.36).
2. These expressions are built from the linear kernels and the input arrays by finitely many sums, products, inverses with a common gap and contour integrals on one common complex strip. So one step is Lipschitz (not only Hoelder)
   in its inputs, with a constant of the stage. No two-constants theorem, no period R, no factor e^{cR}, no loss in the exponent.
3. The linear kernels are explicit alias sums, and they converge like e(M), also on the complex strip and across the apparent poles (Lemmas 1-4).
4. The recursion contracts by L^{-2+eta/2}, L^{-4+eta/2}, L^{-2+eta/2}; the errors form geometric series.

**What is needed beyond the printed text:** only the lower bound (s2) on L(j). With the printed conditions alone (contraction <= 1/4 per step) one gets the factor 4^{-(K-m)}, which is not a power of a_K/a_m with a fixed exponent,
because (16.6) forces L(j) -> infinity. (s2) is allowed where the text chooses L(j) [p.194-195] and is not circular, because C_step is fixed before L [p.90].

## 1. Quoted statements

Ligatures and line breaks are normalised. Formulas are restored from the text extraction, where their symbols are scattered over several lines; words in quotation marks are exact.

**Constants and strips**
- Q1 [p.39, l.2152-2159]: "A constant C_J may depend on all fixed data at smoothing index J, including derivative orders, support exponents, and analytic path widths. It is independent of L, the band's g, the period, and the preceding
  blocking depth. [...] A constant C_L may also depend on L; it is independent of the coupling, the point at which the required small-coupling regime is reached, the period, and the preceding depth. [...] Constants chosen before L may include
  fixed requirements at neighboring smoothing indices."
- Q2 [p.47-48, l.2643-2652]: "A finite positive stage constant C_J may depend only on J, the other stage data, and a fixed number of their neighboring indices as in Section 7.3. [...] The constant is independent of M, L, the preceding block
  lengths, N-m, the coupling, and the period. Positive lower bounds c_J have the same permitted dependence. [...] A statement can be used on a smaller width, and the linear construction makes only finitely many fixed successive width reductions."
- Q3 [p.50, l.2796-2807]: for a periodic analytic symbol F bounded on a strip of width eta, "the absolute Laurent coefficient norm ||F||_{l^1_omega(Z^d)} = Sum_n ||F[n]|| e^{omega|n|_1} [...] is at most C_d (1 + 1/(eta' - omega))^d ||F||_infinity
  for 0 < omega < eta'." For cell kernels (8.1) [l.2811-2832]: a strip bound C_J zeta(L) on each residue gives row sums C'_J zeta(L) and column sums C'_J L^4 zeta(L).

**The history of the metric**
- Q4 [p.198, l.11916-11991]: (17.1) covariance of level m: M^{-4} Sum_{l (M)} f^{m,N}_i(k_l) f^{m,N}_i(k_l)^* / Delta(k_l) + kappa^{-1} Sum_{r=m}^{N-1} M_{m,r}^{-4} Sum_{l (M_{m,r})} f^{m,r}_i f^{m,r}_i^*, k_l = (p + 2 pi l)/M;
  s_m(p) = M^2 Delta(p/M); (17.2) H = diag_{i<j} (G_i G_j h)^{-1}; "along a fixed schedule"; J_j - J_{j-1} in {0,1}; J_j >= 4; odd L_j >= 3.
- Q5 (8.7) [p.52, l.2924-2933]: b(k) = b_M(k)^{J_+} prod_{j=m+2}^{N} b_{M/P_{j-1}}(k)^{eps_j}, P_j = M_{m,j}, eps_j = J_j - J_{j-1} in {0,1}. And [p.199, l.12031-12035]: "write u = p_i + 2 pi l_i and use, for side M/P,
  B_{M/P}(u/M) = sinc(u/(2P))/sinc(u/(2M)) [...] the power on the denominator is J_N <= J_m + N - m".
- Q6 [p.51-52, l.2907-2922]: "The following estimates are uniform in the block depth and all block lengths. For M > 1, put J_+ = J_{m+1} [...] There is a numerical eta > 0 such that on U^4_eta": (8.4) c_{J_m} <= |b(p/M)| <= C_{J_m};
  (8.5) |b(k_l)| <= C_{J_m} omega_{J_+}(l), |e_{i,M}(k_l)| <= CM/(1+|l_i|), omega_a(l) = prod_i (1+|l_i|)^{-a}; (8.6) |Delta(k_l)| >= c M^{-2}(1+|l|^2) for l != 0.
- Q7 (8.8) [p.53, l.2967-2974]: |s_m(k_l)| >= c(1+|l|^2)/L^2 for the one-step aliases l != 0. "The principal one-step alias obeys the exact relation s_m(k_0) = s_{m-1}(p)/L^2."
- Q8 (8.10) [p.54, l.3028-3047]: G_{m,i} = a_i/s_m + R_i, c_{J_m} <= |a_i| <= C_{J_m}, sup|R_i| <= C_{J_m}. "For the noise introduced at r, the corresponding bound is C_{J_m} kappa^{-1} M_{m,r}^{-2}".
- Q9 [p.54, l.3080-3106]: "The regularized component [Gr_i = a_i + s_m R_i] need not be periodic. It and its inverse are nevertheless analytic and bounded by C_{J_m} on a cube U^4_{c_{J_m}}." (8.13): h = 1/(b b^*)(p/M) - Sum_i q_i q_i^* R_i/(a_i Gr_i).
  "It has no remaining s_m denominator and extends h analytically to a smaller cube, with bound C_{J_m} and h(0) = 1. At real nonzero momentum, the first expression and s_m(p) ~ Delta(p) give h >= c_{J_m}. The same Cauchy argument preserves
  nonvanishing on a smaller complex cube. Consequently H, H^{-1} are analytic and bounded there".

**The step kernels**
- Q10 [p.55-58]: (8.14) |G_l| <= C_J L^2/(1+|l|)^2, |rho_l^{-1}| <= C_J L^4/(1+|l|)^4 for l != 0; (8.15), (8.17), (8.18) for A_0 [l.3155-3169, 3209-3238, 3271-3292]: "A smaller complex cube therefore has |v| >= c_J. The established output
  bounds also give |Gr'_i|, |h'| >= c_J there."; (8.20), (8.22) for T [l.3346-3360, 3438-3485]: "The inverse is analytic with bound C_J L^{-2} by the principal box and line lower bounds" (this is f_{2,0}^{-1}).
- Q11 [p.67, l.4016-4029] (8.29): H^{-1}(modified) = H^{-1} + sig(j) H^{-1} d_2^* d_2 H^{-1}; "For every required smoothing index j, fix sig(j) [...] These choices are made from the stage constants before L is chosen."
  (8.30) Z_* = H'^{-1} - T^* H^{-1} T - kappa^{-1} d_1' d_1'^*, F_* = H' Z_* H'; (8.32) F_* = d_2'^* C_3 d_2'.
- Q12 [p.68, l.4128-4160]: "Choose a sufficiently large coefficient gamma_3 > 0 from the stage constants fixed before L, and replace C_3 by C_3 + gamma_3 d_3'^* d_3' at all momenta." "For each j, choose c_d(j) > 0 strictly below the real lower
  bound for H [...] l = (H - c_d I)^{1/2}, C_3^{1/2}. Both are periodic and analytic on a smaller strip, with bounds fixed before L [...] Choose one positively oriented contour [...] Real Hermiticity gives a uniform resolvent bound on the contour.
  On a smaller complex momentum strip, the derivative bounds and a Neumann series preserve it." (8.33) defines M, N by products of J, H^{-1}, T, d_1', kappa^{-1/2}, P'_J, C_3^{1/2}, d_2'.
- Q13, lifts. [p.61, l.3666-3668]: "Later compositions use the lift as a linear operator on coefficients before a closure condition is checked. The same evaluations and subtraction-and-division operators define such an extension to all
  coefficients." Lemma 8.5 [p.61-62, l.3699-3716]: sup|B| <= C_eta sup|F| on a strip of a fixed fraction of the width. [p.65, l.3885]: "All solutions are linear and have the bounds required in the hypotheses for the vacuum step."

**Arrays: classical**
- Q14 [p.75, l.4645-4646]: "Coefficient arrays and their paths are defined on the lattice cover and then periodized." (9.1), (9.2): C_n r_n = sum over translations and labels gamma of r_{n,gamma} t_gamma prod_i Ad(U(gamma_i)) k(U_{p_i}), and the
  path norm max_i sup_{p_i} Sum_{gamma: p_i fixed} |r_{n,gamma}| e^{sigma l_gamma} (1+l_gamma)^{s_path}. [p.76, l.4689-4691]: "the product of its two columns in the quadratic action, and the derivatives of that product, satisfy the same type of
  exponential length estimate, with width, size, and fixed moments chosen before L" (for l_U in A_base).
- Q15 (9.20), (9.21) [p.84, l.5184-5232]: "On every real fiber, c_J M <= Q_0 <= C_J M." "In particular, the completed matrix has a full inverse at the zero fiber." "There is a width c_J > 0, chosen independently of L, for which
  sup_{p in U^4_{c_J}} ||M(p_R)^{1/2} Q_0(p)^{-1} M(p_R)^{1/2}|| <= C_J. Both Q_0(p) and its inverse are analytic there." M is the weight (9.17): L^4 Sum_l (Delta_l + mu^2)|a_l|^2 + |chi|^2, mu = 1/L.
- Q16 (9.22) [p.86, l.5321-5335]: "A'_3(B) = P_3(v_B,B), A'_4(B) = P_4(v_B,B) - (1/2) f_B^t Q_0^{-1} f_B", v_B = (A_0 B, 0), f_B = D_x P_3(v_B,B), P_n = Taylor polynomials of S_joint = A_base + C_3 r_3 + C_4 r_4 + kappa Sum_b s(V_b Z_b^{-1}).
- Q17 [p.86-87, l.5338-5360]: "Choose an external strip width eta_J > 0, independently of L [...] small enough that all partial momentum sums for up to four external arguments remain in the required strips. [...] Later we require C eta_J/L <= sigma_J/2
  to absorb the phase growth on input paths." "At the identity, a transport derivative inserts its directions among the edge occurrences. Repeated derivatives contribute the corresponding fixed power of 1 + l, with bounded local group coefficients.
  The moment in (9.2) controls these powers".
- Q18 [p.88, l.5447-5458]: "This will allow a single coefficient array on the cover to supply all finite-period corrections. Keep the universal kernels fixed and evaluate them on a finite external momentum mesh. Since the periodized matrix and path
  kernels enter the finite-period action, (9.22) gives its stationary coefficient there. [...] On the mesh, Q_0^{-1} at q agrees with the finite-period inverse by §9.4." [p.85, l.5271-5274]: "Periodizing those coefficients, including those of the
  inverse, and sampling the real finite mesh gives the actual periodic matrix and its inverse." Lemma 8.2 [p.50-51, l.2834-2850]: periodization commutes with adjoints and products.
- Q19 [p.89, l.5469-5516; p.90, l.5525-5536]: r'_3 is the lift and path assembly of A'_3 - [A'_base]_3, r'_4 that of A'_4 - [A'_base]_4 - [C_3 r'_3]_4; "The lift has the same type of estimate on a smaller fixed strip. A further fixed reduction
  allows the prescribed polynomial moments". (9.25): R'_3 <= C_step(J,J')(1 + mu^2 R_3), R'_4 <= C_step(J,J')(1 + mu^2 R_3 + mu^4 R_3^2 + mu^4 R_4).
- Q20 [p.90, l.5549-5564]: "All later losses of output width are fixed fractions determined by the argument types and indices, including the lifts, the covariant transports, and the quartic coefficient of the cubic completion." "choose sigma_j > 0 below
  the resulting decay rates for both incoming transitions [...] The resulting step constants are finite and fixed before choosing L." Caps R_{3,*}(j) = 2C_rec(j), R_{4,*}(j) = 5C_rec(j).

**Arrays: loop**
- Q21 (9.27) [p.92, l.5654-5676]: Gamma_loop = (1/2) Tr log Q - Tr log G_U. "These scalar trace logarithms have zero first derivative at the flat field [...] Thus their quadratic variation after stationary substitution uses only the linear centered
  representative x = (A_0 B, 0), together with V = e^B."
- Q22 (9.36) [p.97, l.5937-5963]: d_12 Tr log X = Tr(X_0^{-1} X_12) - Tr(X_0^{-1} X_2 X_0^{-1} X_1), as a mesh average over internal momenta q; "The difference between the mesh average and the integral contains only the modes in R Z^4 \ {0}, and is
  therefore at most C_L e^{-c_L R}, uniformly at those real external mesh points. The same integrals are holomorphic for complex external p in the chosen strip and have the bounds just proved."
- Q23 [p.100, l.6111-6113] (9.41): K^{(2)} = alpha [K']^{(2)}, "since the output curvature metric satisfies H'(0) = I". [p.104-105, l.6395-6423]: K_res(p) = K_loop(p) - alpha K'(p); "Apply the order-preserving two-leg lift of §8.5 to (1/2) K_res";
  the inherited part [p.105-106, l.6446-6467] (9.47) L^4 Sum_l (d_{1,l} A_{0,l})^* h_loop(k_l) d_{1,l} A_{0,l}, "The same lift adds it to the output C_2 and r'_2, with norm at most C_J L^{-2} Ups."

**Schedule and cutoff limit**
- Q24 [p.194, l.11663-11665]: "A single vacuum schedule must serve all the physical fields and test points chosen later. We fix it before making those choices, allowing a finite list of additional requirements at each smoothing index."
  [p.195, l.11715-11719]: "Choose nondecreasing odd L(j) above all the thresholds, including the strict contractions in (9.25) and (9.4). For the inherited loop require C_J L^{-2} <= 1/4 on both transitions. Also impose (16.6)
  (c_beta(j) + 1)/log L(j) <= min(b/4, 1/j^2)." [l.11749-11766]: ||r_{2,m}|| <= Ups_m := 2 varpi_m^{c_loop(j)}, c_loop(j) <= 1/j; "At fixed j, all used powers of Ups_m are g^{-o(1)} as beta_m -> infinity."
  [p.196, l.11780-11781]: "Every finite list of such conditions at j holds once beta_{m-1} exceeds a finite entrance threshold, which may use neighboring L-values."
- Q25 [p.204, l.12381-12421], Assumptions 18.1; "Theorems 8.1 and 9.1 supply them, and Section 9.5 gives the estimates that distinguish the different input coefficients." (1) "Use a fixed linear choice of those lifts on the indicated closed spaces".
  (2) "each step's output r'_3 is an affine map of the input r_3 with linear norm at most C_step L^{-2}, and r'_4 an affine map in r_4 with linear norm at most C_step L^{-4}, depending otherwise by a continuous quadratic polynomial at worst on r_3,
  with input path norm (18.1) below, and output with its own working width. For r'_2 assume the separate bound for its inherited part in (9.47) and its proof and lift with the stated further width losses. These pre-L constant assumptions include the
  claimed uniformity over histories and apply on the whole stipulated ball of input arrays, not just the actual realized Wilson values at each step." And: "The path, tensor, and anchor conventions, lift choices, canonicalization and symmetry
  averages are kept identical at a fixed step as N varies".
- Q26 [p.205, l.12446-12449]: "apply the fixed linear lift with loss of width to the convergent doubly closed tensor, then use the same pre-L positive modification on the three-form space and square-root contour with common real lower bound postulated there."
  [l.12456-12457]: "The minimizing branch of the predictor and its jets at flat use only the smoothing index and block ratio."

**Rates the text states itself (section 59)**
- Q27 [p.485, l.28589-28595] (59.3): "all the flat primitives at an overlapping step i -> i-1 differ between cutoffs N' >= N >= i by at most C y_i^C M_{i,N}^{-c} in any fixed required moment bounds. Step functions depending only on the block ratio and
  smoothing choice themselves don't change with the cutoff." Lemma 59.1 (59.4) [l.28599-28607]: the bulk formal vacuum coefficients differ by C y_i^C M_{i,N}^{-c_p} "in each such moment, for some c_p > 0".
  [p.488, l.28774-28777]: "Finally all step operations on the bounded packets are continuous with the same fixed moments, with difference bounds polynomial in earlier caps and y_i when changing any of the flat inputs (every graph sum here is finite
  order with the stated linear and multilinear bounds; all lifts and finite coupling algebra are fixed linear or polynomial constructions with these bounds)."
- Q28 [p.106-109], Theorem 9.6: the same formulas are differentiated in kappa along the whole history, with bounds uniform in the depth: "The fixed linear exterior lifts commute with the derivative on their closed domains" [p.108, l.6623]; "The frame
  and predictor are independent of kappa" [l.6599]. This is the text's own model for the difference estimates below.

## 2. The proof

### 2.0 Conventions
- Levels are counted from the unit scale: a_0 = 1, a_{m-1} = L_m a_m, M_{m,r} = prod_{m<j<=r} L_j = a_m/a_r. The schedule (J_m, L_m = L(J_m)) is fixed. "Depth N" = the history that starts with the Wilson action at level N.
  Always N >= K >= m, M = M_{m,N}, M' = M_{m,K}. For a quantity X of level m: **dX := X^N - X^K** (depth N minus depth K). N = infinity is allowed: let N -> infinity in the final bounds, the limits exist [Theorem 17.1, Prop. 18.2].
- e(M) = (1 + log M) M^{-2} is decreasing for M >= 1 and e(1) = 1. So e(M_{m-1,K}) <= e(M_{m,K}) =: e_m.
- C_J, c_J: fixed before L (Q1, Q2). Lam(j) >= 1: a stage constant, depends only on j, finitely many neighbouring indices and their pre-L data (caps R_{3,*}, R_{4,*} and widths included) and on L(j). Both may change from line to line, finitely often.
  Neither depends on N, K, m, the period, the coupling, earlier block lengths, or the number of steps with the same index.
- "On the strip" = on U_c = {|Re p_i| < pi + c, |Im p_i| < c}, c = c_J > 0 common to all depths (Q2), reduced finitely often per step. X^* is the analytic adjoint.
- Hu = unmodified metric (8.11), H = modified metric (8.29). (In the extraction both are printed "H".) Gr_i = a_i + s_m R_i is the regularised component of the covariance (script G in the text). Primes = level m-1.
- **Telescoping.** d(XY) = dX Y^N + X^K dY;  d(X^{-1}) = -(X^K)^{-1} dX (X^N)^{-1};  d(X^{1/2}) = (1/2 pi i) oint z^{1/2} (z - X^K)^{-1} dX (z - X^N)^{-1} dz on a common contour.
  So if F is built from data D_1, ..., D_n by a fixed finite number of sums, products, inverses and such contour integrals, with common bounds for all factors, inverses and resolvents in both depths, then |dF| <= C Sum |dD_i|, with C a
  function of these bounds only. Every inverse that occurs is an inverse of ONE depth; no inverse of a mixture is used.

### 2.1 Lemma 1 (pole-free data of the metric, rate e(M))
On the strip:  |d a_i| + |d R_i| + |d s_m| + |d (b b^*)(p/M)|  <=  C_{J_m} e(M_{m,K}).

*Explicit form.* Put P_j = M_{m,j}, eps_j = J_j - J_{j-1}, sinc z = sin z/z, and for u in C^4
   D^N(u) = M^2 Delta(u/M) = Sum_v u_v^2 sinc^2(u_v/2M),
   B^N(u) = b_{m,N}(u/M) = prod_v sinc(u_v/2)^{J_{m+1}} prod_{j=m+2}^{N} sinc(u_v/2P_{j-1})^{eps_j} sinc(u_v/2M)^{-J_N},
   F^N_i(u) = B^N(u)^2 [sinc(u_i/2)/sinc(u_i/2M)]^2.
By Q4, Q5 (and J_{m+1} + Sum eps_j = J_N), with u_l = p + 2 pi l:
   a_i = F_i(p),  s_m = D(p),  b b^* = B(p)^2,  R_i = Sum_{l != 0, |l|_inf <= (M-1)/2} F_i(u_l)/D(u_l) + kappa^{-1} Sum_{r=m}^{N-1} n_{r,i}(p),
where n_{r,i} is built from the blocks between m and r only. (b is even with real coefficients, so b^* = b; the phase e^{i(M-1)u_i/2M} of the line filter cancels in f f^*. So only even functions occur, and all errors are quadratic.)

*Proof.* K = m: both sides are of order one, e(1) = 1. Let K > m and th := (1 + J_K)/M'^2.
 (i) J_K <= J_m + (K - m) and M' >= 3^{K-m}, so 1 + J_K <= 1 + J_m + log M' and **th <= (1 + J_m) e(M')**.
 (ii) Near aliases, |u|^2 <= c_1/th, c_1 a small number. For complex |z| <= 1 one has |log sinc z| <= |z|^2/5. The logarithm of F^N_i(u)/F^K_i(u) is
   Sum_v { 2 Sum_{j=K+1}^{N} eps_j log sinc(u_v/2P_{j-1}) + 2 J_K log sinc(u_v/2M') - 2 J_N log sinc(u_v/2M) } + 2 log sinc(u_i/2M') - 2 log sinc(u_i/2M).
   Use P_{j-1} >= 3^{j-1-K} M', so Sum_{j>K} P_{j-1}^{-2} <= (9/8) M'^{-2}; and J_N M^{-2} <= (J_K + n) 9^{-n} M'^{-2} <= (J_K + 1) M'^{-2}, n = N - K. The modulus is <= (|u|^2/10) M'^{-2} (2 J_K + 4 + 1/8) <= |u|^2 th/4. Hence
        |F^N_i(u)/F^K_i(u) - 1| <= |u|^2 th.                                                                                                       (2.1)
   Also |D^N(u) - D^K(u)| <= C |u|^4/M'^2, and |D(u_l)| >= c(1 + |l|^2) >= c'|u_l|^2 for l != 0 by (8.6), so D^K/D^N = 1 + O(|u_l|^2/M'^2) for l != 0.
 (iii) Sum over l != 0. Put t_l = F_i(u_l)/D(u_l), and t_l = 0 outside the centred range of its depth. By (8.5), (8.6): |t_l| <= C_{J_m} om(l)^2/(1 + |l|^2), om(l) = prod (1 + |l_i|)^{-J_{m+1}}, in every depth.
   If |u_l|^2 <= c_1/th, then l is in both ranges and by (ii) |d t_l| <= C th |u_l|^2 |t^K_l| <= C_{J_m} th om(l)^2.
   If |u_l|^2 > c_1/th, then 1 + |l|^2 >= c/th and each of t^N_l, t^K_l is <= C_{J_m} om(l)^2 th. (This case contains all aliases that are missing in depth K.)  Since Sum_l om(l)^2 <= C, the sum changes by <= C_{J_m} th.
 (iv) l = 0: |p| <= C. If th |p|^2 <= c_1 use (2.1); otherwise th >= c and the bounds of (8.4), (8.10) suffice. |d s_m| <= C/M'^2.
 (v) Noise: the terms r < K agree. The terms r >= K are <= kappa^{-1} C_{J_m} Sum_{r>=K} M_{m,r}^{-2} <= (9/8) kappa^{-1} C_{J_m} M'^{-2} (Q8). QED
*Remark.* The logarithm comes only from the growth of the index J. While J is constant between m and K, e(M') may be replaced by M'^{-2}.

### 2.2 Lemma 2 (metrics)
For X = Gr_i, h, Hu, H, their inverses, and l, at level m, on the strip and hence in the exponential kernel norms:  |dX| <= C_{J_m} e(M_{m,K}).
*Proof.* Gr_i = a_i + s_m R_i. By (8.13) h = 1/(b b^*) - Sum_i q_i q_i^* R_i/(a_i Gr_i). The moduli of b b^*, a_i, Gr_i, h are bounded below by c_{J_m} on a common strip (Q6, Q8, Q9), so telescoping applies to these formulas and to
Hu = diag (Gr_i Gr_j h)^{-1}. H^{-1} = Hu^{-1} + sig(J_m) Hu^{-1} d_2^* d_2 Hu^{-1} is a polynomial in Hu^{-1} with the same number sig(J_m) in both depths (Q11); H is bounded on a strip (Q11, Q12); l by the common contour (Q12).
dX is periodic and analytic on the common strip, so Q3 turns the bound into the exponential norm, with a constant fixed before L. QED

### 2.3 Lemma 3 (stationary columns A_0, T, Psi)
On the strip, for the symbols of the step m -> m-1:  |dA_0| + |dT| + |dPsi| <= Lam(J_m) e(M_{m,K}); the same in the exponential row, column and path norms.
*Pole-free formulas.* k_l = (p + 2 pi l)/L, L = L_m, J = J_m; s' = s_{m-1}(p); s_l = s_m(k_l), so s_0 = s'/L^2 (Q7); b_l, e_{i,l} the one-step box and line filters, f_{1,l} = b_l diag(e_{i,l}), f_{2,l} = b_l diag_{i<j}(e_{i,l} e_{j,l});
Gr_{l,i} = Gr_i(k_l), h_l = h(k_l), Hu_l = Hu(k_l); Gr_{*,l} = (1/4) Sum_i Gr_{l,i}. Put
   R'_i = kappa^{-1} + L^{-4} Sum_{l != 0} b_l b_l^* e_{i,l} e_{i,l}^* Gr_{l,i}/s_l,   ast_i = L^{-2} b_0 b_0^* e_{i,0} e_{i,0}^* Gr_{0,i},   S = Sum_{l != 0} b_l b_l^* Gr_{*,l}/s_l,   v = b_0 b_0^* Gr_{*,0} + (s'/L^2) S.
Then Gr'_i = ast_i + s' R'_i, and
   l != 0:  (A_{0,l})_{ij} = L^{-4} s_l^{-1} Gr_{l,i} f^*_{1,l,i} K'_{ij} + L^{-2} s_l^{-1} b_l^* Gr_{*,l} v^{-1} q_{l,i} q'^*_j/(Gr'_j h'),
   l  = 0:  (A_{0,0})_{ij} = delta_{ij} L^{-2} Gr_{0,i} f^*_{1,0,i}/Gr'_i + q_{0,i} b_0^{-1} ( R'_i/Gr'_i - S/(L^2 v) ) q'^*_j/(Gr'_j h'),
   l != 0:  T_l = L^{-4} Hu_l d_{1,l} diag(Gr_{l,i}/s_l) f^*_{1,l} d_1'^* + L^{-8} b_l b_l^* h'/(s_l^2 h_l) f^*_{2,l} ( s'^2 I - s' Hu' d_1' Gr' d_1'^* ),
   l  = 0:  T_0 = L^{-4} (b_0 b_0^* h'/h_0) f^*_{2,0} + ( HD f_{2,0}^{-1} d_1' Gr' - Hu_0 f_{2,0}^{-1} d_1' R' ) d_1'^*,   HD_{ij} = [Hu_0]_{ij} (R'_i Gr'_j + ast_i R'_j)/(Gr'_i Gr'_j),
   K' = d_1'^* Hu' d_1',   Psi = H^{-1} T H'.
*Derivation.* These are (8.15), (8.17), (8.18), (8.20), (8.22) with the singular factors cancelled. For A_0: the denominator of E_l is (L^2/s') v, so E_l = b_l^* Gr_{*,l} s'/(s_l L^2 v) for l != 0 and E_0 = b_0^{-1}(1 - s' S/(L^2 v));
the row lambda = q'^* G'^{-1}/rho' has the entries q'^*_j/(s' Gr'_j h'), because rho' = s'^2 h'; at l = 0, C_{0,i} = b_0^{-1} ast_i/Gr'_i = b_0^{-1}(1 - s' R'_i/Gr'_i); in E_0 - C_{0,i} and in E_l the factor s' cancels the 1/s' of lambda.
For T: rho_l = s_l^2 h_l, G' = Gr'/s'; at l = 0 use d_{1,0} = f_{2,0}^{-1} d_1' f_{1,0}, L^{-4} f_{1,0} G_0 f_{1,0}^* = G' - R', and Gr'_i Gr'_j - ast_i ast_j = s'(R'_i Gr'_j + ast_i R'_j). (Checked again by hand, and numerically to 2e-11, section 8.)
*Estimate.* The depth enters only through Gr_{l,i}, h_l, Hu_l, s_l (l != 0) at the points k_l, which lie in the strip of level m [p.55, l.3143-3144], and through s', Gr'_i, h', Hu' at p. All filters and all q, d_1 are functions of (J, L) alone.
All denominators have lower bounds that are common to all depths: s_l (Q7); v, Gr'_i, h' (Q10); h_l (Q9); b_0 (Q6); f_{2,0} (Q10). By Lemmas 1, 2 the inputs change by <= C e(M_{m,K}) (level m) and <= C e(M_{m-1,K}) <= C e(M_{m,K}) (level m-1).
Telescoping gives the bound for every alias on the patch; the periodic cell symbol is the sum over the L^4 aliases with bounded phases. Psi by Lemma 2. Then Q3. QED
(The same argument, keeping the powers of L as the text does for the derivative in kappa [p.107], gives bounds with C_J in place of Lam. Not needed.)

### 2.4 Lemma 4 (C_3, M, N)
|dC_3| + |d C_3^{1/2}| + |dM| + |dN| <= Lam(J_m) e(M_{m,K}) on the strip and in the exponential norms.
*Proof.* (T^* H^{-1} T)(p) = L^4 Sum_l T_l^* H(k_l)^{-1} T_l. So F_* (Q11) is a polynomial in H', H'^{-1}, H^{-1}, T: |dF_*| <= Lam e_m. C_3 = Bl(F_*) + gamma_3 d_3'^* d_3', where Bl is the composition of the lifts and averages in the proof of Lemma 8.5,
a fixed linear map with a bound depending on the width (Q13, Q26), and gamma_3 is one number of the stage (Q12). So |dC_3| <= Lam e_m. C_3 has a common positive real lower bound and a common resolvent contour (Q12): d C_3^{1/2} by the contour formula.
M, N are products of these factors by (8.33). QED

### 2.5 Lemma 5 (label sums, at one fixed L)
Let S_c(U) = Sum_{x in Z^4} Sum_g c_g phi_g(tau_x U), with labels g, phi_g(U) = a contraction, with a bounded tensor, of a product of at most C(1 + l_g) link matrices U_e^{+-1}, all e within distance l_g of the anchor of g. Let ||c|| be the path norm (9.2) with
rate sigma and moment s_path >= n. Let a_1, ..., a_n be fine link fields with a_j(x + Lt) = e^{i p_j t} a_j(x) (t in Z^4), Sum_j p_j = 0 mod 2 pi, W = Sum_j |Im p_j|_1, C W/L <= sigma (the restriction on input paths in Q17). Then the n-linear form per coarse cell
    S_c^{(n)}[a_1, ..., a_n] = Sum_{x mod L} Sum_g c_g D^n phi_g(1)[tau_x a_1, ..., tau_x a_n]
converges absolutely, does not depend on the cell, and  |S_c^{(n)}[a_1..a_n]| <= C_n L^4 e^{CW} ||c|| prod_j |a_j|_cell,  |a|_cell = sup over one cell. **It is linear in c and linear in each a_j**, and holomorphic in parameters on which the a_j depend
holomorphically. The same holds in left coordinates U_e = e^{a_e} e^{A_e} with derivatives in a and A.
*Proof.* A derivative of order n of a product of l matrices has at most l^n terms: |D^n phi_g(1)[a_1..a_n]| <= C_n (1 + l_g)^n prod_j max |a_j|, the maximum over the links of g (Q17). A link of tau_x g is at most C(1 + l_g/L) cells away from the anchor cell, so
there |a_j| <= e^{C|Im p_j|(1 + l_g/L)} |a_j|_cell. The sum over the labels with weight (1 + l_g)^n e^{C W l_g/L} is <= C||c|| (fix one plaquette: finitely many orientations). There are L^4 anchors x. Independence of the cell: Sum p_j = 0 mod 2 pi. QED
*Use.* (1) C_n r_n: c = r_n; k(U) = proj (1/2)(U - U^dagger) is linear in U, U^{-1} [p.36, l.1955-1964]. (2) A_base = Sum c_d s(U_p) + (1/2)|l_U k|^2: the labels are pairs of entries of l with a common output anchor, c is bilinear in l, and
||d(l x l)|| <= (||l^N|| + ||l^K||) ||dl|| <= C e_m by Lemma 2 and Q14; the paths are functions of the end points; c_d(J_m) is one number; the average over the finitely many channels is fixed. So for S_loc = A_base + C_3 r_3 + C_4 r_4 and n <= 4:
    |d S_loc^{(n)}[a_1..a_n]| <= Lam(J_m) (e_m + ||dr_3|| + ||dr_4||) prod |a_j|_cell   for fixed fields a_j.                                    (2.2)

### 2.6 Lemma 6 (functions that do not know the depth)
The frames h_x, the bond maps Z_b, the penalty, X (9.7), Z_{b,1}, Z_{b,2}, pi_b, J_{Z,b}, R_U, G_U, T_U and the gauge row (9.9) are, as functions of the fields (U, Phi, V), the same for all depths: their definitions use only J, L, the smoothing weight and
kappa [p.77-78, 91; Q26, Q28]. They are analytic for |A| <= c_J mu, |C|, |B| <= c_J with bounds of the stage [Lemma 9.2, p.79; (9.15), p.82]. G_0(q)^{-1} is bounded by 2L^2 on the strip, because G_0 = Delta + mu^2 >= L^{-2} at real q and changes by a
relative C|Im q| [p.85, l.5238-5241]. So their derivatives at the flat field up to order 4, in plane-wave directions, are multilinear forms, bounded per cell by Lam(J,L) prod |a_j|_cell (Cauchy; for T_U = mu^2 G_U^{-1} by differentiating the inverse).
They depend on the depth ONLY through the fields that are inserted, that is through A_0. QED

### 2.7 Lemma 7 (the two inverses)
In the counting norm of one cell |Q_0(q)^{-1}| <= C_J L^2 on the strip, in both depths, and |d(Q_0^{-1})| <= Lam(J_m) e_m.
*Proof.* Sum_r |a(r)|^2 = L^4 Sum_l |a_l|^2, so M(q_R) >= min(mu^2, 1) = L^{-2} in the counting norm, and (9.21) gives the first claim. By (9.18) Q_0 = q + L_0^* L_0, where L_0 and the penalty part of q do not depend on the depth (Lemma 6), and the rest of q is
the block-diagonal form of K(k_l) = d_{1,l}^* H(k_l) d_{1,l}. So |dQ_0| <= Lam e_m by Lemma 2; telescope the inverse. QED
There is no infrared problem at q = 0: Q_0 >= c_J M > 0 also at the zero fibre (Q15). No finite period occurs.

### 2.8 Proposition 8 (one classical step)
Put v_j = (A_0 B_j, 0; B_j) for coarse plane waves B_j of momenta p_j on the external strip (Q17), Sum p_j = 0, S = S_joint. In derivative normalisation (9.22) reads
    T_3[B_1,B_2,B_3] = D^3 S[v_1,v_2,v_3],     T_4[B_1..B_4] = D^4 S[v_1..v_4] - Sum_{three pairings (ab)(cd)} < f_ab, Q_0(p_a+p_b)^{-1} f_cd >,   f_ab[w] = D^3 S[v_a, v_b, (w;0)]
(T_n = n! A'_n on equal arguments: f_B = D_x P_3 = (1/2) D^3 S[v,v,.], so 4! (1/2) f_B^t Q_0^{-1} f_B = 3 <D^3S[v,v,.], Q_0^{-1} D^3S[v,v,.]>). By Q19, with fixed bounded LINEAR maps Lf_n (lift, path assembly, average over H; the 1/n! included)
    r'_3 = Lf_3( T_3 - [A'_base]^{(3)} ),      r'_4 = Lf_4( T_4 - [A'_base]^{(4)} - [C_3 r'_3]^{(4)} ),                                             (2.3)
from the sup norm on the external strip to the path norm (18.1) with the working rate sigma_{J'}. Claim, with x_m = ||dr_{3,m}||, y_m = ||dr_{4,m}||:
    (S1)  x_{m-1} <= C_step(J_m) L_m^{-2} x_m + Lam(J_m) e_m,
    (S2)  y_{m-1} <= C_step(J_m) L_m^{-4} y_m + Lam(J_m) (x_m + x_{m-1} + e_m).
*Proof.* The right sides of (2.3) are functions of (l, A_0, Q_0^{-1}, l'; r_3, r_4, r'_3). r_3 enters T_3 linearly, r_4 enters T_4 linearly. Split dr'_3 into two parts.
 (A) Data of depth N, input array changed from r_3^K to r_3^N: this is the r_3-linear part of the map applied to dr_3, norm <= C_step L^{-2} x_m, by Q25, which is stated for all input arrays and all histories.
 (B) Array r_3^K fixed, linear data changed from depth K to depth N: telescope. D^3 S = S_loc^{(3)} + penalty. By (2.2) with dr = 0 the change of l costs Lam e_m; the change of the three fields A_0 B_j costs Lam |dA_0| <= Lam e_m by multilinearity
     (Lemmas 3, 5, 6); [A'_base]^{(3)} is (2.2) on the output lattice with l' in place of l, cost Lam e(M_{m-1,K}).
     All these are sup bounds on the external strip, and Lf_3 is bounded. Closedness of the mixed terms is not needed, because Lf_3 is defined and bounded on all coefficients (Q13).
 For r'_4 the same: (A) dr_4 costs C_step L^{-4} y_m. (B) dr_3 enters linearly and quadratically (through f_ab), cost Lam x_m on the ball of radius R_{3,*}; f_ab is a covector on one cell with |f| <= Lam and |df| <= Lam(e_m + x_m);
 Q_0^{-1} by Lemma 7, each product <df, (Q_0^N)^{-1} f^N> + <f^K, d(Q_0^{-1}) f^N> + <f^K, (Q_0^K)^{-1} df> uses inverses of one depth only; [C_3 r'_3]^{(4)} is linear in r'_3, cost Lam x_{m-1}. QED

### 2.9 Proposition 9 (one loop step, and alpha)
By Q21, Q22 the period-limit kernel of the determinant is, for a at -p and b at p,
    a^t K_loop(p) b = int_{[-pi,pi]^4} dq/(2 pi)^4 { (1/2)[ Tr(Q_0(q)^{-1} Q_12(q;p,-p)) - Tr(Q_0(q)^{-1} Q_2(q+p;-p) Q_0(q+p)^{-1} Q_1(q;p)) ] - [ the same with G_U in place of Q ] },                 (2.4)
Q = the full matrix of (9.26), Q_I its derivatives at the flat field in the directions (A_0 B_i, 0; B_i). alpha and r'_2 are (Q23; Lf_2 = the fixed linear two-leg lift with path assembly and average)
    alpha = (1/2) d_t^2 (K_loop)_{22}(t e_1)|_{t=0},      r'_2 = Lf_2( (1/2)(K_loop - alpha K') ) + Lf_2( pullback (9.47) of r_2 ).                 (2.5)
(alpha: H'(0) = I gives [K']^{(2)}(p) = |p|^2 I - p p^t, so [K']^{(2)}_{22}(t e_1) = t^2; then (9.41).) Claim, with z_m = ||dr_{2,m}|| and Ups_m the cap of r_{2,m}:
    (S3)  z_{m-1} <= C_step(J_m) L_m^{-2} z_m + Lam(J_m) (x_m + y_m + (1 + Ups_m) e_m),
    (S4)  |alpha^N_m - alpha^K_m| <= Lam(J_m) (x_m + y_m + e_m).
*Proof.* The cell space of joint tangents has dimension <= C L^4. The entries of Q_I (|I| <= 2) are S_loc^{(2+|I|)} (in left coordinates) with two cell tangents and |I| waves A_0 B_i, plus the penalty and gauge terms: multilinear in the inserted waves, linear in r_3, r_4,
bilinear in l. By (2.2), Lemma 6 and Lemma 3: |Q_I| <= Lam and |dQ_I| <= Lam(e_m + x_m + y_m), for real q and p on the external strip (only partial sums q, q+p occur, |Im(q+p)| = |Im p|). For G_U only A_0 enters. The inverses: Lemma 7, and |G_0^{-1}| <= 2L^2,
independent of the depth. |Tr(XY)| <= C L^4 |X||Y|. The q-domain is compact. So |dK_loop(p)| <= Lam(x_m + y_m + e_m) on the strip. Cauchy's estimate for the second derivative gives (S4).
|alpha| <= C log L_m + C_J [Theorem 9.1] and |dK'| <= C e_m give the bound for the first term of r'_2: the residual K_loop - alpha K' of each depth is doubly closed and vanishes to fourth order, so does the difference, and Lf_2 applies.
The pullback is linear in r_2, with norm C_step L^{-2} for coefficients with a double zero (Q23, Q25), a property that dr_2 inherits; and it is quadratic in A_0, which costs Lam Ups_m |dA_0|. The determinant does not contain r_2, since (7.1) contains only r_3, r_4. QED

### 2.10 Start of the recursion
At level K: depth K starts there with the Wilson matching arrays, which obey the caps, and with r_2 = 0 [Theorem 9.1, p.76]; the arrays of depth N obey the caps at every level. Both are arrays on the same labels: "arrays on the path labels for an earlier step can be extended by zeros in the same alphabet whenever needed" [p.204, l.12417-12418]. So
    x_K <= 2R_{3,*}(J_K),   y_K <= 2R_{4,*}(J_K),   z_K <= Ups_K.

### 2.11 The recursion
Let (s2) hold, w_m := M_{m,K}^{-(2-eta)} = (a_K/a_m)^{2-eta}, Lam_* := max_{m<j<=K} Lam(J_j) L_j^2, Ups^ := max_{m<j<=K} Ups_j, c := (2/eta)/(1 - 3^{-eta/2}), c' := 1/(1 - 3^{-eta/2}).
Note (1 + log M) M^{-eta/2} <= 2/eta for M >= 1, so e_j <= (2/eta) M_{j,K}^{-eta/2} w_j.
 *x.* Iterating (S1) from K down: x_m <= M_{m,K}^{-2+eta/2} x_K + Sum_{j=m+1}^{K} M_{m,j-1}^{-2+eta/2} Lam(J_j) e_j. Since M_{m,K} = M_{m,j-1} L_j M_{j,K}, the j-th term divided by w_m is <= L_j^{2-eta} Lam(J_j) M_{m,j-1}^{-eta/2} (2/eta) M_{j,K}^{-eta/2}
     <= (2/eta) Lam_* 3^{-(K-j) eta/2}. Hence  x_m <= X w_m,  X := x_K + c Lam_*.
 *y.* x_j, x_{j-1} <= X w_j and e_j <= (2/eta) w_j; w_j = M_{m,j-1}^{2-eta} L_j^{2-eta} w_m. So the j-th term of (S2), divided by w_m, is <= M_{m,j-1}^{-4+eta/2+2-eta} Lam_* (2X + 2/eta) <= 9^{-(j-1-m)} Lam_* (2X + 2/eta):  y_m <= Y w_m,  Y := y_K + (9/8) Lam_* (2X + 2/eta).
 *z.* In (S3) the terms x_j + y_j give M_{m,j-1}^{-eta/2} Lam_* (X + Y), the terms (1 + Ups_j) e_j are as for x:  z_m <= Z w_m,  Z := z_K + c' Lam_* (X + Y) + c Lam_* (1 + Ups^).
 *Closed form.* With s := 1 + x_K + y_K + z_K, c >= 2/eta >= 2, c' <= c/2:  X <= c Lam_* s,  Y <= 4 c Lam_*^2 s,  Z <= 4 c^2 Lam_*^3 s (1 + Ups^);  by (S4) |d alpha_m| <= 6 c Lam_*^3 s w_m if Lam_* includes the step j = m. And c <= 5.7/eta^2, 4c^2 <= 130/eta^4.
With s <= (1 + 2R_{3,*} + 2R_{4,*})(J_K) (1 + Ups_K) this is (c) of Theorem K. (a), (b) are Lemmas 2, 3, 4. QED
**Only maxima over the step types that occur between m and K and geometric series enter: nothing depends on the number of steps, of one type or in all.**

### 2.12 H7 in the form used in TC and RT
(s3) Delays: at every level j with index i = J_j,  130 eta^{-4} (Lam(i) L(i)^2)^3 <= bh_j^{nu/2},  (1 + 2R_{3,*} + 2R_{4,*})(i) <= bh_j^{nu/2},  1 + Ups_j <= bh_j^{nu/2}. For fixed i these are lower bounds on bh_j (Q24), of the kind the text allows, and they stay true along a
plateau because bh_j grows with j and Ups_j is smaller than every power of bh_j. Then all maxima over m <= j <= K are <= bh_K^{nu/2}, and
     |r^N_{q,m} - r^K_{q,m}|, |alpha^N_m - alpha^K_m|, |H^N_m - H^K_m|, |A_0^N - A_0^K|, ...  <=  bh_K^{2 nu} (a_K/a_m)^{2-eta}      for all N >= K >= m.   **This is H7 with rho = 2 - eta, without the factor (1+K).**
If one prefers a free prefactor bh_K^P (RT, repair 3), (s3) is needed only with P/4 in place of nu/2, for one fixed P, small or large.
- *Schedules with eta_j -> 0* (S*: C_step(j) <= L(j)^{eta_j/2}, eta_j = 1/(10j)): (s2) holds with eta = max_j eta_j = 1/(10 J_0) <= 1/50 for J_0 >= 5, so rho = 2 - 1/50.
- *Long plateaus.* If all levels between m and K, and the finer levels of depth N, have one type (J,L), even Ups can be dropped: r_2 starts at 0, and (9.4) with C_J L^{-2} <= 1/4 gives ||r_{2,j}|| <= (4/3) C_J L^4 at all levels, so (c) becomes C(J, L, eta) (a_K/a_m)^{2-eta},
  with a constant that depends on the type only.
- *K <= C log(1/a_K)* is not used.

### 2.13 Without (s2)
The text prints: contraction <= 1/4 per step in r_3, r_4, r_2 [p.195, 206]. With this alone, 2.11 gives C 4^{-(K-m)} with stage factors. As a power of a_K/a_m the exponent is log 4/log L on a stretch with block ratio L; since (16.6) forces log L(j) >= j^2 (c_beta(j) + 1), it tends to 0
along the schedule. So H7 with ONE rho > 0 does not follow from the printed conditions alone. It follows from any power-type condition C_step(j) <= L(j)^{2-rho_0} (then every rho < rho_0; repeat 2.11). I see no way around it by estimates: the recursion for
r_3 really is of this form, and C_step(j) is not controlled in the text. But the requirement costs nothing: L(j) is chosen after C_step(j) [p.90, l.5554-5555; p.194-195]. The text does the same in section 59 [p.487, l.28755-28757]:
"Constants are kept before L_i on the unchanged component; take the whole repeated factor at most L_i^{-gamma_0} by the length choices."

## 3. What remains a read-off

These are statements that I take from the text as they stand. They are definitions or bounds that the text writes in words, not displayed formulas. None of them is a rate or a Lipschitz bound.
- R1. The arrays r'_3, r'_4 ARE the fixed linear lifts (2.3) of the infinite-lattice symbols (9.22) minus base terms, on a strip common to all depths [p.88-90, Q18, Q19]. (9.22) is displayed for a
  fixed finite period; the passage to the lattice cover is prose. It can be checked: periodization commutes with products and with the inverse Q_0^{-1} (Q18), so (9.22) at period R is the cover formula on the mesh of period R; the meshes of all admitted periods are dense
  and the cover symbol is continuous. So the cover formula is the only continuous symbol that matches at all periods.
- R2. alpha and r'_2 ARE given by the internal momentum integral (2.4) and by (2.5) [p.92, 97, 104-106, Q21-Q23].
- R3. The lifts are linear also outside the closed space, bounded with a fixed loss of width, and the same for all depths [p.61, 65, 89, 204; Q13, Q25]. For Lemma 4 also the lift of Lemma 8.5 (its proof on p.62 is a composition of linear lifts).
- R4. The separated linear norms C_step L^{-2}, C_step L^{-4}, C_J L^{-2}, with constants fixed before L, on the whole ball of input arrays and for all histories [Assumptions 18.1 (2), p.204, Q25; (9.25); (9.47)]. In 2.8 (A) they are applied to a difference of arrays of two depths.
  They can be checked by counting: at degree 3 (4) all curvatures of C_3 r_3 (C_4 r_4) are linear in the waves and the transports are 1; each factor d_1 A_0 B is <= C_J mu^2 on the strip, in every depth [p.86, l.5346-5349]; there are L^4 anchors per cell. So the part linear in the array is
  <= C_J L^4 mu^6 = C_J L^{-2} (C_J L^4 mu^8 = C_J L^{-4}) times the norm of the array, for EVERY array; the lift has a norm fixed before L [p.89, l.5508-5516]. For r_2: L^4 (C_J L^{-3})^2 = C_J L^{-2} [p.105-106, l.6453-6459].
- R5. sig(j), c_d(j), gamma_3 and the contours are chosen per smoothing index, not per depth [p.67-68, 198, 205; Q11, Q12, Q26].
- R6. Predictor, frames, bond maps and gauge completion do not depend on the depth [p.205, Q26; p.485, Q27; p.108, Q28].
Besides, the theorems of the text themselves: Theorems 8.1, 9.1, 17.1, Lemmas 8.3, 8.5, 9.2, 9.3 with the uniformity stated in Q1, Q2. And two requirements on the schedule that are not printed there: (s2), (s3).

Which statement of the text would have to be strengthened to make H7 a displayed statement: only Assumptions 18.1/Prop. 18.2, by adding (s2) to "a schedule choice to include strict contraction margins" and the words "Lipschitz in the linear kernels with a constant of the stage" to the
sentence on p.205 (l.12450-12463). By sections 2.5-2.9 both are justified by the text's own estimates.

## 4. Constants and what they depend on

| constant | where | depends on | does not depend on |
|---|---|---|---|
| c_J, widths of strips | 2.0 | index j, neighbours; fixed before L (Q1, Q2, Q17, Q20) | L, N, K, m, period, coupling, earlier blocks, plateau length |
| C_{J_m} | Lemmas 1, 2 | J_m, J_{m+1}, kappa, G, representation | all L's, N, K, m, plateau length |
| (1 + log M_{m,K}) in e(M) | Lemma 1 | scale ratio a_m/a_K only (from J_K <= J_m + K - m); absent while J is constant | number of steps as such |
| Lam(J_m) | Lemmas 3-7, S1-S4 | J_m, neighbours, caps R_{3,*}, R_{4,*}(J_m), widths, kappa, G, L(J_m) | N, K, m, period, coupling, plateau length |
| C_step(j) | S1-S3, (s2) | index j, neighbours; fixed before L [p.90] | L and everything else |
| x_K, y_K | 2.10 | caps at the index J_K | everything else |
| Ups_K, max Ups_j | S3, 2.10 | the level, through varpi_j^{c_loop}: smaller than any power of bh_j; on one plateau replaceable by (4/3) C_J L^4 | N, plateau length |
| 130/eta^4 | 2.11 | eta only | everything else |
| nu, threshold of bh | 2.12 | finitely many conditions per index j | N, K, m, plateau length |
| **rho = 2 - eta** | Theorem K | the exponent in (s2) | everything else |

## 5. The points named in the task

- *Suggested route, steps 1, 2 (two-constants theorem, fixed period, Hoelder).* Not needed; replaced by the pole-free formulas (Lemma 3) and by formulas on the infinite lattice (2.8, 2.9). So the exponent is not reduced. Steps 3, 4 are used as suggested.
- *Gap of the Hessians, uniform in the period and in the depth?* Yes: (9.20), (9.21) are per momentum fibre, for every p in a complex strip, with c_J fixed before L. In the counting norm the inverse is <= C_J L^2 (Lemma 7). The zero fibre is included, thanks to mu^2 and the frame component.
- *Strips uniform in N and in the level, for a fixed type?* Yes (Q1, Q2, Q6, Q17, Q20, Q25). *Infinitely many stages:* types between m and K enter by maxima, never by products (2.11); types finer than K enter only through (v) of Lemma 1 (constant C_{J_m}), through J_N/M^2 (absorbed), and
  through the caps at level K.
- *Matching at finite period versus period limit.* Classical arrays: the finite-period coefficient is exactly the restriction of the infinite-lattice symbol to the mesh (Q18), no error. Loop array: it is DEFINED by the period limit [(7.2), p.43, l.2374-2387]; at finite period it differs by
  <= C_L Ups e^{-c_L R}. This never enters here, because the prescribed arrays are the period-free ones.
- *Lifts and loss of width.* Fixed linear maps, one fixed fraction of the width per step; the output rate sigma_{J'} is fixed per index [p.90, Q20], so there is no accumulation over steps, and dr_q is estimated in the same working rate as r_q.
- *Square roots, inverse metrics.* One contour and common bounds per index (Q12), resolvent identity.
- *alpha_m:* second derivative at p = 0 of the holomorphic K_loop: Cauchy, (S4).

## 6. Check of the metric part of TC Lemma 1 (rate 2)

Correct. PROVED again above (Lemma 1), with four remarks.
1. The expansion "1 + O((1+K)|u|^2/M'^2)" of the denominators holds only for (1+K)|u|^2 <= c M'^2. The remaining aliases need the separate bound (iii); TC's "tail |l| > M'/2" is not quite the right range, but the extra aliases cost the same.
2. (1 + K) can be replaced by 1 + log(a_m/a_K); there is no dependence on the lengths of the plateaus.
3. C_m is C_{J_m}: it depends on the type, not on the level (also noted in drafts/check-2619.md, B.2). The exponent in omega is -J_{m+1}; TC prints "-J_m-1", a subscript misprint.
4. The same bound holds for the modified metric (8.29) and for l, which is what the density uses.
The array claim of TC Lemma 1, bh_K^(2nu)(1+K)(a_K/a_m)^(2-eta), is now proved; Read-off 2 of TC can be deleted and replaced by R1-R6. All exponents printed in TC stand (a_{m_1} >= bh_K^2 a_K is enough when rho = 2 - eta).

## 7. Does section 59 of the text already contain H7?

Not literally, but it confirms the mechanism.
- (59.3) states a rate C y_i^C M^{-c} for all linear kernels ("flat primitives"), with an unspecified c > 0: the text estimates crudely (it loses M^{-1/2}, M^{-1/4} on p.484). Its proof works on the complex strip, so it also gives the exponential norms. This is (a), (b) of Theorem K with a smaller exponent.
- Lemma 59.1, (59.4) gives M^{-c_p} for the formal vacuum coefficients, but (i) in polynomial MOMENT norms (59.2), not in exponential path norms; (ii) for packets V_{e,r} of a formal expansion; r = 3, e = 1 and r = 4, e = 2 at tree level and r = 2, e = 2 at one loop correspond to C_3 r_3, C_4 r_4, C_2 r_2
  only up to the choice of the base action, of the completion and of the representative; (iii) under the cost hypothesis (59.1).
- The step "Lipschitz in the kernels" is there one sentence of prose [p.488, l.28774-28777, Q27]. Sections 2.5-2.9 are a proof of the corresponding statement for the arrays of section 9.
- *Fallback, label ARGUED:* Hoelder's inequality between moment decay and the uniform bound in a wider exponential norm gives H7 with rho = c_p (1 - sigma/sigma') > 0. Missing step: the identification of the packets with the arrays, (ii). Not needed after section 2.

## 8. Numerical checks (floating point, own programs, no proofs)

- `kernel-rate/check_linear.py`, log `check_linear.log` (61 s): one step, L = 3, d = 4, kappa = 1.3, complex momenta in a strip of width 0.15, some of them close to the zero set of s'. (17.1)-(17.2), the formulas of Lemma 3, Q_1 A_0 = I - K'/kappa, K A_0 = Q_1^* K', T Hu' d_1' = Hu d_1 A_0, d_1^* T = Q_1^* d_1'^*
  hold up to 2e-11. Differences between depth d and depth 7, index constant J = 4 (Gr is large because it is evaluated at all aliases):

  | d | Gr | h | Hu | H | l | A_0 | T | Psi |
  |---|---|---|---|---|---|---|---|---|
  | 2 | 2.1e-1 | 2.4e-3 | 2.1e-3 | 5.4e-5 | 8.0e-6 | 1.7e-3 | 5.7e-6 | 3.5e-5 |
  | 3 | 2.3e-2 | 2.6e-4 | 2.3e-4 | 5.7e-6 | 8.4e-7 | 1.9e-4 | 6.3e-7 | 3.9e-6 |
  | 4 | 2.6e-3 | 2.9e-5 | 2.5e-5 | 6.3e-7 | 9.3e-8 | 2.1e-5 | 7.0e-8 | 4.4e-7 |
  | ratio 3 to 4 | 9.01 | 9.02 | 9.02 | 9.06 | 9.07 | 9.02 | 9.01 | 9.01 |

  9 = 3^2 is the exponent 2; so for the metrics and the linear kernels no rate better than 2 can hold (numerical statement). (Psi with the unmodified metrics.) With an index that grows by one at every finer level the ratios are between 9.0 and 24.
- `kernel-rate/check_recursion.py`, log `check_recursion.log` (2 s): (S1)-(S4) run as equalities with random block ratios, constants and plateau lengths (3000 cases, a_m/a_K up to e^300) stay below the bounds X, Y, Z of 2.11 (largest quotient 0.57); the closed form 130/eta^4 in 200000 cases; (i) of Lemma 1 in 20000 cases. No violation.
- Not tested numerically: the classical and the loop step themselves (2.8, 2.9). They are telescoping arguments.

## 9. Use elsewhere, weak points

- TC: Lemma 1 stands with all exponents; Read-off 2 is replaced by R1-R6. RT: H7 holds with rho = 2 - 1/50 under H10; A = ceil((P+4)/rho) with P = 2 nu (or a free P) is 3 for small P. drafts/check-2619.md, B.2 and E.1: the label "relative to Read-off 2" can be replaced by "relative to R1-R6 of this file".
  work/referee/S2a_report.md, 5.3, reached the same conclusion in another way (differences in place of the derivative in kappa of Theorem 9.6), label ARGUED there; sections 2.3-2.9 carry this out.
- Where a referee should press first: (1) R4 in 2.8 (A): the constant C_step L^{-2} for the difference of two arrays with the kernels of one depth. (2) R1: that the text's arrays are the lifts of the symbols on the infinite lattice, with one common strip. (3) Lemma 5 for A_base: the product of two entries of l with
  paths through a common anchor, in the path norm. (4) Lemma 6: that nothing in the gauge completion or in the frames remembers the history.
- The result compares the PRESCRIBED data of two depths. It says nothing about the actual densities, couplings z_m or irrelevant data x_m; these are compared in TC and RT.
