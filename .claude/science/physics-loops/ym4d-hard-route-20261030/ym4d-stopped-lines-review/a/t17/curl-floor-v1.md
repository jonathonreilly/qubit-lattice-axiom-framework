# A gapless phase keeps a definite curl signal at every late separation (November family)

Hand proof, written on 23 December during the review. The idea is taken from row 2456, `record/ym4d-method-transfer-astra63/transfer.md` lines 31115-31295, (1796)-(1806), which is for the October family.
The inputs I1 to I4 are statements about the November family that other rows have checked. Nothing here says that a phase has a gap.

## Setting

The selected SU(2) vacuum of `record/library/next-plan-2569-astra63.md` lines 30-52. K is the closed span of the stress words on the vacuum Omega, H the Hamiltonian, P_b the spectral projection of H on [0,b],
D the intersection of the domains of (1+H)^k. W_ij = d_i T_0j - d_j T_0i. "Universal" means: independent of the phase, of v and of t.

    w(b)   = | P_b W_ij(0) Omega |        the same for ij = 12, 13, 23, by rotations; increasing in b; polynomially bounded for large b
    z(v)   = log( v^5 / w(v) )
    Z(v)   = sum_{j>=0} 2^(-j-1) z(2^j v)
    B(v)   = 1 + sum_{j>=0} 2^(-j) log( w(2^(j+1) v) / w(v) )
    y(t)^2 = t^10 int e^(-2tE) dmu(E),    mu([0,b]) = w(b)^2        (this is y of plan 2569, lines 35-39)
    L(t)   = 1 + log( 1 + log t )

**Theorem.** There is a universal A such that m_phys = 0 implies Z(v) <= A for every v > 0.

**Corollary.** There is a universal c > 0, and for each phase a t_* with this property: m_phys = 0 implies y(t) >= c L(t)^(-5) for every t >= t_*.
So one single t >= t_* with y(t) < c L(t)^(-5) gives m_phys > 0, with no condition on other times. The checked result is y(t) >= c' exp(-C' sqrt(1+log(t/t_*))) (`plan-2569-P-astra63.md` line 408).

## Inputs

- **I1. Local inverse.** `plan-2569-P-astra63.md` lines 190-237 and 267-279; check `plan-2569-P-carbon-check.md` lines 146-152. Let V be a compactly supported smear of stress components or curls (a smear in time alone is allowed),
  g a smooth weight on a short time interval of the type fixed there, V_s = e^(isH) V e^(-isH), S = int g(s) V_s V_s^* ds, lambda > 0. Then R = (1 + lambda S)^(-1) exists as a two-sided inverse on D, maps D into D, 0 <= R <= 1,
  and commutes on D with everything that commutes with S. It is localized where the V_s are. For unit vectors x in D: int g |V_s^* R x|^2 ds <= 1/lambda. And 1 - R <= lambda S as forms on D.
  The cited text has V = V^*. In its lines 222-232 V occurs only through norms |V_s x|, because the k-fold commutator of H with S is i^k int g^(k) V_s V_s^* ds. So V^* takes the place of V there. The last two statements follow from
  (1+lambda S) R = 1 and from lambda S - (1-R) = (Q-1) R (Q-1) with Q = 1 + lambda S.
- **I2. Averages over growing balls.** Same file lines 247-257; check lines 153-156. Let A be a self-adjoint bounded operator of norm at most 1, localized in a double cone of radius r, with translation derivatives of norm at most C/r, that commutes
  with its spacelike translates and, between vectors of D, with spacelike stress words. Let h be smooth on R^3 with integral one, h_l(z) = l^(-3) h(z/l), A_l = int h_l(z) A(z) dz (spatial translates). For unit x in P_E K:
  |d/dl <x, A_l x>| <= C sqrt(E) r l^(-3/2), and <x, A_l x> tends to <Omega, A Omega> as l grows.
