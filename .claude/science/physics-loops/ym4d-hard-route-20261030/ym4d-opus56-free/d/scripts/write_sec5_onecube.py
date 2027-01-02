# Builds the one-cube version of Section 5 from the round-13 backup (old text) and new text.
import os,re,sys
base=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
old=open(os.path.join(base,'work','bak','round13','sec5.md')).read()
def between(a,b,incl_b=False):
    i=old.index(a); assert old.count(a)==1,(a,old.count(a))
    j=old.index(b,i); return old[i:j+(len(b) if incl_b else 0)]
def rep(t,a,b,n=1):
    assert t.count(a)==n,(a,t.count(a)); return t.replace(a,b)

# ---------------- 5.1 -----------------
s51=between('## 5. Route T','### 5.2 Theorem 7')
s51=rep(s51,"""I have now worked through sections 127, 128, 631 to 634 and 644 to 659 of that draft. I found no error in the way that leads from a periodic cube to the twisted boxes. Sections 5.2 and 5.3 state and prove this way in a form of their own, in which everything that is needed from a construction is a list of hypotheses, and the only estimate among them concerns periodic cubes of two sizes. Section 5.4 says what is due to the draft, what is different here, and where the hypotheses come from.""",
"""I have worked through sections 127, 128, 631 to 634 and 644 to 659 of that draft and found no error in the way that leads from a periodic cube to the twisted boxes. Sections 5.2 and 5.3 reach the same conclusion by a shorter way. Everything that is needed from a construction is a list of hypotheses, and the only estimate among them concerns one periodic cube. Section 5.4 says what is due to the draft, what is different here, and where the hypotheses come from.""")

