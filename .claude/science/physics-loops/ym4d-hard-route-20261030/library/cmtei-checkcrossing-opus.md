# Row 2263 · Check of row 2252 (library/cmteh-nexito-astra62.md, 206 lines)

Checker: Claude Opus 5.5 (laptop subagent). Object read in full at ~/ym4d-lead/clone (lane folder
.claude/science/physics-loops/ym4d-hard-route-20261030). Work log below; table and RESULT at the end.

## Work log

Record revision read: ~/ym4d-lead/clone at d6286d100. Primary files opened: the object (all 206 lines);
gap-wpar-astra62.md L15-45 (row 1953 twin); gap-select-astra62.md L190-275, L385-400 (row 1948 twin);
gap-select-astra62-check-opus.md L39-68; gap-p4-band-carbon.md L88-106; cmteg-shortstep-fable.md L59-84
(row 2235: charge formula H = (d/n) sum k^2 pi_k); cmte-pressure-opus.md L100-140; cmte-contraction-opus.md
L19-32, L65-75 (row 2206: Z = sum lambda_j^{x_i}, telescope A = 8a_1+4a_2+2a_3+a_4); gap-walk85c-repair-astra62.md
L160-178 (boxed KP with spare b|E'(S)|); gap-walk85c-repair-check-opus.md L170-180 (VERDICT HOLDS at
0.816009490); gap-forest-astra62.md L13-21; FINISH.md L72; PurIo.lean L388-408 (beta_j/(K_j log L) ->
11/(3 pi^2), so beta_j = O(log 1/a_j)); cmteg-litcrossover-luna.md L65-79.

Floating-point guides (not proof steps): scratchpad/cmtei-checkcrossing-opus/guide.py, output guide.out.
(a) spectral gap of convolution by h_kappa; (b) identity (6) and comparison (4) on a toy log-affine kernel
(25 states, |E| = 2): both sides of (6) agree to 12 digits at t = 1,2,3; (c) (10) on 400 random reversible
PSD chains, brute force over all sets: no violation; (d) multiplicity example of L171 reproduced.
No Lean job: none of my verdicts uses an exact finite computation.

### Item 1 (L17-33)
- L23 rank form. Re-derived. For l = log w = b x + c, the centred kernel is b u.v (x(uv^-1) = Re(u conj v) = u.v,
  Haar mean of Re g is 0): rank 4 if b != 0, 0 if b = 0. Converse: l = sum a_k U_k; the centred kernel is
  convolution by a class function, which acts on the spin-k/2 isotypic block (dimension (k+1)^2) as the scalar
  a_k/(k+1). So rank = sum_{k>=1, a_k != 0} (k+1)^2. Rank in {0,4} forces a_k = 0 for k >= 2 (9 > 4). L^2
  equality plus continuity gives pointwise affinity on [-1,1]. HOLDS.
- L25 mixture. l' = E_x b_i, l'' = Var_x b_i (Gibbs-weight identity, re-derived). Row 1953 L23-25: w(x) =
  e^{-b(1-x)} + e^t e^{-Rb(1-x)}, R >= 2^512 fixed (the note takes R = 2^512, a case of the row). Two slopes b, Rb:
  Var = (R-1)^2 b^2 p_x(1-p_x) > 0. HOLDS.