- **I3. Rotation charge.** `next-plan-2569-astra63.md` lines 314-321 and `next-plan-2524-astra63.md` lines 320-338; checks `next-plan-2569-astra63-check.md` line 57 and `next-plan-2524-astra63-check.md` lines 114-146.
  Let g_R(x) = -|x|^2/2 for |x| <= R, continued smoothly to zero at |x| = 2R, and let h be a compactly supported time density of integral one. Then Q = int h(t) g_R(x) W_12(t,x) dt dx satisfies, between vectors of D,
  [Q, W_13(t',0) + i W_23(t',0)] = eps (W_13(t',0) + i W_23(t',0)) with eps = +1 or -1, as long as |t - t'| < R for t in the support of h.
- **I4. Known consequences.** If y(t) -> 0 for t -> infinity then l(t) -> 0 (`plan-2569-P-astra63.md` line 306 (6.3), checked in row 2578), and l(t) < kappa at one t gives m_phys > 0 (`next-plan-2569-astra63.md` line 64 (1), checked in row 2571).
  If m_phys = 0 then w(b) > 0 for every b > 0 (same plan, line 50: m_W/2 <= m_phys <= m_W). And y(t) <= C t for t >= t_0 (`plan-2569-P-astra63.md` line 168 (4.2)).

## Step 0. An analytic fact

Let U(t,x) be the translations of K, with spectrum in the closed forward cone. Let R' be a self-adjoint contraction and eta a vector with |eta| <= 1. Suppose that for some b > 0 and all unit vectors u in a dense set

    int_{|t|<b, |x|<b} | <R'u, U(t,x) eta> |^2 dt dx <= C_0 b^4 / lambda .

Then for y >= b and |tau|, |X| <= 6y:  | R' U(tau,X) e^(-yH) eta | <= (C_1/lambda)^(theta/2), with theta >= c_1 b/y, if lambda >= C_1.

*Proof.* Take the six null vectors n = (1, +-e_i), i = 1,2,3, numbers A_n = tau/6 +- X_i/2 and Y = y/6. Then sum_n (A_n + iY) n = (tau + i y, X). For real s_n put c_n = (A_n - s_n)/Y and
f_n(z) = s_n + Y (1 + c_n^2) z / (1 + c_n z). This is a real Moebius map with positive determinant, so it maps the upper half plane into itself, and f_n(i) = A_n + iY for every choice of s_n.
Let q(z) = <R'u, U( sum_n f_n(z) n ) eta>. It is bounded by 1 and analytic in the upper half plane, and q(i) = <R'u, U(tau,X) e^(-yH) eta> does not depend on the s_n. For |s_n| <= c b the numbers c_n are bounded. For real |z| <= c b/y
the point sum_n f_n(z) n lies in the box |t| < b, |x| < b, and if the s_n are independent and uniform on [-cb, cb] its distribution has density at most C b^(-4). The interval |z| <= c b/y has Poisson measure theta >= c_1 b/y as seen from i.
Subharmonicity gives log|q(i)| <= int_{|z|<=cb/y} log|q(z)| dP(z). Average over the s_n and use Jensen: log|q(i)| <= (theta/2) log(C_1/lambda). Take the supremum over u. QED

## Step 1. A local effect that is very rare in the vacuum is rare in every state of low energy

Let B = 1 - R with R as in I1, of radius r, and a = <Omega, B Omega>. If r E <= K_0, then

    | P_E B P_E | <= exp( 1 - c(K_0) (log(1/a))^(2/3) )        for small a.