# ---------------- 5.2 -----------------
s52="""### 5.2 Theorem 7: from one periodic cube to the thin twisted torus

*Boxes.* Level zero is the lattice Z^4. For an integer d >= 1 the fine lattice is (1/d) Z^4. It carries Wilson's action with coupling beta_d. A box Lam has integer sides l_1, ..., l_4 and volume v = l_1 l_2 l_3 l_4. For a, b in {0,1} a field on Lam with twist (a,b) is an SU(2) field U on the oriented links in R^4, U(-e) = U(e)^{-1}, with periods l_2, l_4 in the directions 2, 4 and

  U(e + l_1 e_1) = (-1)^{a eps_2(e)} U(e),  U(e + l_3 e_3) = (-1)^{b eps_4(e)} U(e),  eps_j(e) = floor(y_j/l_j) - floor(x_j/l_j) for e from x to y.

Its plaquettes are periodic, and the action counts each of them once. Z^{ab}(Lam) is the partition function of Wilson's action on the fine lattice, P the normalised law. For l_1 = l_2 = n/d, l_3 = M_3/d, l_4 = M_4/d the number Z^{1b}(Lam) is Z^b(M_3, M_4) of Section 2 with thin side n. A single twist in another coordinate plane is defined in the same way. The same definitions are used on Z^4 itself, with u in place of U.
A *central gauge transformation* changes U(x,y) to si(x) U(x,y) si(y), si = +-1. Only those are used whose si is constant on the cells x + [0,1)^4, x in Z^4, so that they also act on the fields u on Z^4. *Seeds* on Lam are independent uniform variables in [0,1], one for each site of Z^4 in Lam, continued periodically.

*Cube data.* Let s >= 2 be an even integer, B >= 3 and L = log B. Cube data of side s, radius r and strength B, for given d and beta_d, consist of a number c_X and of measurable functions of a fine field U and seeds xi, namely a field u = u(U, xi) on the links of Z^4 and numbers zeta_x = zeta_x(U, xi) in [0,1], x in Z^4, together with measurable functions phi_x(u, zeta) and f_x(u) >= 0, x in Z^4. They have the following properties.

- (S1) The values of u and zeta at x depend only on the links and seeds at distance <= r from x; phi_x and f_x depend only on (u, zeta) and u at distance <= r from x. The map (U, xi) -> (u, zeta) and the family phi commute with the translations by s Z^4, the family f with those by Z^4. f is gauge invariant. If a central gauge transformation is applied to U, then u undergoes the same transformation and zeta does not change; phi does not change if a central gauge transformation is applied to u.
 (So on a box with sides in s Z and any twist, u is a field with the same twist, and zeta, phi_x, f_x are periodic.)
- (S2) Let Lam be a box with sides in s Z, with any twist. Put f_Lam = sum_{x in Lam} f_x, Z*(Lam) = int e^{-f_Lam(u)} du, and let P* be the law e^{-f_Lam} du/Z*(Lam). Let pi = P* x dzeta be the law of u with the law P* and independent uniform zeta_x, and S = sum_{x in Lam} phi_x. If U has the law P and the seeds xi are independent, then the pair (u, zeta) has the law

  dQ = (Z*(Lam)/Z(Lam)) e^{S(u, zeta)} dpi.     (5.1)

- (C) On the periodic cube X of side s, without twist, |S - c_X s^4| <= B^{-1/4} except on a set of Q-measure <= exp(-L^2), and except on a set of pi-measure <= exp(-L^2).
- (G1) f_x(u) >= c_1 B sum_p |1 - u_p|^2, over the six plaquettes p with lowest corner x.
- (G2) If |1 - u_p| <= tau <= r^{-K_0} for all plaquettes at distance <= r from x, then |f_x(u) - (beta/2) q_x(cu_x)| <= B r^{K_0} tau^3. Here B/2 <= beta <= 2B; cu_x(p) is the logarithm of u_p, transported to x along the coordinate path; and the q_x are translates of one quadratic form q_x >= 0 which is the identity on colours.
 For y with finite support sum_x q_x(y) = <y, W y>, where W is a convolution on Z^4 with a real 6 x 6 matrix kernel; its symbol satisfies c_2 <= W(q) <= C_2, |d^alpha W(q)| <= C_2 for |alpha| <= 5, and W(0) is a multiple of the identity. (So 0 <= q_x(y) <= <y, W y> <= C_2 |y|^2. The condition on W(0) is used in Step 2 (a), and it cannot be dropped there: without it h has no limit at 0, and the sums over shifted grids differ by a constant of order one.)

In words: the fine theory is described from level zero upwards. u is a field of an explicit weakly coupled model P*, zeta is the noise from which the finer levels are drawn by local rules, and S is the logarithm of the likelihood ratio of the true law and this description, an exact sum of local terms. On the periodic cube it is almost constant. (S2) is an identity. (G1), (G2) speak about an explicit function at level zero. (C) is the only estimate on the fine theory, and it concerns one periodic cube alone.
(For d = 1 the data u = U, zeta = xi, phi = 0, f = the density of Wilson's action, B = beta_1, satisfy all of this trivially.)

**Theorem 7 (PROVED, an implication).** Fix c_1, c_2, C_2, K_0, K, put P_0 = 10K + 3, and fix P_2 >= P_0. For every integer m >= 1 and eta > 0 there is B_0 such that the following holds for all B >= B_0, all d >= 1 and all beta_d.
Suppose that s is even, L^{P_0} <= s <= L^{P_2}, and that there are cube data of side s, strength B and radius r <= L^K. Then for the thin side n = 2sd

  | Phi_+(n; m n; beta_d) - Phi_G(2sm) | <= eta,

where Phi_G is the Gaussian quantity in (2.2) with 2s in place of n. Moreover, on the box with the sides (2s, 2s, 2sm, 2sm) and the twist (1,0) the laws Q and pi differ by at most eta in total variation.

Phi_G(4n') <= 0.0030 for n' >= 2 (Remark 1 in Section 2.3). So (UV-tw) holds with m = 4. With Step 4 of Section 2.2:

**Corollary 7.1.** Let B >= B_0 and s be fixed, and let d_j -> infinity be refinements for which the data of Theorem 7 exist. In units of level zero the thin side is 2s. Then for ALL j and ALL base sides >= 8 s the flip-even gap is at least log(50/13)/(8 s), and Proposition 5 (ii) applies. For every eta in (0,1) let m(eta) be the integer of Lemma 2.1. There is B_0(eta) such that for B >= B_0(eta) the gap is at least (1 - eta) omega_{2s} for all base sides >= 2 s m(eta), hence also in the infinite-base state; here omega_{2s} = pi/(2s) up to a relative error O(s^{-2}). (Use Theorem 7 with m = m(eta), and Theorem 1 with a = (2 s m(eta), 2 s m(eta)). For base sides between 8 s and 2 s m(eta) only the first bound is proved.)

This is a statement at one fixed physical size, with two large directions, whose constants do not depend on the cutoff.

"""

