# Two dimensions: the heavy end of the gluino road at every coupling

Status of this file: Theorem 1 is proved completely (section 3). Theorem 2 is proved for every beta > 0 with a bound for the mass that does not depend on n: for all n >= 5 and M + 2 >= W_1 (1+beta)^{12} (Theorem 2P, section 6). It is also proved, with an absolute bound for the mass, for all beta > 0 as long as n <= c (M+2)^2 (Theorem 2H, section 5) or n is not larger than about (4/3) beta log(M+2) (Theorem 2F, section 4). One absolute bound for the mass for all beta and all n at the same time is not proved (section 9).

**Note of 26 December 2026 (by the author of attack.md).** Section 7 was meant to prove one absolute bound ("Theorem 2"). It stops after 7.6 and is NOT a proof: the free layers, the renewal formula, the matrix of the low eigenvalues and the state with one unit of constant flux are missing. Do not use it. Sections 1 to 6 do not depend on it. Referees: `work_k/ref39` (sections 0 to 4) and `work_k/ref40` (sections 5 and 6), one complete reading each, both cut off before the final report by a usage limit; no step failed. One sentence was missing (the branch of the logarithm in (3.1)); it is now Remark (0) in 3.5. The words "see section 8" below for what is open mean section 9. Labels: PROVED / ARGUED / NUMERICAL / GUESS / OPEN.

## 0. Setting and notation

Torus T = Z/n_1 x Z/n_2, V = n_1 n_2 sites, 2V links, V plaquettes. G = SU(2), Haar measure dU (total mass 1), u(g) = (1/2) tr g, w(g) = e^{-beta(1-u(g))}, beta >= 0.
Gluino: lambda_x in C^2 ⊗ R^3, D_W + M = W - H, W = M + 2, kappa = 1/W,

  H = sum_{mu=1,2} [ P_{+mu} T_mu + P_{-mu} T_mu^T ],  P_{+mu} = (1-gamma_mu)/2, P_{-mu} = (1+gamma_mu)/2,  (T_mu lambda)_x = ± Ad(U_{x,mu}) lambda_{x+mu},

with the sign - on the links that cross the boundary (antiperiodic in both directions). Pf is the Pfaffian of C(W-H), normalized such that it is a polynomial in W with leading term W^{3V}.

  Z(n_1,n_2;M) = int dU prod_p w(U_p) Pf(U;M),  Z_n = Z(n,n),  Phi(n;beta,M) = 4 log Z_n - log Z_{2n}.

eta := min(1, 1/beta) (eta = 1 for beta <= 1). S(U) = sum_p (1 - u(U_p)); for a set R of plaquettes S_R(U) = sum_{p in R} (1-u(U_p)).
chi^{(m)} is the character of SU(2) of dimension m = 1,2,3,...; chi_1 = chi^{(3)} = 4u^2 - 1 is the adjoint character.
c_n(M) := n^{-2} d log Z_n(M)/dM is the condensate per site, so dPhi/dM = 4n^2 [c_n(M) - c_{2n}(M)]. **(ORD)** is the statement dPhi(n;beta,M)/dM <= 0, that is c_n(M) <= c_{2n}(M).

## 1. Results

**Theorem 1 (the heavy part of the road is free at every coupling; PROVED, section 3).** There is an absolute W_0 such that Z(n_1,n_2;M) != 0 for all beta >= 0, all n_1,n_2 >= 1 with 1/2 <= n_1/n_2 <= 2 (in particular Z_n and Z(n,2n), all n >= 1) and all complex M with |M+2| >= W_0.

**Theorem 2F ((ORD) where the flux sectors decide; PROVED, section 4).** There are absolute numbers W_1 and C_8 such that dPhi(n;beta,M)/dM < 0 for all n >= 5, all beta > 0 and all real M with

  W = M+2 >= max( W_1, exp( (x_2(beta) n^2 + C_8 n)/(2n-4) ) ),   x_2(beta) = log(I_1(beta)/I_2(beta)) <= arcsinh(2/beta).      (1.1)

So on this set of masses Phi decreases when M increases, that is, c_n(M) <= c_{2n}(M).
In words: (ORD) holds at the heavy end for all masses above an absolute number as long as n <= c beta log W (roughly n <= (4/3) beta log W for large beta). In particular the bound for M is absolute for n <= C beta, and so for beta -> infinity at fixed n. For fixed beta and large n the bound for M in (1.1) grows like exp(x_2 n/2).

**Theorem 2H ((ORD) for every beta, with a bound for the mass that grows like n^{1/2}; PROVED, section 5).** There are absolute numbers W_1 and c_H > 0 such that dPhi(n;beta,M)/dM < 0 for all n >= 5, all beta > 0 and all real M with

  W = M+2 >= max( W_1, (n/c_H)^{1/2} ).      (1.2)

Here no relation between beta and n is needed; beta -> 0 and beta -> infinity are included.

**Theorem 2P ((ORD) for every n, with a bound for the mass that depends on beta only; PROVED, section 6).** There is an absolute number W_1 such that dPhi(n;beta,M)/dM < 0 for all n >= 5, all beta > 0 and all real M with

  W = M+2 >= W_1 (1+beta)^{12}.      (1.3)

So for every fixed coupling there is a mass above which (ORD) holds for all n >= 5 at the same time; for beta in a bounded set this bound is absolute.

**Together.** (ORD), that is dPhi/dM < 0 and c_n(M) < c_{2n}(M), is proved for all n >= 5, all beta > 0 and

  W >= max( W_1, min{ (n/c_H)^{1/2}, exp( (x_2 n^2 + C_8 n)/(2n-4) ), W_1 (1+beta)^{12} } ).

**What is open.** Theorem 2 as it was asked for: one M_0 for all n >= 5 and all beta. The missing set is: weak coupling, W_1 <= W < W_1(1+beta)^{12}, together with a very large torus, n > c_H W^2 and n >~ (4/3) beta log W. There the vacuum of the ring contains many virtual gluino pairs, the flux through the torus is no longer the leading term, and the electric strings are so light that they can be longer than any fixed power of W. See section 8.

## 2. Tools

### 2.1 Lemma 1 (loop expansion of the Pfaffian)

A *walk* gamma from x of length k is a sequence of steps s_1,...,s_k in {±1,±2} (unit vectors ±e_mu) that starts at x. It is *closed* if the sum of the steps is 0 in the torus, *contractible* if the sum is 0 in Z^2, *winding* if it is closed and not contractible. A winding walk has k >= min(n_1,n_2). U_gamma in SU(2) is the product of the link variables along gamma, eps(gamma) = ±1 the product of the boundary signs.

**Lemma 1 (PROVED).** Let |kappa| < 1/2. Then W^{-3V} Pf(U;M) = exp( X(U) ),

  X(U) = sum_x sum_{gamma closed, from x} b(gamma) kappa^{|gamma|} eps(gamma) chi_1(U_gamma),  b(gamma) = - tr(P_{s_1} P_{s_2} ... P_{s_k})/(2k),

and
(a) |b(gamma)| <= 1/(2k); b(gamma) = 0 if some step is followed (cyclically) by its opposite; there are at most 4·3^{k-1} walks of length k from x with b != 0;
(b) eps(gamma) = 1 for contractible walks, eps(gamma) = (-1)^{w_1+w_2} if gamma winds w_mu times around the axis mu;
(c) contractible walks with b != 0 have even length k >= 4. For k = 4 they are the walks around plaquettes, with b = 1/32. All of them together contribute (kappa^4/4) sum_p chi_1(U_p) to X. If n_1 is not smaller than n_2, the winding walks of length n_2 around the axis 2 are straight lines (for n_1 > n_2 these are all winding walks of length n_2); all of them together contribute kappa^{n_2} sum_{lines} chi_1(P_line), one line for each of the n_1 positions.

*Proof.* The term mu of H acts as T_mu on ran P_{+mu} and as T_mu^T on ran P_{-mu}, and T_mu is a real orthogonal matrix that commutes with the spin matrices. So it is unitary, and ||H|| <= 2. Pf^2 = det(W-H) (the phase of det C is removed by the normalization), so (W^{-3V} Pf)^2 = det(1-kappa H) = exp(- sum_{k>=1} kappa^k Tr H^k/k) for |kappa| < 1/2. Both W^{-3V}Pf and exp(- sum_k kappa^k Tr H^k/(2k)) are continuous square roots of this function without zeros, and both are 1 at kappa = 0. So they agree. Tr H^k is the sum over the closed walks of the spin trace, the sign and chi_1.
(a) The P_s are orthogonal projections of rank 1. A product of them has rank <= 1 and norm <= 1, so its trace is at most 1 in modulus. P_{+mu} P_{-mu} = 0.
(b) A contractible walk crosses the boundary line of each axis the same number of times in both directions.
(c) The length is even because the sum of the steps is 0 in Z^2. A closed walk of length 2 goes back. For k = 4 without backtracking only the plaquettes are left; tr(P_1 P_2 P_{-1} P_{-2}) = tr[(1-gamma_1)(1-gamma_2)(1+gamma_1)(1+gamma_2)]/16 = -1/4 (as gamma_1 gamma_2 gamma_1 gamma_2 = -1; in 4-dimensional spin space the same trace is -1/2, see attack.md, Proposition H). So b = 1/32, and there are 8 walks for each plaquette (4 starting points, 2 orientations). For a straight line of length n_2 all P_s are equal, tr = 1, eps = -1, so b eps = 1/(2 n_2), and there are 2 n_2 walks for each line. QED

Split X into contractible and winding walks and subtract the value at U = 1 from the first part:

  X(U) = V f_0(kappa) + Vc(U) + Vw(U),      (2.1)
  f_0(kappa) = 3 sum_{gamma closed in Z^2, from 0} b(gamma) kappa^{|gamma|},
  Vc(U) = sum_x sum_{gamma contractible} b(gamma) kappa^{|gamma|} (chi_1(U_gamma) - 3),   Vw(U) = sum_x sum_{gamma winding} b(gamma) eps(gamma) kappa^{|gamma|} chi_1(U_gamma).

V f_0 does not depend on U, and f_0 does not depend on the torus. By (a) and |chi_1| <= 3, for |kappa| <= 1/12 and n_* := min(n_1,n_2)

  |Vw(U)| <= V sum_{k >= n_*} (2/k)(3|kappa|)^k <= (8/3)(V/n_*)(3|kappa|)^{n_*}.      (2.2)

### 2.2 Lemma 2 (Stokes bound: the Pfaffian is dominated by the plaquette action)

**Lemma 2 (PROVED).** (a) Let gamma be a contractible walk of length k. Then there are N <= k^2/4 plaquettes p_1,...,p_N (repetitions allowed) such that

  0 <= 3 - chi_1(U_gamma) <= 8N sum_{i=1}^N (1 - u(U_{p_i})).      (2.3)

The p_i lie in the bounding rectangle of gamma (lifted to Z^2). They depend only on the sequence of steps, up to translation by the starting point.
(b) For |kappa| <= 1/12 and all U: |Vc(U)| <= C_1 |kappa|^4 S(U) with C_1 = 2200. The same bound holds for any part of the sum over gamma, and with S_R in the place of S if only walks whose bounding rectangles lie in R are summed.

