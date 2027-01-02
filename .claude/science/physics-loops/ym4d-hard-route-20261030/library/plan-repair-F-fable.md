# Repair lane, FINISH row 2508 (order 4 of the row 2498 plan): the open step of plan text F

Status of this file: COMPLETE for this session. It was written as the work went. The last line is the RESULT line. Outcome in one sentence: the open step (45), which is F, is NOT proved and NOT refuted here; sections 2 and 3 give proved exact statements that locate it, section 4 says where the proof stops.

Author: Claude (Fable 5.2), one session, launched as a subagent by the lead session. No repository was edited. Nothing was committed, pushed or posted.

Labels used: PROVED (complete written proof in this file), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line).

## 0. Reading log



Paths. LANE = `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030`.

| Source | What was read | Used for |
|---|---|---|
| `~/ym4d-lead/repair-2508/BRIEF.txt` (80 lines) | all | the task, ORIGINAL (plan text F), FINDING (row 2505 check, section 8) |
| `LANE/library/plan-F-astra63.md` (640 lines), called INPUT | all | the return of row 2504; its equation numbers (1) to (48) are used below as "INPUT (n)" |
| `LANE/library/plan-F-astra63-check.md` (301 lines), called CHECK | all | the one check (row 2505); claim table T0 to T29; pins of INPUT and BUILD |
| `LANE/library/next-plan-astra63-check.md` (595 lines), called PLANCHECK | all | the statements U1 to U5, N1 to N6, X1 to X4; Part 3 (A1) to (A10) |
| `LANE/ym4d-fresh-attack-astra63/build.md` (56197 lines), called BUILD | lines 8400-8432 (section 67), 8892-9052 (sections 77 to 80), 45676-45684 ((2983)); keyword search hits at 2480, 3861, 8681 (chessboard) | matched family, (537) to (543), (2983), the lane's use of the chessboard estimate |

Not read: the Lean files of row 2504, FINISH.md, the outside thread, the OpenAI releases on the Mac mini. Nothing below depends on them except through CHECK and PLANCHECK, and each such use is marked CITED.

## 1. The handover (gate G1')

CITED (BRIEF.txt, FINDING; CHECK section 8). The checked finding names two failed methods and one open step.

- Failed method (i): the direct fixed-noise sum, (A1) times the volume (CHECK T3).
- Failed method (ii): the inference from local estimates, the moving cutoff, a simple top eigenvalue and a bounded heat count to F (CHECK T28). INPUT section 10 gives a row model that has all these properties and violates the conclusion.
- Open step: INPUT (45), which is equivalent to F. INPUT (46) is open and stronger.

So this is the "failed proof style" case of the brief. The target is the original unpaid estimate, outside the class "local estimates plus the listed global scalars".

Objects (CITED, INPUT (1), (2); PLANCHECK Part 3.7). Rows live in the compact space of spatial-link configurations of one time slice, with probability Haar measure. T is the positive symmetric transfer operator on gauge-invariant L2. X is the row at time 0, Y the row at time B/2 on the n^3 by B torus, Z is Y after independent S^3 heat of time tau on every spatial link, q = e^{-3 tau}. A(tau) is the four-point square-root integral of F. D_B = 2 log M(B) - log M(2B) = -log A(0), M(s) = Tr (T/||T||)^s.

The hypotheses that fix the scope: the unmodified Wilson measure; the matched family; first refinement at fixed L and t, then L to infinity; one noise time for all meshes, volumes and physical times; all physical states.

## 2. Exact structure of the observed pair (PROVED here unless marked)

### 2.1 Objects

CITED (INPUT (1), (4), lines 39-101; CHECK T4 HOLDS; PLANCHECK Part 3.7). T has eigenvalues lambda_1 > lambda_2 >= ... >= 0 and real eigenfunctions phi_i, orthonormal in L2 of Haar measure on rows. Put

    c_i = (lambda_i/lambda_1)^{B/2} / sqrt(M(B)),   sum_i c_i^2 = 1,
    w   = sum_i c_i^2 phi_i^2     (density of the row law mu with respect to Haar),
    psi_i = phi_i / sqrt(w)       (orthonormal in L2(mu)),
    f(x,y) = dP_XY/d(mu x mu) = ( sum_i c_i psi_i(x) psi_i(y) )^2 .