# ---------------- 5.3 intro, step 1 -----------------
s53a="""### 5.3 Proof of Theorem 7

*Plan.* On the twisted box the explicit model P* has isolated vacua and a spectral gap that is polynomial in s. By reflection positivity, events in a small region that are very unlikely on the cube X are very unlikely on the twisted box (Step 1). One such event is that S changes noticeably when the field is redrawn at one link. So the square root of dQ/dpi is almost invariant under all local moves, and a variance inequality for P*, in which powers of s may be lost, makes it almost constant (Steps 2 (f) and 5): Q and pi are close. The constant value of S is found under the explicit law (Step 3).

C and c are positive constants that depend only on the constants fixed in the theorem and on m; their values change. o(1) is meant for B -> infinity, uniformly in d. r and s are at most powers of L, and s >= L^3. So B^{-a} s^C = o(1) for all a, C > 0, and s^C absorbs powers of r and L. All boxes have sides in s Z, at most Cs.

**Step 1 (from the cube to larger boxes).** Let i be a direction and T_i Wilson's transfer operator of a box in this direction, divided by its largest eigenvalue (Section 2.1). It depends only on the cross-section; a twist in a plane that does not contain i belongs to the cross-section. Put M_i(N) = Tr T_i^{dN}, N the length in units of level zero. M_i(N) >= 1 decreases in N.
Let sig be 1 or the flip, which multiplies by -1 the links in a direction j that cross a hyperplane y_j = const in l_j Z. sig commutes with T_i (Section 2.1). The box of length N with the closing sig has the partition function M_i^sig(N) = Tr(T_i^{dN} sig) > 0, up to the power of the eigenvalue; for the flip it is the box with a twist in the plane (i,j).

**Lemma 7.2 (transfer).** Let 0 <= A <= 1 be a function of the links and seeds between the slices y_i = j_0 and y_i = j_0 + s/2, j_0 in Z. For a fixed cross-section let E_s be the mean in the box of length s with closing 1, and E_N^sig the mean in the box of length N >= s with closing sig. Then

  E_N^sig[A] <= (M_i(s)/M_i^sig(N)) (E_s[A])^{1/2}.     (5.2)

*Proof.* The seeds are independent of the field. Include them in the states: a state x is the list of the links and seeds of a slice y_i = j, j in Z, and one step is T = T_i^d x (projection onto the constants in the seeds); this does not change the traces. Let t = s/2, let K_n(x,y) be the kernel of T^n, and A(x,y) the conditional mean of A, given the states x and y in the two slices. A(x,y) is the same in both boxes, because given x and y the law of what lies between them does not depend on the rest. K_n is symmetric, and A(x,y)^2 <= A(x,y). So by the Cauchy-Schwarz inequality

  M_i^sig(N) E_N^sig[A] = int int A(x,y) K_t(x,y) K_{N-t}(y, sig x) dx dy <= (int int A K_t^2 dx dy)^{1/2} (int int K_{N-t}(y,x)^2 dx dy)^{1/2} = (M_i(s) E_s[A])^{1/2} M_i(2N - s)^{1/2},

and M_i(2N - s) <= M_i(s), as N >= s. []

(This is Lemma 207 of the draft. It uses only that the number M_i(s) is not too large.)

"""

# ---------------- step 2 (a)-(e) from the old text -----------------
s2=between('**Step 2 (level zero).**','**Step 3 (lower bound in a twisted box).**')
s2=rep(s2,' = (1 + o(1)) 2 exp(v (log kappa(beta) - (3/2) h_0)) / det L_0.     (5.6)',' = (1 + o(1)) 2 exp(v (log kappa(beta) - (3/2) h_0)) / det L_0.     (5.3)')
s2=rep(s2,"""
For the twist (1,1) there is no field with max_p |1 - u_p| <= c s^{-2} (Proposition 2.2 (i)), so by (G1) Z*(Lam) <= exp(-c B s^{-4}).""","")
s2=rep(s2,'sup_{g^} det(H_{g^})^{-1/2} + e^{-5vL},     (5.7)','sup_{g^} det(H_{g^})^{-1/2} + e^{-5vL},     (5.4)')
s2=rep(s2,'/ det(D_0* D_0)^2,  Q_0 = d^* W^ d^ + D_0 D_0*.     (5.8)','/ det(D_0* D_0)^2,  Q_0 = d^* W^ d^ + D_0 D_0*.     (5.5)')
s2=rep(s2,'With (a) and (5.8), log det H','With (a) and (5.5), log det H')
s2=rep(s2,'Insert this in (5.7). []','Insert this in (5.4). []')
assert '(5.6)' not in s2 and '(5.7)' not in s2 and '(5.8)' not in s2 and 'S*' not in s2, [m for m in ('(5.6)','(5.7)','(5.8)','S*') if m in s2]

