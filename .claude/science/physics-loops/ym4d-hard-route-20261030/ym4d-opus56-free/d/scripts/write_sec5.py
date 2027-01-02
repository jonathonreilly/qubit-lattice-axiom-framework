import os
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new','sec5.md')
s=open(p).read()
i=s.index('### 5.2 Theorem 7'); head=s[:i]
body=r'''### 5.2 Theorem 7: from the periodic cube to the thin twisted torus

*Boxes.* Level zero is the lattice Z^4. For an integer d >= 1 the fine lattice is (1/d) Z^4. It carries Wilson's action with coupling beta_d. A box Lam has integer sides l_1, ..., l_4 and volume v = l_1 l_2 l_3 l_4. For a, b in {0,1} a field on Lam with twist (a,b) is an SU(2) field U on the oriented links in R^4, U(-e) = U(e)^{-1}, with periods l_2, l_4 in the directions 2, 4 and

  U(e + l_1 e_1) = (-1)^{a eps_2(e)} U(e),  U(e + l_3 e_3) = (-1)^{b eps_4(e)} U(e),  eps_j(e) = floor(y_j/l_j) - floor(x_j/l_j) for e from x to y.

Its plaquettes are periodic, and the action counts each of them once. Z^{ab}(Lam) is the partition function of Wilson's action on the fine lattice, P the normalised law. For l_1 = l_2 = n/d, l_3 = M_3/d, l_4 = M_4/d the number Z^{1b}(Lam) is Z^b(M_3, M_4) of Section 2 with thin side n. A single twist in another coordinate plane is defined in the same way.
A *central gauge transformation* changes U(x,y) to si(x) U(x,y) si(y), si = +-1 on the sites. The same definitions are used on Z^4 itself, with u in place of U. *Seeds* on Lam are independent uniform variables in [0,1], one for each site of Z^4 in Lam, continued periodically.

*Cube data.* Let s >= 1 be an integer, B >= 3 and L = log B. Cube data of side s, radius r and strength B, for given d and beta_d, are measurable functions phi_x(U, xi), phi*_x(u, zeta) and f_x(u) >= 0, x in Z^4, xi and zeta seeds, with the following properties.

- (S1) They depend only on the links and seeds at distance <= r from x. They do not change under central gauge transformations. phi and phi* commute with the translations by s Z^4. f is gauge invariant and commutes with the translations by Z^4.
- (S2) Let Lam be a box with sides in s Z, with any twist. Put f_Lam = sum_{x in Lam} f_x, Z*(Lam) = int e^{-f_Lam(u)} du, and let P* be the law e^{-f_Lam} du/Z*(Lam). Let S = sum_{x in Lam} phi_x under P and seeds, and S* = sum_{x in Lam} phi*_x under P* and seeds. Then for every Borel function g >= 0

  E_P[ g(S) ] = (Z*(Lam)/Z(Lam)) E_{P*}[ g(S*) e^{S*} ].     (5.1)

- (C) On the periodic cube X of side s, without twist, there is a number c_X such that P(|S - c_X s^4| > B^{-1/4}) <= exp(-L^2) and P*(|S* - c_X s^4| > B^{-1/4}) <= exp(-L^2).
- (G1) f_x(u) >= c_1 B sum_p |1 - u_p|^2, over the six plaquettes p with lowest corner x.
- (G2) If |1 - u_p| <= tau <= r^{-K_0} for all plaquettes at distance <= r from x, then |f_x(u) - (beta/2) q_x(cu_x)| <= B r^{K_0} tau^3. Here B/2 <= beta <= 2B; cu_x(p) is the logarithm of u_p, transported to x along the coordinate path; and the q_x are translates of one quadratic form >= 0 which is the identity on colours.
 For y with finite support sum_x q_x(y) = <y, W y>, where W is a convolution on Z^4 with a real 6 x 6 matrix kernel; its symbol satisfies c_2 <= W(q) <= C_2, |d^alpha W(q)| <= C_2 for |alpha| <= 5, and W(0) is a multiple of the identity.

In words: the fine field can be sampled backwards from level zero by local rules; S is the logarithm of the likelihood ratio of the two descriptions, an exact sum of local terms; and on the periodic cube it is almost constant. (S2) is an identity. (G1), (G2) speak about an explicit function at level zero. (C) is the only estimate on the fine theory, and it concerns the periodic cube alone.

**Theorem 7 (PROVED, an implication).** Fix c_1, c_2, C_2, K_0, K, put P_0 = 10K + 3, and fix P_2 >= P_1 >= P_0. For every m in 32 N and eta > 0 there is B_0 such that the following holds for all B >= B_0, all d >= 1 and all beta_d.
Suppose that s is a multiple of 64, L^{P_1} <= s/32, s <= L^{P_2}, and that there are cube data of strength B and radius r <= L^K for the two sides s and s/32 (the functions for the two sides may be different). Then for the thin side n = 2sd

  | Phi_+(n; m n; beta_d) - Phi_G(2sm) | <= eta,

where Phi_G is the Gaussian quantity in (2.2) with 2s in place of n.

Phi_G(4n') <= 0.0030 for n' >= 2 (Remark 1 in Section 2.3), and Theorem 1 (a) applies to 1/det L_0, which is the partition function of free oscillators in every direction. So Phi_G(32 n') <= 10^{-11}, and (UV-tw) holds with m = 32. With Step 4 of Section 2.2:

**Corollary 7.1.** Let B >= B_0 and s be fixed, and let d_j -> infinity be refinements for which the data of Theorem 7 exist. In units of level zero the thin side is 2s. Then for ALL j and ALL base sides >= 64 s the flip-even gap is at least log(50/13)/(64 s), and Proposition 5 (ii) applies. For every eta in (0,1) there is B_0(eta) such that for B >= B_0(eta) the gap is at least (1 - eta) omega_{2s}, that is, (1 - eta) pi/(2s) up to a relative error O(s^{-2}).

This is a statement at one fixed physical size, with two large directions, whose constants do not depend on the cutoff.

### 5.3 Proof of Theorem 7

C and c are positive constants that depend only on the constants fixed in the theorem and on m; their values change. o(1) is meant for B -> infinity, uniformly in d. r and s are at most powers of L. So B^{-kap} (rs)^C = o(1) for all kap, C > 0. All boxes have sides between s/32 and Cs.

**Step 1 (from one circle to a longer one).** Let Om be a compact metric space with a finite measure dx of full support and K(x,y) > 0 a continuous symmetric kernel on Om whose operator T is >= 0 and has the largest eigenvalue 1. Between two successive states there may be further variables, whose law given the two states is invariant under reversal. The *loop* of length N has the weight prod K(x_j, x_{j+1}), x_{j+N} = x_j, and total mass Z_N = Tr T^N; Z_N >= 1 decreases in N.
Let sig be a homeomorphism of Om (acting also on the further variables) that preserves dx, K and the laws of the further variables. The loop *with closing sig* has x_{j+N} = sig x_j and mass Z_N^sig = Tr(T^N sig) > 0. P_N, P_N^sig are the normalised laws. A *rule* o is a real measurable function of the path at distance <= w/2 from a time j, the same for all j, invariant under reversal about j and under sig. S_N = the sum of o_j over one period.

**Proposition 7.2.** There are absolute constants C, th > 0: let t >= 32, 2 <= w <= t/8, k >= 2 be integers, M = Z_{s_0} with s_0 = 2 floor(t/32), and ze = min(1, Z_{2kt}^sig). If P_{2t}(|S_{2t}| > del) <= eps, then P_{2kt}^sig(|S_{2kt}| > 15 k del) <= C k M^3 ze^{-1} (eps^th + e^{-th t}).

*Proof.* (i) *Normalisation.* Let K_z be the kernel of T^z, dmu(x) = K_{s_0}(x,x) dx and k_z(x,y) = K_z(x,y) (K_{s_0}(x,x) K_{s_0}(y,y))^{-1/2} for complex z with Re z >= s_0. As K_z(x,y) = <K_{s_0/2}(x,.), T^{z-s_0} K_{s_0/2}(.,y)> and |K_{s_0/2}(x,.)|^2 = K_{s_0}(x,x), we have |k_z| <= 1, and k_z is analytic for Re z > s_0. mu(Om) = M.
If a loop is cut at some states, its weight is the product of the k's of the arcs with respect to mu. A *fragment* p at x is a path of length w that starts at x; l(p) is its end. Let m_x(dp) be the measure on fragments for which the paths of length N from x to y have the marginal m_x(dp) k_{N-w}(l(p), y). Its mass g(x) satisfies int g^2 dmu <= M: K_{s_0}(x,x)^{1/2} g(x) = (T^w rho)(x) with rho(y) = K_{s_0}(y,y)^{1/2}, |rho|^2 = M. So int g dmu <= M.

(ii) *Junctions.* Cut a loop into arcs of length >= 2w. The terms o_j with j at distance <= w/2 from a cut depend only on the two fragments p, q that leave the cut; call their sum J(p,q). By reversal J(p,q) = J(q,p), and J is the same function at every cut. The other terms of an arc A have a sum in(A), which does not change when A is reversed. For fragments at the same x put mix(p,p';q,q') = J(p,q) - J(p,q') - J(p',q) + J(p',q').

(iii) *Four bridges.* Let u be an integer in [0.95t, 1.05t]. Take x, y with the measure dmu dmu and between them four independent paths with their unnormalised weights: A_1, A_2 of length u and A_3, A_4 of length 2t-u. Call this measure I_u. Its mass is int k_u^2 k_{2t-u}^2 <= int k_u k_{2t-u} = Z_{2t} <= M. For i = 1,2 and j = 3,4 the loop formed by A_i and A_j has a marginal <= Z_{2t} P_{2t}, because the k's of the other two paths are <= 1.
In the mixed difference of the four loop sums all in(A_i) cancel and mix_x + mix_y remains: mix_x = mix(p_1,p_2;p_3,p_4) with the first fragments, mix_y the same function of the last fragments, reversed. So I_u(|mix_x + mix_y| > 4 del) <= 4 M eps. For bounded functions G, G' of four fragments, int G(first fragments) G'(last fragments) dI_u = <Psi_G, R Psi_{G'}>, where R = T^{u-2w} (x) T^{u-2w} (x) T^{2t-u-2w} (x) T^{2t-u-2w} >= 0 and Psi_G is the integral of G over x and the fragments with given ends.
By Cauchy-Schwarz with G = the indicator of {mix > 4 del} and G' = 1, I_u(mix_x > 4 del)^2 <= I_u(1) I_u(mix_x > 4 del and mix_y > 4 del) <= 4 M^2 eps. With the same for -mix: I_u(|mix_x| > 4 del) <= 4 M eps^{1/2}.

(iv) *Moving the far end.* Let z_j = l(p_j) and v = y. In (iii) the variables (x, v, p_1..p_4) have the density B_u = k_{u-w}(z_1,v) k_{u-w}(z_2,v) k_{2t-u-w}(z_3,v) k_{2t-u-w}(z_4,v) with respect to dmu(x) dmu(v) prod m_x(dp_j). *Claim:* if the mean of B_u over the integers u in [0.95t, 1.05t] is at most xi <= 1, then

  prod_{j=1}^4 k_{2t-w}(z_j, v) <= C (xi^c + e^{-ct}).     (5.2)

At least half of these u have B_u <= 2 xi, and for each of them one factor is <= (2xi)^{1/4} =: ka. So one of the four functions G(z) = k_{tz-w}(z_j, v) satisfies |G| <= ka at >= ct points of the set {z in Z/t : 0.95 <= z <= 1.05} (put z = u/t for j = 1,2 and z = 2 - u/t for j = 3,4). G is analytic with |G| <= 1 for Re z > 1/4, because w + s_0 <= 3t/16. For n <= ct choose n of these points with distances >= c/n.
On |z-1| <= 1/10 the Lagrange polynomials of these nodes are at most C^n (numerators <= 0.15^{n-1}, denominators >= (c/n)^{n-1} (i-1)! (n-i)!), and Cauchy's formula on |z-1| = 1/2 bounds the interpolation error by C 3^{-n} (each node is at distance >= 0.45 from the contour and <= 0.15 from z). So |G| <= C^n ka + C 3^{-n}, and with n = a small multiple of min(t, log(1/ka)), |G| <= C(ka^c + e^{-ct}) on that disc.
Ten applications of the three-circle theorem with radii 1/10, 1/5, 2/5 and centres 1, 1.1, ..., 1.9 carry this, with a smaller c, to z = 2. The other three factors in (5.2) are <= 1.

Now average I_u(|mix_x| > 4 del) <= 4 M eps^{1/2} over u, and split at xi. For xi, la in (0,1)

  int_{g(x) <= 1/la} 1{|mix_x| > 4 del} prod_j k_{2t-w}(z_j, v) dmu(x) dmu(v) prod m_x(dp_j) <= 4 M eps^{1/2}/xi + C la^{-4} M^2 (xi^c + e^{-ct}).     (5.3)

(v) *The long loop.* Cut the loop with closing sig at the times 0, t, ..., (2k-1)t. To each arc A_i add two paths B_i, C_i of length t with the same ends; given the cut states all these paths are independent. Let S(A,B) be the loop sum of the loop A, B of length 2t, and H_i = (1/2)[S(A_i,B_i) + S(A_i,C_i) - S(B_i,C_i)]. Here in(B_i), in(C_i) cancel, and at each end of A_i remains h(p;p',p'') = (1/2)[J(p,p') + J(p,p'') - J(p',p'')], p, p', p'' the fragments of A_i, B_i, C_i.
So S_{2kt} - sum_i H_i is the sum over the 2k cuts of J(p,q) - h(p;p',p'') - h(q;q',q''), where q, q', q'' belong to the arcs on the other side. (sig preserves o, so the cut at time 0 is like the others.) By the symmetry of J

  2[J(p,q) - h(p;p',p'') - h(q;q',q'')] = mix(p,q'';q,p') + mix(p,q';q,p'') + mix(p',q';p'',q'').     (5.4)

If all the sums S(A_i,B_i), S(A_i,C_i), S(B_i,C_i) are <= del and all these mixed differences are <= 4 del in absolute value, then |S_{2kt}| <= 2k (3/2 + 6) del = 15 k del.

*Bad arcs.* Under P_{2kt}^sig the ends (x,y) of an arc have the density k_t(x,y) k_{(2k-1)t}(y, sig x)/Z_{2kt}^sig, under P_{2t} the density k_t(x,y) k_t(y,x)/Z_{2t}. The second moment of the quotient under P_{2t} is Z_{2t} Z_{(4k-2)t}/(Z_{2kt}^sig)^2 <= M^2/ze^2. Under P_{2t} two independent bridges form exactly the loop. So by Cauchy-Schwarz each sum S(.,.) exceeds del with probability at most (M/ze) eps^{1/2}.

*Bad junctions.* First let x, y, v, z be the cut states of the ordinary loop of length 4t. Given them, each fragment in (5.4) has the law nu_{xy}(dp) = m_x(dp) k_{t-w}(l(p),y)/k_t(x,y) or nu_{xz}, and the four fragments in each mixed difference are independent. Discard {g(x) > 1/la}: probability <= la^2 M. Discard {k_t(x,y) < la} and {k_t(x,z) < la}: <= 2 la M^2.
Discard {k_{2t-w}(l(p),v) < la} for each of the four fragments: the triple (x,p,v) has the density m_x(dp) k_{2t-w}(l(p),v) k_{2t}(v,x)/Z_{4t} (integrate over y and z), so this costs <= 4 la M^2. On the rest the denominators are >= la and we may insert la^{-4} prod_j k_{2t-w}(l(p_j),v) >= 1; all other k are <= 1, and y, z integrate to M^2. With (5.3)

  P_{4t}(|mix| > 4 del) <= la^2 M + 6 la M^2 + la^{-8} M^2 [4 M eps^{1/2}/xi + C la^{-4} M^2 (xi^c + e^{-ct})].

Let c <= 1, xi = eps^{1/4} + e^{-t} (if xi >= 1 there is nothing to prove) and la = xi^{c/32}. Then the right side is <= C M^4 xi^{c/32}. Under P_{2kt}^sig the three states (z,x,y) around a cut have the density k_t(z,x) k_t(x,y) k_{(2k-2)t}(y, sig z)/Z_{2kt}^sig; the second moment of its quotient with the density on the loop 4t is Z_{4t} Z_{(4k-4)t}/(Z_{2kt}^sig)^2 <= M^2/ze^2.
So each |mix| exceeds 4 del with probability <= (M/ze) (C M^4 xi^{c/32})^{1/2}. Sum over 2k arcs and 2k cuts. []

*Use.* Let i be a direction of a box Lam, T_i Wilson's transfer operator in this direction, divided by its largest eigenvalue, and Om = the links of a slice x_i = j in Z together with the seeds in this slice. One step is one unit of level zero: T = T_i^d (x) (projection onto the constants in the seeds). It is >= 0 (Section 2.1), and Z_N = Tr T_i^{dN}. The further variables are the fine links in between.
sig multiplies the links in a direction j that cross a hyperplane x_j = const by -1; this commutes with everything (the flip of Section 2.1), its closing produces a twist in the plane (i,j), and on the cover it is a central gauge transformation. A twist in a plane that does not contain i belongs to the slice and is allowed from the start.

*The symmetric rule.* Let phi be from cube data of side s. Let Ga be the group generated by Z^4 and the reflections x_i -> -x_i, and Ga_0 a set of 16 s^4 representatives of Ga/(s Z^4). Put S~ = (16 s^4)^{-1} sum_{g in Ga_0} S(g(U,xi)) on any box. For a twisted box g(U,xi) is again a field with the same twist after a central gauge transformation (-1 is its own inverse; only the walls have moved), S does not see central gauge transformations, and P is invariant.
So every term has the law of S; S~ is a sum over x in Lam of one rule that commutes with Ga; and by Jensen's inequality and (5.1) with g(S) = e^{-S}

  E_P[ e^{-S~} ] <= Z*(Lam)/Z(Lam).     (5.5)

On X, P(|S~ - c_X s^4| > B^{-1/4}) <= 16 s^4 e^{-L^2}. In direction i the rule o_j is the sum of the local terms minus c_X over the slice x_i = j; it is invariant under reversal, and w = 2r + 4.

**Step 2 (level zero).** Let lap(q) = sum_mu 4 sin^2(q_mu/2), D(q) and d(q) the symbols of the lattice gradient and curl, Q(q) = d(q)* W(q) d(q) + D(q) D(q)* (4 x 4), h(q) = log det Q(q) - 4 log lap(q); h_0 and I are the means of h and log lap over the momentum torus. With kappa(beta) from Section 2 put

  b_X = log kappa(beta) - (3/2) h_0 - 3 I.

(a) *Sums over grids.* c lap <= Q <= C. For W = w.1 the eigenvalues of Q are w lap (three times) and lap, so h = 3 log w. As W(q) - W(0) = O(|q|), h is continuous at 0 and |d^alpha h| <= C |q|^{1-|alpha|} for 1 <= |alpha| <= 5. So its Fourier coefficients are O(|x|^{-5} (1 + log|x|)).
Let k run over a grid {k_mu in (2 pi Z + th_mu)/l_mu} modulo 2 pi, v = prod l_mu, with sides of bounded ratio. By Poisson summation sum_k h(k) = v h_0 + o(1), uniformly in th. (If k = 0 is a grid point, h(0) = 3 log w there.) For rho = s^{-K_1}, K_1 >= 20 fixed: sum_k log(lap(k) + rho) = v I + O(log s), uniformly in th.
Indeed log(y) = int_0^infinity (e^{-a} - e^{-ay}) da/a, and sum_k e^{-a lap(k)} = v sum_{j in Z^4} e^{i th.j} p_a(l j) with the heat kernel p_a >= 0 of Z^4. So the difference to v times the mean is at most int_0^infinity e^{-a rho} v sum_{j != 0} p_a(l j) da/a. By the Gaussian bound for p_a the sum (with v) is <= a e^{-cs} for a <= 1 and <= C s^4 a^{-2} e^{-c s^2/a} + e^{-cs} for 1 <= a <= s^2; for a >= s^2 it is at most sum_k e^{-a lap(k)} at th = 0, which is <= C. This gives O(log(1/rho)). The mean of log(lap + rho) differs from I by O(rho).

(b) *Twist in one plane.* Let V be the flat field of Section 2.2, Step 2, and tau_mu, D, L_0 = D*D, E_0 = ker D* as there (thin plane = the plane of the twist; its sides need not be equal; L_0 >= c s^{-2}). Let d_V be the curl with tau_mu in place of the shifts, W_V the operator W with tau, and Q_V = d_V* W_V d_V + D D*. In momentum space Q_V is the sum of Q(k) over the three colours and their shifted grids. It leaves E_0 and ran D invariant and is D D* on ran D, so det(d_V* W_V d_V on E_0) = det Q_V/det L_0. Claim:

  Z*(Lam) = (1 + o(1)) 2 kappa(beta)^v det(L_0) det(Q_V)^{-1/2} = (1 + o(1)) 2 exp(v (log kappa(beta) - (3/2) h_0)) / det L_0.     (5.6)

This is the proof of Proposition 2.2 with f_Lam in place of beta S_0. Part (i) there used only that the action bounds the squares of the plaquettes, which is (G1). In a tube around a vacuum, (G2) gives f_Lam(e^a V) = (beta/2) <a, d_V* W_V d_V a> + O(B v r^C |a|^3), because log u_p = (d_V a)_p + O(|a|^2) and V is a gauge transform of 1 near every point. Tube, volume and assembly are unchanged, and all errors are powers of s and r times B^{-1/2} L^C.
So Z* = 4 . (1/2) (2 pi^2)^{-3v} det(L_0)^{1/2} (2 pi/beta)^{9v/2} (det Q_V/det L_0)^{-1/2} (1 + o(1)). The second form follows from (a): log det Q_V = sum h + 4 log det L_0. By (a) again log det L_0 = 3 v I + O(log s), so log Z*(Lam) = b_X v + O(L).
For the twist (1,1) there is no field with max_p |1 - u_p| <= c s^{-2} (Proposition 2.2 (i)), so by (G1) Z*(Lam) <= exp(-c B s^{-4}).

(c) *The twisted trial law.* In the box of (b) let Y be a Gaussian su(2)-valued 1-form with covariance Q_V^{-1}, g independent Haar gauge transformations, V^h one of the four vacua with probability 1/4 each, all independent, and u = g.(e^{Y beta^{-1/2}} V^h). Let P_tr be the law of u restricted to |Y| <= s^8 (l^2 norm); its mass is 1 - o(1). Then dP_tr <= (1 + o(1)) dP*.
*Proof.* By Section 2.2, Step 3 (ii), e^{Y beta^{-1/2}} V^h = e^w.(e^a V^h) with (w,a) = F^{-1}(Y beta^{-1/2}), a in E_0, F(w,a) = a - Dw + O((|w|+|a|)^2). As g is Haar and independent of Y, g e^w is Haar and independent of a. The density of a is the integral over w of the Gaussian density at F(w,a) times |det DF|. Here (beta/2) <F, Q_V F> = (beta/2)(<a, d_V* W_V d_V a> + |L_0 w|^2) + o(1) and |det DF| = det(L_0)^{1/2} (1 + o(1)).
Extending the w-integral to all of su(2)^v gives for a at most (1 + o(1)) times the Gaussian density on E_0 with precision beta d_V* W_V d_V. In the coordinates (g,a) of the four tubes, P* has weight (1 + o(1))/4 on each and there the density (1 + o(1)) times the same Gaussian, by the computation in (b). []

(d) *The periodic cube, from above.* Z*(X) <= (Bs)^C exp(b_X v), v = s^4.
*Proof.* The fields with f_X >= C v L contribute at most e^{-CvL}, which is negligible because b_X >= -CL. For the others |1 - u_p| <= tau with tau^2 = C v L/B. Use the comb gauge of Proposition 2.2 (i): u = 1 on a tree, and g_mu are the values on the four links that close the axes through the origin. Let A(g) be the field that is g_mu on every link that crosses in direction mu and 1 elsewhere. Then u = e^Y A(g) with |Y| <= C s^2 tau, Y = 0 on the tree and on the four axis links, and |g_mu g_nu - g_nu g_mu| <= C s^2 tau.
So there are commuting g^_mu, functions of g, with |g_mu - g^_mu| <= C s tau^{1/2}: let v_mu be the imaginary part of g_mu and v_1, say, the longest. If |v_1| <= s tau^{1/2} take g^_mu = +-1. Otherwise the components of v_nu orthogonal to v_1 are <= C s^2 tau/|v_1| <= C s tau^{1/2}; rotate g_nu onto the circle through g_1. Let A^ = A(g^), a flat field, and d^ its curl. Then log u_p = (d^ Y)_p + y_p + O(s^C tau^{3/2}), y_p = the logarithm of the plaquette of A(g),
and transport with u differs from transport with A^ by O(s^C tau^{1/2}). By (G2) f_X(u) = (beta/2) <d^Y + y, W^ (d^Y + y)> + O(B s^C tau^{5/2}), and the error is o(1). For fixed g integrate over the 3v - 3 links on which Y is free. The minimum of the quadratic form is >= 0, so

  Z*(X) <= (1 + o(1)) (2 pi^2)^{-3v+3} (2 pi/beta)^{(9v-9)/2} sup_{g^} det(H_{g^})^{-1/2} + e^{-CvL},     (5.7)

H = d^* W^ d^ restricted to the space N_0 of the 1-forms that vanish on the tree and the four axis links. It remains to show log det H >= 3 v h_0 + 6 v I - C log s, uniformly in the commuting quadruple g^.
 *From the tree gauge to a covariant gauge.* Let D^ be the gradient of A^, D_0 its restriction to functions with phi(0) = 0, and R Y = the four transported sums of Y along the axis cycles, so R R* = s, R D_0 = 0, and for forms that vanish on the tree R Y = 0 means that Y vanishes on the axis links. For every 1-form Y there is exactly one phi with phi(0) = 0 such that Y - D_0 phi vanishes on the tree, and this change of variables has determinant 1. Insert 1 = det(D_0* D_0) (2 pi)^{-3(v-1)/2} int e^{-|D_0*(Y - D_0 phi)|^2/2} dphi in the Gaussian integral over N_0. The result is

  det H = s^{12} det(Q_0 restricted to ker R) / det(D_0* D_0)^2,  Q_0 = d^* W^ d^ + D_0 D_0*.     (5.8)

 *Interlacing.* Let L^ = D^* D^ and Q^ = d^* W^ d^ + D^ D^*, the full operators, diagonal in momentum space with three shifted grids (phases 0, th, -th of the adjoint action of g^). D_0* D_0 is the compression of L^ to a subspace of codimension 3, so its i-th eigenvalue is at most the (i+3)-rd of L^, and log det(D_0* D_0) <= Tr log(L^ + rho) + C log s. Q^ - Q_0 >= 0 has rank <= 3, so the i-th eigenvalue of Q_0 on the subspace ker R (codimension 12) is at least the i-th of Q_0 and at least the (i-3)-rd of Q^.
 All eigenvalues of Q_0 on ker R are >= rho = s^{-K_1} (K_1 large enough): write Y = D_0 phi + Y' with Y' = 0 on the tree; R Y = 0 gives Y' in N_0; every Y'_l is a transported sum of at most C s^2 values of d^Y' = d^Y; and phi is controlled by D_0* D_0 phi = D_0* Y - D_0* Y' and sums along the tree. So log det(Q_0 on ker R) >= the sum over all eigenvalues e of Q^ of log max(e, rho), minus C log s. Only boundedly many e are below c s^{-2}, and Q(k) >= c lap(k). So this sum is >= sum_k [h(k) + 4 log(lap(k) + rho)] - C log s.
 With (a) and (5.8), log det H >= 3 v h_0 + (4 - 2) . 3 v I - C log s. Insert this in (5.7). []

(e) *The trial law on the cube.* On X let Y be the Gaussian with covariance Q(q)^{-1} for q != 0 and 1 for q = 0, on each colour, and u = g.e^{Y beta^{-1/2}} with independent Haar g. The law P_tr of u, restricted to |Y| <= s^8, satisfies dP_tr <= (Bs)^C exp(-b_X v) e^{-f_X} du <= (Bs)^C dP*, and P(|Y| > s^8) <= e^{-s}.
*Proof.* The second inequality is (d). For the first, the law of Y is invariant under constant rotations, so we may take g(0) = 1. Write e^{Y beta^{-1/2}} = e^w.e^a with w(0) = 0 and D* a = 0 (a contains the constants). The derivative of (w,a) -> log(e^w.e^a) at 0 is a - Dw, a bijection with inverse <= s^C, and as in Section 2.2, Step 3 (ii), the maps (w,a) -> log(e^w.e^a) and (g,a) -> g.e^a, g(0) = 1, are injective for |a|, |w| <= s^{-C}.
Let ta = det'(lap)/v for one colour. The matrix lap with row and column 0 deleted has the determinant ta, and lap^2 with row and column 0 deleted has the determinant v ta^2 (Cauchy-Binet; all cofactors of lap are equal). So du = (2 pi^2)^{-3v-1} ta^{3/2} (1 + o(1)) dg da. As in (c), dropping the Gaussian weight of the constants, the density of a is at most (1 + o(1)) (beta/2 pi)^{(9v+3)/2} det(Q_X)^{1/2} ta^{3/2} (v ta^2)^{-3/2} e^{-(beta/2) <da, W da>}.
Divide, and use det Q_X = prod_{q != 0} (e^{h(q)} lap(q)^4)^3, (a), and f_X(e^a) = (beta/2) <da, W da> + o(1): the density is at most (Bs)^C kappa(beta)^{-v} exp((3/2) v h_0 + 3 v I) e^{-f_X}. []

**Step 3 (lower bound in a twisted box).** Let Lam be a box with sides in s Z, at most Cs, with a twist in one plane. Then log Z(Lam) >= c_X v + log Z*(Lam) - o(1).

*Proof.* I show that S* = c_X v + o(1) with probability 1 - o(1) if u has the trial law of (c) (without the restriction on Y) and the seeds are independent. Then (5.1) with g = 1, dP* >= (1 - o(1)) dP_tr and the restriction to this event give Z/Z* = E_{P*}[e^{S*}] >= (1 - o(1)) exp(c_X v - o(1)). The four vacua V^h differ on Z^4 by central gauge transformations, so by (S1) we may take V^h = V.
 *The start.* By (e) and (C) the same holds on X: with u = g.e^{Y_X beta^{-1/2}} and independent seeds, |S*(X) - c_X s^4| <= B^{-1/4} except with probability eps_1 <= e^{-L^2/2}. Let Lam^ be the periodic box with the sides 4 l_mu, v^ = 256 v. Repeat the experiment on X periodically on Lam^. The sum is then (v^/s^4) S*(X).
 *The end.* On Z^4 the lift of V is h~.1 with h~ : Z^4 -> {+-1, +-i, +-j, +-k}, h~(0) = 1, and h~ is periodic on Lam^ (i^4 = 1). The lift of g.(e^{Y beta^{-1/2}} V) is (g h~).e^{Y^ beta^{-1/2}} with Y^(x,mu) = Ad(h~(x)^{-1}) Y(x,mu), g and Y continued periodically. With the seeds of Lam, continued periodically, the sum over Lam^ is 256 S*(Lam), by (S1). So it is enough to go from the start to the end on Lam^ and to bound the change.
 *Path.* Let e_x = (gauge variable at x, seed at x). First replace, site by site, the periodic e_x of the start by independent ones. Then replace the Gaussian field Y_X (continued periodically) by Y^, independent of it: Y^{(j)} = cos(al_j) Y_X + sin(al_j) Y^, al_j = j pi/(2s), j = 0..s, and in each step change one real coordinate after the other. Finally replace the independent e_x, site by site, by the e_x = (g(x) h~(x), seed) of the end; g and the seeds of the end are independent of everything used before, Y^ included. There are at most s^C replacements.
 *One replacement* at x changes the sum only by terms with centres at distance <= r + 1 from x. The change is a function of the variables at distance <= 3r + 3 from x (the *patch*), it is the same function as on X, because the phi* are s-periodic, and the patch has pairwise different sites modulo s Z^4.
 - Replacing e_x: on the patch the old and the new e's are independent with the right law, both at the start (the patch injects into X) and at the end (it injects into Lam, and g h~ is Haar if g is). Compare with X, where e_x is replaced by an independent copy: there the change is <= 2B^{-1/4} except with probability 2 eps_1. If the Gaussian on the patch is Y_X, the laws are equal; at the end, where it is Y^, use the next item.
 - The Gaussian on the patch: let C_0 be the covariance of Y_X there and C_1 that of any of the intermediate fields. Then C_0 >= c, since Q_X <= C, and the entries of C_1 - C_0 are O(r/s + s^{-2}). Indeed Y_X and Y^ have on the patch the covariances v^{-1} sum_k Q(k)^{-1} e^{ik.(x-y)} over their grids (in every colour, since h~ makes Y^ quasi-periodic on Z^4), and both sums differ from the integral over the momentum torus by O(r/s):
 cells with |k| >= C/s contribute (C/s) int (|k|^{-3} + r |k|^{-2}) d^4k, the boundedly many others O(s^{-2}). And the angles in one patch differ by at most pi/(2s). There are at most C r^4 coordinates, and s >= L^{10K+3}; so the Hilbert-Schmidt norm of C_0^{-1/2} (C_1 - C_0) C_0^{-1/2} is o(1). For two centred Gaussian laws with this norm at most 1/2, E_0[(dP_1/dP_0)^2] = prod (1 - (v_i - 1)^2)^{-1/2} <= 2, v_i the eigenvalues of C_0^{-1/2} C_1 C_0^{-1/2}. So P_1(G) <= 2 P_0(G)^{1/2} for every event G.
 - Replacing one real coordinate of Y: insert between the old and the new value an independent N(0,1) variable, used only for this comparison. On X, let Y_X' be Y_X with this coordinate replaced by an independent N(0,1) variable. Given the others the old coordinate is N(m, s_1^2) with c <= s_1^2 <= C and Var(m) <= C, so the quotient of the two laws has a bounded p-th moment for some p > 1, and P(Y_X' in G) <= C P(Y_X in G)^c. So on X the change is at most 2B^{-1/4} except with probability C eps_1^c. By the previous item the same holds, with other constants, for the intermediate fields, for the old and for the new value.
 So all replacements together change the sum by at most s^C B^{-1/4} = o(1), except with probability s^C eps_1^c = o(1). []

**Step 4 (upper bounds and traces).** Let s_1 be s or s/32, and let c_X, b_X belong to the data of side s_1.
(a) For every untwisted box with sides in s_1 Z, at most Cs: |log Z(Lam) - (c_X + b_X) v| <= C L.
(b) Let i be a direction and M_i(N) = Tr T_i^{dN}, T_i normalised to largest eigenvalue 1, for a cross-section with sides in s_1 Z, at most Cs, without twist or with a twist in one plane that does not contain i. Then M_i(s_1) <= B^C.

*Proof.* (a) Let X_1 be the cube of side s_1. (5.1) with g(S) = e^{-S} and (C) give Z*(X_1)/Z(X_1) = E_P[e^{-S}] >= (1/2) exp(-c_X s_1^4 - 1), so by (d) log Z(X_1) <= (c_X + b_X) s_1^4 + C L. For fixed cross-section (Tr T_i^N)^{1/N} decreases in N. So v^{-1} log Z(Lam) decreases in every side, and log Z(Lam) <= (v/s_1^4) log Z(X_1).
From below, Z(Lam) >= Z^{tw}(Lam) for a twist in one plane, because Z^{tw} = Tr(T_i^{l_i d} sig) for a direction i in this plane; use Step 3 and Step 2 (b) with the data of side s_1.
(b) As M_i(2N) <= M_i(N), log M_i(s_1) <= 2 log M_i(s_1) - log M_i(2s_1) = 2 log Z(l_i = s_1) - log Z(l_i = 2s_1). Bound the first term by (a) (Z^{tw} <= Z if there is a twist), and the second from below by (a), or by Step 3 and Step 2 (b) if there is a twist. The volume terms cancel. []

This replaces the long chain by which the draft gets its short-time trace bound. The transfer in Step 5 needs the bound at the time s/32; this is the only use of the second cube size.

**Step 5 (upper bound for the twisted boxes).** Let k be a multiple of 32, 64 <= k <= C, and Lam the box with sides (2s, 2s, ks, ks); c_X, b_X belong to the side s. Then

  log Z^{10}(Lam) = c_X v + log Z*^{10}(Lam) + o(1),  Z^{11}(Lam) = o(1) Z^{10}(Lam).     (5.9)

*Proof.* Start with the symmetric rule on X. Apply Proposition 7.2 with 2t = s in the directions 3, 4, 2, one after the other, with sig = 1: X -> (s,s,ks,s) -> (s,s,ks,ks) -> (s,2s,ks,ks). Here t = s/2 and s_0 = 2 floor(s/64) = s/32, so M = M_i(s/32) <= B^C by Step 4. Then apply it in direction 1, with 2 in place of k and sig = the flip of the 2-links on a hyperplane x_2 = const: this gives Lam with twist (1,0).
In this last step Z^sig is Z^{10}(Lam) divided by the (l_1 d)-th power of the largest eigenvalue of the untwisted transfer operator, so it is at least Z^{10}(Lam)/Z^{00}(Lam) >= B^{-C} by Step 3 and Step 4 (a) (for s_1 = s). Each of the four steps replaces eps by at most B^C (eps^th + e^{-th s/2}) and multiplies the threshold by at most 15k. As eps <= 16 s^4 e^{-L^2} at the start and s >= L^3, the result is

  P^{10}(|S~ - c_X v| > C B^{-1/4}) <= exp(-c L^2) on Lam.     (5.10)

With (5.5): (1 - o(1)) exp(-c_X v - o(1)) <= Z*^{10}/Z^{10}. This and Step 3 are the first half of (5.9).
 *Second twist.* (5.10) holds as well for the box (2s, 2s, ks, 32s). Suppose that Z^{11}(Lam) >= eta' Z^{10}(Lam) for some eta' > 0. Apply Proposition 7.2 in direction 4 with 2t = 32s, to the transfer operator with the twist (1,2) in the slice, k/32 >= 2 in place of k, and sig = the flip of the 3-links on a hyperplane x_3 = const. Now s_0 = 2 floor(16s/32) = s and M = M_4(s) <= B^C by Step 4 (b). As Z^{10}(Lam), normalised by the largest eigenvalue, is >= 1, ze >= min(1, eta').
So |S~ - c_X v| <= 1 with probability >= 1/2 under P^{11} on Lam if B is large, and (5.5) gives Z^{11}(Lam) <= 2e exp(c_X v) Z*^{11}(Lam) <= 2e exp(c_X v - c B s^{-4}) by Step 2 (b). But log Z^{10}(Lam) >= (c_X + b_X) v - CL and b_X >= -CL. As B s^{-4} is much larger than v L, this contradicts the assumption for B >= B_0(eta'). []

**Step 6 (end).** By (5.9) and (5.6), log Z_+(Lam) = log((Z^{10} + Z^{11})/2) = v (c_X + log kappa(beta) - (3/2) h_0) - log det L_0(Lam) + o(1) for the boxes with k = 2m and k = 4m. The first term is a constant times the volume; it cancels in Phi_+ = 4 log Z_+(k = 2m) - log Z_+(k = 4m). What remains is Phi_G(2sm) + o(1), with thin side 2s in (2.2). []

*Checks.* The identity (5.8), the determinant v ta^2 and the uniformity in th of the sums in (a) were tested on small tori (script `work/scripts/check_thm7_level0.py`): (5.8) for one colour with random phases, W = 1 and W = 1 + alpha lap, to 10 digits.

### 5.4 Where the hypotheses come from, credit, and limits

1. *Status of the hypotheses (CITED, not checked by me).* The draft claims all of them for the public construction (OpenAI's November release), for every compact simple group: Lemma 1094 (section 631) gives (S2) and (C), with exp(-L^H) for any H and the radius L^K, K independent of P_1; Lemma 1126 gives the invariance under central gauge transformations; sections 611 and 635 give (G); section 624 gives the same bare coupling for the two cube sizes. Behind them stand sections 62 to 67, 77, 129, 611 and 621, and theorems of the release. I read these parts only once.
   So the honest status of Corollary 7.1 is: PROVED given cube data; that cube data exist along the release's trajectories is a claim of an unchecked draft.
2. *One detail.* The draft has the central invariance of phi* only in law and repairs this by a coupling on the cover. One can choose the samplers equivariant instead: let a central gauge transformation of level zero act on finer levels by si(x) = si(ancestor of x). On the links and tags that a sampler reads in a patch this finite group acts freely up to the constants, which act trivially. So one can sample on a fundamental domain and transport. Then (S1) holds as stated, and the lift to Lam^ is immediate.
3. *Credit.* The ideas are the draft's: the two-way sampling with an exactly additive log likelihood, the transfer by four bridges and a mixed difference (its Theorems 313, 316, Lemma 1113), the closing by a shift or a cut (Theorem 1118, Lemma 1128), the path of local replacements with a Gaussian trial law (Lemma 1098), the lift to a cover (Lemma 1127), and the exclusion of the second twist. Different here:
   the separation from the construction; the trace bound from monotone densities (Step 4); the symmetric rule by composition with lattice symmetries; the trial law through the tube of Section 2; (5.8) in place of a cutoff argument; one real coordinate compared by a one-dimensional quotient; and the use of Theorem 1 at the end.
4. *U(1).* For U(1) a twisted plane has no flat field, and an untwisted one has a continuum of them. Step 2 (b) fails: there is no isolated vacuum, L_0 has a kernel, and Phi_+ is not small. Step 1 makes no difference between the groups.
5. *What it does not do.* B_0 is not computed, and the thin side is small in physical units: the running coupling at the thin scale has to be weak. By Remark 3 of Section 2.3 a gap at small s is no evidence for a gap at large s. The crux is not touched.
6. *T5.* For s -> infinity, that is, for the isotropic theory, the fixed threshold 1/50 gives only the rate m_1 = log(50/13)/(m s), which tends to 0. For T5 (for all large cutoffs) it would be enough to have one m_0 > 0 and, for every s >= s_0, an m with m_0 m s >= 1.35 and limsup_j 13 Phi_+(n_j; m n_j; beta_j) < e^{-m_0 m s}; the condition m_0 m s >= 1.35 keeps Phi_+ below the threshold 1/50.
   This asks for more than T5 itself, because Phi_+ is a trace and a gap does not bound it uniformly in the cutoff. By your third test it is not progress, and I do not count it.
'''
open(p,'w').write(head+body)
print(len(head+body))