k(y,z) is the heat likelihood of the reading z given the row y. I use the gauge-averaged kernel of INPUT (1). For a gauge-invariant function a(y) the plain product kernel prod_e h_tau(y_e^{-1} z_e) gives the same function E[a(Y) | Z = z], because mu is gauge invariant. Write

    (H_tau u)(z) = int u(y) k(y,z) dy,          p = H_tau w   (density of Z),
    nu_z(dy) = k(y,z) mu(dy) / p(z)             (posterior of Y given z),
    m_x(z) = nu_z f(x, .)                       (density of P_XZ with respect to mu x p),
    N_ij(z) = nu_z(psi_i psi_j) = H_tau(phi_i phi_j)(z) / p(z),      E_z N_ij = delta_ij ,
    s = grad_z log k(y,z),                      b_1(tau_0) = int_{tau_0}^infty E_z || Cov_{nu_z}(s,s) ||_op dtau .

b_1 is INPUT's b_P with P = 1 (INPUT line 62, since C_tau = q^{-8} Cov_{nu_z}(s,s)).

### 2.2 Lemma A (the affinity is a mean squared overlap of posteriors)

PROVED. Let u_z(x) = sqrt(m_x(z)). It is a unit vector of L2(mu) for every z. Then

    A(tau) = E_{z,z'} < u_z , u_z' >^2 = E_{z,z'} BC( P_{X|z} , P_{X|z'} )^2 ,        (R1)

with z, z' independent with law p and BC the Bhattacharyya coefficient. Also, for every orthogonal projection P of finite rank G on L2(mu),

    A(tau) >= ( E_z || P u_z ||^2 )^2 / G ,                                           (R2)
    A(tau) >= ( 1 - TV(P_XZ , P_X x P_Z) )^4 .                                        (R3)