s2f="""(f) *Local moves and a variance inequality.* Let Lam be a box as in (b), with the twist in the plane (1,2), and pi = P* x dzeta on it. Three kinds of *moves* lead from x_0 = (u, zeta) to a random x_1:
 at a link l, u_l is drawn again from its conditional law under P* given the other links; at a site x, the gauge rotation at x by an independent Haar distributed element is applied to u; at a site x, zeta_x is drawn again.
Each of them is reversible with respect to pi. For psi in L^2(pi) let Dir(psi) be the sum over all 6v moves of E|psi(x_0) - psi(x_1)|^2, where x_0 has the law pi. Let tau = s^2 (C_3 L/B)^{1/2}, and let G be the set of the fields with |1 - u_p| <= tau for all plaquettes p. If C_3 is large, P*(G^c) <= e^{-s}, by (G1) and (5.3).

**Lemma 7.3.** Let psi in L^2(pi) be invariant under the flips of the 3-links on a hyperplane y_3 = const and of the 4-links on a hyperplane y_4 = const. Then there is a number c_psi with

  int 1_G |psi - c_psi|^2 dpi <= s^C ( Dir(psi) + int 1_{G^c} psi^2 dpi + e^{-c L^2} int psi^2 dpi ).     (5.6)

*Proof.* *Coordinates.* Let T be the comb tree of Section 2.2, Step 3 (i): v - 1 links, none of them crossing. Let N_T be the space of the su(2)-valued functions y on the 3v + 1 links outside T, with the l^2 norm, V = V^{(1,1)}, and e^y V the field with the values e^{y_l} V_l outside T and 1 on T.
Let H be the operator of the quadratic form <d_V y, W_V d_V y> on N_T, and (t om)_l = om - V_l om V_l^{-1} for om in su(2), l outside T. Up to the sign t om is the covariant gradient D om of the constant function om. So H t = 0. t om vanishes except on the links that cross in the directions 1 and 2, hence c s^3 |om|^2 <= |t om|^2 <= C s^3 |om|^2.
On the complement of ran t, H >= s^{-C}: write y = D phi + a with D* a = 0. Then <y, H y> >= c_2 |d_V a|^2 = c_2 <a, L_0 a> >= c s^{-2} |a|^2. On T we have D phi = -a, so phi differs from phi(0) by at most s^C |a|, and y + t phi(0) = a + D(phi - phi(0)) is at most s^C |a|. If y is orthogonal to ran t, then |y| <= |y + t phi(0)|.
Let P_t be the projection onto ran t, kap = s^{-K_2}, H' = H + kap P_t, and gam the centred Gaussian law on N_T with covariance (beta H')^{-1}. Under gam the parts P_t y and y_o = (1 - P_t) y are independent. Let

  Y = { |P_t y| <= L (beta kap)^{-1/2},  |y_o| <= s^{K_3} B^{-1/2} },   Y_0 = the same set with both bounds divided by C_4.

K_3, C_4 and K_2 are large and are chosen in this order, with K_2 > 2K_3 + 10. Then gam(Y^c) and gam(Y_0^c) are <= e^{-c L^2}. On Y we have |y| <= s^C B^{-1/2}; so by (G2) f_Lam(e^y V) = (beta/2) <y, H y> + o(1), and the density of the Haar measure in the coordinates y is constant up to a factor 1 + o(1).

 *(i) The law of g.(e^y V).* Let Phat be the product of the Haar measure on SU(2)^v (variable g), gam and dzeta. Claim: the image of 1_Y(y) Phat under (g, y, zeta) -> (g.(e^y V), zeta) has a density with respect to pi which is <= 4 + o(1) everywhere, and >= 4 - o(1) on G_V, the set of the fields in G that belong to the vacuum V. On G_V the image of 1_{Y minus Y_0}(y) Phat has a density <= e^{-c L^2}.
 (By Section 2.2, Step 3 (i), G is the disjoint union of four sets, one for each vacuum V^h; the flips permute them; and the u in G_V are of the form g.(e^y V) with |y| <= C s^4 tau.)
 P* is the image of (Haar measure) x e^{-f_Lam(w)} dw/Z*(Lam) under (g, w) -> g.w, where w runs over the fields that are 1 on T, and the second factor is invariant under constant rotations w -> c.w. Let om_0(e^y V) = 1_Y(y) exp(-(beta kap/2) |P_t y|^2), om_0 = 0 at all other w, and om(w) = int om_0(c.w) dc over c in SU(2). Then for F >= 0 and a constant A_1

  int 1_Y(y) F(g.(e^y V)) dPhat = (1 + o(1)) A_1 int int F(g.w) om_0(w) e^{-f_Lam(w)} dw dg = (1 + o(1)) A_1 int int F(g.w) om(w) e^{-f_Lam(w)} dw dg;

 for the last step replace (g, w) by (g c^{-1}, c.w) and average over c. So the density is A_1 Z*(Lam) om(w) at u = g.w, up to a factor 1 + o(1).
 Let om(w) be nonzero. Since om(c.w) = om(w), we may assume w = e^{y'} V with y' in Y. If also c.w = e^y V with y in Y, then c commutes with i and j up to s^C B^{-1/2}. So c = +-e^x with |x| <= s^C B^{-1/2}, and y = y' + t x + O(s^C B^{-1}); the last term changes beta kap |P_t y|^2 only by o(1). Therefore om(w) <= (1 + o(1)) om_1 with om_1 = (1/pi^2) int exp(-(beta kap/2) |t x|^2) dx, x in R^3.
 If g.w is in G_V, we may take |y'| <= C s^4 tau. This is far below the bounds in Y_0, so y is in Y_0 as soon as |P_t y| <= L (beta kap)^{-1/2}/C_4. Hence om(w) >= (1 - o(1)) om_1, and the part of the integral that comes from Y minus Y_0 is <= e^{-c L^2} om_1.
 The support of om lies near the vacuum V and has three disjoint copies under the flips, so its P*-measure is at most 1/4, while P*(G_V) = P*(G)/4 = 1/4 - o(1). The total mass Phat(Y) is 1 - o(1). So A_1 Z*(Lam) om_1 = 4 + o(1), and the claim follows.

 *(ii) One link.* For l outside T let y^l be y with the component y_l drawn again from its conditional law under gam. Claim: if y is in Y_0, then y^l is in Y except with probability e^{-s}; if y and y^l are in Y, then the density of this conditional law at the new value is at most 1 + o(1) times the density, in the same coordinate, of the value that the move at l gives to u = g.(e^y V).
 First part: y^l - y is the sum of -(H'_ll)^{-1} (H' y)_l and of a centred Gaussian variable with covariance (beta H'_ll)^{-1}, where 6 c_2 <= H'_ll <= C and |(H' y)_l| <= C |y_o| + kap |P_t y|. So |y^l - y| <= (C/C_4 + 1/4) s^{K_3} B^{-1/2} except with probability e^{-s}, and this is far below L (beta kap)^{-1/2}.
 Second part: let R = s^{K_3 + 1} B^{-1/2}. If y and y^l are in Y, then |y^l - y| <= R/2, because |P_t y'| <= C s^{-3/2} |y'| for y' supported on l. Let y' differ from y only at l, by at most R. Then beta kap |P_t y'|^2 differs from beta kap |P_t y|^2 by at most 3 beta kap L (beta kap)^{-1/2} R = o(1), and f_Lam(e^{y'} V) = (beta/2) <y', H y'> + o(1). So up to normalisation and factors 1 + o(1) both densities are exp(-(beta/2) <y', H y'>) there.
 The integral of the first one over all y'_l is at least the part with |y' - y| <= R. That of the second one is at most 1 + o(1) times the same part, plus the contribution of the values with |y' - y| > R. There a plaquette p at l has |1 - u_p| >= c R, because |1 - u_p| <= C s^{K_3} B^{-1/2} at y; so f_Lam >= c s^{2K_3 + 2}, and this contribution is negligible, since the first part is at least c beta^{-3/2} exp(-C s^{2K_3}).

 *(iii) A variance inequality for gam.* For F in L^2(gam), Var F <= (|H'|/lambda_min(H')) sum_{l outside T} E Var_l F <= s^C sum_l E Var_l F, where Var_l is the variance under the conditional law of y_l given the other components.
 Proof: let q_l be the orthogonal projection, in the space of the linear functions of y, onto those that do not depend on y_l. The conditional expectation given the other components acts on the n-th Hermite chaos, the symmetric tensors of order n, as the n-th tensor power of q_l, and 1 - q_l^{(x) n} >= (1 - q_l) (x) 1 (x) ... (x) 1. So it is enough to have sum_l (1 - q_l) >= lam on the linear functions, with lam = lambda_min(H')/|H'|.
 For F = <b, y>, sum_l E Var_l F = sum_l <b_l, (beta H'_ll)^{-1} b_l> >= |b|^2/(beta |H'|), and Var F = <b, (beta H')^{-1} b> <= |b|^2/(beta lambda_min(H')).

 *(iv) Conclusion.* Let F(g, y, zeta) = 1_Y(y) psi(g.(e^y V), zeta) and c_psi = int F dPhat. The variance on a product space is at most the sum, over the factors, of the mean variance in one factor. With (iii)

  int |F - c_psi|^2 dPhat <= sum_x E Var_{g(x)} F + sum_x E Var_{zeta_x} F + s^C sum_{l outside T} E Var_l F.

 To draw g(x) again is the gauge move at x. So by (i) the first two sums are at most 3 Dir(psi). In E Var_l F = (1/2) E|F(y) - F(y^l)|^2, the part where y and y^l are both in Y is, by (ii) and (i), at most 3 times the contribution of the move at l to Dir(psi). The part where exactly one of them is in Y is int 1_Y(y) 1(y^l not in Y) psi^2 dPhat. By (ii) and (i) this is at most e^{-s} int 1_Y psi^2 dPhat + int 1_{Y minus Y_0} psi^2 dPhat <= e^{-c L^2} int psi^2 dpi + 5 int 1_{G^c} psi^2 dpi, because the fields near V which are not in G_V are not in G.
 On the other side, int |F - c_psi|^2 dPhat >= int 1_Y |psi - c_psi|^2 dPhat >= 3 int 1_{G_V} |psi - c_psi|^2 dpi. The flips carry G_V to the other three parts of G. []

"""