*Proof.* (a) For g in SU(2) put d(g) = ||g-1|| (operator norm on C^2). If g has the eigenvalues e^{±i t}, then d(g)^2 = 2 - 2cos t = 2(1-u(g)). d is invariant under conjugation and under g -> g^{-1}, and d(gh) <= d(g) + d(h). Moreover 3 - chi_1 = 4(1-u)(1+u) <= 8(1-u) = 4 d^2.
Lift gamma to a closed walk in Z^2 with the periodic gauge field. If a vertical step s_i is followed by a horizontal step s_{i+1}, exchange the two. The two paths of length 2 from y to y+s_i+s_{i+1} are the two halves of the boundary of one plaquette p. So U_gamma = g U_p^{±1} g^{-1} U_{gamma'}, where gamma' is the new walk, and d(U_gamma) <= d(U_p) + d(U_{gamma'}). After at most ab <= k^2/4 exchanges (a horizontal, b vertical steps, a + b = k) all horizontal steps come first. The sum of the horizontal steps is 0 and so is that of the vertical ones, so the last walk is a closed walk on a line followed by a closed walk on a line, and its holonomy is 1. Hence d(U_gamma) <= sum_i d(U_{p_i}), and
3 - chi_1(U_gamma) <= 4 (sum_i d(U_{p_i}))^2 <= 4N sum_i d(U_{p_i})^2 = 8N sum_i (1-u(U_{p_i})).
The exchanges do not change the order of the horizontal steps among themselves, nor that of the vertical ones. So all corners of all intermediate walks have first coordinates that occur in gamma and second coordinates that occur in gamma. Hence all p_i lie in the bounding rectangle.
(b) For a fixed sequence of steps the plaquette p_i runs once through all plaquettes of the torus when the starting point x does. So the sum over x of the right side of (2.3) is 8N·N·S(U). With Lemma 1(a), |Vc(U)| <= S(U) sum_{k>=4, even} (1/(2k)) 4·3^{k-1} |kappa|^k · 8 (k^2/4)^2 = S(U) sum_{k even >= 4} k^3 3^{k-1} |kappa|^k. The first term is 1728 |kappa|^4; the ratio of consecutive terms is at most (6/4)^3·9|kappa|^2 <= 0.211. The sum is at most 2191 |kappa|^4. QED

*Remark.* This is the point where the size of beta drops out: for large beta the field strength is small, and the gluino feels it only through a small multiple of the action itself, whatever the gauge field is. The bound holds in any dimension.

### 2.3 Lemma 3 (pure theory: the numbers a_m)

For beta > 0 let I_m be the modified Bessel functions and

  a_m = a_m(beta) = e^{-beta} (2/beta) I_m(beta),  x_m = x_m(beta) = log(a_1/a_m) = log(I_1(beta)/I_m(beta)),  m = 1,2,3,...

For beta = 0: a_1 = 1, a_m = 0 and x_m = infinity for m >= 2. Then w(g) = sum_m m a_m chi^{(m)}(g), that is, a_m = (1/m) int w chi^{(m)} dg: with u = cos t, chi^{(m)} = sin(mt)/sin t and dg = (2/pi) sin^2 t dt, int e^{beta cos t} chi^{(m)} dg = I_{m-1} - I_{m+1} = (2m/beta) I_m.

**Lemma 3 (PROVED).** Let beta > 0.
(a) 0 = x_1 < x_2 < x_3 < ..., and x_{m+1} - x_m increases with m. So x_m >= (m-1) x_2.
(b) Every x_m, m >= 2, decreases when beta grows.
(c) x_2 >= arcsinh(3/(2 beta)) >= 1.19 eta.
(d) <1-u> := int (1-u) w dg / int w dg = -d log a_1/d beta = 1 - I_2/I_1 satisfies 0 < <1-u> <= min(1, 3/(2 beta)).
(e) If A > 0 and q := e^{-x_2 A} <= 1/8, then sum_{m>=2} m^2 e^{-x_m A} <= 6q.

*Proof.* Put rho_m = I_{m+1}/I_m and r_m = I_m'/I_m. From I_m' = I_{m+1} + (m/beta) I_m, I_{m+1}' = I_m - ((m+1)/beta) I_{m+1} and Bessel's equation,

  rho_m' = 1 - (2m+1) rho_m/beta - rho_m^2,   r_m' = 1 + m^2/beta^2 - r_m/beta - r_m^2,

and rho_m ~ beta/(2m+2), r_m ~ m/beta for beta -> 0. All statements follow from the same argument: if a differentiable function D(beta) is positive for small beta and D' > 0 at every zero of D, then D > 0 for all beta.
(a) D = 1 - rho_m: at a zero D' = (2m+1)/beta > 0. So I_{m+1} < I_m. D = rho_m - rho_{m+1}: at a zero, D' = 2 rho_m/beta > 0. So rho_m decreases with m, and x_{m+1} - x_m = -log rho_m increases.
(b) D = r_{m+1} - r_m: at a zero D' = (2m+1)/beta^2 > 0. So r_m increases with m, and dx_m/dbeta = r_1 - r_m < 0.
(c) Let y = y(beta) > 0 be the root of y^2 + 3y/beta - 1 = 0, y = beta/(3/2 + (9/4+beta^2)^{1/2}). It increases with beta, and y ~ beta/3 for small beta. D = y - rho_1: at a zero rho_1' = 0, so D' = y' > 0. So I_2/I_1 < y, and x_2 > log(1/y) = arcsinh(3/(2 beta)). arcsinh is increasing and concave on [0,infinity) and arcsinh(3/2) = 1.1947...; so x_2 >= 1.19 for beta <= 1 and x_2 >= (3/(2 beta))·(1.1947/1.5) >= 1.19/beta for beta >= 1.
(d) int w chi^{(2)} dg = 2 a_2 and chi^{(2)} = 2u, so <u> = a_2/a_1 = rho_1 > 0. D = rho_1 - z with z = 1 - 3/(2 beta) is positive for small beta, and at a zero rho_1' = 1 - 3z/beta - z^2 = 9/(4 beta^2), z' = 3/(2 beta^2), so D' > 0. Hence rho_1 > 1 - 3/(2 beta).
(e) By (a) the sum is at most sum_{j>=1} (j+1)^2 q^j <= 4q sum_{j>=0} (9q/4)^j <= 4q/(1-9/32) < 6q, because (j+1)^2 <= 4 (9/4)^{j-1} for j >= 1. QED

### 2.4 Lemma 4 (gluing)

For a set P of plaquettes let P also denote the closed region; "links of P" are the links in the boundary of at least one plaquette of P. Two plaquettes are neighbours if they have a common link. For a class function f put f^(m) = (1/m) int f(g) chi^{(m)}(g) dg. All class functions below are smooth, so all sums over m converge absolutely.

**Lemma 4 (PROVED).** (a) *Independence.* Let P be a set of plaquettes that is not the whole torus, and f_p >= 0 (or integrable) functions on SU(2). Then int dU prod_{p in P} f_p(U_p) = prod_{p in P} int f_p(g) dg.
(b) *Torus.* For class functions f_p, int dU prod_{p in T} f_p(U_p) = sum_{m>=1} prod_p f_p^(m). In particular the partition function of the pure theory is sum_m a_m^V.
(c) *Regions.* Let n_1,n_2 >= 3, let R be a non-empty set of plaquettes that is connected through links, and let L(R) be the set of the links both of whose plaquettes are in R. Then

  int prod_{l in L(R)} dU_l prod_{p in R} w(U_p) = a_1^{|R|} (1 + T_R),   |T_R| <= sum_{m>=2} m^2 e^{-x_m |R|},

where T_R depends only on the links of R that are not in L(R).

*Proof.* (a) The torus is connected through links, so there is a link l that belongs to a plaquette p_1 in P and to a plaquette that is not in P. l is in no other plaquette of P. Integrate over U_l first: int dU_l f_{p_1}(U_{p_1}) = int f_{p_1}(g) dg, by the invariance of the Haar measure (and under g -> g^{-1}). Go on with P without p_1.
(b), (c) use int dU chi^{(m)}(AU) chi^{(m')}(U^{-1}B) = delta_{mm'} chi^{(m)}(AB)/m.
(c) Let p_1, p_2, ..., p_{|R|} be an ordering of R such that every p_{j+1} has a common link l_j with one of p_1,...,p_j. Integrate over l_1, l_2, ... in this order. After the step j the integrand is sum_m m a_m^{j+1} chi^{(m)}(word_{j+1}) times the weights of p_{j+2}, ..., where word_{j+1} is a product of link variables and their inverses, the boundary word of the polygon that arises when p_1,...,p_{j+1} are glued along l_1,...,l_j only. Indeed l_j is in the boundary of exactly two plaquettes, p_{j+1} and one of the earlier ones. So U_{l_j} occurs once in word_j and once, inverted, in the boundary word of p_{j+1}, and the formula above gives m a_m^j · m a_m / m = m a_m^{j+1}. After |R|-1 steps the integrand is sum_m m a_m^{|R|} chi^{(m)}(word). The remaining integrals over links in L(R) are averages with respect to Haar measures, and |chi^{(m)}| <= m. So the term m is at most m^2 a_m^{|R|} in modulus, and for m = 1 it is exactly a_1^{|R|}.
(b) Cut the torus open to the rectangle with sides n_1 and n_2 and glue its plaquettes row by row, each row from left to right, with prod f_p^(m) in the place of a_m^{j}. When a new plaquette has two common links with the polygon that is there already, these two links are neighbours in the boundary; after the integration over one of them the variable U of the other one occurs as U U^{-1} in the word and drops out. So the result is sum_m m prod_p f_p^(m) chi^{(m)}(A B A^{-1} B^{-1}), where A, B are the products of the links along the two sides; they are independent and Haar distributed. int dA dB chi^{(m)}(ABA^{-1}B^{-1}) = int dA chi^{(m)}(A) chi^{(m)}(A^{-1})/m = 1/m. QED

### 2.5 Lemma 5 (exponential moments of the plaquette action)

For a set P of plaquettes let dmu_P = prod_{p in P} (w(U_p)/a_1) prod_{links l of P} dU_l.

**Lemma 5 (PROVED).** Let 0 <= s_p <= 1/(2 eta) for all p.
(a) If P is not the whole torus, dmu_P is a probability measure and int dmu_P exp(sum_{p in P} s_p(1-u(U_p))) <= exp(3 eta sum_{p in P} s_p).
(b) If P = T, the same integral is at most (1 + sum_{m>=2} e^{-x_m(beta_1) V}) exp(3 eta sum_p s_p), beta_1 := max(beta,1). By Lemma 3(c),(e) the first factor is at most 2 if 1.19 eta V >= log 8.
(c) Let <...> be the expectation of the pure theory on the torus T (any n_1,n_2 >= 1). Then <e^{sS}> <= e^{3 eta s V} for 0 <= s <= 1/(2 eta).

*Proof.* (a) By Lemma 4(a) it is enough to bound one factor, E(s) = int (w/a_1) e^{s(1-u)} dg = a_1(beta-s)/a_1(beta). If beta >= 1, then s <= beta/2, and by Lemma 3(d) log E(s) = int_0^s <1-u>_{beta-s'} ds' <= s·3/(2·beta/2) = 3 eta s. If beta < 1, then 1-u <= 2 gives E(s) <= e^{2s} <= e^{3 eta s}.
(b) By Lemma 4(b) the integral is sum_m prod_p [a_m(beta-s_p)/a_1(beta)], where a_m(beta') = (1/m) int e^{-beta'(1-u)} chi^{(m)} dg for all real beta'. The substitution g -> -g shows |a_m(beta')| = a_1(beta') e^{-x_m(|beta'|)} for beta' < 0. Here |beta-s_p| <= beta_1, so by Lemma 3(b) |a_m(beta-s_p)| <= a_1(beta-s_p) e^{-x_m(beta_1)}. The factors a_1(beta-s_p)/a_1(beta) were bounded in (a).
(c) If beta < 1, then S <= 2V gives e^{2sV}. If beta >= 1, then <e^{sS}> = sum_m a_m(beta-s)^V/sum_m a_m(beta)^V, beta-s >= beta/2 > 0, and a_m(beta-s) = a_1(beta-s) e^{-x_m(beta-s)} <= a_1(beta-s) e^{-x_m(beta)}. So the quotient is at most (a_1(beta-s)/a_1(beta))^V <= e^{3 eta s V}. QED


## 3. Proof of Theorem 1

**Theorem 1 (PROVED).** There is an absolute number W_0 with the following property. Let beta >= 0, let n_1, n_2 >= 1 be integers with 1/2 <= n_1/n_2 <= 2, and let M be complex with |M+2| >= W_0. Then Z(n_1,n_2;M) != 0. In particular Z_n(M) != 0 for all n >= 1. More precisely, with f_0 from (2.1), V = n_1n_2, n_* = min(n_1,n_2) and the partition function Z^{YM} = sum_m a_m^V of the pure theory,

  Z(n_1,n_2;M) = W^{3V} e^{V f_0(kappa)} Z^{YM} e^{E},   |E| <= C [ eta |kappa|^4 V + n_* (3|kappa|)^{n_*} ],      (3.1)

with an absolute constant C.

W_0 comes out as an absolute number of the order 10^{12} (from l >= 1500 below); I made no attempt to get a good value. By (2.1),

  Z(n_1,n_2;M) = W^{3V} e^{V f_0(kappa)} int dU prod_p w(U_p) e^{Vc(U)+Vw(U)}.      (3.2)

*Idea.* If eta |kappa|^4 V is small, then by Lemma 2 the exponent Vc is small in the mean, uniformly in beta, and nothing has to be shown. If it is not small, the torus is cut into blocks with |block| ~ c/(eta|kappa|^4) plaquettes. Inside one block and between neighbouring blocks Vc is still small. On the other hand the area of a block is huge on the scale 1/x_2 of the area law, x_2|block| >= c|W|^4. So all sectors m >= 2 (electric flux through the block) are suppressed by e^{-c|W|^4}, and there is a convergent expansion around the one sector m = 1, in which the plaquettes are independent.

### 3.1 Regime I: 3 C_1 eta |kappa|^4 V <= 0.4

Let |kappa| <= 1/80. Divide (3.2) by Z^{YM}: the quotient is the expectation <e^{Vc+Vw}> in the pure theory. By Lemma 2(b), (2.2) and Lemma 5(c) (with s = C_1|kappa|^4 <= 1/2 <= 1/(2 eta))

  |<e^{Vc+Vw}> - 1| <= <e^{|Vc|+|Vw|}> - 1 <= e^y - 1,  y = 3 C_1 eta |kappa|^4 V + (8/3)(V/n_*)(3|kappa|)^{n_*}.

V/n_* <= 2 n_*, and j q^j <= q for q <= 1/2, so the second term of y is at most 16|kappa| <= 0.2. So y <= 0.6, e^y - 1 <= 0.83 < 1, and Z != 0. Moreover |E| = |log <e^{Vc+Vw}>| <= C y. This is (3.1).

### 3.2 Regime II: 3 C_1 eta |kappa|^4 V > 0.4. Blocks and bonds

*Constants.* delta_3 := 5·10^{-5}, c_2 := delta_3^8/(216 C_1),

  l := integer part of (c_2/(eta|kappa|^4))^{1/2},   nu := (3|kappa|)^{l/72}.

As eta <= 1, l >= c_2^{1/2}|W|^2 - 1. So for |W| >= W_0, W_0 absolute, we have |kappa| <= 1/80, l >= 1500, nu <= delta_3^2, and, since eta l^2 >= (1/4) c_2 |W|^4, also 6 e^{-1.19 eta l^2} <= delta_3 and 1.19 eta l^2 >= log 8. From now on |W| >= W_0. In regime II, V > 0.4/(3C_1 eta|kappa|^4) >= (0.4/(3 C_1 c_2)) l^2 >= 200 l^2, so n_* >= (V/2)^{1/2} >= 10 l.

*Blocks.* Divide each axis into intervals whose lengths are between l and 2l-1. (N_mu := integer part of n_mu/l >= 10 intervals; the remainder, less than l, is distributed over them.) This cuts the torus into N_1 x N_2 rectangles of plaquettes, the *blocks*. A block has at least l^2 and fewer than 4l^2 plaquettes. Two different blocks *touch* if they have a common point (so every block touches 8 others); they are *neighbours* if they have a common side. A set of blocks is *connected* if it is connected with respect to touching, and *link-connected* if it is connected with respect to the relation "neighbours". |Y| denotes the number of blocks of a set Y of blocks. The number of connected sets of j blocks that contain a given block is at most (8e)^j <= 22^j.

*Bonds.* Vc + Vw is a sum over walks. Divide it as follows.
- *Short walks:* length < l. They are contractible, and their bounding rectangles have sides < l/2. So the plaquettes of the bounding rectangle lie in a set Y(gamma) of blocks that is a 1x1, 1x2, 2x1 or 2x2 array. For such an array Y let V_{s,Y} be the sum of the terms of Vc with short gamma and Y(gamma) = Y. By Lemma 2(b)

  |V_{s,Y}(U)| <= C_1|kappa|^4 S_Y(U).      (3.3)

- *Long walks:* length k >= l, contractible or winding. Let Y(gamma) be the set of the blocks that contain a plaquette with a link of gamma in its boundary. It is connected, because two consecutive links have a common site. Cut gamma into at most 2k/l pieces of at most l steps. The plaquettes at the links of one piece lie in l+2 consecutive columns and l+2 consecutive rows, and these meet at most 3 x 3 blocks. So |Y(gamma)| <= 18k/l. Let V_{l,Y} be the sum of the terms with long gamma and Y(gamma) = Y. Each term is at most (1/(2k))|kappa|^k·4. There are fewer than 4l^2|Y| sites at the blocks of Y, so with K := max(l, l|Y|/18) >= l/2 + l|Y|/36 and q := 3|kappa| < 1/2

  |V_{l,Y}(U)| <= 4l^2|Y| sum_{k>=K} (8/(3k)) q^k <= 22 l|Y| q^{l/2} q^{l|Y|/36} <= (1/2) nu^{|Y|}.      (3.4)

  (In the last step |Y| q^{l|Y|/72} <= 72/(e l log 2) and 22·39·q^{l/2} <= 1/2.)

A *bond* a is a pair (s,Y) or (l,Y) as above; Y_a := Y. So Vc + Vw = sum_a V_a, and V_a depends only on the links of Y_a. Put g_a := e^{V_a} - 1. Then

  e^{Vc+Vw} = prod_a (1+g_a) = sum_G prod_{a in G} g_a,      (3.5)

the sum over all sets G of bonds. For a set G let P_1,...,P_r be the connected components of the union of the sets Y_a, a in G. Every Y_a lies in one of them, and different P_i do not touch. For a connected set P of blocks put

  F_P(U) := sum over the sets G of bonds with union of the Y_a (a in G) equal to P of prod_{a in G} g_a(U).

F_P depends only on the links of P, and

  e^{Vc+Vw} = sum_{ {P_1,...,P_r} } F_{P_1} ... F_{P_r},      (3.6)

the sum over all sets (r >= 0) of connected sets of blocks that pairwise do not touch.

### 3.3 Regime II: the size of F_P

**Lemma 6 (PROVED).** For every connected P: int dmu_P |F_P| <= 2 e^{2|P|} delta_3^{|P|}.

*Proof.* Put eps := C_1|kappa|^4, a_* := 4 eta l^2 and eps_2 := eps a_* <= 4 C_1 c_2 = delta_3^8/54, and let delta := 1/54.
For a short bond let y = S_Y/a_*. By (3.3) and x <= e^x, |g_a| <= |V_a|e^{|V_a|} <= eps_2 y e^{eps_2 y} <= (eps_2/delta) e^{delta y + eps_2 y} <= 54 eps_2 e^{2 delta y}. A block lies in 9 of the arrays Y (1+2+2+4). So for every G with union P

  prod_{short a in G} |g_a| <= (54 eps_2)^{number of short a in G} exp((18 delta/a_*) S_P(U)).

18 delta/a_* = 1/(12 eta l^2) <= 1/(2 eta). By Lemma 5(a), and by 5(b) if P = T, the integral of the exponential is at most 2 exp(3 eta·(18 delta/a_*)·4 l^2|P|) = 2 e^{|P|}. (For P = T use eta V >= eta l^2.) For a long bond |g_a| <= 2|V_a| <= nu^{|Y_a|}. Put t_a := 54 eps_2 for short and t_a := nu^{|Y_a|} for long bonds. As |Y_a| <= 4 for short bonds, t_a <= delta_3^{2|Y_a|} in both cases. For every G with union P the sum of the |Y_a| is at least |P|. So

  int dmu_P |F_P| <= 2 e^{|P|} sum_G prod_{a in G} t_a <= 2 e^{|P|} delta_3^{|P|} sum_G prod_{a in G} delta_3^{|Y_a|} <= 2 e^{|P|} delta_3^{|P|} exp( sum_{a: Y_a subset P} delta_3^{|Y_a|} ).

The last exponent is at most |P|·2·sum_{j>=1} (22 delta_3)^j <= |P|. QED

### 3.4 Regime II: the other sectors, and polymers

Insert (3.6) in (3.2). Fix P_1,...,P_r and let R_1,R_2,... be the link-connected components of the complement of their union. Every link is either a link of exactly one P_i, or it lies in the interior of exactly one R_j (that is, in L(R_j) in the sense of Lemma 4(c)): a link between R_j and R_k, j != k, would make them neighbours, and P_i and P_k have no common link, because they do not touch. Integrate over the interior links of the R_j. By Lemma 4(c)

  int dU prod_p w(U_p) prod_i F_{P_i} = a_1^V int prod_i dmu_{P_i} F_{P_i} prod_j (1 + T_{R_j}),      (3.7)

and, because R_j has at least l^2|R_j| plaquettes (|R_j| the number of blocks), by Lemma 3(c),(e)

  |T_{R_j}| <= 6 e^{-x_2 l^2 |R_j|} <= delta_3^{|R_j|}.      (3.8)

T_{R_j} depends only on the links in the boundary of R_j. They are links of those P_i that are neighbours of R_j. (For r = 0 there is one region, R = T, and T_R = sum_{m>=2} (a_m/a_1)^V by Lemma 4(b); (3.8) holds for it too.)

*Polymers.* A polymer q is a pair (P_q,R_q) of disjoint sets of blocks, not both empty, such that
(i) every link-connected component of R_q is a link-connected component of the complement of P_q;
(ii) the graph whose vertices are the connected components of P_q and the link-connected components of R_q, with an edge if a component of P_q is a neighbour of a component of R_q, is connected.
supp q := P_q ∪ R_q, |q| := |supp q|. (If P_q is empty, then R_q = T.) Its activity is

  zeta(q) := int prod_{P component of P_q} dmu_P F_P prod_{R component of R_q} T_R.      (3.9)

(ii) implies that supp q is connected. Two polymers are *compatible* if their supports do not intersect and do not touch.

**Lemma 7 (PROVED).** int dU prod_p w(U_p) e^{Vc+Vw} = a_1^V Xi, Xi = sum prod_k zeta(q_k), the sum over all sets {q_1,...,q_s}, s >= 0, of pairwise compatible polymers.

*Proof.* Expand prod_j (1+T_{R_j}) in (3.7). The left side becomes a_1^V times a sum over *configurations*: a set {P_i} as above and a subset 𝓡 of the set of the regions R_j. For a configuration consider the graph on the P_i and the elements of 𝓡 with an edge between neighbours. Its connected components define pairs q_1,...,q_s. The integral factorizes over them, since different P_i have no common links and T_R depends only on links of the P_i that are neighbours of R. It gives prod zeta(q_k). It remains to see that this is a bijection between configurations and sets of pairwise compatible polymers.
*The q_k are polymers.* (ii) is clear. (i): a region R in q_k is link-connected, and all blocks outside R that are neighbours of a block of R lie in some P_i, which then belongs to q_k. So R is a component of the complement of P_{q_k}.
*They are compatible.* Let two blocks b in supp q_k and b' in supp q_{k'}, k != k', touch or coincide. Coincidence is impossible, because the P_i and R_j are pairwise disjoint. If b, b' lie in P_i and P_{i'}, then i = i', contradiction. Let b be in a region R. If b and b' are neighbours, then b' is in R or in a P_i that is a neighbour of R, contradiction. If they have only a corner in common, let c, c' be the two other blocks at this corner; both are neighbours of b and of b'. If c belongs to no P_i, then c is in R, and b' is a neighbour of c in R, contradiction as before. So c is in some P_i, which is a neighbour of R and hence in q_k. If b' is in some P_{i'}, then i' = i, since b' and c touch; contradiction. If b' is in a region R', then P_i is a neighbour of R', so R' is in q_k; contradiction.
*Conversely* let {q_k} be a set of pairwise compatible polymers. The components of all P_{q_k} pairwise do not touch. A component R of R_{q_k} is link-connected, all its neighbours are in P_{q_k}, and it does not meet P_{q_{k'}}. So it is a link-connected component of the complement of the union of all P_{q_k}. So we have a configuration, and its graph has the components q_k. QED

### 3.5 End of the proof

By Lemma 6 and (3.8), |zeta(q)| <= prod_P (2e^2 delta_3)^{|P|} prod_R delta_3^{|R|} <= (2e^2 delta_3)^{|q|}. There are at most 2^j polymers with a given support of j blocks. A polymer that is not compatible with q contains one of the at most 9|q| blocks that touch or lie in supp q. So

  sum_{q' not compatible with q} |zeta(q')| e^{|q'|} <= 9|q| sum_{j>=1} (22·2·e·2e^2 delta_3)^j <= 9|q|·0.1 < |q|,

because 88 e^3 delta_3 = 0.0884. This is the criterion of Kotecky and Preiss (CMP 103 (1986) 491). It gives Xi != 0 and |log Xi| <= sum_q |zeta(q)| e^{|q|} <= 0.1 N_1N_2 <= 0.1 V/l^2 <= C eta|kappa|^4 V. Hence Z != 0. In (3.1) one has e^E = a_1^V Xi/Z^{YM}, and Z^{YM}/a_1^V = 1 + O(e^{-x_2V}) lies between 1 and 2, while eta|kappa|^4V > 0.4/(3C_1). So (3.1) holds in regime II, too. QED (Theorem 1)

*Remarks.* (0) *The branch of the logarithm (added after `work_k/ref39`, P1).* The proof above works at one fixed kappa, so it gives (3.1) for some value of the logarithm, that is, E modulo 2 pi i. Below E is used as an analytic function of kappa. This is allowed: e^E = 𝒵(kappa)/𝒵(0), with the function 𝒵 of (3.2) without the factors in front, is analytic and has no zeros in |kappa| < 1/W_0. Let E be its analytic logarithm with E(0) = 0. The bound for Re E does not depend on the branch. So by the inequality of Borel and Caratheodory in the disc of radius 2|kappa| < 1/W_0 one has |E(kappa)| <= 2 max_{|kappa'| = 2|kappa|} Re E(kappa') <= 2C[16 eta|kappa|^4V + n_*(6|kappa|)^{n_*}]. So (3.1) holds for the analytic branch, for |kappa| < 1/(2W_0), with 6 in the place of 3 and another C.
(1) beta = 0 is included (eta = 1, x_m = infinity for m >= 2).
(2) By (3.1) the functions V^{-1} [ log(W^{-3V} Z_n(M)) - log Z^{YM} ] are analytic in |kappa| < 1/W_0 and bounded uniformly in beta and n for |kappa| <= 1/(2W_0) (Remark (0)). So all their derivatives with respect to kappa are bounded uniformly in beta and n on |kappa| <= 1/(4W_0) (Cauchy).
(3) What two dimensions give is only Lemma 4: in the sector m = 1 the plaquettes are independent, and the other sectors have a strict area law at every coupling. Lemma 2 holds in every dimension.

## 4. Theorem 2, first part: the range where the flux sectors decide

From now on W is real and positive, kappa = 1/W, L := log W; complex values kappa' of the hopping parameter occur in estimates. theta := eta n^2. C, c denote absolute positive constants, not always the same.

### 4.1 Statement and reduction

**Theorem 2F (PROVED).** There are absolute numbers W_1 and C_8 such that dPhi(n;beta,M)/dM < 0 for all n >= 5, all beta > 0 and all real M with

  W = M+2 >= max( W_1, exp( (x_2(beta) n^2 + C_8 n)/(2n-4) ) ).      (4.1)

Here x_2(beta) = log(I_1(beta)/I_2(beta)) lies between arcsinh(3/(2beta)) and arcsinh(2/beta) (Lemma 8), so x_2 = 3/(2 beta) + O(beta^{-2}) for large beta. So for n <= c beta the bound for M is an absolute number, for every c > 0; in particular it is absolute for beta -> infinity at fixed n. For n/beta large (4.1) says roughly n <= (4/3) beta log W.

Put (with the normalized product weight; the integral is over all links of the torus A)

  𝒵_A(kappa) := int dU prod_p (w(U_p)/a_1) e^{Vc+Vw},  A = n x n or 2n x 2n, V_A = n^2 or 4n^2.

By (3.2) and because 4·n^2 = (2n)^2, the factors W^{3V}, e^{V f_0}, a_1^V cancel:

  Phi = 4 log 𝒵_n - log 𝒵_{2n},   and  dPhi/dM = - kappa · (kappa dPhi/dkappa).      (4.2)

So the claim is kappa dPhi/dkappa > 0. By Theorem 1, 𝒵_A is analytic and has no zeros in |kappa'| < 1/W_0, 𝒵_A(0) = sum_m e^{-x_m V_A}, and |log 𝒵_A(kappa') - log 𝒵_A(0)| <= C n^2 there (for |kappa'| <= 1/(2W_0), Remark (0) in 3.5).

*Idea.* The coefficients of kappa^k with k < 2n in log 𝒵_A can be computed exactly sector by sector, because sets of walks with total length < 2n are either contractible or contain exactly one winding walk, and the latter do not contribute in the sector m = 1. The rest of the series is at most n^2 (C kappa)^{2n} by Theorem 1. In the sectors the derivative of Phi is 4n^2 times the difference of the means of kappa dF_m/dkappa, which increases with m, in the distributions e^{-n^2(...)} and e^{-4n^2(...)}; this is positive by Chebyshev's inequality, as in Proposition Q.

### 4.2 More facts about the pure theory

Let h_m := <chi_1(U_p)>_m = (1/(m a_m)) int w chi_1 chi^{(m)} dg. By attack.md, Proposition Q, with rho_m = I_{m+1}/I_m, h_{m+1} - h_m = 8(m-1)/beta^2 + (12/beta)(rho_m - rho_{m+1}).

**Lemma 8 (PROVED).** Let beta > 0, m > m' >= 1.
(a) arcsinh((2m+1)/(2 beta)) <= x_{m+1} - x_m <= arcsinh((m+1)/beta).
(b) If beta >= 1, x_m - x_{m'} <= (m^2 - m'^2) eta.
(c) h_m - h_{m'} >= (1/6)(m^2 - m'^2) eta^2.
(d) For g in SU(2) let Y_m(g) := chi^{(m)}(g)/m. Then |Y_m| <= 1 and |Y_m(g) - Y_{m'}(g)| <= (m^2 - m'^2) d(g)^2.
(e) For 0 < lambda <= 1 and N > 0: sum_{m>=1} e^{-lambda x_m N} <= (1 + 1/lambda) sum_{m>=1} e^{-x_m N}.

*Proof.* (a) As in Lemma 3 with rho_m' = 1 - (2m+1)rho_m/beta - rho_m^2. Lower bound: let y be the positive root of y^2 + (2m+1)y/beta - 1 = 0, y = exp(-arcsinh((2m+1)/(2beta))). D = y - rho_m is positive for small beta, and at a zero of D rho_m' = 0 < y'. So rho_m < y. Upper bound: let y = exp(-arcsinh q), q = (m+1)/beta, the root of y^2 + 2qy - 1 = 0. D = rho_m - y: for small beta rho_m = (1/(2q))(1 - beta^2/(4(m+1)(m+2)) + ...) and y = (1/(2q))(1 - beta^2/(4(m+1)^2) + ...), so D > 0; at a zero of D rho_m' = 2qy - (2m+1)y/beta = y/beta, while y' = (y/beta) q/(1+q^2)^{1/2} < y/beta. So rho_m > y.
(b) arcsinh q <= q, and sum_{k=m'}^{m-1} (k+1) <= sum (2k+1) = m^2 - m'^2.
(c) It is enough to show h_{m+1} - h_m >= (1/6)(2m+1) eta^2. rho_m > rho_{m+1} by Lemma 3. For m >= 2, 8(m-1) >= (8/5)(2m+1) and 1/beta >= eta. For m = 1 use (a): with q = 1/beta, rho_1 - rho_2 >= [(1+4q^2)^{1/2} - 2q] - [(1+6.25q^2)^{1/2} - 2.5q] = (q/2)(1 - 4.5q/s), s := (1+6.25q^2)^{1/2} + (1+4q^2)^{1/2}. So h_2 - h_1 >= 6q^2(1 - 4.5 q/s). q/s increases with q; so for q <= 1 this is at least 6q^2 (1 - 4.5/4.928) >= 0.52 q^2 >= eta^2/2. For q >= 1, s - 4.5q >= 1/(5q + 1/(5q)) + 1/(4q+1/(4q)) >= 0.42/q and s <= 4.5q + 0.45/q <= 4.95q, so h_2 - h_1 >= 6q^2·0.42/(4.95q^2) >= 1/2 = eta^2/2.
(d) Let g have the eigenvalues e^{±it}, 0 <= t <= pi, d = 2 sin(t/2). Y_m = sin(mt)/(m sin t) is a mean of cosines, so |Y_m| <= 1. If t > pi/2, then d^2 >= 2 >= |Y_m - Y_{m'}|. If t <= pi/2, put Y_mu = sin(mu t)/(mu sin t) for real mu >= 1; |dY_mu/dmu| = |mu t cos(mu t) - sin(mu t)|/(mu^2 sin t) <= (mu t)^3/(3 mu^2 (2t/pi)) = (pi/6) mu t^2. So |Y_m - Y_{m'}| <= (pi/12)(m^2-m'^2)t^2, and t <= d/0.9 there.
(e) Extend x to real m >= 1 linearly between the integers. It stays convex with x_1 = 0, so lambda x_m >= x_{1+lambda(m-1)}. As x is increasing, sum_m e^{-x(1+lambda(m-1))N} <= sum over the integers m'' >= 1 of (1 + 1/lambda) e^{-x_{m''}N}: at most 1 + 1/lambda of the points 1+lambda(m-1) lie in [m'',m''+1). QED

### 4.3 Gluing with rectangles and strips

E_P denotes the expectation with respect to dmu_P (P a closed region, not the whole torus). A *rectangle* 𝖱 of size a x b, 1 <= a <= n_1 - 1, 1 <= b <= n_2 - 1, is a set of ab plaquettes with its (a+1)(b+1) sites; U_{∂𝖱} is the holonomy of its boundary. A *vertical strip* P of width a, 0 <= a <= n_1 - 1, consists of the sites of a+1 consecutive columns, the vertical links in them and the horizontal links and the a n_2 plaquettes between them; b_-, b_+ are its left and right boundary lines (b_- = b_+ for a = 0), U_{b±} their holonomies, starting in a fixed row. Horizontal strips are defined in the same way.

**Lemma 9 (PROVED).** Let F, F_i, F_P be continuous gauge invariant functions of the links of a rectangle 𝖱, of pairwise disjoint rectangles 𝖱_i, and of a strip P that is disjoint from the 𝖱_i. Put

  <F>_m := e^{x_m ab} E_𝖱[ F Y_m(U_{∂𝖱}) ],   <F_P>_m := e^{x_m |P|} E_P[ F_P chi^{(m)}(U_{b-}) chi^{(m)}(U_{b+}) ].

(<1>_m = 1 for a rectangle.) With dmu_T the product of the w/a_1 and the Haar measures of the whole torus,

  int dmu_T prod_i F_i = sum_m e^{-x_m V} prod_i <F_i>_m,   int dmu_T F_P prod_i F_i = sum_m e^{-x_m V} <F_P>_m prod_i <F_i>_m.      (4.3)

Moreover, for a straight line (a = 0), <chi_1(U_b)>_m = 1 for m >= 2 and = 0 for m = 1.

*Proof.* Integrate over the links inside 𝖱_i. The result f_i is invariant under gauge transformations of the boundary links, so it is a class function of U_{∂𝖱_i}, and (1/m) int f_i chi^{(m)} dg = E[F_i Y_m] = e^{-x_m ab}<F_i>_m, because U_{∂𝖱_i} is Haar distributed for the product of the Haar measures. Both sides of (4.3) are continuous in the f_i in L^2 (the closed rectangles have no common links; the complement contains plaquettes, so sum_m e^{-x_m(...)} converges). So it is enough to take f_i = m_i chi^{(m_i)}. This f_i is what one gets by integrating prod_{p in 𝖱_i} m_i chi^{(m_i)}(U_p) over the links inside 𝖱_i (gluing as in Lemma 4(b)). So the first formula follows from Lemma 4(b) with f_p = w/a_1 outside and f_p = m_i chi^{(m_i)} in 𝖱_i. (<1>_m = 1 is the same calculation: f = sum_m m e^{-x_m ab} chi^{(m)}.)
With a strip, replace the f_i in the same way. Cut the complement of P, an annulus, along a horizontal line of links, and glue its plaquettes to a rectangle. This gives sum_m m c_m chi^{(m)}(h U_{b+}^{±1} h^{-1} U_{b-}^{∓1}), c_m = prod_{p not in P} f_p^(m), h = the product of the links of the cut, which is Haar distributed. The integral over h is sum_m c_m chi^{(m)}(U_{b+}) chi^{(m)}(U_{b-}).
For a = 0, <chi_1(U_b)>_m = int chi_1 (chi^{(m)})^2 dg = the multiplicity of chi^{(m)} in chi_1 chi^{(m)}. QED

### 4.4 The Taylor coefficients below the order 2n

Let A be one of the two tori. For a walk with b(gamma) != 0 put v_gamma(U) := b(gamma)(chi_1(U_gamma) - 3) if it is contractible, v_gamma(U) := b(gamma) eps(gamma) chi_1(U_gamma) if it is winding. For a finite multiset Gamma of walks (gamma occurs j_gamma times) put l(Gamma) := sum_gamma j_gamma|gamma|, F_Gamma := prod_gamma v_gamma^{j_gamma}/j_gamma!. For small kappa', e^{Vc+Vw} = sum_Gamma kappa'^{l(Gamma)} F_Gamma, absolutely convergent.

*Closure.* (i) Let Gamma consist of contractible walks and l(Gamma) < 2n. The bounding rectangle rho(gamma) has a + b <= |gamma|/2. Start with the rectangles rho(gamma); if two of them have a common site, replace them by the smallest rectangle that contains both, and go on until the rectangles are pairwise disjoint. If a x b and a' x b' have a common site, the new rectangle has sides <= a+a', <= b+b'. So all rectangles that occur have a + b <= l(Gamma)/2 < n; they are embedded in A (both sides of A are >= n), and "smallest" makes sense. The result does not depend on the order: if a family of pairwise disjoint rectangles covers every rho(gamma) by one of its members, then by induction every rectangle that occurs is contained in one member. So Gamma is in a unique way a union of multisets Gamma_i whose closures are single rectangles 𝖱_i, and the 𝖱_i are pairwise disjoint.
(ii) Let Gamma contain exactly one winding walk gamma_0, and let gamma_0 wind once (±1) around one axis, say the vertical one of length n_2, and not around the other one. gamma_0 lies in a vertical strip of width a_0 with |gamma_0| >= n_2 + 2a_0. Merge as before, where a strip and a rectangle with a common site are replaced by the smallest strip that contains both. If l(Gamma) < 2n, the result is a strip P of width a <= (l(Gamma) - n_2)/2 < n/2 and rectangles, all pairwise disjoint.
(iii) If Gamma contains two winding walks, or one that winds around both axes or more than once around one axis, then l(Gamma) >= 2n. On the torus 2n x 2n every winding walk has length >= 2n.

*Activities.* For a rectangle 𝖱 with a + b < n and for a strip P on n x n put

  zeta_m(𝖱) = zeta_m(𝖱;kappa') := sum_{Gamma: closure = 𝖱, l(Gamma) < 2n} kappa'^{l(Gamma)} <F_Gamma>_m,   zeta_m(P) := sum_{Gamma as in (ii): closure = P, l(Gamma) < 2n} kappa'^{l(Gamma)} <F_Gamma>_m.

They are polynomials in kappa', depend only on the size of 𝖱 or P, and not on the torus. Let Xi_{A,m} := sum prod_i zeta_m(𝖱_i), the sum over all sets of pairwise disjoint rectangles in A with half perimeters < n, and Xi_{A,m}(P) the same sum with rectangles that are disjoint from P.

**Lemma 10 (PROVED).** For k < 2n the coefficient of kappa'^k in 𝒵_A(kappa') is equal to the one in

  sum_{m>=1} e^{-x_m V_A} [ Xi_{A,m} + sum_P zeta_m(P) Xi_{A,m}(P) ],

where the sum over the (vertical and horizontal) strips P is present for A = n x n only. Moreover zeta_1(P) = 0. (The sums over m converge absolutely order by order, see Lemma 11.)

*Proof.* The first part follows from (i)-(iii) and (4.3): the multisets with l(Gamma) = k < 2n correspond one to one to the families {(𝖱_i,Gamma_i)}, or {(P,Gamma_0),(𝖱_i,Gamma_i)}. It remains to show <F_Gamma>_1 = E_P[F_Gamma] = 0 for the Gamma in (ii). The layer j (the vertical links between the rows j and j+1) is crossed an odd number of times by gamma_0 and an even number of times by every other walk. As l(Gamma) < 2n_2, there is a layer that is crossed exactly once in total, by gamma_0, at a column i_0. Let q_i be the product of the horizontal links of the row j from the leftmost column of P to the column i. For g in SU(2) replace every vertical link variable U_i of the layer by q_i^{-1} g q_i U_i. This preserves the measure. As q_{i+1} = q_i·(horizontal link), the plaquettes of the layer are only conjugated, by q_i^{-1}gq_i. The other plaquettes and all v_gamma, gamma != gamma_0, do not change. In chi_1(U_{gamma_0}) the matrix Ad(q_{i_0}^{-1} g q_{i_0})^{±1} is inserted. The average over g is 0. QED

### 4.5 Bounds for the activities

Let q_m := e^{0.13 x_m n}.

**Lemma 11 (PROVED).** Let m > m' >= 1, let kappa' be complex with 20|kappa'| <= 1 and let 𝖱 have the size a x b, s := a+b <= n-1.
(a) |zeta_m(𝖱)| and |zeta_{m'}(𝖱)| are at most eta ab (20|kappa'| q_m)^{2s}.
(b) |zeta_m(𝖱) - zeta_{m'}(𝖱)| <= C (m^2-m'^2) eta^2 (ab)^3 (20|kappa'| q_m)^{2s}.
(c) For the 1x1 rectangle, zeta_m = (kappa'^4/4)(h_m - 3) + zeta'_m with |zeta'_m - zeta'_{m'}| <= C (m^2-m'^2) eta^2 (20|kappa'| q_m)^8.
(d) For a strip P of width a, zeta_m(P) = sum_{k=n+2a}^{2n-1} z_k kappa'^k with |z_k| <= 20^k (a+1) e^{1.04 x_m n a}.

*Proof.* Let tau = 1/20. The closure of Gamma is 𝖱, so l(Gamma) >= 2s and |kappa'|^{l(Gamma)} <= (20|kappa'|)^{2s} tau^{l(Gamma)}. The sum over all non-empty Gamma whose walks have bounding rectangles in 𝖱 is

  sum_Gamma tau^{l(Gamma)} |F_Gamma| = e^X - 1 <= X e^X,  X := sum_gamma tau^{|gamma|}|v_gamma| <= delta_1 S_𝖱,  delta_1 := C_1 tau^4 = 0.01375,

by Lemma 2(b) (whose proof bounds the sum of the absolute values). Moments: with lambda := 1/(4 eta ab), S <= lambda^{-1}e^{lambda S}, S^2 <= 2 lambda^{-2} e^{lambda S}, and delta_1 + lambda <= 1/(2 eta). So by Lemma 5(a)

  E_𝖱[X e^X] <= 4 delta_1 eta ab e^{3/4 + 3 delta_1 eta ab} <= eta ab e^{3 delta_1 eta ab},  E_𝖱[S_𝖱 X e^X] <= C (eta ab)^2 e^{3 delta_1 eta ab}.

Here ab <= s^2/4 <= ns/4 and eta <= x_2/1.19 <= x_m/1.19, so 3 delta_1 eta ab <= 0.01 x_m n s, and x_{m'}ab <= x_m ab <= x_m n s/4. By Lemma 9 and |Y_m| <= 1, |<F>_m| <= e^{x_m ab} E_𝖱|F|. So |zeta_m(𝖱)| <= (20|kappa'|)^{2s} eta ab e^{0.26 x_m n s}, which is (a); the same for m'.
(b) If beta < 1, then eta = 1, and (b) follows from (a). Let beta >= 1. As E_𝖱[Y_m(U_{∂𝖱})] = e^{-x_m ab},

  <F>_m - <F>_{m'} = E_𝖱[ F ( e^{x_m ab}(Y_m - Y_{m'}) + (e^{x_m ab} - e^{x_{m'}ab}) Y_{m'} ) ].

By Lemma 8(d), |Y_m - Y_{m'}| <= (m^2-m'^2) d(U_{∂𝖱})^2 <= (m^2-m'^2) ab sum_{p in 𝖱} d(U_p)^2 = 2(m^2-m'^2) ab S_𝖱. By Lemma 8(b), e^{x_m ab} - e^{x_{m'}ab} <= (m^2-m'^2) eta ab e^{x_m ab}. Insert F = sum of the kappa'^{l(Gamma)}F_Gamma and use the two moments.
(c) The walks inside one plaquette run around it. The multisets with l(Gamma) = 4 are the 8 single walks with b = 1/32, and <chi_1(U_p)>_m = h_m. All others have l(Gamma) >= 8. Repeat the proof of (b) with 8 in the place of 2s.
(d) Here l(Gamma) >= n + 2a. The coefficient z_k is <sum_{l(Gamma)=k} F_Gamma>_m, and sum_{l(Gamma)=k}|F_Gamma| <= 20^k Y_0 e^X, where X <= delta_1 S_P is the sum over the contractible walks in P and Y_0 = sum_{gamma_0} tau^{|gamma_0|} 3|b(gamma_0)| <= (a+1)n sum_{k>=n} (2/k)(3 tau)^k <= a+1. By Lemma 9 and Schwarz's inequality |z_k| <= 20^k (a+1) e^{x_m an} ( E_P[e^{2 delta_1 S_P} chi^{(m)}(U_{b+})^2] E_P[chi^{(m)}(U_{b-})^2] )^{1/2}. U_{b+} is Haar distributed and independent of the plaquettes of P with respect to dmu_P: integrate over the plaquettes column by column from the left, for each over its left vertical link. The same holds for U_{b-}. So the square root is at most e^{3 delta_1 eta an} <= e^{0.04 x_m a n}. QED

### 4.6 The free energies of the sectors

For m >= 2 let r_m := c_5 e^{-0.15 x_m n} with an absolute constant c_5 > 0 that is chosen small enough in the following proofs. Consider the polymer system in Z^2 whose polymers are the rectangles 𝖱 with half perimeter s(𝖱) = a+b <= n-1, with the activities zeta_m(𝖱); two rectangles are incompatible if they have a common site. phi(𝒞) denotes the weight of a cluster 𝒞 = (𝖱_1,...,𝖱_r) (the usual combinatorial factor times prod zeta_m(𝖱_i)) and

  F_m := sum of phi(𝒞) over all clusters in Z^2 modulo translations.

**Lemma 12 (PROVED).** Let m > m' >= 1 and |kappa'| <= r_m.
(a) The activities zeta_{m'} and zeta_m satisfy the criterion of Kotecky and Preiss with the weight s(𝖱): sum_{𝖱' incompatible with 𝖱} |zeta(𝖱')| e^{s(𝖱')} <= s(𝖱). The same is true for (1-t)zeta_{m'} + t zeta_m, 0 <= t <= 1. In particular F_m and F_{m'} are analytic there.
(b) For A = n x n and A = 2n x 2n: log Xi_{A,m} = V_A F_m + O(kappa'^{2n}) as power series, and the same for m'.
(c) V_A (|F_m| + |F_{m'}|) <= 0.01 x_m n^2 for both tori A.
(d) |F_m - F_{m'}| <= C (m^2-m'^2) eta^2 (|kappa'|/r_m)^4 and |F_m - F_{m'} - (kappa'^4/4)(h_m - h_{m'})| <= C (m^2-m'^2) eta^2 (|kappa'|/r_m)^6.

*Proof.* (a) Let u := 20 e^{1/2}|kappa'|q_m <= 20 e^{1/2} c_5 e^{-0.02 x_m n}, u <= 1/2. A rectangle a' x b' has a common site with a given a x b rectangle in (a+a'+1)(b+b'+1) <= (a+1)(b+1)(a'+1)(b'+1) positions, and (a+1)(b+1) <= (s/2+1)^2 <= s^2 <= n s for s >= 2. By Lemma 11(a) the sum in question is at most

  n s · sum_{a',b' >= 1} (a'+1)(b'+1) eta a'b' u^{2s'} <= n s · C eta u^4 <= s · C c_5^4 · x_m n e^{-0.08 x_m n} <= s · C c_5^4,

which is <= s for small c_5. (eta <= x_m/1.19 and y e^{-0.08y} <= 5.) The bounds of Lemma 11(a) are convex, so they hold for the interpolated activities.
Consequences (Kotecky, Preiss): for every set X of sites the sum of |phi(𝒞)| over the clusters with a rectangle that meets X is at most sum_{𝖱' meets X} |zeta(𝖱')|e^{s(𝖱')}; hence with Xi(X) = the partition function of the rectangles that do not meet X

  |log( Xi_{A,m}(X)/Xi_{A,m} )| <= sum_{𝖱' meets X} |zeta_m(𝖱')| e^{s(𝖱')}.      (4.4)

(b) zeta_m(𝖱) is divisible by kappa'^{2s(𝖱)}. So clusters with sum_i s(𝖱_i) >= n are O(kappa'^{2n}). If sum_i s(𝖱_i) <= n-1, the union of the rectangles of a cluster lies in a rectangle with at most n-1 sites in each direction. It is embedded in A and lifts to Z^2; there are V_A clusters in A for each class modulo translations in Z^2.
(c) |F_m| <= sum_{sizes a x b} |zeta_m(𝖱)| e^{s} <= C eta u^4 <= C c_5^4 x_m, the same for F_{m'}, and V_A <= 4n^2. Choose c_5 small.
(d) Let F^t belong to zeta^t := (1-t)zeta_{m'} + t zeta_m. Then dF^t/dt = sum_{sizes} (zeta_m - zeta_{m'})(𝖱) g_t(𝖱), where g_t(𝖱) = lim Xi^t(𝖱)/Xi^t (large boxes; the clusters give the limit) satisfies |g_t(𝖱)| <= e^{s(𝖱)} by (4.4) and (a), and |g_t(𝖱) - 1| <= C n eta u^4 <= C (|kappa'|/r_m)^4 for the 1x1 rectangle. Now Lemma 11(b) for s >= 3 and Lemma 11(c) for the 1x1 rectangle give

  |F_m - F_{m'} - (kappa'^4/4)(h_m-h_{m'})| <= C (m^2-m'^2) eta^2 [ u^8 + u^4 (|kappa'|/r_m)^4 + sum_{s>=3} s^7 u^{2s} ],

and u <= 20 e^{1/2} c_5 |kappa'|/r_m. The first inequality is proved in the same way. QED

### 4.7 The winding part

For A = n x n and m >= 2 let omega_m be the polynomial of degree < 2n that agrees up to O(kappa'^{2n}) with sum_P zeta_m(P) Xi_{A,m}(P)/Xi_{A,m}. For A = 2n x 2n, and for m = 1, the corresponding polynomial is 0 (Lemma 10).

**Lemma 13 (PROVED).** omega_m = sum_{l=n}^{2n-1} omega_{m,l} kappa'^l with |omega_{m,l}| <= C^l e^{0.52 x_m n (l-n)}.

*Proof.* Let |kappa'| <= r_m and let P be a strip of width a. There are at most (a+1)(a'+1)n positions of a rectangle a' x b' that meet P. So (4.4) gives |log(Xi_{A,m}(P)/Xi_{A,m})| <= (a+1) n · C eta u^4 <= a+1, as in the proof of Lemma 12(a). So the coefficient of kappa'^j in Xi_{A,m}(P)/Xi_{A,m} is at most e^{a+1} r_m^{-j} = e^{a+1} c_5^{-j} e^{0.15 x_m n j}. With Lemma 11(d), and since there are 2n strips of width a,

  |omega_{m,l}| <= 2n sum_{0 <= a <= (l-n)/2} sum_{k=n+2a}^{l} 20^k (a+1) e^{1.04 x_m n a} e^{a+1} c_5^{-(l-k)} e^{0.15 x_m n (l-k)}.

1.04 a + 0.15 (l-k) <= 1.04 a + 0.15 (l-n-2a) = 0.15 (l-n) + 0.74 a <= 0.52 (l-n). QED

### 4.8 Reduction to finitely many sectors

From now on kappa = 1/W is real, 0 < kappa <= 1/W_1, L = log W, and

  𝓜_1 := {m >= 1: x_m n <= 2.1 L},  𝓜 := 𝓜_1 \ {1}.

𝓜_1 is an interval {1,...,m_max}. For m in 𝓜, e^{0.15 x_m n} <= W^{0.315}, so kappa/r_m <= C W^{-0.685}; in particular kappa <= r_m/4 for W >= W_1. Put for m in 𝓜_1

  y_m := x_m - (F_m - F_1)(kappa),   f_m := kappa (d/dkappa)(F_m - F_1)(kappa),   omega_m' := domega_m/dkappa,

and for the two tori Sigma_A := sum_{m in 𝓜_1} e^{-V_A y_m}(1+omega_{A,m}(kappa)), where omega_{A,m} = omega_m for A = n x n and = 0 for A = 2n x 2n. Let Ẽ_n[·] be the mean with the weights e^{-n^2 y_m}(1+omega_m)/Sigma_{n x n} on 𝓜_1 and E_{2n}[·] the one with the weights e^{-4n^2 y_m}/Sigma_{2n x 2n}. By Lemma 13, for m in 𝓜,

  |omega_m(kappa)| + |kappa omega_m'(kappa)| <= sum_{l=n}^{2n-1} 2l C^l kappa^l W^{1.092(l-n)} <= eps_n := (C_6 kappa^{0.9})^n.      (4.5)

(l - 1.092(l-n) = n - 0.092(l-n) >= 0.9 n.) For W >= W_1, eps_n <= 1/10. So the weights are positive.

**Lemma 14 (PROVED).** For all n >= 5, beta > 0, W >= W_1,

  kappa dPhi/dkappa = 4n^2 ( Ẽ_n[f] - E_{2n}[f] ) + 4 Ẽ_n[ kappa omega'/(1+omega) ] + R,   |R| <= (C_9 kappa)^{2n}.      (4.6)

*Proof.* *Step 1 (power series).* For m >= 2 let T_{A,m}(kappa') be the polynomial of degree < 2n that agrees with e^{V_A(F_m-F_1)}(1+omega_{A,m}) up to O(kappa'^{2n}); T_{A,m}(0) = 1. Put Q_A(kappa') := sum_{m>=2} e^{-x_m V_A} T_{A,m}(kappa'). By Lemma 10 and Lemma 12(b)

  𝒵_A = e^{V_A F_1}(1 + Q_A) + O(kappa'^{2n}).      (4.7)

By Lemma 12(c) and Cauchy's estimate on |kappa'| = r_m the coefficient of kappa'^j in e^{V_A(F_m-F_1)} is at most C^j e^{0.15 x_m n j} e^{0.01 x_m n^2}. With Lemma 13 the coefficient t_k of kappa'^k in T_{A,m} satisfies

  |t_k| <= C^k e^{0.01 x_m n^2} e^{0.15 x_m n k} for k < n,   |t_k| <= C^k e^{0.01 x_m n^2} ( e^{0.15 x_m n k} + e^{0.52 x_m n (k-n)} ) for n <= k < 2n.      (4.8)

In both cases |t_k| <= C^k e^{0.53 x_m n^2}.
*Step 2 (a zero free disc for 1+Q_A).* For complex kappa' with |kappa'| <= c_4 (absolute, small) |T_{A,m}(kappa') - 1| <= C|kappa'| e^{0.53 x_m n^2}, so by Lemma 8(e) with lambda = 0.47

  |Q_A(kappa') - Q_A(0)| <= C|kappa'| sum_m e^{-0.47 x_m V_A} <= C|kappa'| (1 + Q_A(0)) <= (1/2)(1+Q_A(0)).

Hence Psi := 4 log(1+Q_{n x n}) - log(1+Q_{2n x 2n}) is analytic in the disc and |Psi(kappa') - Psi(0)| <= 5. By (4.7), and because 4V_{n x n} = V_{2n x 2n}, Phi(kappa') := 4 log 𝒵_n - log 𝒵_{2n} = Psi + O(kappa'^{2n}). Phi is analytic in the disc, too (c_4 <= 1/(2W_0)), and |Phi(kappa') - Phi(0)| <= C n^2 by Theorem 1. So Phi - Psi is a power series that starts with the order 2n and whose coefficients are at most C n^2 c_4^{-k}. Therefore |kappa d(Phi-Psi)/dkappa| <= sum_{k>=2n} k C n^2 (kappa/c_4)^k <= (C kappa)^{2n}.
*Step 3 (the sectors outside 𝓜_1).* Let x_m n = yL with y > 2.1, and k < 2n. By (4.8), with K := k/n in [0,2), the term k of e^{-x_m n^2} T_{A,m}(kappa) is at most C^k (e^{-nL E_1} + e^{-nL E_2}), where E_1 = y(0.99 - 0.15K) + K and, for K >= 1, E_2 = y(0.99 - 0.52(K-1)) + K. E_1 - 0.03y >= 2: it is linear in K, at K = 0 it is 0.96 y >= 2.016, at K = 2 it is 0.66 y + 2. E_2 - 0.03y >= 2: at K = 1 it is 0.96y + 1, at K = 2 it is 0.44y + 2. So e^{-x_m V_A} sum_k (1+k) |t_k| kappa^k <= (C kappa)^{2n} e^{-0.03 x_m V_A}, for A = 2n x 2n as well, because V_A - n^2 >= 0.03 (V_A - n^2).
*Step 4 (the sectors in 𝓜).* For m in 𝓜 the power series of e^{V_A(F_m-F_1)}(1+omega_{A,m}) converges at kappa. Its coefficients with k >= 2n are at most C^k e^{0.01 x_m n^2}( e^{0.15 x_m n k} + e^{0.15 x_m n (k-2n) + 0.52 x_m n^2} ) <= C^k e^{0.53 x_m n^2} e^{0.15 x_m n (k-2n)}. As C kappa e^{0.15 x_m n} <= C W^{-0.685} <= 1/4, T_{A,m}(kappa) differs from e^{V_A(F_m-F_1)}(1+omega_{A,m}) by at most (C kappa)^{2n} e^{0.53 x_m n^2}, and the same holds for the derivatives kappa d/dkappa.
*Step 5.* Steps 3 and 4 and Lemma 8(e) give

  |1+Q_A(kappa) - Sigma_A| + |kappa Q_A'(kappa) - kappa dSigma_A/dkappa| <= (C kappa)^{2n} (1+Q_A(0)),

kappa dSigma_A/dkappa := sum_{m in 𝓜} e^{-V_A y_m} [ V_A f_m (1+omega_{A,m}) + kappa omega_{A,m}' ]. By Step 2, 1+Q_A(kappa) >= (1/2)(1+Q_A(0)), and |kappa dSigma_A/dkappa| <= C n^2 Sigma_A, since |f_m| <= C (|F_m|, |F_1| <= C eta on |kappa'| <= r_m by the proof of Lemma 12(c); Cauchy's estimate on the circle |kappa'-kappa| = kappa). So kappa dlog(1+Q_A)/dkappa differs from kappa dlog Sigma_A/dkappa by at most (C kappa)^{2n}. This is (4.6). QED

### 4.9 Proof of Theorem 2F, main case

*Monotonicity.* Let m, m+1 be in 𝓜_1. By Lemma 12(d), Cauchy's estimate on |kappa'-kappa| = kappa (note 2 kappa <= r_{m+1}) and kappa/r_{m+1} <= C W^{-0.685}

  f_{m+1} - f_m = kappa^4 (h_{m+1}-h_m) + O( (2m+1) eta^2 W^{-4.11} ),   |F_{m+1} - F_m|(kappa) <= C (2m+1) eta^2 W^{-2.74}.

By Lemma 8(c), h_{m+1}-h_m >= (2m+1) eta^2/6. So for W >= W_1

  f_{m+1} - f_m >= (kappa^4/2)(h_{m+1}-h_m) >= (kappa^4/12)(2m+1) eta^2 > 0,      (4.9)

and in the same way F_{m+1} - F_m >= 0. Moreover

  y_{m+1} - y_m >= (1/2)(x_{m+1} - x_m),   y_m <= x_m.      (4.10)

Indeed, if 2m+1 <= 2 beta, then eta = 1/beta and x_{m+1}-x_m >= arcsinh((2m+1)/(2beta)) >= 0.88 (2m+1) eta/2. If 2m+1 > 2 beta, then x_{m+1}-x_m >= 0.88, while (2m+1) eta^2 <= 3m eta <= 3 x_{m+1}/1.19 <= 6L (Lemma 3(a),(c): x_{m+1} >= m x_2). In both cases |F_{m+1}-F_m| <= (1/2)(x_{m+1}-x_m) for W >= W_1.
So f and y are increasing on 𝓜_1, and f_1 = y_1 = 0. By (4.1) and 5 <= n, x_2 n <= (2n-4)L/n - C_8 < 2L, so 2 is in 𝓜.

*Replacing Ẽ_n.* Let E_n[·] be the mean with the weights e^{-n^2 y_m}. As omega_1 = 0 = f_1 and |omega_m| <= eps_n <= 1/10,

  |Ẽ_n[f] - E_n[f]| <= 4 eps_n E_n[f],   |Ẽ_n[kappa omega'/(1+omega)]| <= 2 eps_n P_n(m >= 2),   P_n := the probability for E_n.      (4.11)

*Case theta = eta n^2 >= 1.* Put q := sum_{m in 𝓜} e^{-n^2 y_m}. By (4.10), n^2 y_m >= n^2 x_m/2 >= 0.595 (m-1) theta, so e^{-n^2 x_2} <= q <= 0.56/(1-0.56) <= 1.3. The density of P_n with respect to P_{2n} is proportional to e^{3n^2 y_m}, which increases with m. So P_n(m >= j) >= P_{2n}(m >= j) for all j, and since the increments of f are positive

  E_n[f] - E_{2n}[f] >= f_2 ( P_n(m>=2) - P_{2n}(m>=2) ) >= f_2 q (1 - e^{-3n^2y_2})/(1+q)^2 >= 0.15 f_2 q >= c kappa^4 eta^2 q.

(In the second step: P_{2n}(m >= 2) = q'/(1+q') with q' = sum_{𝓜} e^{-4n^2y_m} <= q e^{-3n^2 y_2}.) So the main term of (4.6) is at least c n^2 kappa^4 eta^2 q. The other terms:
- By Lemma 12(d), f_m <= C(m^2-1) eta^2 W^{-2.74}. As n^2(y_m - y_2) >= 0.595(m-2), E_n[f] <= C eta^2 W^{-2.74} q. So by (4.11) the replacement of Ẽ_n by E_n costs at most C n^2 eta^2 q eps_n W^{-2.74}, which is C eps_n W^{1.26} <= C W^{1.26-4.5} times the main term.
- 4|Ẽ_n[kappa omega'/(1+omega)]| <= 8 eps_n q. Since eta >= n^{-2}, the main term is at least c n^{-2} kappa^4 q, and n^2 W^4 eps_n = n^2 W^4 (C_6 W^{-0.9})^n <= C W^{-0.5} for n >= 5, W >= W_1. (This is the place where n >= 5 is needed.)
- |R| <= (C_9 kappa)^{2n}, and the main term is at least c n^{-2} kappa^4 e^{-x_2 n^2}. The quotient is at most C n^2 exp( 2n log C_9 + x_2 n^2 - (2n-4) L ), which is <= 1/4 by (4.1), if C_8 is large enough.
So for W >= W_1 the sum in (4.6) is positive.

*Case theta < 1 and eta >= K W^4 eps_n* (K a large absolute constant). Here beta = 1/eta > n^2 >= 25. Let P_lambda be the probabilities with the weights e^{-lambda n^2 y_m} on 𝓜_1, 1 <= lambda <= 4. Then

  E_n[f] - E_{2n}[f] = int_1^4 Cov_lambda(f, n^2 y) dlambda,   Cov_lambda(f,n^2y) = (1/2) sum_{m,m'} P_lambda(m)P_lambda(m') (f_m-f_{m'}) n^2 (y_m-y_{m'}).

All terms are >= 0. Let N be the integer part of 2 theta^{-1/2}; N >= 2, N <= 2 beta^{1/2}/n < beta/2. For m <= N, x_m n <= m^2 eta n <= 4/n (Lemma 8(b)), so m is in 𝓜_1. For m' < m <= N, (4.9) and (4.10) give f_m - f_{m'} >= (kappa^4/12)(m^2-m'^2) eta^2 and y_m - y_{m'} >= 0.22 (m^2-m'^2) eta. Next, lambda n^2 y_m <= 4 n^2 x_m <= 4 theta m^2 <= 16 for m <= N, and

  sum_{m in 𝓜_1} e^{-lambda n^2 y_m} <= sum_{m>=1} e^{-n^2 x_m/2} <= C theta^{-1/2},

because x_m >= 0.44 (m^2-1) eta for m <= beta and x_m >= c m for m > beta (Lemma 8(a), convexity). So P_lambda(m) >= c theta^{1/2} for m <= N, and

  Cov_lambda(f, n^2y) >= c theta · kappa^4 eta^2 · theta · sum_{m,m' <= N} (m^2-m'^2)^2 >= c kappa^4 eta^2 theta^2 N^6 >= c kappa^4 eta^2/theta.

So the main term of (4.6) is at least 4n^2 · c kappa^4 eta^2/theta = c kappa^4 eta. The other terms: E_n[f] <= C eta^2 W^{-2.74} E_n[m^2] <= C eta^2 W^{-2.74}/theta, so the replacement of Ẽ_n costs at most C eps_n W^{-2.74} eta, which is small compared with kappa^4 eta. The omega-term is at most 8 eps_n <= (8/K) kappa^4 eta. And |R| <= (C_9 kappa)^{2n} <= eps_n/K <= K^{-2} kappa^4 eta for W >= W_1 (if C_6 >= 1). So the sum is positive if K is large enough.

### 4.10 Proof of Theorem 2F, the case of extremely weak coupling

Let now theta < 1 and eta < K W^4 eps_n. Since n >= 5, W^4 <= W^{0.8n}, so

  theta = n^2 eta <= (C kappa^{0.1})^n.      (4.12)

In this case plain first order perturbation theory in Vc + Vw is good enough. <·>_A is the expectation in the pure theory on A, theta_A := eta V_A <= 4 theta, V := Vc+Vw.
*Second order.* By Lemma 5(c) with s = 1/(3 theta_A) (<= 1/(2 eta)), <S^2>_A <= 2 s^{-2} <e^{sS}>_A <= 50 theta_A^2, and in the same way <S^4>_A <= C theta_A^4. Let |kappa'| <= 2 kappa. By Lemma 2(b) and (2.2), |V| <= C|kappa'|^4 S + nu, nu := C n (3|kappa'|)^n. So

  log <e^V>_A = <V>_A + R_A,   |R_A| <= C( |kappa'|^8 theta^2 + nu^2 ).

Cauchy's estimate on the circle of radius kappa/n around kappa (there |kappa'|^{2n} <= e^2 kappa^{2n}) gives |kappa dR_A/dkappa| <= C n (kappa^8 theta^2 + n^2 (3 kappa)^{2n}). As log 𝒵_A = log 𝒵_A(0) + log <e^V>_A,

  kappa dPhi/dkappa = kappa (d/dkappa) ( 4<V>_{n x n} - <V>_{2n x 2n} ) + O( n kappa^8 theta^2 + n^3 (3 kappa)^{2n} ).      (4.13)

*Contractible walks.* Let D_k(m) := sum over the walks gamma from 0 with length k, contractible, of b(gamma) <chi_1(U_gamma) - 3>_m for k < 2n (Lemma 9 with 𝖱 = the bounding rectangle of gamma). Let P_n, P_{2n} now be the probabilities with the weights e^{-n^2 x_m} and e^{-4n^2x_m} on {1,2,...}. By (4.3) the walks of length k < 2n contribute 4 n^2 k kappa^k ( E_n[D_k] - E_{2n}[D_k] ) to (4.13). For k = 4 this is 4 n^2 kappa^4 (E_n[h] - E_{2n}[h]) >= c kappa^4 eta, by the calculation of section 4.9 (with x_m, h_m in the place of y_m, f_m). For 6 <= k < 2n the proof of Lemma 11(b), without the factor e^X, gives for m > m'

  |D_k(m) - D_k(m')| <= C^k (m^2-m'^2) eta^2 e^{x_m k^2/16},   k^2/16 <= n^2/4,

and E_n[m^2 e^{x_m n^2/4}] <= C/theta. So these walks contribute at most sum_{k>=6} 4 n^2 k (C kappa)^k eta^2/theta <= C kappa^6 eta. The walks with k >= 2n contribute at most C n^2 eta (C kappa)^{2n} by (2.3) and <S>_A <= 3 theta_A. Hence for W >= W_1 all contractible walks together contribute at least c kappa^4 eta > 0, and the term n kappa^8 theta^2 of (4.13) is small compared with it, because n theta^2/eta = n^3 theta <= 1 by (4.12).
*Winding walks.* Those of length >= 2n contribute at most (C kappa)^{2n}. (This covers all winding walks on 2n x 2n and all classes on n x n except ±e_1, ±e_2.) Let gamma be a walk in one of the classes ±e_mu on n x n of length k < 2n. The exchange of steps from the proof of Lemma 2 leads to a straight line b: chi_1(U_gamma) = chi_1(g U_b) with d(g) <= sum of N <= k^2/4 terms d(U_{p_i}) (up to conjugation). So |chi_1(U_gamma) - chi_1(U_b)| <= C sum_i d(U_{p_i}), and <d(U_p)>_A <= (2<1-u(U_p)>_A)^{1/2} <= C eta^{1/2}. Moreover <chi_1(U_b)>_{n x n} = 1 - P_n(1) by Lemma 9, and P_n(1) = 1/sum_m e^{-n^2 x_m} <= C theta^{1/2}. So <chi_1(U_gamma)>_{n x n} = 1 + O(k^2 theta^{1/2}), and with (4.12) the winding walks contribute to (4.13)

  4 kappa dLambda_n/dkappa + O( (C kappa)^n (C kappa^{0.05})^n + (C kappa)^{2n} ),   Lambda_n(kappa) := sum_x sum_{gamma from x in the classes ±e_1, ±e_2} b(gamma) eps(gamma) kappa^{|gamma|}.

**Lemma 15 (PROVED).** Lambda_n(kappa) = 2n int_{-pi}^{pi} (dp/2pi) e^{-n eps_p}, where eps_p > 0 and cosh eps_p = (1 - 2 kappa cos p + 2 kappa^2)/(2 kappa (1 - kappa cos p)). For W >= W_1, kappa dLambda_n/dkappa >= n^2 (kappa/2)^n.

*Proof.* Consider one colour, U = 1, on the torus Z/N x Z/n, with a phase e^{i alpha} in the place of the sign -1 for the walks that wind around the axis 2, and periodic conditions for the axis 1. By the proof of Lemma 1, sum_x sum_gamma b(gamma) kappa^{|gamma|} e^{i alpha w_2(gamma)} = (1/2) log det(1 - kappa H_0) = (1/2) sum_{p,q} log d(p,q), with p in (2 pi/N)Z/2 pi Z, q in (alpha + 2 pi Z)/n, and

  d(p,q) = det( 1 - kappa cos p - kappa cos q + i kappa (gamma_1 sin p + gamma_2 sin q) ) = (1 - 2 kappa cos p + 2 kappa^2) - 2 kappa (1 - kappa cos p) cos q = 2 kappa (1 - kappa cos p)( cosh eps_p - cos q ).

prod_q 2(cosh eps - cos q) = e^{n eps} (1 - e^{-n eps + i alpha})(1 - e^{-n eps - i alpha}). So the part of (1/2) sum_q log d with e^{±i alpha} is -(1/2) e^{-n eps_p}(e^{i alpha} + e^{-i alpha}), and at alpha = pi it is e^{-n eps_p}. (Both sides are power series in kappa; the identity holds for small kappa > 0, where eps_p > 0.) Divide by Nn and let N -> infinity: the sum over the walks from one site with w_2 = ±1 and w_1 = 0 is n^{-1} int (dp/2pi) e^{-n eps_p}. There are n^2 sites and two axes. This is the formula.
z = e^{-eps_p} is the small root of z + 1/z = (1 - 2 kappa cos p + 2 kappa^2)/(kappa (1 - kappa cos p)). So z = kappa g(kappa,p) with g analytic in kappa near 0, uniformly in p, and g(0,p) = 1. So for small kappa z >= kappa/2 and kappa dz/dkappa >= z/2, and kappa dLambda_n/dkappa = 2n · n int (dp/2pi) (kappa dz/dkappa / z) z^n >= n^2 (kappa/2)^n. QED

So the winding walks contribute at least 4n^2 (kappa/2)^n - (C kappa)^n (C kappa^{0.05})^n - (C kappa)^{2n}, and with the term n^3(3 kappa)^{2n} of (4.13) this is still positive for W >= W_1 and all n >= 5. So kappa dPhi/dkappa > 0. QED (Theorem 2F)

*Remarks.* (1) For theta < 1, (4.1) reduces to W >= W_1: by Lemma 8(b) x_2 n^2 <= 3 theta, so the exponent in (4.1) is bounded.
(2) In the case theta >= 1 the main term of kappa dPhi/dkappa is 4 n^2 kappa^4 (h_2 - h_1) e^{-x_2n^2} for large theta: one unit of electric flux through the small torus. Where (4.1) fails, this term is no longer larger than the leading contribution of pairs of winding lines, which is of the order kappa^{2n}. This is a different mechanism, and it is not treated here; see section 8.

## 5. Theorem 2, second part: every beta and n <= c W^2

### 5.1 Statement and reduction

**Theorem 2H (PROVED).** There are absolute numbers W_1 and c_H > 0 such that dPhi(n;beta,M)/dM < 0 for all beta > 0, all n >= 5 and all real M with

  W = M+2 >= max( W_1, (n/c_H)^{1/2} ).

By Theorem 2F it remains to treat the case

  x_2 n^2 + C_8 n > (2n-4) L,   5 <= n <= c_H W^2,   W >= W_1,      (5.1)

L = log W. (5.1) implies x_2 n > (2-4/n)L - C_8 >= 1.2 L - C_8, and so x_2 n >= L for W >= W_1.

*Idea.* Write Z(n_s,t) as the trace of the t-th power of a transfer operator for a ring of n_s sites. In a suitable form of this operator the logarithmic derivative of an eigenvalue with respect to kappa is, up to a constant, the mean number of gluinos in the eigenvector. In the vacuum this number is at most 10 kappa^2 n_s; this is small for n <= c_H W^2. So an excited eigenvalue can only decrease relative to the vacuum if its eigenvector has nearly no gluinos, that is, if it is one of the states with a constant electric flux m >= 2 around the ring. Their eigenvalues are close to e^{-x_m n_s}. If x_2 n > 3L + C they are negligible against the states with three gluinos on one site ("baryons", eigenvalue about kappa^3, no flux). If x_2 n <= 3L + C, the state with flux m = 2 is the largest of them, and its logarithmic derivative relative to the vacuum is positive; this follows from the expansion of section 4.

### 5.2 The transfer operator of a ring

Let n_s >= 3 and consider the ring Z/n_s with link variables U_x in SU(2) between x and x+1. On R^{3 n_s} let T_1 = T_1(U), (T_1 f)_x = ± Ad(U_x) f_{x+1}, with the sign - on one link. T_1 is a real orthogonal matrix. Put s := (T_1+T_1^T)/2, delta := (T_1-T_1^T)/2; they commute, and -1 <= s <= 1. Let P be the product of all U_x (the holonomy of the ring).
Let Lambda be the Fock space of the 3 n_s fermion modes c_{x,a}, a = 1,2,3, |0> its vacuum, N the number operator, and Gamma(R) the second quantization of a matrix R. 𝓗 is the space of the gauge invariant vectors in L^2(SU(2)^{n_s}) ⊗ Lambda. On 𝓗 there are the operators

  G(kappa) := kappa^N det(1-kappa s) Gamma((1-kappa s)^{-1}),   A := exp( (1/2) sum_{i,j} delta_{ij} c_i c_j ),   E := prod_x E_x,

E_x = convolution with w/a_1 in the variable U_x. G and A act pointwise in U; E does not act on Lambda. On an eigenmode of s with the eigenvalue c_i, G is kappa^{n_i} (1-kappa c_i)^{1-n_i} (n_i = 0,1 the occupation number). A contains annihilation operators only. For 0 < kappa < 1 put

  T~ := G^{1/2} A^* E A G^{1/2},   T := E^{1/2} X E^{1/2},   X = X(kappa) := A G(kappa) A^*.

T is defined for all complex kappa and is a polynomial in kappa. For 0 < kappa < 1 both operators are >= 0 and trace class, and they have the same non-zero eigenvalues.

**Lemma 16 (PROVED).** (a) For t >= 1 and |kappa| < 1/2, Tr T(kappa)^t = 𝒵(n_s,t) := int dU prod_p (w(U_p)/a_1) W^{-3V} Pf(U;M) on the torus with V = n_s t sites. In particular 𝒵(n_s,t) = e^{V f_0(kappa)} 𝒵_A(kappa) in the notation of (2.1) and 4.1, and Phi = 4 log 𝒵(n,n) - log 𝒵(2n,2n).
(b) L^2(SU(2)) is the direct sum of the spaces V_m ⊗ V_m^*, m = 1,2,...; E_x is e^{-x_m} on the m-th one. In 𝓗 the numbers m_x of all links have the same parity. 𝓗 = 𝓗_odd ⊕ 𝓗_even accordingly. T, T~ commute with this decomposition and with the parity of N. 0 <= E <= 1, and E <= e^{-x_2 n_s} on 𝓗_even. The vectors with N = 0 in 𝓗 have the orthonormal basis |m> := chi^{(m)}(P)|0>, and E|m> = e^{-x_m n_s}|m>.
(c) Let 0 < kappa <= 1/10. Then kappa dG/dkappa = G (N_B - R_B) with N_B := sum_i n_i/(1-kappa c_i), R_B := tr[kappa s (1-kappa s)^{-1}]. Both commute with G. N/(1+kappa) <= N_B <= N/(1-kappa), and R_B = rho_0(kappa) + R_w(U) with a number rho_0 and |R_w| <= 7 n_s kappa^{n_s}. If psi_i, i = 0,1,2,..., is an orthonormal basis of eigenvectors of T~ with the eigenvalues lam_i, then

  kappa (d/dkappa) Tr T~^t = t sum_i lam_i^t <psi_i, (N_B - R_B) psi_i>,

and if lam_0 is a simple eigenvalue, then kappa d log lam_0/dkappa = <psi_0, (N_B - R_B) psi_0>.

*Proof.* (a) This is Lemma 1 of attack.md (section 2.2 there) in two dimensions. Its proof, parts (a)-(d), uses only that C is unitary and antisymmetric with C gamma_mu C^{-1} = -gamma_mu^T and that P_± = (1±gamma_0)/2 have the same rank r. There r = 2 and there are three spatial directions; here r = 1, C = i sigma_2, the gamma matrices are sigma_1 and sigma_3, there is one spatial direction, there are 3 n_s modes, and there are no plaquettes inside a slice. The result is Z(n_s,t) = Tr (G_B(M) A^* 𝒦 A)^t on 𝓗, where 𝒦 is the convolution with w on every link, G_B(M) = prod_i (M+b_i)^{1-n_i}, b_i = 2 - c_i the eigenvalues of 2-s, and A = exp(± (1/2) sum delta_{ij} c_i c_j). (The number e^T C gamma_1 e for the unit vector e in the range of P_- is ±1. The sign is changed by the unitary operator i^N, which commutes with G and E.) Divide by W^{3V} a_1^V: (M+b_i)/W = 1-kappa c_i, so W^{-3n_s} G_B = G(kappa). The trace is cyclic. This proves (a) for real kappa in (0,1/2), and both sides are polynomials in kappa. (I also checked the formula numerically for random links, see section 7, item 7.)
(b) The convolution with a class function f is multiplication by (1/m) int f chi^{(m)} dg on V_m ⊗ V_m^*, and (1/m) int w chi^{(m)} dg = a_m. Lambda is a sum of trivial and adjoint representations at every site: Lambda(C^3) = 1 + 3 + 3 + 1. So an invariant vector at the site x needs that chi^{(m_x)} occurs in chi^{(m_{x-1})} or in chi^{(m_{x-1})} chi_1; hence m_x - m_{x-1} is even. X contains the U_x only through Ad(U_x), so it does not change the parity of the m_x; A and G change N by even numbers. For N = 0 the vectors are the functions of U that are invariant under gauge transformations of the ring, that is, the class functions of P. chi^{(m)}(P) lies in the m-th subspace for every link.
(c) The first formula is clear from G = prod kappa^{n_i}(1-kappa c_i)^{1-n_i}: n_i - (1-n_i) kappa c_i/(1-kappa c_i) = n_i/(1-kappa c_i) - kappa c_i/(1-kappa c_i). R_B = sum_{k>=1} kappa^k tr s^k, and tr s^k is a combination of tr T_1^r, |r| <= k. tr T_1^r = 0 if r is not a multiple of n_s. So tr s^k does not depend on U for k < n_s, and |tr s^k| <= 3 n_s always. Take rho_0 := sum_{k<n_s} kappa^k tr s^k; the rest is at most 3 n_s kappa^{n_s}/(1-kappa).
Put Q := A^* E A (independent of kappa) and T^ := Q^{1/2} G Q^{1/2}, a polynomial in kappa with the same non-zero eigenvalues as T~ = G^{1/2} Q G^{1/2}. d Tr T^^t = t Tr(T^^{t-1} Q^{1/2} dG Q^{1/2}) = t Tr( (QG)^t (N_B-R_B) ) dkappa/kappa = t Tr( T~^t (N_B-R_B) ) dkappa/kappa, because N_B - R_B commutes with G^{1/2}. If T^ phi = lam_0 phi, ||phi|| = 1, then psi := G^{1/2}Q^{1/2} phi satisfies T~ psi = lam_0 psi, ||psi||^2 = lam_0, and kappa dlam_0/dkappa = <phi, Q^{1/2} (kappa dG/dkappa) Q^{1/2} phi> = <psi, (N_B-R_B) psi>. QED

### 5.3 Bounds that hold for every gauge field

J(U;kappa) := det(1-kappa T_1). For n_s >= 3 the ring gives J = det_3(1 + kappa^{n_s} Ad P) = 1 + kappa^{n_s} chi_1(P) + kappa^{2n_s} chi_1(P) + kappa^{3n_s}, so |J-1| <= 4|kappa|^{n_s} for |kappa| <= 1/10.

**Lemma 17 (PROVED).** Let |kappa| <= 1/10, and let U be any gauge field on the ring.
(a) <0|X(U;kappa)|0> = J(U;kappa).
(b) If |kappa| n_s^{1/2} <= 1/20 (kappa complex), then || X(U;kappa) - |0><0| || <= 4 |kappa| n_s^{1/2}.
(c) For real kappa > 0 and 1 <= z <= 2 let X_z := A G z^N A^*. Then 0 <= X_z(U) <= (1+4 kappa^{n_s}) e^{6 kappa^2 n_s}.

*Proof.* *Planes and lines.* R^{3n_s} is an orthogonal sum of planes on which T_1 is a rotation by an angle theta_j in (0,pi), and of lines on which T_1 = ±1. Let c_j, c_j' be the annihilation operators of an orthonormal basis of the plane j, with the orientation such that (1/2) sum delta_{ab} c_a c_b = sigma_j c_j c_j', sigma_j := sin theta_j. On the lines delta = 0. All operators are even, so Lambda, A, G and X are tensor products over the planes and lines. On a plane s = cos theta_j =: c. Let |2> := c_j'^* c_j^*|0>; then c_j c_j'|2> = |0>, A|2> = |2> + sigma_j|0>, and G is (1-kappa c)^2 on |0>, kappa(1-kappa c) on the two states with one particle, kappa^2 on |2>. So the factor X_j is kappa(1-kappa c) on the states with one particle, and on the span of |0>, |2> it is the matrix

  [ p_j , sigma_j kappa^2 ; sigma_j kappa^2 , kappa^2 ],   p_j = (1-kappa c)^2 + sigma_j^2 kappa^2 = 1 - 2 kappa cos theta_j + kappa^2.

p_j is the determinant of 1-kappa T_1 on the plane. On a line X_j is 1∓kappa on |0> and kappa on the occupied state, and 1∓kappa is the determinant of 1-kappa T_1 on the line. This gives (a).
(b) Write X = J ⊗_j X^_j, X^_j = |0><0| + W_j. There are at most 3n_s factors, and |p_j| >= (1-|kappa|)^2 >= 0.81. So ||W_j|| <= 1.4|kappa|. For the matrix [1,q;q,r] with |q|,|r| <= 1.24|kappa|^2 and a unit vector (a,b): |a+qb|^2 + |qa+rb|^2 <= |a|^2(1+|q|^2) + 2|q|(1+|r|)|a||b| + (|q|^2+|r|^2)|b|^2 <= 1 + 4|q|^2 (use 2xy <= 2x^2 + y^2/2). So ||X^_j|| <= 1 + 4|kappa|^4, and the product of any of these norms is at most e^{12 n_s|kappa|^4} <= 1.01. Let Pi_j be the projection |0><0| in the factor j. For a vector f let f_j := Pi_1...Pi_{j-1}(1-Pi_j) f; the f_j are orthogonal to each other, and their sum is f - |0><0|f>. As ||X^_j(1-Pi_j)|| <= ||W_j||, ||⊗X^_i sum_j f_j|| <= 1.01·1.4|kappa| sum_j ||f_j|| <= 1.42 |kappa| (3n_s)^{1/2} ||f||. Moreover X^_j|0> = |0> + q_j|2>, so ||(⊗X^_i)|0> - |0>||^2 = prod(1+|q_j|^2) - 1 <= 3 n_s|kappa|^4. The sum of the two bounds is at most (2.46 + 1.74|kappa|)|kappa| n_s^{1/2}, and |J-1| ||⊗X^_i|| <= 5|kappa|^3. This proves (b).
(c) In X_z the matrix is [p+sigma^2(z^2-1)kappa^2, sigma z^2 kappa^2; sigma z^2kappa^2, z^2kappa^2]. It is >= 0, and a matrix [a,b;b,d] >= 0 with a > d has norm at most a + b^2/(a-d). Here this is at most p + 3kappa^2 + 16kappa^4/0.77 <= p + 3.21 kappa^2 <= p(1+4kappa^2). The states with one particle give z kappa(1-kappa c) <= p, the lines max(1∓kappa, z kappa) = 1∓kappa. The product over at most (3/2)n_s planes and over the lines is at most J e^{6kappa^2n_s}. QED

### 5.4 The spectrum

In the rest of section 5, c_11 > 0 is an absolute constant, 4c_11 <= 1/40, and we assume

  |kappa| n_s^{1/2} <= c_11,   x_2 n_s >= 1.      (5.2)

**Lemma 18 (PROVED).** (a) For complex kappa with (5.2), T(kappa) has on 𝓗_odd a simple eigenvalue lam_0(kappa) with |lam_0 - 1| <= 1/10, and the rest of the spectrum on 𝓗_odd lies in |z| <= 1/2. On 𝓗_even it has a simple eigenvalue lam_*(kappa) with |e^{x_2n_s} lam_* - 1| <= 1/10, and the rest of the spectrum on 𝓗_even lies in |z| <= (1/2) e^{-x_2n_s}. lam_0 and lam_* are analytic in kappa. For 0 < kappa they are the largest eigenvalues of T~ in the two sectors, and lam_0 >= 1, lam_* >= e^{-x_2n_s}.
From now on kappa > 0. Let psi_i be an orthonormal basis of eigenvectors of T~ (each in one of the sectors odd/even and with one parity of N), with eigenvalues lam_i; psi_0 and psi_* belong to lam_0 and lam_*.
(b) <psi_0,N psi_0> and <psi_*,N psi_*> are at most 10 kappa^2 n_s.
(c) sum_i lam_i |<m|psi_i>|^2 = <m|T~|m> for every m, and with

  B := 9 kappa^{2n_s} + 3 e^{-2x_2n_s}:   sum_{m>=3 odd} <m|T~|m> <= B,   sum_{m>=4 even} <m|T~|m> <= e^{-x_2n_s} B,   sum_{m even} <m|T~|m> <= 3 e^{-x_2n_s}.

*Proof.* (a) Let Pi_0 be the projection onto N = 0. It commutes with E, and T(kappa) = E Pi_0 + E^{1/2}(X - Pi_0)E^{1/2}. By Lemma 17(b) and Lemma 16(b) the second term has norm at most 1/40 on 𝓗_odd and at most e^{-x_2n_s}/40 on 𝓗_even. The first term is sum_m e^{-x_mn_s}|m><m|. On 𝓗_odd it has the simple eigenvalue 1, and the others are at most e^{-x_3n_s} <= e^{-2}; on 𝓗_even it has the simple eigenvalue e^{-x_2n_s}, and the others are at most e^{-x_4n_s} <= e^{-2}e^{-x_2n_s} (x_3 >= 2x_2, x_4 >= 3x_2 by Lemma 3(a)). For a self-adjoint operator plus a perturbation of norm eps the spectrum lies in the eps-neighbourhood of the unperturbed one, with the same multiplicities in separated parts. For kappa > 0, T and T~ have the same non-zero eigenvalues, also in the sectors (T = Y Y^*, T~ = Y^*Y with Y = E^{1/2}A G^{1/2}). By Lemma 17(a), lam_0 >= <1|T|1> = <1|J|1> = 1 + kappa^{3n_s} >= 1 and lam_* >= <2|T|2> = e^{-x_2n_s}<2|J|2> >= e^{-x_2n_s}, because int chi_1 dg = 0 and int chi_1 (chi^{(2)})^2 dg = 1.
(b) Let lam_0(z) be the norm of z^{N/2}T~z^{N/2} on 𝓗_odd, that is, the norm of E^{1/2}X_zE^{1/2}. By Lemma 17(c), lam_0(z) <= (1+4kappa^{n_s})e^{6kappa^2n_s} for 1 <= z <= 2. For integer t the function f(zeta) := Tr( (e^{zeta N/2}T~e^{zeta N/2})^t ) is entire and |f(zeta)| <= f(Re zeta) by Hoelder's inequality for the trace norms (write it as the trace of the t-th power of Y_1 e^{i Im zeta N} Y_1^*, Y_1 = T~^{1/2}e^{Re zeta N/2}). By the three lines theorem log f is convex on the real axis, and for t -> infinity log lam_0(e^zeta) is convex, too. Its derivative at zeta = 0 is <psi_0,N psi_0>. So <psi_0,Npsi_0> <= (log lam_0(2) - log lam_0(1))/log 2 <= (6kappa^2n_s + 4kappa^{n_s})/log 2 <= 10 kappa^2n_s. On 𝓗_even E <= e^{-x_2n_s} gives in the same way lam_*(z) <= e^{-x_2n_s}(1+4kappa^{n_s})e^{6kappa^2n_s}, and lam_*(1) >= e^{-x_2n_s}.
(c) The first formula is the spectral theorem. G^{1/2}|m> = g_0^{1/2}|m>, g_0 := det(1-kappa s) = exp(-sum_k kappa^k tr s^k/k). As in the proof of Lemma 16(c), g_0 = e^{-d_0+omega}, where d_0 := sum_{k<n_s} kappa^k tr s^k/k >= 0 is a number (tr s^k = 0 for odd k < n_s) and |omega| <= sum_{k>=n_s} 3n_s kappa^k/k <= 4kappa^{n_s}. So g_0^{1/2} = e^{-d_0/2}(1+omega'), |omega'| <= 3kappa^{n_s}. A does nothing on N = 0. So <m|T~|m> = ||E^{1/2}g_0^{1/2}|m>||^2 = sum_{m'} e^{-x_{m'}n_s}|<m'|g_0^{1/2}|m>|^2. For a set S of numbers m (of one parity), with Pi_S = sum_{m in S}|m><m|,

  sum_{m in S} <m|T~|m> = sum_{m'} e^{-x_{m'}n_s} ||Pi_S g_0^{1/2}|m'>||^2 <= (1+3kappa^{n_s})^2 sum_{m' in S} e^{-x_{m'}n_s} + 9kappa^{2n_s} sum_{m' not in S} e^{-x_{m'}n_s}

(m' of the same parity). For S = {3,5,...} only m' = 1 is not in S, for S = {4,6,...} only m' = 2. By Lemma 3(a), sum_{m>=3 odd}e^{-x_mn_s} <= sum_{j>=1}e^{-2jx_2n_s} <= 1.2 e^{-2x_2n_s}, and sum_{m>=4 even}e^{-x_mn_s} <= 1.2 e^{-3x_2n_s}. QED

### 5.5 The state with one unit of electric flux

[F]_k denotes the coefficient of kappa'^k. For k < 2n the coefficient [F_m]_k of the function of section 4.6 does not depend on n: only clusters with 2 sum_i s(𝖱_i) <= k contribute, and only the coefficients of zeta_m(𝖱) of orders <= k < 2n, that is, multisets Gamma with l(Gamma) <= k. So [F_m]_k is defined for all k.

**Lemma 19 (PROVED).** [F_2-F_1]_k = 0 for k < 4 and for odd k, [F_2-F_1]_4 = (h_2-h_1)/4, and for even k >= 6

  |[F_2-F_1]_k| <= C^k (1+k eta)^{k/4} eta^2 e^{0.065 x_2 k^2}.

*Proof.* The first statements are Lemma 12(d) and the fact that contractible walks have even lengths. Let k >= 6 be even. In 4.4-4.6 take k/2+1 in the place of n, that is, rectangles with half perimeter s <= k/2 and multisets with l(Gamma) < k+2; this does not change [F_m]_k. In the proof of Lemma 11(a),(b) the factor e^{x_m ab + 3 delta_1 eta ab} <= e^{1.04 x_m ab} occurs, and now ab <= s^2/4 <= sk/8. So with q := e^{0.065 x_2 k} (m = 2, m' = 1)

  |zeta_2(𝖱)|, |zeta_1(𝖱)| <= eta ab (20|kappa'|q)^{2s},   |zeta_2(𝖱) - zeta_1(𝖱)| <= C eta^2 (ab)^3 (20|kappa'|q)^{2s}   for 20|kappa'| <= 1.

The proof of Lemma 12(a) uses (a+1)(b+1) <= s^2 <= s·k/2 here and gives the criterion of Kotecky and Preiss if C k eta u^4 <= 1, u := 20e^{1/2}|kappa'|q <= 1/2. This is true for |kappa'| <= R_k := c_12 (1+k eta)^{-1/4} e^{-0.065x_2k}. The proof of Lemma 12(d) then gives |F_2-F_1| <= C eta^2 sum_{s>=2} s^7u^{2s} <= C eta^2 for |kappa'| <= R_k. Now use Cauchy's estimate. QED

**Lemma 20 (PROVED).** For every number C_10 there are W_1 and c_H > 0 such that the following is true. Let (5.1) hold, let x_2 n <= 3L + C_10 and n_s = n or n_s = 2n. Then

  kappa (d/dkappa) log(lam_*/lam_0) >= (1/4) n_s kappa^4 eta^2.

*Proof.* n_s kappa^2 <= 2c_H, so (5.2) holds if c_H is small, also for complex kappa' with |kappa'| <= rho := c_11 n_s^{-1/2}. Put Lambda(kappa') := log( e^{x_2n_s} lam_*(kappa')/lam_0(kappa') ). By Lemma 18(a) it is analytic for |kappa'| < rho, and |Lambda| <= 1.
*Step 1: [Lambda]_k = n_s [F_2-F_1]_k for k < n_s.* Let 𝒵^-(n_s,t) be the partition function 𝒵(n_s,t) with the weight w(-U_{p_0}) in the place of w(U_{p_0}) for one plaquette p_0. The substitution U_l -> -U_l moves the sign from p_0 to a neighbour and does not change Pf, nor the functions F_Gamma of section 4.4. So 𝒵^- does not depend on p_0. Since w(-g) = sum_m (-1)^{m-1} m a_m chi^{(m)}(g), the sign amounts to the insertion of (-1)^{m-1} in the trace of Lemma 16(a). So Tr_{𝓗_even} T^t = (𝒵 - 𝒵^-)/2 and Tr_{𝓗_odd} T^t = (𝒵 + 𝒵^-)/2. Let t >= 2n_s and k < n_s. A closed walk of length <= k is contractible, and the closures of a multiset Gamma with l(Gamma) = k are disjoint rectangles with half perimeters <= k/2 < n_s/2. Choose p_0 outside of them; then Lemma 9 gives the factor (-1)^{m-1} in the term m of (4.3). So, as in the proofs of Lemma 10 and Lemma 12(b),

  [Tr_{𝓗_even} T^t]_k = [ sum_{m even} e^{-x_m n_s t} e^{n_s t (f_0+F_m)} ]_k,   [Tr_{𝓗_odd} T^t]_k = [ sum_{m odd} e^{-x_mn_st} e^{n_st(f_0+F_m)} ]_k.

Let t -> infinity. On a closed disc in |kappa'| < rho the part T_r of T|𝓗_even that belongs to the rest of the spectrum satisfies |Tr T_r^t| <= ||T_r||_1 ||T_r^{t-1}|| <= C' (0.55 e^{-x_2n_s})^{t-1} with a number C' that does not depend on t (write T_r^{t-1} as an integral of the resolvent over |z| = 0.55e^{-x_2n_s}; the trace norm of T is bounded because E^{1/2} is a Hilbert-Schmidt operator). As |lam_*| >= 0.9e^{-x_2n_s}, (1/t) log( e^{x_2n_st} Tr_{𝓗_even}T^t ) -> log( e^{x_2n_s} lam_* ) uniformly, and so the Taylor coefficients converge. On the other side, |[F_m]_j| <= C_j e^{C_jx_m} (Lemma 12 with j in the place of n), so the terms with m >= 4 in the first sum, divided by e^{-x_2n_st}, have coefficients that tend to 0 like e^{-(x_4-x_2)n_st/2}. So [log(e^{x_2n_s}lam_*)]_k = n_s[f_0+F_2]_k. In the same way [log lam_0]_k = n_s[f_0+F_1]_k.
*Step 2.* By Step 1 and Lemma 19

  kappa Lambda'(kappa) = n_s kappa^4 (h_2-h_1) + sum_{6 <= k < n_s, even} k n_s [F_2-F_1]_k kappa^k + sum_{k >= n_s} k [Lambda]_k kappa^k.

(n_s >= 5, so k = 4 is always there.) By Lemma 8(c) the first term is at least (1/2) n_s kappa^4 eta^2.
*Second term.* For W >= W_1, x_2 n <= 3.1 L, and eta <= x_2/1.19, k < 2n give k eta <= 6L. Moreover 0.065 x_2k^2 <= 0.202 L k^2/n. For k = 6 this is at most 1.46 L, for 8 <= k < 2n at most 0.404 k L. So the second term is at most n_s eta^2 [ C L^{3/2} W^{-4.54} + sum_{k>=8} k (C L^{1/4} W^{-0.596})^k ] <= n_s eta^2 W^{-4.4}, which is at most 1/16 of n_s kappa^4eta^2.
*Third term.* By Cauchy's estimate |[Lambda]_k| <= rho^{-k}. Let q := kappa/rho = kappa n_s^{1/2}/c_11; q <= (2c_H)^{1/2}/c_11 <= 1/4 for small c_H. The third term is at most 2 n_s q^{n_s}. By Lemma 8(a), x_2 <= 2/beta; so eta >= min(1,x_2/2) >= 1/(2n) >= 1/(2n_s) by (5.1). So it is at most (1/8)n_s kappa^4 eta^2 if n_s^4 q^{n_s-4} <= c_11^4/64. For 5 <= n_s <= W we have q <= kappa^{1/2}/c_11, and the left side is at most 625 kappa^{1/2}/c_11 if W is large; for n_s > W it is at most n_s^4 4^{4-n_s}, which is small for W >= W_1.
Together: kappa Lambda' >= (1/2 - 1/16 - 1/8) n_s kappa^4 eta^2. QED

### 5.6 Proof of Theorem 2H

Let (5.1) hold, and let n_s be n or 2n, t = n. Write lam^_i := lam_i/lam_0, S_t := sum_{i != 0} lam^_i^t = Tr T~^t/lam_0^t - 1 (S_{2t} in the same way), and

  𝒮(n_s,t) := 2 log 𝒵(n_s,t) - log 𝒵(n_s,2t) = 2 log(1+S_t) - log(1+S_{2t}).

𝒵(n_1,n_2) is symmetric in its two arguments (exchange of the axes), so Phi = 2𝒮(n,n) + 𝒮(2n,n). It is enough to show kappa d𝒮/dkappa > 0 in the two cases.
*Step 1.* Put M_i := <psi_i,(N_B-R_B)psi_i> - <psi_0,(N_B-R_B)psi_0>. By Lemma 16(c)

  kappa d𝒮/dkappa = 2t sum_{i != 0} b_i lam^_i^t M_i,   b_i := 1/(1+S_t) - lam^_i^t/(1+S_{2t}).      (5.3)

(The sums converge absolutely, as |M_i| <= C n_s.) All b_i lie in [0.8,1] if S_t <= 1/10, because lam^_i^t <= S_t. As lam_0 >= 1, S_t <= 𝒵(n_s,t) - 1. By (3.1), 𝒵(n_s,t) = e^{Vf_0} (sum_m e^{-x_mV}) e^{E_1} with V = n_st, |E_1| <= C[kappa^4V + n_*(3kappa)^{n_*}]; |f_0| <= 50 kappa^4, kappa^4 V <= 2n^2kappa^4 <= 2c_H^2 (and 4c_H^2 for 2t), and sum_{m>=2}e^{-x_mV} <= 6e^{-x_2n^2} (Lemma 3(e)). So S_t, S_{2t} <= 1/10 if c_H is small and W_1 is large.
*Step 2 (which M_i can be negative).* Let p_i := sum_m |<m|psi_i>|^2 be the weight of psi_i in N = 0. N_B >= N/(1+kappa) >= (1-Pi_0)/(1+kappa). With Lemma 16(c), Lemma 18(b) and n_s kappa^2 <= 2c_H, for small c_H

  M_i >= (1-p_i)/(1+kappa) - 10kappa^2n_s/(1-kappa) - 14 n_s kappa^{n_s} >= (1-p_i)/(1+kappa) - 1/10.      (5.4)

So M_i < 0 implies p_i >= 7/8, and in any case M_i >= -1/10. As the vectors psi_i are an orthonormal basis, for i != 0 in 𝓗_odd, by Lemma 18(b),(c) and lam_0 >= 1,

  |<1|psi_i>|^2 <= 1 - |<1|psi_0>|^2 <= <psi_0,Npsi_0> + sum_{m>=3 odd}|<m|psi_0>|^2 <= 10kappa^2n_s + B <= 1/8,

and in the same way |<2|psi_i>|^2 <= 10kappa^2n_s + B <= 1/8 for psi_i != psi_* in 𝓗_even (lam_* >= e^{-x_2n_s}). So for all i != 0,* with M_i < 0 the weight in the |m> with m >= 3 (odd sector) or m >= 4 (even sector) is at least 3/4, and Lemma 18(c) gives, with sum a_i^t <= (sum a_i)^t for a_i >= 0,

  sum_{i odd, i != 0, M_i<0} lam_i^t <= (4B/3)^t,   sum_{i even, i != *, M_i<0} lam_i^t <= (4B/3)^t e^{-x_2n_st}.      (5.5)

*Step 3 (x_2 n <= 3L + C_10).* C_10 := log 30. By (5.3)-(5.5) and Lemma 20 (which says M_* >= (1/4)n_s kappa^4eta^2), lam_* >= e^{-x_2n_s},

  lam_0^t kappa d𝒮/dkappa /(2t) >= (1/5) n_s kappa^4 eta^2 e^{-x_2n_st} - (1/5)(4B/3)^t.

(In the last term the two sums of (5.5) were bounded together by 2(4B/3)^t, and |M_i| b_i <= 1/10.) Now (4B/3)^t <= (24 kappa^{2n_s})^t + (8e^{-2x_2n_s})^t. As eta >= 1/(2n) (proof of Lemma 20), it is enough that both terms are small compared with kappa^4 n^{-1} e^{-x_2n_st}. First, e^{x_2n_s} <= (30W^3)^{n_s/n}, so (24kappa^{2n_s}e^{x_2n_s})^t <= (C kappa^{2n_s-3n_s/n})^n <= (C kappa^7)^n (both for n_s = n and 2n), and this is at most kappa^{30}, while kappa^4n^{-1} >= kappa^6/c_H. Second, by (5.1), (8 e^{-x_2n_s})^t <= 8^n e^{-x_2n^2} <= (8e^{C_8})^n kappa^{2n-4}; divided by kappa^4n^{-1} this is at most n (C kappa^2)^n kappa^{-8}, which is largest for n = 5 and then equal to C'kappa^2. So kappa d𝒮/dkappa > 0 for W >= W_1.
*Step 4 (x_2 n > 3L + C_10).* Consider the sector of odd m and odd N. There p_i = 0 and M_i >= 1/(1+kappa) - 1/10 >= 1/2. Let |B_x> := c^*_{x,1}c^*_{x,2}c^*_{x,3}|1>, x = 1,...,n_s. These are orthonormal vectors in 𝓗_odd (three gluinos at one site in the colour singlet, no flux), E|B_x> = |B_x>. As A contains annihilation operators only, <B_x|A Psi> = <B_x|Psi> for Psi with N = 3. So <B_x|T~|B_x> = ||E^{1/2}AG^{1/2}|B_x>||^2 >= |<B_x|G^{1/2}|B_x>|^2 >= kappa^3 (1+kappa)^{-3} inf_U g_0(U) >= kappa^3/2, because g_0 >= exp(-2kappa^2n_s - 4kappa^{n_s}) (proof of Lemma 18(c); d_0 <= sum_{k>=2}3n_skappa^k/k). By Jensen's inequality the trace of T~^t in this sector is at least n_s (kappa^3/2)^t.
On the other side, all i with M_i < 0 in 𝓗_even (now with *) have p_i >= 7/8, so by Lemma 18(c) sum lam_i^t <= ((8/7)·3e^{-x_2n_s})^t <= (kappa^3/8)^t, as e^{-x_2n_s} <= e^{-x_2n} <= kappa^3/30. And 4B/3 <= 12kappa^{10} + 4kappa^6 <= kappa^3/8. So

  lam_0^t kappa d𝒮/dkappa/(2t) >= 0.8·(1/2) n_s (kappa^3/2)^t - (1/5)(kappa^3/8)^t > 0. QED (Theorem 2H)

*Remarks.* (1) The only place where n <= c_H W^2 is needed in an essential way is the vacuum: <psi_0,Npsi_0> has to be smaller than 1. For larger n the number of gluinos in the vacuum is extensive (about (3/2)kappa^2 n_s in this form of the operator), and (5.4) has to be replaced by a comparison of two extensive quantities.
(2) Pairs of gluinos with an electric string, their motion, the breaking of strings and so on never had to be discussed: all these states have N >= 1 and are on the good side of (5.4).

## 6. Theorem 2, third part: every beta and every n >= 5, with a bound for the mass that depends on beta only

(This section was written last. Its proof is complete.)

### 6.1 Statement and reduction

**Theorem 2P (PROVED).** There is an absolute number W_1 such that dPhi(n;beta,M)/dM < 0 for all beta > 0, all n >= 5 and all real M with

  W = M+2 >= W_1 (1+beta)^{12}.

By Theorem 2H it remains to treat n > c_H W^2. So in this section

  W >= W_1 (1+beta)^{12},   n > c_H W^2,   n_s in {n, 2n},   t = n   (in the last subsection; before that t >= 1 is any integer),      (6.1)

and W_1 may be increased a finite number of times. Put tau := e^{-x_3}. By Lemma 3, x_3 >= 2x_2 >= 2.38 eta >= 2.38/(1+beta) >= 2 (W_1 kappa)^{1/12}. So

  x_3 >= K_0 kappa^{1/12},  K_0 := 2W_1^{1/12} as large as we like,   x_2 n_s >= kappa^{1/12} c_H W^2 >= W^{1.9},   1+beta <= W^{1/12}.      (6.2)

Complex values kappa' of the hopping parameter with |kappa'| <= 2 kappa occur in estimates. The operators T, X, E, G, the spaces 𝓗_odd, 𝓗_even, the vectors |m>, the numbers lam_i (eigenvalues of T~, or of T, in the two sectors) are those of section 5.2.

*Idea.* The ring is now so long that the vacuum contains many virtual gluinos, and mean gluino numbers cannot be compared as in (5.4). But the ring is also so long, and the electric string so heavy on the scale of (6.2), that a convergent expansion in space and time exists. It gives the following picture. Let lam^_i = lam_i/lam_0 be an eigenvalue with lam^_i > kappa^3/4 (kappa^3 is about the eigenvalue of a baryon at rest, three gluinos at one site). Then, after the vacuum fluctuations are divided out, the state consists in most time layers of exactly one object, namely a pair of gluinos with an electric string of length r between them, with the weight kappa^2 tau^r, or three gluinos with a string, with the weight kappa^3 tau^r. Every layer with a different content costs a factor of at most kappa^{3.05} and is therefore rare compared with kappa^3/4. So 1/lam^_i is a number z for which a certain hermitian matrix z D^{1/2}(1+small)D^{1/2} has the eigenvalue 1, D the diagonal matrix of the weights. Its derivative with respect to log kappa is 2 or 3 times the matrix itself, up to small errors. So lam^_i grows at least like kappa^{1.9}. The eigenvalues below kappa^3/4 are beaten by the baryon.

### 6.2 Normal form of the transfer operator, cross-sections

For d >= 1 and a site x of the ring let R_{x,d} = R_{x,d}(U) = ± Ad(U_x U_{x+1} ... U_{x+d-1}) be the 3 x 3 matrix with (T_1^d f)_x = R_{x,d} f_{x+d} (sites modulo n_s; d >= n_s is allowed). Let

  h := sum_x sum_{d>=1} (kappa^d/2) ( c^*_x·R_{x,d} c_{x+d} + c^*_{x+d}·R_{x,d}^T c_x ),   K := sum_x sum_{d>=1} (kappa^d/2) c_x·R_{x,d} c_{x+d},   K^+ := sum_x sum_{d>=1} (kappa^d/2) (c_x·R_{x,d}c_{x+d})^*,

  F = F(U;kappa) := J(U;kappa) :exp( K^+ + h + K ): ,

where : : is normal ordering (creation operators to the left), J = det(1-kappa T_1) as in section 5.3.

**Lemma 21 (PROVED).** For |kappa| <= 1/10, X = A G A^* = kappa^{N/2} F kappa^{N/2} (N changes by even numbers only, so only integer powers of kappa occur). So with D := kappa^N E

  T = D^{1/2} F D^{1/2},   T^t = D^{1/2} F (D F)^{t-1} D^{1/2}.      (6.3)

For 0 < kappa <= 1/10, ||F(U;kappa)|| <= e^{6 kappa n_s} for every U.

*Proof.* sum_{d>=1} kappa^d (T_1^d ± T_1^{-d})/2 is equal to Y-1 for the sign + and to C for the sign -, where Y, C := (1/2)[ (1-kappa T_1)^{-1} ± (1-kappa T_1^T)^{-1} ]. So h = c^*·(Y-1)c and K = (1/2) sum_{ij} C_ij c_i c_j (use c_{x+d}·R^Tc_x = -c_x·Rc_{x+d}), and :exp(h): = Gamma(Y). As in the proof of Lemma 17 everything is a tensor product over the planes and lines of T_1. On a plane T_1 = c + sigma ε, c = cos theta_j, sigma = sin theta_j, ε^2 = -1 the generator of the rotations, and (1-kappa T_1)^{-1} = (1 - kappa c + kappa sigma ε)/p with p = 1 - 2 kappa c + kappa^2, the factor of J. So Y = y := (1-kappa c)/p and K = k c_jc_j' with k := kappa sigma/p. On the span of |0>, |2>

  p [1,0;k,1] diag(1,y^2) [1,k;0,1] = [ p , kappa sigma ; kappa sigma , p(k^2+y^2) ] = [ p , kappa sigma ; kappa sigma , 1 ],      (6.4)

because kappa^2sigma^2 + (1-kappa c)^2 = p; on the two states with one particle F is p y = 1-kappa c. With kappa^{N/2} from both sides this is the factor X_j of the proof of Lemma 17. On a line T_1 = ±1, F is 1∓kappa on |0> and (1∓kappa)(1∓kappa)^{-1} = 1 on the occupied state, and kappa^{N/2}Fkappa^{N/2} agrees with X_j again. This proves the first statement; E commutes with kappa^N. The norm of (6.4) is at most max(p,1) + kappa <= 1+4kappa, a line gives at most 1+kappa <= (1+4kappa)^{1/2}, and there are 3n_s modes. QED

*Arcs and islands.* For two sites u, v of the ring let [u,v] be the closed arc with the sites u, u+1, ..., v; |[u,v]| is the number of its links, 0 <= |[u,v]| <= n_s-1. The full ring is an arc, too, with n_s links. Two arcs *meet* if they have a common site. An *island* I is an arc arc(I) together with numbers k_x in {0,1,2,3} for the sites x of the arc, of one of the following types:
(i) arc(I) = one site u, k_u = 3;   (ii) arc(I) = [u,v], 1 <= |[u,v]| <= n_s - 1, k_u, k_v in {1,2};   (iii) arc(I) = the full ring.
|I| := |arc(I)|, k(I) := sum_x k_x. A *cross-section* 𝒳 is a finite set (possibly empty) of islands whose arcs pairwise do not meet. 𝓗(𝒳) is the space of the vectors in 𝓗_odd with N_x = k_x on the sites of the islands, N_x = 0 on the other sites, m_l >= 3 on the links of the islands and m_l = 1 on the other links. (m_l is the label of Lemma 16(b); it is odd here.) Pi(𝒳) is the projection onto it.

**Lemma 22 (PROVED).** (a) 𝓗_odd is the orthogonal sum of the 𝓗(𝒳). D commutes with the Pi(𝒳), and ||D Pi(𝒳)|| <= prod_{I in 𝒳} |kappa|^{k(I)} tau^{|I|}.
(b) Let 𝒳 consist of one island I that is not the full ring, with k(I) = 2 or 3. Then dim 𝓗(𝒳) = 1, and D = kappa^{k(I)} tau^{|I|} on it. Every island of type (i) or (ii) has k(I) >= 2, and if k(I) = 2, it is a *pair*: |I| >= 1 and k_u = k_v = 1.
(c) For 0 < kappa <= 1/W_1, Tr_𝓗 T^2 <= 2(1+beta) e^{13 kappa n_s}.

*Proof.* The numbers N_x and m_l have sharp values on suitable subspaces of L^2 ⊗ Lambda, and gauge transformations commute with them. The dimension of the space of the invariant vectors with given values is prod_x dim Inv( V_{m_{x-1}} ⊗ V^{(N_x)} ⊗ V_{m_x} ), m_x the label of the link between x and x+1, where V_m is the irreducible representation of dimension m, V^{(0)} = V^{(3)} = V_1 and V^{(1)} = V^{(2)} = V_3 (the exterior powers of the adjoint representation). Each factor is 0 or 1. It is 1 for N_x in {0,3} if and only if m_{x-1} = m_x, and for N_x in {1,2} if and only if |m_{x-1}-m_x| <= 2, m_{x-1}-m_x is even and not m_{x-1} = m_x = 1.
(a) Consider the links with m_l >= 3. The connected components of the union of these links are arcs or the full ring. At the ends u, v of such an arc one of the two labels is 1 and the other one is not, so N_u, N_v in {1,2}. An occupied site that does not belong to one of the arcs has m_{x-1} = m_x = 1, so N_x = 3. This is a cross-section. E = prod_l e^{-x_{m_l}} <= tau on every link with m_l >= 3 (m_l odd) and = 1 for m_l = 1.
(b) If k(I) <= 3 and the type is (ii), then k_x = 0 in the interior of the arc except for at most one site w with k_w = 1, and then k_u = k_v = 1. The label is 3 on the links next to u and v, because V_1 ⊗ V_3 = V_3, and it is constant where N_x = 0. So it is 3 on all links, and every factor Inv is one-dimensional (V_3 ⊗ V_3 ⊗ V_3 contains V_1 once). The rest is clear.
(c) By (6.3) and Hoelder's inequality for the trace norms ||T||_2 <= ||D^{1/2}||_4^2 ||F||, so Tr T^2 <= Tr D^2 · e^{12 kappa n_s}. Tr D^2 is the sum of kappa^{2 sum N_x} e^{-2 sum_l x_{m_l}} over the admissible values, in both sectors. Choose the label m of one link and go around the ring: at every site there is at most one choice for the next label if N_x in {0,3} and at most three if N_x in {1,2}. So Tr D^2 <= (1 + 3kappa^2 + 3kappa^4 + kappa^6)^{n_s} sum_m e^{-2x_m}, and by Lemma 3(a),(c) the last sum is at most 1/(1-e^{-2x_2}) <= 1 + 1/(2x_2) <= 2(1+beta). QED

### 6.3 Expansion in space and time

A *source* is a vector s in some 𝓗(𝒳), 𝒳 not empty; its arcs are the arcs of the islands of 𝒳. For an integer t >= 1, two sources s, s' and numbers ε, ε' put

  Z_t(ε,ε') := <1|F(DF)^{t-1}|1> + ε <s|F(DF)^{t-1}|1> + ε' <1|F(DF)^{t-1}|s'> + ε ε' <s|F(DF)^{t-1}|s'>.      (6.5)

(|1> is the vector |m> with m = 1: no gluino, no flux.) For complex kappa' the operators D = kappa'^N E and F = F(U;kappa') are used; then (6.5) is analytic in kappa' for |kappa'| <= 1/10.
*Expansion of F.* Let b = (x,d,i), x a site, d >= 1, i = 1,...,4, and let O_b be the operator c^*_x·R_{x,d}c_{x+d}, c^*_{x+d}·R^T_{x,d}c_x, c_x·R_{x,d}c_{x+d}, (c_x·R_{x,d}c_{x+d})^* for i = 1,2,3,4. arc(b) := [x,x+d] for d < n_s, and the full ring for d >= n_s. O_b acts on the Fock spaces of the sites x and x+d and multiplies with functions of the U_l, l in arc(b). A *slab element* is a pair (b,nu), nu = 1,2,3,..., with the arc of b, or the symbol 𝔧 with the full ring as its arc. Then

  F = sum_B O_B,   O_B := (J-1)^{[𝔧 in B]} :prod_{(b,nu) in B} ((kappa^d/2) O_b)^nu/nu!: ,      (6.6)

the sum over all finite sets B of slab elements in which no b occurs with two different nu. O_b is a sum of nine terms, each of them an entry of the orthogonal matrix R_{x,d} times a product of two Fermi operators, and a normal ordered monomial of Fermi operators has a norm <= 1. So ||O_B|| <= prod_{e in B} w_0(e) with w_0(b,nu) := (5|kappa|^d)^nu/nu!, w_0(𝔧) := 4|kappa|^{n_s}.
*Expansion of D.* On 𝓗_odd, D = sum_𝒳 D Pi(𝒳) by Lemma 22(a). Inserting both sums, each of the four matrix elements in (6.5) is a sum of terms

  <s or 1| O_{B_{t-1/2}} D Pi(𝒳_{t-1}) O_{B_{t-3/2}} ... D Pi(𝒳_1) O_{B_{1/2}} |s' or 1>.      (6.7)

*Elements and links.* An *element* is a slab element at a time u in {1/2, 3/2, ..., t-1/2}, or an island at a time u in {1,...,t-1}, or the source s' at the time 0, or the source s at the time t. Two elements at the times u, u' are *linked* if their arcs meet (for a source: at least one of its arcs) and either |u-u'| <= 1/2, or u, u' are both integers with |u-u'| <= 1. (So elements at different half-integer times are never linked.) A *configuration* is a finite set of elements in which two islands at the same time are not linked and no b occurs twice at the same time. The terms (6.7) correspond one to one to the configurations. A *polymer* is a non-empty configuration that is connected with respect to links. Two polymers are *compatible* if no element of one is linked to (or equal to) an element of the other. The *activity* zeta(q) of a polymer q is the term (6.7) of the configuration q, with a factor ε for s and ε' for s'.

**Lemma 23 (PROVED).** (a) If a configuration Gamma has the connected components q_1,...,q_r, its term (with the factors ε, ε') is prod_i zeta(q_i). So Z_t(ε,ε') is the sum of prod_i zeta(q_i) over all sets {q_1,...,q_r}, r >= 0, of pairwise compatible polymers.
(b) |zeta(q)| <= prod_{e in q} w_0(e), where w_0(I) := |kappa|^{k(I)} tau^{|I|} for islands, w_0(s) := |ε| ||s||, w_0(s') := |ε'| ||s'||.
(c) zeta(q) = 0 if q consists only of slab elements (b,nu). If zeta(q) != 0, then the parity of the sum of the k(I) over the islands of q at the integer time j does not depend on j in {0,...,t}; here the ends are included, with the islands of the source if it is in q, and with 0 if not.

*Proof.* (a) Work in the tensor product 𝓚 of the Fock spaces Lambda_x of the sites and of the spaces L^2_+(SU(2)) (functions with odd m) of the links. Its factors are denoted by f; e_f is the vacuum |0>_x or the constant function 1. So |1> = ⊗ e_f. In a configuration a factor f is *excited* at the integer time j if it is an occupied site (k_x >= 1) or a link of one of the islands at the time j (of the islands of the source, for j = 0, t). In (6.7) the operator D Pi(𝒳_j) is the tensor product over f of operators A_{f,j}; if f is not excited at the time j, then A_{f,j} = |e_f><e_f| (for a link because the functions with m_l = 1 are the constants; at the ends one has the vector e_f). For each f consider the maximal intervals S of time between consecutive integer times at which f is not excited (or at which f is excited but which are the ends 0 or t). Because of the rank one projections, (6.7) does not change if f is replaced by independent copies f_S, one for each S, each with e_f as initial and final vector (or with the vector of the source), and if an operator at a time u in S acts on the copy f_S.
*If two elements e, e' of Gamma act on the same copy f_S, they belong to the same component.* Let u <= u' be their times. f is excited at all integer times strictly between the ends of S, so at each of these times there is an island (or a source) of Gamma whose arc contains f; two consecutive ones are linked, and a slab element that acts on f is linked to the islands with f in their arcs at the next and at the previous integer time in S, and to the other slab elements at the same time that act on f. So e and e' are connected by a chain of links.
So the operators that belong to different components act on different copies. O_B at a fixed time is the product of the operators of the components: the O_b are even, those of different components act on disjoint sets of sites, so the normal ordered product factorizes; and if 𝔧 is in B, all elements at this time and at the neighbouring times belong to one component. So (6.7) is the product over the components of expectations, and the factor of the component q_i is zeta(q_i), because all other copies contribute <e_f|e_f> = 1. The second statement follows, since the unions of pairwise compatible polymers are exactly the configurations, and the polymers are their components.
(b) is clear from the norms of the operators. (c) If there are only elements (b,nu), then all islands are missing, and (6.7) is a product of factors <1|O_{B_u}|1> = 0 (B_u not empty for at least one u; a normal ordered product of at least one pair of Fermi operators has the vacuum expectation 0). The O_B change N by even numbers. QED

*Time reversal.* For real kappa, D and F are self-adjoint, and O_B^* = O_{B^*}, where B^* arises from B by the exchange of i = 1 with 2 and of 3 with 4. So the reflection u -> t-u, together with this exchange and with the exchange of s and s', maps polymers to polymers, preserves arcs and links, and maps zeta(q) to its complex conjugate (for real ε, ε').      (6.8)

### 6.4 Weights and convergence

Fix a real kappa = 1/W with (6.2). The following weights bound the w_0 of Lemma 23(b) for all complex kappa' with |kappa'| <= 2kappa:

  w(b,nu) := (5(2kappa)^d)^nu/nu!,   w(𝔧) := 4(2kappa)^{n_s},   w(I) := (2kappa)^{k(I)} tau^{|I|}.

The weights with a star are larger. They are what is left when a part of the smallness has been used for other purposes:

  w*(b,nu) := (5(2kappa)^{d/2})^nu/nu!,   w*(𝔧) := kappa^{n_s/2},   w*(I) := kappa^{0.15 k(I)} tau^{0.15|I|}.

|e| denotes the number of links of arc(e), and a(e) := kappa^{0.1}(1+|e|); for a source a(s) := kappa^{0.1} sum_{I in 𝒳} (1+|I|).
An island is *free* if it is not the full ring, k(I) in {2,3}, and tau^{|I|} >= kappa^2. 𝔉_2 and 𝔉_3 are the sets of the free islands with k(I) = 2 and 3 (pairs with a string of at most 2L/x_3 links; baryons with such strings). By Lemma 22(b) a free island X has a one-dimensional space 𝓗({X}); let |X> be a unit vector in it, and D(X) := kappa^{k(X)}tau^{|X|} the value of D. Put v_even := kappa^{0.3}, v_odd := kappa^{0.4}.

**Lemma 24 (PROVED).** Let (6.2) hold.
(a) Let A be an arc. The sum of w*(e)e^{2a(e)} over all islands e whose arcs meet A, and the same sum over all slab elements e, is at most (1/10)kappa^{0.1}(1+|A|).
(b) v_even sum_{X in 𝔉_2 meets A} e^{2a(X)} + v_odd sum_{X in 𝔉_3 meets A} e^{2a(X)} <= (1/10)kappa^{0.1}(1+|A|). For free X, a(X) <= 1/10.
(c) Let I_1,...,I_p, p >= 1, be islands (repetitions are allowed), k := sum_i k(I_i). Exclude the case that p = 1 and I_1 is free. Then prod_i w(I_i) <= kappa^{3.05} v prod_i w*(I_i), with v = v_even for even k and v = v_odd for odd k.

*Proof.* (a) *Islands of type (ii)* with r links. The sum over the k_x at the two ends is at most (2kappa^{0.15})^2, at each interior site at most 1+2kappa^{0.15}. As 4kappa^{0.1} <= 0.05 x_3 by (6.2), the sum of w* e^{2a} over the islands with a given arc of r links is at most 5 kappa^{0.3} e^{-0.1x_3r}. At most |A|+r+1 <= (|A|+1)(r+1) arcs of r links meet A, and sum_{r>=0}(r+1)y^r = (1-y)^{-2}; with y = e^{-0.1x_3}, 1-y >= 0.09 min(1,x_3) >= 0.09 kappa^{1/12}. So these islands contribute at most 620 kappa^{0.3-1/6}(|A|+1), and 0.3-1/6 > 0.13. *Type (i):* at most 2kappa^{0.45}(|A|+1). *Type (iii):* at most e^{2kappa^{0.1}(1+n_s)} (1+2kappa^{0.15})^{n_s} tau^{0.15n_s} <= 2e^{-0.1x_3n_s} <= kappa by (6.2).
*Slab elements.* For given d there are four values of i, at most |A|+d+1 values of x for d < n_s and n_s <= d values for d >= n_s, and sum_nu (5(2kappa)^{d/2})^nu/nu! <= 6(2kappa)^{d/2}. So the sum is at most (|A|+1) sum_{d>=1} 24(d+1)(2kappa)^{d/2}e^{2kappa^{0.1}(1+d)} + kappa <= 100 kappa^{1/2}(|A|+1). The claim holds for W >= W_1.
(b) A free island has r <= R := 2L/x_3 <= L kappa^{-1/12} links. So a(X) <= kappa^{0.1}(1+L kappa^{-1/12}) <= 1/10. An arc with r links carries at most one free pair and r+1 free islands with k = 3 (one for r = 0; for r >= 1 the occupation numbers (2,1), (1,2) at the ends, or 1 at both ends and at one of r-1 interior sites). So the left side is at most 2(|A|+1)[ v_even (R+1)^2 + v_odd (R+1)^3 ] <= 2(|A|+1)[ kappa^{0.3-1/6}(L+1)^2 + kappa^{0.4-1/4}(L+1)^3 ].
(c) w(I)/w*(I) = (2kappa^{0.85})^{k(I)} tau^{0.85|I|} <= 1. If one of the islands is the full ring, the product of the quotients is at most e^{-0.85x_3n_s} <= kappa^4. Otherwise every k(I_i) >= 2 (Lemma 22(b)). If k >= 4 is even, the product is at most 16kappa^{3.4} <= kappa^{3.35}, and if k >= 5 is odd, at most 32kappa^{4.25} <= kappa^{3.45}. If k is 2 or 3, then p = 1, and I_1 is not free, so tau^{|I_1|} < kappa^2, and the quotient is at most 4kappa^{1.7+1.7} <= kappa^{3.35} for k = 2 and at most 8kappa^{2.55+1.7} <= kappa^{3.45} for k = 3. QED

*Clusters.* A cluster 𝒞 is a finite family of polymers (repetitions allowed; the polymer q occurs 𝒞(q) times) such that the graph G(𝒞), with the members of the family as vertices and an edge between any two members that are not compatible (two copies of the same polymer are not compatible), is connected. phi(𝒞) := phi^T(𝒞) prod_q zeta(q)^{𝒞(q)}, phi^T(𝒞) := [prod_q 1/𝒞(q)!] sum_G (-1)^{number of edges of G}, the sum over the connected subgraphs G of G(𝒞) that contain all vertices. An element is said to occur in 𝒞 if it belongs to one of the polymers of 𝒞.

**Lemma 25 (PROVED).** Consider the polymers in a strip 0 <= u <= t, where the elements at the time t are either one source s or all free islands X in 𝔉_2 (or all X in 𝔉_3), regarded as sources |X>, and the one at the time 0 is a source s'. Give the islands and slab elements the weights w*, the free islands X at the time t the weights v_even (or v_odd), and s, s' weights w*(s), w*(s') with w*(s)e^{2a(s)} <= kappa^{0.1}/10 and the same for s'. Put w*(q) := prod_{e in q} w*(e), a(q) := sum_{e in q} a(e). Then for every element e_0 and for every polymer q

  sum_{q' contains e_0} w*(q') e^{a(q')} <= w*(e_0) e^{2a(e_0)},   sum_{q' not compatible with q} w*(q') e^{a(q')} <= a(q),      (6.9)

and for activities with |zeta(q)| <= w*(q) the logarithm of the polymer partition function is the absolutely convergent sum of all phi(𝒞), and

  sum_{𝒞 in which e_0 occurs} |phi^T(𝒞)| prod_{q} w*(q)^{𝒞(q)} <= w*(e_0) e^{2a(e_0)}.      (6.10)

*Proof.* The elements that are linked to a given element e lie at no more than 5 different times (at the time of e and at most four neighbouring ones). By Lemma 24(a),(b), summed over the arcs of e if e is a source, and by the assumption on the sources,

  sum_{e' linked to e, or e' = e} w*(e')e^{2a(e')} <= a(e)/2.      (6.11)

*First bound in (6.9).* Let S_m(e_0) be the sum of w*(q')e^{a(q')} over the polymers q' that contain e_0 and have at most m elements. If e_0 is removed from q', the rest falls into connected components, and each of them contains an element that is linked to e_0. So S_m(e_0) <= w*(e_0)e^{a(e_0)} exp( sum_{e' linked to e_0} S_{m-1}(e') ), and S_m(e_0) <= w*(e_0)e^{2a(e_0)} follows by induction from (6.11). *Second bound.* If q' is not compatible with q, it contains an element e' that is linked or equal to an element e of q. So the sum is at most sum_{e in q} a(e)/2. This is the criterion of Kotecky and Preiss (CMP 103 (1986) 491), and it gives the convergence and sum_{𝒞 contains q}|phi^T(𝒞)| prod w* <= w*(q)e^{a(q)}. Sum over q that contains e_0. QED

### 6.5 Free layers and the renewal formula

For sources s, s' let C_t(s,s') := the derivative d^2 log Z_t/(dε dε') at ε = ε' = 0, that is,

  C_t(s,s') = <s|F(DF)^{t-1}|s'>/z_t - <s|F(DF)^{t-1}|1><1|F(DF)^{t-1}|s'>/z_t^2,   z_t := <1|F(DF)^{t-1}|1>.      (6.12)

Let 𝒞 be a cluster in the strip 0 <= u <= t in which s and s' occur exactly once each (that is, they belong to one member of the family each). An integer time j, 0 < j < t, is *free* in 𝒞 if exactly one island occurs in 𝒞 at the time j, counted with the multiplicities 𝒞(q), and if this island is free in the sense of 6.4. Define b_t(s,s') as the sum of phi(𝒞) (with ε = ε' = 1) over the clusters in which s and s' occur exactly once and no time 0 < j < t is free. If s' (or s) is the vector |X> of a free island, write b_t(s,X) and so on.

**Lemma 26 (PROVED).** Let |kappa'| <= 2kappa.
(a) C_t(s,s') is the sum of phi(𝒞) (with ε = ε' = 1) over all clusters in the strip in which s and s' occur exactly once each. At every integer time 0 < j < t at least one island occurs in such a cluster.
(b) C_t(s,s') = b_t(s,s') + sum_{m>=1} sum_{0<j_1<...<j_m<t} sum_{X_1,...,X_m free} b_{t-j_m}(s,X_m) D(X_m) b_{j_m-j_{m-1}}(X_m,X_{m-1}) D(X_{m-1}) ... D(X_1) b_{j_1}(X_1,s').
(c) b_t(X,X') = 0 if k(X) - k(X') is odd. For real kappa, b_t(X,X') is the complex conjugate of b_t(X',X).

*Proof.* (a) By Lemma 23, Z_t(ε,ε') is the partition function of the polymers, and |zeta(q)| <= w*(q) if |ε|, |ε'| are small. So Lemma 25 applies, log Z_t is the sum of all phi(𝒞), and phi(𝒞) is proportional to ε^{i}ε'^{i'}, where i, i' count how often s, s' occur. If no island occurs at the time j, then no element at a time < j is linked to an element at a time > j (their times differ by more than 1, or they are j-1/2 and j+1/2). So every polymer of 𝒞 lies on one side of j, polymers on different sides are compatible, and G(𝒞) is not connected, because s' and s lie on different sides.
(b) Let j be free in 𝒞, with the island X. Exactly one member q of the family contains (X,j), and 𝒞(q) = 1. An element of q at a time < j and one at a time > j are not linked. So the elements of q at the times <= j form a connected set q^<, and those at the times >= j a connected set q^>. If X is regarded as the source |X> at the upper end of the strip [0,j], and at the lower end of the strip [j,t], then q^< and q^> are polymers in these strips. By Lemma 22(b), D Pi({X}) = D(X)|X><X|, and so zeta(q) = zeta(q^>) D(X) zeta(q^<). All other members of 𝒞 lie strictly on one side of j. So 𝒞 is divided into a family 𝒞^< in [0,j], with q^< in the place of q, and a family 𝒞^> in [j,t]. Two members on the same side are compatible if and only if they are compatible in the strip, also if one of them is q (replaced by q^< or q^>); two members different from q on different sides are compatible. So G(𝒞) is the union of the graphs G(𝒞^<) and G(𝒞^>), which have exactly one vertex in common, q^< = q^> = q. Hence both are connected, and the connected subgraphs of G(𝒞) with all vertices are exactly the unions of two such subgraphs of G(𝒞^<) and G(𝒞^>). The multiplicity of q is 1, and the other multiplicities do not change. So phi^T(𝒞) = phi^T(𝒞^<) phi^T(𝒞^>) and phi(𝒞) = phi(𝒞^>) D(X) phi(𝒞^<). Conversely, two clusters in the strips [0,j] and [j,t] in which the source |X> at the common end occurs exactly once can be glued in this way, and j is free in the result. If this is done at all free times of 𝒞, one gets (b); the sums are absolutely convergent, and only finitely many X exist on the ring.
(c) By Lemma 23(c) the polymer that contains the source with odd k has odd total occupation numbers at both ends, so the other source has odd k, too, if the activity is not 0. The second statement follows from (6.8), since phi^T depends only on the links. QED

**Lemma 27 (PROVED).** Let |kappa'| <= 2kappa. For all free islands X' and k >= 2

  sum_{X free} |b_k(X,X')| <= 1.3 kappa^{3.05(k-1)},   sum_{X free} |b_1(X,X') - delta_{XX'}| <= 2 kappa^{0.1},

and the same with X and X' exchanged. For arbitrary sources s, s' there is a number K (it depends on s, s', kappa, n_s, but not on k and kappa') such that |b_k(s,s')| <= K kappa^{3.05(k-1)} for all k >= 1.

*Proof.* Let 𝒞 be a cluster that contributes to b_k(X,X'), phi(𝒞) != 0. By Lemma 26(c) all X with k(X) - k(X') even are in one set 𝔉_2 or 𝔉_3; let v be the corresponding v_even or v_odd. Let 0 < j < k be an integer time. The islands that occur at the time j, with multiplicities, form a non-empty family (Lemma 26(a)) that does not consist of one free island. By Lemma 23(c), applied to all members of 𝒞, its total occupation number has the parity of k(X'). So by Lemma 24(c) the product of their weights w is at most kappa^{3.05}v times the product of their weights w*. For slab elements w <= w*. Hence

  |phi(𝒞)| <= (kappa^{3.05}v)^{k-1} |phi^T(𝒞)| prod w*(e),

the product over all occurrences of islands and slab elements. Now use (6.10) with e_0 = X', where the source X' has the weight ϑ := kappa^{0.1}/20 (ϑ e^{2a(X')} <= kappa^{0.1}/10 by Lemma 24(b)) and the free islands X at the time k have the weights v. The clusters in which X' and one X occur exactly once each contribute to the left side of (6.10) a factor ϑ v each, so sum_X sum_𝒞 |phi^T(𝒞)| prod w*(e) <= v^{-1}e^{2a(X')} <= 1.3 v^{-1}. For k >= 2 this gives the first bound, as v^{k-2} <= 1.
Let k = 1. The only elements besides the sources are slab elements at the time 1/2. The clusters without slab elements exist only if X and X' meet; they are the one polymer {X,X'} with the activity <X|X'> = delta_{XX'}, and the pair of polymers {X}, {X'}, whose activities are <X|1> = 0 and <1|X'> = 0. So they give delta_{XX'}. In all other clusters there is at least one slab element, and w(e) <= (2kappa)^{1/2}w*(e) for every slab element. So the rest of the sum is at most (2kappa)^{1/2}·1.3v^{-1} <= 2kappa^{0.1}.
The bounds with X and X' exchanged are proved in the same way (the weights and links are symmetric under u -> k-u). For arbitrary sources give them the weights kappa^{0.1}e^{-2a(s)}/10 and kappa^{0.1}e^{-2a(s')}/10, and repeat the argument. QED

### 6.6 The eigenvalues above kappa^3/4

Let 𝔉 := 𝔉_2 ∪ 𝔉_3, a finite set. For |z| <= 8kappa^{-3} let b^(z) := sum_{k>=1} z^k b_k, a matrix on C^𝔉; for sources s, s' let b^(z)(s,s'), b^(z)(s,X), b^(z)(X,s') be the analogous sums. By Lemma 27 all series converge for |z| <= 8 kappa^{-3}, since 8kappa^{0.05} < 1, and b^(z) = z(1+omega(z)) with omega = (b_1-1) + sum_{k>=2} z^{k-1}b_k. By Schur's test (the row sums and the column sums of the moduli bound the norm) and Lemma 27

  ||omega||, ||z domega/dz||, ||kappa domega/dkappa|| <= δ := 12 kappa^{0.05}   for |z| <= 8kappa^{-3};      (6.13)

for the last one use Cauchy's estimate in the disc |kappa'-kappa| < kappa, where the first bound holds, too. By Lemma 26(c), omega commutes with the decomposition into 𝔉_2 and 𝔉_3, and it is a hermitian matrix for real z and kappa. Let D be the diagonal matrix with the entries D(X) = kappa^{k(X)}tau^{|X|} and

  𝓑(z) := D^{1/2} b^(z) D^{1/2} = z D^{1/2}(1+omega(z))D^{1/2}.

Lemma 26(b) says that as power series in z

  sum_{t>=1} z^t C_t(s,s') = b^(z)(s,s') + b^(z)(s,·) D^{1/2} (1-𝓑(z))^{-1} D^{1/2} b^(z)(·,s').      (6.14)

The right side is a meromorphic function in |z| < 8kappa^{-3}, and it is analytic at every z_0 for which 1 is not an eigenvalue of 𝓑(z_0). As D <= kappa^2, ||𝓑(z)|| < 1 for |z| <= 1/(1.5kappa^2). So |C_t(s,s')| <= K(1.5kappa^2)^t for all t, with K independent of t.      (6.15)

**Lemma 28 (PROVED).** Let kappa be real, with (6.2).
(a) The largest eigenvalue lam_0 of T on 𝓗_odd is simple, lam_0 >= 1, and its eigenvector v_0 has <1|v_0> != 0. All other eigenvalues lam_i of T, in both sectors, satisfy lam^_i := lam_i/lam_0 <= 1.5kappa^2.
(b) If i != 0 and lam^_i > kappa^3/4, then v_i belongs to 𝓗_odd, and 1 is an eigenvalue of 𝓑(1/lam^_i).
(c) There is an i != 0 with lam^_i >= kappa^3/2.

*Proof.* On 𝓗_even ||T|| <= e^{-x_2n_s}(1+4kappa^{n_s})e^{6kappa^2n_s} by Lemma 17(c) (z = 1) and Lemma 16(b), and this is at most kappa^4 by (6.2). On 𝓗_odd lam_0 >= <1|T|1> = <1|J|1> = 1+kappa^{3n_s} >= 1. So the eigenvalues on 𝓗_even satisfy (a) and (b), and we consider 𝓗_odd from now on.
(a) Let g be in 𝓗(𝒳), 𝒳 not empty, and s := D^{1/2}g. This is a source, and D^{1/2}|1> = |1>. So by (6.3) and (6.12)

  C_t(s,s) = <g|T^t|g>/<1|T^t|1> - |<1|T^t|g>|^2/<1|T^t|1>^2.      (6.16)

The quotient <1|T^t|g>/<1|T^t|1> is the derivative of log Z_t with respect to ε' at 0, that is, the sum over the clusters in which the source at the time 0 occurs once and the one at the time t does not occur. By (6.10) it is bounded uniformly in t. With (6.15), <g|T^t|g> <= K'<1|T^t|1> for all t. Let P_0 be the projection onto the eigenspace of lam_0. If P_0|1> = 0, then <1|T^t|1> <= mu^t with a mu < lam_0; but there is a g as above with P_0g != 0, because |1> and these g span 𝓗_odd (Lemma 22(a)), and <g|T^t|g> >= lam_0^t||P_0g||^2, a contradiction. So P_0|1> != 0. If the rank of P_0 were at least 2, there would be a unit vector v in its range with <v|P_0 1> = 0 = <v|1>, and a g as above with <v|g> != 0. For t -> infinity (6.16) converges to [ ||P_0g||^2||P_0 1||^2 - |<P_0 1|g>|^2 ]/||P_0 1||^4 >= |<v|g>|^2/||P_0 1||^2 > 0, a contradiction to (6.15). So lam_0 is simple and <1|v_0> != 0.
Let v_i, i >= 1, be the other eigenvectors in 𝓗_odd, c_0 := |<1|v_0>|^2, and lam^_max < 1 the largest of the lam^_i, i >= 1. By Lagrange's identity

  <g|T^t|g><1|T^t|1> - |<1|T^t|g>|^2 = sum_{i<j} (lam_i lam_j)^t m_ij,   m_ij := |<v_i|g><v_j|1> - <v_j|g><v_i|1>|^2,

and <1|T^t|1> = lam_0^t c_0 (1+O(lam^_max^t)). So for t -> infinity

  C_t(s,s) = c_0^{-2} sum_{j>=1} m_0j lam^_j^t + O(lam^_max^{2t}).      (6.17)

For every j >= 1 there is a g with m_0j != 0: m_0j = |<u|g>|^2 with u := <1|v_j>v_0 - <1|v_0>v_j != 0, u is orthogonal to |1>, and the g span the orthogonal complement of |1>. Take j with lam^_j = lam^_max. If lam^_max > 1.5kappa^2, (6.15) and (6.17) give a contradiction for t -> infinity. This proves (a).
(b) Let z_0 := 1/lam^_i < 4kappa^{-3}, and choose g with m_0i != 0. By (6.17) and (a), sum_t z^tC_t(s,s) is c_0^{-2} sum_j m_0j zlam^_j/(1-zlam^_j) plus a function that is analytic for |z| < (1.5kappa^2)^{-2}, and this number is larger than 8kappa^{-3}. All m_0j are >= 0, so there is a pole at z_0. By (6.14), 1 is an eigenvalue of 𝓑(z_0).
(c) Let 𝓑_3(z) be the block of 𝓑(z) that belongs to 𝔉_3, for 0 < z < 8kappa^{-3}. It is hermitian and > 0, and its largest eigenvalue mu(z) is continuous, tends to 0 for z -> 0, and is at least the diagonal element for the island that consists of one site, mu(z) >= z kappa^3(1-δ). So there is a smallest z_* with mu(z_*) = 1, and z_* <= kappa^{-3}/(1-δ). For the sources |X>, |X'> with X, X' in 𝔉_3, (6.14) is the matrix D^{-1/2} 𝓑_3 (1-𝓑_3)^{-1} D^{-1/2}. For z -> z_* from below, 𝓑_3(1-𝓑_3)^{-1} is positive and its trace tends to infinity. So sum_t z^tC_t(X,X) tends to infinity for at least one X, and z_* is a pole of this function. By (6.17), with g = D(X)^{-1/2}|X>, its poles in |z| < 8kappa^{-3} are numbers 1/lam^_j, j >= 1. So lam^_j = 1/z_* >= (1-δ)kappa^3 for some j. QED

**Lemma 29 (PROVED).** Let kappa_0 be real, with (6.2), and let i != 0 be such that lam^_i(kappa_0) > kappa_0^3/4. T(kappa) is a real analytic family of self-adjoint trace class operators, so near kappa_0 the eigenvalues of T(kappa)/lam_0(kappa) that are equal to lam^_i(kappa_0) at kappa_0 are given by finitely many real analytic functions lam^(kappa) (Rellich). Each of them satisfies kappa d log lam^/dkappa >= 1.9 at kappa_0.

*Proof.* Keep the set 𝔉 and the weights that belong to kappa_0 fixed. Lemmas 26 and 27, (6.13), (6.14) and the proof of Lemma 28(b) hold for all real kappa near kappa_0 with these fixed sets, because Lemma 27 was proved for all complex kappa' with |kappa'| <= 2kappa_0. (Only the numbers D(X) and the activities depend on kappa.) So z(kappa) := 1/lam^(kappa) has the property that 1 is an eigenvalue of 𝓑(z(kappa);kappa) for all kappa near kappa_0.
Consider one of the two blocks of 𝓑, k = 2 or 3. There kappa dD/dkappa = kD, and so by (6.13) and zD <= 𝓑/(1-δ), for real z in (0,8kappa_0^{-3})

  kappa d𝓑/dkappa = k𝓑 + zD^{1/2}(kappa domega/dkappa)D^{1/2} >= (k-2δ)𝓑,   z d𝓑/dz = 𝓑 + zD^{1/2}(z domega/dz)D^{1/2} <= (1+2δ)𝓑.

So 𝓑(z;kappa_2) >= (kappa_2/kappa_1)^{k-2δ}𝓑(z;kappa_1) for kappa_2 > kappa_1, and 𝓑(z_2;kappa) <= (z_2/z_1)^{1+2δ}𝓑(z_1;kappa) for z_2 > z_1. Let mu_1(z;kappa) >= mu_2(z;kappa) >= ... be the eigenvalues of the block, with multiplicities. By the min-max principle the same inequalities hold for every mu_j.
For every kappa near kappa_0 there is a block and an index j with mu_j(z(kappa);kappa) = 1. There are finitely many blocks and indices. So there are a block, an index j and a sequence kappa_l -> kappa_0, kappa_l > kappa_0, such that mu_j(z(kappa_l);kappa_l) = 1 for all l; by continuity mu_j(z(kappa_0);kappa_0) = 1. Then

  mu_j(z(kappa_l);kappa_0) <= (kappa_0/kappa_l)^{k-2δ} < 1 = mu_j(z(kappa_0);kappa_0).

mu_j increases with z (z d𝓑/dz >= (1-2δ)𝓑 > 0 in the same way), so z(kappa_l) < z(kappa_0), and 1 <= (z(kappa_0)/z(kappa_l))^{1+2δ} mu_j(z(kappa_l);kappa_0). Hence (z(kappa_0)/z(kappa_l))^{1+2δ} >= (kappa_l/kappa_0)^{k-2δ}, that is, log lam^(kappa_l) - log lam^(kappa_0) >= ((k-2δ)/(1+2δ)) (log kappa_l - log kappa_0). As lam^ is differentiable, kappa d log lam^/dkappa >= (2-2δ)/(1+2δ) >= 1.9 at kappa_0. QED

### 6.7 Proof of Theorem 2P

Let (6.1) hold with t = n, n_s = n or 2n. As in section 5.6 it is enough to show kappa d𝒮(n_s,n)/dkappa > 0, and

  kappa d𝒮/dkappa = 2t sum_{i != 0} b_i lam^_i^t M_i,   b_i = 1/(1+S_t) - lam^_i^t/(1+S_{2t}),   S_t = sum_{i != 0} lam^_i^t,

where now M_i := kappa d log lam^_i/dkappa for the analytic branches of the eigenvalues at the given kappa. (This is (5.3): by Lemma 16(c) and first order perturbation theory M_i = <psi_i,(N_B-R_B)psi_i> - <psi_0,(N_B-R_B)psi_0>, if the psi_i are chosen in every eigenspace of T~ such that they diagonalize the compression of N_B-R_B to it.) So |M_i| <= 7n_s, because 0 <= N_B <= 3n_s/(1-kappa) and |R_B| <= 3n_s kappa/(1-kappa).
By Lemma 28(a) and Lemma 22(c), with lam_0 >= 1 and n_s <= 2n,

  sum_{i: lam^_i <= x} lam^_i^t <= x^{t-2} Tr T^2 <= x^{n-2} · 2(1+beta)e^{26kappa n}   for every x > 0.      (6.18)

For x = 1.5kappa^2 all i != 0 are included, and so S_t, S_{2t} <= 1/10 and b_i in [0.8,1] for all i != 0 (n > c_H W^2, 1+beta <= W^{1/12}, W >= W_1). By Lemma 29, M_i >= 1.9 for all i != 0 with lam^_i > kappa^3/4. By Lemma 28(c) one of these i has lam^_i >= kappa^3/2. The other i are estimated with (6.18), x = kappa^3/4. So

  kappa d𝒮/dkappa/(2t) >= 0.8·1.9·(kappa^3/2)^n - 14n (kappa^3/4)^{n-2}·2(1+beta)e^{26kappa n} = (kappa^3/2)^n [ 1.52 - 448 n (1+beta) kappa^{-6} 2^{-n} e^{26kappa n} ].

As 1+beta <= W^{1/12} and n > c_H W^2, the second term in the bracket is at most 448 n W^{7} 2^{-n/2} <= 1 for W >= W_1. So kappa d𝒮/dkappa > 0, and dPhi/dM = -kappa(kappa dPhi/dkappa) < 0. QED (Theorem 2P)

*Remarks.* (1) The exponent 12 is not optimal. It comes from the crude way in which the positions of the strings are counted in Lemma 24. For x_3 much smaller than kappa another effect becomes important, which the proof does not treat: loops of gluinos inside a long string and the same loops outside of it nearly cancel in their influence on the energy of the string, and this cancellation is lost if absolute values are taken. See section 8.
(2) For beta -> 0 the theorem contains the strong coupling limit; x_3 -> infinity does no harm anywhere.

## 7. Theorem 2, last part: weak coupling and very large tori

(IN PROGRESS. This section is being written step by step; until this line is removed the theorem of 7.1 is not claimed.)

### 7.1 Statement and reduction

**Theorem 2 (NOT PROVED: this section is unfinished, see the note at the top).** There is an absolute number W_1 such that dPhi(n;beta,M)/dM < 0 for all beta > 0, all n >= 5 and all real M with M+2 >= W_1.

Let eta_0 in (0,10^{-2}] be an absolute number; it is chosen small enough in the proofs below. For beta <= 1/eta_0 the statement is contained in Theorem 2P. So let beta > 1/eta_0, that is eta = 1/beta < eta_0. By Theorems 2F and 2H we may assume x_2 n^2 + C_8 n > (2n-4)L and n > c_H W^2. Then 4L/n <= 1 for W >= W_1, and it remains to treat

  eta <= eta_0,   W >= W_1,   n > c_H W^2,   x_2 n >= 2L - C_8 - 1,   n_s in {n,2n}      (7.1)

(L = log W; t = n in the last subsection, before that t >= 1 is any integer). W_1 is chosen after eta_0 and may be increased a finite number of times. By Lemma 8(a), x_2 <= 2 eta. So for W >= W_1

  eta n_s >= L/2 >= 1.      (7.2)

There is no upper bound for beta or n.

*Idea.* For small eta the electric strings are light: x_3 is about 4 eta, and strings of all lengths up to about L/eta matter. In section 6 the virtual gluinos inside such a string were estimated by absolute values, and their number is proportional to the length. The remedy has two parts. (1) For fixed U the operator X(U) is diagonalized by an explicit unitary operator e^{S(U)}. In the new form of the transfer operator ("dressed") there are no vacuum fluctuations at eta = 0, and for eta > 0 every process that creates gluinos in a place without gluinos, or removes all of them, has a factor eta (M+1), M the electric flux at this place. (2) A piece of string with the flux m and the length r costs e^{-c eta m^2 r} in every time step. The sum over r is of the order 1/(eta m^2), and this is compensated by the factors eta (M+1) of the processes at its ends or inside it. So there is an expansion that converges uniformly in eta. After that the argument of section 6 (free layers, renewal formula, eigenvalues of a hermitian matrix 𝓑(z)) works, and it is even simpler: for small eta there are eigenvalues close to kappa^2 (pairs of gluinos with a short string), so that baryons play no role. The state with one unit of constant flux (even sector) is treated with the same expansion, together with the Taylor coefficients of Lemma 19.

*Conventions.* m_0 in {1,2} is fixed; 𝓗_(1) := 𝓗_odd, 𝓗_(2) := 𝓗_even. All fluxes m have the parity of m_0, and m >= m_0. Put y_m := x_m - x_{m_0} >= 0 and ŷ_m := min(1,y_m). A flux m is *low* if eta(m+1)^2 <= 1, otherwise *high*.

**Lemma 30 (PROVED).** Let c_1 := 0.14.
(a) If m >= m_0+2 is low, then ŷ_m = y_m >= c_1 eta (m+1)^2. (b) If m is high, then ŷ_m >= c_1.
(c) e^{-ŷ_m n_s} <= kappa^{3.9} for all m >= m_0+2. (d) |x_m - x_{m'}| <= eta |m^2-m'^2| for all m, m'.

*Proof.* (d) is Lemma 8(b). (a) By (d) y_m <= eta m^2 <= 1. By Lemma 8(a) y_m >= sum_{i=m_0}^{m-1} arcsinh((2i+1)eta/2). The arguments are at most m eta <= eta^{1/2} <= 0.1, and arcsinh q >= 0.99 q for 0 <= q <= 0.1. So y_m >= 0.495 eta (m^2-m_0^2) >= 0.23 eta (m+1)^2, because (m^2-m_0^2)/(m+1)^2 increases with m and is 1/2 for m_0 = 1, m = 3 and 12/25 for m_0 = 2, m = 4.
(b) Let m' be the largest low flux; m' >= m_0+2, since 25 eta_0 <= 1. Then (m'+3)^2 eta > 1, so m'+1 > eta^{-1/2} - 2 >= 0.8 eta^{-1/2}, and y_m >= y_{m'} >= 0.23·0.64 > 0.14.
(c) By Lemma 3(a) x_3 >= 2x_2 and x_4 - x_2 >= 2x_2. So ŷ_m n_s >= min(2x_2n_s, n_s) >= 4L - 2C_8 - 2 for W >= W_1. QED

### 7.2 The dressed transfer operator

For real kappa in (0,1/100] and real theta let p(theta) = 1 - 2kappa cos theta + kappa^2 as in section 5.3, and

  lam_+(theta) := the larger eigenvalue of the matrix [ p(theta), kappa^2 sin theta ; kappa^2 sin theta, kappa^2 ] = (1/2)(1 - 2kappa cos theta + 2kappa^2) + (1/2)( (1-2kappa cos theta)^2 + 4kappa^4 sin^2 theta )^{1/2},
  phi(theta) := (1/2) arctan( 2kappa^2 sin theta/(1-2kappa cos theta) ),   nu(theta) := kappa (1-kappa cos theta)/lam_+(theta).

phi is odd, lam_+ and nu are even in theta. Write their Fourier series as

  phi(theta) = sum_{d>=1} g_d sin(d theta),   log(nu(theta)/kappa) = 2h_0 + 2 sum_{d>=1} h_d cos(d theta),   log lam_+(theta) = l_0' + sum_{d>=1} l_d' cos(d theta).

With R_{x,d} as in section 6.2 let O_{x,d} := c_x·R_{x,d}c_{x+d} and

  S := sum_x sum_{d>=1} (g_d/2)( O_{x,d}^* - O_{x,d} ),   H := sum_x sum_{d>=1} (h_d/2)( c^*_x·R_{x,d}c_{x+d} + c^*_{x+d}·R_{x,d}^Tc_x ),   Q := (1/4) sum_{k in {n_s,2n_s,...}} l_k' Tr T_1^k,

kappa_1 := kappa e^{2h_0}, l_0 := exp(3n_s l_0'/2). (H is not the hopping matrix of section 0 here. Q is a function of U only.)

**Lemma 31 (PROVED).** (a) g_d, h_d, l_d' are analytic functions of kappa in |kappa| <= 1/100, and there |g_d| <= |kappa|(6|kappa|)^d, |h_d| <= (6|kappa|)^d, |l_d'| <= (6|kappa|)^d for d >= 1, and |h_0| <= 2|kappa|^2.
(b) For 0 < kappa <= 1/100, X(U;kappa) = l_0 e^{2Q} e^S kappa_1^N e^{2H} e^{-S}, and e^{S} is unitary.
(c) So T has the same non-zero eigenvalues, with the same multiplicities in 𝓗_odd and 𝓗_even and for even and odd N, as

  T^# := l_0 kappa_1^{N/2} K kappa_1^{N/2},   K := e^{H+Q} e^{-S} E e^{S} e^{H+Q}.      (7.3)

*Proof.* (b) As in the proof of Lemma 17 X(U) is a tensor product over the planes and lines of T_1. On the plane j the factor is X_j = kappa(1-kappa cos theta_j) on the two states with one particle, and the matrix in the definition of lam_+ on the span of |0>, |2>. Its eigenvalues are lam_+ and lam_- = kappa^2(1-kappa cos theta_j)^2/lam_+ = lam_+nu^2 (the determinant is kappa^2(p - kappa^2sin^2 theta_j) = kappa^2(1-kappa cos theta_j)^2), and the eigenvector of lam_+ is cos phi|0> + sin phi|2>, since tan 2phi = 2kappa^2 sin theta_j/(p-kappa^2). So X_j = lam_+ e^{S_j} nu^{N_j} e^{-S_j} with S_j := phi(theta_j)( (c_jc_j')^* - c_jc_j' ), because (c_jc_j')^*|0> = |2>, c_jc_j'|2> = |0>, and both operators vanish on the states with one particle. On a line, theta = 0 or pi, X_j is 1 - kappa cos theta = lam_+^{1/2} on |0> and kappa = lam_+^{1/2}nu on the occupied state. Hence X = det(lam_+)^{1/2} e^S Gamma(nu) e^{-S} with lam_+, nu regarded as functions of T_1, and S = sum_j S_j. (T_1^d-T_1^{-d})/2 acts on the plane j as sin(d theta_j)/sin theta_j times delta; as (1/2)sum delta_{ab}c_ac_b = sum_j sin theta_j c_jc_j', we get sum_j phi(theta_j)c_jc_j' = sum_d g_d (1/2) sum_{ab} (T_1^d)_{ab} c_ac_b = sum_d (g_d/2) sum_x O_{x,d}, which is the formula for S. In the same way Gamma(nu) = kappa^N e^{2h_0N}e^{2H}, and N commutes with H. Finally det(lam_+)^{1/2} = exp( (1/2)Tr log lam_+(T_1) ) = l_0 e^{2Q}, because Tr (T_1^k+T_1^{-k})/2 = Tr T_1^k vanishes if n_s does not divide k.
(c) For real kappa S is antihermitian, H is hermitian. Q commutes with S and H, which act on Lambda and depend on U as multiplication operators. So T = E^{1/2}XE^{1/2} = YY^* and T^# = Y^*Y with Y := E^{1/2} l_0^{1/2} e^S e^{H+Q} kappa_1^{N/2}. All operators commute with the decomposition into 𝓗_odd, 𝓗_even and with the parity of N.
(a) Put z = e^{i theta}, a := kappa(z+1/z)/2, s := kappa^2(z-1/z)/(2i), and consider the annulus 6|kappa| <= |z| <= 1/(6|kappa|). There |a| <= 1/12 + 3|kappa|^2 <= 0.084 and |s| <= 0.084|kappa|. So 1-2a lies in the disc of radius 0.17 around 1, lam_+ = (1/2)(1-2a+2kappa^2) + (1/2)(1-2a)(1+4s^2/(1-2a)^2)^{1/2} is analytic there, and |lam_+ - (1-2a)| <= 2|kappa|^2. Hence |log lam_+| <= 0.2, |log((1-a)/lam_+)| <= 0.15 and |arctan(2s/(1-2a))| <= 0.25|kappa|. The coefficients of z^d in the three Laurent series are l_d'/2, h_d and g_d/(2i), and Cauchy's estimate on |z| = 1/(6|kappa|) gives the bounds. For |z| = 1 one has |a| <= |kappa|, |s| <= |kappa|^2 and |log((1-a)/lam_+) - a| <= 4|kappa|^2, and the mean of a over the circle is 0. So |2h_0| <= 4|kappa|^2. All functions are analytic in kappa, too. QED

(I checked the formula in (b) numerically, see section 8, item 8.) For complex kappa' with |kappa'| <= 1/100 the operators K and T^# are defined by (7.3) with the analytic functions g_d, h_d, l_d' of kappa'.

### 7.3 Labels and events

*Label states.* Number the sites of the ring by 0, 1, ..., n_s-1; the link between n_s-1 and 0 is called the *origin link*. A *label state* a = (k,m) consists of numbers k_x in {0,1,2,3} for the sites and of fluxes m_l (with the parity of m_0) for the links, such that at every site x, with the links l, l' on its two sides, the space Inv(V_{m_l} ⊗ V^{(k_x)} ⊗ V_{m_l'}) is not 0. By the proof of Lemma 22 it is then one-dimensional; it is not 0 for k_x in {0,3} if and only if m_l = m_l', and for k_x in {1,2} if and only if |m_l - m_l'| <= 2 and not m_l = m_l' = 1. In the decomposition L^2(SU(2)) = ⊕ V_m ⊗ V_m^* the two factors transform under the gauge transformations at the two ends of the link. So, if one unit vector is chosen in each of the spaces Inv, their product, ordered as the sites 0,1,...,n_s-1, is a unit vector |a> in 𝓗_(m_0), and all |a> together are an orthonormal basis of 𝓗_(m_0). N(a) := sum_x k_x. A site is *occupied* in a if k_x >= 1. vac is the label state with k = 0 and all fluxes equal to m_0; |vac> = |m_0> in the notation of Lemma 16(b).

*Letters.* There are S-letters and H-letters (x,d), x a site, d >= 1, with the operators (g_d/2)(O_{x,d}^*-O_{x,d}) and (h_d/2)(c^*_x·R_{x,d}c_{x+d} + c^*_{x+d}·R_{x,d}^Tc_x), and letters 𝔮_j, j >= 1, with the operators (1/4)l'_{jn_s}Tr T_1^{jn_s}. The *range* d_b of a letter b is d, or jn_s for 𝔮_j. The arc of (x,d) is [x,x+d] for d < n_s; the arc is the full ring for d >= n_s and for 𝔮_j. The norm of the operator of b is at most w_0(b) := 3(6|kappa|)^{d_b}, or (12|kappa|)^{d_b} for 𝔮_j. (If n_s does not divide d, then for fixed U the components of c_x and of R_{x,d}c_{x+d} are 3+3 fermion modes, and the operators in question are sums of three terms of norm 1. If n_s divides d, the first operator is, in a suitable basis, 2 sigma((c_1c_2)^*-c_1c_2) with |sigma| <= 1, and the second one is the second quantization of R+R^T. For 𝔮_j: (1/4)(6|kappa|)^{jn_s}·3n_s.)

*Events.* Insert S, H, Q = sums of the operators of the letters in (7.3) and expand the four exponentials. The sums converge absolutely in norm. An *event* is a finite non-empty set Y of letters that is connected with respect to the relation "the arcs meet"; arc(Y) is the union of the arcs of its letters, an arc or the full ring; |Y| := sum_{b in Y} d_b >= |arc(Y)|. Let κ(Y) be the sum of all terms in the expansion of e^{H+Q}e^{-S} prod_{l in arc(Y)}E_l e^Se^{H+Q} in which exactly the letters of Y occur (each of them at least once). Letters whose arcs do not meet commute, since they are even in the Fermi operators, and E_l commutes with the letters whose arcs do not contain l. So the sum of the terms with exactly the letters of a set Λ is the product over the connected components of Λ, and

  K = sum_𝒴 prod_{Y in 𝒴} κ(Y) prod_{l not in any arc(Y)} E_l,      (7.4)

the sum over all finite sets 𝒴 (also the empty one) of events whose arcs pairwise do not meet. Y is called an *H-event* if it consists of H-letters only, otherwise a *V-event*.
Two label states a, a' *agree outside* Y if they have the same labels on all sites and links that do not belong to arc(Y). Put Δ_Y(a',a) := max over the links l of arc(Y) of |m'_l - m_l|. Let c_Y(a',a) := 0, if arc(Y) is the full ring or does not contain the origin link; otherwise arc(Y) = {x,...,n_s-1,0,...,y} with y < x, and c_Y(a',a) in {0,1} is the parity of sum_{z=0}^{y}(k'_z-k_z).

**Lemma 32 (PROVED).** Let |kappa| <= 1/1000 (kappa complex) and put w_1(Y) := (2000|kappa|)^{|Y|}.
(a) <a'|κ(Y)|a> = 0 unless a and a' agree outside Y and N(a')-N(a) is even. In this case <a'|κ(Y)|a> = (-1)^{N(a)c_Y(a',a)} 𝖪_Y(a',a), where the number 𝖪_Y(a',a) depends only on the labels of a and a' on arc(Y) and on the links next to arc(Y). For a set 𝒴 as in (7.4)

  <a'| prod_{Y in 𝒴}κ(Y) prod_{l not covered}E_l |a> = (-1)^{N(a) sum_Y c_Y(a',a)} prod_{Y in 𝒴}𝖪_Y(a',a) prod_{l not covered} e^{-x_{m_l}}      (7.5)

if a and a' agree outside the arcs of 𝒴, and = 0 otherwise. For real kappa 𝖪_Y(a,a') is the complex conjugate of 𝖪_Y(a',a).
(b) |𝖪_Y(a',a)| <= 2^{-Δ_Y(a',a)/2} w_1(Y).
(c) If Y is an H-event and a has no occupied site in arc(Y), or a' has none, then 𝖪_Y(a',a) = 0.
(d) If a has no occupied site in arc(Y), then all links of arc(Y) and those next to it have the same flux M in a, and |𝖪_Y(a',a)| <= eta(M+1) 2^{-Δ_Y(a',a)/2} w_1(Y). The same is true if a' has no occupied site in arc(Y), with the flux M of a'.

*Proof.* (a) κ(Y) is gauge invariant and even in the Fermi operators. It acts only on the Fock spaces of the sites of arc(Y) and on the variables of the links of arc(Y); so it acts as the identity on the factors V_m, V_m^* of all other links. If arc(Y) = [x,y] does not contain the origin link, the sites x,...,y are consecutive in the chosen order, and the matrix element is the product of the scalar products at the sites outside arc(Y), which are 0 or 1, and a number that depends only on the vectors in Inv at the sites x,...,y, that is, on the labels named. For the full ring there is nothing to show. Let arc(Y) = {x,...,n_s-1,0,...,y} with y < x. Let |a>_x be the product of the same vectors, but in the order x,...,n_s-1,0,...,x-1. Then |a> = (-1)^{α(N(a)-α)}|a>_x with α := sum_{z=x}^{n_s-1}k_z, and in the new order the matrix element is local as before. Since α^2 = α and N(a) = N(a') modulo 2, the sign between the two orders is (-1)^{(N(a)-1)(α+α')}. α+α' has the same parity as sum_{z=0}^{y}(k_z+k'_z), because the number of gluinos in arc(Y) changes by an even number. So the sign is (-1)^{N(a)c_Y}(-1)^{c_Y}, and the second factor is included in 𝖪_Y. The formula for the product follows by inserting intermediate label states: only one of them contributes at each step, the one that has already the new labels on the arcs where the operators have acted; it is a label state, because at each site the labels are those of a or those of a'. At most one of the arcs contains the origin link, and N(a) does not change modulo 2. For real kappa κ(Y) is selfadjoint.
(b) An operator of a letter b is a linear combination of products of matrix elements of the matrices Ad(U_l), in which every l occurs at most d_b times; so it changes every flux by at most 2d_b. So a term of κ(Y) in which the letters b_1,...,b_p occur (with repetitions, left and right of E) contributes to <a'|κ(Y)|a> only if 2 sum d_{b_i} >= Δ_Y(a',a), and we can multiply its bound with 2^{sum d_{b_i} - Δ_Y/2} >= 1. The part of e^{sum of letters} in which each b occurs n_b times has a norm of at most prod_b w_0(b)^{n_b}/n_b!. Together

  |𝖪_Y(a',a)| <= 2^{-Δ_Y/2} prod_{b in Y} ( exp(2·2^{d_b}w_0(b)) - 1 ) <= 2^{-Δ_Y/2} prod_{b in Y} 3·2^{d_b}w_0(b) <= 2^{-Δ_Y/2}(108|kappa|)^{|Y|}.

(c) E_l is diagonal in the labels. An H-letter gives 0 on a state in which its two sites are not occupied. In every term of κ(Y) the operator of an H-letter is the first one that acts on |a>, up to factors E_l. The same argument for the adjoint operators gives the statement for a'.
(d) The first statement is clear from the rules for k_x = 0. Let first Y contain an S-letter b_0 but none of the 𝔮_j. If prod_{l in arc(Y)}E_l is replaced by a number, the sum of all terms with letters in a subset Λ of Y is this number times e^{H_Λ}e^{-S_Λ}e^{S_Λ}e^{H_Λ} = e^{2H_Λ}, which does not depend on whether b_0 is in Λ. So by inclusion and exclusion the sum of the terms with exactly the letters of Y is 0. Hence in κ(Y)|a> we may replace prod_{l in arc(Y)}E_l by prod_{l in arc(Y)}E_l - e^{-x_M|arc(Y)|}. Consider a term with the letters b_1,...,b_q to the right of this operator, and ρ := d_{b_1}+...+d_{b_q}. After they have acted, all fluxes m_l on arc(Y) satisfy |m_l-M| <= 2ρ; by Lemma 30(d) the operator is there at most sum_l |x_{m_l}-x_M| <= |arc(Y)|·eta·2ρ(2M+2ρ) <= 4 eta(M+1)|Y|ρ^2. (For ρ = 0 it is 0.) As ρ^2 <= 1.2·2^ρ and |Y| <= 2^{|Y|}, the estimate of (b), with 4^{d_b} in the place of 2^{d_b}, gives |𝖪_Y| <= 4.8 eta (M+1) 2^{-Δ_Y/2} prod_b 2^{d_b}·2.2·4^{d_b}w_0(b) <= eta(M+1)2^{-Δ_Y/2}(2000|kappa|)^{|Y|} (4.8·2.2·3·48 < 2000). If Y contains a letter 𝔮_j, then |Y| >= n_s, and (b) with 2^{-n_s} <= 1/n_s <= eta (by (7.2)) is enough. The statement for a' follows in the same way, with the letters to the left of the E_l. QED

### 7.4 Histories and polymers

Put K^ := e^{x_{m_0}n_s}K and D_1 := kappa_1^N. A *source* is a label state different from vac. For sources s, s', numbers ε, ε' and an integer t >= 1 let

  Z_t(ε,ε') := <vac|K^(D_1K^)^{t-1}|vac> + ε<s|K^(D_1K^)^{t-1}|vac> + ε'<vac|K^(D_1K^)^{t-1}|s'> + εε'<s|K^(D_1K^)^{t-1}|s'>.      (7.6)

*Histories.* A history h in the strip [0,t] consists of label states a_0, a_1, ..., a_t and of finite sets 𝒴_{1/2}, 𝒴_{3/2}, ..., 𝒴_{t-1/2} of events, such that a_0 is vac or s', a_t is vac or s, the arcs of the events of each 𝒴_u pairwise do not meet, a_{u-1/2} and a_{u+1/2} agree outside these arcs, and the number of gluinos in arc(Y), Y in 𝒴_u, changes by an even number between u-1/2 and u+1/2. So the parity of N(a_j) does not depend on j; it is denoted by N(h). Its weight is

  ζ(h) := ε^{[a_t = s]} ε'^{[a_0 = s']} prod_{j=1}^{t-1} kappa_1^{N(a_j)} prod_u prod_{Y in 𝒴_u} (-1)^{N(h)c_Y} e^{x_{m_0}|arc(Y)|}𝖪_Y(a_{u+1/2},a_{u-1/2}) prod_u prod_{l not covered at u} e^{-y_{m_l}},      (7.7)

where "l is covered at u" means that l belongs to the arc of an event of 𝒴_u. By (7.4) and (7.5), Z_t(ε,ε') is the sum of ζ(h) over all histories (it converges absolutely by Lemma 32(b)). The trivial history (all a_j = vac, no events) has the weight 1.

*Elements.* The elements of a history h are
- the *gluino sites* (x,j): 0 <= j <= t integer, x occupied in a_j;
- the *events* (Y,u), Y in 𝒴_u;
- the *strings*: let x be occupied in a_j, let y be the next occupied site to the right of x (y = x, if x is the only occupied site), and let the flux m of the links from x to y be different from m_0; then (A,j) is a string with the ends x, y and the flux m, A the closed arc from x to y (all n_s links, if y = x);
- the *rings*: if a_j has no occupied site and its constant flux m is different from m_0, then (full ring, j) is a ring with the flux m.
Every element carries its labels: a gluino site its k and the fluxes on its two sides, a string or ring its flux, an event the labels of a_{u-1/2} and a_{u+1/2} on arc(Y) and on the links next to it. The elements at the times 0 and t are the elements of s' and s, if a_0 = s', a_t = s; every source has at least one element.

*Links.* Two elements (of one or of two histories) are *linked* if they are
(1) gluino sites (x,j), (x,j') with |j-j'| <= 1;   (2) a gluino site (x,j) and an event (Y,u) with |j-u| = 1/2, x in arc(Y);   (3) events (Y,u), (Y',u) whose arcs meet;   (4) a string or ring (A,j) and a gluino site (x,j) with x in A;   (5) a string or ring (A,j) and an event (Y,u) with |j-u| = 1/2 whose arc meets A;   (6) strings or rings (A,j), (A',j) that meet, or rings at the times j, j' with |j-j'| <= 1;   (7) both elements of s' at the time 0, or both elements of s at the time t.
A *polymer* is a history that is not trivial and whose set of elements is connected with respect to links. Two polymers are *compatible* if no element of one is linked to an element of the other.

**Lemma 33 (PROVED).** (a) For a non-trivial history h let q_1,...,q_r be the connected components of its set of elements. Each q_i is the set of elements of exactly one history, a polymer, also denoted by q_i, and ζ(h) = prod_i ζ(q_i). This is a one to one correspondence between the non-trivial histories and the non-empty finite sets of pairwise compatible polymers. So Z_t(ε,ε') is the sum of prod_i ζ(q_i) over all finite sets of pairwise compatible polymers.
(b) If a polymer q contains no element of s' or no element of s, then N(q) is even.
(c) For real kappa the reflection of the time, (a_0,...,a_t) -> (a_t,...,a_0) and 𝒴_u -> 𝒴_{t-u}, together with the exchange of s and s', maps polymers to polymers, preserves links, and maps ζ(q) to its complex conjugate (ε, ε' real).
(d) Every flux m that occurs in a polymer q satisfies m - m_0 <= sum_{events of q}Δ_Y, plus the maximum of the numbers m_l - m_0 of the source s', if q contains s'. The same holds with s in the place of s'.

*Proof.* (d) Fix a link and follow it in time down to the time 0. Its flux changes only at the times u at which it is covered, each time by at most Δ_Y, and by one event of q only. (b) is clear, because then a_0 = vac or a_t = vac in q. (c) follows from (7.7), Lemma 32(a) and the symmetry of c_Y and of the rules (1)-(7).
(a) *Step 1: the components are histories.* Define a^i_j as follows: the occupied sites are the x with (x,j) in q_i, with their k; a link has the flux m if it lies in a string or ring (A,j) in q_i with the flux m, and the flux m_0 otherwise. Let 𝒴^i_u be the set of the events of q_i at the time u. a^i_j is a label state: let x be a site. If (x,j) is in q_i, the strings that end at x are linked to (x,j), so the links next to x have the same fluxes as in a_j. If x is not occupied in a_j, a string or ring that contains one of the links next to x contains both. If x is occupied in a_j, but (x,j) is not in q_i, then no string of q_i contains a link next to x, because it would be linked to (x,j).
a^i_j and a^i_{j+1} agree outside the arcs of 𝒴^i_u, u = j+1/2: let first x be a site outside these arcs, and (x,j) in q_i. x is not in the arc of any event of 𝒴_u, because this event would be linked to (x,j). So k_x is the same in a_{j+1}, and (x,j+1) is in q_i by rule (1). Now let l be a link outside these arcs, and let l lie in a string or ring (A,j) in q_i with the flux m != m_0. Again l is not covered at u, so it has the flux m also in a_{j+1} and lies in a string or ring (A',j+1). Go from l to the left until the first site z that is occupied in a_j or in a_{j+1} or lies in the arc of an event Y of 𝒴_u. If there is no such site, A and A' are rings and are linked. If z lies in arc(Y), then z is in A and in A', so Y is linked to both. If not, z is occupied in both a_j and a_{j+1}, and (A,j), (z,j), (z,j+1), (A',j+1) are linked in this order. So (A',j+1) is in q_i. The same holds with j and j+1 exchanged. Hence q_i is a history (by rule (7), a^i_0 is vac or s', and a^i_t is vac or s), and its elements are those of the component q_i: if (A,j) is a string of q_i, its ends are in q_i and there are no occupied sites between them.
*Step 2: the weights.* All factors kappa_1^{k} belong to gluino sites. Let Y be an event of q_i. The gluino sites in arc(Y) at the times u ± 1/2 and the strings and rings which contain a link of arc(Y) or next to it are linked to Y. So the labels on which 𝖪_Y and c_Y depend are the same in h and in q_i. Let l be a link that is not covered at u in h, with the flux m != m_0. By Step 1 the two strings or rings that contain l at the times u ± 1/2 are in the same q_i; so the factor e^{-y_m} occurs in ζ(q_i), and in the other polymers l has the flux m_0. If l is covered by an event of q_i, it has the flux m_0 in the other polymers. So, up to the signs, ζ(h) = prod ζ(q_i).
*Signs.* If N(q_i) is odd, then by (b) q_i contains both s and s'. So this is the case for at most one i. If all N(q_i) are even, so is N(h), and all signs are +1. Let N(q_1) be odd. Then N(h) is odd, and we have to show that sum_{Y in q_i}c_Y is even for every i >= 2. For j = 0,...,t let B_j := sum_z k_z ν_j(z), the sum over the occupied sites z of a^1_j, where ν_j(z) is the number of gluinos of a^i_j on the sites 0,1,...,z. B_0 = B_t = 0, since a^i_0 = a^i_t = vac. Go from j to j+1 by letting the events of q_1 and q_i act one after the other. An event Y of q_i has no gluino site of q_1 in its arc, before or after. If its arc does not contain the origin link, it lies on one side of each such z, and ν(z) changes by an even number. If the arc is {x,...,n_s-1,0,...,y}, then y < z < x for these z, ν(z) changes by c_Y modulo 2, and B changes by N(q_1)c_Y = c_Y modulo 2. The full ring does not occur, since q_1 has gluino sites at all times. An event Y of q_1 has no gluino site of q_i in its arc. If the arc does not contain the origin link, ν is constant on it, and the number of gluinos in it changes by an even number. If the arc is {x,...,n_s-1,0,...,y}, then ν = 0 on {0,...,y} and ν = N(a^i_j), an even number, on {x,...,n_s-1}. If it is the full ring, q_i has no gluinos at both times. So in these cases B does not change modulo 2. Together 0 = B_t - B_0 = sum_{Y in q_i}c_Y modulo 2.
*Step 3: the converse.* Let q_1,...,q_r be pairwise compatible polymers. Let h have all their gluino sites and events, and let a link at the time j have the flux m if it lies in a string or ring of one of the q_i with the flux m, and m_0 otherwise. By (6) this is unambiguous. If x is occupied at the time j in q_i, then the strings and rings of the others do not contain x, so the links next to x have the same fluxes as in q_i; if x is not occupied, the two links next to x have the same flux, as they lie in the same string or ring or in none. So we have label states, equal to vac or s' (vac or s) at the ends, since by (7) only one of the q_i contains elements of s', and it contains all of them. By (3) the arcs of the events at the same time do not meet. Outside all arcs the labels do not change, because this is so in every q_i. So h is a history. By (4) the strings of the q_i are strings of h, and vice versa. So the elements of h are those of the q_i, and by compatibility its components are the q_i. QED

### 7.5 Weights and lumps

*Parameters.* kappa = 1/W is the real parameter of (7.1). Complex values kappa' of the hopping parameter occur, |kappa'| <= kappa_*, where kappa_* >= kappa is a number not larger than an absolute constant rho_1 <= 10^{-3} (kappa_* = 2kappa in the presence of sources, kappa_* = rho_1 without sources). gamma := kappa_*^{1/10}. "If gamma is small" means: smaller than an absolute constant; this is achieved by the choice of rho_1 and W_1. The numbers y_m, eta, n_s do not depend on kappa'. By Lemma 30(c), e^{-ŷ_mn_s} <= gamma^{39} for m != m_0, and by (7.1), (7.2) e^{-cn_s} <= eta gamma for every fixed c > 0, if W_1 is large enough.
For an event (Y,u) of a history: if at least one of the states a_{u-1/2}, a_{u+1/2} has no occupied site in arc(Y), then it has a constant flux M there; let χ(Y) := min(1, eta(M+1)) (with the smaller one of the two fluxes, if both states have no occupied site in arc(Y)). Otherwise χ(Y) := 1.
*Reduced weights:* for the elements at the times 0 < j < t and for the events

  w*(x,j) := gamma^{k_x},   w*(A,j) := e^{-0.1ŷ_m|A|} (string or ring with the flux m),   w*(Y,u) := (C_3kappa_*^{1/2})^{|Y|} 2^{-Δ_Y/2} χ(Y),  C_3 := 6000,

and w*(e) := 1 for the elements at the times 0 and t.

**Lemma 34 (PROVED).** Let |kappa'| <= kappa_*. Then |ζ(q)| <= |ε|^{[s in q]}|ε'|^{[s' in q]} prod_e w(e) for every polymer q, the product over its elements, where w(x,j) = (1.1kappa_*)^{k_x}, w(A,j) = e^{-ŷ_m|A|} for 0 < j < t; w(x,j) = 1, w(A,j) = e^{-ŷ_m|A|/2} for j = 0, t; and w(Y,u) = kappa_*^{1/2}w*(Y,u).

*Proof.* |kappa_1| <= 1.1kappa_* by Lemma 31(a). In (7.7) every link l that is not covered at u, with the flux m != m_0, lies in a string or ring at both times u ± 1/2. Give the factor e^{-ŷ_m/2} >= (e^{-y_m})^{1/2} to each of them. So the string (A,j), 0 < j < t, gets e^{-ŷ_m|A|} times e^{ŷ_m/2} for each pair (l,u), u = j ± 1/2, l in A covered at u. ŷ_m <= 1, and for each event these factors are together at most e^{|arc(Y)|}. By Lemma 32(b)-(d) (events in a place without gluinos are V-events), the factors of the event Y are at most e^{(1+x_{m_0})|Y|}(2000kappa_*)^{|Y|}2^{-Δ_Y/2}χ(Y) <= (6000kappa_*)^{|Y|}2^{-Δ_Y/2}χ(Y), and |Y| >= 1. QED

*Lumps.* A string or ring is called *light* if its flux is low, and *heavy* if its flux is high. Let q be a polymer. Remove all light strings and rings from the set of its elements. The connected components of the rest with respect to the links (1)-(6) are called the *lumps* of q. For a lump g let g° be the set of its elements at times different from 0 and t, n(g) the number of its gluino sites, n'(g) the number of its events. The *fluxes of an element* are its flux labels; the fluxes of g are the fluxes of all its elements.

**Lemma 35 (PROVED).** Let g be a lump of a polymer q.
(a) If g has no element at the time 0 and contains no heavy ring, then there is an event Y in g with χ(Y) <= eta(M+1), where M is a low flux of Y. The same is true if g has no element at the time t.
(b) Any two fluxes of g differ by at most 6n(g) + sum_{Y in g}Δ_Y. So in the situation of (a), for every flux m of g,

  prod_{Y in g}χ(Y) <= eta(m+1) 7^{n(g)} prod_{Y in g}(1+Δ_Y).      (7.8)

(c) If g contains (x,j) and (x',j), then sum_{Y in g}|arc(Y)| + sum |A| (over the heavy strings and rings of g) is at least the distance of x and x' on the ring.
(d) Suppose that there are no heavy strings and no rings at the times 0 and t. If g° is not empty, it is connected with respect to the links (1)-(6). If g has no element at the time 0, then g° is not empty and determines g.

*Proof.* (a) If g has no elements at integer times, it consists of one event Y, because events of the same history are linked only through other elements. The fluxes of arc(Y) at u ± 1/2 are low, because otherwise a heavy string or ring would be linked to Y. So let j be the first integer time at which g has an element; j >= 1. Since there are no heavy rings and the ends of heavy strings are linked to them, there is a gluino site (x,j) in g. x is not occupied in a_{j-1}, since (x,j-1) would be in g by rule (1). So x is in the arc of an event Y at u = j-1/2, which belongs to g by rule (2). No site of arc(Y) is occupied in a_{j-1}, and the flux M of arc(Y) at the time j-1 is low; otherwise g had an element at the time j-1 (rules (2) and (5)). The second statement follows by reflection of the time.
(b) Two linked elements of g are connected by a chain of linked elements such that neighbours in the chain have a common flux: for (1), if x is not covered between j and j', the labels are the same, and if it is covered by an event Y, both are linked to Y, and the fluxes next to x are labels of Y; (2) is the same; in (4) the flux of a string is a flux of its end; in (5) a common site x' of A and arc(Y) has a link next to it that lies in A, and its flux is a label of Y; for two strings in (6) that are not equal use their common end; two rings at the times j and j+1 have the same flux, or all links are covered at j+1/2, and then this is done by one event with the full ring as arc, which is linked to both. So the difference of two fluxes of g is at most the sum over all elements of g of the largest difference of two fluxes of this element. It is at most 2 for a gluino site, 0 for a string or ring, and for an event at most Δ_Y plus twice the number of the gluino sites in arc(Y) at the two times u ± 1/2, because next to an occupied site the flux changes by at most 2. Every gluino site is counted by at most two events. This gives the first statement. With Y and M of (a), M+1 <= (m+1) + 6n(g) + sum Δ_Y <= (m+1)7^{n(g)} prod(1+Δ_Y).
(c) A chain of linked elements from (x,j) to (x',j) moves in space only within the arcs of events, heavy strings and rings.
(d) The only elements at the times 0 and t in g are gluino sites. Consider (x,t). If x is not covered at t-1/2, it is linked to (x,t-1) and to nothing else in g. If x is covered by the event Y, it is linked to Y and perhaps to (x,t-1), which is linked to Y. So its neighbours are linked among themselves, and nothing is disconnected if (x,t) is removed; the same for the time 0. If g has no element at the time 0 and (x,t) is in g, then x is covered at t-1/2 or occupied in a_{t-1} (and then t-1 > 0), so g° is not empty; and (x,t) is in g if and only if x is an occupied site in the final state of an event of g° at the time t-1/2, or (x,t-1) is in g° and x is not covered by an event of g°. QED

*Free pairs.* For m_0 = 1 let R be the largest integer r with e^{-x_3r} >= kappa^{1/2}, and let 𝔉 be the set of the label states X with exactly two occupied sites, both with k_x = 1, with the flux 3 on one of the two arcs between them, of length r(X) <= R, and the flux 1 on the other arc. By Lemma 3 and Lemma 30(d), 2.38 eta <= 2x_2 <= x_3 <= 8 eta. So

  1 <= R,   eta R <= L/4,   R <= L/(2x_3) <= L/(4x_2) < n_s/4.      (7.9)

The flux 3 is low, so an X in 𝔉 has as elements two gluino sites and one light string. For m_0 = 2 let 𝔉 be empty.

*Sums over lumps.* Let eps_0 := gamma^{1/16}, eps_1 := gamma^{1/4}, c_2 := c_1/100, and

  a(x,j) := eps_0,   a(Y,u) := eps_0(1+|Y|),   a(A,j) := eps_0(1+|A|) for heavy and a(A,j) := eps_0(1+eta|A|) for light strings and rings,
  ŵ(g) := prod_{e in g} w*(e)e^{a(e)} · prod_{Y in g}2^{Δ_Y/8} · e^{2n(g)+2n'(g)}.

**Lemma 36 (PROVED).** Let gamma be small. Consider the lumps g of the polymers in the strip [0,t] with a_0 = vac and a_t in {vac} ∪ 𝔉. Let x be a site, 1 <= j <= t an integer, and m a flux.
(E1) The sum of ŵ(g) over all g that contain the gluino site (x,j) with the flux m on a given side of it is at most eps_1 eta(m+1).
(E2) The sum over all g that contain gluino sites (x,j) and (x+r,j), 1 <= r <= n_s-1, with the flux m to the right of (x,j), is at most eps_1 eta(m+1) e^{-c_2 min(r,n_s-r)}.
(E3) The sum over all g that contain an event (Y,u), u given, with x in arc(Y) and with the flux m on the link to the right of x at the time u-1/2 (or: u+1/2) is at most eps_1 eta(m+1).
(E4) The sum over all g that contain a heavy string or ring (A,j) with the flux m and x in A is at most eps_1 eta(m+1).

*Proof.* C denotes absolute constants. *Step 1: counting events.* Let 0 < λ <= 10^{-3}. The sum of λ^{|Y|} over all events Y (without labels) with x in arc(Y) is at most 10λ. Indeed there are at most 3(d+1) letters of range d whose arc contains x, and at most 3(d+1)(d'+1) letters of range d' whose arc meets the arc of a given letter of range d. With σ := 10λ, sum_{d'} 3(d'+1)λ^{d'}e^{2σ(1+d')} <= σ. As in the proof of Lemma 25 this implies that the sum of λ^{|Y|} over the events that contain a given letter of range d is at most λ^d e^{2σ(1+d)}, and the sum over the letters whose arc contains x is again at most σ.
*Labels.* If the flux of one link in arc(Y) or next to it is given at one of the times u ± 1/2, there are at most 8^{|arc(Y)|+1} possibilities for the labels at this time (per site: k = 0 or 3 and no change of the flux, k = 1 or 2 and three possible changes). If arc(Y) is not the full ring, the fluxes next to it are the same at the other time, and there are again at most 8^{|arc(Y)|+1} possibilities. For the full ring we use the factor 2^{-Δ_Y/8}: the sum over the flux of one link at the other time is at most 12. So the sum of 2^{-Δ_Y/8} over the possible labels is at most 12·64^{|arc(Y)|+1} <= (5·10^4)^{|Y|}.
*Step 2: connected sets.* Let C_9 be a large absolute constant. For elements e at times 0 < j < t, and events, with labels, that are no light strings or rings, put |e| := 0 for a gluino site, |Y| for an event, |A| for a heavy string or ring, and

  w°(x,j) := C_9gamma^{1/2},   w°(Y,u) := (C_9gamma^5)^{|Y|}2^{-Δ_Y/8},   w°(A,j) := C_9gamma^{1/2}e^{-0.04c_1|A|}.

Write e ≈ e' if e, e' are linked by one of the rules (1) (with equal labels), (2), (4), (5), or if they are two rings of the same flux at consecutive times. By the proof of Lemma 35(b), (d) the set g° is connected with respect to ≈. For b := gamma^{1/4} and small gamma

  sum_{e' ≈ e} w°(e')e^{2b(1+|e'|)} <= b(1+|e|).      (7.10)

Indeed, if e = (x,j): there are at most two sites by rule (1), events with x in their arc at the times j ± 1/2 (Step 1 with λ = Cgamma^5; the fluxes next to x are given), and one heavy string on each side, whose flux is given and whose length is summed with sum_r e^{-0.03c_1r} <= C. If e = (Y,u): the gluino sites in arc(Y) are given by the labels of Y, at most 2(|Y|+1); at each of the times u ± 1/2, either there are occupied sites in arc(Y), and the heavy strings are the ones between them and at most two others, whose lengths are summed; or there is none, and there is at most one heavy string or ring, whose flux is given, and the sum over the positions of its two ends is at most C. If e = (A,j): there are at most two ends, each with at most 9 possible labels, one ring of the same flux at each of the times j ± 1, and events at the times j ± 1/2 whose arcs meet A; the sum over them is at most C gamma^5(|A|+1). So the left side of (7.10) is at most C gamma^{1/2}(1+|e|). As in the proof of Lemma 25, (7.10) implies

  sum_{G connected, e in G} prod_{e' in G}w°(e') <= w°(e)e^{2b(1+|e|)}.      (7.11)

*Step 3: the weight of a lump.* For every flux m of g

  ŵ(g) <= C eta(m+1) prod_{e in g°}w°(e).      (7.12)

First let g contain no heavy ring. Use (7.8). For an event, (C_3gamma^5)^{|Y|}2^{-Δ_Y/2+Δ_Y/8}(1+Δ_Y)e^{2+eps_0(1+|Y|)} <= (C_9gamma^5)^{|Y|}2^{-Δ_Y/8}, because (1+Δ)2^{-Δ/4} <= 3. For a gluino site at a time 0 < j < t, 7gamma^{k_x}e^{2+eps_0} <= C_9gamma^{1/2}·gamma^{1/2}, and the last factor is divided among the heavy strings that end at this site, gamma^{1/4} for each side. So every heavy string gets gamma^{1/2}, and gamma^{1/2}e^{-0.1c_1|A|+eps_0(1+|A|)} <= w°(A,j). At the time t there are at most two gluino sites. If g contains heavy rings, each of them has e^{-0.1c_1n_s+eps_0(1+n_s)} <= eta w°(ring) (see "Parameters"), and one factor eta is enough.
*Step 4.* (E1) For j < t apply (7.12) and (7.11) with e = (x,j); there are at most 9 possibilities for its labels. For j = t, by Lemma 35(d), g° contains (x,t-1) with the same labels or an event at t-1/2 with x in its arc; use Step 1 for the latter. (E3) is (7.12) and (7.11) with e = (Y,u) and Step 1. (E4) The sum over the strings A that contain x is at most sum_r (r+1)C_9gamma^{1/2}e^{-0.03c_1r}, and there is one ring. (E2) By Lemma 35(c), 1 <= e^{-c_2min(r,n_s-r)}prod_{e in g°}e^{c_2|e|}. The proof of (E1) does not change if the weights w° are multiplied with e^{c_2|e|}. QED

### 7.6 Sums over polymers, convergence

For a polymer q let w*(q) := prod_{e in q}w*(e) and a(q) := sum_{e in q}a(e).

**Lemma 37 (PROVED).** Let gamma be small; if the states X in 𝔉 are admitted at the time t, let also kappa_* = 2kappa. There is an absolute C_12 with the following properties.
(a) Consider the polymers q with a_0 = vac and a_t in {vac} ∪ 𝔉. Let x be a site, 0 < j <= t, and u a half-integer time. The sum of w*(q)e^{a(q)} over the q that contain the gluino site (x,j), over the q that contain an event (Y,u) with x in arc(Y), and over the q that contain a heavy string or ring (A,j) with x in A, are each at most C_12 eps_1 eta. The sum over the q that contain a light string or ring (A,j) with x in A is at most C_12 eps_1^{1/2}.
(b) Let X' be in 𝔉. The sum of w*(q)e^{a(q)} over all polymers that contain the source X' at the time 0, with a_t in {vac} ∪ 𝔉, is at most C_12.
(c) Let s, s' be any sources. The sum of w*(q)e^{a(q)} over all polymers that contain s' at the time 0 or s at the time t (with a_0 in {vac,s'}, a_t in {vac,s}; or with a_t in {vac} ∪ 𝔉 instead of s) is at most a number K that does not depend on t and kappa'.

*Proof.* *Ports.* The *objects* of a polymer q are its lumps and its light strings and rings. A *port* of a lump g is
(P1) a gluino site (x,j) of g together with one of its sides, if the flux on this side is low and not m_0; or
(P2) an event (Y,u) of g together with one of the times j = u ± 1/2, if no site of arc(Y) is occupied in a_j and the flux of arc(Y) in a_j is low and not m_0.
To a port belongs exactly one light string or ring of q: the one at the time j that contains the link next to x on the given side, or the links of arc(Y) and next to it. A light ring at the time j has two ports (P3), one for each of the times j ± 1; the ring of the same flux at this time belongs to it, if there is one. A lump g has at most 2n(g)+2n'(g) ports.
If a light string or ring (A,j) is linked to an element e of a lump by the rules (4), (5), then e is an end of A, or an event whose arc contains an end of A (so that it is linked to this end), or an event Y with arc(Y) in the interior of A, for which A belongs to a port (P2). Light strings that meet have a common end; light rings of different fluxes at consecutive times are linked to a common event. So, if some objects of q are known and not all, then the light string or ring that belongs to some port of a known object, or a lump that is linked to a known light string or ring, is unknown, because q is connected.
*Exploration.* Let 𝒦_0 be a non-empty set of objects of q such that all lumps that are linked to light strings or rings of 𝒦_0 are in 𝒦_0. Explore q in steps: in every step take the first port (in some fixed order of all possible ports) of the known objects that has not been treated, and treat it: if the light string or ring that belongs to it is not known yet, it becomes known, together with all unknown lumps that are linked to it. After finitely many steps all ports of the known objects are treated, and then all objects of q are known. For fixed 𝒦_0 consider all q that contain 𝒦_0. The *cost* of a new object is prod w*(e)e^{a(e)}, the product over its elements, for a lump times prod_Y 2^{Δ_Y/8}. Suppose that in every step, for every given past,

  the sum over all possible results of this step of prod_{new objects} (cost · e^{number of ports}) is at most e.      (7.13)

Then the sum over all q of the product of the costs of all objects not in 𝒦_0 is at most e^{number of ports of 𝒦_0}. To see this, let S_i be the sum over the possible courses of the first i steps of prod(costs of the new objects)·e^{number of ports not treated yet}, where an exploration that has ended is continued without change. By (7.13) S_{i+1} <= S_i, because each step removes one untreated port. Every q is explored in finitely many steps, so the sum in question is at most sup_i S_i <= S_0.
*Proof of (7.13)*, if 𝒦_0 contains all lumps with elements at the time 0. Then the new lumps are of the kind considered in Lemma 36, and the cost of a lump times e^{number of ports} is at most ŵ(g). Let (A,j) be the light string or ring that belongs to the treated port, m its flux. If it is known, the sum is 1. Otherwise the new objects are (A,j), possibly lumps that contain its ends, and *inner* lumps, which contain an event at one of the times j ± 1/2 with an arc in the interior of A and the flux m at the time j. By (E3) the sum over all sets of inner lumps of prod ŵ is at most exp(2(|A|+1)eps_1 eta(m+1)). Since m+1 >= 4, Lemma 30(a) gives eta <= ŷ_m/(16c_1), eta(m+1) <= ŷ_m/(4c_1); so for 0 < j < t the cost of (A,j) together with its inner lumps contributes at most

  e^{-0.1ŷ_m|A| + eps_0(1+eta|A|) + 2(|A|+1)eps_1 eta(m+1)} <= (1+3eps_0)e^{-0.05ŷ_m|A|}.      (7.14)

For j = t we have |A| <= R, and by (7.9) the corresponding number is at most exp(eps_0(1+L/4) + eps_1(L+4)) <= 1 + eps_0^{1/2} for W >= W_1, because kappa_* = 2kappa.
(P1) Let (x,j) be the site, and let the string leave it to the right (the other case is the same). Let y_0 be the first known gluino site (y_0,j) to the right of x (y_0 = x, if no other one is known). Then the other end y of A is y_0, or (y,j) belongs to a new lump and lies before y_0. In the first case the result is determined up to the inner lumps. By (E1) the sum is, for j < t, at most (1+3eps_0)(1 + sum_{r>=1}e^{-0.05ŷ_mr}eps_1 eta(m+1)) <= (1+3eps_0)(1 + 20eps_1/(4c_1)) <= e, and for j = t at most (1+eps_0^{1/2})(1+4R eps_1 eta) <= e.
(P2) Let first j < t. The possibilities are: both ends of A are known; then they are the nearest known gluino sites at the time j on both sides of arc(Y). Exactly one end is known. Both ends belong to new lumps, two different ones. Both ends belong to the same new lump, at different sites. A has the length n_s, and its only end belongs to a new lump. A is a ring. By (E1) and (E2) the corresponding sums are at most (1+3eps_0) times

  1;   2 sum_{r>=0}e^{-0.05ŷ_mr}eps_1 eta(m+1) <= C eps_1;   ( sum_{r>=0}e^{-0.05ŷ_mr}eps_1 eta(m+1) )^2 <= C eps_1^2;
  sum_{r=1}^{n_s-1} (r+1)e^{-0.05ŷ_mr}e^{-c_2min(r,n_s-r)}eps_1 eta(m+1) <= C eps_1;   n_s e^{-0.05ŷ_mn_s}eps_1 eta(m+1) <= C eps_1;   e^{2-0.05ŷ_mn_s} <= C gamma.

(In the fourth sum the part r <= n_s/2 is at most C eps_1 eta(m+1), and eta(m+1) <= 1; the part r > n_s/2 is at most C n_s e^{-0.025ŷ_mn_s}eps_1 eta(m+1), and n_s eta(m+1)exp(-0.025c_1 eta(m+1)^2n_s) <= C.) The sum of all is at most e. For j = t only strings with |A| <= R occur, and the first four sums are at most (1+eps_0^{1/2}) times 1, C R eps_1 eta <= C L eps_1, (C L eps_1)^2 and C eps_1 eta.
(P3) There is nothing new, or a new ring of the same flux: 1 + C gamma <= e. This proves (7.13).
*(a).* Let q contain (x,j), let m be the flux on its left side, g_0 the lump that contains it, and 𝒦_0 := {g_0}. By Lemma 33(d) m - m_0 <= sum_{Y in q}Δ_Y, as a_0 = vac. So 1 <= 2^{-(m-m_0)/8}prod_Y2^{Δ_Y/8}, and by the exploration and (E1) the sum in question is at most sum_m 2^{-(m-m_0)/8} sum_{g_0}ŵ(g_0) <= sum_m 2^{-(m-m_0)/8}eps_1 eta(m+1) <= C eps_1 eta. For events and heavy strings and rings use (E3) and (E4) in the same way. If q contains the light string or ring (A,j), let 𝒦_0 consist of it and of the lumps that are linked to it. The sum over the possible 𝒦_0 with x in A and with the flux m is estimated as in the last four cases of (P2), with nothing known, and at the end one sums over m with the factor 2^{-(m-m_0)/8}. For j < t this gives C eps_1, for j = t at most (C L eps_1)^2 + C eps_1 <= eps_1^{1/2}.
*(b).* Let x', y' be the sites of X' and A' its string. Let 𝒦_0 consist of the lumps that contain (x',0) or (y',0), of (A',0), and of the inner lumps of (A',0), which have an event at the time 1/2 with an arc in the interior of A'. As in Step 3 of the proof of Lemma 36, but without using (7.8), ŵ(g) <= C prod_{e in g°}w°(e) for the lumps with elements at the time 0. If g contains (x',0) and g° is not empty, then g° contains (x',1) with the same labels, or an event at the time 1/2 with x' in its arc; and g° is connected and determines g up to a bounded number of possibilities. If g° is empty, then t = 1 and g contains only gluino sites over x' or y'. So by (7.11) the sum over the g that contain (x',0) of ŵ(g) is at most C. The inner lumps contribute at most exp((R+1)·4eps_1 eta) <= e, and e^{a(A',0)} <= e. So the sum over the possible 𝒦_0 of the costs, with e^{number of ports}, is at most C, and the exploration gives the claim.
*(c).* Let 𝒦_0 consist of all objects that contain elements of s or s' and of the lumps that are linked to them by a light string or ring of s or s'. Every connected component (with respect to ≈) of the union of the g°, g in 𝒦_0 a lump, contains an element that is linked to one of the finitely many elements of s and s'. So by (7.11) the sum over all possible 𝒦_0 of the product of the ŵ(g) is at most exp(C sum_{e in s or s'}(1+|e|))·e^{C n_s}, with |e| <= n_s. (If the time t is not fixed by s, but a_t = X in 𝔉, the lumps with sites of X that are not in 𝒦_0 are found in the exploration.) The rest is as before. QED

*Clusters.* They are defined as in section 6.4, with the polymers of 7.4. Three systems of polymers in the strip [0,t] will be used:
(S0) no sources, a_0 = a_t = vac; here kappa_* = rho_1 is allowed;
(S1) m_0 = 1, kappa_* = 2kappa, a_0 in {vac,s'} with one fixed source s', and a_t in {vac} ∪ 𝔉;
(S2) kappa_* = 2kappa, a_0 in {vac,s'}, a_t in {vac,s} with fixed sources s, s'.
Give the sources weights: put w^(q) := w*(q)ϑ'^{[s' in q]}ϑ^{[s in q]}, with ϑ' := eps_0/(8C_12) for s' in 𝔉 in the system (S1); in all other cases ϑ, ϑ' > 0 are chosen so small, depending on s, s', that ϑK, ϑ'K <= eps_0/8 with the number K of Lemma 37(c). In (S1) the X in 𝔉 at the time t have the weight 1.

**Lemma 38 (PROVED).** Let gamma be small. In the three systems, for every polymer q,

  sum_{q' not compatible with q} w^(q')e^{a(q')} <= a(q).      (7.15)

So for all activities with |ζ(q)| <= w^(q) the logarithm of the sum over all sets of pairwise compatible polymers of prod ζ is the absolutely convergent sum of all phi(𝒞), and

  sum_{𝒞 contains q} |phi^T(𝒞)| prod_{q'}w^(q')^{𝒞(q')} <= w^(q)e^{a(q)};   sum_{𝒞 contains a polymer with the source s'} |phi^T(𝒞)| prod w^(q')^{𝒞(q')} <= eps_0/8.      (7.16)

*Proof.* The q' that contain a fixed source contribute together at most eps_0/4 <= a(q)/4, by Lemma 37(b),(c). Every other q' contains an element e' that is linked to an element e of q. Use Lemma 37(a). If e = (x,j), then e' is a gluino site over x (three times), or an event at j ± 1/2 with x in its arc, or a string or ring at the time j that contains x: together at most 6C_12eps_1 eta + C_12eps_1^{1/2} <= eps_0/4. If e = (Y,u) or a heavy string or ring, e' covers one of the at most |e|+1 sites of its arc, at one of at most three times, and the sum is at most (1+|e|)eps_0/4. If e = (A,j) is a light string or ring, then e' is a gluino site in A or an event at j ± 1/2 whose arc meets A (at most 3(|A|+1)C_12eps_1 eta), or q' has no gluino site in A at the time j and e' is a string or ring at the time j that contains A, or a ring at the time j ± 1; in the last cases it contains a given site of A, and the sum is at most 3C_12(eps_1 eta + eps_1^{1/2}). Together this is at most (eps_0/4)(1+eta|A|). So the sum over all q' is at most a(q)/4 + a(q)/4. This is the criterion of Kotecky and Preiss, and the first inequality in (7.16) is its usual consequence. The second one follows by summing over q, with Lemma 37(b),(c). QED

## 8. Numerical checks

All of them are my own runs; the programs are in `work_k/q2d/num/`. (NUMERICAL)

1. *Lemma 1* (`check1.c`; 5 x 6 and 7 x 6 tori, the full matrix H for random SU(2) links of five degrees of roughness, X_k = -Tr H^k/(2k)). X_1 = X_2 = X_3 = 0. X_4 = (1/4) sum_p chi_1(U_p) to all 8 printed digits. The odd orders k = n_mu (5 on 5 x 6, 7 on 7 x 6) are + sum_lines chi_1(P_line) to all digits. So the factor 1/4 for a plaquette, the factor 1 for a line and both signs are right.
2. *Lemma 2* (same runs). |X_k(U) - X_k(1)|/S(U) for the contractible orders is at most 1.99 (k = 4) and 8.4 (k = 6). The bound in the proof is k^3 3^{k-1} = 1728 and 52488. (The exact constant for k = 4 is 2.) So C_1 = 2200 is far from optimal, but on the safe side.
3. *Lemmas 3 and 8* (`check2.py`; beta from 10^{-3} to 10^5, m <= 60, Bessel ratios by backward recurrence). All inequalities hold with a positive margin; the smallest relative margins are 0.4% for x_2 >= 1.19 eta, and about 10^{-13} for the upper bound in 8(a), which becomes an equality for beta -> 0.
4. *Lemmas 4 and 9* (`check3.c`, `check3.py`; heat bath, 2·10^5 sweeps, 5 x 5 at beta = 3 and 12, 4 x 4 at beta = 20, against the exact sums over m). Tested: <chi_1(U_p)>; a 3 x 3 loop times the plaquette in its centre (nested loops); a 2 x 1 loop times a plaquette with common links; one line; two lines at the distances 1 and 2; the square of a line; a line with a 1 x 2 detour times another line. With a second run at beta = 3 (10^6 sweeps) these are 32 numbers. 30 of them agree within 1.8 standard deviations; the two others deviate by 2.4 (2 x 1 loop, beta = 3, first run; 1.0 in the longer second run) and 2.1 (two lines at the distance 2, beta = 3, second run; 0.4 in the first run), as one expects by chance. Example (4 x 4, beta = 20): nested loops 1.770(5) against 1.7708, one line 0.252(6) against 0.2493, detour times line 0.616(5) against 0.6140.
5. *Lemma 15* (`check4.py`). The part of (1/2) log det with e^{±i alpha} on Z/24 x Z/n, (n,kappa) = (3,0.1), (4,0.2), (5,0.3), agrees with -sum_p e^{-n eps_p} cos(alpha) to 14 digits. The momentum space determinant reproduces the coefficients of check 1 at U = 1.
6. *The leading flux term* (`check4.py`; exact sums over m, n = 5,10,...,40, beta/n^2 from 10^{-3} to 10^3). 4n^2(E_n[h]-E_{2n}[h])/eta lies between 11.2 and 13.4 for theta < 1, and 4n^2(E_n[h]-E_{2n}[h])/(n^2 eta^2 e^{-x_2n^2}) lies between 3.6 and 48 for theta >= 1. So the two lower bounds of section 4.9 have the right form.
7. *Lemma 16 and Lemma 17* (`check5.py`, `check6.py`). For random SU(2) links on 2 x 2 and 2 x 3 tori (2 sites in space, kappa = 0.23, the full Fock space of dimension 64) the trace of the product of the slice operators agrees with det(1-kappa H)^{1/2} to 14 digits. The slice operator was used in the form kappa^{N/2} e^{K^*} J Gamma(Y) e^{K} kappa^{N/2}, Y and K the pair of matrices (1/2)[(1-kappa T_1)^{-1} ± (1-kappa T_1^T)^{-1}]; `check6.py` shows that this is A G A^* to 16 digits (kappa = 0.05, 0.1, 0.3), that <0|X|0> = J, and that the bounds of Lemma 17(b),(c) hold (||X - |0><0||| is about 1.1 kappa, the bound is 4 kappa n_s^{1/2}).

## 9. What is not proved, weak points

1. **OPEN: one absolute bound for the mass in Theorem 2.** (ORD) is not proved for W_1 <= W < W_1(1+beta)^{12} together with n > c_H W^2 and x_2 n^2 + C_8 n > (2n-4) log W. This is weak coupling (beta larger than a small power of W; for beta <= beta_0 Theorem 2P has an absolute bound) and at the same time a very large torus.
What goes wrong there: the tension x_3 of the string is about 4/beta, so strings of all lengths up to r ~ L/x_3 ~ beta L matter. In the expansion of section 6 a small gluino loop inside the string and the same loop in the vacuum outside are estimated separately, each by its absolute value. Their number is proportional to r, so the sum is of the order kappa^4 beta L per unit of time, and this is not small if beta is a large power of W. In truth the two contributions cancel up to a factor of the order x_3, because at x_3 = 0 the gauge field does not depend on time and contractible gluino loops do not see it.
2. *How the gap could be closed (ARGUED, not a proof).* Remove the free vacuum pairs by the exact Bogoliubov transformation B(U) that diagonalizes X(U) for fixed U (on each plane of section 5.3 a rotation by the angle phi, tan 2phi = 2kappa^2 sin(theta)/(1-2kappa cos(theta))). T is unitarily equivalent to E^{1/2} V l Gamma(nu) V^* E^{1/2} with V = E^{-1/2}B^{-1}E^{1/2}B, and V = 1 at x_3 = 0. In this form the vacuum is changed only by terms with a factor x_3, inside a string as well as outside, and r x_3 <= C L. An expansion like the one of section 6 should then converge uniformly in beta. One needs in addition the sector with one unit of constant flux (even m) for n > c_H W^2, for which Lemma 19 already contains the Taylor coefficients.
3. *Constants.* W_0 is of the order 10^{12}. W_1, c_H, C_8 are absolute, but I did not compute them; the proof of Theorem 2P (powers like kappa^{0.03} that have to beat fixed constants) needs an astronomically large W_1. The constant C_1 = 2200 in Lemma 2 is about 1000 times too large. The exponents 1/2 in Theorem 2H and 12 in Theorem 2P are artefacts of the methods.
4. *Dependence on other texts.* Lemma 16(a) (the trace formula for the transfer operator) is taken from attack.md, Lemma 1; I checked that its proof works in two dimensions, and I checked the formula numerically (section 7, item 7). The convergence criterion for polymer expansions is the one of Kotecky and Preiss. h_m in 4.2 is taken from attack.md, Proposition Q.
5. *Not checked numerically:* the sign of dPhi/dM itself on small tori, and the constants in sections 5 and 6.
6. *Small n.* Theorem 1 holds for all n >= 1. Theorem 2 is claimed only for n >= 5; the place where n >= 5 is used is the comparison of the flux term with the winding lines in section 4.9 (n^2 W^4 (C W^{-0.9})^n small) and Step 3 of section 5.6.
