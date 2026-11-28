lead: anthropic/claude-fable-5-2 laptop subagent
Started Sat Nov 28 20:48:15 UTC 2026. Author only, checked by no one.

# Row 1753: second-well search in the frustrated coarse-plaquette block (SU(2))

## 0. Plan (written first; steps are filled in as they are done)

1. Read row 1751 (library/gap-cont-ct4-fable.md) in full, and ladders CONT and LANGEVIN.
2. Define the frustrated coarse-plaquette block exactly (links, plaquettes, block constraint, background).
3. Float-guided search for a second minimum of the block action for SU(2). Floats guide only.
4. Settle by proof or exact computation: a second well, or the strongest no-second-well statement.
5. Compare with the U(1) twin and with 5D SU(2).
6. State what remains for a background-uniform fluctuation gap (rung LV5).
7. Ladder update. RESULT line.

All steps done (21:35Z). Section map: 1 block; 2 reduction; 3 Theorem RING (one well without boundary staples); 4 float search; 5 Theorem WELL (a second well, exact certificate); 6 twins; 7 what it kills and what remains; 8 scripts; 9 ladder update.

Status: step 1 done (20:55Z). Read in full: the brief; row 1751; ladders CONT, LANGEVIN; row 1741 section 5 (the block map, (P1)-(P5), Lemma H). Read in part: the RESULT of check 1745 (it reports that "higher harmonics equal the conditional variance" FAILS and the rest holds or holds after correction; this row does not use that identification). Not read: row 1746 (LV5, queued).

## 1. The block (step 2)

Conventions as in row 1751: a unit quaternion is a point of S^3 in R^4, Re is the real part, <p,q> = Re(p conj(q)), Re(pq) = <p, conj(q)>.

Take L_c = 2 and one coarse plaquette in a lattice plane. Sites (i,j), 0 <= i,j <= 2. Corners (coarse sites) c_1=(0,0), c_2=(2,0), c_3=(2,2), c_4=(0,2). Edge midpoints m_1=(1,0), m_2=(2,1), m_3=(1,2), m_4=(0,1). Centre o=(1,1). Indices are mod 4.
- Eight boundary fine links: A_i from c_i to m_i, B_i from m_i to c_(i+1). The path of the coarse link i is W_i = A_i B_i.
- Four inner fine links ("spokes"): S_i from o to m_i.
- Four fine plaquettes: P_i = S_i B_i A_(i+1) conj(S_(i+1)), based at o, around the corner c_(i+1): o to m_i, to c_(i+1), to m_(i+1), back to o.
- Four coarse links V_i from c_i to c_(i+1), fixed. Coarse holonomy H_V = V_1 V_2 V_3 V_4.

The block action (log of the conditional density of the 12 fine links, given the coarse links and all links outside the block) is

  F(U) = b sum_i Re P_i + a sum_i Re(conj(V_i) A_i B_i) + sum_(12 links l) <f_l, U_l>,   b = beta > 0, a >= 0.

The vector f_l in R^4 is b times the sum of the staples of l that leave the block. In four dimensions a link lies in 6 plaquettes. A boundary link has 1 in the block, a spoke has 2. So |f_l| <= 5b on the boundary and |f_l| <= 4b on a spoke; all directions occur. "Frustrated" means H_V = -1 (centre frustration) or H_V near -1. The form is exact by (P3) of row 1741: every term contains each link at most once.

A second well means: a local maximum of F that is not global, or a disconnected set of global maximisers.

Status: step 2 done (21:00Z).

## 2. Reduction to a twisted ring when the boundary links carry no outer staple

**Lemma RED. PROVED (by hand, author only).** Put Y_i = S_i conj(A_i) (the path from o to c_i through m_i) and X_i = S_i B_i (the path from o to c_(i+1) through m_i). The map (A, B, S) -> (Y, X, S) is a diffeomorphism of (S^3)^12, and

  F = b sum_i <X_i, Y_(i+1)> + a sum_i <X_i, Y_i V_i> + sum_i <f_(S_i), S_i> + sum_i ( <f_(A_i), conj(Y_i) S_i> + <f_(B_i), conj(S_i) X_i> ).

*Proof.* A_i = conj(Y_i) S_i and B_i = conj(S_i) X_i, so the map has an inverse. P_i = X_i conj(Y_(i+1)), and A_i B_i = conj(Y_i) X_i, so Re(conj(V_i) A_i B_i) = Re(X_i conj(Y_i V_i)). QED