# ---------------- step 3 from the old text -----------------
s3=between('**Step 3 (lower bound in a twisted box).**','**Step 4 (upper bounds and traces).**')
s3=rep(s3,"""**Step 3 (lower bound in a twisted box).** Let Lam be a box with sides in s Z, at most Cs, with a twist in one plane. Then log Z(Lam) >= c_X v + log Z*(Lam) - o(1).

*Proof.* I show that S* = c_X v + o(1) with probability 1 - o(1) if u has the trial law of (c) (without the restriction on Y) and the seeds are independent. Then (5.1) with g = 1, dP* >= (1 - o(1)) dP_tr and the restriction to this event give Z/Z* = E_{P*}[e^{S*}] >= (1 - o(1)) exp(c_X v - o(1)). The four vacua V^h differ on Z^4 by central gauge transformations, so by (S1) we may take V^h = V.""",
"""**Step 3 (the value of S on a twisted box).** Let Lam be a box with sides in s Z, at most Cs, with a twist in one plane. Then S = c_X v + o(1) except on a set of pi-measure o(1), and log Z(Lam) >= c_X v + log Z*(Lam) - o(1).

*Proof.* The second statement follows from the first, because (5.1) has total mass 1, that is, Z(Lam)/Z*(Lam) = int e^S dpi. For the first statement let u have the trial law of (c) (without the restriction on Y) and let the seeds zeta be independent. By (c) this law differs from pi by o(1) in total variation. The four vacua V^h differ on Z^4 by central gauge transformations, so by (S1) we may take V^h = V.""")
s3=s3.replace('S*(X)','S(X)').replace('S*(Lam)','S(Lam)').replace('phi*','phi')
s3=rep(s3,'By (e) and (C) the same holds on X:','By (e) and (C) the statement holds on X:')
assert 'S*' not in s3,[s3[m.start()-60:m.start()+60] for m in re.finditer(r'S\*',s3)]