*Proof.* Let x be a unit vector in P_E K with p = <x, Bx> > 0. Put eta = Bx and K_p = 1 + log(1/p). Then |eta| <= 1 and |P_E eta| >= p.
1. B(t,x) denotes the translates of B. Let S' be the average of B(t,x)^2 with a smooth probability density that is at least c/r^4 for |t| < r, |x| < r, and R' = (1 + lambda S')^(-1). For unit u:
   |<R'u, U(t,x) eta>| = |<R'u, B(t,x) U(t,x) x>| <= |B(t,x) R'u|, and the average of |B(t,x) R'u|^2 is at most 1/lambda. So Step 0 applies with b = r.
2. Let y >= r and phi = e^(-yH) eta. Then |phi| >= p e^(-yE). Choose lambda = exp( C_4 (y/r) (1 + Ey + K_p) ). For C_4 large Step 0 gives |R' U(tau,X) phi| <= |phi|/16 for |tau|, |X| <= 6y.
   So A' = 1 - R' has expectation at least 15/16 in all these translates of phi/|phi|. Cutting phi at energy E' = C_5 (1 + Ey + K_p)/y changes it by at most |phi|/32.
3. Smooth A' once more over radius r. The result A'' has translation derivatives of norm at most C/r, the same vacuum value, and expectation at least 15/16 in the translates with |tau|, |X| <= 5y.
   S' is bounded, maps D into D (translations act continuously on D) and commutes on D with spacelike stress words, and as a bounded operator with its spacelike translates. R' is a norm limit of polynomials in S'. So A'' is as required in I2, with radius C r.
4. Average A'' over |z| <= y with a nonnegative h of compact support. The expectation in the cut and normalized phi is at least 3/4. Integrate I2 from l = y to infinity: <Omega, A' Omega> >= 3/4 - C (r/y) sqrt(E' y) >= 1/2,
   if y/r = C_6 (1 + Er + sqrt(K_p)) with C_6 large, because then (r/y) sqrt(1 + Ey + K_p) <= C / sqrt(C_6).
5. On the other side <Omega, A' Omega> <= lambda |B Omega|^2 <= lambda a, because B^2 <= B. So log(1/a) <= log 2 + log lambda <= C(K_0) K_p^(3/2). QED

## Step 2. A normalized source

Suppose B(v) <= B_0. Constants C, c now depend on B_0 only. Let h be the convolution, over j = 0, 1, 2, ..., of q_j = ceil( 4(j+1) + 2 log_2( w(2^(j+1) v)/w(v) ) ) even smooth probability bumps of width 2 C_h/(2^j v),
where C_h is such that the transform of the unit bump has modulus at most 1/2 outside [-C_h, C_h]. The total width is at most D_0/v with D_0 = C B_0. So h is a smooth probability density, |h^(E)| >= 1/2 for |E| <= v/(2 D_0), and |h^(E)| <= 2^(-q_j) for |E| >= 2^(j-1) v.

Let Y = (W_13 + i W_23)/sqrt 2. Then |P_v Y(0) Omega| = w(v), because the two components are orthogonal by rotation. For e in [0,v] let F = w(v)^(-1) int h(t) e^(-iet) Y(t,0) dt. Then

    |F Omega| <= C,   |F^* Omega| <= C,   |P_v F Omega| >= c .

For the upper bounds: up to energy 2v use w(2v)/w(v) <= e^(B_0). On the shell from 2^j v to 2^(j+1) v, j >= 1, the shift by e leaves |E - e| >= 2^(j-1) v, and w(2^(j+1)v)/w(v) times 2^(-q_j) is at most 2^(-4(j+1)).
For the lower bound cover [0,v] by at most C D_0 intervals of half-width v/(2 D_0) and take e at the centre of the one that carries the largest part of P_v Y(0) Omega.

## Step 3. A local rotation charge

Let Q be as in I3 with this h and R = 128 (D_0+1)/v. As |g_R|_1 <= C R^5, the shell sum of Step 2 with e = 0 gives |Q Omega| <= C v^(-5) w(v). For |s|, |t| <= 1/v, on D: [Q(s), F(t)] = eps F(t) and [Q(s), F(t)^*] = -eps F(t)^*, with eps = +1 or -1.