So if f_A = f_B = 0, the spokes decouple (each has a linear density, one well) and the rest is a ring of eight O(4) spins Y_1, X_1, Y_2, X_2, ..., X_4 with couplings a, b, a, b, ... Put s_1 = Y_1, s_2 = X_1 conj(V_1), s_3 = Y_2 conj(V_1), s_4 = X_2 conj(V_1 V_2), ..., s_8 = X_4 conj(V_1 V_2 V_3 V_4). Right multiplication is an isometry, so the first seven bonds become J_i <s_i, s_(i+1)>, and the last bond is b <X_4, Y_1> = b <s_8, s_1 K>, K = conj(H_V). The coarse field enters only through the twist K, and K only through theta, where Re K = cos(theta), theta in [0, pi]. Centre frustration is theta = pi.

## 3. Theorem RING: the twisted O(4) ring has one well

**Theorem RING. PROVED (by hand, author only).** Let N >= 3, J_1, ..., J_N > 0, K = cos(theta) + sin(theta) n a unit quaternion (n a unit imaginary quaternion). On (S^3)^N let

  E(s) = sum_(i=1..N) J_i <s_i, s_(i+1)>,   s_(N+1) := s_1 K.

Let M = max { sum_i J_i cos(d_i) : d in R^N, sum_i d_i = theta mod 2 pi }. Then
(i) every local maximum of E is a global maximum, and max E = M;
(ii) the set of global maximisers is connected;
(iii) every maximiser is abelian: s_i = s_1 exp(psi_i m) for one unit imaginary m (m = n if K is not +-1) and real psi_i.

*Proof.* Extend the data to all integers by s_(i+N) = s_i K, J_(i+N) = J_i. Then <s_(i+N), s_(i+N+1)> = <s_i, s_(i+1)>. The local field of spin i is h_i = J_(i-1) s_(i-1) + J_i s_(i+1), and E = <s_i, h_i> + (terms without s_i).

Step 1 (no zero field at a local maximum). Let s be a local maximum with h_i = 0. Then E does not depend on s_i. Move s_i to a near point s_i'; E does not change. The field of the next spin becomes J_i s_i' + J_(i+1) s_(i+2). It is parallel to s_(i+1) only if s_i' lies on one affine line, which meets the sphere in at most two points (N >= 3, so s_(i+2) is not a function of s_i). For every other s_i' the gradient in s_(i+1) is not zero, so there are points with a larger E as near to s as we like. So s is not a local maximum. Contradiction.

Step 2 (a local maximum is abelian). So all h_i != 0, and s_i = h_i/|h_i|: a linear function on a sphere has its only local maximum there. Then s_(i+1) lies in span(s_(i-1), s_i) for every integer i. So all s_i lie in P_0 = span(s_1, s_2). If dim P_0 = 2: s_(1+N) = s_1 K and s_(2+N) = s_2 K lie in P_0, so P_0 K = P_0; put P = P_0. If dim P_0 = 1: s_1 K = +- s_1, so K = +-1; let P be any plane through s_1. In both cases P is a plane with P K = P that contains every s_i. If K != +-1 the map p -> pK has no real eigenvalue, so p n = (pK - cos(theta) p)/sin(theta) lies in P for p in P, and P = span(s_1, s_1 n). If K = +-1 choose the unit imaginary n with P = span(s_1, s_1 n) and write K = exp(theta n), theta in {0, pi}. So s_i = s_1 exp(psi_i n), psi_1 = 0, with steps D_i = psi_(i+1) - psi_i, sum_i D_i = theta mod 2 pi, and E(s) = sum_i J_i cos(D_i). This is (iii) once (i) is proved.

Step 3 (the line that reads the group: the orthogonal plane holds a competitor). The orthogonal complement Q of P satisfies Q K = Q and Q n = Q. Take a unit t_1 in Q and any d in R^N with sum d_i = theta mod 2 pi. Put t_i = t_1 exp(phi_i n) with phi_1 = 0, phi_(i+1) - phi_i = d_i. Then t_i lies in Q, <t_i, t_(i+1)> = cos(d_i), and t_(N+1) = t_1 K. For real e put s_i(e) = cos(e) s_i + sin(e) t_i. It is a unit vector, s_(N+1)(e) = s_1(e) K, and since P and Q are orthogonal,

  E(s(e)) = cos^2(e) sum_i J_i cos(D_i) + sin^2(e) sum_i J_i cos(d_i).   (exact)