# ---------------- step 4 -----------------
s4="""**Step 4 (free energies and traces).** (a) For every untwisted box Lam with sides in s Z, at most Cs: |log Z(Lam) - (c_X + b_X) v| <= C L.
(b) M_i(s) <= B^C for every direction i and every cross-section with sides in s Z, at most Cs, without twist or with a twist in one plane.

*Proof.* (a) (5.1) and (C) give Z*(X)/Z(X) = int e^{-S} dQ >= (1/2) exp(-c_X s^4 - 1), so by (d) log Z(X) <= (c_X + b_X) s^4 + C L. For a fixed cross-section (Tr T_i^N)^{1/N} decreases in N. So v^{-1} log Z(Lam) decreases in every side, and log Z(Lam) <= (v/s^4) log Z(X).
From below, Z(Lam) >= Z^{tw}(Lam) for a twist in one plane, because Z^{tw} = Tr(T_i^{l_i d} sig) for a direction i in this plane; use Step 3 and Step 2 (b).
(b) As M_i(2s) <= M_i(s), log M_i(s) <= 2 log M_i(s) - log M_i(2s) = 2 log Z(l_i = s) - log Z(l_i = 2s). Bound the first term by (a) (Z^{tw} <= Z if there is a twist), and the second from below by (a), or by Step 3 and Step 2 (b) if there is a twist. The volume terms cancel. []

"""

# ---------------- step 5 -----------------
s5="""**Step 5 (the twisted boxes).** Let 2 <= k <= C be an integer and Lam the box with sides (2s, 2s, ks, ks). Then, with the twist (1,0) on Lam,

  ||Q - pi||_TV <= s^C B^{-1/4},     (5.7)
  log Z^{10}(Lam) = c_X v + log Z*^{10}(Lam) + o(1),   Z^{11}(Lam) <= e^{-c L^2} Z^{10}(Lam).     (5.8)

*Proof.* *On the cube X.* By (5.1) and (C), 1 >= Q(|S - c_X s^4| <= B^{-1/4}) >= (1 - e^{-L^2}) (Z*(X)/Z(X)) exp(c_X s^4 - B^{-1/4}). So dQ/dpi <= 2 on this set, and for every event E on X

  Q(E) <= 2 pi(E) + e^{-L^2}.     (5.9)

 - For every plaquette p, Q(|1 - u_p| > tau) <= 3 e^{-L^2}. Indeed on this event f_X >= c_1 B tau^2 >= 5 s^4 L, and P*(f_X >= 5 s^4 L) <= e^{-5 s^4 L}/Z*(X) <= e^{-s}, because Z*(X) >= (Bs)^{-C} exp(b_X s^4) by (e) and b_X >= -(9/2) L - C.
 - Let x_0 have the law Q and let x_1 arise from it by a move (defined on X as in Step 2 (f)). Then |S(x_1) - S(x_0)| <= 2 B^{-1/4} except with probability 4 e^{-L^2}. Indeed pi is invariant under the move, so (5.9) holds for the law of x_1 too; use it for the event |S - c_X s^4| > B^{-1/4}, and (C) for x_0.

 *Transfer.* The conditional probability of either event, given (U, xi), is a function 0 <= A <= 1 of the links and seeds in a cube of side at most 8r + 8 < s/2 - 1, and it is the same function on all boxes: a move changes only the phi_x at distance <= r + 1 from its place, and it uses only the f_x at such distances. The box Lam with the twist (1,0) arises from X in four steps,

  (s,s,s,s) -> (s,s,ks,s) -> (s,s,ks,ks) -> (s,2s,ks,ks) -> (2s,2s,ks,ks),

 the last one with the flip of the 2-links. Use (5.2) each time. M_i(s) <= B^C by Step 4 (b), and M_i(N) >= 1; in the last step M_1^sig(2s) >= Z^{10}(Lam)/Z^{00}(Lam) >= B^{-C} by Step 3, Step 4 (a) and Step 2 (b). So a mean <= 4 e^{-L^2} on X becomes a mean <= B^C e^{-L^2/16} on Lam. Hence for the law Q on Lam

  Q(G^c) <= e^{-c L^2},  and every move changes S by more than 2 B^{-1/4} with probability <= e^{-c L^2}.     (5.10)

 *The square root of the density.* On Lam let psi = (dQ/dpi)^{1/2} = (Z*/Z)^{1/2} e^{S/2}, so int psi^2 dpi = 1. The flips of the 3-links and 4-links on a hyperplane are central gauge transformations on Z^4, so they leave pi and psi invariant. For a move, by reversibility,

  E|psi(x_0) - psi(x_1)|^2 = 2 E[(psi(x_0) - psi(x_1))^2; psi(x_1) < psi(x_0)] = 2 E_Q[(1 - e^{(S(x_1) - S(x_0))/2})^2; S(x_1) < S(x_0)] <= 2 (B^{-1/2} + e^{-c L^2}),

 where x_0 has the law pi in the first two terms and the law Q in the third, and (5.10) was used. So Dir(psi) <= s^C B^{-1/2}, and by Lemma 7.3 and (5.10) int 1_G |psi - c_psi|^2 dpi <= s^C B^{-1/2}. As int 1_G psi^2 dpi = Q(G) and pi(G) are 1 - O(e^{-c L^2}), it follows that |c_psi - 1| <= s^C B^{-1/4}. Hence ||Q - pi||_TV = (1/2) int |psi^2 - 1| dpi <= s^C B^{-1/4}, which is (5.7).
 So (Z*/Z) e^S = 1 + o(1) except on a set of small pi-measure. By Step 3, S = c_X v + o(1) except on such a set. This gives the first half of (5.8).

 *Second twist.* By Section 2.2, Step 3 (i), every field u on Lam with the twist (1,1) has a plaquette with |1 - u_p| >= c s^{-2} > tau. The same transfer without the step in direction 4 shows that |1 - u_p| > tau has probability <= e^{-c L^2} on the box (2s,2s,ks,s) with the twist (1,0). Now use (5.2) in direction 4 with N = ks, where the cross-section has the twist in the plane (1,2) and sig is the flip of the 3-links. Summing over the plaquettes, 1 <= 6v B^C e^{-c L^2}/M_4^sig(ks). So Z^{11}(Lam)/Z^{10}(Lam) = M_4^sig(ks)/M_4(ks) <= M_4^sig(ks) <= e^{-c L^2}. []

**Step 6 (end).** By (5.8) and (5.3), log Z_+(Lam) = log((Z^{10} + Z^{11})/2) = v (c_X + log kappa(beta) - (3/2) h_0) - log det L_0(Lam) + o(1) for the boxes with k = 2m and k = 4m. The first term is a constant times the volume; it cancels in Phi_+ = 4 log Z_+(k = 2m) - log Z_+(k = 4m). What remains is Phi_G(2sm) + o(1), with thin side 2s in (2.2). The last statement of the theorem is (5.7) for k = 2m. []

*Checks.* The identity (5.5), the determinant v ta^2 and the uniformity in th of the sums in (a) were tested on small tori (script `work/scripts/check_thm7_level0.py`): (5.5) for one colour with random phases, W = 1 and W = 1 + alpha lap, to 10 digits. The inequality (5.2) was tested exactly on random finite chains, with and without a flip, also for the functions A that are worst for the quotient of the two laws (script `work/scripts/check_transfer.c`): 624 000 cases, no violation, and equality occurs.
The relation A_1 Z*(Lam) om_1 = 4 in Step 2 (f), combined with (5.3), becomes the exact identity det(H on the complement of ran t) det(L_0)^2 = det(t* t) det(Q_V). It holds to 10^{-12} on 8 twisted boxes up to 4^4, for every colour, with W = 1 and W != 1 (script `work/scripts/check_tree_gauge.c`). This is an independent test of (5.3), prefactor included. The smallest eigenvalue of H on the complement of ran t is 0.14 on 2^4 and 0.008 on 4^4.

"""