## Step 4. Slow growth above v forces a definite size at v:  B(v) <= B_0 implies w(v) >= c(B_0) v^5

Let p be a weight as in I1 on |t| <= 1/(8v), F_- = int p(t) F(t) dt, Q_- = int p(s) Q(s) ds, and

    R_1 = (1 + lambda int p F(t) F(t)^* dt)^(-1),   R_2 = (1 + mu int p Q(s)^2 ds)^(-1),   G = R_1 F_-,   x = P_v F Omega / |P_v F Omega| .

- (a) Q(s) commutes with F(t) F(t)^*, hence with R_1. So [Q_-, G] = eps G on D.
- (b) |G| <= lambda^(-1/2) (bound F_-^* R_1 by I1 and take the adjoint). |Q_- R_2 u| <= mu^(-1/2) for unit u in D.
- (c) <Omega, (1-R_1) Omega> <= lambda C^2, and <Omega, (1-R_2) Omega> <= mu C^2 v^(-10) w(v)^2. Both effects have radius at most C/v.
- (d) On energies up to v the transform of p has real part at least 7/8, so Re <x, F_- Omega> >= (7/8) |P_v F Omega| >= c. By (c), Step 1 with E = v and |(1-R_1)x|^2 <= <x,(1-R_1)x>, some small lambda = lambda(B_0) gives |<x, G Omega>| >= c_1.
- (e) Take mu so large that (lambda mu)^(-1/2) <= c_1/8. Suppose that v^(-5) w(v) is so small that Step 1 for R_2 gives |<R_2 x, G Omega>| >= c_1/2 and that lambda^(-1/2) |Q_- Omega| <= c_1/8. By (a)
  eps <R_2 x, G Omega> = <Q_- R_2 x, G Omega> - <R_2 x, G Q_- Omega>, and the right side is at most (lambda mu)^(-1/2) + lambda^(-1/2) |Q_- Omega| <= c_1/4. Contradiction. So v^(-5) w(v) >= c(B_0).

## Step 5. All scales

Direct summation gives Z(v) = (z(v) + Z(2v))/2 and B(v) = 1 + 20 log 2 + 2 (z(v) - Z(2v)). Since B(v) >= 1, z(v) >= Z(2v) - 10 log 2.
Put B_0 = 9 + 20 log 2 and A = 10 log 2 + log(1/c(B_0)). If Z(2v) > A, then w(v) < c(B_0) v^5, so B(v) > B_0 by Step 4, so z(v) > Z(2v) + 4 and Z(v) > Z(2v) + 2.
So if Z(u) > A at one u, then Z(2^(-n) u) > A + 2n and z(2^(-n) u) > A + 2n for all n >= 1. As w is increasing, w(v) <= C v^(5 + 2/log 2) for v -> 0. Hence y(t) -> 0 for t -> infinity, and m_phys > 0 by I4. This proves the theorem.

## Step 6. One separation

e^(-2tv) w(v)^2 <= t^(-10) y(t)^2, so log( w(v)^2/v^10 ) <= log y(t)^2 - 10 log(vt) + 2vt. Let L = L(t), u = 1/(tL), J = ceil( 2 log_2(1 + log t) ).
For v = 2^j u with j <= J the right side is at most log( y(t)^2 L^10 ) + 2^(j+1)/L. With the weights 2^(-j-1) the last term adds up to (J+1)/L <= 5.
For j > J use log( w(v)^2/v^10 ) <= C (1 + |log v|), from I4 for small v and from the polynomial bound for large v. This part adds up to at most C 2^(-J) (2 + log t + log L + J), which tends to zero.
The theorem says that the whole sum is at least -2A. The weights up to J add up to at least 1/2. So y(t)^2 L^10 >= exp(-4A - 12) for t >= t_*. QED

## What it does not give

It does not find a low value. For free photons y is constant. It does not show that liminf y = 0 is enough; the dip has to go below L(t)^(-5).
