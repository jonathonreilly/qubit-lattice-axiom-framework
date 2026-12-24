> Row 2616. Author: Claude Opus 5.6 at max effort, stopped by the safeguard at 2026-12-24T12:57:08Z (false alarm), after its fourth full version. Refereed only by its own subagents; NOT CHECKED by another model. No proof of the mass gap. The files it names under work/ are not copied here.

# What positivity of the weight buys: theta = pi as a test, and a better target than the box condition

Author: Claude (Opus 5.6), working alone, 23 and 24 December 2026. Fourth version (the third is work/notes/attack-v3.md).
Labels. PROVED: complete argument in this file or in the note that is named. REFEREED: checked by a fresh subagent that had not seen my reasoning (section 11 says who checked what). CITED, RECALLED (from memory), ARGUED (a step is missing), GUIDE (numbers for orientation), GUESS, FAILED.
"Record" is ./record, "run-e" is ./drafts/run-e.md, notes of my subagents are in ./work/notes. Phi(D) = 16 log Z(D^4) - log Z((2D)^4); "the box condition" is Phi(D) <= 1/100.

**No proof of a mass gap is claimed, and nothing below bounds the gap from below at coupling of order one.**

## 0. Summary

**The premise of the brief is right for the box condition and wrong for the mass gap.** At theta = pi the box condition fails in every box (Theorem A); the expected reason is that there are two vacua, each with a gap. The mass gap does not mind two vacua. So the box condition asks for more than is needed, and positivity, or something else that theta = pi does not have, is the price for the surplus.

1. **The test works (Theorem A).** On the lattice there is a topological charge that is local and odd under reflections. With it, SU(2) at theta = pi is reflection positive, has all symmetries and twists, the same upper bounds and the same expansion in 1/beta in every fixed box as theta = 0, and
   **Phi_pi(D) >= log(65536/613) = 4.67 for every even D and every beta >= 0.** The same constant holds for SU(N), N even. So a proof of Phi(D) <= 1/100 must use that the weight is positive, or another item of a short list (2.5).
   A proof that first integrates the fine field and then works with the effective weight of a block field must use such an item in the last step, at the scale of the box: the two angles have the same effective weight up to a sign, so bounds of it by absolute values cannot decide (Theorem A_b, 2.4).
   For N odd, in particular for SU(3), I have no such theorem at theta = pi, and a model in 2.3 shows that it does not follow from the properties used here. There the statement is: an argument that works for every theta is wrong.
2. **A second test (Corollary T6).** The record looks for estimates that carry a small Phi from one beta to the next with constants that do not depend on D. With theta in place of beta most of these estimates are false. So they cannot follow from "local insertion of dimension four, reflection positivity, symmetry, absolute values".
3. **What positivity decides is one sign (Theorems T and F, Proposition V).** If the box condition holds in one box, at any theta, for log Z or for one of its two relatives log Theta^+, log Theta^- (3.1), then all 64 twisted partition functions follow one of three patterns: C (confined), O (C shifted by theta -> theta + 2 pi), Dc (deconfined; not possible for log Z). At theta = 0 positivity excludes O and nothing else.
   If finitely many light levels are allowed instead of one, the light levels are copies of the same three patterns, and positivity says at theta = 0 that no vacuum is of type O.
4. **One box gives an area law, not only a gap (Theorem G, Propositions W and K).** The box condition implies, at every theta and with constants that do not depend on the cutoff: the energy of an electric flux in a box of side L is at least 0.97 L/D^2 for every even L >= D (the record had a bound of order 1/D), and in infinite volume |<W(R,T)>| <= exp(-0.97 R T/D^2) for all rectangular Wilson loops. Turned round: Phi(D) >= min(1/100, 0.026 e^{-sigma D^2}), sigma the string tension.
   The same holds, with constants that depend only on m, if in one box at most m <= 7 levels carry the partition function. No positivity is used.
5. **Inequalities from positivity at theta = 0.** (a) For every even D and every beta: Phi_0(D) >= 4.67 - log(1/E_{2D}[(-1)^Q]). So the box condition at D needs a topological charge whose parity is a fair coin to within one percent in the box 2D (4.2). (b) The lowest level of every magnetic flux sector carries no electric flux (4.1). (c) The pseudoscalar channel (4.3).
6. **There is no converse (section 6).** Positive weight, reflection positivity, SU(2) links, exact centre symmetry, visible theta and weak coupling at short distance hold together in models with a massless photon. So the difference between SU(2) and U(1) that the brief points to (theta is visible) is not the missing point by itself.
7. **The better question (section 7).** Ask for a fixed number m of light levels, 2 <= m <= 7, in place of one. This condition is on file (Theorem FL of run-e). At one fixed physical size it gives a gap above the light levels and a string tension, both uniform in the cutoff and at every theta, and both tests allow it. On this route positivity is not needed, as long as all levels are counted.
8. **What is not achieved.** No estimate at coupling of order one. I know no way to reach the condition of section 7 there, and I do not claim that it is easier.

*Where to look:* the main results are in 2.1, 2.4, 3.1, 3.4, 4.2, 7.2 and 7.5. Section 7.7 is about the weaker target that became known on 24 December. Section 8 applies the two tests to the targets of the record. Section 13 lists what is weak or unchecked.

## 1. Setting

### 1.1 Lattice, twists, frames
Torus with even sides L_1,...,L_4, links U_l in SU(2) with Haar probability. A twist is a closed 2-cochain z with values +-1. Its class e in F_2^6 has one bit e_ij per coordinate plane. Action
S_z(U) = sum_p (1 - (1/2) z_p Re tr U_p), weight e^{-beta S_z}. Put Pf(e) = e12 e34 + e13 e24 + e14 e23 mod 2.
*Frame i* means: axis i is time. Then e = (k,M), k = the bits of the three planes through axis i (electric), M = the other three (magnetic). Pf(e) = k.M counts mod 2 the pairs of opposite planes contained in e.

### 1.2 Lemma 1: a covariant filling of cubes (PROVED; proof by referee 1, work/notes/referee-1.md section 1; checked again by me and by referee 2)
A *filling* of link variables V on a cell is a bundle with connection and with frames at the vertices, whose parallel transports along the links are V, up to isomorphism.

**Lemma 1.** There is a rule V -> E(V) that gives, for almost every V in SU(2)^12, a filling of V on the cube C, with:
(E1) it depends only on the 12 links; (E2) on each face it is the canonical filling (below); (E3) it is covariant under gauge transformations, centre included; (E4) E(phi^*V) = phi^*E(V) for all 48
isometries phi of the cube; (E5) the numbers cs_h of 1.3 are Borel functions; (E6) if |1 - V_f| <= eps <= eps_0 on the six faces, the curvature of E(V) is at most C eps.

*Proof.* Face: for V_f != +-1 write V_f = exp(i a n.sigma), 0 < a < pi. The axis n is parallel along the boundary, so the boundary data are abelian; fill with constant curvature and flux a. This is unique up to a
unique isomorphism, and reversing the orientation turns (a,n) into (a,-n), the same connection.
Cube: let Y be the set of V for which V and its 48 images satisfy: V_f != +-1; the six numbers tr V_f are different; two fixed holonomies H_1, H_2 of a tree gauge do not commute; no link of the tree gauge is -1. Y has full
measure and is invariant under gauge transformations and isometries. An isometry that fixes all six faces is the identity, so the 48 isometries act freely on the 720 possible orders of the six traces. Choose one
order from each of the 15 orbits, and let Y_+ be the V whose order is chosen. For V in Y there is exactly one phi_V with phi_V^*V in Y_+. On Y_+ take any gauge covariant Borel filling E_+ with (E2) and (E6), for instance: go to the
tree gauge, fix the remaining constant rotation by log H_1 = a positive multiple of sigma_3 and log H_2 in the half plane of sigma_3, +sigma_1 (only the centre is left, it does not act on connections), put log(link) dt on the edges, carry the face
fillings to these boundary values by gauge transformations of the faces (chosen by a Borel rule that contracts loops near 1 through their logarithm; they exist because SU(2) is simply connected), and extend the resulting one-form a on the surface by chi(r) pi^*a with a cutoff chi.
Define E(V) = (phi_V^{-1})^* E_+(phi_V^*V). Since phi_{psi^*V} = psi^{-1} phi_V, (E4) holds. (E6): for small plaquettes all tree-gauge links are 1 + O(eps). QED

*Remarks.* A rule with (E4) for *every* V with V_f != -1 does not exist (referee 1 has an explicit field with a half-turn symmetry that contradicts it). The rule is discontinuous, on a set of measure zero: cs_h jumps where phi_V changes, and winds once around a set of codimension two (work/notes/charge-check.md).
A simpler choice of E_+, used in the numerical check: contract the boundary loops of the faces to 1 along geodesics. This needs only that they miss -1, and it commutes with constant rotations, so H_1 and H_2 are not needed.

### 1.3 The charge
On a hypercube h write z = d zeta and use V = zeta U; on each boundary cube use any isometry to C (by (E4) the choice does not matter). The eight fillings fit along the faces and give an SU(2) connection on the 3-sphere boundary of h. Let cs_h in R/Z be its Chern-Simons invariant, (1/8 pi^2) int tr(A dA + (2/3) A^3) with the orientation of the boundary of h.
zeta is unique up to a centre gauge transformation, so cs_h is well defined. For almost every U:
- (Q1) cs_h depends on the 32 links of h and on z, and is gauge invariant.
- (Q2) sum_h cs_h = Pf(e)/2 mod 1. *Proof.* cs_h is the integral of tr F^2/8 pi^2 over h for any extension. The pieces glue (mod +-1) to an SO(3) bundle on T^4 with w_2 = e, and the sum is -p_1/4 mod 1. Two SO(3) bundles with the same
  w_2 differ by a change in one 4-ball, which shifts -p_1/4 by an integer; for the reference bundle R + L with c_1(L) = sum n_ij dx_i dx_j one has p_1 = 2 Pf(n).
- (Q3) cs_h changes sign under every orientation-reversing isometry R of the lattice, acting on U and z: cs_h(R^*U,R^*z) = -cs_{Rh}(U,z). This is (E4).
(A program written by a subagent from this description confirms (Q2) for all 64 classes and (Q3) for all 384 point isometries on 2^4 to about 1e-6, and other shapes; without the choice of phi_V (Q3) fails by up to 0.5: work/notes/charge-check.md. This is a check, not a proof.)

Weight: for x in R/Z let w_theta(x) = e^{i theta q} with q in (-1/2,1/2) representing x, and w_theta(1/2) = cos(theta/2). Then
  (W1) w_theta(-x) = conj w_theta(x) = w_{-theta}(x),   (W2) w_{theta+2pi}(x) = e^{2 pi i x} w_theta(x),   (W3) |w_theta| <= 1, w_0 = 1.
**Z_theta^e = integral of e^{-beta S_z} prod_h w_theta(cs_h) over the links.** Nothing below uses more about the charge than (Q1)-(Q3), (W1)-(W3) and, where stated, (E6).
(q = +-1/2 with probability 1/2 each where cs_h = 1/2; then Q = sum_h q_h is an integer on untwisted tori, and "Q is odd" has this meaning.)

From these: Z_theta^e depends only on the class e; it is real and even in theta (reflect in a site plane: the class stays, cs changes sign); it is symmetric under permutations of the axes; and
  Z_{theta+2pi}^e = (-1)^{Pf(e)} Z_theta^e.                                                                                       (1.1)

### 1.4 Reflection positivity at every real theta
In frame i let T_M be the operator on L^2(links of a slice with magnetic twist M) with kernel K(U,U') = integral over the temporal links of one time step of the weight of that step (spatial plaquettes of the two faces with
half weight). The reflection in the mid-plane of the step exchanges U and U' and reverses orientation, so K(U',U) = conj K(U,U') by (W1), (Q3). K is bounded. So T_M is self-adjoint and Hilbert-Schmidt, and T_M^L >= 0 is trace class for
even L. Let C_b flip the links of direction b that cross a plane orthogonal to b; C_k = product of the C_b with k_b = 1. The C_k commute with T_M, and
  Z_theta^{(k,M)} = Tr(C_k T_M^{L_i}).                                                                                              (1.2)
Since T_M^{L_i} >= 0 and |C_k| <= 1:
  **(R)  |Z^{(k,M)}| <= Z^{(0,M)},  and Z^{(0,M)} >= 0:** Z^e >= 0 if e contains no plane through some axis, and |Z^e| does not decrease when the planes through one axis are removed from e. So |Z^e| <= Z^0.
For theta != 0 it is not known that T_M >= 0 for one step (it fails in two 2D analogues at theta = pi, referee 1). **All sides are even from here on.**

A family (Z^e) that is symmetric under permutations of the axes and of the form (1.2) in every frame, with T_M^{L} >= 0 and commuting involutions C_k, C_k C_k' = C_{k+k'}, is called a *trace system*. (R) holds for every trace system.

### 1.5 Lemma 2: Z_theta > 0 (PROVED; referee 1)
**Lemma 2.** Without twist Z_theta(B) >= z^{|B|} > 0 for every box B with even sides, beta >= 0, |theta| <= pi, z = integral over the 32 links of one hypercube of prod_p e^{-(beta/4)(1 - Re tr U_p/2)} Re w_theta(cs_h). Hence by (1.1) Z_theta > 0 for all real theta.
*Proof.* Let R_j be (first j directions periodic with sides L_1..L_j) x [0,1]^{4-j} and Z_j the integral of the same weight over its links, a plaquette orthogonal to n of the interval directions having coupling beta/2^n. Cut direction j+1 of
R_{j+1} into unit slabs; each is a copy of R_j, and its operator S from face to face is self-adjoint as in 1.4 with <1,S1> = Z_j. So Z_{j+1} = Tr S^{L_{j+1}} >= ||S||^{L_{j+1}} >= |Z_j|^{L_{j+1}}, as L_{j+1} is even. And Z_0 = z > 0, because Re w_theta >= 0 and
it is > 0 where |q| < 1/2, which has positive measure by (E6). QED
Consequence: -log Z_theta(B)/|B| does not decrease when a side grows, and is at most -log z. So f(theta) = its supremum = its limit exists.

### 1.6 Lemma 3: the same expansion in 1/beta (PROVED; referee 1)
**Lemma 3.** There is s_0 > 0, independent of beta and of the box, with S_z(U) >= s_0 |sum_h q_h| for almost every U. Hence |Z_theta^e - Z_0^e| <= 2 e^{-s_0 beta} for every e with Pf(e) = 0, uniformly in theta, and the same for integrals of bounded functions.
*Proof.* For small plaquettes the connection on the boundary of h is O(eps) in a suitable gauge, so |cs_h| <= C max_{p in h} |1 - z_p U_p|^2 by (E6). As |q_h| <= 1/2 always, |q_h| <= C' sum_{p in h} (1 - z_p Re tr U_p/2) for all fields. Each plaquette lies in 4 hypercubes.
If Pf(e) = 0 the sum is an integer, so where it is not 0 the weight is at most e^{-s_0 beta}. QED
At a fixed box Z_0^e is bounded below by a power of 1/beta when Pf(e) = 0. So **all twisted partition functions with Pf(e) = 0 and all expectation values have the same asymptotic expansion in 1/beta at theta = pi and at theta = 0.** This is a statement at fixed box.

### 1.7 Lemma 4: the doubling step; Lemma 5: all larger boxes
Let F(L_1,..,L_4) be symmetric in the sides and such that for each axis i, F = log sum_j lambda_j^{L_i/2} with numbers lambda_j >= 0 that depend only on the other sides. (This holds for log Z^0 of a trace system.) F is convex in each side. B^i is B with side i doubled, d_i(B) = 2F(B) - F(B^i) >= 0,
Phi_F(D) = 16 F(D^4) - F((2D)^4). With B_j = the box with the first j sides 2D and the others D,
  Phi_F(D) = 8 d_1(B_0) + 4 d_2(B_1) + 2 d_3(B_2) + d_4(B_3).                                                                      (1.3)
By symmetry every d_a(B), B with sides in {D,2D} and side a equal to D, is one of these four; and d_a does not increase with side a, because F is convex. So **d_a(B) <= Phi_F(D)** for all boxes with sides in {D,2D}.