Proof. The joint density of (X,Z) with respect to Haar x Haar is w(x) p(z) m_x(z). Insert this in the definition of A. The four square roots give w(x) w(x') p(z) p(z') u_z(x) u_z'(x') u_z(x') u_z'(x). Integrate x and x' first. This is (R1). Let h = E_z |u_z><u_z|. It is a positive operator of trace 1 and (R1) says A = Tr h^2. Then Tr h^2 >= Tr (PhP)^2 >= (Tr PhP)^2 / G by Cauchy-Schwarz on the G eigenvalues of PhP. This is (R2). For (R3) take P = |1><1|, G = 1: E_z <1,u_z>^2 >= (E_z <1,u_z>)^2 = (E sqrt(m))^2, the expectation under mu x p. Finally sqrt(m) >= min(1,m) and E min(1,m) = 1 - E(1-m)_+ = 1 - TV. QED

(R3) is of the same kind as (A2) of PLANCHECK U3 (A >= e^{-2I}); with Pinsker's inequality TV <= sqrt(I/2) the two are comparable. (R2) is the form that tolerates a number G = e^{o(L^3)} of components in spatial density.

### 2.3 Theorem 1 (a fixed-aspect criterion on finitely many low states)

PROVED. Let Delta_ij(tau) = E_z | N_ij(z) - delta_ij | = int | H_tau(phi_i phi_j) - delta_ij H_tau(w) | dz. For every integer K >= 1,

    TV(P_XZ , P_X x P_Z) <= (1/2) sum_{i,j<=K} c_i c_j Delta_ij(tau) + M(B/2)/sqrt(K) + M(B/2)^2/(2K) ,      (R4)

and sum_{i,j<=K} c_i c_j <= K.

Proof. Let g = sqrt(f) = sum_i c_i psi_i x psi_i and g_K its partial sum over i <= K, f_K = g_K^2. The functions psi_i x psi_i are orthonormal in L2(mu x mu). So ||g - g_K||^2 = t_K := sum_{i>K} c_i^2 and ||g + g_K|| <= 2. Hence

    int int |f - f_K| dmu dmu <= ||g - g_K|| ||g + g_K|| <= 2 sqrt(t_K).

Since sum_i c_i^2 psi_i(x)^2 = 1 (this is the definition of w),

    m_x(z) - 1 = nu_z( f(x,.) - f_K(x,.) )
               + sum_{i,j<=K} c_i c_j psi_i(x) psi_j(x) ( N_ij(z) - delta_ij )
               - sum_{i>K} c_i^2 psi_i(x)^2 .

Integrate the absolute value against mu(dx) p(z) dz. The first term gives at most int int |f - f_K| dmu dmu, because int nu_z(dy) p(z) dz = mu(dy). The second gives at most sum c_i c_j Delta_ij, because int |psi_i psi_j| dmu <= 1. The third gives t_K. So 2 TV <= 2 sqrt(t_K) + t_K + sum_{i,j<=K} c_i c_j Delta_ij. For the tail, i (lambda_i/lambda_1)^{B/2} <= M(B/2), so sum_{i>K} (lambda_i/lambda_1)^B <= M(B/2)^2 / K, and c_i^2 <= (lambda_i/lambda_1)^B. So t_K <= M(B/2)^2/K. Last, (sum_{i<=K} c_i)^2 <= K sum c_i^2 <= K. QED

Use. CITED (BUILD (542), line 9032, through INPUT and CHECK; not replayed by me): log M(B/2) <= C Q L^3 on the matched family when t > 2Q and L > Q, uniformly in N. So at fixed L and t the tail terms of (R4) go to zero as K grows, uniformly in N. With (R3):

    if, for each fixed K,  max_{i,j<=K} c_i c_j Delta_ij(tau_0) -> 0 as N -> infinity  (E_low)
    then  -log A(tau_0) -> 0  at that L and t, hence F at fixed aspect.

In words: (E_low) says that the noisy reading of one row cannot tell apart any two states in the span of the low eigenvectors. For i = j, Delta_ii is twice the total variation distance between the law of the noisy row in the eigenstate phi_i and in the thermal state. For i != j, by polarization, Delta_ij is the total variation distance between the noisy row laws of the states (phi_i + phi_j)/sqrt2 and (phi_i - phi_j)/sqrt2. No converse is claimed.

### 2.4 Theorem 2 (the integrated score response to one function is half its explained variance)

PROVED. Let a be a bounded gauge-invariant function of the row. For tau_0 > 0,

    Var( E[a(Y) | Z_{tau_0}] ) = 2 int_{tau_0}^infty E_z | Cov_{nu_z}(s_tau , a) |^2 dtau .                   (R5)

Proof. Let n_tau = H_tau(a w) and p_tau = H_tau(w). Both solve the heat equation d/dtau u = Laplace_z u, and abar_tau = n_tau/p_tau is E[a(Y) | Z_tau = z]. All functions are smooth and p_tau > 0 on the compact space. Then

    d/dtau int n^2/p = int ( 2 n Laplace n / p - n^2 Laplace p / p^2 )
                     = int ( -2 grad n . grad abar + 2 abar grad abar . grad p )
                     = -2 int p |grad abar|^2 .

As tau -> infinity, n -> E a and p -> 1 uniformly. Integrate from tau_0 to infinity. Finally grad_z abar = E_{nu_z}[a s] - abar E_{nu_z}[s] = Cov_{nu_z}(a,s). QED

Corollary 2 (an independent derivation of the implication used for (46), with explicit constants). PROVED. Since Delta_ij^2 <= Var(E[psi_i psi_j(Y) | Z]) and |Cov_{nu_z}(s,a)|^2 <= ||Cov_{nu_z}(s,s)||_op Var_{nu_z}(a) and c_i^2 c_j^2 psi_i^2 psi_j^2 <= 1 pointwise,

    c_i c_j Delta_ij(tau_0) <= sqrt( 2 b_1(tau_0) ) ,                                                          (R6)
    TV(P_XZ , P_X x P_Z) <= K^2 sqrt( b_1(tau_0)/2 ) + M(B/2)/sqrt(K) + M(B/2)^2/(2K)   for every K >= 1.       (R7)

So b_1(tau_0) -> 0 at fixed L and t gives A(tau_0) -> 1. This is the conclusion that INPUT draws from (3) with P = 1 (CHECK T24). The route here is different: it uses no Holder step, no bound on a 4/3 moment of f and no derivative of A. The chain of fixed-aspect sufficient conditions is therefore

    INPUT (46)  =>  b_1 -> 0  =>  (E_low)  =>  A(tau_0) -> 1 ,

the first arrow by INPUT (34) (CITED, CHECK T18 and T24), the other two PROVED here.

## 3. Two non-local inequalities outside the failed class

Both use the transfer or reflection structure of the whole torus. Neither is a local estimate. Both are exact at every coupling and every size.

### 3.1 Theorem 3 (what the far row knows about a function of the near row)

PROVED. Fix z and tau (or take k = 1). Let R(y,x) = k(y,z)^{1/2} T^{B/2}(y,x). Given Z = z, the pair (Y,X) has density R(y,x)^2 / ||R||_HS^2 with respect to Haar x Haar. Let rho_z = R R^* / Tr(R R^*), with eigenvalues r_i > 0 and orthonormal real eigenfunctions chi_i; its diagonal is the density of nu_z. Let g be a bounded real function of the row, gt = g - nu_z(g), G_ij = < chi_i , gt chi_j >. Then

    Var( E[g(Y) | X, z] | z ) <= sum_{i,j} ( 2 r_i r_j / (r_i + r_j) ) G_ij^2                                  (R8)
                              <= min{ Var_{nu_z}(g) ,  sum_{i,j} sqrt(r_i r_j) G_ij^2 } .

Proof. Write the singular value decomposition R = sum_i sqrt(rt_i) chi_i x xi_i, rt_i = r_i Tr(R R^*). Let sigma = R^* R = sum rt_i xi_i x xi_i and A = R^* gt R = sum_{ij} sqrt(rt_i rt_j) G_ij xi_i x xi_j. Their diagonals are sigma(x,x) = int R(y,x)^2 dy > 0 and A(x,x) = int R(y,x)^2 gt(y) dy, and E[gt(Y) | X = x, z] = A(x,x)/sigma(x,x). So the left side of (R8) is (1/Tr sigma) int A(x,x)^2 / sigma(x,x) dx. Define Lambda = sum_{ij} ( 2 sqrt(rt_i rt_j) / (rt_i + rt_j) ) G_ij xi_i x xi_j. The multiplier 1/cosh((log rt_i - log rt_j)/2) is a positive definite kernel with unit diagonal, so by the Schur product theorem Lambda is bounded with ||Lambda|| <= ||gt||_infty. By construction A = (sigma Lambda + Lambda sigma)/2. The diagonal of a product of two Hilbert-Schmidt kernels C D is int C(x,u) D(u,x) du for almost every x, and it depends only on the operator C D (pair it with bounded multiplication operators). Apply this to sigma^{1/2} . sigma^{1/2} Lambda and use Cauchy-Schwarz in u:

    A(x,x)^2 <= sigma(x,x) (Lambda sigma Lambda)(x,x)      for almost every x.

Integrate: int A^2/sigma <= Tr(Lambda sigma Lambda) = sum_{ij} ((rt_i + rt_j)/2) Lambda_ij^2 = sum_{ij} ( 2 rt_i rt_j/(rt_i + rt_j) ) G_ij^2. Divide by Tr sigma. The second line of (R8) is harmonic mean <= arithmetic mean and <= geometric mean. QED

Public work. This is the statement that the classical Fisher information of one measurement is at most the symmetric-logarithmic-derivative quantum Fisher information (Braunstein and Caves 1994), written for the family of states R^* e^{theta g} R and the field-basis measurement of X. No novelty is claimed.

Corollary 3 (no noise: half-period correlation, and any shorter lag). PROVED. For k = 1, rho = T^B/Tr T^B and sum_{ij} sqrt(r_i r_j) G_ij^2 = Tr(T^{B/2} gt T^{B/2} gt)/Tr T^B. So for every bounded g, with Y_s the row at time s of the torus,

    Cov(g(Y_0), g(Y_{B/2}))^2 / Var(g)  <=  Var( E[g(Y_{B/2}) | Y_0] )  <=  Cov( g(Y_0) , g(Y_{B/2}) )  <=  Cov( g(Y_0) , g(Y_s) ) ,   0 <= s <= B/2.     (R9)

The left inequality is the choice of g(Y_0) as predictor. The last one: Cov(g(Y_0), g(Y_s)) = sum_{ij} lambda_i^{B-s} lambda_j^{s} G_ij^2 / Tr T^B, and lambda_i^{B-s} lambda_j^s + lambda_j^{B-s} lambda_i^s = 2 (lambda_i lambda_j)^{B/2} cosh( (B/2 - s) log(lambda_i/lambda_j) ) is smallest at s = B/2.

Corollary 4 (Shannon form of the cost). PROVED from Theorem 3 and the de Bruijn identity (public: Stam 1959; the same computation as in Theorem 2, applied to p(z|x) and p(z)):

    -log A(tau_0) <= 2 I(X;Z_{tau_0})                     (CITED: (A2), PLANCHECK U3)
    I(X;Z_{tau_0}) = int_{tau_0}^infty E_z sum_{e,alpha} Var( E[s_{e,alpha}(Y,z) | X, z] | z ) dtau                      (R10)
                  <= int_{tau_0}^infty E_z sum_{e,alpha} sum_{ij} ( 2 r_i r_j/(r_i + r_j) ) < chi_i , st_{e,alpha} chi_j >^2 dtau .

Here e runs over the links of the row, alpha over the three frame directions, and st is the centred score. If the harmonic mean is replaced by the arithmetic mean, the right side becomes int E_z sum_e Var_{nu_z}(s_e) dtau. By the same identity this is the information between the near row (its gauge class) and its own reading, which is extensive in lattice units. The failed method (i) (CHECK T3) is a per-link bound of this kind. So (R10) is never worse than the per-link sum, and it shows what that sum throws away: the half-period separation between the two rows. With (R9), to first order in q^4 the cost is at most a constant times q^8 sum_p Cov(W_p(Y_0), W_p(Y_s)), the sum over the spatial plaquettes of one row of the temporal autocorrelation of the plaquette at any lag s <= B/2 (ARGUED: the first-order statement uses the expansion k = 1 + c q^4 sum_p tr(y_p) tr(z_p) + ..., PLANCHECK Part 3.5, and is not uniform in the volume).

### 3.2 Theorem 4 (all collective fluctuations of the unobserved measure are bounded by one susceptibility)

PROVED from the chessboard estimate, which is CITED (public: Glimm, Jaffe and Spencer 1975; Frohlich and Lieb 1978; Frohlich, Israel, Lieb and Simon 1978; in the lane, BUILD:2480 and BUILD:3861 for unit site reflections on even tori; not replayed by me).

Setting. The homogeneous Wilson measure on a four-dimensional torus Lambda with all four sides even. Cells are the closed unit cubes c. For two cells c, c' let theta_{c->c'} be the composition of reflections through cube faces that carries c to c'. The measure is reflection positive for every reflection through a plane of sites: given the links in the two fixed planes, the two halves are independent and are mirror images (real traces do not change under reversal of a plaquette). For a bounded real function O measurable on the links of c define

    chi(O) = (1/|Lambda|) Var( sum_{c'} theta_{c->c'} O ) .

