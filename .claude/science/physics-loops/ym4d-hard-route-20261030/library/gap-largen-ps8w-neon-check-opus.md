# FINISH row 1776: check of row 1765 (gap-largen-ps8w-neon.md)

checker: Claude Opus 5.5 (row 1776, gap-largen-ps8w-neon-check-opus)
object: `library/gap-largen-ps8w-neon.md` (row 1765, Gemini 4 Neon xhigh, author only)
branch: claude/ym4d-hard-route at 630d68dc5

## Plan

1. Read the note in full, and rows 1722, 1744, 1748 for the conventions.
2. Rule on items 1-9 of the brief, in order.
3. Check algebra with exact sympy / fractions scripts outside the clone.
4. Write a RESULT line.

## Progress

- Step 1 done. Read the checked file in full (375 lines). Read row 1722 sections 2 and 4 ((P) twin form, Theorem U1, the winding family of 2.2, the definition of (PS') and (PS'_exact)), row 1744 in full (298 lines), and check 1748 in full. Read crux card section 3 (twin test).
- Step 2 in progress: item-by-item notes below. Exact guide scripts next.
- Step 3 done. Exact guides run with python3 -I (fractions; sympy is not installed). Scripts and logs are outside the repo in /private/tmp/claude-501/ps8w-neon-check/ (thm1.py, consts.py, *.log). They are guides, not proof. Findings are in the items below.

## Method and provenance

I read every step of the checked file and redid each derivation by hand. Where it cites rows 1720, 1722, 1744 or check 1748, I read the cited lines. The author is Gemini 4 Neon; the checker is Claude Opus 5.5, a different provider. Most items follow the author's route. Two items use a different route: the rotation step of Theorem 1 (I rotate the configuration, not the gauge) and a direct check of (P) on the plaquette loop in 2D. No step is checked in Lean or by a repository computation. The scratch scripts are guides only.

## Item 1. Conventions. HOLDS

