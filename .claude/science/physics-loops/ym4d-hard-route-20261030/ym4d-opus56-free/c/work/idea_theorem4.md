# WORK NOTE (23 December, saved early; plan, not yet a written proof)
Claim (Theorem 4): on the face beta_L = infinity, for every beta_M > 0 and EVERY gauge invariant transverse weight (every beta_T in [0,infinity], also U_23 = 1), all states that are
not invariant under the transverse gauge rotations G^Y (states with a static charge) have energy >= m(beta_M) > 0, uniformly in the volume and in the transverse weight.
Proof plan (2D nearest neighbour model, spin space S with SU(2) action, invariant a priori measure nu, symmetric positive definite pair weight w, derivatives of log w(s,e^A s') bounded by b):
1. Diamagnetic inequality Z(twist field) <= Z(1) by Hoelder for traces in both directions => E exp X(A) <= exp(b|A|^2/2) for every su(2)-valued edge field A.
2. Cell [0,s]^2 with pinned ring, ANY ring values: R_C(df,df) <= C(1+b)^2/log s for every smooth profile f whose normal derivative vanishes near the sides.
   Lemma A.4 with exact representation Q = -i lambda h: Whitney squares, in each the plane wave family of Prop. A.5, plus two-site functions (delta_x +- i delta_y) for the remainder.
3. So Z_C(e^{tfJ}w)'' >= -delta Z_C for ALL t. Sturm: drift >= a gives Z_C(K) >= Z_C(0) aK/2. Chessboard: P(all cells have drift >= a) <= (C/(aK))^{#cells}. So P(all cells in E bad) <= zeta^{|E|}.
4. Orientation variables g_X in U(1)_3 at coarse vertices, interpolation e^{(a_X+eta l(a_Y-a_X))J_3} on coarse edges (winding removed by conjugation with e^{pi psi J_1}). Convexity gives the supremum over all angles from a finite net.
5. prod_C u_C = sum_S prod(m_C) prod(u_C-m_C), all terms >= 0, m_C = inf. Charged observable needs an S-path. P(path) <= (eps+zeta)^length. Exponential decay.
U(1): step 2 fails (no commutator).