- L27 row 1948. Row 1948 eq. (5) confirms l = b x + J V_p, V_p = psi_p - P_d psi_p, psi_p = phi_p(x) - phi_p(-x)
  = 2^{-p}[(1+x)^p-(1-x)^p]; J_p > 0 by (8) there. x^k coefficient (k largest odd <= p) is 2^{1-p} C(p,k) > 0;
  P_d psi_p has degree <= d < k, so the coefficient survives. V_p odd, degree >= 3, so l'' = J_p V_p'' is a
  nonzero odd polynomial: opposite signs near x0 and -x0. Not affine, not convex, not concave. Unprojected well:
  (((1+x)/2)^p)'' = p(p-1)/4 ((1+x)/2)^{p-2} >= 0, one sign. HOLDS. (Needs p >= d+2 or so; "sufficiently large
  p" covers it; row 1952 confirms p >= p_0(b,d) in the construction.)
- L29 T3. (1/3) chi_adj = (1+2cos 2phi)/3 = (4x^2-1)/3; l'' = 8 beta_A/3 for every beta_F. HOLDS. The endpoint
  location near beta_A = 1.25 is CITED numerical context (row 2230 L65-79 agrees); not load-bearing; not checked
  against the paper.
- L31 T1: exclusion by the class definition (one link variable, no other fields). HOLDS (definitional).
- L33: CITED target and quantifiers. Not re-checked against CubicSeed.lean; no item below depends on it except
  the quantifier remark in item 7.

### Item 2 (L35-97)
- L37-45 (1). Telescope 16F_0 - F_4 = sum_i 2^{3-i}(2F_i - F_{i+1}) re-expanded; with Z = lambda_0^t(1+s_t)
  (row 2206 input I1, Lean-cited there) b_i = 2log(1+s_D) - log(1+s_{2D}); 0 <= s_{2D} <= s_D (0 <= u <= 1,
  T >= 0) gives log(1+s_D) <= b_i <= 2log(1+s_D). All b_i >= 0 so b_i <= 2^{i-3} Phi_2, hence (1). Reverse:
  Phi_2 <= 30 log(1+max s); 30 log(1+1/3000) < 1/100. HOLDS.
- L47-52 charge inference. Row 2235 Theorem 2: H = (d/n) sum k^2 pi_k, c_k >= 0. 1 - f(pi)/f(0) = 2 sum_odd pi_k
  <= 2 sum k^2 pi_k = 2(n/d)H. HOLDS.
- L54-61 (2). c >= exp(-2 beta|E|) since x.y >= -1; PSD by exponential series of Gram kernels; A commutes with
  simultaneous gauge (x_e.y_e invariant), so on gauge-invariant f, A f equals the gauge-averaged transfer;
  centre cuts flip 0 or 2 links of a plaquette and both endpoints of a temporal bond. Perron argument standard.
  HOLDS.
- L63-81 (3)-(4). Re-derived: lambda_0 psi/s = I * int c(x,z) nu(dz) in [d_* I, I]; M(x,.) >= d_* nu; A^B s =
  lambda_0^B psi M^B(s/psi); osc(f)/I <= 1/d_*; |M^B f/I - 1| <= (1-d_*)^B/d_* <= e^{-d_* B}/d_* <= delta.
  dP_B/dP_inf = (1+e_0)(1+e_t)/E_inf[(1+e_0)(1+e_t)] with |e| <= delta gives C_delta = ((1+delta)/(1-delta))^2.
  HOLDS. Toy guide: ratio within [1-1e-15, 1+1e-15] at B = 58, far inside C_delta = 9.
- L83-95 (5)-(6). Straight/crossed ratio c(x,x')c(y,y')/(c(x,y')c(y,x')) = exp(beta sum (x-y).(x'-y')) = e^{2J};
  s factors and single-site caps are label-symmetric. Open-chain Ising bonds tau_u independent, mean tanh J_u.
  E[(1_A(X_0)-1_A(Y_0))(1_A(X_t)-1_A(Y_t))] = 2 Cov = 2(p(1-p) - Q) using reversal symmetry p_0 = p_t.
  Gives (6). HOLDS. Guide (b) agrees to 12 digits.
  Remark (not a correction): (6) holds for every strictly positive symmetric kernel with J_u = half the log
  cross-ratio of four weights; log-affinity only makes J_u bilinear, as the note itself says at L95.

### Item 3 (L101-108)
Re-derived: Re(u_i u_j) = a_i a_j - v_i.v_j; Re(u_i u_j u_k) contains -(v_i x v_j).v_k plus known terms. Equal
Gram plus triples give a proper rotation = quaternion conjugation; tree gauge leaves only global conjugation, so
word traces separate gauge orbits. Stone-Weierstrass on the compact quotient; tr u tr v = tr uv + tr uv^-1
linearises products; centre averaging kills odd-winding words. L1 approximation: P(A delta {f_n > 1/2}) <=
2||f_n - 1_A||_1; pi, Haar and the P_B marginals are mutually absolutely continuous (psi continuous > 0, (4)).
|Q(A)-Q(A')| <= P(X_0 in A delta A') + P(X_t in A delta A'). Q_n >= h p_n(1-p_n) passes to the limit for every
p in (0,1). So inf over (7) equals inf over all neutral Borel events. HOLDS.

### Item 4 (L110-127)
- Conditional independence and kernel: each link lies in 6 plaquettes (4 spatial, 2 temporal in temporal gauge);
  staple sum has norm kappa <= 6 beta; density e^{kappa Re(ug)} (uses that log w is linear in Re U_p: this is
  where P enters). Greedy selection: a selected link excludes <= 18 links, so c_0 = 1/19 works. Because h_kappa is
  a class function, a h b = (a r a^-1)(ab) rewrites the holonomy as a product of independent central variables
  times a fixed element. HOLDS.
- Gap c/(1+kappa). The note's route re-checked: h >= e^{kappa-1/2}/z on theta <= r = (1+kappa)^{-1/2};
  z ~ e^kappa (1+kappa)^{-3/2}; k-th root density k sin^2(k phi)/sin^2 phi <= k^3; ||R_g f - f|| <= k ||R_u f - f||
  (powers of u commute, translations are isometries), so 2||f||^2 <= k^5 int_ball ||R_u f - f||^2;
  <f,(I-C_h)f> = (1/2) int h ||R_u f - f||^2; gap >= c(1+kappa)^{3/2}/k^5 with k <= (pi+1)(1+kappa)^{1/2}.
  HOLDS. Different route: the spin-j eigenvalue of convolution by h_kappa is I_{2j+1}(kappa)/I_1(kappa) in [0,1]
  (row 2235 gives b_j = 2(2j+1)I_{2j+1}/beta), decreasing in j, so the mean-zero norm is I_2/I_1. Amos' bound
  I_2/I_1 <= x/(3/2 + sqrt(x^2+9/4)) (CITED, standard) gives 1 - I_2/I_1 >= 3/(2(3+x)) >= 1/(2(1+x)): c = 1/2
  suffices. Float guide: min over a grid of (1 - I_2/I_1)(1+kappa) = 1.0000.
- (8) from the density bound: h_1*H*h_m - 1 = (h_1-1)*H*(h_m-1) (expanded); Cauchy-Schwarz pointwise;
  ||h||_2^2 <= ||h||_inf gives the (1+6beta)^{3/2} prefactor. Q >= p(1-eta)Haar(A^c), 1-p <= (1+eta)Haar(A^c).
  HOLDS. Calibration: PurIo.lean L404-405, beta_j/(K_j log L) -> 11/(3 pi^2), so beta_j = O(log 1/a_j) and
  eta -> 0 at loop length ~ 1/a_j. HOLDS.
- k loops with private links: joint conditional density in [(1-eta)^k,(1+eta)^k] against product Haar; ratio
  bound [(1-eta)/(1+eta)]^k. HOLDS. Correction (notation only): the symbol k is used both for the root order
  ceil(pi/r) at L120 and for the number of loops at L127; they are unrelated.

### Item 5 (L129-135)
Z_phi(A0)/Z_phi in [(1-eta)^k,(1+eta)^k] x (same product Haar probability) for each fixed wall, since fixing wall
links only changes staples (norm still <= 6 beta). Z_pi/Z_0 = f(pi)/f(0) in [(1-2 eps_0)_+, 1] on the cube by
item 2's charge line with H <= eps_0. Product gives (8a). HOLDS. Scope as stated: walls fixed, a finite centre
flip, no derivative control, no periodic sewing. "From (H) and P": P enters only through the tilt form in (8).

### Item 6 (L137)
U_{aR} U_{bR}^{-1} = U_a U_R U_R^{-1} U_b^{-1} = U_a U_b^{-1}, the plaquette. Each closed walk has no repeated
edge, so each is smoothed by (8) alone; the pair shares R and has only 1 + 3 private links, so the k-loop
condition fails. HOLDS (an illustration, not a theorem about Wilson correlations).

### Item 7 (L139-171)
- L146 reformulation via (6) and the tanh(2beta|E|)^t bound (|J_u| <= 2beta|E|; E d^2 = 2p(1-p)). HOLDS.
- (10) first part: (4) applied to Q_B, p_B, 1-p_B gives C^{-3} g <= g_B <= C^3 g. HOLDS.
- (10) upper: Q = p(1-p) - <f, M^t f>, f = 1_A - p neutral and centred; psi-conjugation makes M unitarily
  equivalent to A/lambda_0, PSD and compact, so <f,M^t f> <= q^t ||f||^2. HOLDS.
- (10) lower (Cheeger): coarea gives int|f^2(x)-f^2(y)| dJ = 2 int_0^inf Q({f^2>s}) ds >= g ||f||^2 for f >= 0
  on a set of mass <= 1/2 (Q >= g p(1-p) >= g p/2); Cauchy-Schwarz with (f(x)+f(y))^2 <= 2(f^2(x)+f^2(y)) gives
  E(f) >= g^2 ||f||^2/8; median split gives E(f) >= (g^2/8) Var f; E(f) = <f,(I-M^t)f>. HOLDS. Level sets of a
  neutral f are neutral; item 3 extends g from (7) to them. Float guide (c): no violation in 400 tests.
- (11): both bounds re-derived; the upper needs h C^3 < 1, which the note states. HOLDS.
- Equivalence. TWO-SIDED, index by index, at the same t = D_j and the same r':
  (9) with h on Sigma_i(D_j)  =>  r' mu_i >= gamma(h) := -log(1 - h^2/(8 C_delta^6)) >= h^2/(8 C_delta^6);
  r' mu_i >= gamma > 0         =>  (9) with h = C_delta^{-3}(1 - e^{-gamma}).
  Correction: the round trip is h -> about h^2/(8 C_delta^9); so the equivalence is "some cutoff-independent h > 0
  iff some cutoff-independent physical gap mu_0 > 0", not with the same constant. The note's "up to
  relaxation-time factors" says this; at delta = 1/2, C_delta = 9.
- Necessity. Phi_2(D) <= 1/100 gives q_i^D <= e^{2^{i-3}/100} - 1 <= e^{1/100} - 1 < 0.01006, so r mu_i >= 4.59
  and (9) holds with h = (2 - e^{1/100}) C_delta^{-3} > 0.9899 C_delta^{-3}, on every k in A_r, D = r L^k.
  HOLDS. Correction (quantifier): (9) as written asks for indices where (H) holds. The entrance A_r infinite
  (cmte-pressure-opus L111-130) gives (9) on A_r, which need not meet the (H) indices. Necessity is exact for the
  note's target (entrance along an infinite subset of the (H) indices, L33).
- Not sufficient for the entrance: see item 8.

### Item 8 (L171)
T^D = e^{-c} I + (1-e^{-c}) Pi (Pi idempotent); crossing ratio exactly 1 - e^{-c} for every nontrivial set;
excited eigenvalue u with multiplicity m-1, so s_D = (m-1)e^{-c}. HOLDS (guide (d) reproduces it). Abstract
reversible transfer; no Wilson realisation, as the note says.

### Item 9 (L173-200)
- L175-183 strong cluster bound: recursion Z(S) = Z(S-p) + sum_gamma E[prod v] Z(S \ N[gamma]) re-derived
  (T' must avoid N[gamma], disjoint links factor); induction ratio bounds 2^{(Delta+1)k}; |log(1+w)| <= log 2 for
  |w| <= 1/2; connected-support coefficients and lifting for 4k+4 < D; Cauchy tail times 16 D^4 -> 0. HOLDS.
  (The argument is generic: it works for SU(2) at small beta too.)
- L185 abelian H <= beta: increments phi/(nd) on dn^3 plaquettes; contact <= beta n/d; H = (d/n)(-log f)'' <=
  beta. HOLDS.
- L187 SU(2) on [0, 0.816009490]: the boxed KP of row 2186 L172-176 carries exp{a(S) + b|E'(S)|}, b > 0 uniform,
  for every real |beta| <= 0.816009490 on even tori with periods >= 26; row 2187 VERDICT HOLDS; FINISH L72
  agrees. |S| <= 6|E'(S)| (every face has a retained side, each link in 6 faces), so on |z| <= e^{b/12} the
  activity |z|^{|S|} M(S) <= M(S) e^{b|E'|/2}: KP survives with half the spare. log Z = O(volume) there; Cauchy
  at z = 1 gives a tail ~ e^{-b(D-4)/48}; times D^4 -> 0. Then (1) and (10) give (9). HOLDS given the CITED,
  checked KP input. Requires even D >= 26 for both D^4 and (2D)^4 (the note states this).
- L189 weak U(1) rank: beta cos(alpha - gamma) has rank 2. HOLDS (trivial).
- L191-198 compact U(1) stiffness at fixed box: formula matches the abelian lift; sheet telescoping gives
  sum phi_p = 0 near identity, sum sin phi_p = O(|phi|^3), beta Var = O(beta^{-2}), contact -> 1. HOLDS at fixed
  (d,n). Uniform-in-box extension correctly labelled ARGUED.
- L200 T5: rotor inertia beta n^{s-2} re-derived (n^s links, increment Delta alpha/n); heat-kernel ratio
  exp(-2/(beta n)) for cos 2alpha at time n when s = 4; (10) then forces g -> 0 in the rotor. Rotor calculation
  HOLDS; the five-dimensional statements are GUESSED as labelled; NOT CHECKED beyond the rotor.
  (Float guide: the cited Bessel-ratio bound used in item 4's second route holds on a grid to 1e-5..1e5.)

## Verdict table

Checker for every row: Claude Opus 5.5 (this row 2263), by hand, line by line, against the primary files
listed above. Floating-point runs are guides only. No Lean job (no exact finite computation is used).

| Item | Lines | Verdict | Label | Correction / note |
|---|---|---|---|---|
| 1 | L17-33 | HOLDS | PROVED (note); CHECKED by Claude Opus 5.5, rank form by Peter-Weyl block count, curvature signs re-derived against rows 1948 eq. (5) and 1953 L23-25 | Row 1953 allows any R >= 2^512; the note uses one case. Mixed-action endpoint (L29) is CITED numerical context, not checked, not load-bearing. L33 quantifiers CITED, not re-checked. |
| 2 | L35-97 | HOLDS | PROVED; CHECKED (Doeblin constants, C_delta, Ising-bond identity re-derived; toy guide agrees to 12 digits) | Remark only: (6) holds for any positive symmetric kernel with J_u = half the log cross-ratio; log-affinity makes it bilinear (the note says so at L95). |
| 3 | L101-108 | HOLDS | PROVED; CHECKED | inf over (7) equals inf over all neutral Borel events, small p included. |
| 4 | L110-127 | HOLDS WITH CORRECTION | PROVED; CHECKED; gap also re-derived by a second route (spin-j eigenvalue I_{2j+1}/I_1 plus Amos' bound, CITED) giving c = 1/2 | Notation: k is both the root order ceil(pi/r) (L120) and the loop count (L127). c_0 = 1/19 suffices. No mathematical error found. |
| 5 | L129-135 | HOLDS | PROVED conditional on (H); CHECKED | P is used only via the tilt form of (8). Scope as stated: both walls fixed, no angle derivatives, no periodic sewing. |
| 6 | L137 | HOLDS | PROVED (illustration); CHECKED | none |
| 7 | L139-171 | HOLDS WITH CORRECTION | PROVED; CHECKED (Cheeger, spectral bound, (11) re-derived; float guide on 400 chains) | Equivalence is two-sided, index by index, at t = D_j: (9) with h => r' mu_i >= -log(1 - h^2/(8 C_delta^6)); r' mu_i >= gamma => (9) with h = C_delta^{-3}(1 - e^{-gamma}). Constants are not preserved on the round trip (h -> ~h^2/(8 C_delta^9)). Necessity: the entrance gives (9) with h = (2 - e^{1/100}) C_delta^{-3} and r mu_i >= 4.59 on its own index set; it lands on "(H) indices" only if the entrance is taken along them (the note's L33 target), not from "A_r infinite" alone. |
| 8 | L171 | HOLDS | PROVED (abstract transfer); CHECKED | No Wilson realisation, as stated. So (9) is necessary, not sufficient, for the entrance. |
| 9 | L173-200 | HOLDS | PROVED given CITED KP (rows 2186/2187, FINISH L72); CHECKED; compact U(1) fixed-box stiffness CHECKED; uniform weak-coupling U(1) ARGUED (as labelled); 5D GUESSED (as labelled), rotor computation CHECKED | KP spare weight b|E'(S)| confirmed in row 2186 L176; |S| <= 6|E'(S)| pays |z| <= e^{b/12}. Needs even D >= 26 (stated). 5D statements beyond the rotor NOT CHECKED. |

RESULT: All nine items hold; none fails. Items 1, 2, 3, 5, 6, 8 and 9 hold as written (item 9 given the checked
KP input of rows 2186/2187 at beta <= 0.816009490; its 5D part is a labelled heuristic). Item 4 holds with a
notation correction only; the convolution gap c/(1+kappa) and the k-th-root argument are correct, and a second
route via Bessel ratios gives c = 1/2. Item 1 holds: bare log-affinity (rank 4 form) separates both coexistence
twins (row 1953 by strict log-convexity, row 1948 by an odd nonzero l''). Item 7 holds with a correction: the
equivalence of (9) with a cutoff-independent neutral gap in physical units on the four boxes Sigma_i(D_j) is
two-sided, index by index, with h -> gamma = -log(1 - h^2/(8 C_delta^6)) and gamma -> h = C_delta^{-3}(1 - e^{-gamma});
it is qualitative (constants change on the round trip). (9) is necessary for the entrance (h = (2 - e^{1/100}) C_delta^{-3},
r mu >= 4.59) on the entrance's own indices; to sit on the (H) indices the entrance must be taken along them.
By item 8, (9) is not sufficient: multiplicity and electric flux remain separate. First unproved step unchanged:
derive (9) (equivalently the physical-unit neutral box gap) from (H) and log-affinity on all four boxes along one
common infinite (H) subsequence. Nothing new was proved here; no Lean job was run.