Claim. For every family (O_c) of such functions,

    Var( sum_c O_c ) <= sum_c chi(O_c) .                                                                        (R11)

Proof. Apply the chessboard estimate to F_c = exp(eps O_c) > 0, eps real:

    log E exp( eps sum_c O_c ) <= sum_c (1/|Lambda|) log E exp( eps sum_{c'} theta_{c->c'} O_c ) .

Both sides vanish at eps = 0. Their first derivatives at 0 are equal, to sum_c E O_c, because the measure is invariant under the reflections. So the difference, right minus left, is a smooth non-negative function with a zero and a zero derivative at 0. Its second derivative at 0 is non-negative. That is (R11). QED

Corollary 5 (plaquettes of one time slice). PROVED. Let W_p = tr U_p. Let v be any real weight on the spatial plaquettes p of one orientation, say 12, in one time slice. Assign to p the cube with the same base corner and take O_c = v_p W_p. Reflections in directions 1 and 2 carry p to the neighbouring 12-plaquettes. Reflections in directions 3 and 4 carry it to the 12-plaquettes at distance two, each reached from two cells. So sum_{c'} theta_{c->c'} W_p = 4 sum_{p' in O} W_p', where O is the set of 12-plaquettes whose third and fourth coordinates have the parity of those of p, and

    Var( sum_p v_p W_p ) <= |v|^2 chi_O ,      chi_O = (16/|Lambda|) Var( sum_{p' in O} W_p' ) .                 (R12)

So the covariance matrix of the plaquettes of one slice, under the unobserved Wilson measure, has operator norm at most chi_O for each orientation. The same holds for any cube-local observable. chi_O is a second derivative of the pressure in a sublattice coupling: with phi(l) = (1/|Lambda|) log E exp( 4 l sum_{p' in O} W_p' ), chi_O = phi''(0). phi is convex and |phi'| <= 2, so the average of phi'' over any window of length a of the sublattice coupling is at most 4/a (PROVED, one line). A bound at the matched coupling itself does not follow from convexity.

What Theorem 4 does. FINDING names the uncontrolled object: the accumulated far-block covariance of local functions, which no local estimate bounds (INPUT:545). For the unobserved measure, (R12) bounds that whole accumulation, for every pattern v at once, by one thermodynamic number. Expected size (ARGUED, perturbative): chi_O = O(beta^{-2}), since the truncated plaquette-plaquette function decays like the eighth power of the distance. A two-phase coexistence with a jump d in the plaquette mean gives chi_O of order |Lambda| d^2 instead.

## 4. Where the proof stops

### 4.1 The step that is not proved

Not proved: (E_low) of section 2.3 on the matched Wilson family, for any fixed tau_0. Also not proved: the stronger fixed-aspect conditions b_1(tau_0) -> 0 and INPUT (46). I found no proof and no counterexample. So INPUT (45), which is F, stays OPEN. This lane does not pay the estimate.

The exact place. Theorem 4 bounds the operator norm of the covariance of local observables under the unobserved measure mu. The cost needs the same bound under the posterior nu_z, inside the expectation over z ((R6), (R7)), or else the annealed statement (E_low). Three attempts to cross from mu to nu_z failed. I record them so that they are not repeated.

1. Chessboard for the posterior (FAILED, ARGUED). nu_z is the Wilson measure times prod_e h_tau(y_e^{-1} z_e). The chessboard estimate applies to E_mu[ prod_e F_e ] with F_e = h_tau(y_e^{-1} z_e) exp(eps v_e . s_e). It bounds the numerator of E_{nu_z} exp(eps v . s). It does not bound the denominator p(z) from below. The two sides no longer touch at eps = 0: their gap is the chessboard defect of p(z), which is extensive. The second-derivative step of Theorem 4 needs the touching.

2. Replicas (FAILED, ARGUED). E_z Tr Cov_{nu_z}(s,s)^k is an expectation over 2k copies of the row that share one reading z, with the weight p(z)^{-(2k-1)}. With that weight the system is not a Gibbs measure with local reflection-positive factors. Without the weight it is, but then z has a different law, and the two laws of z differ by an extensive factor.

3. Change of measure (FAILED; the inequality is the public Donsker-Varadhan bound, true but useless in size). v^T E[O O^T | z] v <= (1/t) [ log E_mu exp( t (v.O)^2 ) + KL(nu_z || mu) ], and KL(nu_z || mu) is extensive.

An abstract example shows that the crossing needs a property of the pair (measure, channel), not only of the measure (PROVED, elementary). Let O be t u_m in R^V, with t standard normal and m uniform on M orthonormal directions u_1..u_M. Then ||E O O^T||_op = 1/M. A reading that identifies m leaves the posterior covariance u_m u_m^T, of norm 1. So a small collective variance before the reading does not by itself give a small one after it.

### 4.2 Fixed aspect against spatial density

ARGUED. (E_low), b_1 -> 0 and (46) are statements at fixed L and t. Suppose the row law were a mixture of two components whose plaquette means differ by d, with n^3 d^2 q^8 not small. Then the full noisy row identifies the component. The two lowest states are the sum and the difference of the two component states, phi_1 phi_2 is half the difference of the two component densities, and Delta_12 is the total variation distance between the two noisy component laws. It does not tend to zero, and c_1 c_2 is about 1/2. So (E_low) fails, TV does not tend to zero, and by (R7) b_1 does not tend to zero. Also chi_O is of order |Lambda| d^2. F is not affected: one global label costs at most 2 log 2 in total, which is zero in spatial density (CITED: N4 of PLANCHECK; INPUT:575; CHECK T27). (R2) with G = 2 gives the same kind of bound: if the two components have disjoint supports and there is no cost inside them, u_z lies in a fixed plane and A >= 1/2. The checked statements bound such a d only through (A1) and INPUT (31), (47), that is d^2 <= C beta^{-2-1/512} roughly. On the matched family n^3 grows like exp(3 beta/g) (CITED: (2983), BUILD:45678-45682, read by me), so n^3 d^2 is not controlled. I found no checked statement that excludes this. So a proof of F from the checked statements cannot go through any fixed-aspect statement without a new input of this kind, and the form to aim at in density is (R2): subspaces V of L2(mu) of dimension e^{o(L^3)} with E_z ||P_V u_z||^2 >= e^{-o(L^3)}.

### 4.3 Expected sizes (ARGUED, not proved)

Leading order in q^4: the posterior is the Wilson measure with a random change of the spatial plaquette coupling on one slice, of relative size q^4/beta. For SU(2) a local gauge-invariant reading couples to an operator of dimension four on a three-dimensional slice. A state of physical energy e on a box of side L d_N changes the plaquette mean by about e/(g L^3 d_N^4) (Feynman-Hellmann on the matched family). The squared signal summed over the n^3 plaquettes of the row is about e^2/(g^2 L^3 d_N^5), which tends to zero. With (R9) the same count reads: the plaquette autocorrelation at lag t d_N/2 is about beta^{-2} (t d_N)^{-8}, far below the d_N^{-3} that the sum over the row can afford. This agrees with the controls in CHECK section 5. It supports (E_low) at fixed aspect in the absence of coexistence. It proves nothing.

## 5. Answer to the brief

Corrected claim, with proof. For the unmodified Wilson measure on the matched family, at every fixed L, t > 4Q and every tau > 0:

- (R1)-(R3): A(tau) is the mean squared Bhattacharyya overlap of the posteriors of X given two independent readings; A >= (1 - TV)^4; and A >= (E_z ||P u_z||^2)^2 / rank P. PROVED.
- (R4): TV is bounded by the K-state indistinguishability sum plus a tail controlled by M(B/2). PROVED, with (542) CITED for the uniformity in N.
- (R5)-(R7): the explained-variance identity, and b_1 -> 0 => (E_low) => A -> 1. PROVED.
- (R8)-(R10): the far row's knowledge of any function of the near row is bounded by the symmetric-logarithmic-derivative form, hence by the half-period correlation and by the correlation at any shorter lag. PROVED.
- (R11)-(R12): under the unobserved measure, every collective fluctuation of cube-local observables is bounded by one sublattice susceptibility. PROVED from the chessboard estimate (CITED).

What survives. Everything that CHECK marks HOLDS in INPUT. In particular the transfer lemma (3), the local estimates (31), (34), (47) and the equivalence of (45) with F. Corollary 2 rederives the implication of CHECK T24 by a different route; this is a second derivation, by the same model family as the row 2505 checker, and it is not an independent check of INPUT (3) itself.

What remains open. F, with no reduction in strength claimed. The open step is now located: the transfer of a collective bound from the unobserved measure to the posterior (section 4.1), and the size of chi_O at the matched couplings. Neither is a local estimate. Neither follows from the statements confirmed in PLANCHECK.

Which conclusion changes. No checked conclusion is overturned. Two statements in the record are sharpened. (a) FINDING says the local estimates do not control the far-block accumulation. For the unobserved measure reflection positivity does control it, by one number (R12); the uncontrolled part is the posterior. (b) FINDING states the obstruction as a density bound on R_{N,L,t}(a). At fixed aspect a weaker and annealed target is enough: (E_low), on finitely many low states for each K, with no Hessian and no projection. In density the target is (R2).

Not done. No bound on chi_O at a matched coupling. No treatment of the posterior. No use of the multiscale statements of BUILD sections 77 to 80, because ORIGINAL allows only statements confirmed in PLANCHECK. No reading of the Lean files of row 2504 or of the outside thread.

## 6. Checks that were run

- Lean: none. No proof step in this file uses an exact finite computation, so no Lean job was started and the Mac mini was not contacted.
- Floating-point guides (guides only, not proof steps; python3, one BLAS thread, nice 10, laptop). Files and logs are in `~/ym4d-lead/repair-2508/work/`.
  - `guide1_halfperiod.py`, log `guide1.log`: 4000 random finite models of Theorem 3, with and without a filter k. Largest violation of each inequality, divided by Var(g): 1.3e-30, 2.1e-16, 3.3e-14. No violation beyond rounding. A first run of this script printed values near 1e268; that was a division by a floor of 1e-300 in rank-one models where both sides are zero. I changed the normalisation to Var(g) and re-ran.
  - `guide2_chessboard.py`, log `guide2.log`: 3000 random models of (R11) on a ring of 8 spins with reflections through sites, random symmetric bond weights, random cell observables and weights. Largest ratio of the left side to the right side: 0.943. No violation.
  - `guide3_criterion.py`, log `guide3.log`: 3000 random finite models of (R1), (R3) and the inequality in the proof of (R4). |A - E BC^2| <= 6.7e-16; no violation of (R3) or (R4).
- Not checked by anyone else. Every PROVED label above is my own written proof, pending a separate check. The cited inputs (542), (2983), (A2), INPUT (34) and the chessboard estimate were not replayed here.

RESULT: NOT CLOSED. F (INPUT (45)) is neither proved nor refuted on the matched SU(2) Wilson family; no reduction in strength is claimed. PROVED here (my own written proofs, not yet checked by anyone else; cited inputs (542), (2983), (A2), INPUT (34) and the chessboard estimate not replayed): (R1)-(R3) A(tau) is the mean squared Bhattacharyya overlap of the posteriors of X given two independent readings, A >= (1 - TV(P_XZ, P_X x P_Z))^4 and A >= (E_z ||P u_z||^2)^2 / rank P; (R4) TV <= (1/2) sum_{i,j<=K} c_i c_j Delta_ij + M(B/2)/sqrt(K) + M(B/2)^2/(2K) with Delta_ij = int |H_tau(phi_i phi_j) - delta_ij H_tau(w)| dz; (R5)-(R7) Var(E[a(Y)|Z_tau0]) = 2 int_{tau0}^infty E_z |Cov_{nu_z}(s,a)|^2 dtau, hence INPUT (46) => b_1 -> 0 => (E_low) => A -> 1 at fixed aspect; (R8)-(R10) the far row's knowledge of any function of the near row is at most its half-period correlation and at most its correlation at any shorter lag (Braunstein-Caves form); (R11)-(R12) from the chessboard estimate, every collective fluctuation of cube-local observables under the unobserved Wilson measure is bounded by one sublattice susceptibility chi_O. FAILED: carrying that collective bound from the unobserved measure to the fixed-noise posterior (chessboard, replica and change-of-measure attempts, section 4.1); no bound on chi_O at a matched coupling; fixed-aspect targets cannot be reached from the checked statements unless a two-component coexistence with plaquette jump d and n^3 d^2 not small is excluded (ARGUED). FIRST UNPROVED STEP: (E_low), that for one fixed tau_0 and every fixed K, max_{i,j<=K} c_i c_j int |H_tau0(phi_i phi_j) - delta_ij H_tau0(w)| dz -> 0 as N -> infinity at fixed L, t (in spatial density: subspaces V with dim V = e^{o(L^3)} and E_z ||P_V u_z||^2 >= e^{-o(L^3)}); it would follow from int_{tau0}^infty E_z ||Cov_{nu_z}(s,s)||_op dtau -> 0, which is not proved. No Lean job was needed or run; three floating-point guides (work/guide1-3) show no violation of the proved inequalities. Nothing was committed, pushed or posted.