- (P) and (C) in section 1 of the checked file are the display of row 1744, word for word: the same cut rule, the same insertion of p^-1 or p at the cut, the same factor beta/(2n). The one-plaquette recursion (T1.2), (1 - i beta s) W_k + sum W_j W_(k-j) = (beta/2)(W_(k-1) - W_(k+1)), is row 1722's twin equation (P) with 2u = beta. Checked against row 1722 section 2.
- beta is the coupling of the action N beta sum Re Tr U_p, as in rows 1720, 1722 and 1744. The Gross-Witten point is beta = 1. The pressure is (N^2 P)^-1 log Z with P the unoriented plaquettes, as in row 1744.
- (PS') and (PS'_exact) are cited from row 1722 section 4. The centre W_beta is translation invariant with W_beta(p) real. Correct.
- Change of object, declared by the author: Theorem 1 and Proposition 1B are on Z^2, with two incident faces per link, not six. Row 1722 states (PS') and (PS'_exact) on Z^4 only. So these two results concern the 2D transcription of (PS'). This is not a hidden change, but it limits what item 2 can refute (see there). Theorem 4 uses a box with frozen boundary links instead of a torus. Its conclusion is about (P)+(C) on Z^4, so the object is unchanged.

## Item 2. Theorem 1 (2D winding family). HOLDS as a 2D theorem; HOLDS AFTER CORRECTION in what it claims to refute

Mathematics (PROVED by the author; checked line by line here):

- (T1.3). I expanded both sides by hand at z^-2, z^-1, z^0, z^1, z^2. They agree. The z^0 step uses 2 beta cos(phi) + 2 beta sin^2(phi)/cos(phi) = 2 beta/cos(phi). Exact guide: the Laurent identity holds in exact rational arithmetic at six points (beta, tan(phi/2)) = (2, 1/10), (2, 1/5), (3/2, 1/20), (5, 1/4), (12, 1/3), (7/5, -1/30).
- Branch and coefficients. The quadratic 1 - 2x e^(i phi) z + e^(2i phi) z^2 has its two roots on |z| = 1 because |x| < 1. So the square root is single-valued in the open disc. The z^-1, z^0, z^1 coefficients of S give H(0) = 1 and H'(0) = 2 W_1. I checked the real and imaginary parts of the z^1 coefficient by hand. From S^2 = Q, G^2 + b'G = u(z + W_1). The z^k coefficient gives (T1.2) with W_0 = 1. Exact guide: from the series of S, the recursion holds exactly for k < 25 at the six points.
- Positivity. On the circle, (T1.4) holds (hand check; matches the float guide). The density is (beta/pi) cos((alpha+phi)/2) sqrt(1/(beta cos phi) - sin^2((alpha-phi)/2)) on |alpha - phi| <= theta_c. It is nonnegative exactly when |phi| + theta_c/2 <= pi/2, that is theta_c <= pi - 2|phi|. This is equivalent to beta cos^3(phi) >= 1 (hand check of the equivalence). The sign of S on the arc is fixed by S(e^(-i phi)) = 2 sqrt(beta cos phi) > 0, using the radial path where the square root stays positive. Exact guide: the 10 x 10 Toeplitz matrices of the moments are positive definite at all six points. Outside the domain (beta = 2, tan(phi/2) = 1/2, beta cos^3 = 0.43) the 3 x 3 Toeplitz matrix already fails. So the domain is maximal for this closed form. It is not shown maximal over all positive solutions with Im W_1 = s, and the file does not claim that.
- s'(phi) = (beta cos^3 phi - 1)/(beta cos^2 phi) and s(phi_max) = sin^3(phi_max) = (1 - beta^(-2/3))^(3/2). Checked. The members are distinct because s is strictly increasing. So for every beta > 1 the family is a genuine continuum of distinct solutions.
- Lemmas 1.1 and 1.2: see item 3.
- (P) at the edge e'. The derivation D = D_A + D_B is the derivative u_(e') -> e^(itX) u_(e') with all other links fixed: D(A) = 1 (x) A and D(B) = -B (x) 1 agree with A = u_(e') u*_((0,2),1) and B = u*_(e'). D(A* B*) = 0, so D kills every other link. Lemma 1.2 applies to D_A and to D_B; the scalar terms +i beta s and -i beta s cancel in xi(A) - xi(B). The cut and insertion conventions match (P). Checked.
- Independent check (PROVED by the checker, by hand). For the loop l = p_+ (n = 1), (P) reads W_1 = (beta/2)[1 - W_2 + W_1^2 - |W_1|^2]. By (T1.2) at k = 1, (beta/2)(1 - W_2) = (1 - i beta s) W_1, and (beta/2) W_1 (W_1 - conj W_1) = i beta s W_1. The sum is W_1. So (P) holds on the plaquette, and the cancellation of the i beta s terms is visible.
- Symmetries. Translation: the column argument with Lemma 1.1 is correct. Rotation: the file shows that the horizontal-axial plaquettes are free with law rho_phi, then says "hence" rotation invariance. A step is missing: the rotated configuration must be shown to be a horizontal-axial configuration with free rho_phi plaquettes. I supplied it. Under the clockwise rotation (x, y) -> (y, -x) the rotated links are horizontal-axial with v(0, y) = 1. Their lower-left plaquettes are u*_((x,a),1) P_(x,a) u_((x,a),1) with x = -b - 1. Each is a conjugate of P_(x,a) by an element of the same column at lower rows. Lemma 1.1 by induction on the row gives a free family with law rho_phi. Two horizontal-axial configurations with free rho_phi plaquettes have the same law of links. So w_phi is rotation invariant. The gap is closed; rotation invariance is load-bearing because (P) at vertical edges uses it.
- (C). In 2D the two faces at a link are one positive plaquette and the reverse of a translate. So (C) holds for every translation-invariant state. The same pairing holds in every dimension d >= 2 (checked: at a link in direction mu, the faces in the (mu, nu) plane on the two sides are a plaquette and the reverse of a translate). So (C) is automatic for translation-invariant states in 4D as well.

Consistency with Gross-Witten (PROVED by the checker). At phi = 0 the density is (beta/pi) cos(alpha/2) sqrt(1/beta - sin^2(alpha/2)). With lambda = 2/beta this is the Gross-Witten weak density (2/(pi lambda)) cos(alpha/2) sqrt(lambda/2 - sin^2(alpha/2)), and R(0) = 1 - 1/(2 beta). So phi = 0 is the 2D Wilson master field: free plaquettes with the Gross-Witten law (CITED: Gross and Witten 1980; free plaquettes in axial gauge are the standard 2D large-N picture).

Coexistence with a unique Gibbs state (ARGUED by the checker; the facts used are CITED from memory, UNVERIFIED here):
- At each finite N, 2D Wilson theory with free boundary conditions is a product of i.i.d. plaquettes in axial gauge, and its Gibbs state is unique. The empirical spectral law of one plaquette obeys a large-deviation principle at speed N^2 with the unique Gross-Witten minimiser (Hiai-Petz type, UNVERIFIED). So every planar limit point of Wilson states has a Gross-Witten plaquette and Im w(p) = 0. The members with phi != 0 are not limit points of Wilson Gibbs states.
- They are planar limits of other laws. Example 1 (in the file): the tilted 2D ensemble of Proposition 1B. Its tilt force cancels at each link where f' = 1, its leakage tends to zero, so by row 1744's transfer argument (copied to 2D) its planar limits solve the untilted (P)+(C) with Im w(p) = b. Example 2 (row 1722 section 2.2): the Wilson law conditioned on the U(1) flux of each plaquette, an event of probability exp(-c N^2) per plaquette.
- Why the equations do not see this. At finite N the Schwinger-Dyson equations are the infinitesimal DLR condition and they fix the Gibbs state. At N = infinity, (P) and (C) are first-order and local. They cannot see the cost at speed N^2 of the wall "an eigenvalue at pi", where these densities vanish. So "unique Gibbs state" and "many tracial solutions of (P)+(C)" do not conflict.

Does Theorem 1 refute (PS') as stated? No, and here the file needs correction.
- (PS') and (PS'_exact) of row 1722 section 4 are statements on Z^4. Theorem 1 refutes their verbatim 2D transcription: (PS'_exact) on Z^2 is false for every beta > 1, and (PS') on Z^2 is false for every eps < (1 - beta^(-2/3))^(3/2) (and l0 >= 4, so that a plaquette is tested). The quantifiers of (PS') put no Gibbs or invariance condition on w, so the 2D transcription is refuted as stated. The 4D statements are not touched.
- What the 2D result does show for 4D (ARGUED): any proof of (PS'_exact) or of the weak-side (PS') in 4D must use an input that is false in 2D. (P)+(C) with positivity is not enough in 2D.
- Correction 1. "Row 1722's Theorem U1 was an artifact of having only one plaquette per link" overstates. Theorem U1 is a correct one-plaquette theorem, and row 1722 never claimed it for d >= 2. Row 1722 section 6 already ARGUED (PS') false in a metastability window. Row 1744 (check 1748, item 1 and point 1) already gave 4D flux trials that satisfy (C) exactly, with residual O(1/beta), and said that (11) would refute (PS'). What is new here is an exact (zero-residual) instance, in 2D.
- Correction 2. "(C) fails to kill winding flux once d >= 2" is proved for exact solutions only in d = 2. In 4D, exact flux solutions are the open question of PS8w.

## Item 3. Lemmas 1.1 and 1.2; Proposition 1B. HOLDS

- Lemma 1.1. Correct (a standard fact). The m-fold induction is correct because the algebra generated by A and the u_i B_i u_i* equals the algebra generated by A and the B_i when u_i is in A.
- Lemma 1.2. Correct. For i >= 2 the factor tau(x_1 ... x_(i-1) p) vanishes after p = tau(p) + p°; for i = 1 the factor tau(q x_2 ... x_r) vanishes in the same way. The RHS cases are correct. This is the known fact that a conjugate variable stays a conjugate variable in a free product (Voiculescu, CITED from memory). D_A respects A A* = 1 (checked).
- The moment identities for D_A and D_B, positive and negative powers, are correct (hand check of D_A(A^k), D_B(B^k) and D_A(A^-m) against (T1.2) and its conjugate).
- Proposition 1B (2D finite-N zero leakage for beta >= 12). The spanning tree has (L+1)^2 - 1 links and leaves L^2 links, one per plaquette. So the plaquettes are i.i.d. Numerator: v <= pi b < 5/16 on |theta| > pi/2. Denominator: v >= v(phi) - 1/(2 beta) on I_eps with v(phi) > 1; the Vandermonde average is at least 2 log(2 eps/(pi e)) (the minimum at d = 0 checked from the derivative log(|d+eps|/|d-eps|)). The ratio, the bracket and its monotonicity are correct. Exact guides: 5808/49 < 119 and (27/10)^5 = 143.489... > 143 hold, so the bound 23/4 - log(12 pi^2) > 3/4 holds (the bracket is 0.976). So (T1.7) holds, and the 2D form of row 1744's (11) follows because |f' - 1|^2 <= (1 + sup|f'|)^2 1_{|theta| > pi/2}.
- Note: this is the 2D transcription of (11). It does not touch the 4D condition.

## Item 4. Theorem 2 (4D pressure bracket and slope). HOLDS AFTER CORRECTION

- Step 1. The one-plaquette limit p_GWW is the classical Gross-Witten free energy, alpha^2/4 for alpha <= 1 and alpha - (1/2) log alpha - 3/4 for alpha >= 1, in this normalisation (CITED; it matches m(alpha) = 1 - 1/(2 alpha)). The file's derivation by a one-matrix defect concentration plus Theorem U1 is a sketch (ARGUED). The result is standard, so this does not affect the theorem.
- Step 2. Correct: the temporal-gauge upper bound of row 1744 with z_N = exp(N^2 (p_(1,N)(beta) - beta)), and m'/P -> 1/2.
- Step 3. The Gibbs variational inequality, E[U] = m_N(alpha) I (conjugation and inversion invariance), the products of independent links, and the KL term N^2 (alpha m_N - p_(1,N)) per link are correct. Counting error: a seam temporal plaquette (x_4 = L - 1) has four remaining links, not three (both temporal links are at the seam). Its fraction is 1/L, so the limit (T2.3) is unchanged.
- The expansion ((1-eps)^2 + (1-eps)^4)/2 = 1 - 3 eps + (eps^2/2)((eps-2)^2 + 3) is exact (guide at eps = 1/7). With alpha = 6 beta, the lower bound beta - (1/4) log beta - 3/8 - (1/4) log 6 follows. (T2.1) holds for beta >= 1.
- Step 4. The secant from beta/2 to beta gives exactly 1 - (log 12)/(2 beta) (guide at beta = 2, 3.7, 10). Needs beta >= 2. Correct.
- Correction 1 (a false exact witness). The file twice says "12^2 = 144 < (27/10)^5 < e^5". This is false: (27/10)^5 = 14348907/100000 = 143.489 < 144. The conclusion log 12 < 5/2 is true, because e^5 > 144: for example e > 271/100 and (271/100)^5 = 146.17 > 144 (exact guide). So p'_-(2) >= 1 - (1/4) log 12 = 0.3788 > 3/8 holds, with this witness.
- Correction 2. "Sharp" bracket is not proved; it is a sharper bracket (width (1/4) log 6 = 0.448 against 9.318 for row 1744; D_1 = (1/2) log 12 = 1.242 against D_0 = 18.98). These numbers check.
- Twin (section 3.1): correct as ARGUED. The same two bounds hold for compact U(1) with the Bessel integral, and the leading law beta - (1/4) log beta is the same. Theorem 2 does not read the group. The file says so.

## Item 5. Theorem 3 (free semicircular flux trials). HOLDS AFTER CORRECTION

- g <= pi^2/16: the computation is correct. (A crude float guide gives g = 0.155.)
- Part 1. Translation acts by an orthogonal map on H, so by a trace-preserving automorphism. The diagonal reflection maps the fluctuation word of p to its adjoint, so e^(-i phi) w_+(p) is real. Opposite faces at each link are conjugate, so (C) holds identically. Checked.
- Part 2 (hard edge). The operator bound ||u_p - e^(i phi)|| <= 8 sqrt(g) eps is correct. The step "so its spectrum lies in [phi - 7 eps, phi + 7 eps]" is wrong in general: an operator-norm bound r bounds the chord, so |theta - phi| <= 2 arcsin(r/2), which exceeds r. With only g <= pi^2/16, r <= 2 pi eps, and for beta c near pi^2 the chord bound is about 1 while 7 eps is 2.23, so the arc claim is not proved there. Correction: the support lies in |theta - phi| <= 2 arcsin(4 sqrt(g) eps). For pi eps <= pi^2/14 (about 0.705) this is at most 6.98 eps < 7 eps (guide: 2 pi arcsin(x)/x = 6.973 at x = pi^2/14), and the zero-leakage condition beta c > 49/(pi/2 - phi)^2 still implies support inside (-pi/2, pi/2) (2 arcsin(pi y/7) <= 0.997 y for 0 < y <= pi/2, since arcsin(x)/x is increasing; guide value at y = pi/2: 1.5648 < 1.5708).
- Part 3 (general residual O(1/beta)). The order beta eps^2 term matches t^2/n by row 1744's identity (2); the odd orders vanish; the rest is O(1/beta). Correct, with constants K_free not written out.
- Part 4 (16-step commutator). P and Q are free because H_12 and H_34 are orthogonal. tau(P Q P* Q*) = 1 - (1 - |w(q)|^2)^2 (free product formula, checked). L_1 - L_2 = [[P,Q] P*, Q*] and its leading term i eps^3 [[B_p, B_q], B_q] are correct. B_q is free from {B_p, X}. Exact guide by enumeration of pairings: the free value of tau([[B_p,B_q],B_q] X) is 1; the classical (commuting) value is 0. So the order 1/beta terms on both sides equal 1/(2 beta c), and the residual on this row is O(beta^-2). Correct.
- Correction (quantifier). Row 1744's floor delta >= 1/(27 beta) bounds the largest of several residuals of a commuting trial (the commutator row, the singleton row of q, the six face rows at its first edge and the centre row). It is not a floor on the commutator row alone. The free trials are not commuting, so that floor does not apply to them. What is proved is this: on the commutator row, the free trial has residual O(beta^-2), while the commuting Gaussian trial has exactly 1 - exp(-1/(2 beta c)). The free trial's largest residual is still O(1/beta) by Part 3; whether it is below 1/(27 beta) is not shown. So "beats the commuting floor" must read "beats the commuting Gaussian trial on the commutator row".
- Twin (section 4.1): correct. The symmetric Fock space gives row 1744's trial; the double commutator is then zero, and the Gaussian is unbounded, so there is no hard edge.

## Item 6. Theorem 4 (restricted-ensemble criterion; open input (T4.1)). HOLDS as an implication

- Properties 1 to 4 of the cutoff are correct. The bound sum_a |d_a chi_p|^2 <= N ||eta'||^2 ||psi'||^2 uses an orthonormal basis of parallel-transported generators. Checked.
- On Omega_SF(pi/8) every 12-face has f'(U_p) = I, so the tilt force cancels at each interior link, and d_s S_v = -N^2 C_e. Checked.
- (T4.2) and (T4.3). The integration by parts against chi e^(S_v) is correct, with the boundary term supported on Omega(pi/8) minus Omega(pi/16) and Z_cut >= Z(pi/16). The factors sqrt(N) and 1/sqrt(N) cancel as stated. Checked.
- Conclusion. Along the diagonal sequence, the residuals tend to zero in L^2 for every fixed loop and interior edge; the weak-limit and GNS step of row 1744 (checked in 1748) applies; Im w(p_12(0)) >= sin(pi/8) > 3/8 is deterministic (529 > 512 checked). Two solutions, w_+ and its conjugate, refute (PS'_exact) and (PS') at that beta for eps < 3/8. Correct.
- The equivalence with "Pr(Omega(pi/16) | Omega(pi/8)) >> 1/N" is correct.
- Checker's remark (ARGUED, short proof): on Omega_SF(pi/8) the tilt has zero derivative in every interior direction and the boundary is frozen. So the tilt is constant on each connected component, and mu_cut is the Wilson weight times the cutoff. Theorem 4 is a statement about the Wilson law restricted near the flux background, and (T4.1) is a hard-edge condition in that restricted law.
- Wording. The theorem is an alternative sufficient condition, not a reduction of (11): neither (11) => (T4.1) nor the converse is shown. (T4.1) is open.
- Twin (section 5.1): ARGUED, plausible. At N = 1 there is no 1/N factor and no hard edge.

## Item 7. Theorem 5. 5A HOLDS; 5B HOLDS for the formula, its consequence ARGUED; 5C HOLDS AFTER CORRECTION; 5D HOLDS AFTER CORRECTION

- 5A (nonnegative character coefficients of K). The proof is the standard link reflection positivity argument (Osterwalder-Seiler, CITED): positive character coefficients of every crossing weight, the mirror integral gives the conjugate of Psi, and the Haar average over crossing links is a projection. Checked. Typo: "untitled" for "untilted". K-hat(mu) should be defined with the conjugate character; K is invariant under W -> conj(W), so nothing changes. The limitation remark (K_0 = 2 + 2 cos(sum theta)) is correct.
- 5B (T5.1). Checked: Y_1 to Y_4, the second-order term Y^2 + sum_(a<b) [Y_a, Y_b], Re Tr(K U) = i Tr(K sin theta(U)) for anti-Hermitian K, and the tilt term linear in t because Tr f = -i log det on these faces. For a slowly varying X the commutator sum is about 2 [X_mu, X_nu], which supports the name "+2 ad(F)". The consequence (indefinite Hessian of size c delta ||X||^2 against a kinetic gap O(L^-2); convexity lost once L is about delta^(-1/2)) is ARGUED, not PROVED: no explicit configuration and direction are given. The headline lists it under PROVED; it must read ARGUED.
- 5C (instability of the two-block defect). The second-order computation is correct up to a factor 2: the sum over x of (alpha(x_2) - alpha(x_2 + 1))^2 is 2 L^4 sin^2(pi/L) (guide at L = 4, 8, 16), so the gain is N beta (xi N) L^4 v''(psi) sin^2(pi/L) t^2, half the stated value. Still positive. Scope correction: the proposition uses phi < 10^-3 and an f with f = theta on |theta| <= 3 pi/4. Row 1744 used phi = pi/32 and f = theta only on |theta| <= pi/2. So it is about a modified version of row 1744's defect, not row 1744's own. The claim that ||f''|| <= 20 is possible is true (the least sup for this shape is about 32/pi = 10.2), but the stated reason ("average curvature about 12/pi") is not a proof.
- 5D. Part 1 is correct. Part 2: y(M) <= 1/M needs Phi(log M) >= 1. Phi is only positive. Phi tends to infinity because 1/Phi is integrable and Phi is nondecreasing, so the bound holds for all large M, not for all M >= 2. With that change, liminf M y Phi(log(e/y)) >= 1 for this y. The headline uses log(1/y), the body log(e/y). The lemma shows that integrability in M alone cannot give the transfer bound. That this blocks "blind" penalty proofs is ARGUED.

## Item 8. U(1) twins. HOLDS

- Each theorem has a twin paragraph. I checked each against the twin test of crux card section 3.
- Theorem 1 and Proposition 1B: they read the dimension (two faces per link) and N = infinity; they do not read SU(N) against U(N). Correct as stated. The compact U(1) "failure" of Proposition 1B is trivial (there is no large-N limit at N = 1).
- Theorem 2: holds verbatim for U(1) (ARGUED, correct). Does not read the group.
- Theorem 3: the commuting twin is exactly row 1744's trial; the gain reads freeness, not the group. Exact guide confirms 1 (free) against 0 (classical).
- Theorem 4: twin ARGUED.
- Theorem 5: 5A, 5C, 5D hold for U(1) verbatim; 5B's commutator term vanishes at N = 1. It reads non-commutativity (N >= 2), not SU(N) against U(N).
- Conclusion: no proved item of row 1765 reads the group in the sense of the crux card. The file does not claim otherwise.

## Item 9. Does the RESULT claim more than the body proves? YES, in five places

1. "the 2D lattice version is SOLVED (REFUTED)" and "showing (C) fails to kill winding flux once d >= 2". The body proves the refutation of the 2D transcription of (PS'). PS8w is a 4D rung, and (PS') is stated on Z^4. Exact flux solutions in 4D are not proved. The rung PS8w stays OPEN.
2. "sharp pressure bracket": sharper, not sharp. The exact witness for p'_-(2) > 3/8 is false (144 > (27/10)^5); the inequality is true with e^5 > 144.
3. "hard edge beating row 1744's commuting 1/(27 beta) commutator floor": the floor bounds a maximum over several rows, and does not apply to non-commuting trials. Proved: the commutator-row residual is O(beta^-2). The hard-edge interval needs the arc bound 2 arcsin(4 sqrt(g) eps).
4. "exact Hessian/instability/penalty-convexity obstructions" listed as PROVED: the convexity failure is ARGUED; the instability is for modified (phi, f) and has a factor-2 error; the penalty lemma needs "large M".
5. The 2D section calls row 1722's Theorem U1 an artifact. U1 is a correct one-plaquette theorem, and the (C)-exact flux phenomenon in 4D is already in row 1744.
- GUESSED item: "a 4D planar pressure jump near beta_c about 0.36". From memory (UNVERIFIED), 0.36 is the bulk value of b = 1/(g^2 N); in row 1744's beta = beta_Wilson/N^2 = 2b that is about 0.72. The file should state its convention or drop the number.
- The labels PROVED / ARGUED / GUESSED in the body are otherwise correct.

## Ladder note for the lead

- PS8w (4D) remains OPEN. Row 1765 adds: an exact 2D counterexample to the 2D transcription of (PS'_exact) and (PS') for every beta > 1; a sharper 4D bracket with p'_-(beta) >= 1 - (log 12)/(2 beta) for beta >= 2; free flux trials with O(beta^-2) commutator-row residual; and the sufficient condition (T4.1) in the Wilson law restricted near the flux background.
- Structural point, checked: (C) holds for every translation-invariant state in every d >= 2. So on the weak side (C) cannot exclude constant-flux states. A uniqueness statement must add an input such as row 1720's block-displacement reality of the plaquette, or a Gibbs condition. The 2D result shows this is needed already in 2D.

- Step 4 done (00:50Z). No commit, no push.

RESULT: (1) conventions HOLDS: (P), (C), (PS'), beta match rows 1722/1744; Theorem 1 and Prop 1B are on Z^2, a declared 2D transcription. (2) Theorem 1 HOLDS as a 2D theorem (T1.3, recursion, positivity on |phi| <= arccos(beta^(-1/3)), distinct continuum for every beta > 1, (P)+(C) on Z^2; rotation step completed by the checker; phi = 0 is the Gross-Witten master field; the phi != 0 members are not limits of the unique 2D Wilson Gibbs state but planar limits of tilted or flux-conditioned laws, which (P)+(C) cannot tell apart); HOLDS AFTER CORRECTION on its scope: it refutes the 2D transcription of (PS'_exact) and (PS'), not (PS') as stated on Z^4, and "Theorem U1 was an artifact" overstates. (3) Lemmas 1.1, 1.2 and Prop 1B HOLDS. (4) Theorem 2 HOLDS AFTER CORRECTION: the bound p'_-(beta) >= 1 - (log 12)/(2 beta) is right, but the witness 144 < (27/10)^5 is false (143.489), so use e^5 > 144; seam faces have 4 links not 3 (no effect); "sharp" means sharper. (5) Theorem 3 HOLDS AFTER CORRECTION: commutator-row residual O(beta^-2) is right, but row 1744's 1/(27 beta) bounds a max over rows of commuting trials, so "beats the floor" is a wrong comparison; the hard-edge arc needs 2 arcsin(4 sqrt(g) eps). (6) Theorem 4 HOLDS as an implication; (T4.1) open; it is an alternative sufficient condition, not a reduction of (11); the tilt is constant on Omega_SF(pi/8). (7) Theorem 5: 5A HOLDS; 5B formula HOLDS, convexity loss only ARGUED; 5C HOLDS AFTER CORRECTION (gain is half the stated value; modified phi and f, not row 1744's own defect); 5D HOLDS AFTER CORRECTION (large M only). (8) U(1) twins HOLDS; no proved item reads the group. (9) RESULT OVERREACHES: 2D "SOLVED" is the 2D transcription only, PS8w (4D) stays OPEN; "sharp", "beats the commuting floor", and "PROVED obstructions" are overstated; beta_c about 0.36 is likely in b = 1/(g^2 N) units (about 0.72 in this beta; UNVERIFIED). Checked by Claude Opus 5.5 line by line; exact fraction scripts are guides only; no Lean.
