# Check of the one-form bound (57) of 2719.md

Session of 29 December 2026, Claude Opus 5.6. One careful pass over 2719.md (sections 2, 5.1, (24), 14, and the consequences) and over now-2726.md (sections 1 to 4 and 8).
Scripts are in ./work/check. "2719" is ./drafts/push/2719.md, "2726" is ./drafts/now-2726.md.

## 0. Verdict

* **(57) is true. PROVED.** I read every step of its proof in 2719 and found no failing line and no step of the SU(2) proof that needs a correction.
* **2726, sections 1 to 4, hold (PROVED)** and give (57) in a shorter way, with more: any parity of the long period, the other periods only >= 4, centre twists, dimensions 2 to 4,
  every fixed form degree, and a penalty beta*n_T instead of u_T = 0. Both proofs share one core, the mixed second difference of 2719 section 2. They differ in how alternating signs are excluded.
  Section 3 below is a one-page proof of (57) that uses the shortest part of each.
* **The consequences (51), (54), (55), (56) as an implication, and (62) hold** relative to the inputs they name (section 5).
* **2719 section 8.2, (38), is wrong as stated**, as 2726 says: two factors are interchanged. Sharper: the first half of (38) is false exactly when 4 divides n, and true for all other n >= 3 (section 6).
  This does not touch SU(2). 2726 section 8 proves the constant bound for SU(3).
* **What it is worth.** (57) is an estimate at the scale of the lattice. It holds with the same constant at a fixed box size when beta -> infinity, where the gap of the transfer matrix tends to 0 (PROVED, section 7).
  So (57), or anything deduced from it uniformly in beta and in the box, cannot give a gap without an input that knows the physical scale.

## 1. Log

- Read 2719 in full and 2726 sections 1 to 4, 7, 8.
- Quaternion algebra behind (4), (5), (13), (21), (24), (59) checked by finite differences of the action itself, 400 random faces including P = 1, P = -1 and x = -y (algebra.py). Agrees.
- Both patterns of 14.1 recounted by enumerating all faces of Z^4 that touch a varied link, in exact arithmetic (patterns.py): -4 and -754/361. Agrees with 2719. The second variation was also computed
  for actual link configurations with random, flat and random-sign surroundings (pattern_random.py): always below the bound.
- Sine bound in (40) and (54): the true minimum of the ratio found on a grid is about 0.27, so 1/81 is safe (sine.py).
- Identity (10), the shared core of both proofs, checked pointwise on a strip of two faces with random polynomial forms and all 12 difference pairs (identity10.py): error 4e-12.
- Large-beta expansion of the restricted form near the flat field (oneloop.py, oneloop_check.py, oneloop_d.py, tfraction.py) and one face at all couplings (oneface.py), section 4.
- Null vectors of the SU(n) tangent test (sun.py, su3_scan.py, sun_null.py), section 6.
- Two literature searches. Uniform lower bounds of this kind are known at strong coupling from convexity (Shen, Zhu, Zhu, arXiv 2204.12737). I found nothing at weak coupling for forms on lattice gauge fields.

## 2. The proof in 2719, step by step

Notation of 2719. J = links not along t, T = links along t. A mixed face is P = A B C^-1 D^-1 with A, C in J, h = B and g = D in T. x = u_A, y = P D u_C D^-1 P^-1, s = beta^(-1/2).
T_p denotes the 3 x 3 tangent output q -> Im((xq - qy)P), q imaginary; |T_p| is its Hilbert-Schmidt norm. (T without index is a translation or the set of t-links, as in 2719.)