s54="""### 5.4 Where the hypotheses come from, credit, and limits

1. *Status of the hypotheses (CITED; audited once, no failing step found).* The draft claims all of them for the public construction (OpenAI's November release), for every compact simple group.
   Its Lemma 1094 (section 631) compares two laws on the whole history (the fields on all levels with their tags): the one that the fine theory produces by blocking, and the one that is drawn from the explicit model at level zero by local reverse rules. The quotient is exp(S - log Z + log Z*) with an exact sum S of local terms, and on the periodic cube |S - c_X s^4| <= B^{-1/4} under both laws, up to probability exp(-L^H), for any H, with a radius L^K where K does not depend on the size of s. This gives (S2) and (C), with zeta = the seeds of the reverse rules: given a history these seeds are independent from cell to cell, and the conditional law of the seed of a cell depends only on what the rule reads and draws in this cell; so they can be drawn by a local rule as well.
   Sections 611, 625, 631 and 635 give (G1), (G2) (the function at level zero is the one before clipping, so (G1) holds for large plaquettes too). Behind them stand sections 62 to 67, 77, 129 and 621, and the release.
   In round 8 a fresh subagent went through Lemma 1094 and what stands behind it, line by line and against the release, looking for a step that fails; I read the same parts. No step fails. What a reader has to know:
   - *Which statement of the release is used.* Its internal theorem (`himalayasV` in `Extension/UV/Canon/Finish.lean`; the same order of quantifiers in `Integration/WilsonThermometerWeakMatrixClock.lean`) has this form: after the stages, block sizes L_j and "delays" are fixed, for EVERY admissible number B, the coupling at level zero (every sufficiently large B is admissible, `Bar.exists_above`), and every list of requests W there is a longer list Z such that for EVERY calendar that satisfies Z the exact representation holds with all its bounds, for every number of steps and every period of the calendar. It is proved in Lean, which neither the auditor nor I ran.
   - *Large B with short periods.* What is needed is a calendar for this B whose periods begin at a power of L. An earlier version of this file said that the release's proof has to be run again for this. That was wrong: the calendar is ours to choose, and its existence is the following arithmetical statement (Lemma 1072 of the draft; I derived it again).
     *Lemma (calendars).* Fix the data that are chosen before B, with first stage j_0. There are B_1, C_0 such that for every admissible B >= B_1, every list Z of requests, every m_* and every integer M >= Z.minLength + C_0 L^{C_0} there is a calendar that satisfies Z, stays in the stage j_0 for the first m_* steps, and has the periods 4(M + i + 1), i = 0, 1, 2, ...
     *Proof.* Take the proof of `Wait.engine` (`PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Pane/Divisors.lean`) with two changes. First, in the call of `Program.exhaust` replace b(i - 1) by max(b(i - 1), m_*); this only delays the later stages. Second, the volume condition on the first stage reads bill(j_0, x) <= 4(M + i + 1) e^x, where e^x is the product of the block sizes used so far. The original proof drops e^x and takes for M the maximum of the bills over the whole stage. Keep it: with c = ceil(log^2(B + g x)), g the slope of the running coupling, and c' the same number at x + log L_{j_0}, bill(j_0, x) = shells (1 + c + c')^{growth} + 100(c + 1) + const (`Price/Length.lean`), with shells, growth and const fixed before B. As log(B + g x) <= L + log(1 + g x), bill(j_0, x) <= C_0 L^{C_0} e^x for all x >= 0. Nothing else changes. []
     One thing is read off from the source and not from a statement: the theorem says only that Z is longer than W, not that the least period in Z is that of W. I followed all constructions of lists of requests on the way to the theorem. They copy the field `minLength` or take the maximum of two such fields; the one place that raises it (`Progress/JOINT_CALENDAR/Period.lean`) is not on this way. So W.minLength = 0 gives Z.minLength = 0.
   - One estimate is used at l. 36215 of the draft and stated nowhere: the locality of one step backwards for the early levels, for large cells, with the error exp(-L^{H+3}). The auditor closed this gap by a few lines from the lemmas that are there; I checked them.
   - Until round 12 the theorem needed a second cube, of half the side, at the same bare coupling. For this the draft has to compare the running couplings of two periods (its sections 73 to 76 and 624), with constants that do not grow with B; that part the auditor had taken partly on trust. It is no longer used.
   So the honest status of Corollary 7.1 is: PROVED given cube data; that cube data exist along the release's trajectories is a claim of the draft that has survived one audit, by language models only.
2. *Central gauge transformations.* The draft has the invariance of the reverse description only in law and repairs this by a coupling on the cover (Lemmas 1126, 1127). One can choose the samplers equivariant instead: let a central gauge transformation of level zero act on finer levels by si(x) = si(ancestor of x). The forward sampler is built from path products and commutes with it. For the reverse one, note that on the links and tags that a sampler reads in a patch this finite group acts freely up to the constants, which act trivially; so one can sample on a fundamental domain and transport. Then (S1) holds as stated, and the lift to Lam^ in Step 3 is immediate.
3. *Credit.* Due to the draft: the two-way sampling with an exactly additive log likelihood; the transfer lemma (its Lemma 207); the comparison of two laws by a variance inequality for the square root of the density, in its Lemma 1088, where gradients and the smoothness of the release's densities are used and the holonomies are held fixed; the path of local replacements with a Gaussian trial law (Lemma 1098); the lift to a cover (Lemma 1127).
   Different here: the separation from the construction; the observation that on the twisted box, where no holonomies are left, local moves and the transfer lemma alone give the full law and with it the partition function, so that only one cube is needed. The draft transfers the sum S itself from the cube, by loops of four bridges and a mixed difference, with a second cube and a chain of lemmas on lengthening, closing and cutting (Theorems 313, 316, Lemmas 1095, 1113, 1118, 1128); the versions of this file up to round 12 did the same.
   Also different: the trace bound from monotone densities (Step 4); the trial law through the tube of Section 2; (5.5) in place of a cutoff argument; one real coordinate compared by a one-dimensional quotient; and the use of Theorem 1 at the end.
4. *U(1).* For U(1) a twisted plane has no flat field, and an untwisted one has a continuum of them. Step 2 (b) fails: there is no isolated vacuum, L_0 has a kernel, and Phi_+ is not small. Lemma 7.3 fails with it. Step 1 makes no difference between the groups. (For U(1) the trivial data at d = 1 satisfy the hypotheses, so the theorem must use the group, and it does so in Step 2.)
5. *What it does not do.* B_0 is not computed, and the thin side is small in physical units: the running coupling at the thin scale has to be weak. By Remark 3 of Section 2.3 a gap at small s is no evidence for a gap at large s. The crux is not touched. Existence of a continuum limit is not claimed either: on a fixed box the laws Q for a sequence of refinements have limit points by compactness, every limit point is close to pi by (5.7), and Proposition 5 (ii) gives the gap for it (ARGUED), but nothing here says that the limit is unique.
"""
s54_tail=between('6. *T5.*','\x00') if False else old[old.index('6. *T5.*'):]
out=s51+s52+s53a+s2+s2f+s3+s4+s5+s54+s54_tail
open(os.path.join(base,'work','new','sec5.md'),'w').write(out)
print(len(out),out.count('\n'))