**Lemma 4 (PROVED; the record's S12, here on even sides).** Phi_F(D) <= 1/100 implies Phi_F(2D) <= 70 Phi_F(D)^2.
*Proof.* (i) Let x_j <= 1 be the ratios of the other eigenvalue terms to the largest and sigma = sum x_j. If d = d_i(B) < log 2: from sum x_j^2 <= sigma, e^d >= 1 + sigma, so sigma < 1. From sum x_j^2 <= sigma^2, u := e^d - 1 >= 2 sigma/(1+sigma^2), so
sigma <= s(d) := u/(1 + sqrt(1-u^2)). After doubling side i the loss is at most 2 log(1 + sum x_j^2) <= h(d) := 2 s(d)^2.
(ii) d_i(B^j) = 2 d_i(B) + d_j(B^i) - 2 d_j(B) <= 2 d_i(B) + d_j(B^i) for i != j (write out both sides).
(iii) Let phi = Phi_F(D), a_0 = phi, a_{m+1} = 2a_m + h(a_m). In units of D: a box with side i = 1 and all others 2 has d_i <= a_0, by (1.3). By (i), d_i <= h(a_0) on (2,2,2,2). By (ii) and (i) in turn, a box with side i = 1, m sides 4 and 3-m sides 2 has d_i <= a_m, and with side i = 2 instead d_i <= h(a_m).
So Phi_F(2D) <= 8h(a_0) + 4h(a_1) + 2h(a_2) + h(a_3). This is a power series in phi with nonnegative coefficients that starts with 60 phi^2, and at phi = 1/100 it is 65.32 phi^2. QED

*Top weight.* If d_a(B) <= delta, the largest weight w_1 of the state T^{L}/Tr T^{L} (time a) satisfies w_1 >= sum w_j^2 >= e^{-delta} >= 1 - delta at L = L_a, and at L = 2L_a again w_1^2/sum w_j^2 >= w_1 >= 1 - delta.   (1.4)

**Lemma 5 (all larger boxes; PROVED, refereed by referee 7).** Let l be even. For every even box B with all sides >= l and every axis x
  d_x(B) <= 27 (prod over the axes y != x of L_y/l) Phi_F(l).                                                                    (1.5)
Hence, if Phi_F(D) <= 1/100, then Phi_F(N) <= 1/100 for every even N >= 32 D, and Phi_F(N) -> 0 as N -> infinity.
*Proof.* d_x does not increase with L_x, so let L_x = l. Call a side exceptional if it is not in {l,2l}. Claim: with n exceptional sides s_1, ..., s_n and L_x = l one has d_x <= Delta_n = 3^n prod(s_i/l) Phi_F(l). For n = 0 this was shown above. Let it hold for n - 1, let y be an exceptional side of length s.
For t in {l,2l} write F(L_y=s, L_x=t) = (s/2) log lambda(t) + eta(s,t), lambda(t) the largest lambda_j for the axis y. Then eta(s,t) = log(1 + sigma) >= 0 does not increase with s, and eta(l,t) <= d_y(L_y=l, L_x=t) <= Delta, the bound of the claim for the other n - 1 exceptional sides (e^d >= 1 + sigma as in (i)).
With kappa = 2 log lambda(l) - log lambda(2l): d_x(L_y=s) = (s/2) kappa + 2 eta(s,l) - eta(s,2l). At s = 2l this gives l kappa <= 2 Delta. So d_x(L_y=s) <= (s/l) Delta + 2 Delta <= 3 (s/l) Delta. This proves the claim and (1.5).
For the last statement let l = 2^j D <= N <= 2l, j >= 5. The boxes in (1.3) for N have sides in [l,4l], so Phi_F(N) <= 15 x 27 x 64 Phi_F(l), and Phi_F(l) <= 0.7^{32}/70 = 1.6e-7 by Lemma 4. QED (The last statement was first proved by referee 2.)

## 2. Theorem A: the box condition fails at theta = pi in every box

### 2.1 Theorem A
**Theorem A (PROVED, refereed twice).** For every beta >= 0 and every even D, Phi_pi(D;beta) = 16 log Z_pi(D) - log Z_pi(2D) >= log(65536/613) = 4.6719...

*Step 1: exact doubling.* By (1.1) and evenness Z_pi^e = (-1)^{Pf(e)} Z_{-pi}^e = (-1)^{Pf(e)} Z_pi^e, so **Z_pi^e = 0 if Pf(e) = 1.** Let M != 0 in some frame and choose k with k.M = 1. Then Tr(C_k T_M^{2n}) = 0 for all n >= 1. Hence C_k has trace 0 on every eigenspace of T_M^2 with nonzero eigenvalue:
these eigenvalues have even multiplicity, and Tr T_M^{2L} <= (1/2)(Tr T_M^L)^2 for even L.
*Step 2: twists against purity.* Let r_e(B) = Z_pi^e(B)/Z_pi(B). (a) In frame a let rho = T_0^{L_a}/Tr T_0^{L_a} and P_chi the projections on the characters chi of the C_k. Then
e^{-d_a(B)} = Tr rho^2 = sum_chi Tr (P_chi rho)^2 <= sum_chi (Tr P_chi rho)^2 = (1/8) sum_k r_{(k,0)}(B)^2.
(b) If e has magnetic part M != 0 in frame m, then by (R) and Step 1 |Z^e(B^m)| <= Z^M(B^m) <= (1/2) Z^M(B)^2, that is |r_e(B^m)| <= (1/2) e^{d_m(B)} r_M(B)^2. (c) |r_e| <= 1.
*Step 3: along D^4 -> (2D)^4.* Put p_j = e^{-d_j(B_{j-1})}, a = min(1, 1/(4p_1^2)), m = 1/(4p_2^2), b = min(1,m). Then
  p_2 <= (2 + 6a)/8,   p_3 <= (1 + 3b + 4 m a^2)/8,   p_4 <= (1 + 7 b^2/(4p_3^2))/8.
For p_2 use (b) with m = 1 for the six k that contain plane 23 or 24. For p_3: a k != 0 without plane 34 has r^2 <= b by (b) with m = 1 or 2 (losses d_2 by symmetry); a k with plane 34 has, with m = 2, |r_k(B_2)| <= (1/2)e^{d_2} r_{M}(B_1)^2 with M containing 34, and |r_M(B_1)| <= (1/2) e^{d_1} by
(b) with m = 1, so r_k^2 <= m a^2. For p_4: for each k != 0 choose the axis m in {1,2,3} so that k has a plane outside m; the box before doubling m is B_2 up to a permutation, and the remaining twist has r^2 <= b there by (b) with the other doubled axis.
*Step 4: the maximum of p_1^8 p_2^4 p_3^2 p_4 = e^{-Phi} is 613/65536.* The last bound gives p_3^2 p_4 <= (p_3^2 + 7b^2/4)/8, which increases with p_3. Insert the bound for p_3. For p_2 <= 1/2: p_2^2 p_3 <= (p_2^2 + a^2/4)/2 and b = 1. For p_2 >= 1/2: p_2^2 p_3 <= (p_2^2 + 3/4 + a^2)/8 and b p_2^2 = 1/4.
So p_2^4 p_3^2 p_4 <= [ (p_2^2 p_3)^2 + (7/4)(b p_2^2)^2 ]/8 is bounded by a continuous function that increases with p_2. Insert p_2 = (1+3a)/4. Finally p_1^8 <= (4a)^{-4} with 1/4 <= a <= 1. For a <= 1/3 the product is at most
[ ((p_2/a)^2 + 1/4)^2/4 + (7/4)(p_2/a)^4 ]/2048 with p_2/a = 3/4 + 1/(4a); for a >= 1/3 at most [ ((p_2^2 + 3/4)/a^2 + 1)^2 + 7/a^4 ]/131072. Both decrease in a and agree at a = 1/3. At a = 1/4: [ (53/16)^2/4 + (7/4)(49/16)^2 ]/2048 = 613/65536. QED
(Two independent optimisations agree: work/calc/check_types.py, work/referee2_scripts.)

### 2.2 The other one-box tests of the record at theta = pi
**Lemma P (PROVED by referee 3, checked by me).** Let theta = pi, t_1 < t_2 even, rho = t_2/t_1, B the spatial cube of side t_2, d = rho log Z(t_1;B) - log Z(t_2;B). Then 2 e^{-d/(rho-1)} - 1 <= 2^{1-rho} e^d.
*Proof.* Let x_j be the weights at time t_1, S = sum x_j^rho = e^{-d}. As S <= max(x)^{rho-1}, the top weight at time t_2 is w = max(x)^rho/S >= S^{1/(rho-1)}. On the cube t_2^4, r_ab >= 0 by (R), so r_ab >= 2w - 1, and r_bc = r_ab. In frame a all nonzero levels of T_M^2, M = {bc}, are at least double, so
Z^M(t_2) <= 2 (Z^M(t_1)/2)^rho <= 2^{1-rho} Z(t_1)^rho = 2^{1-rho} e^d Z(t_2), using (R) at t_1. So 2w - 1 <= r_bc <= 2^{1-rho} e^d. QED
For rho = 2: **2 log Z_pi(n;(2n)^3) - log Z_pi((2n)^4) >= log(sqrt 5 - 1) = 0.2119** for every even n, against the thresholds 1/100, 1/18 and 0.064 on file; rho = 3/2: d >= 0.0654 against 1/84. So all explicit one-box tests of the record fail at theta = pi at every even size.

### 2.3 Other gauge groups (proofs: work/notes/draft-SUN.md; refereed by referee 5, the repaired parts again by referee 7)
The charge of 1.2 and 1.3 exists for SU(N): fill a face with the curvature X, e^{iX} = V_f, X hermitian and traceless with (largest eigenvalue) - (smallest eigenvalue) < 2 pi. X is unique for almost every V_f. Twists have values in Z_N, Pf(e) = e12 e34 + e13 e42 + e14 e23 in Z_N, and with zeta = e^{2 pi i/N}, kappa = 1 or -1 (depending on orientation):
  Z_{theta+2pi}^e = zeta^{kappa Pf(e)} Z_theta^e,     Z_theta^{(k,M)} = Z_{-theta}^{(-k,M)}.                                                                 (2.1)
- **N even (Theorem A_N, PROVED): Phi_pi(D;beta) >= log(65536/613) = 4.67 for every even D and every beta, the same constant.** *Proof.* If M has an odd component M_j, take k = (N/2) x (the j-th unit vector). Then -k = k, and (2.1) gives Z_pi^{(k,M)} = (-1)^{M_j} Z_{-pi}^{(k,M)} = -Z_pi^{(k,M)} = 0, so the eigenvalues of T_M^2 have even multiplicity.
  In Steps 2 to 4 replace the 8 characters by N^3 characters, (1/8) sum r^2 by N^{-3} sum |r|^2, and "e contains the plane ij" by "e_ij is odd"; each class of k mod 2 contains N^3/8 elements, so the three inequalities for p_2, p_3, p_4 are the same. QED
- **N odd: no such theorem at theta = pi from these properties.** For every odd N there is a lattice model with SU(N) links, positive weight at theta = 0, the trace formula (1.2) in every frame, reflection positivity, all twists, (2.1) and Lemmas 2, 4 and 5, for which the box condition holds at theta = 0 *and* at theta = pi, for every even D >= D_0(N) and beta <= beta_0(N,D) (referee 5; wording corrected by referee 7). At pi the vacuum then has another type than at 0.
  So no lower bound on Phi_pi(D) that is valid for all even D follows from these properties. (The charge of the model is not tied to the links, so Lemma 3 does not hold for it; a proof for odd N that uses this tie is not excluded.)
- **Every N >= 2 (Corollary T3_N, PROVED): for every beta there is a theta_c in [0,pi] at which the box condition for log Z fails at every even size.** *Proof.* One level at angle theta has a type p(theta) in Z_N, r_e = zeta^{p Pf(e)} up to 26 delta (Theorem T_N, as in section 3). If the condition held for every theta in [0,pi], then by compactness and Lemma 5 it would hold for all of them at one common size.
  There p(theta) is locally constant, so constant on [-pi,pi], against p(pi) = p(-pi) + kappa. QED So an argument that gives the condition at one beta for all theta is wrong, for every N. For odd N this does not show that positivity must be used.
- *Other groups.* The table of fractional instanton numbers on the four-torus (Witten, hep-th/0006010, section 3.4; Cordova, Freed, Lam, Seiberg, arXiv:1905.13361, Table 1) says where a test at theta = pi can exist: SU(N) with N even, Sp(n) with n odd, Spin(4n), Spin(4n+2), E_7. It does not exist for Spin(2n+1) with n >= 2, Sp(n) with n even, G_2, F_4, E_8; for SU(N) with N odd and for E_6 only the statement for all theta remains.
  So for the Clay problem, which asks for every simple group, theta = pi is not a universal filter. (ARGUED for groups other than SU(N): the construction of the charge carries over, the class formula is cited.)
Credits: exact degeneracy for N even and the flux (N+1)/2 for N odd: Cox, Poppitz, Wandler, arXiv:2106.11442, section 3.2; no consistent choice of p for N odd: Gaiotto et al., arXiv:1703.00501, section 2.3; Cordova et al., section 2.1 (continuum).

### 2.4 The difference has to be used at the scale of the box itself
Take a coarse lattice b Z^4 with D/b even, and besides the fine links U coarse links V_l in SU(2), l a link of b Z^4. For each l let P(l) be a finite set of fine paths from one end of l to the other (P(-l) = the reversed paths), each inside one closed coarse hypercube that contains l, with P(Rl) = R P(l) for all symmetries R of b Z^4; on the torus take the projections. Weight, without twist:
  W_theta(U,V) = e^{-beta S(U)} exp( alpha sum_l sum_{P in P(l)} (1/2) Re tr(V_l^+ U_P) ) prod_H w_theta(cs_H(V)),    H the coarse hypercubes, alpha >= 0.          (2.2)
With a twist: on each closed coarse hypercube H write z = d zeta_H, use zeta_H U and zeta_H(l) V_l, zeta_H(l) = the product of zeta_H along l, and for the term (l,P) any H that contains l and P. (The sign zeta_H(l) zeta_H(P) does not depend on zeta_H, because l and P have the same ends, nor on H: the connected set l u P lies in one component of H n H', a box, and there zeta_H and zeta_H' differ by a centre gauge transformation.
The coarse products of z have the same class e.)

**Theorem A_b (PROVED; refereed by referee 6, who corrected the definition of P(l)).** For all b >= 1, alpha, beta >= 0 and D with D/b even, Phi_pi(D) >= 4.67 for the theory (2.2). Theorems T, C, F and G hold for it as well.
*Proof.* The time step is one coarse step. A plaquette or a term (l,P) that lies in a slice between two steps goes with half weight to each of them; a term with l in a slice and P not in it goes to the step that contains P; every other factor lies in one step. The reflection in the middle of a step exchanges its faces, maps P(l) to P(Rl) and changes the sign of cs_H(V). So K(x',x) = conj K(x,x'), and K is bounded.
C_a flips the fine and the coarse links that cross a hyperplane x_a = c + 1/2; on one closed hypercube this is a centre gauge transformation, and l and P cross it equally often mod 2. So C_a commutes with T_M, and (1.2), (R) follow for an even number of coarse steps. (1.1) is (Q2) for V on the coarse torus. Evenness and the symmetry in the axes: symmetries of b Z^4. Lemma 2: the same induction with slabs of one coarse step. The proof of Theorem A uses nothing else. QED

**Corollary W (the Wilson theory itself; PROVED, referee 6, checked by me).** The same proof works without new variables, for the weight e^{-beta S(U)} prod_H w_theta(cs_H(U^(b))), U^(b)_l = the product of U along l (Lemma 3 then holds with s_0/b^2). So for the Wilson theory, every b and every D with D/b even: Phi_pi(D) >= 4.67 for the charge of the decimated field,
and if Phi_0(D) <= 1/100, then in the box 2D the charge of U^(b) is odd with probability in [0.495, 0.5] (Theorem C). (For large b the decimated field is mostly noise, and then this is no surprise; averages over many paths, as in (2.2), are meant to reduce the noise.)

*What it says about proofs.* At theta = pi only the factor prod_H w_pi(cs_H(V)) = (-1)^{Q(V)} is added to the positive weight. It depends on V only. So one can do the integral over U first, by any method and with positivity; the result rho(V) >= 0, the effective weight at the scale b, is the same at both angles. What is left is an integral over V on a lattice with D/b blocks per side, and b = D/2 is allowed: 2^4 and 4^4 blocks.
With the weight rho(V) the condition may hold, with rho(V)(-1)^{Q(V)} it never does. **So the last step, at the scale b, for every b <= D/2, has to use a property of rho(V) that rho(V)(-1)^{Q(V)} does not have. Bounds by absolute values, reflection positivity, the symmetries and the twists are not enough.** Positivity is such a property; closeness to a product measure and continuity in V are others (2.5).
Positivity that was used only to construct rho and to bound it by absolute values does not count. (An earlier wording, "positivity has to be used in the last step", claimed more than this.)
Without twist Q(V) is an integer, so the two weights differ only where sum_H |q_H(V)| >= 1, and if Phi_0(D) <= 1/100, then by Theorem C the fields with Q(V) odd have between 0.495 and 0.5 of the weight rho in the box 2D: they cannot be treated as an error term at any block scale b <= D/2.
If P(l) has more than one path, the theory at theta = 0 is not the Wilson theory: it has the extra factor prod_l N_l(U), N_l = int dV_l exp(...) > 0. Block kernels that are normalised for each U (weight divided by N_l(U)) are not covered, because 1/N_l(U) is not a product over the two steps that meet at l.

### 2.5 What theta = pi shares with theta = 0, and what it does not
Theorem A excludes every argument that uses only the following. SU(2) links and gauge invariance; a weight that is a product over hypercubes of functions of their links, bounded by the Wilson weight (so all upper bounds with absolute values);
all lattice symmetries for partition functions; exact centre symmetry and the trace formula (1.2) for all twists; reflection positivity in site planes of all four directions, (R), Lemmas 4 and 5; f finite; the same expansion in 1/beta at fixed box.
**Not shared:** positivity of the weight; the product form over plaquettes; continuity of the weight; closeness to a product measure (this is what the strong coupling proof uses: at theta = pi and beta = 0 the weight is not close to 1); perhaps T >= 0 for one step.
The brief's sentence "an argument that never uses positivity cannot prove the condition" should be read with this list.
*Odd sides.* For odd sides Theorem A says nothing, because T >= 0 for one step is not known at theta = pi. Section 5.1 has a companion theory, with one more variable on every 3-cell, in which one step is positive and Phi_pi(D) >= 15 log 2 for every D >= 2, odd D included. So odd sizes do not escape the test if the argument would also apply to that theory.
Positivity here means positivity in the link variables: in dual variables a theory at theta = pi can have a positive weight (known for 2D O(3) and CP^1; literature.md (g)).

## 3. Theorem T: three types

### 3.1 Statement
For a trace system (Z^e) put
  (TZ)^e = (-1)^{Pf(e)} Z^e,     (SZ)^e = (1/8) sum_{e'} (-1)^{(*e).e'} Z^{e'},   *e = the planes opposite to those of e.
**Both are trace systems again.** T: in frame a, C_k is replaced by (-1)^{k.M} C_k on the sector M. S: in frame a, with e = (k,M) and the projection P on the character *M of the centre operators, (SZ)^{(k,M)} = sum over M' of (-1)^{(*k).M'} Tr(P T_{M'}^{L_a}), the trace of the direct sum over M' of the P T_{M'}^{L_a} with a sign that is an involution.
S and T are involutions. Put
  Theta^+ = (SZ)^0 = (1/8) sum_e Z^e,     Theta^- = (STZ)^0 = (1/8) sum_e (-1)^{Pf(e)} Z^e.
So Z^0, Theta^+, Theta^- are symmetric and are traces of powers, and Lemmas 4 and 5 apply to their logarithms. (Theta^+- > 0: in frame a, sum_k Z^{(k,0)} >= Z^0 because the only term that can be negative, the one with three planes, is at least -Z^{ai} by (R).) By (1.1) Theta^-_theta = Theta^+_{theta + 2 pi}.
In the continuum these are the theories SU(2), SO(3)_+, SO(3)_- (Aharony, Seiberg, Tachikawa, arXiv:1305.0318); S is the gauging of the centre symmetry, T the stacking with the invertible theory (-1)^{Pf} (Nguyen, Tanizaki, Unsal, arXiv:2306.02485, section 4.1).
In frame a: Theta^+ counts the levels without electric flux in all magnetic sectors, Theta^- the levels whose electric flux equals the magnetic flux.

Patterns for r_e = Z^e/Z^0:   **C:** r_e = 1 for all e.   **O:** r_e = (-1)^{Pf(e)}.   **Dc:** r_e = 0 for e != 0.   Up to factors T exchanges C and O and fixes Dc; S exchanges C and Dc and fixes O.

**Theorem T (PROVED, refereed).** Let theta be real, D >= 2 even, and Phi_F(D) <= 1/100 for one F in {log Z^0, log Theta^+, log Theta^-}. Then r_e(2^j D) converges for every e as j -> infinity, to pattern
- C or O if F = log Z^0;   O or Dc if F = log Theta^+;   C or Dc if F = log Theta^-.

In case C, Phi -> 0 for Z^0 and Theta^-; in case O for Z^0 and Theta^+; in case Dc for Theta^+ and Theta^-; the third one tends to 15 log 8. (**Two out of three.**) For F = log Z^0 one even has |r_e(B) - pattern| <= 26 delta for all boxes B with sides in {D,2D}, delta = Phi(D), and the pattern is the same at all scales 2^j D.

*Credit.* In physics the three patterns are the gapped phases with a Z_2 one-form symmetry. The twisted partition functions of the three types are in Vafa, Witten, hep-th/9408074, eqs. (5.32), (5.38) (general formula: Maeda, Tanizaki, arXiv:2505.16546, section 3.1); two out of three is in Aharony, Seiberg, Tachikawa, section 1.
The first argument is 't Hooft's (1979): positivity and the exchange of axes, under the assumption that for a gapped vacuum the ratios of flux partition functions tend to 0 or 1 (Nguyen, Tanizaki, Unsal, section 2.1 and Appendix A, where a proof of the assumption is asked for).
At theta = 0 and for Theta^- the record has "C or Dc" (opus56-free-b.md, Theorem D; 't Hooft's trichotomy also in gap-means-max.md, Theorem R). New here, as far as I know: a condition on one box replaces the gap and the assumption, on the lattice, with errors, for all 64 classes and every real theta.

### 3.2 Proof
*F = log Z^0, for any trace system.* Let delta = Phi(D) <= 1/100; boxes have sides in {D,2D}. Axes are a,b,c,i (all different). A *star* is a set of planes through one axis, a *triangle* {bc,ci,bi} the planes not containing a.
(1) In frame a, T_0^{L_a} has top weight >= 1 - delta by (1.4). Let chi_b = +-1 be the value of C_b on the top vector. Then |r_{ab} - chi_b| <= 2 delta, and r_{ab} >= 0 by (R). So chi_b = 1 for all b, and **r_e >= 1 - 2 delta for every e contained in a star.**
(2) Let M be a magnetic twist in frame a that is contained in a star (at b, c or i), and let side a of B be D. Tr T_M^{2D}/(Tr T_M^D)^2 = r_M(B^a) r_M(B)^{-2} e^{-d_a(B)} >= (1 - 2 delta) e^{-delta} >= 1 - 3 delta. So T_M^{L_a} has top weight >= 1 - 3 delta at L_a = D and 2D, with the same top vector. The C_b have values on it,
that is a character chi_M of k, and r_{(k,M)} = r_{(0,M)} (chi_M(k) + O(6 delta)).
Take M = {bc}. For k = {ab} or {ac} the set is contained in a star, so chi_M = +1. For k = {ai} call the value eps: it is the sign of r_{ai,bc}, and |r_{ai,bc}| >= 1 - 8 delta. For the pair {ai,bc} every axis x lies in exactly one of the two planes, so the sign can be read in frame x from one top vector that does not depend on L_x: **the sign does not
change when any side is doubled.** On the cube D^4 it is the same for the three pairs of opposite planes. So eps is one number for all pairs, all boxes, and all scales 2^j D (use Lemma 4).
(3) Triangle M = {bc,ci,bi} in frame a: in frame b it is k = {bc,bi}, magnetic part {ci}, with character value 1. So r_M >= (1-2 delta)(1 - 6 delta) >= 1 - 8 delta, and as in (2) T_M^{L_a} has top weight >= 1 - 9 delta. So every M in frame a has a character chi_M with error at most 18 delta.
(4) chi_M(ai) = eps if bc is in M, and 1 if not. Look at e = {ai} + M. M = 0, {bi}, {ci}, {bi,ci}: e is contained in the star at i, value 1. M = {bc}: eps. M = {bc,bi}: in frame b, k = {bc,bi}, magnetic part {ai}: value eps.1. M = {bc,ci}: the same in frame c. M = {bc,bi,ci}: in frame i, k = {ai,bi,ci}, magnetic part {bc}: eps.1.1.
So chi_M(k) = eps^{k.M} = eps^{Pf(e)}, and |r_e - eps^{Pf(e)}| <= 8 delta + 18 delta. By Lemma 4 delta -> 0 along the doublings.
*F = log Theta^+.* Apply this to the trace system SZ: SZ has pattern C or O, so Z = S(SZ) has pattern Dc or O. *F = log Theta^-.* Apply it to STZ: TZ has pattern Dc or O, so Z has pattern Dc or C.
*Last claims.* Theta^+-/Z^0 = (1/8) sum (+-1)^{Pf} r_e tends to 8, 1 (C); 1, 8 (O); 1/8, 1/8 (Dc), since Pf(e) = 1 for 28 of the 64 e. QED
(The use of S for the second half is due to referee 2; a direct proof was in the third version and was also checked.)

**Corollary T0 (the type is a function of theta; referee 2).** At one theta let the condition hold for (F,D) and for (F',D'), with types X and X'. Then X = X'.
*Proof.* By "two out of three" two of the three functionals have Phi -> 0 along 2^j D; by Lemma 5 both satisfy the condition at every large even N, in particular at N = 2^i D'. Theorem T for both at N: the limit along 2^k N lies in the intersection of the two allowed sets, which is {X}. It is also X'. QED

### 3.3 Consequences for SU(2)
**T1 (theta = 0: what positivity does).** At theta = 0 the weight is positive, so Z_0^{12,34} > 0 and pattern O is impossible. That is the only use of positivity here: it decides one sign, and any bound Z^{12,34} > -Z/2 would do.
So at theta = 0: the box condition for Z means C, the one for Theta^+ means Dc, and each of them implies the one for Theta^- at larger sizes. ('t Hooft, Cargese lectures 1979, lecture II, noted that positivity excludes "that only exotic combinations of electric and magnetic fluxes behave as strings".)

**T2 (theta = pi).** Z_pi^{12,34} = 0 excludes C and O. So the condition for Z never holds, and the one for Theta^+ (= Theta^- at pi) only in case Dc.

**T3 (some theta_c).** Let G be the set of theta where at least one of the three conditions (<= 1/100) holds at some even size. If theta = 0 is in G with type C, then some theta_c in (0,pi] is not in G: at theta_c all three conditions fail at every even size.
*Proof.* If the condition holds for F at (D,theta_0), then Phi_F(2D) <= 0.007 there, and by continuity in theta at the fixed box 2D it is <= 1/100 near theta_0, for the same F and the same size. There the type is decided by the sign of one continuous function (r_{12,34} for Z, SZ or STZ at the size 2D, where its modulus is >= 0.7).
So G is open and the type, a function on G by T0, is locally constant. If [0,pi] were in G, the type would be C on [0,pi], against T2. QED
This is a rigorous lattice form of a known argument: Kitano, Suyama, Yamada, arXiv:1709.04225, section 3 ("one either needs a first order phase transition or the disappearance of a mass gap at some value of theta_c"); Cordova, Freed, Lam, Seiberg, arXiv:1905.13361, section 1.2; Gaiotto et al., arXiv:1703.00501.
For spin chains the same logic was made rigorous by Tasaki, arXiv:1804.04337. I found no earlier proof for a four-dimensional lattice gauge theory.

**T4 (arguments that do not see theta).** If an argument gives, for every theta in [0,pi], one of the three conditions at some size, then the type is Dc for all these theta: the argument proves deconfinement at theta = 0. For the condition on Theta^-, which assumes nothing about electric fluxes (SeedKappaSA in the record), two angles are enough: Theta^-_{2 pi} = Theta^+_{4 pi} = Theta^+_0, so this
condition at theta = 0 and at theta = 2 pi is the pair of conditions for Theta^- and Theta^+ at theta = 0, and this means Dc. So this condition cannot be reached by a theta-blind argument either, if SU(2) confines. (Physics: arXiv:1905.13361, section 2.2.)

**T5 (strong coupling, no hypothesis).** For beta <= 6.5 x 10^{-6} the box condition holds at theta = 0 for D = 2. *Proof.* At beta = 0, theta = 0 all Z^e = 1. By Jensen's inequality log Z_0(4) >= -1536 beta (4^4 has 1536 plaquettes with mean action 1), and log Z_0(2) <= 0. So Phi_0(2) <= 1536 beta. QED
(The record proves the condition up to beta = 0.816 for all large even D: rows 2186, 2187.) So for each such beta there is a theta_c(beta) in (0,pi] at which all three one-box conditions fail at every even size: for SU(2) lattice gauge theory in four dimensions with a theta term this needs no hypothesis.
That theta_c is a transition, a gapless point or a point with several vacua is the expected reading (ARGUED: the condition is sufficient for one vacuum with a gap; the converse is not shown here). (Compare Schierholz, hep-lat/9412083: theta_c = pi at strong coupling, stated without derivation.)

**T6 (a second test: theta in place of beta; PROVED, refereed by referee 6, part (iii) is the referee's, checked by me).** Fix beta > 0 such that the box condition holds at theta = 0 for one even D_0, for example beta as in T5. By Lemmas 4 and 5 Phi_D(0) -> 0 as D -> infinity through the even numbers.
(i) There is no function omega with omega(phi) -> 0 for phi -> 0 such that for all large even D there is an even D' with Phi_{D'}(pi) <= omega(Phi_D(0)).
(ii) Let psi: (0,1/100] -> (0,infinity) be continuous with int_0 dphi/psi(phi) = infinity, for example psi = C phi log(e/phi). Then for every large even D there is theta_D in (0,pi) with Phi_D(theta_D) <= 1/100 and dPhi_D/dtheta > psi(Phi_D) at theta_D.
(iii) Let mu_n be the eigenvalues of T_theta on the spatial box (2D)^3, |mu_0| >= |mu_1| >= ..., S_D(t;theta) = sum_{n>=1} |mu_n/mu_0|^t, u > log 5041 and K > 0. It is not true that for all large D = 2^k D_0, all theta in [0,pi] and all t in [t_*(D),D], t_*(D) = (D/2) u/(u - log 71), with S_D(t;theta) = e^{-u} one has dS_D/dtheta <= K (-t dS_D/dt).
*Proof.* (i) The right side tends to 0, the left side is at least 4.67. (ii) Let D be so large that int from Phi_D(0) to 1/100 of dphi/psi is larger than pi, and let theta_1 be the first angle with Phi_D = 1/100. If dPhi_D/dtheta <= psi(Phi_D) held on (0,theta_1), then G(Phi_D(theta)) with G' = 1/psi would have derivative at most 1,
so the integral would be at most theta_1 < pi. (If Phi_D has zeros, start after the last one.) Contradiction. (iii) referee-6.md, Lemmas E' and K: S_{2D}(D) <= (1 + S_D(D))^64 - 1 at every theta; so if the inequality held, S_D(D;theta_0) <= e^{-u} would imply S_{2D}(2D;theta) <= e^{-u} up to theta_0 + Delta, Delta > 0 fixed, and finitely many doublings would lead from 0 to pi, against S_D(D;pi) >= (sqrt5 - 1)^{1/2} - 1 (Lemma P). QED
*What it says.* The record looks for estimates that carry a small Phi upwards in beta with constants that do not depend on D. d/dbeta inserts - sum_p (1 - Re tr U_p/2), d/dtheta inserts i sum_h q_h. The two insertions have this in common: bounded, local, gauge invariant, absolute value <= C' x (action of h) (Lemma 3; so "dimension four" in the usual counting), dT self-adjoint.
On both paths T is self-adjoint in all four directions, T^2 >= 0, (1.2) and (R) hold for all twists, the partition functions have all lattice symmetries, and the absolute value of the weight is at most the Wilson weight. So a derivation of a carry estimate in beta that uses only these properties would also prove the version in theta, which is false.
What the action has and the charge does not have: the weight stays positive, so second derivatives are variances (log Z is convex in beta) and |T'f| <= C |B_3| T|f|; the insertion is real, a smooth function of the links and even under reflections; a change of beta is a change of scale (asymptotic freedom); the one-plaquette form.
*Which estimates of the record are false with theta in place of beta* (statements and proofs: referee-6.md, R2 to R4, checked by me): dPhi/dbeta <= C Phi log(e/Phi) for every C, by (ii); (VIR_K), (LEV_K) for every K that does not depend on D, with the times [t_*(D),D], and (R_hyb), by (iii); (R) with (H), if b > 2B; (ACT) for slabs of two time steps; (BVT) with T^2 in place of the positive kernel; (CMP_delta) for delta = pi/m, by (i).
Open: (ACT) with slabs of one step, and (CMP_delta) for every delta (delta = 2 pi is no contradiction).

**T7 (complex zeros; PROVED, refereed by referee 6).** Let beta and D_0 be as in T6. For every delta > 0 and every large D = 2^k D_0 the function Z_theta(D^4) Z_theta((2D)^4) of theta has a zero at a distance less than delta from the segment [0,pi], although no zero lies on the real line (Lemma 2). So the complex zeros accumulate at a point of [0,pi].
*Proof.* Z_theta(B) is the integral of e^{-beta S} e^{i theta Q}, |Q| <= |B|/2, so it is entire and |Z_theta| <= e^{|Im theta| |B|/2} Z_0. Let N_delta be the open delta-neighbourhood of [0,pi] in the complex plane. Without zeros in N_delta, g = log(Z_theta/Z_0) is analytic there, g(0) = 0, Re g <= delta |B|/2; by the Borel-Caratheodory inequality
(and a conformal map of the convex set N_delta) |g| <= C_delta |B| on N_{delta/2}. So |Phi_D| <= C D^4 there. On an interval [0,theta_0], theta_0 > 0, Phi_{2D_0} <= 1/100 by continuity, so 70 Phi_D <= 0.7^{D/(2D_0)} by Lemma 4. log|Phi_D| is subharmonic; with omega > 0 the harmonic measure of [0,theta_0] in N_{delta/2} minus [0,theta_0], seen from pi,
log|Phi_D(pi)| <= - omega c D + (1 - omega) log(C D^4) -> -infinity, against Theorem A. QED (So the zero-free strip |Re theta| < pi that is asked for in drafts/run-c.md, section 10, cannot be extended, uniformly in D, to a neighbourhood of theta = pi.)

### 3.4 Theorem G: the box condition gives an area law, at every theta
E_flux(L) = the energy, above the lowest level of T_0 on the box L^3, of the lowest state without magnetic flux that has C_c = -1 for some c (one unit of electric flux along the axis c). Energies are defined through T_0^2: a level with eigenvalue mu of T_0^2 has the energy (1/2) log(mu_max/mu).
The bounds of the record give a flux energy of order 1/D, "not one that grows with the side" (opus56-free-b.md, section 4).
Here a, c, b, i are the four axes, ac is the plane of the flux, lambda_i(slice) the square roots of the eigenvalues of T_0^2.

**Theorem G (PROVED; refereed by referee 9, who also gave it this form).** Let theta be real, D even, Phi(D) = 16 log Z^0(D^4) - log Z^0((2D)^4) <= 1/100 and kappa = 0.97 + log(1/(100 Phi(D))) >= 0.97. Then for every even L >= D
  (i) p(L) := (1 - Z^{ac}(L^4)/Z^0(L^4))/2 <= exp(-kappa L^2/D^2),     (ii) **E_flux(L) >= kappa L/D^2.**
The constants do not depend on beta, theta or the cutoff, and no positivity of the weight is used.

*Proof.* Put F(B) = log Z^0(B) + f|B|. By 1.5 F >= 0, F(B)/|B| does not increase when a side grows and tends to 0. So F(l^4) = sum_{i>=0} 16^{-i-1} Phi(2^i l). Let l_j = 2^j D and Phi_j = Phi(l_j). By Lemma 4 70 Phi_{j+1} <= (70 Phi_j)^2, so 70 Phi_j <= (70 Phi_0)^{2^j} <= 0.7^{2^j}, the Phi_j decrease and F(l_j^4) <= Phi_j/15. Hence

  F(B) <= (|B|/l_j^4) Phi_j/15   if all sides of B are >= l_j.                                                                   (3.1)

For the box B with sides t, s in the directions a, c and x, y in the two others let G(t,s;x,y) = e^{f|B|} (Z^0(B) - Z^{ac}(B))/2; G >= 0 by (R).

(1) *The plane of the flux.* In frame a G = sum of L_i^t over the levels of T_0 with C_c = -1, L_i = lambda_i(slice) e^{f|slice|}; in frame c it has the same form with s in place of t, because the plane ac contains both axes. As sum a_i^r <= (sum a_i)^r for a_i >= 0 and r >= 1, for even t' >= t and s' >= s

  G(t',s'; x,y) <= G(t,s;x,y)^{(t'/t)(s'/s)},   so G does not increase in t or in s as soon as it is < 1.                           (K1)

Also L_1 >= 1, because log lambda_1(B)/|B| = lim log Z^0(t;B)/(t|B|) >= -f for every slice B. If F(B) < log 2, the top level of T_0 is simple and has C_c = +1: otherwise e^{f|B|} Z^{ac}(B) <= -L_1^t + (e^{F(B)} - L_1^t) < 0, against (R) in frame b, where Z^{ac} = Tr T_M^x with M = {ac}. So G(B) <= e^{F(B)} - 1 in this case.

(2) *Long transverse sides.* Let l = l_j, H >= 1 an integer, W = Hl, y >= l, x = hW with h >= 1 real, x even, and w = max(x,y) Phi_j/(15 l), 2w < log 2. Take the direction of x as time, on the slice with sides l, l, y. Let L_i and Y_i be the levels of T_0 and of T_{ac}, times e^{f|slice|}. Then 2G(l,l;x,y) = sum_i L_i^x - sum_i Y_i^x, L_1 >= 1, and Y_1 <= L_1 by (R) for x -> infinity.
By (3.1) sum_i L_i^l = e^{F(l,l;l,y)} <= e^w, so sum_{i>=2} L_i^l <= e^w - 1. By (R) sum_i Y_i^l <= e^w. By (1) sum_i Y_i^{2l} = sum_i L_i^{2l} - 2G(l,l;2l,y) >= 1 - 2(e^{2w} - 1) = 3 - 2e^{2w}, and sum_i Y_i^{2l} <= Y_1^l sum_i Y_i^l. So Y_1^l >= e^{-w}(3 - 2 e^{2w}) and
  sum_{i>=2} Y_i^l <= e^w - 3 e^{-w} + 2 e^w = 6 sinh w =: sigma,   and also sum_{i>=2} L_i^l <= sigma.
(If w is so small that sigma <= 1:) sum_{i>=2} Y_i^{W} <= sigma^H, and sum_{i>=2} L_i^{hW} <= sigma^{hH} <= sigma^H. So L_1^W - Y_1^W <= 2G(l,l;W,y) + sigma^H. With u^h - v^h <= h u^{h-1} (u - v) for u >= v >= 0, h >= 1, and L_1^{(h-1)W} <= L_1^{hW} <= e^{F(l,l;x,y)}:
2G(l,l;hW,y) <= L_1^{hW} - Y_1^{hW} + sum_{i>=2} L_i^{hW} <= h e^{F(l,l;x,y)} (2G(l,l;W,y) + sigma^H) + sigma^H, that is

  G(l,l;hW,y) <= h e^{F(l,l;hW,y)} [ G(l,l;W,y) + sigma^H ].                                                                      (3.2)

(3) *Recursion.* Let H_j = 3 x 2^j, W_j = H_j l_j, and g_j = the maximum of G(l_j,l_j;x,y) over even x, y in [l_j, W_j]. W_{j+1} = 4 W_j. For even x, y in [l_{j+1}, W_{j+1}]: G(l_{j+1},l_{j+1};x,y) <= G(l_j,l_j;x,y)^4 by (K1); if x > W_j use (3.2) with W = W_j, h = x/W_j <= 4, at this y; then, if y > W_j, use (3.2) with the roles of x and y exchanged, at the side min(x,W_j). So

  g_{j+1} <= { 16 E_j^2 [ g_j + 2 sigma_j^{H_j} ] }^4,   E_j = exp(16 H_j^2 Phi_j/15),  sigma_j = 6 sinh(4 H_j Phi_j/15),   g_0 <= exp(9 Phi_0/15) - 1.     (3.3)

*The case Phi_0 = 1/100.* Let gbar_j be defined by (3.3) with equality signs and Phi_j = 0.7^{2^j}/70. The numbers -log gbar_j/4^j, j = 0,...,8, are at least 5.11, 2.11, 1.284, 1.045, 0.986, 0.974, 0.9718, 0.9711, 0.9709 (work/calc/linear_flux.py; ten lines of arithmetic; recomputed with 60 digits by referee 9). For j >= 8
-log(2 sigma_j^{H_j}) >= H_j (0.3566 x 2^j + log(1050/72) - j log 2) - log 2 >= 1.03 x 4^j. The right side of (3.3) increases with g_j, so one may replace gbar_j by max(gbar_j, exp(-0.98 x 4^j)); then gbar_j + 2 sigma_j^{H_j} <= 1.01 gbar_j, one step costs at most log 16 + 0.02 < 2.8 in -log gbar_j,
and all steps from j = 8 on cost at most sum_{j>=8} 2.8/4^j < 10^{-4} in -log gbar_j/4^j. So gbar_j <= exp(-0.97 x 4^j) for all j.
*General Phi_0.* Let q = 100 Phi_0 <= 1. Then Phi_j <= (70 Phi_0)^{2^j}/70 = q^{2^j} x (0.7^{2^j}/70). As e^{qx} - 1 <= q (e^x - 1) and sinh(q'w) <= q' sinh w for 0 <= q, q' <= 1, g_0 <= q gbar_0 and sigma_j^{H_j} <= q^{3 x 4^j} x (its value for 1/100) <= q^{4^j} x (its value for 1/100), and E_j is at most its value for 1/100.
So by induction g_j <= q^{4^j} gbar_j, that is **g_j <= exp(-kappa 4^j) for all j >= 0.**

(4) *End.* Let l_j <= L < 2 l_j. As L lies in [l_j, W_j], (K1) gives G(L,L;L,L) <= G(l_j,l_j;L,L)^{(L/l_j)^2} <= g_j^{(L/l_j)^2} <= exp(-kappa L^2/D^2). This is (i), because p(L) = G/e^F <= G. The lowest state with C_c = -1 contributes L_1^L e^{-L E_flux(L)} >= e^{-L E_flux(L)} to G(L,L;L,L). This is (ii). QED

**SU(N).** The theorem holds for SU(N), every N >= 2, with 0.93 in place of 0.97. Let G = e^{f|B|} Tr(P T_0^t), P the projection on C_c != 1, so G = (1/N) sum_{k=1}^{N-1} D_k, D_k = e^{f|B|}(Z^0 - Z^{k.ac}). In frame b Z^{k.ac} = Tr T_M^x with 0 <= Z^{k.ac} <= Z^0, and in frame a D_k = sum_chi (1 - cos(2 pi k chi/N)) X_chi, so 0 <= D_k <= 2G.
In (1): if the top level had C_c = e^{2 pi i r/N} != 1, choose k with cos(2 pi k r/N) <= -1/2; then e^{f|B|} Z^{k.ac} <= -L_1^t/2 + (e^F - L_1^t) < 0 if F < log(3/2). In (2) compare T_0 with T_{k.ac} for each k, where D_k(l,l;2l,y) <= 2(e^{2w} - 1), and average over k. The result is (3.2) with 2 sigma^H in place of sigma^H, and (3.3) with 4 sigma_j^{H_j} in place of 2 sigma_j^{H_j}.

**The static potential (PROVED, refereed by referee 9).** Let P_c(x) = half the trace of the product of the links along the closed line through x in direction c. In frame a it is a multiplication operator of norm <= 1, and C_c P_c C_c = -P_c. So with Pi_+- the projections on C_c = +-1, two lines at the distance R in direction a (0 <= R <= L/2, any transverse positions) have in the box L^4
  Z^0 <P_c(x) P_c(y)> = sum over s = +-1 of Tr( Pi_s T_0^{L-R} P_c(x) Pi_{-s} T_0^R P_c(y) ),
and by Hoelder's inequality for Schatten norms each term is at most Z_s^{1-R/L} Z_{-s}^{R/L}, Z_+- = Tr(Pi_+- T_0^L), Z_- = p(L) Z^0. As R/L <= 1 - R/L, for every even L >= D
  **|<P_c(x) P_c(y)>| <= 2 p(L)^{R/L} <= 2 exp(-kappa R L/D^2):** the potential between two static charges, - (1/L) log of this correlation, is at least kappa R/D^2 - (log 2)/L. This holds at every theta (for theta != 0 the mean value is taken with the complex weight).

**Proposition W (area law for Wilson loops, at every theta; PROVED; by referee 9, derived again by me).** Let theta be real, L even and <W(R,T)> the mean of half the trace around a rectangle with side R in direction a and T in direction c in the box L^4. For integers 0 <= R, T <= L/2
  |<W(R,T)>| <= 8^{T/L} p(L)^{RT/L^2}.                                                                                                (W1)
So if Phi(D) <= 1/100 at the angle theta, then in every limit L -> infinity of the states on L^4
  **|<W(R,T)>| <= exp(-kappa R T/D^2) for all rectangles, R, T >= 1.**                                                             (W2)
*Proof.* Take frame c. Let K_g(U,U') be the weight of one time step with temporal links g = (g_x), so T_0 = int dg K_g. Let x, y be two sites of the slice at the distance R in direction a, S(U) the product of the links from x to y, H the space L^2(links of the slice), H_1 = H (x) Mat_2(C) with <A,B> = tr A^*B, and
  (S phi)(U) = S(U) phi(U), from H to H_1;    (T_1 Psi)(U) = int dU' dg K_g(U,U') g_x Psi(U') g_y^{-1} on H_1.
Writing out the kernels one finds Z^0 <W(R,T)> = (1/2) Tr(T_0^{L-T} S^* T_1^T S) and Tr T_1^L = Z^0 <tr P(x) tr P(y)> = 4 Z^0 <P_c(x) P_c(y)>. T_1 is self-adjoint and Hilbert-Schmidt: by 1.4 conj K_g(U',U) = K_{g^{-1}}(U,U'), and A -> g_x A g_y^{-1} is unitary with the inverse given by g^{-1}. And S^*S = tr S(U)^*S(U) = 2, so S S^* <= 2.
Let lambda_m, mu_n be the eigenvalues and |m>, |n> orthonormal eigenvectors of T_0 and T_1, c_mn = |<n|S|m>|^2, so sum_n c_mn = 2 and sum_m c_mn <= 2. Put f(t) = (1/(2 Z^0)) sum_mn c_mn |lambda_m|^{L-t} |mu_n|^t. Then |<W(R,T)>| <= f(T) and f(0) = Tr |T_0|^L/Z^0 = 1, as L is even.
By Hoelder's inequality f(T) <= f(0)^{1-2T/L} f(L/2)^{2T/L} for 0 <= T <= L/2, and by the Cauchy-Schwarz inequality f(L/2) <= (1/(2Z^0)) (2 Z^0)^{1/2} (2 Tr T_1^L)^{1/2} = 2 <P_c(x) P_c(y)>^{1/2}. With the static potential f(L/2) <= 2 sqrt(2) p(L)^{R/(2L)}. This is (W1), and (i) gives (W2). QED
(SU(N): |<W>| <= (N sqrt 3)^{2T/L} p^{RT/L^2}, p the weight of C_c != 1; (W2) is the same with 0.93.)

*Reading.* (a) **At every theta the box condition implies an area law**, with a string tension at least kappa/D^2, in lattice units if D is, in physical units if D is. (b) Turned round: with sigma = lim inf E_flux(L)/L, for every even D
  **Phi(D) >= min( 1/100, 0.026 e^{-sigma D^2} ),**  and the box condition cannot hold for D < 0.98/sqrt(sigma).                                                                    (3.4)
(c) Before referee 9 I used the inequality of Tomboulis and Yaffe (CMP 100 (1985) 313; Kanazawa, arXiv:0808.3442, Theorem 1) for the loops, at theta = 0 only; it is not needed. (For rectangles that wind around the whole torus the bound that I had written was false: at beta = 0 the mean is 1/4.)

*Why no logarithm.* An earlier version had L/(D^2 log(L/D)). It used cubes of side l and transverse sides L at once. Then the error from the higher levels, about (L/l)^2 e^{-l/D}, has to be small, which forces l to be of order log L. In (3.2) the comparison is made between long boxes, W = Hl with H proportional to l, where the higher levels contribute only sigma^H, about e^{-c l^2}: the same order as the flux itself.
(Referee 7 found at the same time an independent proof of a slightly weaker linear bound, Theorem G+ in referee-7.md, 1.3; referee 9 checked it.)

## 4. What positivity gives at theta = 0

### 4.1 Proposition E: which flux sector contains the lowest level (PROVED; refereed by referee 5, the short proof of (a) is the referee's)
X_{chi,M}(B) = Tr(P_chi T_M^{L_a}) = (1/8) sum_k (-1)^{k.chi} Z^{(k,M)} >= 0 is the part of the partition function with electric flux chi and magnetic flux M; E_{chi,M}(theta) is the lowest energy in this sector for a fixed slice.
(a) *Every theta, reflection positivity alone:* **X_{chi,M}(B) <= X_{0,0}(B) on every even box.** So E_{0,0} <= E_{chi,M}: flux does not lower the energy of the untwisted neutral vacuum.
(b) *theta = 0, positive weight:* in every magnetic sector M the lowest level is simple and has no electric flux, E_{0,M}(0) < E_{chi,M}(0) for chi != 0; and E_{0,M}(0) <= E_{chi,M}(theta) for all theta and chi.
(c) E_{chi,M}(theta + 2 pi) = E_{chi+M,M}(theta). So at theta = 2 pi the lowest level of the sector M carries the electric flux chi = M, and at theta = pi the spectra of chi and chi + M are equal.
*Proof.* (a) Fix k_c, k_i and sum over k_b: (1/2) sum_{k_b} (-1)^{k_b chi_b} Z^{(k,M)} is in frame b the trace Tr(P W T^{L_b}), P a spectral projection of C_a, W a product of centre operators for the planes bc and bi, T the transfer operator with magnetic part (ac, ai, ci). Its modulus is at most Tr(P T^{L_b}), the same sum with bc and bi removed from M.
So X_{chi,M} <= X_{(chi_b,0,0),M_1}, M_1 = M without the planes through b. The same step for the axis c gives <= X_{0,0}. (b) The kernel of T_M at theta = 0 is strictly positive and bounded, so the top eigenvalue is simple with a positive eigenfunction (Jentzsch); the C_k map positive functions to positive functions, so its character is trivial.
|K_theta| <= K_0 pointwise gives the last claim. (c) (1.1) for all even L_a, and evenness in theta. QED
So what positivity decides in the box spectrum is the electric flux of the lowest state in a magnetic background (the Witten effect), and that this state is unique. In the sector without magnetic flux theta = 0 is not special for these inequalities.

### 4.2 Theorem C: the box condition needs a fluctuating topological charge (PROVED, refereed)
Let A(D) = -log(Z_pi(D)/Z_0(D)) = -log E_D[(-1)^Q] >= 0; this inequality is the positivity of the weight. By definition Phi_0(D) = Phi_pi(D) + 16 A(D) - A(2D). With Theorem A, for every even D and every beta:
  **Phi_0(D) >= 4.67 - log( 1/E_{2D}[(-1)^Q] ).**                                                                                    (4.1)
So the parity of the charge in the box 2D gives a lower bound on Phi_0(D), at every coupling. If Phi_0(D) <= 1/100 for one even D, then:
- **E_{2D}[(-1)^Q] <= e^{-4.66} = 0.0095**, so the probability that Q is odd in the box 2D lies in [0.495, 0.5];
- the susceptibility satisfies <Q^2>_{2D} >= 0.495, that is chi(2D) >= 0.030/D^4;
- **f(pi) - f(0) >= 0.31/D^4.** (Sum Phi/16^{j+1} over the scales 2^j D: at pi at least 4.67/15, at 0 at most 0.00066.)
- for the angle pi/2: |E_{2D} cos(pi Q/2)| <= 0.7105 and f(pi/2) - f(0) >= 0.021/D^4. (Positive definiteness: (E cos(pi Q/2))^2 <= (1 + E(-1)^Q)/2; then sum over the scales as for theta = pi.)

In words: as long as topology is not completely random at size 2D, the box condition cannot hold at size D. For U(1) without monopoles f does not depend on theta, so the last line fails; and at weak coupling the flux through the torus is concentrated at 0, so the first line fails too.
For a proof by renormalisation: the difference between theta = 0 and theta = pi is of the order of the weight of block fields with odd charge. Estimates of Z(D), Z(2D) with errors larger than this difference cannot give Phi_0(D) < 4.6.
GUIDE: with chi = 0.0519 sigma^2, b_2 = -0.0315, b_4 = 0.00058 for SU(2) (Bonanno, Bonati, D'Elia 2026, statement read by my agent) f(pi) - f(0) is about 0.19 sigma^2, and the first line needs 2D >= about 2.2/sqrt(sigma), that is D >= 1.1/sqrt(sigma). The box condition itself is expected near D = 3.2/sqrt(sigma) (run-e).
*Warnings.* (i) This is a necessary condition only; section 6 shows that no converse holds. (ii) With the Wilson action the geometric charge has lattice-size defects ("dislocations"; Pugh-Teper 1989, Goeckeler et al. 1989, not rigorous) that are expected to dominate at large beta. Then Theorem C is true for a reason that has nothing to do with
the continuum. In the family (2.2), with alpha large and b fixed in physical units, the charge of the block field V should not have this defect, and Theorem C should then be a statement about the theory at resolution b (ARGUED; with several paths for each link this is not the Wilson theory, see 2.4).

**Proposition D (PROVED by referee 1, section 8 of the report; checked by referee 2).** For every beta >= 0, f(theta) > f(0) for theta not in 2 pi Z. The proof changes Q by one inside blocks; the bound depends on the cutoff.

### 4.3 Proposition S: the susceptibility and the pseudoscalar channel (PROVED, refereed by referee 6)
Let q_h be the charge density, or any bounded real gauge-invariant function of the links of one hypercube that is odd under all its reflections. B a box with even sides, |B_3| its number of spatial sites, S_t the sum of q_h over the time layer [t,t+1], C(t) = <S_0 S_t>/|B_3|, theta = 0, Wilson weight.
**Proposition S.** (i) C(t) <= 0 for t != 0. (ii) sum_t C(t) = <Q^2>/|B| =: chi >= 0. (iii) C(0) <= <q_h^2>. So sum_{t != 0} |C(t)| = C(0) - chi and 0 <= chi <= <q_h^2> (<= 1/4 for the charge). For infinite time extent write C(t) = - int e^{-E(t-1)} dr(E), t >= 1, r >= 0. Then int dr(E)/(1 - e^{-E}) = (C(0) - chi)/2,
so r([0,eps]) <= eps <q_h^2>/2: light states couple to the charge density with a weight that vanishes at least linearly in their energy.
*Proof.* Let A be the operator with the kernel (weight of one time step) x S_0. The reflection that turns the layer 0 into the layer t maps S_0 to -S_t, so the operator of the layer t is -A^*, and C(t)|B_3| = - Tr(A T^{t-1} A^* T^{L-t-1})/Tr T^L <= 0, as T >= 0 (Osterwalder-Seiler). (ii) Translation invariance: sum_t <S_0 S_t> = <S_0 Q> = <Q^2>/L.
(iii) Write S_0 as a sum over the layers of a spatial direction; the part of S_0 in one layer is odd under the reflection of this layer, so by (i) for this direction the products of different layers have mean <= 0. Do this for the three directions. QED
At theta != 0 the operator of a layer is still anti-self-adjoint, so (i) holds for odd t (then only T^2 >= 0 is used). The sum rule sum_t <S_0 S_t>_theta = <Q^2>_theta/L stays true, but its sign is lost: <Q^2>_theta = -Z''/Z, Z is even, smooth and 2 pi-periodic, Z''(0) < 0, and Z'' has integral 0 over a period; so in every box where Q is not 0 almost surely there is a theta in (0,pi] with <Q^2>_theta < 0.
In the continuum limit C(0) is a divergent contact term (GUIDE), so (iii) is not a bound at a fixed physical scale. (The sign of (i) and the role of the contact term: Seiler, Stamatescu 1987; Seiler, hep-th/0111125.)

### 4.4 Theorem B: almost every vacuum is reflection invariant (PROVED, refereed twice; KNOWN in abstract form)
Let mu be a probability measure on the fields of the infinite lattice, invariant under the time shift tau, and reflection positive for the site plane x_4 = 0 with reflection r. Then for every tau-invariant event A, mu(A \ rA) = 0. So almost every tau-ergodic component of mu is r-invariant; and almost every one is itself reflection positive.
*Proof.* Reflection positivity int F conj(F o r) dmu >= 0, for bounded F of the half space, makes this form Hermitian; with one argument 1 this gives mu o r = mu on half-space functions, and by a shift on all functions. So F -> F o r is isometric in L^2 and positivity extends to all half-space measurable F in L^2. An invariant A is, up to null sets, half-space
measurable: approximate it by local functions and shift them. rA is again invariant (r tau r = tau^{-1}). F = 1_A - 1_{rA} satisfies F o r = -F, so 0 <= -int F^2. For the last claim use 1_A F in place of F: int 1_A F conj(F o r) dmu >= 0 for all invariant A, for a countable dense set of F. QED
Credit: K.-H. Neeb, G. Olafsson (arXiv:1312.6161, Prop. on reduction; arXiv:1802.09037, Prop. 4.2.6): fixed vectors of the time translations are fixed by the reflection. The translation to components is mine; I found nobody who applies it to parity. It is a clean lattice form of the Vafa-Witten statement: **no vacuum that occurs in a limit of even tori at theta = 0 breaks
a site reflection.** It says nothing about equilibrium states that do not occur in such a limit. At theta = pi there is no measure, and the two expected vacua are exchanged by the reflection.

### 4.5 Coexistence that a perturbation can remove, and coexistence that it cannot (PROVED, refereed by referee 6; (i) is textbook convexity)
Let A_1 be the separable Banach space (sup norm) of real continuous gauge-invariant functions G of the links of one hypercube that are invariant under the symmetries of the hypercube, and consider the weights e^{-beta S + sum_h G_h}, with w_theta as before. 1.4 holds for all of them.
(i) theta = 0. The pressure p(G) = lim |B|^{-1} log Z is convex in G, because the weight is positive, and |p(G) - p(G')| <= ||G - G'||. By Mazur's theorem p is differentiable on a dense G_delta set of G, and there all translation-invariant equilibrium states mu give the same mean to every F_h, F in A_1 (each is tangent to p: p(G+F) >= p(G) + mu(F_h), the variational principle). It is not shown that G = 0, the Wilson weight itself, belongs to the dense set.
So a coexistence of vacua that differ in the mean of such a function is removed by an arbitrarily small perturbation. On a line G = eps G_1 the same holds for G_1 and all but countably many eps.
(ii) theta = pi. For every G in A_1 Theorem A holds with the same constant: its proof uses 1.4, (1.1), evenness, the symmetry in the axes and Lemma 2; G is real, gauge invariant (centre included) and invariant under the symmetries of the hypercube, so the first four are unchanged, and in Lemma 2 z only gets the positive factor e^{G_h} under the integral. So the failure at pi cannot be removed by a perturbation of this kind.
Positivity does not exclude coexistence as such: accidental coexistence occurs for positive one-plaquette weights in four dimensions (van Enter, Shlosman, cond-mat/0306362; for SU(2) with constants the record's Theorem TWIN), and topological order (type Dc) is not expected to be a coexistence that local functions can see.
So a proof of the box condition at theta = 0 must also avoid the accidental points: it must use the exact weight, or hold for almost all couplings only.
Credit: Israel, Convexity in the Theory of Lattice Gases, 1979; Gallavotti, Miracle-Sole (see van Enter, Miekisz, arXiv:2009.02586); (ii) is the lattice form of the robustness of the anomaly (Cordova et al., arXiv:1905.13361, section 2.2).

## 5. What positivity does not buy: examples where the gap does not see theta

### 5.1 Theorem M: an exactly solvable companion (PROVED, refereed; on untwisted boxes the point "alpha = 0" of Seiberg, Phys. Lett. B 148 (1984) 456; the twists are new)
Add to the Wilson theory one variable kappa_c in R/Z, uniformly distributed, on every 3-cell c (kappa changes sign with the orientation), and use the weight e^{-beta S_z} prod_h w_theta(cs_h(U) + (d kappa)_h), where (d kappa)_h is the signed sum of the kappa_c over the boundary of h.
This theory has a positive weight at theta = 0, and at every theta it satisfies (Q1)-(Q3) with cs_h replaced by cs_h + (d kappa)_h, hence (1.1), 1.4, Lemma 2, Theorems A and T. (Lemma 3 does not hold for it.)

**Theorem M.** Let c_n(theta) = int_{-1/2}^{1/2} e^{i theta x - 2 pi i n x} dx = sin(theta/2 - pi n)/(theta/2 - pi n). Then for every box B and twist e
  Z_theta^e(B) = Z_W^e(B) sum_{n in Z} (-1)^{n Pf(e)} c_n(theta)^{|B|},   Z_W the Wilson theory at theta = 0,                          (5.1)
and on untwisted boxes every function of the links has the same expectation value for all theta.
*Proof.* (d kappa) is uniformly distributed on the set of y in (R/Z)^{|B|} with sum_h y_h = 0, because d maps onto this group. So the integral over kappa is the |B|-fold convolution of w_theta at the point sum_h cs_h = Pf(e)/2, a continuous function with absolutely convergent Fourier series sum_n c_n^{|B|} e^{2 pi i n x}. It does not depend on U. QED

*At theta = pi:* c_0 = c_1 = 2/pi and the other |c_n| are at most 2/(3 pi). So Z_pi^e = Z_W^e (2/pi)^{|B|} (1 + (-1)^{Pf(e)} + O(3^{-|B|})), Phi_pi(D) = Phi_W(D) + 15 log 2 + O(3^{-D^4}). There are two vacua, n = 0 and n = 1, exchanged by reflections (the mean of sin(2 pi (cs + d kappa)_h) is 2i/3 and -2i/3), and in each of them the links have exactly the law of the
Wilson theory at theta = 0. So the gap above each vacuum at theta = pi equals the gap of the Wilson theory, whatever it is, and at small beta all this is a theorem with a positive gap. If the Wilson theory has type C, vacuum 0 has type C and vacuum 1 type O.
What M shows: with reflection positivity, the centre symmetry and (1.1) all in place, neither the gap nor the string tension need depend on theta; the second vacuum at pi comes from the exact degeneracy c_0 = c_1. For 0 < |theta| < pi the weight is complex and still c_0 is the only largest coefficient, so the second vacuum n = 1 does not appear: positivity is sufficient, not necessary, to exclude this degeneracy.
What M does not show: that a proof of the gap can do without positivity, because the marginal law of the links is the positive Wilson law at every theta.

*Odd sides (PROVED, refereed by referee 10).* Replace w_theta by w~_theta(x) = sum_n g(n - theta/2 pi) e^{2 pi i n x}, g a Gaussian. By Poisson summation w~_theta(x) = sum_m g^(x+m) e^{i theta (x+m)} with g^ > 0, so w~_0 > 0, |w~_theta| <= w~_0, (W1) and (W2) hold, and (5.1) holds for all sides with c~_n = g(n - theta/2 pi) > 0.
Now the transfer operator of a single time step is >= 0 at every theta: the sum over the kappa of the time-like 3-cells makes n constant in a layer, so it is sum_n c~_n^{|B_3|} D_n^* (T_W x |1><1|) D_n with unitary multiplication operators D_n = exp(2 pi i n (CS + sum_c kappa_c)) and T_W >= 0.
At theta = pi c~_n = c~_{1-n}, so with s(V) = sum_{n >= 1} c~_n^V: Phi_pi(D) = Phi_W(D) + 15 log 2 + 16 log s(D^4) - log s(16 D^4) >= 15 log 2 = 10.4 for every D >= 2, odd D included, and every beta. (On a side of length 1 opposite faces of a cube coincide and Lemma 1 does not define the charge.)

*A variant with a complex weight of the links (ARGUED).* Give the kappa_c the density 1 + a cos(2 pi kappa_c), 0 < a < 1. Then Z is a sum over n: {hypercubes} -> Z of regions of constant n separated by walls of weight (a/2)^{|wall|} times a phase exp(2 pi i n CS) that depends on the links of the wall. At theta = pi the regions n = 0 and n = 1 have equal weight by symmetry.
For small a and beta the complex form of Pirogov-Sinai theory (Borgs, Imbrie, CMP 123 (1989) 305) should give exactly two phases, of type C and O, each with exponential decay. So a four-dimensional SU(2) model with a genuinely complex law of the links should satisfy the condition of section 7 with m = 2. I have not written out the expansion.

### 5.2 Theorem W': the Wilson theory itself on R^2 x (thin twisted torus), at every theta (PROVED, given Lemma W3 of the record; refereed)
Setting of record/library/opus56-free-b.md section 8 (at theta = 0 in substance T. Misumi, arXiv:2612.00849): lattice (Z/n)^2 x (Z/x) x (Z/y), n >= 2 fixed, twist e_12 = 1 in the thin plane, now with the weight of section 1 at angle theta, x and y even and >= 4. T_y is the transfer operator in direction 3, C flips the direction-4 links at x_4 = 0,
H_+ and H_- are the spaces C = +1, -1 (electric flux 0 or 1 along direction 4), omega_n = 2 arcsinh(sin(pi/2n)), t = tanh(beta n^2).

**Theorem W'.** For every eps in (0,1) there is beta_0(n,eps) such that for beta >= beta_0, **every real theta**, every even y >= 4 and both signs: the largest eigenvalue mu_+-(y;theta) of T_y^2 on H_+- is simple, and the rest of the spectrum there is at most e^{-2(1-eps) omega_n} mu_+-(y;theta).
- At theta = 0: mu_-(y) <= t^{2y} mu_+(y): the flux energy grows at least linearly (string tension > 0).
- At theta = pi: the spectra of T_y^2 on H_+ and H_- are equal, with multiplicities, for every even y: the string tension is exactly 0.

*Proof.* G_+-(x,y) = (Z_theta^{12} +- Z_theta^{12,34})/2 = Tr(T_y^x on H_+-) = sum_i mu_i(y)^{x/2} is symmetric in (x,y): exchange axes 3 and 4 and use evenness in theta. Write x = 2X, y = 2Y, f = log G, e(Y) = log mu_0(Y), s(X;Y) = sum_{i>=1} (mu_i/mu_0)^X, a(X;Y) = 2f(X,Y) - f(2X,Y).
(i) *One box.* By Lemma 3, |Z_theta^{12} - Z_0^{12}| <= 2e^{-s_0 beta}, and |Z_theta^{12,34}| <= Z_0^{12,34} by (W3). The second twist leaves no zero of the action, so Z_0^{12,34} = o(Z_0^{12}) by Lemma W3 of the record; and Z_0^{12} is bounded below by a power of 1/beta. So at each fixed box log G_+-(theta) = log G_+(theta=0) + o(1), uniformly in theta, and Lemma W3
gives s(X;Y) -> s_oo(X;Y) = prod (1 - e^{-2X omega})^{-2} - 1, the product over the 3n^2 2Y tree-level frequencies omega >= omega_n. This is where U(1) fails: it has flat directions there.
(ii) *Doubling.* Lemma W1 of the record uses only the symmetry of f and 0 <= mu_i/mu_0 <= 1: if s_0 = s(D;2D) <= 1/40 then 18 s(2^k D;2^{k+1} D) <= (18 s_0)^{2^k}. (G_+- > 0 at one box makes the operators nonzero, hence G_+- > 0 at all boxes, by symmetry.)
(iii) *All base sides.* Lemma W2 of the record uses in addition that l = inf e(Y)/Y is finite. There this came from positivity of the weight; here it follows from (ii): with D_k = 2^k D and s_k = s(D_k;2D_k), 4f(D_k,2D_k) - f(2D_k,4D_k) = 2a(D_k;2D_k) + a(2D_k;2D_k) <= 4 log(1+s_k) + 2 log(1+s_k^2) is bounded, so f(D_k,2D_k) >= -const D_k^2 and
limsup e(X)/X > -infinity, while f(X,Y) >= Y e(X) gives e(Y)/Y >= limsup e(X)/X for all Y. The rest of the proof of Lemma W2 is unchanged: for Y >= 2D, mu_1(Y)/mu_0(Y) <= (18 s_0)^{1/D}. Choose D with s_oo(D;2D) < 1/40 and (18 s_oo(D;2D))^{1/D} < e^{-2(1-eps) omega_n}; for the finitely many Y < 2D use mu_1/mu_0 <= s(X;Y)^{1/X} with one large X. All limits are uniform in theta.
(iv) theta = 0: Lemma Z of the record (average over sign changes on the base links; it needs the positive weight). theta = pi: Z_pi^{12,34}(x,y) = 0 by Step 1 of Theorem A, so Tr(C T_y^x) = 0 for all even x, which gives equal spectra. QED

So in this geometry the same lower bound for the gap holds at every theta, with a genuinely complex weight: here a proof of a gap does work without positivity. Comparing theta = 0 with theta = pi, positivity goes with the string tension and the unique lowest state. 
Credit: in semiclassical form this is known: Tanizaki, Unsal, arXiv:2201.06166, sections 2.3, 2.4 (tension proportional to cos(theta/2) for N = 2, zero at pi by the anomaly; a Wilson line is the wall between the two vacua); Yamazaki, Yonekura, arXiv:1704.05852, section 5.2; Garcia Perez et al., hep-lat/9302007 (half-instantons and flux energies). New is the proof for theta != 0.
Limits of the example: the gap is a tree-level effect of the twist, so nothing follows for a non-perturbative gap; the zero of the tension at pi concerns the two-dimensional theory and does not say that the four-dimensional tension vanishes (in Theorem M it does not); no infinite-volume state at theta != 0 is constructed; and n is fixed while beta grows, so it is not a fixed physical size. (The record's Theorem S has the version uniform in the cutoff at theta = 0, given the November construction;
I did not extend it to theta != 0, because of the dislocations of the bare charge.)
In a third geometry, R^3 x (small circle) with a centre-stabilising potential, the gap is expected to depend on theta in size but not in existence: semiclassically it is about (Lambda L)^{5/6} |cos(theta/2)|^{1/2}, and at theta = pi about (Lambda L)^{8/3}, with a two-fold degenerate vacuum (Unsal, arXiv:1201.6426; physics argument). So "the gap is the same at 0 and pi" is not a general law.

## 6. Positivity with the other soft facts (details: work/notes/adversaries.md; refereed for the statements below)

6.1 **Blindness (PROVED).** Multiply the theory by a decoupled reflection positive factor X without centre charge. Then Phi = Phi_SU2 + Phi_X, and all ratios Z_theta^e(D)/Z_0^0(D) and f(theta) - f(0) are unchanged. Take X = the critical 4D Ising model (massless, one phase; Aizenman, Duminil-Copin 2021). So no property of these ratios, however quantitative,
implies the box condition or a gap. In particular Theorem C has no converse, and "theta is visible" (the difference between SU(2) and U(1) named in the brief) cannot be the missing point by itself.
6.2 **A photon with SU(2) links (PROVED given Froehlich-Spencer 1982 for the Villain action).** Links U, unit vectors phi_x, P_x = (1 + phi_x.sigma)/2, weight prod_p V(arg tr(P U P U P U^+ P U^+)) prod_l exp(-kappa(1 - <phi_x, Ad(U) phi_y>)), V the Villain function at large beta' (weak coupling). In the gauge phi = sigma_3 this is Villain U(1) times independent variables.
It has a positive weight, reflection positivity, SU(2) links, exact centre symmetry with all twists, visible theta, plaquettes near 1 at the lattice scale, and a massless photon in the sense of Froehlich-Spencer: a correlation of two plaquettes that is not summable (in the limit state with free boundary conditions).
6.3 The notes also contain: a finite-range model of links only with a photon (reflection positive in two of four directions; its normalisation was corrected by referee 3); a model with a gap and Z_2 topological order, where Phi -> 15 log 8; and a table of theories against properties.
6.4 *Conclusion.* Positive weight + reflection positivity + SU(2) links and centre symmetry + visible theta + weak coupling at short distance is not enough, neither for the box condition nor for a gap in one phase. With the one-plaquette form added, the box condition still fails for a steep plaquette weight (record, Theorem TWIN).
For a *gap in one phase* of a one-plaquette SU(2) theory I know no counterexample theorem, only expected critical end points. So what positivity would have to be combined with is quantitative information about the SU(2) measure at the scale of the box; in a proof by block fields it has to enter at that scale (2.4). I found no soft property that can take its place.
6.5 In two dimensions the situation is different, and it shows what a combination can look like: O(3) at theta = pi is expected to be massless, so there positivity is needed for the gap itself. Indeed the 2026 proofs for O(n), O(4), O(3) use it from the first estimate on: stiffness = contact term minus a variance >= 0, FKG and Ginibre inequalities, random clusters
(literature.md (g)). What they combine it with is a continuous non-commuting symmetry. In 4D the centre symmetry is discrete, there is no infinitesimal twist, and a stiffness of this kind is a local quantity without information. The 4D analogue has been tried many times in the record without success, and I did not find a new way in.

## 7. The better question: allow a fixed number of levels

### 7.1 Why
The box condition asks for one level. Positivity, or another item that theta = pi does not share (2.5), cannot be avoided for it, because it has to exclude the coexistence found at theta = pi. The mass gap does not need this: it needs a gap above each vacuum. At theta = pi one expects exactly this, two vacua, each with a gap (numerical, indirect; literature.md (f)).
So a condition that allows a few levels passes the test, need not use positivity, and is weaker than Phi <= 1/100. It is in the drafts already:

**Theorem FL (run-e 4.3; from run 2456 of the record; PROVED there with a compactness argument, refereed there; re-derived by referees 3 and 4, no gap found).** For m >= 1 there are N_m, eta_m > 0: if on one box n x (2n)^3 with n >= N_m the weights w_i of the levels satisfy e_{m+1}(w) <= eta_m (all but a small part of Z in m levels), then on all boxes of bounded shape with shortest side >= C' n at most m
levels lie below an energy of order 1/n. Its Corollary C: if this test holds at one physical size, for arbitrarily large periods and arbitrarily fine spacings of the public construction, then every vacuum sector of the continuum limit has a gap.
**Remark FL-theta (PROVED given FL; checked by referees 3 and 4).** The proof uses only the symmetry of Z, traces of powers and f finite. By 1.4 and Lemma 2 it holds for Z_theta at every real theta (n even, n >= 2N_m, T^2 in place of T). At theta = pi it can hold only with m >= 2.

**Counting only levels without electric flux.** run-e, Corollary N: it is enough to test the levels without electric flux, on the same box. Its proof uses the strictly positive kernel, so it is a use of positivity, and I have no proof of it at theta = pi. Without positivity one can still do this, at the price of a shorter time:
**Remark N' (PROVED, refereed by referee 10).** Let theta be real, k >= 1, m = 16k + 8, n >= 2N_m even, and let tau <= n/(1 + log_2(8(k+1)/eta_m)) be even. If on the box (2n)^3 without flux the levels lambda_{0,1} >= lambda_{0,2} >= ... that carry no electric flux satisfy sum_{j>k} lambda_{0,j}^tau <= lambda_{0,1}^tau, then the test of Theorem FL holds with this m on the box n x (2n)^3.
*Proof.* Normalise lambda_{0,1} = 1. By Proposition E (a), for every electric flux chi and every even t, sum_j lambda_{chi,j}^t <= sum_j lambda_{0,j}^t. So all lambda_{chi,j} <= 1 (t -> infinity) and sum_j lambda_{chi,j}^tau <= k + 1. So lambda_{chi,j}^tau <= 1/2 for j >= 2k + 2,
and with s = tau/n sum_{j >= 2k+2} lambda_{chi,j}^n <= 2^{-(1-s)/s} (k+1). Over the eight chi all but at most 8(k+1) 2^{-(1/s-1)} <= eta_m of the weight at time n lies in 8(2k+1) = m levels. QED
Also, Theorem FL applies to log Theta^- and log Theta^+ in place of log Z (they are symmetric traces of powers), at every theta. With the integers of Theorem F below Theta^+ counts 8c + o + d levels and Theta^- counts c + 8o + d, so at theta = pi, with one copy each of C and O, this form needs m >= 9.

What was missing: what the levels are, and what is left for positivity. The next statements answer both.

### 7.2 Theorem F: the structure of theories with finitely many light levels
lambda_1(B) >= lambda_2(B) >= ... are the square roots of the eigenvalues of T_0^2 on the spatial box B, c(B) = log lambda_1(B)/|B|, and f = f(theta) as in 1.5, so that Z_theta is about e^{-fV} and c(B) >= -f. lambda_j(B;M): the same for T_M^2.

**(FL_m)** For each R_0, uniformly over spatial boxes B with shortest side L and longest side <= R_0 L, as L -> infinity: (a) L |B| (c(B) + f) -> 0;   (b) sum_{j>m} (lambda_j(B)/lambda_1(B))^L -> 0.
By Theorem FL this follows from its test on one box ((b) is its part (ii); for (a) see step (7) of its proof: 0 <= L^4 (c(L,L,L) + f) <= C e^{-cL/n}, and c(B) does not increase when a side grows). *Along a sequence* of theories (beta_i, theta_i) and scales nu_i -> infinity: (a) and (b) for every sequence of slices B_i with B_i/nu_i convergent in (0,infinity)^3,
f = f(beta_i,theta_i). By Theorem FL this holds if the i-th theory satisfies the test at some n_i with n_i/nu_i -> 0, because the constants in FL depend on m and R_0 only.

Patterns: C(e) = 1, O(e) = (-1)^{Pf(e)}, Dc(e) = 8 delta_{e,0}.

**Theorem F (PROVED; refereed, and brought to this form, by referee 4).** Let beta and theta be fixed and let (FL_m) hold for some m. There are integers c, o, d >= 0 with 1 <= c + o + 8d <= m such that for every R_0 there are C, gamma > 0 with

  | Z_theta^e(L) e^{f|L|} - n(e) | <= C e^{-gamma L_min},     n(e) = c + o (-1)^{Pf(e)} + 8 d delta_{e,0},                               (7.1)

for all 64 classes e and all boxes L with even sides, shortest side L_min and longest side <= R_0 L_min. And there is g_0 > 0 such that on all large slices of bounded shape every level of every T_M lies at least g_0 above the lowest level of T_0, except c + o + 8d levels for M = 0 and c + o levels for each M != 0.

**Theorem F' (sequences; the same proof).** Let (FL_m) hold along a sequence (beta_i, theta_i, nu_i), and let L^{(i)} be boxes with even sides and L^{(i)}/nu_i -> l in (0,infinity)^4. After passing to a subsequence there are finitely many numbers 0 = g_0 < g_1 < ..., and integers c_g, o_g, d_g >= 0 with sum_g (c_g + o_g + 8 d_g) <= m
and c_0 + o_0 + d_0 >= 1, all independent of l, such that for all 64 classes e, with V = l_1 l_2 l_3 l_4,

  Z^e(L^{(i)}) exp(f |L^{(i)}|)  ->  sum_g e^{-gV} [ c_g C(e) + o_g O(e) + d_g Dc(e) ].                                                (7.2)

So the light levels are counted by copies of the three patterns, and there is nothing else. Exponents g > 0 occur near a first-order transition, when the volume times the difference of the free energy densities stays bounded; in one fixed theory they cannot occur.
*On the word "vacuum".* The theorem is about numbers of light levels on tori. In the physical picture a copy of C or O is a vacuum with unbroken centre symmetry and a copy of Dc (8 levels) is one vacuum with Z_2 topological order, but this identification is not part of the theorem. Example (referee 4): SU(2) at small beta and theta = 0 times a decoupled Z_2 gauge theory in its deconfined phase has (c,o,d) = (8,0,0), and one infinite-volume state.
*What the proof uses.* The exchange of the four axes, tori with sheared periods, and integers. Neither (1.1) nor the class formula (Q2) enters.

Consequences:
- **(F1) At most seven light levels: confinement, at every theta, without positivity.** If m <= 7 then d = 0: Z^e/Z^0 -> 1 for the 36 classes with Pf(e) = 0 and -> (c-o)/(c+o) for the 28 classes with Pf(e) = 1. The light levels without magnetic flux carry no electric flux, and the energy of an electric flux grows at least linearly with the side of the box, with constants that do not depend on the cutoff (Proposition K, 7.5).
- **(F2) theta = 0:** Z_0^e >= 0 gives c >= o. The positivity of the 64 twisted partition functions says no more. The positivity of the weight says more: no vacuum is of type O (Proposition V, 7.4).
- **(F3) theta = pi:** Z_pi^e = 0 for Pf(e) = 1 gives c = o. So the number of light levels is even, and one light level on all large tori, (FL_1), is impossible. If m <= 7 there are at least two light levels, equally many of type C and O, and for m = 2 exactly one of each. For m >= 8 one gapped vacuum with topological order (Dc) is possible.
  Not proved: that the levels C and O belong to two different states of the infinite system, that is, that a local function that is odd under reflections has a nonzero mean in them.
- (F4) theta -> theta + 2 pi exchanges c and o; f and the spectra of T_0^2 are the same at both angles.
- *Reading off the integers.* With A_2, A_4 the averages of Z^e over the 35 classes e != 0 with Pf(e) = 0 and the 28 classes with Pf(e) = 1: (A_2 + A_4)/2, (A_2 - A_4)/2, (Z^0 - A_2)/8, multiplied by e^{f|L|}, tend to c, o, d. In every finite box the second is <= the first at theta = 0 and equal to it at theta = pi.

*Credit.* In physics: 't Hooft, Nucl. Phys. B 153 (1979) 141 and B 190 (1981) 455; a sum over gapped vacua of these three types is in Vafa, Witten, hep-th/9408074, eqs. (5.32), (5.38); Aharony, Seiberg, Tachikawa, arXiv:1305.0318; Nguyen, Tanizaki, Unsal, arXiv:2306.02485; for (F3) Gaiotto et al., arXiv:1703.00501 and Cordova, Ohmori, arXiv:1910.04962.
The untwisted part (integers times e^{-fV}, exponentials of V near a transition) is the finite-size theory of first-order transitions, there from contour expansions (Borgs, Kotecky, J. Stat. Phys. 61 (1990) 79; Borgs, Imbrie, CMP 145 (1992) 235). New as far as my searches go: the lattice theorem from finitely many levels, at every real theta, with no gap above one vacuum and no field theory assumed; the use of sheared tori in part (5) and (6) of the proof (the identity behind it is that of the lens spaces L(q,p) and L(q,p^{-1})).

### 7.3 Proof of Theorems F and F'
Parts (1) to (8) prove (7.2); parts (9) to (11) treat one fixed theory.

**(1) Scales and bounds.** Choose integers n_i -> infinity whose 2-adic valuation tends to infinity and with L^{(i)}/n_i -> l' (round nu_i down to a multiple of 2^{m_i} with m_i -> infinity slowly; then l' = l). Q = positive dyadic rationals. For x in Q^4 the box n_i x has even integer sides for large i.
Put G_i^e(x) = Z^e(n_i x) exp(f n_i^4 V(x)). I drop the index i of n_i.
In frame 1, with time t = x_1 and B = (x_2,x_3,x_4), (a) gives G_i^0(t;B) = (1+o(1)) sum_j X_j^t with X_j = (lambda_j(nB)/lambda_1(nB))^n in [0,1]. If t is the longest side, (b) gives G_i^0 <= m + o(1). By symmetry **G_i^0(x) <= m + o(1) for every x in Q^4.** Hence in every frame and for every t in Q: sum_j X_j^t <= m + o(1).
So (m+1) X_{m+1}^t <= m + o(1) for every t; with t -> 0 this gives X_{m+1} -> 0, and sum_{j>m} X_j^t <= X_{m+1}^{t/2} sum_j X_j^{t/2} -> 0. So for every t > 0 only j <= m matter.
Sector M: with Y_j = (lambda_j(nB;M)/lambda_1(nB))^n, sum_j Y_j^t = (1+o(1)) G_i^{(0,M)}(t;B) <= (1+o(1)) G_i^0(t;B) by (R), for every t. So again only j <= m matter, and Y_1 <= 1 (time to infinity in (R)).
By a diagonal choice pass to a subsequence along which, for all B in Q^3, all frames, all M, all j <= m, X_j(B) and Y_j(B;M) converge and the characters chi_j of the C_k on the corresponding joint eigenvectors (of T_M^2, the C_k and the shift S_2 of part (5)) are constant. So all limits G^e(x), x in Q^4, exist, and

  G^0(t;B) = sum_{j <= k(B)} e^{-t eps_j(B)},  0 = eps_1 <= eps_2 <= ...;   G^{(k,M)}(t;B) = sum_{j <= m} chi_j(k) Y_j(B;M)^t,  0 <= Y_j <= 1.          (7.3)

Here k(B) <= m is the number of j with lim X_j > 0. In every variable x_b, the function G^e is a signed sum of at most m exponentials z^{x_b}, z in [0,1] (use frame b).

**(2) The rank is constant.** Fix x_3, x_4 and write F(s,t) = G^0(t,s,x_3,x_4), eps_j(s), k(s). By symmetry F(s,t) = F(t,s). F does not increase in s or t, and k(s) = lim_{t->0} F(s,t). So k(s) does not increase. If k(s_1) < q <= m, then k(s) < q for all s >= s_1, and the elementary symmetric function
e_q((e^{-t eps_j(s)})_j), a polynomial in F(s,t), F(s,2t), ..., F(s,qt), vanishes for s >= s_1. For fixed t it is a finite sum of exponentials in s, so it vanishes for all s in Q, and k(s) < q for all s. So k is constant in every variable.

**(3) The volume law.** Claim: eps_j(s) = gamma_j s. *Proof.* k - F(1,t) = sum_j (1 - e^{-eps_j(t)}) = sum_j (1 - e^{-t eps_j(1)}) <= t sigma, sigma = sum_j eps_j(1). So eps_j(t) <= 2 sigma t for small t.
Suppose eps_j(s) = gamma_j s for j <= i (true for i = 1, gamma_1 = 0) and i < k. Let F_i(s,t) = F(s,t) - sum_{j<=i} e^{-gamma_j s t} = sum_{j>i} e^{-t eps_j(s)} = sum_{j>i} e^{-s eps_j(t)}. For fixed t, log F_i is convex in s (Hoelder). So eps_{i+1}(s) = - lim_{t -> infinity} (1/t) log F_i(s,t) is concave in s, it is >= 0
and tends to 0 for s -> 0. So eps_{i+1}(s)/s does not increase; let alpha and beta be its limits for s -> 0 and s -> infinity (alpha <= 2 sigma). For u in Q and t = 2^{-r} -> 0 look at F_i(u/t, t). With the first form it lies between exp(-t eps_{i+1}(u/t)) and (k-i) times this, and t eps_{i+1}(u/t) -> u beta.
With the second form it lies between exp(-(u/t) eps_{i+1}(t)) and (k-i) times this, and (u/t) eps_{i+1}(t) -> u alpha. So u |alpha - beta| <= log(k-i) for all u, alpha = beta, and eps_{i+1}(s) = alpha s. Induction on i.
So eps_j(B) is homogeneous of degree one in each of its three sides (by symmetry), eps_j(B) = g_j |B|, and **G^0(x) = sum_{j<=k} e^{-g_j V(x)}.** From now on g runs over the distinct values among the g_j.

**(4) Twists.** Claim: G^e(x) = sum_g n_g(e) e^{-g V(x)} for all e, with integers n_g(e) that do not depend on x; and in every frame, for every M, exactly n_g(0,M) >= 0 of the Y_j(B;M) are equal to e^{-g|B|}, the others are 0. So with P_{g,M} = the span of the corresponding levels (it carries the characters chi_j),
n_g(k,M) = sum_{j in (g,M)} chi_j(k) = "Tr C_k on P_{g,M}".
*Proof.* If e = (k,0) in some frame, then X_j = e^{-g_j|B|} and G^e = sum_g n_g(e;B) e^{-g t|B|} with integers |n_g| <= m. For t -> infinity this tends to n_0(e;B), uniformly for B in compact sets. For fixed t it is continuous in each side of B (it is a sum of at most m exponentials in that side, by (7.3)).
So n_0(e;B) has a continuous extension in each side and is an integer on a dense set: it is constant. Subtract it, multiply by e^{g_1 t|B|}, and go on.
If in frame a the class (0,M) is purely electric in another frame, we know G^{(0,M)} = sum_g n_g(M) e^{-gt|B|} = sum_j Y_j^t for all t, so the Y_j are as claimed, and G^{(k,M)} is as claimed for all k (constancy as before). In frame a this covers all M except the triangle {bc,ci,bi}.
The triangle has, in frame b, k = {bc,bi} and magnetic part {ci}: covered. So G^{(0,M)} is known for the triangle too, and then G^{(k,M)} for all k. QED
Permutations of the axes: G^{pi e}(pi x) = G^e(x) (evenness in theta for the odd ones), so n_g(pi e) = n_g(e).

**(5) Sheared tori.** For the period lattice Lam = <v_1 = L_1 e_1 + s e_2, v_2 = L_2 e_2, v_3 = L_3 e_3, v_4 = L_4 e_4> the class e is given by its values e(v_i,v_j). In frame 1 put the twist M on the plaquettes (2,c) at x_2 = 1/2, x_c = 1/2. Let sigma be the shift of the links of the slice by one step in direction 2, followed by the factor -1 on the links of direction c at x_2 = 1
that cross x_c = 1/2, for every c with M_{2c} = 1. These flips bring the twisted plaquettes (2,c) back from x_2 = 3/2 to x_2 = 1/2. The weight, the charges included, does not change under U -> zeta U, z -> z + d zeta. So S_2 psi = psi o sigma is unitary and commutes with T_M. It commutes with C_c for c != 2; S_2 C_2 S_2^{-1} is C_2 times the centre gauge transformation -1 on the sites of one plane x_2 = const,
so S_2 and C_2 commute on gauge invariant functions, and T_M maps into these. S_2^{L_2} is the product of the flips for x_2 = 1,...,L_2, that is C^{M_2} := product of the C_c over the c with M_{2c} = 1. With k_j = e(v_1,v_j), for every integer s,

  Z^e(Lam) = Tr( S_2^s C_k T_M^{L_1} ).                                                                                         (7.4)

(For M = {23}: after the shift by s the twist sits at x_2 = s + 1/2, and the temporal plaquettes (1,3) at the last step with 0 < x_2 <= s are twisted. The surface spanned by v_1 and v_3 meets either both or none of the two. So e(v_1,v_3) = k_3. Referee 4 checked (7.4) by linear algebra for all 64 classes and several s.)
Take sigma = p/q, q = 2^h, h >= 1, p odd, L = n x, s = sigma L_2 (an even integer for large n). On the j-th joint eigenvector S_2 = exp(i pi N_j/L_2), N_j an integer mod 2 L_2, and (-1)^{N_j} = C^{M_2}. Pass to a further subsequence so that the integers N_j(n;B;M), j <= m, converge in the 2-adic integers Z_2 for all B in Q^3 and M.
So with e(y) = exp(2 pi i y), the limit of the normalised Z^e(Lam) is

  G^e(x;sigma) = sum_g a_g(sigma;B) e^{-gV},   a_g(sigma;B) = sum_{j in (g,M)} chi_j(k) e(N_j sigma/2).                             (7.5)

*The same torus in frame 2.* Choose r with rp = 1 mod 2q. Then w_2 = r v_1 - ((rp-1)/q) v_2 = r L_1 e_1 + (L_2/q) e_2 and w_1 = q v_1 - p v_2 = q L_1 e_1 are, with v_3, v_4, a basis of Lam. So the torus is Tr( S_1^{r L_1} C_{k'} T_{M'}^{L_2/q} ) in frame 2 with the box (q L_1, L_3, L_4): time x_2/q, shift r/q in units of the side.
As q is even, p, r odd, (rp-1)/q even: e(w_2,v_c) = e(v_1,v_c), e(w_1,v_c) = e(v_2,v_c) for c = 3,4 and e(w_2,w_1) = e(v_1,v_2) mod 2. So (k',M') is (k,M) with the names 1 and 2 exchanged. The exchange of the axes 1, 2 combined with the reflection of axis 3 has determinant +1; it maps the weight at angle theta to itself, maps sheared tori of this kind
to such tori with the same sign of the shift, and does not change classes mod 2. So with B' = (q x_1, x_3, x_4)

  sum_g a_g(p/q; x_2,x_3,x_4) e^{-gV} = sum_g a_g(r/q; q x_1,x_3,x_4) e^{-gV},   V = x_1x_2x_3x_4, for all x in Q^4.                     (7.6)

Fix x_3, x_4. Let x_1 -> infinity at fixed x_2: the left side tends to a_0(p/q;x_2,..), and so does a_0(r/q;q x_1,..), whatever x_2 is. So a_0(p/q;x_2,..) does not depend on x_2; in the same way a_0(r/q;.) does not depend on its first side, and the two are equal. The a_g are bounded by m, so one can subtract, multiply by e^{g_1 V} and repeat for g_1, .... So
**a_g(p/q) = a_g(r/q) whenever p r = 1 mod 2q, q = 2^h,** for all k; here one fixed box B can be used on both sides. Separate the characters chi: with A = A_{g,M,chi} the finite multiset of the N_j in Z_2 with chi_j = chi,

  sum_{N in A} e(N p/2^H) = sum_{N in A} e(N p^{-1}/2^H)   for all H >= 2 and all odd p.                                               (7.7)

**(6) All N_j are 0 in Z_2.** Let H be large and u = ceil(H/2). Put p = p_0 (1 + 2^u t); then p^{-1} = p_0^{-1}(1 - 2^u t) mod 2^H. So (7.7) is an identity between two sums of characters of t in Z/2^{H-u}:
sum_N e(N p_0/2^H) e(N p_0 t/2^{H-u}) = sum_N e(N p_0^{-1}/2^H) e(-N p_0^{-1} t/2^{H-u}). For H large the different elements of A are different mod 2^{H-u}, so equal N have equal coefficients and no coefficient cancels. By linear independence of characters p_0 A = -p_0^{-1} A mod 2^{H-u} as sets, that is p_0^2 A = -A, for every odd p_0.
So A = p_0^2 A for every odd p_0 (p_0 = 1 gives A = -A). If N in A has finite valuation v, the numbers p_0^2 N take 2^{H-u-v-3} values mod 2^{H-u}, more than m for large H. Contradiction. So A contains only 0. (N_j = 0 in Z_2 allows N_j = L_2: momentum pi is not excluded.)
In particular (-1)^{N_j} = 1: **C^{M_2} = 1 on every P_{g,M}**, and the same for every spatial direction b in place of 2:

  n_g(k + M_b, M) = n_g(k,M),  M_b = the set of planes ac with bc in M.                                                              (7.8)

**(7) Classification.** (7.8) says that n_g(e) does not change under the substitution v_1 -> v_1 + v_b. With the permutations these generate GL(4,F_2), acting on alternating forms over F_2. Alternating forms on F_2^4 are classified by their rank 0, 2, 4, and the rank is 4 iff Pf(e) = 1. So n_g(0) = K, n_g(e) = u for e != 0 with Pf(e) = 0, n_g(e) = v for Pf(e) = 1.
In a frame, M = 0: all (k,0) with k != 0 have rank 2, so the number of levels with character chi != 0 is (K - u)/8 =: d. M != 0: Pf(k,M) = k.M, and the number of levels with character chi is (1/8) sum_k (-1)^{k.chi} n_g(k,M) = (u+v)/2 for chi = 0, (u-v)/2 for chi = M, and 0 otherwise. So d, c = (u+v)/2 and o = (u-v)/2 are integers >= 0,
and n_g(e) = c + o (-1)^{Pf(e)} + 8 d delta_{e,0}. The sum over g of n_g(0) = c_g + o_g + 8 d_g is k <= m, and n_0(0) >= 1.

**(8) General boxes.** Add to Q the four sides of the given boxes, that is the four sequences L_b^{(i)}/n_i -> l_b, and take limits also for boxes with such sides. (1) holds for them. In frame 1 the limit at the time L_1^{(i)} is the value at t = l_1 of the exponential sum in t whose values at dyadic t belong to the boxes (n t, L_2, L_3, L_4) (the X_j, Y_j are the same; terms with Y_j -> 0 do not contribute).
So one can replace L_1 by dyadic multiples of n tending to l_1, then L_2 (in frame 2), and so on. The limit is sum_g n_g(e) e^{-gV(l)}: this is (7.2).

**(9) One fixed theory: no g > 0.** Let H(V) = sum_j e^{-g_j V} be the limit function of Z^0 along some sequence, z >= 1 the number of j with g_j = 0, and suppose that there are others. On the box R n_i x (2R n_i)^3 the weights of the levels tend to e^{-8 R^4 g_j}/(their sum); so for R large and then i large, e_{z+1}(w) <= eta_z, the test of Theorem FL with z levels.
So (FL_z) holds for this theory, and (7.2) with m = z says that no limit function has more than z terms, against H. So every limit function is a constant. If two constants k_1 < k_2 occurred, the test with k_1 levels would hold on a large box, against k_2. So there is one k with Z^0(L) e^{f|L|} -> k for all boxes of bounded shape, and in (7.2) only g = 0 occurs.

**(10) No subsequence.** By (9) the vector (Z^e(L) e^{f|L|})_e lies, for large L_min, within 1/10 of one of the finitely many integral vectors n(.) with c + o + 8d = k, and different (c,o,d) give vectors that differ by at least 1 in some entry. If one side changes by 2, the vector changes by o(1): otherwise take a sequence of boxes where this fails; both boxes have the same l, and by (8) the same limit.
Any two large boxes of bounded shape are joined by such steps through large boxes of bounded shape. So (c,o,d) is the same for all of them.

**(11) The rate.** Put A(L) = sum_e 2^{6-|e|} Z^e(L), |e| = the number of planes in e. As sum_k 2^{-|k|} (-1)^{k.chi} = (3/2)^{3-|chi|} (1/2)^{|chi|}, in every frame

  A = sum_{chi,M} 2^{3-|M|} 3^{3-|chi|} Tr(P_chi T_M^{L_a}),   8 Z^0 <= A <= 729 Z^0.                                                  (7.9)

So A is symmetric in the axes and a trace of powers with positive integral multiplicities in which all 64 sectors occur, and Theorem FL applies to it. By (R) its top level is that of T_0. By (10) A e^{f|L|} -> m' = sum_e 2^{6-|e|} n(e), so its test holds with m' levels on a large box. So there is gamma > 0 such that on slices B of bounded shape with shortest side L: L|B|(c(B)+f) = O(e^{-gamma L}),
and sum (lambda/lambda_1(B))^{L/2} over all levels of A but m' is O(e^{-gamma L}). This gives g_0.
*Times shorter than the slice (referee 10).* Let t >= L_min be a side of a box with longest side <= R_0 L_min, B its slice, L_B <= R_0 t the shortest side of B, and let x run through lambda/lambda_1(B) for the levels of A other than the m' largest. By the last bound x^{L_B/2} <= C e^{-gamma L_B}, so x^{t/2} <= C^{t/L_B} e^{-gamma t} <= C' e^{-gamma t}.
Let t_1 be the largest even number <= t/2. As c(B) >= -f, the sum over all levels of (lambda/lambda_1(B))^{t_1} is at most A(t_1;B) e^{f t_1|B|} <= 729 (m+1) for large L_min, by (9). So the sum over these x of x^t is <= (max x)^{t-t_1} 729 (m+1) = O(e^{-gamma t}), for every side t of a box of bounded shape.
*The light levels.* Let u_j >= 0 be the energies of the m' light levels times L_1, X = sum_j (1 - e^{-u_j}) and Delta(L) = m' - A(L) e^{f|L|} = X + O(e^{-gamma L}). Doubling L_1 replaces X by sum_j (1 - e^{-2u_j}) >= 2X - X^2.
As Delta -> 0, doubling the four sides one after the other gives Delta(2L) >= 5 Delta(L) - C e^{-gamma L}. So Delta(L) <= C sum_{r>=0} 5^{-r} e^{-gamma 2^r L} = O(e^{-gamma L}), all u_j are O(e^{-gamma L}), and every Z^{(k,M)} e^{f|L|} is an integer up to O(e^{-gamma L}). QED

*Proof of the consequences.* (F1): 8d <= m gives d = 0, and n(k,0) = c + o for all k, so all light levels with M = 0 have character 0. (F2) and (F3): take e with Pf(e) = 1; there n(e) = c - o. (F4): (1.1), and Pf(k,0) = 0. QED

### 7.4 Proposition V: what positivity adds at theta = 0 (PROVED; by referee 4; refereed by referee 10)
Let theta = 0 and let (FL_m) hold. Fix M in frame 1, let kappa = n(0,M) >= 1 be its number of light levels, and let mu be a limit of the probability measures with twist (0,M) on boxes of bounded shape, with the twisted plaquettes far from the origin. All events and functions are gauge invariant.
**Proposition V.** (i) mu(A) is a multiple of 1/kappa for every event A that is invariant under time translations. So mu has at most kappa ergodic components v ("vacua"), and v carries r_v = kappa mu(v) light levels, r_v an integer >= 1.
(ii) If M != 0, the r_v levels of v are c_v levels with character 0 and o_v levels with character M, and **c_v >= o_v for every single v. So there is no vacuum of type O at theta = 0,** and C and O cannot coexist as two vacua, as they are expected to do at theta = pi.
*Proof.* For a continuous f of the links in the slab |x_1| <= w over a fixed spatial region, 0 <= f <= 1, invariant under the reflection x_1 -> -x_1, let f^ be the operator of the 2w steps with f inserted, divided by lambda_1(B)^{2w}. As the weight is positive, the kernel of f^ lies between 0 and the kernel of (T_M/lambda_1)^{2w}. So the norm of f^ is <= 1; f^ is self-adjoint, and it commutes with the C_k
(put their planes away from the region). Let P be the projection on the light levels of T_M, and F(f) = lim P f^ P, a self-adjoint kappa x kappa matrix (along a subsequence, in joint eigenbases of the C_k). By Theorem F (T_M/lambda_1)^s = P + O(e^{-g_0 s}) + o(1) in norm for even s, and the trace norm of (1-P)(T_M/lambda_1)^{L_1 - const} tends to 0. So for even t > 2w and n = 1,2,3,4, tau the time shift,

  integral of f (f o tau^t) ... (f o tau^{(n-1)t}) dmu = (1/kappa) Tr F(f)^n + O(e^{-g_0(t-2w)}),                                       (V1)
  lim Z^{(k,M)} e^{f|L|} (mean of f with twist (k,M)) = Tr(C_k F(f)) >= 0 for all k.                                                 (V2)

Let A be invariant. By Theorem B (4.4) A is invariant under the reflection up to null sets, so for eps > 0 there is an f as above with integral |f - 1_A| dmu <= eps. The left side of (V1) is within n eps of mu(A) for every t; let t -> infinity. So |(1/kappa) Tr F^n - mu(A)| <= n eps and (1/kappa) Tr (F^2 - F)^2 <= 12 eps. For eps -> 0 the matrices F(f) have a limit point Pi_A, a projection with Tr Pi_A = kappa mu(A)
that commutes with the C_k and has Tr(C_k Pi_A) >= 0 for all k. This gives (i).
*Different vacua have different levels (referee 10).* The same computation with two functions gives int f (f' o tau^t) dmu = (1/kappa) Tr F(f) F(f') + O(e^{-g_0(t-2w)}). For two approximations of 1_A it shows that Pi_A does not depend on the approximation; for disjoint invariant A, A' it gives Tr Pi_A Pi_A' = kappa mu(A n A') = 0. So the projections Pi_v of the components v are orthogonal to each other, and their sum is 1, because the traces add up to kappa: the light levels of v are the range of Pi_v.
Moreover F(f) = sum_v v(f) Pi_v, v(f) the mean of f in v: Tr F(f)^2 = kappa sum_v mu(v) v(f)^2 = sum_v r_v v(f)^2 (v is ergodic and the limit t -> infinity exists), and Tr F(f) Pi_v = kappa int_v f dmu = r_v v(f), so Tr (F(f) - sum_v v(f) Pi_v)^2 = 0. So no local function tells the light levels of one vacuum apart.
*Part (ii).* For M != 0 the light levels have the characters 0 and M only, so Tr(C_k Pi_A) = c_A + (-1)^{k.M} o_A; take k.M = 1. QED
Remarks. (a) c_v >= o_v is sharp (referee 10, checked by me). Take links in Q_8 = {+-1, +-i, +-j, +-k} with weight prod_p 1[z_p U_p = 1] >= 0. One time step is a constant times a projection, and Z^e e^{f|L|} = #{(g_1,...,g_4) in Q_8^4 : g_i g_j = (-1)^{e_ij} g_j g_i}/8 for every box. Modulo +-1 g_i is a vector v_i in F_2^2 and e_ij = det(v_i,v_j), so with the two columns x, y in F_2^4 e = x ^ y:
46 pairs (x,y) give e = 0, 6 pairs give each of the 35 classes of rank 2, none gives rank 4, with 16 lifts each. So n(e) = 92, 12, 0, that is (c,o,d) = (6,6,10). On Z^4 every flat field is a pure gauge: one vacuum, with c_v = o_v = 6 for each M != 0. So positivity excludes a vacuum of type O, not light levels of type O.
(b) Positivity does not exclude several vacua of type C either (4.5).

### 7.5 Proposition K: at most seven levels give an area law, uniformly in the cutoff (PROVED, refereed by referee 9)

**Proposition K.** For every m <= 7 there are A_m, kappa_m > 0 that depend only on m, such that for all beta >= 0 and all real theta: if the test of Theorem FL holds with m levels on one box n x (2n)^3, n >= 2N_m even, then **E_flux(L) >= kappa_m L/n^2 for all even L >= A_m n, and |<W(R,T)>| <= exp(-kappa_m R T/n^2) for all rectangles in every limit L -> infinity of the states on L^4.**

*Proof.* C, C_1, D_1, gamma denote positive constants that depend only on m (C may change from place to place). Two lattice steps are the unit of length, so that all sides are integers and T^2 >= 0 is the operator of one unit. Z~^e(B) = Z^e(B) e^{f|B|}, G(t,s;x,y) as in 3.4; (K1) holds. The parts of the proof of Theorem FL are those of run-e, section 4.3.

*Step 1 (smallness, by compactness).* For every eps > 0 and every R >= 1 there is a = A(eps,R,m) n such that for all l >= a, on all boxes with all sides in [l,Rl]: G <= eps, and in every frame, for every M, sum_{i>m} (lambda_i(slice;M) e^{f|slice|})^{l} <= eps. If not, there are theories (beta_i,theta_i) with the test at n_i, and l_i with l_i/n_i -> infinity, that violate one of the two.
By Theorem FL, whose constants depend on m and on the shape only, (FL_m) holds along (beta_i,theta_i,l_i), so Theorem F' applies. As m <= 7 all d_g are 0, so Z~^0 and Z~^{ac} have the same limit and G -> 0; and by part (1) of the proof of F' only the levels i <= m matter in every sector. Contradiction.

*Step 2 (all magnetic sectors in one array).* Let A be the array (7.9) and m'' = 729 m. The levels i <= m of all the T_M are, with multiplicity, at most m'' levels of A, because sum_M 2^{3-|M|} x 27 = 729. By Step 1 and A >= 8 Z^0, Z~^0 >= 1, all other levels of A have together a weight <= 729 eps/8 on the box l x (2l)^3. So for small eps = eps(m), l = a fixed multiple of n (depending on m) with l >= 2N_{m''},
A satisfies the test of Theorem FL with m'' levels on this box. Now use the parts of the proof of Theorem FL for the array A, r = m'' + 1. By (8), (6), (7) there: with a_0 = 2l and a_j = 2^j a_0, the normalised lists y(v) of the slices a_j v satisfy e_r(y(v)) <= 2^{-2^j} for v in {1,...,M_0}^3 (M_0 is the number M there), and a_j^4 (c(a_j,a_j,a_j) + f) <= C 2^{-gamma 2^j}.
By (4) there, used in the three directions one after the other, e_r(y(v)) <= C (v_1v_2v_3)^{D_1} 2^{-2^j} for all v with real coordinates >= M_0 (a_j v integral), as long as the right side is <= 1. By (1) there sum_{i>m''} y_i(v) <= (r! e_r(y(v)))^{1/r}. Apply this at the scale a_{j-s}, 2^s >= M_0, to a slice with sides in [a_j, R a_j]. Result (with other constants): for j >= s and R >= 1, if

  q_j(R) := C_1 R^{D_1} 2^{-gamma 2^j} <= 1,

then on every slice B with all sides in [a_j, R a_j]:  (lambda_1(B) e^{f|B|})^{a_j} <= 1 + q_j(R), and all levels of all the T_M on B, except at most m'' of them, satisfy sum (lambda e^{f|B|})^{a_j} <= q_j(R).                                            (K2)

*Step 3 (long transverse sides).* Part (2) of the proof of Theorem FL (with r = 1): if g(h) = a sum of at most m'' terms b z^h, b real, 0 <= z <= 1, and |g(h)| <= u for h = 1,...,m'', then |g(h)| <= C (1+h)^{m''} u for all real h >= m'' + 1. Let K_0 = m'' + 1, let H >= K_0 be an integer, and let G_j(H) be the supremum of G(a_j,a_j;x,y) over x, y in [a_j, H a_j]. Claim: if H q_j(4H) <= 1, then

  G_j(4H) <= C ( G_j(H) + q_j(4H)^{[H/K_0]} ).                                                                                  (K3)

Let y in [a_j,4Ha_j], X = [H/K_0] a_j, and x = hX in (H a_j, 4H a_j]; so K_0 <= h <= 8K_0. Take x as time on the slice with sides a_j, a_j, y. Then 2G = Tr T_0^x - Tr T_{ac}^x (normalised). By (K2) with R = 4H the exceptional levels, at most m'', give a signed sum g(h) of terms +-z^h, 0 <= z <= (1 + q_j(4H))^{H} <= e, and the others contribute at time hX, h >= 1, at most q_j(4H)^{h[H/K_0]} <= q_j(4H)^{[H/K_0]}.
For h' = 1,...,m'' the side h'X lies in [a_j,Ha_j]. So |g(h')| <= 2 sup{G(a_j,a_j;x',y): x' in [a_j,Ha_j]} + q_j(4H)^{[H/K_0]}, and the bound on signed sums (after division of z by e, which costs at most e^{8K_0}) gives G(a_j,a_j;x,y) <= C( sup{G(a_j,a_j;x',y): x' in [a_j,Ha_j]} + q_j(4H)^{[H/K_0]} ). Then the same in the direction of y, at every x' in [a_j,Ha_j]. This is (K3).

*Step 4 (recursion).* Let H_j = 2^{j-j_0} K_0 for j >= j_0 and g_j = G_j(H_j). For x, y in [a_{j+1}, H_{j+1}a_{j+1}], which is contained in [a_j, 4H_ja_j], (K1) and (K3) give g_{j+1} <= G_j(4H_j)^4 <= { C ( g_j + q_j(4H_j)^{[H_j/K_0]} ) }^4. Choose j_0, depending only on m, so large that for all j >= j_0: H_j q_j(4H_j) <= 1 and q_j(4H_j) <= 2^{-(gamma/2) 2^j}. As [H_j/K_0] = 2^{j-j_0},
q_j(4H_j)^{[H_j/K_0]} <= exp(-T 4^{j-j_0}) with T = (gamma/2) 2^{j_0} log 2. Put A_j = -log g_j and c' = log(2C) >= 0 for the constant C in the recursion. Then A_{j+1} >= 4 min(A_j, T 4^{j-j_0}) - 4c'. Make j_0 larger, if necessary, so that T >= 1 + (4/3)c' and, by Step 1 with R = K_0, A_{j_0} >= 1 + (4/3)c'. Then by induction A_j >= 4^{j-j_0} + (4/3)c' for all j >= j_0:
indeed 4(4^{j-j_0} + (4/3)c') - 4c' = 4^{j+1-j_0} + (4/3)c'. So g_j <= exp(-4^{j-j_0}).

*Step 5 (end).* Let L >= a_{j_0}, a fixed multiple of n, and a_j <= L < 2a_j. As H_j >= K_0 >= 2, (K1) gives G(L,L;L,L) <= G(a_j,a_j;L,L)^{(L/a_j)^2} <= g_j^{(L/a_j)^2} <= exp(-(L/a_{j_0})^2). The lowest state with C_c = -1 contributes at least e^{-L E_flux(L)} to G(L,L;L,L). So E_flux(L) >= L/a_{j_0}^2; and p(L) <= G(L,L;L,L), so Proposition W gives the bound for Wilson loops. QED

*Remarks.* (a) No positivity of the weight is used, and theta = pi is allowed (with m >= 2): there too, at most seven light levels imply an area law. (b) As in 3.4: |<P_c(x) P_c(y)>| <= 2 exp(-kappa_m R L/n^2) for two Polyakov loops at the distance R in the box L^4, at every theta. (c) For one fixed theory the condition m <= 7 can be replaced by d = 0 in (7.1). (d) For type Dc the statement is false: there the flux energies tend to 0. So seven cannot be replaced by eight (Z_2 gauge theory in its deconfined phase).

### 7.6 What this gives and what it does not
- **The division of labour.** An argument for the test of Theorem FL may ignore positivity and may treat all theta at once: the filter says nothing against it as long as m >= 2. If it succeeds with some m <= 7 at one fixed physical size, it gives, with constants that do not depend on the cutoff: at most m light levels and a gap above them (FL), no topological order (F1), flux energies that grow at least linearly and an area law for Wilson loops (K).
  Positivity then adds that at theta = 0 no vacuum is of type O (V). So for the mass gap in the sense of one gap above each vacuum positivity is not needed on this route.
- At theta = pi, (FL_m) with m <= 7 implies at least two light levels, equally many of type C and O. This is a finite-volume lattice form of the anomaly argument of Gaiotto et al., with no assumption on an effective theory. The words "the reflection symmetry is broken" go one step further than what is proved (F3).
- Theorem F is asymptotic, and the constants of Proposition K come from compactness. Theorem T and Theorem G are the versions with explicit constants for one level; for two levels at theta = pi a version on boxes with sides in {D,2D} is Proposition P2 of the third version of this file (checked by referee 3, kept in work/notes/P2.md; the pattern is that of N = 1 super Yang-Mills, arXiv:2505.16546, section 3.1).
- Counting only neutral levels is a different matter: Corollary N of run-e uses positivity, Remark N' does not but needs m >= 24, where type Dc is not excluded.
- It does not make the box smaller (run-e's estimate: sides 3.5 to 4 in units of 1/sqrt(sigma) for m = 1 to 8), and no estimate at coupling of order one follows. eta_m is not computed for m >= 2.
- SU(N), N prime (ARGUED; referee 4 followed the signs): the same proof with N-adic integers and p = -1 mod N gives n_g(e) = sum_{p in Z_N} c_{g,p} e^{2 pi i p Pf(e)/N} + N^3 d_g delta_{e,0}. At theta = 0 reflections give c_p = c_{-p}, and positivity gives that C_0 has at least the weight of every other type.
  So for SU(3) and one level, reflection symmetry alone gives type C_0 at theta = 0; positivity is needed only to exclude the pair C_1 + C_2 without C_0.

### 7.7 The weaker target of 24 December, and a form of it that does not need positivity
*What is given* (drafts/weaker-target.md; a comparison of one physical box at two lattice spacings by A. Canli; checked by a model of another provider in drafts/check-2619.md, relative to the November construction; not checked again by me). Put p(r;beta) = 2 log Z(r;(2r)^3) - log Z((2r)^4).
For the continuum limit of SU(2) with the Wilson action it is enough that for some fixed sigma < 9 pi^2/22 = 4.0376 and for arbitrarily large beta_0, every beta in [beta_0, beta_0 + log beta_0] has an even r <= e^{sigma beta} with p(r;beta) <= 2^{-12}. (The true correlation length is about e^{2.692 beta}.) The inequality itself is not proved.

**(a) The test theta = pi applies to it in full (PROVED).** By Lemma P p_pi(r;beta) >= log(sqrt5 - 1) = 0.2119 for every even r and every beta. So the loss that is now allowed in the length does not remove the need for positivity, or another unshared item, at the scale r. The second test (T6) is about carrying a bound from one beta to the next; it does not touch an argument that treats each beta by itself.
**(b) What one such r gives on the lattice (PROVED).** The proof of Lemma 4 uses of the hypothesis only that d_i <= 1/100 on the box with one side D and three sides 2D. So p(r) <= 1/100 implies Phi(2r) <= 70 p(r)^2; for p(r) <= 2^{-12} this is 4.2 x 10^{-6}, and Theorem G with D = 2r gives kappa >= 8.7. So one such r gives at this beta a gap, and
  E_flux(L) >= 2.1 L/r^2 for all even L >= 2r,   |<W(R,T)>| <= exp(-2.1 R T/r^2) in infinite volume.                                (7.10)
In particular a string tension >= 2.1 e^{-2 sigma beta} in lattice units. The other way round, (3.4) says how small p can be: p(r) <= 1/100 implies 70 p(r)^2 >= min(1/100, 0.026 e^{-4 sigma_s r^2}), sigma_s the string tension.
**(c) The same target with a few levels (ARGUED).** Replace p(r;beta) <= 2^{-12} by the test of Theorem FL with some m <= 7: e_{m+1}(w) <= eta_m on the box r x (2r)^3 for some even r with 2N_m <= r <= e^{sigma beta}. By Theorem FL the test holds with an error as small as one likes at all sizes n >= A r, A depending only on m and the error.
The comparison of two spacings carries it to all finer spacings at one physical size, *if* that comparison is available for tori with the sides k M, 2M, 2M, 2M, k = 1, ..., m + 1; the check on file covers cubes of the sides M and 2M only, and I have not seen the case of unequal sides. Then Theorem FL and Proposition K apply at every finer spacing, with constants that depend on m only:
at most m light levels, a gap above them, no topological order, flux energies that grow linearly in the side. This form is weaker than the target in the file, it is allowed by both tests, and U(1) at weak coupling still fails it (otherwise Theorem FL would give a gap). At theta = 0 positivity then adds that no vacuum is of type O (Proposition V).
**(d) Two older ideas that the loss admits again.** A decimation step with scale factor 3 (record/library/opus56-attempt.md, inequality (2) there) and a comparison with two-dimensional O(4) sheets (record/library/opus56-exercise-2537.md, (SHEET)). Both are statements about one-plaquette weights, an item that theta = pi does not share, so the first test does not exclude them; both fail for U(1). Their inequalities are unproved.

## 8. The two tests applied to the targets of the record

**Test 1 (theta = pi).** Would the statement, or the step that leads from it to the box condition, also be true for SU(2) at theta = pi? **Test 2 (theta for beta, T6).** Would the proof of a carry estimate also work with d/dtheta in place of d/dbeta at small beta?
If a lemma and its deduction of the box condition both make sense at every theta, one of the two must fail at theta = pi. So run the proof there and find the step that uses an item of the "not shared" list in 2.5.
A subagent went through 42 open inputs, conditional reductions and claimed steps (work/notes/filter-record.md, with line numbers; the rows on S1d, S1e and the carry estimates were checked again by referee 6). Names as on file (cmtev-skeleton-r1.md, opus56-free-b.md, FINISH.md, run-e).

| target | at theta = pi | what this says about a proof |
|---|---|---|
| Phi(D) <= 1/100 for log Z: S1a, S1b, (E0); the one-fold forms (E1)-(E4), OneFoldSA, (E1) of row 1674; log Z - f D^4 <= 1/1600; the hypothesis of Theorem GS-dir; FL with m = 1; F34; the weaker target of drafts/weaker-target.md | false at every even size and every beta (Theorem A, Lemma P) | must use positivity or another item that is not shared, at the scale of the box |
| S1d: (KER), and the one-base alternative | false: 5041 S >= 563 against < 1; the one-base quantity is >= 10397 for l even, L = 25, against < 3.28 | the same, in (KER) or in the one-base bound; (A0) to (A2) are not touched |
| S1e: "Phi comes down from S to S_1, then from S_1 to 1/100" | the second step fails | positivity or another unshared item must enter in the second step. The first can be pure renormalisation only if S_1 >= 4.67 (proved); for arbitrarily large sizes only if S_1 >= 15 log 2 = 10.4 (expected, two vacua at pi) |
| (BDD-Delta) and (Z-UNB), row 720 | not both (proved); expected: the first true, the second false | one of the two proofs must use positivity or another unshared item, probably that of (Z-UNB) |
| conditions that assume nothing about electric fluxes: SeedKappaSA (Theta^-), S1c, (ES), (EV-STEP), J9.1, the r-tests, Phi_ev <= 1/300 | possible only in type Dc (T2, referee 3) | a theta-blind proof would prove deconfinement at theta = 0 |
| Z_{chi,m} <= Z_{0,m} ("the lowest state of every magnetic box is neutral") and what rests on it: S_kappa <= S_full, the S12 bound on S_kappa, the two cases of Theorem D | at pi proved for at most one magnetic plane, expected for all; false at 2 pi | this is the one place where positivity enters the algebra of the torus |
| (KP): 35 r_0 - 28 r_1 <= 7 | false at pi in type C + O (it reads 35 <= 7; the companion theory of 5.1) and at 2 pi | no theta-blind proof |
| carry estimates in beta: (VIR_K), (LEV_K), (R) with (H), (R_hyb), (BVT), (ACT), dPhi/dbeta <= C Phi log(e/Phi), (CMP_delta), (NOCRIT) | empty at fixed pi; false with theta in place of beta, with the changes listed in T6 | cannot follow from "local insertion of dimension four, reflection positivity, symmetry, absolute values" ((NOCRIT) is false in the theta direction by T3) |
| "planar data imply the condition" | the leading order in 1/N does not see theta, and Theorem A_N has the same constant for all even N | fails as an implication (ARGUED) |
| FL with m >= 2; S1f, (VT-crux), the criteria of run-e 3.7 for one phase; (P4), (C1), (2567) | allowed; expected to hold with m = 2 | the tests say nothing. (Counting neutral levels only: see Remark N') |

**None of the theorems and conditional theorems that were read is refuted.** Four remarks in the record should be corrected:
- opus56-free-b.md, line 385: "Theorem N and Theorem D use only the transfer operator and a finite central subgroup". Not so for Theorem D: its Step 2 uses Z^e > 0. At theta = 2 pi and small beta its hypothesis holds and the type is O.
- Row 1032 (idea B14, theta as a twist; gap-afield-b-max.md) and drafts/run-c.md, line 187 ("the Wilson measure has no charge sectors"). It has: section 1.3 gives them for the Wilson measure itself, at every angle. The line stays closed for its other reason: products with a neutral factor (6.1).
- Row 2566: the objection that no local gauge-invariant function is known that is odd under every reflection. q_h is one (bounded, not continuous).
- opus56-angle-bound.md, point 2 of section 4: a count of dimensions ("the plaquette has dimension 4") as a reason for (ACT). The same count holds for the charge, where the conclusion is false (T6, for slabs of two time steps).

Two inputs are needed at the same time: a steep one-plaquette weight (Theorem TWIN) has positivity but not the exact weight, and theta = pi has the modulus of the exact weight but not positivity. A proof of the box condition has to use the exact weight, and positivity or another unshared item. U(1) is the third test.

## 9. Directions that failed

- *Gap >= E(theta) - E(0) from nodal domains.* False in large boxes: the right side grows like the volume.
- *Lower bounds on flux energies from positive-definiteness in theta.* Bochner's theorem gives upper bounds only.
- *Flux energies as a lower bound for the neutral gap.* False in large boxes, and false for products (6.1); for SU(2) no Ginibre-type inequality is known that would exclude neutral light states. (The opposite direction is a theorem: at theta = 0, with E_1 <= E_2 the two lowest energies in any flux sector and E the neutral gap, in lattice units, 1 - e^{-E} <= 2[(1 - e^{-E_1}) + (1 - e^{-E_2})]; proof of Corollary N in run-e.)
- *A string tension from the box condition by the first route.* With cubes of side l and transverse sides L I got only E_flux(L) >= const L/log L, and I believed that the logarithm could not be removed with traces alone. It can: compare long boxes (3.4). Referee 7 found an independent proof at the same time, and referee 9 replaced the inequality of Tomboulis and Yaffe, which I had used for Wilson loops, by a short argument with transfer operators. (My first version was also false as stated when Phi(D) is very small: referee 7 has a counterexample.)
  The step "E(R s; B') >= R E(s; B') for the flux energy, by reflection positivity alone", which I first believed, is false: the two centre sectors are independent in that argument.
- *Visible theta + centre symmetry + positive weight gives a gap.* Refuted by 6.2.
- *Reopening the record's line B14 with the charge of section 1.3.* The obstacle "no charge sectors" is gone, but large theta-dependence does not imply the box condition (6.1). What remains is the necessary condition (4.1).
- *Transport of the box condition from another angle to theta = 0.* Phi_0 - Phi_theta = 16 A_theta(D) - A_theta(2D), A_theta = -log(Z_theta/Z_0) >= 0, has no sign.
- *A lower bound D >= e^{c beta} for the size at which the box condition can hold,* from elementary estimates. Theorem C gives only a power of beta (smooth instantons have small plaquettes); Theorem G gives D^2 >= 0.97/sigma(beta), sigma the string tension, and the only elementary upper bound on the string tension that I know is -log of the mean plaquette, again a power.
- *Imaginary theta.* Already in drafts/run-c.md sections 10-13: reflection positivity is lost, and at large imaginary theta the coupling is small but the instanton gas is dense and has no small parameter. By T7 the region without zeros cannot contain a neighbourhood of [0,pi], uniformly in D, for beta as in T6.
- *Enhancing topology in a reflection positive way* (weights even in q_h, or a pseudoscalar field coupled to q_h). No coherent bias results.
- *Twisted SU(3) boxes*, which stay twisted when all sides are doubled (4k = k mod 3), have Z > 0 and no zero modes. But free twisted gluons are scale invariant, so no fixed threshold is reached at weak coupling.
- *A cusp of f at theta = 0 as a sign of trouble.* I get only a Hoelder bound with exponent 1/2.
- *Theta visible uniformly in the cutoff at a fixed physical scale.* The November release proves a lower bound for local changes of the *blocked* field (Denominator.lean, denominator_paid; work/notes/releases-local-bounds.md), but the bound comes from the independent noise in the block map and would hold with a frozen fine field. For the fine field the needed statement
  (fix the links outside a box; the charge inside takes two values that differ by one, each with probability >= c) is in neither release, and with the bare geometric charge it is expected to be spoiled by dislocations. Neither release defines a charge, a twist or theta.
- *Compact U(1) inside SU(2) as another example of Theorem A.* Withdrawn: on exactly abelian links with a monopole no covariant charge rule exists (adversaries.md 3.2).
- *Theorem A at theta = pi for SU(3).* It does not follow from the properties used (2.3): no bound that holds for all even D does.
- *Explicit constants for Theorem FL with two levels.* The two top levels can be nearly degenerate, and the map from two numbers to their power sums is singular there; two-level data on the sides {1,2,3,4} do not even determine the exact solutions (work/calc/spurious_two_level.py). With five sides it can be done, but the thresholds become so small that the box has to be much larger.
- *Classification of the levels from the permutations of the axes alone.* Not enough: there are further integral patterns from five levels on (work/calc/patterns_levels.py). The sheared tori in the proof of Theorem F are needed.
- *A smaller box by allowing more levels.* No: run-e's estimate gives sides 3.5 to 4 in units of 1/sqrt(sigma) for m = 1 to 8.

## 10. The tests of the brief
1. **U(1).** Theorems A, T, B, C, F, G and Proposition K are statements about consequences of the box condition, of (FL_m) or of theta = pi; they do not prove a gap, for U(1) or otherwise. For weakly coupled U(1) the hypotheses fail at every scale (photons have scale-invariant weights; run-e 4.3 has the numbers).
   They have to: with the centre element -1 of U(1), Theorem G and Proposition K would give an area law, which is false there (Guth 1980; Froehlich, Spencer 1982).
   Theorem W' proves a gap in a thin geometry: for U(1) step (i) fails, because there are flat directions and s(D;2D) is unbounded in beta. In Theorem C, U(1) without monopoles violates f(pi) > f(0), so it violates the box condition, as it must.
2. **Fixed physical size, uniform constants.** Theorems A, A_b, T, C, G, M, F' and Proposition K hold for every beta with constants that do not depend on beta, so they pass to any continuum limit taken along lattices. The constants in Theorem F (one fixed theory), in Theorem W' and in Propositions D and S do depend on the cutoff.
3. **Circularity.** No gap, decay or flow at strong coupling is assumed. Theorems C, T, F and G and Propositions V and K have the box condition or (FL_m) as hypothesis; they give necessary conditions, consequences and structure.
4. **Restatement or new input.** Proved and new, as far as my searches go: Theorem A as a lattice theorem with a constant, its form A_b at any block scale and for SU(N), N even; Theorem T from a one-box condition, with T3 to T7; Theorems F and G, Propositions V and K; Theorem M with twists; W' for theta != 0; Lemma P; Remark N'; the use of Theorem B.
   In physics form most of the mechanism is known (credits in the text and in section 12). New as a target: nothing. Section 7 recommends an existing target that is weaker in kind than the box condition, and shows what it gives (also a string tension) and what positivity still adds. It is not easier to reach at coupling of order one by any means I know.

## 11. Who checked what
All referees were fresh subagents that had not seen my reasoning; their reports are in work/notes. All their corrections are in this version. A referee's own additions were read by me; where a second referee read them this is said.
- *Referee 1:* 1.2 to 1.7, Theorem A (then with constant 2.65), Theorems B and C (older constant), Proposition D (the referee's own proof), Lemma 2.
- *Referee 2:* sections 1 to 4 of the third version: the constant 4.67 (re-derived, and an independent optimisation), Theorem T, T0 to T5. Its own additions: T0, the use of S in Theorem T, the last statement of Lemma 5.
- *Referee 3:* sections 5 to 8 of the third version: Theorems M and W', section 6, Theorem FL and Remark FL-theta, Proposition P2. Its own additions: Lemma P, the corollary T2 in its present form.
- *Referee 4:* Theorem F, parts (1) to (8); it removed two false sentences of mine about vacua ("a unique vacuum with a gap is impossible at pi", "positivity says only c >= o"). Its own additions: parts (9) to (11), Proposition V, a first form of Proposition K for one fixed theory.
- *Referee 5:* SU(N) (2.3), Proposition E, (4.1), T5. It found a gap in the proof of the cube filling for SU(N) and in T3 for odd N, repaired both, and found the model for odd N that limits the main claim to even N.
- *Referee 6:* Theorem A_b, T6, T7, Proposition S, 4.5, the rows on S1d and S1e in section 8. It corrected the definition of P(l), a list of examples in T6, and the sentence "positivity has to be used in the last step", which claimed too much. Its own additions: T6 (iii), Corollary W.
- *Referee 7:* Lemma 5, the repaired parts of SU(N) (2.3), Proposition E again, and my first version of a flux bound (L/log L), in which it found a false step (and a counterexample). It then found its own proof that the logarithm is not needed (Theorem G+), at the same time as I found Theorem G.
- *Referee 9:* Theorem G, SU(N), the static potential, Proposition K, and referee 7's Theorem G+: no gap in the proofs. It found one false sentence (Wilson loops that wind around the torus) and a gap in the published proof of the inequality that I had cited. Its own additions, derived again by me: the bound with kappa for every even L >= D, Proposition W.
- *Referee 10:* Theorem F and F', all parts, (F1) to (F4), Proposition V, Remark N', the odd sides in 5.1, the additions of referee 6, Theorem A_b, Corollary W: nothing wrong, three short repairs (times shorter than the slice in part (11); different vacua have different levels in 7.4; D = 1 in 5.1). Its own additions, checked by me: these repairs and the Q_8 example.
- *Referee 11 (hostile reading of the whole assembled file):* the first step that did not hold was one line in the proof of Theorem G (a misprint of a true chain of inequalities), now corrected. No theorem marked PROVED was found wrong. Thirteen sentences were wrong or claimed too much (among them one entry of the table in section 8 and three sentences of the summary); all are corrected.
  It found the bound with kappa in Theorem G independently of referee 9, and a second, different proof of Proposition W (with an extra factor 2; referee-11.md, 3.2). It also notes that the coefficient 1 of log(1/Phi) in kappa is the best possible (a free gas of flux sheets).
- *Three working subagents:* the filter applied to 42 targets of the record (filter-record.md), literature (literature.md, literature-2.md), a program for the charge rule (charge-check.md).
- *Not refereed, or only argued:* the variant of Theorem M with a complex weight of the links (ARGUED), SU(N) with N prime in Theorem F (ARGUED), other gauge groups in 2.3 (ARGUED), the rows of section 8 other than those named above.
- *Computer checks* (they prove nothing; all small, in work/calc and in the script folders of the referees): the optimisation in Theorem A, the recursion of Theorem G, the patterns of section 3 and 7, the counting in Remark N', the charge rule on 2^4. For 2D O(3) an independent exact and a Monte Carlo test of the analogue of Theorem A.
  The rule "one calculation at a time" was kept by a lock folder. It was broken three times for some seconds: twice by referee 5, and once I removed by mistake a lock that belonged to referee 7 (nothing else was running then).
- No Lean file was needed.

## 12. Credits
(Credits for single statements are given where they are used. What was read, and how far: literature.md, literature-2.md.)
- *The record and the drafts:* Lemma 4 is the record's S12 (doubling), the trichotomy of 't Hooft on the lattice at theta = 0 is in opus56-free-b.md (Theorem D) and gap-means-max.md (Theorem R), flux bounds of order 1/D in opus56-free-b.md and gap-flux-exercise.md; Theorem FL and Corollary N: run 2456 and run-e, 4.3; Lemmas W1, W2, W3, Z in 5.2: opus56-free-b.md, section 8; section 10 to 13 of run-c.md had already looked at theta.
- *Charge:* Seiberg 1984 (same idea, not covariant), Luescher 1982, Phillips, Stone 1986, Abe et al. arXiv:2303.10977 (twists, admissible fields); warning about symmetrising charges: Aguado, Seiler hep-lat/0503015; about admissibility cutoffs: Creutz hep-lat/0409017.
- *Reflection positivity with complex, reflection invariant weights:* Jaffe, Janssens arXiv:1607.07126.
- *Twisted partition functions, flux energies, duality equation:* 't Hooft, Nucl. Phys. B 153 (1979) 141; van Baal, CMP 85 (1982) 529 (fractional charge on the torus). One-box conditions with reflection positivity: Tomboulis, Yaffe, CMP 100 (1985) 313; Kanazawa arXiv:0808.3442. The ratio Z(L)^2/Z(2L): Gu, Wen arXiv:0903.1069.
- *Theta = pi:* Gaiotto, Kapustin, Komargodski, Seiberg arXiv:1703.00501; Cox, Poppitz, Wandler arXiv:2106.11442 (exact doubling, continuum, formal); Cordova, Freed, Lam, Seiberg arXiv:1905.13361; Cordova, Ohmori arXiv:1910.04962; Kitano, Suyama, Yamada arXiv:1709.04225; Nguyen, Singh arXiv:2209.12630 (2D lattice); Anber arXiv:2611.21743 (doubling on other space forms);
  Tasaki arXiv:1804.04337 (spin chains, rigorous).
- *Phases with a one-form symmetry:* Vafa, Witten hep-th/9408074; Aharony, Seiberg, Tachikawa arXiv:1305.0318; Nguyen, Tanizaki, Unsal arXiv:2306.02485; Maeda, Tanizaki arXiv:2505.16546; Schommer-Pries arXiv:1511.01772.
- *Purity and degeneracy as an obstruction to a box test:* Lu arXiv:2611.11049; twist ratio >= sqrt(2 purity - 1): Grover arXiv:2611.07400.
- *Area law from a finite-volume or a decay condition:* S. Chatterjee, CMP 385 (2021) 1007, arXiv:2006.16229, Theorem 2.4 (exponential decay under arbitrary boundary conditions gives an area law, for groups with nontrivial centre); Durhuus, Froehlich, CMP 75 (1980) 103; vortex free energy with an area law at strong coupling: Muenster, Nucl. Phys. B 180 (1981) 23; convexity of the static potential: Seiler 1978, Bachas 1986 (RECALLED). Theorem G has a different hypothesis (one number on one pair of tori) and applies at every theta.

## 13. Weak points, and the next step
**Weak or unchecked.**
1. *Nothing here reaches coupling of order one.* The hypothesis of Theorems C, F, G and of Proposition K, that is the box condition or the test of Theorem FL in one box, is known only at strong coupling (T5; record: beta <= 0.816). The results say what the hypothesis costs and what it gives.
2. *Gauge group.* The theorem at the fixed angle pi is proved for SU(N) with N even only. For N odd it does not follow from the properties used; two vacua are expected at pi there too. For SU(3) I have only the statement for all theta (T3_N), and it does not show that positivity must be used.
3. *The charge.* It exists by a measurable choice, is discontinuous, and with the Wilson action it is expected to have defects at the scale of the cutoff at weak coupling. As a filter for proofs this does not matter. For Theorem C as a statement about physics it does; there one has to use a block field, (2.2).
4. *Even sides.* For the Wilson theory at theta != 0 one time step is not known to be positive, so all statements at theta != 0 are for even sides. For odd sides there is only the companion theory of 5.1.
5. *Compactness.* Theorem F and Propositions V and K use Theorem FL, a compactness argument. The numbers N_m, eta_m, A_m, kappa_m are not computed for m >= 2.
6. *Levels and vacua.* Theorem F counts light levels on tori. That the two levels at theta = pi belong to two states with opposite charge density is not proved. That two levels are enough at theta = pi in SU(2) rests on indirect numerical evidence.
7. *Novelty.* "New" means that my searches and those of the subagents found nothing; several physics papers were read only in part, and Tomboulis-Yaffe 1985 only through its abstract and Kanazawa.

**The next step I would try.**
(a) *An argument for few levels that treats all theta at once.* By the two tests it may use only shared properties, so it must give an even number of levels at theta = pi, and it must fail for U(1). A natural form: an upper bound for the entropy of the state T^n/Tr T^n on one box (2n)^3, for example -log Tr rho^2 <= log 2 + small, instead of a bound near 0. (This alone is not yet the test of Theorem FL with two levels: weights 0.7 and many tiny ones have Tr rho^2 = 0.49. One needs Tr rho^3 as well.) What is needed beyond soft properties is a quantitative statement about SU(2) at the scale of the box (6.4).
I would look for it in the block theory (2.2) with b = D/2, that is on 2^4 and 4^4 blocks, where the difference between "one level" and "at most two" is one sign in a finite-dimensional integral.
(b) *A cheap numerical test.* Measure E_{2D}[(-1)^Q] and the ratio Z^{12,34}/Z on periodic boxes against D sqrt(sigma), with a smoothed charge. (4.1) then gives a rigorous-type lower bound for the size at which the box condition can begin to hold, and shows whether the topological part or the glueball part is the bottleneck. My guess: the glueball part, D near 3.2/sqrt(sigma), against 1.1/sqrt(sigma) from (4.1) and 0.98/sqrt(sigma) from (3.4).
(c) *Explicit constants in Theorem FL for m = 2 to 7,* now that it gives a string tension as well as a gap. Five sides per axis are enough to separate two levels (work/calc/spurious_two_level.py); for the application one needs a stable version.
(d) *A charge rule for which one time step is positive at every theta,* to remove the restriction to even sides. The companion theory of 5.1 has one, with a weight that vanishes at one point; in the analogous 2D U(1) theory this is impossible if the weight has no zeros (referee 11).