| Step | Verdict | What I checked |
|---|---|---|
| (2), energies | holds | With u_T = 0 the components of du with one leg in T are D_g u_e. Weitzenboeck for e^-S: Q(v) = |grad v|^2 + 2|v|^2 + Hess S(v,v). The face bound beta(sum of 4 lengths)^2 and 6 faces per link give |Hess S| <= 24 beta. |
| (3), drift | holds | Divergence of e^-S |f|^2 D_g S, Young, |Laplacian_g S| <= C beta. No probability of any event is used. |
| (4), (5) | holds | Only the face p contains both g and h (this needs period >= 3). Sum over the four inputs is 4(|x|^2+|y|^2) because sum q y qbar = 0; the real row costs at most (|x|+|y|)^2 <= 2(|x|^2+|y|^2). |
| (6), (7) | holds | The derivative count uses all links but each component of u only boundedly often. On R_p a shift of length s changes S by at most C_K, so the change of variables costs C_K. For two shifts the second one runs in a slightly larger region; only C_K changes. |
| (8) | holds | The g-difference is the integral of T_theta D_{g,b}/2. After taking adjoints the sum over all faces is one weighted divergence delta w with |w| <= C_K s and |grad w| <= C_K s sqrt(beta). Then the last line of (2). No volume factor. |
| (9), (10) | holds | T(delta u) = delta(Tu) + <TF - F, Tu>, since T moves links of T only and u_T = 0. The coefficients of a double difference sum to 0. |
| (1) | holds | Left side >= c beta^(-1/2) (scalar times tangent insertion). The three terms on the right are each <= C_K sqrt(Q). |
| (21), (22) | holds | The unit q orthogonal to x+y with zero real output exists (two linear conditions in dimension 3), and its output has length >= |x+y|. In (22) the bound (1) absorbs C_0^2 |u|^2. For (57) only the cutoff chi = 1 is used and (22) is not needed. |
| (24) | holds | Mixed Hessian entry = beta Re(xyP) on (u_A, u_C). Changing signs on alternate layers changes only these entries; Q(v') >= 0. Needs even period. |
| 14.1, adjacent pair | holds | -25 - 25 + 40 + 6 = -4, squared length 10. |
| 14.1, alternating string, (58) | holds | Per minus: -16 + 16 + 2, then -16/38 for each of the 4 displaced copies and -1/6 for each of the 2 outer links; two end faces. Total <= 2 - 228/57 = -2; exact count -754/361. Every added link has one assigned face and no other face joins two varied links except those listed. |
| (59) | holds | From (21) with chi = 1. For the second part, Im((xq-qy)P) = -2(x.q) Im P - Im(q(x+y)P), hence 4|x|^2|Im P|^2 <= 2|T_p|^2 + 6|x+y|^2. For the third, |u_C| = |y| and C(p) = A(p+1), so |w_{p+1} - w_p| <= |x+y|(|x|+|y|). |
| (61) | holds | V V* - V* V = V^2 S for a field V with constant coefficients in the invariant frame, whose flow preserves Haar measure. The exact pattern set is compact and Hess S/beta is continuous and does not depend on beta, so finitely many frozen fields suffice. No derivative of a chosen eigenvector appears. |
| (60), averaging over shifts | holds | This is the clever step. For the coefficients u_{A(p+j)}, 0 <= j < m, with the same field near p, a pair (differentiating link, coefficient link) occurs boundedly often, independently of m. So the total cost is C(m + beta), against m beta times the mass on the pattern; (59) moves the weight back to p at cost o(1) for fixed j. Result C/m. |
| 14.3 | holds | (24) gives P(minus) >= 1/2 - o(1). No two adjacent minuses gives P(minus) -> 1/2 and no two adjacent pluses. So a fixed string alternates with probability 1 - o(1) and starts with minus with probability 1/2, against (60). |

**PROVED (57)** by these steps. The constant is not explicit, because (61) and the last step use compactness; it does not depend on beta, on the volume or on u.
"Sufficiently large" means all periods above an absolute L_0 (at least about 460 for this proof because of the string of 455 faces).

## 3. A short proof of (57)

**PROVED. Theorem S.** Let 2 <= d <= 4. Take a periodic box with periods >= 4 in the directions other than t and period N_t >= m along t (any parity). Let S = beta sum_p (1 - Re P_p) for SU(2),
P_p = z_p U_{boundary p} with arbitrary signs z_p, beta >= 1. There are absolute m and c > 0 such that u_T = 0 implies Q(u) = |delta u|^2 + |du|^2 >= c |u|^2.
(For z = 1, d = 4 this contains (57).)

*Conventions.* D_{e,b} is the derivative along U_e -> exp(tb)U_e, b one of three unit imaginary quaternions. This frame is orthonormal and divergence free for Haar measure. |Du|^2 sums all derivatives of all components.
Facts used: (a) u_T = 0 gives |delta u|^2 + sum_{g in T}|D_g u|^2 <= Q(u). (b) For every one-form v, Q(v) = |grad v|^2 + 2|v|^2 + E Hess S(v,v), |Hess S| <= 24 beta. So |Dv|^2 <= C(Q(v) + beta|v|^2) and
|delta v|^2 <= C(|Dv|^2 + beta|v|^2). (c) E|D_g S|^2 f^2 <= C beta |f|^2 + 4|D_g f|^2. Normalise |u| = 1 and assume Q = Q(u) <= 1.

*Step 1, the tangent test.* For every K >= 1,
    sum_p E|T_p|^2 <= C K^-2 + C_K sqrt(Q),      and   Q >= c/beta.                                   (S1)
This is 2719 (4) to (10): for the double differences Delta_j = Delta_{g,b} Delta_{h,r} with step s, and F = d_J S,
    <Delta_j F, u> = Delta_j delta u - delta(Delta_j u) - sum_T c_{jT} <TF - F, Tu - u>.
Pair with v_j = chi_p m_j, m_j = <Delta_j F, u>/(beta sin^2 s), chi_p cutting |D_g S|, |D_h S| at K sqrt(beta). One has sum|v_j|^2 <= C, sum|Dv_j|^2 <= C_K beta. The three terms on the right cost at most
C_K sqrt(Q) each: the first because sum_j Delta_j^* v_j = delta w with |w| <= C_K s, |Dw| <= C_K; the second because sum_j |1_{R_p} Delta_j u|^2 <= C_K s^2 Q; the third because |TF - F| <= C beta s.
The part cut off by chi_p is at most C K^-2 by (c). Finally the squared sum of m_j over the nine tangent pairs at p is |T_p|^2. The bound Q >= c/beta is the same argument with the scalar insertion added, (5).

*Algebra.* |x+y|^2 <= |T_p|^2, |x|^2|Im P|^2 <= 2|T_p|^2, |y|^2|Im P|^2 <= 6|T_p|^2.                      (S2)
The first is the choice of q in 2719 section 5.1. The second is the formula in the row (59) above, the third follows from y = -x + (x+y).

Now suppose the theorem fails: a sequence with |u| = 1, Q -> 0, N_t -> infinity. By (S1) beta -> infinity and sum_p E|T_p|^2 -> 0. Put w_p = |x_p|^2, so sum_p E w_p = 1, and let p+1 be the next face along t.
By (S2) and |u_{C(p)}| = |y_p|, C(p) = A(p+1),
    sum_p E|x+y|^2 -> 0,   sum_p E w_p|Im P_p|^2 -> 0,   sum_p E|w_{p+1} - w_p| -> 0.                        (S3)
Write Pr_w for the probability on (p, field) with weight w_p, and sigma_j = sign Re P_{p+j}. By (S3), Re P_{p+j} is close to sigma_j in Pr_w for each fixed j, and shifts by a fixed j change probabilities by o(1).

*Step 2, two adjacent minuses.* If P_p = P_{p+1} = -1, let v be the oriented perimeter of the first square minus that of the second, times one unit colour (in the gauge where the strip is central).
Then Hess S(v,v)/beta <= -50 + 40 + 6 = -4, whatever the other links are (fewer outer faces in d < 4). By compactness there are eta > 0, finitely many fields V_a with constant coefficients on these 7 links, and smooth cutoffs phi_a
of the links in the faces that touch them (36 faces in d = 4), with V_a^2 S <= -2 beta on supp phi_a and sum phi_a^2 >= 1 on the event E_p = {P_p and P_{p+1} within eta of -1}; all this is independent of beta, p and the box.
From 0 <= |V^* h|^2 = |Vh|^2 + E(V^2 S)h^2 with h = phi_a f,
    beta E 1_{E_p} f^2 <= C(|f|^2 + sum over the 7 links e of |D_e f|^2).
Use this for the components f of u_{A(p+j)}, 0 <= j < l, and sum over p and j. For a given pair (e, coefficient link) at most three values of j occur if N_t > l + 3. So
    beta sum_{j<l} sum_p E 1_{E_p} w_{p+j} <= C(l + |Du|^2) <= C(l + beta).
Divide by l beta and use (S3): limsup sum_p E w_p 1_{E_p} <= C/l for every l. Hence Pr_w(sigma_0 = sigma_1 = -1) -> 0. As sigma_0 and sigma_1 have the same law up to o(1), Pr_w(sigma_0 = -1) <= 1/2 + o(1).
With xy = |x|^2 + x(x+y) this gives
    k := 2 sum_p E Re(xyP) >= 2 E_w[sigma_0] - o(1) >= -o(1).                                            (S4)

*Step 3, random signs on the time levels.* Let K_n be the part of Hess S/beta (restricted to J) that joins levels n and n+1, so that sum_n <u, K_n u> = k. Give the levels independent fair signs z_n and let Z multiply u_e by the sign of the level of e.
Z commutes with the rough Laplacian, and with s_n = z_n z_{n+1},   Z H Z = H + beta sum_n (s_n - 1) K_n   on forms with u_T = 0.
For N_t >= 3 the s_n have mean 0 and E s_n s_n' = 0 for n not equal to n'. Therefore
    0 <= E_z Q(Zu) = Q(u) - beta k.
Let v = sum_n s_n K_n u; it has no T components, E_z v = 0, |v| <= C, |Dv|^2 <= C beta, so Q(Zv) <= C beta. By Cauchy-Schwarz for the nonnegative form Q( . , . ),
    beta sum_n |K_n u|^2 = E_z Q(Zv, Zu) <= (C beta)^(1/2) (Q(u) - beta k)^(1/2).
On the face p, K_n maps (u_A, u_C) to vectors of lengths |Im(yP)| >= |y||Re P| and |Im(Px)| >= |x||Re P|. Each J link is once an A and once a C, so with (S2)
    sum_n |K_n u|^2 >= sum_p E(|x|^2+|y|^2)(Re P)^2 >= 2 - 8 sum_p E|T_p|^2.
So (2 - o(1))^2 <= C(Q/beta - k), that is -k >= c_1 > 0 along the sequence. This contradicts (S4). QED

Step 3 is the argument of 2726 (16), (17) in degree one. It replaces (24), the string of 228 minuses and the last count in 14.3, and it removes the condition that the period is even.

## 4. Attempts to break the statement

**GUIDE. Smallest example, one face.** S = beta(1 - Re P), P = A B C^-1 D^-1, u on A and C only, in the sector with one adjoint charge at the base point: u_A = phi(P)xi, u_C = Ad(D^-1) psi(P)xi. The bottom of Q/|u|^2 there
(generalised eigenvalue problem, oneface.py) is 4.000, 4.088, 4.256, 4.469, 4.503, 4.506, 4.503, 4.502, 4.501 at beta = 0, 1, 2, 5, 10, 20, 50, 100, 300. It does not fall with beta. The same expansion as in the next item, done by hand for one face, gives exactly 9/2 as beta -> infinity
(phi xi = xi + k1 eps [f, xi], psi xi = xi + k2 eps [f, xi], f the rescaled curvature: value 4((k1-1/2)^2 + 3 k1^2 + 2 k2^2 + (k2+1/2)^2 + (k2+1)^2 + D^2 + D) + 2 with D = k1 - k2 - 1, least at k1 = 1/8, k2 = -3/8),
so the expansion and the non-perturbative numbers agree.

**GUIDE. Large beta near the flat field (the most dangerous place).** Near the orbit of U = 1 put U = exp(eps a), eps = beta^(-1/2), and u = h + eps u_1(a) + eps^2 u_2 + ..., with h a constant transverse form of zero momentum,
dressed so that it transforms correctly under gauge transformations. Order beta of Q vanishes, order sqrt(beta) vanishes by parity, and order 1 is a finite quadratic problem in u_1 for each loop momentum. I solved it numerically
on N^4 momenta with antiperiodic shift:

| N | 4 | 6 | 8 | 10 | 12 | 14 | N -> inf |
|---|---|---|---|---|---|---|---|
| all four components allowed | -0.0721 | -0.0214 | -0.0104 | -0.0063 | -0.0042 | -0.0030 | 0.0000 |
| u_T = 0 | 0.3989 | 0.4591 | 0.4743 | 0.4805 | 0.4837 | 0.4856 | 0.490 |
| all components, penalty beta n_T (2726 (1)) | | 0.0508 | 0.0665 | 0.0730 | 0.0763 | | positive |

The first line must tend to 0, because gauge invariance forbids a mass for the gluon; that it does is a check of the vertices (in d = 2 it is 0 to machine precision for every N). (The small negative values are of order N^-2, a finite-size effect of the antiperiodic momenta.)
The second line is what (57) claims: positive and stable as N -> infinity. In d = 2 and 3 the restricted value is positive as well.
Two lessons. The constant in (57) cannot be larger than about 0.49. And at weak coupling (57) is a one-loop effect: a constant colour vector has to be turned by the fluctuating links of all four directions, a gluon therefore has t-components of relative
size beta^(-1/2), and forbidding them costs an amount of order 1. Their share |u_T|^2/|u|^2 in the unrestricted form is 0.094/beta, 0.109/beta, 0.121/beta, 0.130/beta, 0.138/beta for N = 6, 8, 10, 12, 14,
that is about (0.051 log N + const)/beta; the continuum value of the coefficient is 1/(2 pi^2) = 0.0507. For a U(1) field there is nothing to turn, so the bound fails.

**PROVED. Forms carried by parallel transport along a t-line.** Let u_{A_n} = Ad(D_0 ... D_{n-1})^(-1) xi on l consecutive rungs, xi constant. Each D_m with m < n turns u_{A_n} and contributes sum_b |[b, xi]|^2 = 8|xi|^2, so
sum_{g in T}|D_g u|^2 = 4(l-1)|u|^2. Long transport is expensive, and (57) is safe by a wide margin. The cheap version spreads the rotation over many links; that is the one-loop form above.

**PROVED (inside the proof). Rare configurations.** The tangent test leaves undetected only P = 1 or P = -1 with y = -x. With P = 1 the Hessian then costs 4 beta|x|^2 per face. Weight on two adjacent faces P = -1 is excluded by a direction
of the action that is negative whatever the exterior is, and mixtures of both signs by section 3, step 3. No probability enters, so concentration on a rare event does not help a counterexample.

**PROVED. Functions of the links of three directions only.** For u = d phi with phi independent of T, (57) reads |L phi|^2 >= c|d phi|^2, L = delta d. This is consistent and is not a Poincare inequality: L phi fluctuates with the links of T that phi does not read,
2726 (20). Section 7 gives phi, even reading only two directions, with |d phi|^2 <= C N^-2 Var(phi).

**FAILED (as counterexamples):** all of these. I have no candidate left.

## 5. The consequences

Setting of 2719 sections 3 to 6: even torus with all periods >= L_0, B = A_JJ + A_TT, A = H + beta G G^* = B - C, L = delta d, sources gauge invariant and functions of spatial links. By (57), applied once with t omitted and once
with a spatial direction omitted, B >= c. c' = sqrt(c/(2 C_2)) with C_2 from (15).

* **Preliminaries. PROVED.** (12), (13), (15), (16), (17) hold as written. In (15) the difference is -(1/2) sum (w_e - w_h)^2 Re<u_e, M_eh u_h>, tails at distance <= 2. In (17) the odd powers vanish because C exchanges J and T. (48) holds: keep
  u = M^-1 dg, weight 1 on the support of dg, energy of wu at most 2 R(g,g), then duality in the same form M. With (57) its exponent is c' r sqrt((1 - z + t_0)/beta).
* **(51). PROVED** relative to: SU(2), even torus with periods >= L_0, the nested predictions f_s of (30), beta a^2 <= 8 A_*. With tau = beta a^2/(8 A_*) one has P_{A_*}(f) <= (4/3) R_{1-tau}(f) (Bernoulli). For
  d = D sqrt(A_*), D = sqrt(8) log(2 sqrt 2)/c', the cross term in (49) costs at most half, so R_{1-tau}(f_s) <= 2(v_s - v_{s+d}). Hence P_{A_*}(f_s) <= (8/3)(v_s - v_{s+d}), with no error term and no bound on the supremum of the probe.
  The second line of (51) follows by averaging over s, up to rounding of d to the mesh. The original route through (28) and (50) is not needed for SU(2).
* **(54). PROVED**, independent of (57). The Chebyshev form of (53) and the sine bound (minimum ratio about 0.27, claimed 1/81) hold; ||V_z|| <= 42 beta <= b beta with b = 64; t <= N^-2 D and N^-2 D <= N^-2 M_z + 2t give the constants 1/486 and 2.
* **(55). PROVED** relative to (57), beta a^2 -> 0, (1 - z_a)/(beta a^2) -> infinity and v_0 bounded. ||W_N(z_a; f_s)||^2 <= R_{z_a,0}(f_s) by (54), this is monotone in z, and (49) with 1 - z = beta a^2/(8 eps) bounds its average by 2(D sqrt(eps) + 2a) v_i for each eps.
  The choice z_a = 0 is allowed; z_a = 1 - beta^2 a^2 needs beta -> infinity.
* **(56) as an implication. PROVED** relative to the cited inputs of 6.1 (November interface, 2714 Theorem B). The vectors W_N(1; f_s) and W_N(1; f_{s+d}) have disjoint link supports for d > 4R, so (54) applied to f_s - f_{s+d} gives
  Q_N(1;f_s) + Q_N(1;f_{s+d}) <= v_s - v_{s+d}. With (55), (56) yields U_{i+d} <= (1 - delta) U_i + o(1), and 6.2 turns this into a gap. I checked the moment argument there: moments bounded by C rho^i force the signed measure g nu to live on [0, rho],
  hence nu((rho, 1]) <= eps^2. **(56) itself is OPEN**; by (54) and (55) it is the same statement, up to constants, as a lower bound on the diffusion fraction D_t at t of order beta a^2.
* **(62). PROVED** relative to (57), beta a -> 0 and v_0 bounded. Gamma_t = t<u,Bu> - t|L phi|^2 >= c M_t - t D_t, M_t = -t dD_t/dt, so the integral over (0, T) is at least c(|f|^2 - D_T) - T|f|^2; the average of D_T at T = beta a tends to 0 by (48) at z = 1,
  which does not use (57). Content: (62) is (57) integrated along u_t = d(L+t)^-1 f, whose squared norms integrate to |f|^2. It adds locality but no new information on where in t the integral sits, as 2719 says.

## 6. 2726, sections 1 to 4 and 8

| Part | Verdict | Remark |
|---|---|---|
| (3), with (4) to (9) | PROVED, holds | After projection on H <= beta one has |Du| <= C sqrt(beta), |D^2 u| <= C beta. L_i = i_i d + d i_i moves the derivative off the small leg, and the price is sqrt(Q) + sqrt(beta n_R), as claimed. The legs at g, h enter only through n_R = o(1/beta). |
| (12), (13), (14) | PROVED, holds | Same averaging as 2719 (60); the ends of runs are handled by averaging inward over l layers. |
| (15), (16), (17) | PROVED, holds | The s_i are pairwise uncorrelated for at least 3 cuts. The new point is that E_Z Q(Zu) = o(beta) makes Zu an almost null vector of H/beta for most sign patterns, and testing with sum s_i K_i u forces sum |K_i u|^2 -> 0. |
| (18), end of 3.3 | PROVED, holds | A residual transverse leg fixes one of two time levels, so at most 2(k-1) shifts select it. |
| Theorem A, (1), (11) | PROVED, holds | Contradiction argument, constants not explicit. |
| (19), (20) | PROVED, holds | |
| (21) | PROVED, holds | Cross terms between neighbouring components touch only cut t-links or end layers, both of total norm o(1). |
| (22), and 2719 (37) | PROVED, holds | Polynomial loss for every compact connected simple group; the constant depends on group and representation. |
| Section 8, SU(3) | PROVED, holds; read in full only for degree one | Null cases (43) confirmed by hand and by a scan of the maximal torus. The mixed pairing is |x|^2 and -|x|^2/3, two adjacent negative faces share the projection and are unstable (-4 again), so the sum is >= W/3 and the first sign average is already a contradiction. |

**Yes, sections 1 to 4 give (57), and more shortly.** For (57) alone only degree one with u_T = 0 is needed, which is section 3 above.

**2719 section 8.2.** The entry of the test at z = E_ij is ((p_i p_j - 1)(a_i + a_j) + (p_i p_j + 1)(b_i - b_j))/2; 2719 has the two factors exchanged.
**PROVED, corrected statement for n >= 3:** the second half of (38) holds. The first half, | |x| - |y| | <= C_n T_p, holds if 4 does not divide n and fails if 4 divides n.
*Proof.* Diagonalise P. For off-diagonal entries 2719 already has |p_j x_ji + conj(p_j) y_ji| <= C T_p, which bounds the differences of moduli. For the diagonal parts the test splits into a system for a = X - Y and one for b = X + Y, because the two coefficients
are perpendicular. If a_i is nonzero then p_i = +-1; for a non-real p_j one would have a_j = 0 and p_i p_j not 1, hence a_i = 0, so all p_j = +-1. If both signs occur then a = alpha on the plus block and -alpha on the minus block, and trace zero forces blocks of equal size n/2, so det P = 1 forces 4 | n; if one sign occurs then b = 0.
So for 4 not dividing n the two kernels are never both nonzero, by compactness the larger of the two least singular values is bounded below, and min(|a|,|b|) <= C T_p. If 4 | n take P = diag(1_{n/2}, -1_{n/2}), x = iP, y = 0: x z P = iPzP is Hermitian, so T_p = 0 and |x| = 1. QED
I also went through (22) to (28) and (50) for SU(2): (25), (28) and (50) hold as written; the reflection argument for (27) I read without recomputing it. So (23), (28) and (31) for fundamental SU(n) keep their proof when 4 does not divide n;
when 4 | n they have none at present. The three-derivative argument of 8.2 (m = 3, loss 1/beta) is right for every n >= 3. The bound with a constant, (57), is proved for SU(2) and SU(3) only.

## 7. What (57) says, and what it does not say about the gap

**PROVED. Proposition F (the bound does not see the physical scale).** SU(2) Wilson action without twist, N >= 4 fixed, beta_0(N) large.
(i) On N^3 x N_t with N_t -> infinity the gap Delta of the transfer matrix (gauge-invariant states, electric flux included) satisfies Delta <= C N^2 log(beta)/beta for beta >= beta_0(N).
(ii) On the N^4 torus the generator L = delta d has bottom at most C/N^2 on centred gauge-invariant functions for beta >= beta_0(N), with a test function that reads links of at most two directions.
For N >= L_0 the bound (57) holds in both situations with its one constant c.

*Proof.* (a) Restricting every link to distance beta^(-1/2) from 1 gives -log Z(beta) <= V(6 log beta + C). log Z is convex and <= 0, so E sum_p(1 - Re P_p) = -(log Z)'(beta) <= (2/beta)(log Z(beta/2) - log Z(beta)) <= 2V(6 log beta + C)/beta.
By translation invariance E|P - 1|^2 = 2E(1 - Re P) <= e(beta) := C log(2 beta)/beta for every plaquette, uniformly in the box.
(b) Let W_1, W_2 be the holonomies once round directions 1 and 2 from a site x, and a_1 = Tr W_1/2, a_2 = Tr W_2/2, a_3 = Tr(W_1 W_2)/2. The commutator of W_1 and W_2 is a product of N^2 conjugated plaquettes, so its distance to 1 has mean square <= N^4 e(beta).
If W_1, W_2 commute they are exp(theta n), exp(phi n), and a_1^2 + a_2^2 + a_3^2 = 3/2 + (cos 2 theta + cos 2 phi + cos(2 theta + 2 phi))/2 >= 3/4. By continuity the expectation of the sum is >= 1/2 for beta >= beta_0(N), so one of the three, f, has E f^2 >= 1/6.
Multiplying the links of direction 1 (or 2) that cross one hyperplane by -1 preserves the measure and changes the sign of a_1 and a_3 (or of a_2), so E f = 0.
(c) The same loop one time step later differs by at most 2N mixed plaquettes, so E|f_{t+1} - f_t|^2 <= 4N^2 e(beta). The transfer matrix is positive, its ground state is unique and f has mean zero, so E f_t f_{t+1} <= exp(-Delta) E f^2 and
1 - exp(-Delta) <= E|f_{t+1} - f_t|^2/(2E f^2) <= 12 N^2 e(beta). This is (i).
(d) Let F be the average of f over the N^4 translates. Two translates differ, up to conjugation, by at most 8N^2 plaquettes, so E|F - f|^2 -> 0 and E F^2 >= 1/7 for beta >= beta_0(N). A link lies in at most N of the translated loops, so |D_e F| <= N^-3, and only 2N^4 links occur:
|dF|^2 <= 2 N^-2. This is (ii). QED

**The paragraph.** (57) says that the operator H = d delta + delta d on one-forms over SU(2) lattice gauge fields, compressed to three of the four link directions, is bounded below by an absolute constant, at every beta >= 1 and in every large box. Uniform lower bounds
for such operators were known at strong coupling, where the action is convex enough; I know of none at weak coupling for any nontrivial part of the one-form operator. The bound uses noncommutativity (the links of the fourth direction turn colour) and the fact that two adjacent
negative plaquettes are unstable. A free photon violates it, because its polarisation needs no turning. What it does not say: it is an estimate at the lattice scale, a one-loop effect at weak coupling (value about 0.49 near the flat field). It holds with the same constant
in a fixed box as beta -> infinity, where the transfer-matrix gap goes to zero (Proposition F), so it does not see the physical scale. It concerns forms with a component missing. For a slow function it gives, in the soft version 2726 (19), only that a mode of L with eigenvalue at most c_1/2 has at least the fraction
c_1/(2 beta) of its derivative energy in each direction. A weakly coupled gluon, with a share of about (0.05 log N)/beta, passes this (GUIDE). So "slow motions need all four directions" (README, item 56) is true only with this small share. It gives no Poincare inequality even for functions of the links of two directions (Proposition F (ii)). And H generates Langevin dynamics on field space; its spectrum is not that of the Hamiltonian.
So "light fails it" is right for the abelian photon only. **ARGUED:** a massless phase of SU(2) whose modes move all four directions is not excluded by it, and the attacks have to get the gap from an input that fails in a fixed box at beta -> infinity. (56) is an input of that kind, since it forces decay over a fixed physical length. (51) and (62) are not: they follow from (57), locality and the
nesting of the predictions.

## 8. Reading this as a hostile referee

* *Where is the proof of (57) not explicit?* In the compactness step of (61) (section 3, step 2). It gives no number for c or L_0. Whoever needs a number has to redo this step with a quantitative cover. Existence of an absolute c is not affected.
* *Is step 1 of section 3 complete?* It is a summary of 2719 (4) to (10), which I checked line by line (section 2). It should be read together with those lines. The shared core of both proofs is this step; an error in it would hit both. I re-derived the identity, the adjoint of the shifts, the divergence bound
  and the count of faces separately, and the one-loop calculation, which does not use it, agrees with its conclusion.
* *One-loop numbers.* A formal expansion around the flat orbit at zero momentum, evaluated numerically. GUIDE, used in no proof.
* *Consequences.* (56) to a gap, and the o(1) statements for the actual readings, use the November interface and 2714 Theorem B, which I did not check.
* *2726.* Degree k >= 2 was read but not recomputed; (57) needs degree one only.
* **First step that does not follow** in the texts I was given: 2719 section 8.2, the sentence after "the i,j entry of the preceding test give" (the two factors), and with it (38) when 4 divides n. In the proof of (57) I found none.

RESULT: PROVED, (57) of 2719.md is true for SU(2), as is the stronger statement in sections 1 to 4 of now-2726.md, but it is a lattice-scale bound that also holds where the transfer-matrix gap tends to zero, so the next step is (56) on one interval with an input that fails in a fixed box as beta tends to infinity.