If s is a local maximum, then sum J_i cos(D_i) >= sum J_i cos(d_i) for every admissible d. D is admissible. So E(s) = M. The global maximum is a local maximum, so max E = M. This proves (i) and (iii).

Step 4 (connected). Let s, s' be maximisers, s_i = s_1 exp(psi_i n), s'_i = s'_1 exp(psi'_i n'). If K = +-1, first turn n' to n along a path on S^2; E does not change and the twist condition holds along the path because exp(theta' m) = K for every m when theta' = theta mod 2 pi and theta is 0 or pi. So let n' = n. The path of Step 3 with d = D' joins s to (t_1 exp(psi'_i n)) at the constant value M. Then move t_1 to s'_1 along a path in S^3; E does not change. QED

**Corollary PLAQ. PROVED.** In the coarse-plaquette block with f_A = f_B = 0 (no outer staple on the eight boundary links; any outer staples on the four spokes), for every coarse field V (every holonomy, centre frustration included), every b > 0 and every stiffness a > 0: every local maximum of F is global and the set of maximisers is connected. There is no second well.

*Proof.* Lemma RED and Theorem RING with N = 8; the spoke factor is a product of linear functions on spheres (one point, or a whole sphere when f_S = 0). QED

Where the proof reads the group. Step 3 needs a second plane Q that the twist maps to itself and turns by the same angle. S^3 has it: right multiplication by K is an isoclinic rotation of R^4. For the U(1) twin the spin space is the plane P itself and there is no Q.

Exact check of the identity of Step 3: `ring_exact.py` (below, section 6).

Status: step 3 and the no-staple part of step 4 done (21:05Z).

### 3.1 Extension by leaf removal

**Lemma LEAF. PROVED.** Let E(p, x) = J <p, q(x) R> + E'(x), with p in S^3, J > 0, q(x) one of the other spins, R an isometry of S^3. Then (p, x) is a local (global) maximum of E if and only if p = q(x) R and x is a local (global) maximum of E'; and the maximiser sets of E and E' are homeomorphic. *Proof.* max_p E = J + E'(x), attained only at p = q(x) R, which is continuous in x. If (p, x) is a local maximum then p = q(x) R, and E'(x') = E(q(x') R, x') - J <= E(p, x) - J = E'(x) for x' near x. The converse is clear. QED

In the variables of Lemma RED, <f_A, conj(Y) S> = |f_A| <S phi_A, Y> and <f_B, conj(S) X> = |f_B| <X phi_B, S> with unit quaternions phi_A, phi_B. So F is a sum of two-spin couplings J_e <p, q R_e> on a graph: the ring of eight; an edge S_i - Y_i of weight |f_(A_i)|; an edge S_i - X_i of weight |f_(B_i)|; and a field on S_i. The ring and the S - Y, S - X couplings do not change under a common left multiplication. So a field on S_i is an edge of weight |f_(S_i)| from S_i to one more spin g_0 (put F~(g_0, z) = F(conj(g_0) z); the local maxima of F~ are S^3 times those of F). The second well is a question about this graph with 13 sites. It is the same question as lattice Gribov copies of a gauge-fixing functional on this graph.

**Corollary PLAQ+. PROVED.** Suppose (a) for each i at most one of f_(A_i), f_(B_i) is not zero, and (b) at most one i has f_(S_i) != 0 together with (f_(A_i), f_(B_i)) != (0, 0). Then, for every V, b > 0, a > 0: every local maximum of F is global and the maximiser set is connected.
*Proof.* Spokes with no boundary field are leaves on g_0, or free; remove them. Then g_0 is a leaf, or free. Then each remaining S_i is a leaf on Y_i or on X_i. The ring remains. Lemma LEAF and Theorem RING. QED

So a second well for SU(2) needs a second independent cycle of the graph: outer staples on both fine links of one coarse edge (a triangle S_i, Y_i, X_i), or outer staples that tie two spokes to the outside and to the boundary.

## 4. Float search with outer staples (guide only; proves nothing)

Honest record of a false start. The first version of `search.py` and `exact_cert.py` had conj(A_(i+1)) in the fine plaquette (wrong orientation of one link). That function is not a gauge action. It showed second wells in about 13% of random backgrounds, and three "certificates" passed for it. The exact check of Lemma RED (`ring_exact.py`) failed against it and exposed the error. All outputs of the wrong model are in `/private/tmp/claude-501/cont-well/wrong_model/` and are not used. Everything below is for the corrected action of section 1.

Method: block coordinate ascent (each link goes to its local field, the exact one-link maximiser) from 12 to 16 random starts per background; two limit values that differ after 5000 to 6000 more sweeps, with gradient below 1e-6 and a negative largest Hessian eigenvalue, count as a candidate.

| Backgrounds (b = 1) | Trials | Candidates |
|---|---|---|
| no outer staples; V with holonomy -1, near -1, random; a in [0.2, 20] | 40 | 0 (agrees with Corollary PLAQ) |
| random f on all 12 links, |f| up to 0.3 of the caps; V as above; a in [0.2, 20] | 60 | 0 |
| the same, |f| up to the caps | 60 | 0 |
| V = 1, |f| up to 0.3 of the caps | 50 | 0 |
| holonomy -1, |f| up to 0.1 of the caps | 50 | 0 |
| holonomy -1, f on the boundary only, up to 0.5 of the caps | 50 | 0 |
| holonomy -1, a = 0 (no block term), |f| up to 0.5 of the caps | 50 | 0 |
| holonomy -1, a = 200, |f| up to 0.5 of the caps | 50 | 0 |
| holonomy -1, f on A only, or on A_1, A_2 only | 50 + 50 | 0 |
| one fine plaquette with four (or three) arbitrary link fields | 400 + 400 | 0 |

So a random background shows no second well in 470 trials of the full block. This is not a proof of anything. A designed background does show one (section 5).

## 5. Theorem WELL: a second well exists for SU(2) (exact certificate)

### 5.1 Design (ARGUED; it only guided the search)

At f = 0 and holonomy -1 the maximisers of the ring are s_i = s_1 exp(psi_i n) with n free on S^2 (Theorem RING (iii)); the spokes are free. So the coarse paths are W_i = A_i B_i = +- exp(D_a n), where D_a is the step on the a-bonds, and the set of maximisers has the factor S^2. Boundary staples f_(A_i) = r alpha_i, f_(B_i) = r beta_i add, after the maximum over the spoke and the split of W_i, the term r |alpha_i + W_i conj(beta_i)| = 2r |cos(g_i/2)|, where g_i is the angle on S^3 between W_i and the target T_i = alpha_i beta_i. To first order in r the wells are the local maxima on S^2 of n -> sum_i 2r |cos(g_i(n)/2)|. This is a sum of four concave functions of four linear functions of n. It can have more than one local maximum on S^2 (four targets in one plane: the two poles). Weak spoke staples then pin the global left rotation. This is the mechanism: the centre frustration gives a sphere of ground states, and the outer staples of the four coarse edges select more than one point of it.

Background of the design: V = (1, 1, 1, -1), a = b = 1, alpha_i = 1, beta_i = T_i, T_i = -exp(-D m_i) for i <= 3 and T_4 = exp(-D m_4), D = pi/8, m_i = +-x, +-y; r = 0.3; f_(S_i) = 0.1. Floats: two limit values 8.45523 and 8.44075; at the lower one the largest Hessian eigenvalue is -0.0063 and the gradient is 3e-11.

### 5.2 The certificate

`mkcert.py` (floats, a helper) rounds the lower float maximum to rational unit quaternions U*_l = w_l^2/|w_l|^2 (w_l with denominators 64), rounds the local field sizes to rationals c_l > 0, and then defines the outer staples by f_l := c_l U*_l - I_l(U*), where I_l is the interaction field of link l (plaquette and block terms). So U* is an exact critical point with local field c_l U*_l. It also gives a rational point U** near the higher maximum.

`exact_cert.py` (fractions only, python3 -I) then checks, in exact rational arithmetic:
1. all quaternions are unit; V = (1, 1, 1, -1), so H_V = -1 exactly; a = b = 1;
2. |f_l|^2 <= 25 on the boundary and <= 16 on the spokes (in fact max |f_(A,B)|^2 = 0.1026, max |f_S|^2 = 0.0128);
3. f_l + I_l(U*) = c_l U*_l with c_l > 0 for all 12 links (gradient zero);
4. the Hessian of F at U* in the coordinates U_l = U*_l exp(x_l), a rational 36 x 36 matrix (diagonal blocks -c_l, off-diagonal blocks by multilinearity), is negative definite: all 36 pivots of the LDL^T elimination of -H are positive (smallest 0.0643);
5. F(U**) - F(U*) > 0 (it is 0.02129; F(U*) = 8.44762).
Output: `PASS des_b.json`.

Data (so that the check can be repeated without the scratch folder). c_l for A_1..A_4, B_1..B_4, S_1..S_4: 2021/1000, 1947/1000, 379/200, 1843/1000, 1873/1000, 19/10, 242/125, 1973/1000, 1981/1000, 497/250, 249/125, 1983/1000. The vectors w_l of U*, same order:
(7/8,-25/64,-7/64,9/32); (27/32,-1/32,-27/64,5/16); (13/16,27/64,-17/64,5/16); (47/64,17/32,1/4,21/64); (25/32,27/64,19/64,-11/32); (23/32,-11/64,9/16,-3/8); (21/32,-5/8,9/64,-13/32); (13/16,21/64,11/32,21/64); (61/64,-1/64,-5/64,5/16); (63/64,3/32,-1/32,7/64); (63/64,1/64,3/32,-7/64); (15/16,-1/8,1/32,-5/16).
The vectors w_l of U**:
(57/64,-9/32,-5/16,-3/16); (7/8,3/32,-7/16,-5/32); (27/32,25/64,7/64,-11/32); (47/64,11/64,11/32,-9/16); (51/64,13/32,15/64,3/8); (47/64,-3/32,9/16,23/64); (43/64,-5/8,-1/8,25/64); (53/64,13/64,11/32,-3/8); (15/16,-5/16,-1/16,-7/64); (61/64,19/64,-1/16,-3/32); (29/32,-7/64,3/8,3/32); (31/32,-7/64,-5/64,7/32).

**Theorem WELL. PROVED by exact computation (author only; the script is not Lean-checked and not read by anyone else).** For the coarse-plaquette block of section 1 with b = 1, a = 1, V = (1, 1, 1, -1) and the rational outer staples f of the certificate (|f_l| <= 0.33 on the boundary, |f_l| <= 0.12 on the spokes), the block action F has a strict local maximum U* that is not a global maximum. So the SU(2) block law has a second well at centre frustration.

**Corollary W1 (the background occurs). PROVED.** In dimension d >= 3 every f with |f_l| <= (2d - 3) b on the boundary links and |f_l| <= (2d - 4) b on the spokes is the outer staple field of some state of the outer links. *Proof.* A link lies in 2(d - 1) plaquettes; 1 (boundary) or 2 (spoke) lie in the block. Each outer staple has a far link, parallel to l and shifted by one step, and the far links of different outer staples of the block are different links outside the block. Put the side links equal to 1; then each staple equals its far link, a free unit quaternion. A sum of k >= 2 free unit vectors of R^4 fills the ball of radius k. QED (d = 4: caps 5b and 4b.)

**Corollary W2 (an open set; holonomy near -1). PROVED.** A critical point with negative definite Hessian persists under small C^2 changes of the function (implicit function theorem), and F(U**) > F(U*) is an open condition. So the second well exists for all (V, a, b, f) in an open neighbourhood of the certified data; this includes coarse holonomies near -1 that are not -1.

**Corollary W3 (depth grows with beta; no beta-uniform block constant). PROVED (constants not computed).** F is homogeneous of degree one in (b, a, f), and the caps scale with b. So for every lambda > 0 the background (lambda b, lambda a, lambda f) is admissible at coupling beta = lambda, and the block law is proportional to exp(lambda F). Let r > 0 be such that F < F(U*) on the closed ball of radius r around U* minus the centre, and U** is outside it. Put delta = F(U*) - max of F on the shell r/2 <= dist <= r; delta > 0 by compactness. Then the Poincare constant p(lambda) of the block law satisfies p(lambda) <= C exp(-lambda delta/2) for all lambda > 0, with C independent of lambda.
*Proof.* Take phi = 1 on the ball of radius r/2, 0 outside the ball of radius r, linear in the distance between. Then integral |grad phi|^2 <= (4/r^2) vol exp(lambda (F(U*) - delta))/Z. Choose rho < r/2 with F >= F(U*) - delta/2 on the rho-ball around U*, and sigma with F >= F(U*) on the sigma-ball around U**, outside the r-ball. Then mass(phi = 1) >= vol(B_rho) exp(lambda (F(U*) - delta/2))/Z, and mass(phi = 0)/mass(r-ball) >= vol(B_sigma)/vol =: k, so mass(phi = 0) >= k/(1 + k). Var(phi) >= mass(phi = 1) mass(phi = 0). Divide. QED

Size of delta (floats, guide only). A string-method path between the two wells of the design gives a barrier of about 0.0017 b above U* (depth difference 0.0145 b). For the design with r = 0.5 and spoke staples 0.02: depth difference 0.167 b, barrier about 0.0008 b; its rounding to denominators 64 lost the well, and `exact_cert.py` rejected it (pivot 31 not positive), as it should. So the designed wells are shallow: barrier of order 10^-3 b.

### 5.3 A deeper well by hill-climb (floats guide; the end point is certified exactly)

`adv.py` changes (f, a) by small random steps and keeps a step when the largest Hessian eigenvalue at the second well becomes more negative (3500 steps from the design; V fixed). The margin went from 0.006 to 0.045 and then moved little. End point: a = 0.61 b, |f| between 0.25 b and 0.35 b on the boundary and 0.15 b to 0.21 b on the spokes; two wells of nearly equal height; string-method barrier about 0.046 b (floats). The rounded end point passes `exact_cert.py` (`adv3.json`: a = 61/100, H_V = -1, smallest pivot 0.157, F(U**) - F(U*) = 0.0084): a second exact instance of Theorem WELL. The hill-climb is local and short. It gives no upper bound for the barrier.

Status: step 4 done (21:20Z): a second well exists; exact certificate passes.

## 6. Comparison: the U(1) twin, and SU(2) in other dimensions

**U(1) twin. PROVED.** The reduction of Lemma RED holds with unit complex numbers. With no outer staples the block is a ring of eight planar spins with total twist theta (the coarse flux). Let theta = pi, J_min = min(a, b), and let R be the set of states where no bond angle equals pi. On R the principal bond angles are continuous and their real sum sigma is an odd multiple of pi, so sigma is locally constant and not zero; the reflection of the circle maps sigma to -sigma. So R splits into two open sets R_+ and R_-, exchanged by the reflection. Off R, E <= sum J - 2 J_min. In R_+, the state with the twist pi/4 on four bonds of weight J_min has E = sum J - 4 J_min (1 - 1/sqrt 2) > sum J - 2 J_min. So the maximisers lie in R, in both halves, and every path between the two halves passes a point with E <= max E - (2 sqrt 2 - 2) J_min. The U(1) block has two wells with a barrier of at least 0.828 min(a, b), with no outer staples at all (2 sqrt 2 - 2 > 0.828: exact check in `ring_exact.py`). For flux theta != pi the winding states give more local maxima (for a = b and theta = 0 the state with all bond angles pi/4 is a local maximum: its Hessian is -cos(pi/4) times the ring Laplacian; PROVED by this line).

| | no outer staples | outer staples on the spokes, or as in Corollary PLAQ+ | general outer staples |
|---|---|---|---|
| SU(2), any d >= 3 | one well, every V, a, b (Theorem RING, PROVED) | one well (PROVED) | a second well exists near holonomy -1 (Theorem WELL, PROVED by exact computation); barrier found up to about 0.05 b (floats); none found in 470 random backgrounds (floats) |
| U(1) | two wells at flux pi, barrier >= 0.828 min(a, b) (PROVED) | two wells | two wells |

So the group is read at zero boundary staples, by the same line as Theorem 2L: for SU(2) the two U(1) wells are joined at constant height through the second invariant plane. With tuned boundary staples the reading is only quantitative: a barrier of about 0.05 b (the largest found) against 0.83 min(a, b).

**5D SU(2) (and 3D).** The block and F are the same in every dimension d >= 3. The dimension enters only through the caps on the outer staples, (2d - 3) b and (2d - 4) b (Corollary W1). The certified staples are below the caps of d = 3 (3b and 2b). So Theorems RING and WELL and Corollaries PLAQ, PLAQ+, W1 to W3 hold word for word in 3D, 4D and 5D. Like Theorem 2L, this test reads the group sphere and not the dimension of space-time. It cannot be the line that separates 4D from 5D SU(2); in the pre-filter of the crux card it is an input to (G-k), not a carry.

## 7. What the result kills, and what remains

Row 1751 gave two verdicts for this test. Neither holds as written.

1. **Killed: "SU(2) blocks have no second well in any background".** The guess of row 1751, section 5 ("the SU(2) minimisers are joined through the colour directions if the mechanism of Theorem 2L, Step 3, persists") is right when the boundary links carry no outer staple (Theorem RING) and wrong in general (Theorem WELL). The one-well property of Theorem 2L does not extend from the two-link block to the coarse-plaquette block.
2. **Killed: (G-k) with a block constant that is uniform in beta, as a sup over all backgrounds, for this block.** By Corollary W3 the constant p_B of the coarse-plaquette block, with the sup over V and over the outer state, is at most C exp(-delta beta/2) along the family a = beta. The couplings q of (G-k) grow like beta. So for the parametric weak band (W-par), with y up to 2^2800, the sup form is false at this block. This agrees with what row 1751 expected there: (W-par) must treat these backgrounds as a large-field polymer gas (Balaban's method), with the activity exp(-c beta) of a coarse plaquette near centre frustration together with nearly cancelling outer staples (ARGUED: five staples that sum to a vector of length 0.3 b, and a coarse holonomy near -1, cost Wilson action of order beta).
3. **Not killed: group O at order-one beta.** The verdict "a second well with a barrier that grows with the stiffness kills the design" is met in the letter (the barrier is delta times beta), but the largest constant found is delta of about 0.05 (floats; 5.3). At beta <= 20 the factor exp(-delta beta) is above 1/e. So these wells do not by themselves make (G-k) false in group O. Whether (G-k) holds there is now a question about a number, not about the existence of wells.
4. **A caveat on stiffness (ARGUED).** In the design the wells come from the sphere S^2 of ground states at centre frustration, of radius sin(D_a) in the coarse path W, where D_a is the twist on the block bonds, a sin(D_a) = b sin(pi/4 - D_a). For a much larger than b, D_a is about b/(a sqrt 2) and the first-order selection term is of order r b/a. So at fixed b a stiffer kernel makes these wells shallower, not deeper. The float search at a = 200 found none. Row 1751 feared a barrier that grows with a at fixed b; that was not found.

What remains for a background-uniform fluctuation gap (rung LV5 at N = 2, this block), by name:
- (R1) **The number p_plaq(beta, a) = inf over V and f of the Poincare constant of exp(F).** It is positive for each beta (bounded perturbation of the product of uniform laws; from memory, UNVERIFIED, no reference read) and tends to zero as beta grows (Corollary W3). (G-k) at step k needs it above the sum of the couplings q at the couplings of that step. Open. This replaces "no second well" as the target; rung CT4b (the number p_2) is its two-link case.
- (R2) **The largest barrier per unit beta, delta_max = sup over backgrounds.** Found: about 0.05 (floats, a local hill-climb from one design; not a global search). A proved upper bound on delta_max of this size would show that the wells are harmless up to beta of order 1/delta_max.
- (R3) **A regular-background theorem.** Floats: the certified well is lost when the coarse holonomy angle leaves a window of 0.01 to 0.15 around pi (three directions tried), and no well was found at V = 1. Statement to prove: if the coarse holonomy angle is at most pi - theta_0 (or the boundary staples are not nearly cancelling), the block has one well, with a constant. Open; no proof here.
- (R4) **Wells without centre frustration.** For V = 1 the graph of section 3.1 still has four triangles and the root cycles, with holonomies set by the outer staples. No well found in 50 random trials; not excluded.
- (R5) **Larger blocks.** A second well of this block with its outside held fixed does not give a second well of a larger block that contains it. Not studied.
- (R6) The form of Theorem B: with (W-par) in the weak band a sup-form gap is false at this block, so the chain needs an L^2 form or a polymer form with the large-field set named (it must contain the open set of Corollary W2).

## 8. Scripts and exact output

Folder `/private/tmp/claude-501/cont-well/` (scratch; it can be cleared; the data of the main certificate is in 5.2).
- `ring_exact.py` (python3 -I, fractions): Lemma RED identity on 200 random rational cases; the Step 3 identity of Theorem RING on 200 random rational cases (N from 3 to 9); the enclosure of 2 sqrt 2 - 2. Output: three PASS lines.
- `exact_cert.py` (python3 -I, fractions): the five checks of 5.2. Output: `PASS des_b.json`, `PASS adv3.json`. It rejects `des_e.json` (a float well that did not survive rounding).
- Floats, guide only (numpy, not -I): `search.py`, `search2.py`, `plaq1.py` (section 4); `construct.py` (the design); `mkcert.py` (rounding); `barrier.py` (string method); `adv.py` (hill-climb); `cont_theta.py` (holonomy window).
- First 16 hex digits of sha256: des_b.json c608bb313f545931; adv3.json c81c9e945b4c5fdf; exact_cert.py 38bd55b858c60b6c; ring_exact.py 5011d4f8ab22697d.

Not done: no Lean check; no second reader; no interval enclosure of the barrier; no global search for deeper wells; larger blocks; L_c > 2.

## 9. Ladder update

Proposed changes to `library/ladders/CONT.md` and `LANGEVIN.md` (the lead copies them):

| Rung | Statement | Status after this row | Label | Next |
|---|---|---|---|---|
| CT4c | Kill test: second-well search in the frustrated coarse-plaquette block, L_c = 2 | done (unchecked). No outer staple on the boundary links: one well for SU(2) at every V, a, b (Theorem RING, Corollaries PLAQ, PLAQ+); U(1) twin: two wells, barrier >= 0.828 min(a, b). Tuned outer staples at holonomy -1: a second well exists for SU(2) (Theorem WELL, exact rational certificate); barrier up to about 0.05 beta found (floats) | RING PROVED by hand; WELL PROVED by exact computation; barrier sizes GUESSED from floats | other-provider check of Theorem RING and an independent rerun of the certificate (own code) |
| CT4f (new) | The number p_plaq(beta, a) = inf over backgrounds of the Poincare constant of the coarse-plaquette block law; (G-k) needs it above the couplings | open; tends to zero as beta grows (Corollary W3, PROVED) | | sizing row: value at beta of order one |
| CT4g (new) | Regular-background theorem: one well, with a constant, when the coarse holonomy is away from -1 or the boundary staples do not nearly cancel | open; floats: the certified well lives within 0.01 to 0.15 of holonomy angle pi | GUESSED | proof row |
| CT4h (new) | delta_max: the largest barrier per unit beta over all backgrounds of this block | open; found 0.05 (floats, local search) | | global search with enclosure |

Changes to earlier rows. CT4 (row 1751): the sentence "no second well for the SU(2) two-link block" stays; add "the coarse-plaquette block has a second well at tuned backgrounds (row 1753)". The verdict list of row 1751, section 5, should read: sup-form (G-k) is false in the weak band at this block (large-field treatment needed there, as expected); in group O the question is the number CT4f, not the existence of wells. CT4b (p_2) stays open and is the two-link case of CT4f.

LANGEVIN LV5 (N = 2, this block): a fluctuation gap uniform in the background and in beta is false (Corollary W3). At fixed beta it is the number CT4f. LV5 as queued (row 1746) should take the L^2 or polymer form, with the large-field set containing coarse plaquettes near centre frustration with nearly cancelling outer staples.

Nothing here is checked by another provider. Nothing here is Lean-checked.

RESULT: Kill test run; second well FOUND for SU(2), unchecked. PROVED by hand (Theorem RING): with no outer staples on the eight boundary links the frustrated coarse-plaquette block reduces to a twisted ring of eight O(4) spins and has one well for every coarse field, stiffness and beta; the U(1) twin has two wells, barrier at least 0.828 min(a, beta). PROVED by exact rational certificate (Theorem WELL): at coarse holonomy -1 with tuned small outer staples the SU(2) block action has a strict local maximum that is not global; it persists on an open set, and its depth scales with beta, so no beta-uniform sup-form block gap exists (weak band needs large-field treatment). Barriers found are small, at most about 0.05 beta (floats), and 470 random backgrounds showed none: order-one steps are not killed; the open item is the number p_plaq. Same in 5D.
