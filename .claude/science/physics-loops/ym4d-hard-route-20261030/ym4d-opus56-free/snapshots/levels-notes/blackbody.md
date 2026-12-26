> Row 2637, snapshot of 2026-12-24T17:55Z of a run that is still going. Author: Claude Opus 5.6 at max effort. NOT CHECKED by another model.

# blackbody: how many light levels does a gapless local relativistic theory in 4 dimensions have at least?

> **Repairs and improvements after the referee report (work/referee/BB_report.md: no false step in sections 3 and 4), added by the main worker, 24 Dec 2026.**
> P1. Section 8, application: Theorem 3 compares boxes at ONE bare coupling, but the text tunes the coupling separately for every period. Item (vi) of the list: the test must be made at the couplings beta_a(L') of the boxes L' that define the phases, or at beta_a(infinity) with a comparison (attack.md, proof of Theorem C, uses Theorem R for this).
> P2. B4 may be required for any density matrix rho_L that commutes with translations and satisfies H_L rho_L = 0 (or for the Gibbs state); B1 needs the trace only for t >= u.
> P3. Phases of weight zero: in the text every nonempty open set of phases has positive weight and the correlations are continuous in the phase, so {a : spec(H_a) meets (0,e)} is open; if almost every phase has a gap >= m, every phase has.
> P4. u_0 = u_0(eps,p,C_F), c = c(eps,p,v).  P5. Finite speed is needed for times of the size of u^{1+eps/3}, not only of order u.
> P7. "No completeness is needed" (section 7, item (i)) is right for ground states only. If the box states are Gibbs states e^{-LH_L}/Tr e^{-LH_L}, the space H_L must be spanned by the limits of ALL lattice eigenvectors (done in box-axioms.md, Lemma 5).
> S1. Theorem 5(c) holds for every mu in [u^{-eps/8},1] with the constant c mu^8, u_0 independent of mu.


Author: worker (Claude, Opus 5.6), 2026-12-24. Written as the work goes on; labels as in SETUP.md.
R = record/ym4d-fresh-attack-astra63/build.md ; NOV = canli/nov15-text/cym.txt (November text). Numerical check: work/notes/blackbody/check_boxes.py.

## 0. Result in short

1. VERDICT on R, Theorem 1045: the implication is right given its inputs; I re-derived the core (R sections 124, 575-577, 584-592) and found no step that does not follow. The inputs (box fields, finite speed, phases) are a long construction chain; section 7 says which parts I only read or did not check.
2. Sections 1-4 contain a complete proof of (BB) from listed axioms. It is shorter than R's and gives more:
   - Theorem 2(b), ONE scale: for every eps > 0 there are u_0, c depending only on the ultraviolet constants of the stress tensor such that at EVERY u >= u_0 either the gap is >= u^{-1-eps} or log Tr' e^{-uH_L} >= c (L/u)^3 u^{-eps} for large L.
     So one scale u >= u_0 decides; "a set of scales of density close to one" (Theorem 2(a), the form of R) is only needed to remove the factor u^{-eps}.
   - Theorem 1: at a scale where the energy bounds of the stress tensor are known with a constant K there is no loss at all.
   - Theorem 3, finite boxes: the bound holds in EVERY box L > 3u with the factor (1-3u/L). So L_1(u) = 6u with constant c/2. This step is elementary and exact on the lattice (symmetry of Z in the four sides, positive transfer matrices).
   - Theorem 6, no boxes at all: in a phase without gap local excitations of the vacuum have free energy density <= - c u^{-4-eps} at temperature 1/u. This uses only V1-V6, which NOV proves.
   - The box states can be the ground states or the Gibbs states of the cubic torus L^4. Convergence of the moments of ONE field T_01, averaged in time at ONE point, is enough.
3. The constants are finite, in principle explicit, and astronomically small.
4. Missing for lattice Yang-Mills: the box axioms B1-B4 (NOV proves the infinite-volume axioms V1-V6 only), and any upper bound on the pressure.

## 1. Axioms

Conventions. H is a Hilbert space with a selfadjoint operator H >= 0 on it (same letter), P_y = 1_{[0,y]}(H), B = 1+H, D = intersection of all D(H^n).
A "field at a point" is a sesquilinear form A(0) on the union of the spaces P_y H with ||P_y A(0) P_y|| <= C (1+y)^p for all y >= 0 (C, p depend on A).
By Lemma 0 below, for h in C_c^infty(R) the time average A(h) = int h(t) e^{itH} A(0) e^{-itH} dt is an operator D -> D. [X,Y] is the commutator on D.
A(h,x) is the translate by the space vector x. ||h||_(N) = sum_{k<=N} ||h^{(k)}||_{L^1}. omega(X) = <Omega, X Omega>.

INFINITE VOLUME (one phase).
V1 Unitary representation of space-time translations, spectrum in E >= |p|, a unit vector Omega with H Omega = P Omega = 0, and every vector invariant under SPATIAL translations is a multiple of Omega.
   (In a Poincare covariant theory with a unique vacuum this holds: the spectral measure of (H,P) off 0 is quasi-invariant under boosts, and {(E,0): E>0} is a null set for such a measure.)
V2 A family F of fields at a point, closed under adjoints. It contains three hermitian fields j_1, j_2, j_3 (the momentum density j_i = T_{0i}); C_F >= 1 and p denote THEIR constants (those of the other fields play no role).
V3 Locality: A(h,x) A'(k,y) = A'(k,y) A(h,x) on D if |x-y| > |s-t| for all s in supp h, t in supp k.
V4 Omega is cyclic: the vectors A_1(h_1,x_1)...A_n(h_n,x_n) Omega span a dense set.
V5 j is a density of momentum and of angular momentum. Let g in C_c^infty(-r,r), int g = 1, chi in C_c^infty(R^3), chi = 1 on |x| <= R. If supp h in (-r',r') and |y| + r + r' < R, then on D
     (a) [ intint g(t) chi(x) j_i(t,x) dt dx , A(h,y) ] = s_0 [P_i, A(h,y)]   for A in F, s_0 = +1 or -1 fixed;
     (b) [ intint g(t) chi(x) (x_k j_l - x_l j_k)(t,x) dt dx , j_k(h,0) ] = c_0 j_l(h,0),  |c_0| = 1,  k != l.
V6 j is a vector under rotations: ||P_y j_i(0) P_y|| does not depend on i, and omega(j_i(h)) = 0.
"No gap" means: spec(H) meets (0,e) for every e > 0.

BOXES. L runs through an unbounded set of positive numbers; the box is the torus (R/LZ)^3. q := j_1 (only this one component is needed).
B1 Hilbert space H_L, selfadjoint H_L >= 0 with inf spec H_L = 0 and Tr e^{-t H_L} < infinity for t > 0, commuting with the unitary translations of the torus.
B2 A hermitian form q_L(0) with ||P_y q_L(0) P_y|| <= C_L (1+y)^{p_L}, y >= 0. The constants may depend on L.
B3 Finite speed: there is v >= 1, the same for all L, with q_L(h,x) q_L(k,y) = q_L(k,y) q_L(h,x) on D_L if dist(x,y) > v|s-t| for all s in supp h, t in supp k.
B4 Let tau_L in (0,infinity], tau_L -> infinity, and let rho_L = e^{-tau_L H_L}/Tr(...) (for tau_L = infinity: rho_L = P_0/d_L, the normalised projection on the ground states, d_L their number).
   omega_L(X) = Tr rho_L X. For all n and h_1..h_n in C_c^infty(R):
      omega_L( q_L(h_1) ... q_L(h_n) )  ->  omega( q(h_1) ... q(h_n) )   as L -> infinity,
      | omega_L( q_L(h_1) ... q_L(h_n) ) | <= C_n prod_i ||h_i||_(N_n)   with constants independent of L.
   (The second line is automatic if tau_L = infinity and the constants in B2 do not depend on L.)
   So tau_L = infinity is the box ground state (or the uniform mixture of several of them), tau_L = L is the cubic torus L^4.

SEVERAL PHASES. B4' is B4 with the limit replaced by  int dlambda(a) omega_a( q_a(h_1)...q_a(h_n) ), lambda a probability measure on a (standard Borel) set of phases a, a measurable family,
each satisfying V1-V6 with C_F and p (the constants of j) independent of a.

What is NOT assumed: nuclearity, a local net of bounded operators, essential selfadjointness of smeared fields, energy bounds uniform in L, a unique ground state in the box, nonvanishing of any vacuum two-point function,
any information on the size of matrix elements of j at low energy ("Z(A)").

Where the axioms are proved in NOV (CITED, not re-proved here): V1-V4: Theorem 4.2 (lines 1185-1300), 45.3 (22913), 46.1 (22973), 46.3 (23053), one vacuum in every phase: Theorem 46.1 (23114); the bound in V2 is (44.3) (22794), ||e^{-aH}A(0)e^{-aH}|| <= C a^{-K},
with the same constants in all phases; V5: Proposition 46.4 (23497), (46.14); V6: 45.3. NOV smears in space and time and uses the domain of field words; by V2 and Lemma 0 everything extends by continuity to single space points and to D (field words are a core for all powers of H).
All this is for the limit of CUBIC tori. B1-B3 are not in NOV as far as I see; R has them in Theorems 936, 937, 961.
Where each axiom is used: V1 in Lemmas B, F; V2 in Lemma G; V3 and V4 in Lemmas B, D, F; V5(a) in F; V5(b) in E; V6 for omega(j) = 0; B1 in Lemma A; B2 only to define the operator A_L in the box (Lemma C); B3 for the independence of the copies (4.5(d)); B4 in Lemma H.

## 2. Statements

THEOREM 1 (one scale). Assume V1-V6, B1-B4. For K >= 1 and an integer d >= 0 there are beta, c > 0 depending only on (K,d,v) such that: if at ONE energy E > 0
   (T)   ||P_{yE} j_i(0) P_{yE}|| <= K E^4 (1+y)^d   for all y >= 0, i = 1,2,3,
then EITHER spec(H) does not meet (0,E/2), OR
         liminf_{L->infinity} L^{-3} log Tr e^{-u H_L} >= c u^{-3}   at u = beta/E.
By V2, (T) holds at every E with d = p, K = max(1, C_F max(1,E)^p E^{-4}). But beta(K) decreases quickly in K, so for E -> 0 this crude K says nothing about large u; Theorem 2 repairs this.

THEOREM 2 (BB). Assume V1-V6, B1-B4 and no gap.
 (a) For every eta in (0,1) there is c_eta > 0, depending only on (eta,p,v), such that the set
        U_eta = { u > 0 : liminf_L (u/L)^3 log Tr e^{-u H_L} >= c_eta }
     has lower logarithmic density >= 1-eta:  liminf_{X->inf} X^{-1} |{x in [0,X]: e^x in U_eta}| >= 1-eta.
 (b) (ONE scale, no assumption on the spectrum.) For every eps in (0,1) there are u_0 >= 1 and c > 0, depending only on (eps,p,C_F,v), such that for EVERY u >= u_0:
        EITHER spec(H) does not meet (0, u^{-1-eps}),  OR  liminf_L (u/L)^3 log Tr e^{-u H_L} >= c u^{-eps}.
     In particular without a gap the second alternative holds for ALL u >= u_0; and if the pressure is below c u^{-4-eps} at ONE u >= u_0, then the gap is at least u^{-1-eps}. (Units: those in which C_F is the constant of V2.)

THEOREM 3 (finite boxes, no field theory). Let Z(n_0,n_1,n_2,n_3) > 0 be symmetric in its four arguments (integers >= n_min, or reals >= n_min), Z(n;w) = Tr T_w^n with T_w positive and trace class, log Z >= -C n_0n_1n_2n_3,
M(n;w) = Z(n;w)/lambda_1(w)^n. Then for u < L/3, L <= L_1', L_2', L_3':
        log M(u; L_1',L_2',L_3')  <=  (1-3u/L)^{-1} (L_1'L_2'L_3'/L^3) log M(u; L,L,L).
Hence, let M(u;L^3) be such numbers, or liminf's of such numbers at fixed (u,L) (lattice spacing to 0), and let Tr e^{-u H_L} <= M(u;L^3) (Lemma J in section 8: only "<=" is needed). Then for u in U_eta and EVERY box L > 3u
        log M(u;L^3) >= c_eta (1-3u/L) (L/u)^3 ;     in particular >= (c_eta/2)(L/u)^3 for all L >= 6u.
The same with the constants of Theorem 1 and of Theorem 2(b).

COROLLARY 4 (tests for a gap; combine with Theorem 3).
 (a) ONE scale, ONE box, constants from the ultraviolet bounds only: for every eps in (0,1) there are u_0, c depending only on (eps,p,C_F,v) such that
        log M(u;L^3) < c (1-3u/L) (L/u)^3 u^{-eps}   for ONE u >= u_0 and ONE L > 3u      implies   spec(H) does not meet (0, u^{-1-eps}).
     So a bound M(u;L^3) <= B on the number of levels suffices at aspect ratio L/u = const (log B)^{1/3} u^{eps/3}: bounded up to an arbitrarily small power of u. A massive free field passes the test at all large u, L (its log M is (L/u)^3 times O(e^{-mu/2})),
     so nothing is lost by the factor u^{-eps}. (That every theory with a gap passes it at large u is expected; not proved here.)
 (b) If (T) holds at E with a known K: the same without u^{-eps}: log M(u;L^3) < c(K,d,v)(1-3u/L)(L/u)^3 at u = beta(K,d,v)/E for ONE L > 3u implies that spec(H) does not meet (0,E/2).
 (c) If for a set of u of upper logarithmic density > eta there is L = L(u) > 3u with log M(u;L^3) < c_eta (1-3u/L)(L/u)^3, there is a gap.
 For comparison: R, Theorem 499 asks for M <= B at L/u >= C B^2 (any u >= 3 in lattice units, no field theory input).

THEOREM 5 (several phases). Assume B4' in place of B4. The constants below depend in addition on mu in (0,1].
 (a) Under (T) at E in almost every phase: if lambda{a : spec(H_a) meets (0,E/2)} >= mu, then liminf_L L^{-3} log Tr e^{-uH_L} >= c mu^8 u^{-3} at u = beta mu^2/E (beta, c functions of (K,d,v)).
 (b) If the phases without gap have weight >= mu, Theorem 2(a) holds with c_eta depending on (eta,p,v,mu).
 (c) Theorem 2(b) and Corollary 4(a) hold with "spec(H) does not meet (0,u^{-1-eps})" replaced by "lambda{a : spec(H_a) meets (0,u^{-1-eps})} < mu", u_0 and c depending on (eps,p,C_F,v,mu).
 Not covered: phases without gap of weight zero in the limit of the box states.

THEOREM 6 (no boxes; V1-V6 only, so it applies to every phase constructed in NOV). For every eps in (0,1) there are u_0, c, C depending only on (eps,p,C_F) such that for every u >= u_0: either spec(H) does not meet (0,u^{-1-eps}), or for every r >= C u^{1+eps}
 there is a density matrix sigma, a mixture of vectors W Omega with W a product of commuting unitaries e^{iu_iG_i}, G_i bounded selfadjoint and localised in the ball |x| < r around time 0, with
        S(sigma) - u Tr(H sigma) >= c r^3 u^{-3-eps}.
 In words: at the temperature 1/u local excitations of the vacuum already have a free energy density <= - c u^{-4-eps}. Under (T) at E the same holds without u^{-eps} at u = beta/E. The boxes (B1-B4) are needed only to compare with the numbers M(u;L^3).

THEOREM 2' (other fields). In Theorem 2 the stress tensor is used only to show ||P_E j_1(0) P_E|| >= c E^a for small E with some a (Lemma G(1): any a > 4). If q is any hermitian field in F with omega(q(h)) = 0, for which B2-B4 hold,
 and ||P_E q(0) P_E|| >= c E^a for small E, then V5, V6 are not needed and Theorem 2 holds with lower density >= 1-a/d, constants depending on (d,v), d >= p, d > a.

## 3. Proof of Theorem 3 (PROVED)

For fixed w the function n -> n^{-1} log Tr T_w^n is nonincreasing (l^n-norms decrease in n) with limit log lambda_1(w). By symmetry log Z / n_i is nonincreasing in each n_i, the other three fixed. So
log Z/(n_0n_1n_2n_3) decreases in every side; let f be its infimum (finite by hypothesis), and
        e(n_0,n_1,n_2,n_3) = log Z - n_0n_1n_2n_3 f >= 0.
 (i)   e is symmetric and e/n_i is nonincreasing in n_i (the subtracted term divided by n_i does not depend on n_i).
 (ii)  e(n;w) = n k(w) + log M(n;w),  k(w) = log lambda_1(w) - |w| f = inf_n e(n;w)/n >= 0.   So log M(n;w) <= e(n;w), and M(n;w) is nonincreasing in n.
Write e_u = e(u,L,L,L) and u <= L.
 Step 1. K_1(n) := inf_w e(n;w)/|w| = lim_w. Since k(w)/|w| = inf_n e(n;w)/(n|w|) -> 0 as all sides of w grow (f is the infimum), K_1(n) = lim_w log M(n;w)/|w|, which is nonincreasing in n. Hence K_1(L) <= K_1(u) <= e_u/L^3.
 Step 2. K_2 := inf_{s,t} e(s,t,L,L)/(st) = lim_{s,t}. Use one side L as time: e(s,t,L,L) = L k(s,t,L) + log M(L; s,t,L).
        k(s,t,L)/(st) = inf_r e(r,s,t,L)/(rst) -> K_1(L), and for s,t >= L: log M(L;s,t,L) <= log M(u;s,t,L) <= e(u,s,t,L) <= (st/L^2) e_u. So K_2 <= L K_1(L) + e_u/L^2 <= 2 e_u/L^2.
 Step 3. k(L^3) = inf_s e(s,L,L,L)/s = lim_s. Again e(s,L,L,L) = L k(s,L,L) + log M(L;s,L,L), k(s,L,L)/s = inf_t e(t,s,L,L)/(ts) -> K_2, and for s >= L: log M(L;s,L,L) <= e(u,s,L,L) <= (s/L) e_u.
        So k(L^3) <= L K_2 + e_u/L <= 3 e_u/L.
 Step 4. e_u = u k(L^3) + log M(u;L^3) <= (3u/L) e_u + log M(u;L^3), so e_u <= (1-3u/L)^{-1} log M(u;L^3) if L > 3u.
        For L_i' >= L, by (i),  log M(u;w') <= e(u;w') <= (|w'|/L^3) e_u.   QED
Remarks. (1) The same gives lim_{L} L^{-3} log M(u;L^3) = lim e(u;L^3)/L^3 = K_1(u) (this is t p_1(t) of R at u = t), with L^{-3} log M(u;L^3) >= (1-3u/L) K_1(u) for every L > 3u.
(2) In D space dimensions 3 is replaced by D. (3) All inequalities are between numbers at the same bare coupling; they pass to any limit at fixed (u,L,L').

## 4. Proof of Theorems 1 and 2 for one phase

C denotes numerical constants. A form or operator X is "tempered with (K,d)" if ||P_y X P_y|| <= K(1+y)^d for all y >= 0 (d integer, K >= 1).
Units: we shall fix an energy E and use H/E, Ex, u E, L E, j/E^4 for H, x, u, L, j. All axioms keep their form (in V5(b) the charge has no dimension). So "E = 1" below.

### 4.0 Lemma 0 (time averages). PROVED
Let H >= 0, q(0) tempered with (K,d), h in C_c^infty(R), Q_n = 1_{[n,n+1)}(H). Then
   (0.1) ||Q_n q(h) Q_m|| <= 6^N K (2+n+m)^d (1+|n-m|)^{-N} ||h||_(N),   N = 0,1,2,...
   (0.2) q(h) : D -> D,  ||B^k q(h) psi|| <= C_{k,d} K ||h||_(k+d+2) ||B^{k+d} psi||.
Proof. Q_n e^{itH} q(0) e^{-itH} Q_m = e^{it(n-m)} Y(t), Y(t) = e^{it(H-n)} Q_n q(0) Q_m e^{-it(H-m)}, ||Y^{(k)}|| <= 2^k K (2+n+m)^d. Integrate by parts N times against e^{it(n-m)}: the norm is at most
|n-m|^{-N} sum_k binom(N,k) 2^k ||h^{(N-k)}||_1 K (2+n+m)^d <= |n-m|^{-N} 3^N ||h||_(N) K(2+n+m)^d, and |n-m|^{-1} <= 2(1+|n-m|)^{-1}. For (0.2) note 2+n+m <= 2(1+m)(1+|n-m|), n+2 <= 2(1+m)(1+|n-m|); so the blocks of
B^k q(h) B^{-k-d} are bounded by C K ||h||_(N) (1+|n-m|)^{k+d-N}; take N = k+d+2 and use the Schur test. []
The map t -> q(h(.-t)) psi = e^{itH} q(h) e^{-itH} psi is smooth in every norm ||B^k . || for psi in D. All integrals over t below are integrals of such functions.

### 4.1 Lemma A (entropy inequality; R Lemma 305). PROVED
Let H >= 0 have Tr e^{-tH} < infinity, inf spec H = 0. Let G_1..G_N, B_1..B_N be selfadjoint, norm <= 1, [G_i,G_j] = [G_i,B_j] = 0 for i != j, G_i D(H) in D(H), ||[H,G_i]|| <= b.
Let rho = P_0/d_0 (P_0 the projection on ker H) or rho = e^{-tau H}/Tr e^{-tau H} with tau >= t. Then
        sum_i | Tr rho i[G_i,B_i] |^2  <=  C_2 ( log Tr e^{-tH} + N t b ).
Proof. Fix phi in C_c^infty(R), odd, phi(x) = ix for |x| <= 2, i phi real; phi(x) = int k(u) e^{-iux} du with k real, Schwartz, int k = phi(0) = 0. B -> [G,B] = (L_G - R_G)B has L_G, R_G commuting and hermitian on the Hilbert-Schmidt operators, norm <= 1,
so i[G,B] = phi(ad_G)B = int k(u) ( e^{-iuG} B e^{iuG} - B ) du, first for Hilbert-Schmidt B and then for all B by weak continuity. Put k_0 = int|k|, k_1 = int|u||k|, W_i(u) = e^{iuG_i}, D_i(u) = Tr (W_i(u) rho W_i(u)^* - rho) B_i,
a_i = |Tr rho i[G_i,B_i]| <= int |k||D_i| du. For the probability |k|du/k_0 the mean of |D_i|^2 is >= (a_i/k_0)^2.
Choose real numbers u_i (below), s_0 = rho, s_i = (s_{i-1} + W_i s_{i-1} W_i^*)/2, W_i = W_i(u_i).
 Entropy: S((x+y)/2) = (S(x)+S(y))/2 + (S(x|m)+S(y|m))/2, m = (x+y)/2, and Pinsker S(x|m) >= ||x-m||_1^2/2 give S(s_i) >= S(s_{i-1}) + ||s_{i-1} - W_i s_{i-1} W_i^*||_1^2/8. s_{i-1} is a mixture of conjugates of rho by unitaries that commute
 with G_i and B_i, so ||s_{i-1} - W_i s_{i-1}W_i^*||_1 >= |Tr (W_i s_{i-1} W_i^* - s_{i-1}) B_i| = |D_i(u_i)|.
 Energy: ||W_i^* H W_i - H|| <= |u_i| b, so Tr H s_N <= Tr H rho + (b/2) sum |u_i|.
 Gibbs principle: S(s_N) <= t Tr H s_N + log Tr e^{-tH}.
Together: sum_i ( |D_i(u_i)|^2/8 - t b |u_i|/2 ) <= log Tr e^{-tH} + t Tr H rho - S(rho). Choose each u_i so that its bracket is at least the mean over |k|du/k_0. Then
        sum_i a_i^2/(8 k_0^2) <= log Tr e^{-tH} + t Tr H rho - S(rho) + N t b k_1/(2k_0).
For rho = P_0/d_0: Tr H rho = 0, S >= 0. For the Gibbs state S(rho) = tau Tr H rho + log Tr e^{-tau H} >= t Tr H rho. []

### 4.2 Lemma B (a local operator is almost a number on states of low energy; R Theorem 1037). PROVED
Definition. A bounded selfadjoint X on H is "local of radius r" if (i) <A(h,y)^+ psi, X phi> = <psi, X A(h,y) phi> for psi, phi in D, A in F, supp h in [-r',r'], |y| > r+r' (A^+ the adjoint field), and
(ii) X commutes with its translate a_{(t,z)}(X) by the time t and the space vector z if |z| > 2r+|t|.
Lemma. Assume V1, V3, V4. There is a numerical C_1 with  ||P_E (X - omega(X)) P_E|| <= C_1 E r ||X||  for all E > 0, r > 0, X local of radius r.
Proof. Let ||X|| = 1.
 1. X' = intint m(t,z) a_{(t,z)}(X) dt dz, m >= 0 smooth, integral 1, supported in |t|+|z| <= r. Then ||P_E(X'-X)P_E|| <= 2Er (because ||(e^{i(tH-zP)}-1)P_E|| <= (|t|+|z|)E), ||[P_mu,X']|| <= C/r, omega(X') = omega(X),
    and a_z(X') commutes with a_w(X') and with its derivatives if |z-w| > 4r.
 2. Let l be a real Schwartz function on R^3 with l^(k) = int l(z)e^{ikz}dz of compact support and = 1 for |k| <= 3; l_R(z) = R^{-3} l(z/R); X_R = int l_R(z) a_z(X') dz. For xi, zeta in P_E H the function z -> <xi, a_z(X') zeta> is bounded with
    spectrum in |k| <= 2E, so P_E X_{1/E} P_E = P_E X' P_E.
 3. X_R -> omega(X) 1 weakly as R -> infinity. Since ||X_R|| <= ||l||_1 it is enough to take matrix elements between vectors Phi Omega, Psi Omega, Phi and Psi products of fields as in V4. For |z| large a_z(X') can be moved through the factors of Psi:
    <Phi Omega, a_z(X') Psi Omega> = <Psi^+ Phi Omega, a_z(X') Omega>; the bounded set of other z contributes O(R^{-3}). And X_R Omega = l^(RP) X' Omega -> 1_{P=0} X' Omega = omega(X) Omega by V1. So the limit is omega(X) <Phi Omega, Psi Omega>.
 4. d l_R/dR = - div( (z/R) l_R ). So dX_R/dR = sum_i (sign) i[P_i, C_i], C_i = int (z_i/R) l_R(z) a_z(X') dz = C_i^*.
 5. Let K = H + P_i or H - P_i; K >= 0 by V1. For xi in P_E H, ||xi|| = 1, s real:
      0 <= <e^{-isC_i} xi, K e^{-isC_i} xi> <= <xi,K xi> + s <xi, i[C_i,K] xi> + (s^2/2) || [C_i,[C_i,K]] ||,
    so |<xi, i[K,C_i] xi>|^2 <= 2 <xi,K xi> || [C_i,[C_i,K]] || <= 4E || [C_i,[C_i,K]] ||.
    The double commutator is intint (z_i/R)l_R(z) (w_i/R)l_R(w) [a_z X',[a_w X',K]] dz dw; the integrand vanishes for |z-w| > 4r and is bounded by C/r in norm; int |(z_i/R) l_R| dz <= C, sup |(w_i/R) l_R| <= C R^{-3}. So its norm is <= C r^{-1} r^3 R^{-3} = C r^2 R^{-3}.
    2 P_i = (H+P_i)-(H-P_i): hence ||P_E (dX_R/dR) P_E|| <= C E^{1/2} r R^{-3/2}.
 6. Integrate from R = 1/E to infinity: ||P_E (X' - omega(X)) P_E|| <= C E^{1/2} r E^{1/2}. [] (The integral converges because the space dimension is > 2.)

### 4.3 Lemma C (bounded local operators from a tempered field; R 1032-1035). PROVED
Fix numbers r_0 in (0,1/96] (numerical, fixed in 4.4) and s = r_0/3. Fix F, f, l_0 >= 0 smooth, even, with integral 1, F and f supported in [-s,s], l_0 in [-r_0,r_0]; g(t) = gam(t/2s), gam(t) = exp(-1/(1-t^2)) for |t|<1, 0 otherwise.
h_0 := ||l_0'||_1 and c_f := int f^2/g are numerical. Let H >= 0 and let q(0) be a hermitian form tempered with (K,d). On D put
    V = q(F),  V(t) = e^{itH}Ve^{-itH} = q(F(.-t)),  V_f = int f V(t) dt = q(F*f),  S = int g(t) V(t)^2 dt >= 0,  Q = 1 + lam S,  lam > 0.
(C1) Q : D -> D is a bijection; its inverse R extends to a selfadjoint operator with 0 <= R <= 1, and ||B^n R phi|| <= C_n ||B^n phi|| for n > d.
(C2) G := V_f R satisfies ||G phi|| <= g_0 ||phi||, g_0 := (c_f/lam)^{1/2}/2 (no dependence on K, d), G^* = R V_f on D. More generally for h(x) = sum_j b_j/(1+lam_j x) (finite sum, b_j real): ||V_f h(S) phi|| <= c_f^{1/2} sup_{x>=0} |x^{1/2}h(x)| ||phi||.
(C3) If T : D -> D is continuous in the norms ||B^k . || and commutes on D with V(t) for |t| <= 2s, then T commutes on D with R, G, G^*.
(C4) There is lam = lam(K,d) > 0 such that, if x_1 := ||P_1 q(0) P_1|| >= 1, then A' := int l_0(t) e^{itH} (G+G^*)/2 e^{-itH} dt satisfies ||P_1 (A' - q(0)) P_1|| <= x_1/8.
Proof. Coercivity: for n > d, psi in D,
    (C0)  Re <B^n psi, B^n Q psi> >= ||B^n psi||^2/2 - C_n ||psi||^2.
  ad_H^k(S) = i^k int g^{(k)}(t) V(t)^2 dt and B^n S = sum_k binom(n,k) ad_H^k(S) B^{n-k}. With u(t) = V e^{-itB} psi we have ||V(t)B^j psi|| = ||u^{(j)}(t)||. So
    Re <B^n psi, B^n S psi> >= int g ||u^{(n)}||^2 - sum_{k=1}^n binom(n,k) int |g^{(k)}| ||u^{(n)}|| ||u^{(n-k)}|| dt.
  Weighted interpolation: for 1 <= k <= n and e > 0,  ( int g^{(k)2} g^{-1} ||u^{(n-k)}||^2 )^{1/2} <= e ( int g ||u^{(n)}||^2 )^{1/2} + C(e,n) ( int_{-2s}^{2s} ||u||^2 )^{1/2}.
    [Scale to gam on (-1,1). al = 1/(4n). gam^{(k)}/gam is a polynomial in t and (1-t^2)^{-1}, so |gam^{(k)}| <= C gam^{1-al}, k <= n, and gam^{al} is Lipschitz. Hence on the interval I of centre t and half-length l = e_1 gam(t)^{al}, e_1 small,
    gam varies at most by a factor 2. On I, for 0 < e_2 <= 1: ||u^{(n-k)}||_I <= C( (e_2 l)^k ||u^{(n)}||_I + (e_2 l)^{k-n} ||u||_I ) in L^2(I). Multiply by |gam^{(k)}|gam^{-1/2} <= C gam^{1/2-al}: the first term is <= C e_2 ||gam^{1/2}u^{(n)}||_I because k >= 1,
    the second <= C(e_2) ||u||_I because 1/2 - al(1+n-k) >= 1/4. Cover (-1,1) by such intervals with bounded overlap, square and sum, e_2 small.]
  With e = 2^{-n-2} the sum over k is at most (1/2) int g||u^{(n)}||^2 + C int_{-2s}^{2s} ||u||^2, and ||u(t)|| <= C ||B^d psi|| by (0.2). So Re <B^n psi,B^n Q psi> >= ||B^n psi||^2 - C||B^d psi||^2, and n > d gives (C0).
  (C1): P_jQP_j >= P_j on P_j H; for phi in D let psi_j in P_j H solve P_jQP_j psi_j = P_j phi; ||psi_j|| <= ||phi||. B commutes with P_j, so <B^n psi_j,B^n Q psi_j> = <B^n psi_j,B^n phi> and (C0) gives ||B^n psi_j|| <= C_n ||B^n phi||. A subsequence converges
  weakly in all these norms to some psi in D. For chi in D, QP_j chi -> Q chi in norm, so <chi,Q psi> = <Q chi,psi> = lim <QP_j chi, psi_j> = lim <chi,P_j phi> = <chi,phi>: Q psi = phi. Q >= 1 gives injectivity and 0 <= R <= 1.
  (C2): for psi in D: ||V_f psi|| <= int f ||V(t)psi|| dt <= c_f^{1/2} ( int g ||V(t)psi||^2 )^{1/2} = c_f^{1/2} <psi,S psi>^{1/2}. With psi = R phi: <R phi, S R phi> = lam^{-1} <phi, R(1-R) phi> <= ||phi||^2/(4 lam). (1+lam S)D = D shows that S is essentially selfadjoint on D,
  so the operators (1+lam_j S)^{-1} are functions of its closure, which gives the general statement.
  (C3): T commutes with S, so TR = RQTR = RTQR = RT on D; T commutes with V_f.
  (C4): on D, G - V_f = -lam V_f R S = -lam G S, so ||(G-V_f)P_1|| <= lam g_0 ||SP_1|| = (c_f lam)^{1/2}||SP_1||/2 <= 1/16 for lam = lam(K,d) small, by (0.2). ||P_1(V_f - q(0))P_1|| <= 2 (2s) x_1 since ||(e^{itH}-1)P_1|| <= |t|.
  The average with l_0 changes P_1 (G+G^*)/2 P_1 by at most 2 r_0 times its norm. Sum: <= x_1 (4s + 1/16 + 2r_0 (1+4s+1/16)) <= x_1/8 for r_0 <= 1/96. []

Consequences. Put A := A'/g_0. Then A = A^*, A : D -> D, ||A|| <= 1, ||[H,A]|| <= h_0 (one derivative on l_0). In infinite volume, under V3, A is local of radius 2r_0 in the sense of 4.2: A is built from q(F(.-t)) with times in [-3s-r_0,3s+r_0] = [-2r_0,2r_0];
by (C3) with T = a spacelike separated field, A commutes with it on D; then, by (C3) for the translated objects with T = R, G, G^*, the bounded operators of two spacelike separated translates commute.
In a box (B2, B3) the same formulas with the same F, f, g, l_0, lam and q_L give A_L with ||A_L|| <= 1, ||[H_L,A_L]|| <= h_0 - the size of C_L in B2 plays no role - and A_L commutes with its translate by z, and with the translate of [H_L,A_L], if dist(z,0) > 4 v r_0.

### 4.4 Lemma D (the vacuum responds; R Theorem 1038, made quantitative). PROVED
Fix r_0 so small that also 6 C_1 r_0 <= 1/16 (C_1 of Lemma B). Assume V1, V3, V4. For every c in (0,1] there is delta(c) in (0,1/4] (a function of c only) such that: if A = A^* : D -> D, ||A|| <= 1, ||[H,A]|| <= h_0, A local of radius 2r_0 and
||P_1 (A - omega(A)) P_1|| >= 2c, then ||(A - omega(A)) Omega|| >= 2 delta(c).
Proof. X = (A - omega(A))/2, X(t) = e^{itH}Xe^{-itH}; ||X|| <= 1, ||X(t)-X(t')|| <= h_0|t-t'|, ||P_1XP_1|| >= c. Choose a unit vector psi in P_1 H with ||P_1 X psi|| >= 3c/4, v = X psi.
 1. Let 0 < kap < 1, let s_1..s_m be points of [-r_0,r_0] such that every point of [-r_0,r_0] is within kap/(2h_0) of some s_j, m <= 2 + 2r_0h_0/kap. T = sum_j X(s_j)^2, Q = T(T+kap^2)^{-1}, 0 <= Q <= 1.
    ||(1-Q)X(s_j)||^2 = ||(1-Q)X(s_j)^2(1-Q)|| <= ||(1-Q)^2 T|| <= sup_x kap^4 x/(x+kap^2)^2 = kap^2/4. So ||(1-Q)X(t)|| <= kap for |t| <= r_0.
 2. Phi(z) = (1-Q)exp(izH)v is bounded by 1 and analytic for Im z > 0, continuous up to the real axis. On the real axis exp(itH)v = X(t)exp(itH)psi, so ||Phi(t)|| <= kap for |t| <= r_0. The harmonic measure of [-r_0,r_0] seen from the point i n is
    (2/pi) arctan(r_0/n). Two-constants theorem:   ||(1-Q)exp(-nH)v|| <= kap^{(2/pi) arctan(r_0/n)},  n = 1,2,...
 3. Let phi be continuous on [0,infinity), 0 <= phi <= 1, phi = 1 on [0,1], phi = 0 on [2,infinity). By Weierstrass in the variable exp(-x) there are M, b_1..b_M depending on c only with |phi(x) - sum_{n<=M} b_n exp(-nx)| <= c/16 for x >= 0.
    Choose kap = kap(c) with sum_n |b_n| kap^{(2/pi)arctan(r_0/n)} <= c/16. For w = phi(H)v: ||(1-Q)w|| <= c/8.  Also w = P_2 w and ||w|| >= ||P_1w|| = ||P_1v|| >= 3c/4.
 4. Q is a norm limit of polynomials in the X(s_j), so it is local of radius 3r_0; Lemma B with energy 2: ||P_2QP_2|| <= omega(Q) + 2 C_1 3 r_0 <= omega(Q) + 1/16. If omega(Q) <= 1/16 then ||Qw||^2 <= <w,Qw> <= ||w||^2/8 and ||(1-Q)w|| >= 0.64 ||w|| >= 0.48 c, a contradiction.
    So 1/16 < omega(Q) <= kap^{-2} omega(T) = kap^{-2} m ||X Omega||^2 :  ||X Omega|| >= kap/(4 m^{1/2}) =: delta(c). []

### 4.5 Proposition P (one field, one energy). PROVED
Assume V1-V4, B1-B4 for a hermitian field q in F with omega(q(h)) = 0 (for example q = j_1, by V6). For K >= 1 and d there are beta, c' > 0 depending only on (K,d,v) such that: if at an energy E
   x(E) := ||P_E q(0) P_E|| > 0  and  ||P_{yE} q(0) P_{yE}|| <= K x(E) (1+y)^d  for all y >= 0,
then liminf_L L^{-3} log Tr e^{-(beta/E)H_L} >= c' E^3.
Proof. Units E = 1; replace q and q_L by q/x(E), q_L/x(E); then x_1 = 1 and q is tempered with (K,d). Take A, A_L from Lemma C with lam = lam(K,d). Since omega(q) = 0, (C4) gives |omega(A')| <= 1/8, ||P_1(A'-omega(A'))P_1|| >= 3/4, so Lemma D applies with
c := 3/(8 g_0) and gives delta = delta(c), a function of (K,d). Put E_0 := delta. Let w in C^infty(R), 0 <= w <= 1, w = 0 on (-infinity,E_0/2], w = 1 on [E_0,infinity).
 (a) Vacuum: ||P_{E_0}(A-omega(A))Omega|| <= C_1 E_0 2r_0 <= delta/48 by Lemma B, so <A Omega, w(H) A Omega> = <(A-omega(A))Omega, w(H)(A-omega(A))Omega> >= 4 delta^2 - (delta/48)^2 >= 3 delta^2.
 (b) Box: let K_L be the Hilbert-Schmidt operators on H_L, Omega_L = rho_L^{1/2}, operators act by left multiplication, LL_L = the generator of the time evolution Y -> e^{itH_L}Ye^{-itH_L} on K_L, so LL_L Omega_L = 0. Then
        < A_L Omega_L, w(LL_L) A_L Omega_L >  ->  < A Omega, w(H) A Omega >     (Lemma H below).
 (c) Response: B_L := i[H_L,A_L]/h_0 is a selfadjoint contraction. In an eigenbasis of H_L (energies E_j, weights p_j of rho_L)
        -h_0 Tr rho_L i[A_L,B_L] = Tr rho_L [A_L,[H_L,A_L]] = sum_{j,k} (p_j-p_k)(E_k-E_j)|A_{jk}|^2 >= E_0 (1-e^{-tau_L E_0/2}) < A_L Omega_L, w(LL_L) A_L Omega_L >,
     because p_k = p_j e^{-tau_L(E_k-E_j)} (for ground states: p_k = 0 if E_k > E_j = 0). So |Tr rho_L i[A_L,B_L]| >= a := 2 delta^3/h_0 for all large L.
 (d) Copies: choose N = floor(L/(5 v r_0))^3 points of the torus with mutual distances >= 5 v r_0. Let G_i, B_i be the translates of A_L, B_L to these points. By the end of 4.3 they satisfy the hypotheses of Lemma A with b = h_0, and all responses are equal
     because rho_L and H_L are invariant under translations. Lemma A with t = beta (<= tau_L for large L):   N a^2 <= C_2 ( log Tr e^{-beta H_L} + N beta h_0 ).
     With beta := min(1, a^2/(2 C_2 h_0)): log Tr e^{-beta H_L} >= N a^2/(2C_2). []
The energy cost of the local operations is N beta h_0/..., with h_0 a pure number: it is uniform in L because the time average with l_0 bounds [H_L,A_L] in norm.

Lemma H (passage to the box). PROVED. Let words be linear combinations of products of q(h)'s (h in C_c^infty(R)) and of S; a word W has versions W_L in the box and W in infinite volume. B4 and dominated convergence in the t-integrals give
   < W_L Omega_L, e^{it LL_L} W'_L Omega_L >  ->  < W Omega, e^{itH} W' Omega >,   bounded uniformly in L and t.                                              (H1)
 1. For every e > 0 there are polynomials W_1, W_2 in the q(h)'s with ||Q W_1 Omega - Omega|| < e and ||Q W_2 Omega - V_f Omega|| < e. Indeed let H_q be the closure of {W Omega: W polynomial in the q(h)}. The set of these vectors lies in D and is invariant under e^{itH}, hence it is
    dense in D_q := D cap H_q in every norm ||B^k . || (core theorem for one-parameter groups). So V(t), S, Q map D_q into itself, and being symmetric they commute with the projection on H_q; so does R. Thus R Omega and R V_f Omega lie in D_q; approximate them
    in a norm ||B^k . || for which Q is continuous.
 2. By (H1), for large L: ||Q_L W_{1,L} Omega_L - Omega_L|| < e, ||Q_L W_{2,L} Omega_L - V_{f,L} Omega_L|| < e. Apply G_L = V_{f,L}R_L (norm <= g_0) to the first and R_L (norm <= 1) to the second:
    ||V_{f,L}W_{1,L}Omega_L - G_L Omega_L|| <= g_0 e,  ||W_{2,L}Omega_L - G_L^* Omega_L|| <= e. So with W_3 := (q(F*f)W_1 + W_2)/2:  || (G_L+G_L^*)/2 Omega_L - W_{3,L} Omega_L || <= (1+g_0) e, and the same in infinite volume.
 3. A_L Omega_L = g_0^{-1} l_0^(LL_L) (G_L+G_L^*)/2 Omega_L, l_0^(x) = int l_0(t)e^{itx}dt. So <A_L Omega_L, w(LL_L) A_L Omega_L> = g_0^{-2} < Y_L, m(LL_L) Y_L >, Y_L = (G_L+G_L^*)/2 Omega_L, m = |l_0^|^2 w a Schwartz function, m(x) = int m~(t)e^{itx}dt.
    By (H1) < W_{3,L}Omega_L, m(LL_L)W_{3,L}Omega_L > = int m~(t) <W_{3,L}Omega_L, e^{itLL_L}W_{3,L}Omega_L> dt converges to the infinite-volume expression. The replacement of Y_L by W_{3,L}Omega_L costs O(e) uniformly in L. e -> 0. []

### 4.6 Lemma E (dichotomy for the momentum density; R (2159)-(2160)). PROVED
Units E = 1. Let j_1,j_2,j_3 satisfy V5(b), each tempered with (K,d); X(y) := max_i ||P_y j_i(0) P_y||. There is c_* = c_*(K,d) > 0 such that X(1) <= c_* implies X(1/2) = 0. For every e > 0 one may take c_*(K,d) >= c(e,d) K^{-e}.
Proof. Step 1. For 0 < y, 0 < l <= 1, y+l <= 1, R l >= 4, N >= 2d+2:
        X(y) <= C R^4 [ X(y+l)^2 + C_N K^2 (R l)^{-N} ].                                                                                                     (E1)
 Let chi_R(x) = chi(x/R), chi = 1 on |x| <= 1, supported in |x| <= 2; g_R(t) = (4/R) g_1(4t/R), g_1 in C_c^infty(-1,1), int g_1 = 1; M = intint g_R(t) chi_R(x) (x_k j_l - x_l j_k)(t,x) dt dx : D -> D, hermitian. For psi, phi unit vectors in P_y H let h -> delta_0 in V5(b):
        c_0 <psi| j_l(0) |phi> = <M psi| j_k(0) |phi> - <psi| j_k(0) |M phi>   (forms on D x D).
 M phi = P_{y+l}M phi + sum_{n>=0} Q'_n M phi, Q'_n = 1_{(y+l+n, y+l+n+1]}(H).
  - ||P_{y+l} M P_y|| <= int chi_R(x) 2|x| dx X(y+l) <= C R^4 X(y+l); this part of the last term is <= C R^4 X(y+l)^2.
  - Q'_n M P_y = int g_R(t) e^{itH} N_n e^{-itH} dt with ||N_n|| <= C R^4 K (3+n)^d and energy transfer > l+n. So g_R may be replaced by the function with Fourier transform g_R^(o) th(o/(l+n)), th smooth, 0 for |o| <= 1/4, 1 for o >= 1/2; its L^1-norm is <= C_N (R(l+n))^{-N}.
    Since ||P_y j_k(0) Q'_n|| <= K(3+n)^d, these terms sum to at most C_N R^4 K^2 sum_n (3+n)^{2d}(R(l+n))^{-N} <= C'_N R^4 K^2 (R l)^{-N}, using l/(l+n) <= 1/(1+n).
 The other term is the same. For each l choose a k != l. This is (E1).
 Step 2. y_n = 1/2 + 2^{-n-1}, l_n = y_n - y_{n+1} = 2^{-n-2}, R_n = L_0 2^{2n+4}, so R_n l_n = L_0 2^{n+2}, L_0 >= 1. Claim: X(y_n) <= e_0 2^{-9n} for all n if it holds for n = 0 and e_0 is small. By (E1)
        X(y_{n+1}) <= C L_0^4 2^{8n} [ e_0^2 2^{-18n} + C_N K^2 L_0^{-N} 2^{-nN} ],
  which is <= e_0 2^{-9(n+1)} for all n >= 0 if N >= 17, C L_0^4 e_0 2^{10} <= 1 and C C_N K^2 L_0^{4-N} 2^{10} <= e_0. Take e_0 = (2^{10} C L_0^4)^{-1} and then L_0^{N-8} >= C^2 C_N 2^{20} K^2. So c_* := e_0 = c_N K^{-8/(N-8)}, N as large as we like.
  X(1/2) <= X(y_n) -> 0. []

### 4.7 Lemma F (no momentum density, no spectrum). PROVED
Assume V1-V4, V5(a). If P_y j_i(0) P_y = 0 for i = 1,2,3, then spec(H) does not meet (0,y).
Proof. Let Phi be a product of fields as in V4, f a Schwartz function whose transform f^(x) = int f(t)e^{itx}dt is in C_c^infty((0,y)), Phi_f = int f(t) e^{itH} Phi e^{-itH} dt, xi in P_y H. Let Q_R = intint g_R(t) chi_R(x) j_i(t,x) dt dx with g_R, chi_R as in 4.6.
 - By V5(a) and the product rule [Q_R, e^{itH}Phi e^{-itH}] = s_0 [P_i, e^{itH}Phi e^{-itH}] on D for |t| <= R/4 and R large. For all t, ||[Q_R, e^{itH}Phi e^{-itH}] Omega|| <= C_Phi R^3 by (0.2). f decays rapidly, so <xi,[Q_R,Phi_f]Omega> -> s_0 <xi, P_i Phi_f Omega>.
 - Phi_f Omega = f^(H) Phi Omega lies in P_y H, and P_y Q_R P_y = 0, so <xi, Q_R Phi_f Omega> = 0.
 - <xi, Phi_f Q_R Omega> = <Phi_f^+ xi, (1-P_y) Q_R Omega>, because P_yQ_RP_y Omega = 0. On the band (y+n,y+n+1] of H the vector Q_R Omega = g_R^(H) int chi_R(x) j_i(0,x)dx Omega has norm <= C_N (R(y+n))^{-N} C R^3 C_F (2+y+n)^p; for N > p+3 the sum over n tends to 0 as R -> infinity.
 So <xi, P_i f^(H) Phi Omega> = 0. By V4, P_i 1_{(0,y)}(H) = 0 for i = 1,2,3; the vectors of this spectral subspace are invariant under spatial translations, hence multiples of Omega by V1, hence 0. []

### 4.8 Lemma G (power bound and good scales). PROVED
Assume V1-V6; X(E) = ||P_E j_1(0) P_E||; C_F >= 1. Suppose spec(H) meets (0,m), 0 < m < 1/2 (no gap: this holds for every m).
 (1) X(E) >= c_5 E^5 for 2m <= E <= 1, c_5 > 0 depending on (p,C_F) only. (The same with any exponent a > 4.)
 (2) Let d be an integer, d >= p, d >= 6. Call x >= 0 GOOD if E = e^{-x} satisfies ||P_{yE} j_1(0) P_{yE}|| <= 2 X(E)(1+y)^d for all y >= 0. There is C' = C'(d,p,C_F) such that for 0 <= T <= log(1/(2m)) the set of points of [0,T] that are not good has measure <= (5/d) T + C'.
Proof. (1) For E <= 1, V2 gives ||P_{yE}j_iP_{yE}|| <= C_F(1+y)^p = K E^4 (1+y)^p with K = C_F E^{-4}. If X(E) <= c_*(K,p) E^4, Lemmas E and F (in units E) say that spec(H) does not meet (0,E/2), which contains (0,m): contradiction. So X(E) > c_*(K,p)E^4 >= c E^5 (Lemma E with e = 1/4).
 (2) F(x) = log X(e^{-x}) + d x, G(x) = sup_{[0,x]} F, 0 <= x <= T. log X(e^{-x}) is nonincreasing, so F(x') - F(x) <= d(x'-x) for x' > x and G is nondecreasing and Lipschitz with constant d. If F(x) < G(x) - log 2, then G is constant on [x, x+(log 2)/d]. So G' = 0 almost
  everywhere off Rec := {x: F(x) >= G(x) - log 2}, and G(T)-G(0) <= d |Rec cap [0,T]|. By (1) G(T) >= F(T) >= (d-5)T + log c_5, and G(0) = log X(1) <= log(C_F 2^p). So |[0,T] \ Rec| <= (5T + C)/d.
  A point x of Rec is good if x >= x_0(d,p,C_F): with E = e^{-x} and s = log y in [0,x], F(x-s) <= F(x) + log 2 says X(yE) <= 2 y^d X(E); for y <= 1 use monotonicity; for yE >= 1, X(yE) <= C_F 2^p (yE)^p <= C_F 2^p (yE)^d and X(E) = e^{F(x)}E^d with
  F(x) >= G(x) - log 2 >= (d-5)x + log(c_5/2), so X(yE) <= 2 y^d X(E) as soon as F(x) >= log(C_F 2^{p-1}). []

### 4.9 End of the proofs (one phase)
Theorem 1. Let (T) hold at E and let spec(H) meet (0,E/2). By Lemmas E, F in units E: X(E) >= c_*(K,d) E^4. So ||P_{yE}j_1P_{yE}|| <= (K/c_*) X(E)(1+y)^d, and Proposition P applies with (K/c_*,d). c = c' beta^3. []
Theorem 2(a). d = max(ceil(p), ceil(5/eta), 6). By Lemma G(2) (for every T, since there is no gap) the good points have lower density >= 1-5/d >= 1-eta. For good x apply Proposition P with K = 2: u = beta_d e^x, beta_d := beta(2,d,v) <= 1, is in U_eta with c_eta = c'(2,d,v) beta_d^3.
 Translation of log u by the constant log beta_d does not change the lower density. []
Theorem 2(b). Let spec(H) meet (0,m), m = u^{-1-eps}. Take d >= max(p,6,50/eps), T_1 = log(u/beta_d), T_2 = (1+eps/4)T_1. For u >= u_0(eps,p,C_F,v) we have T_2 <= log(u^{1+eps}/2) = log(1/(2m)), and by Lemma G(2) the points of [T_1,T_2] that are not good have measure
 <= (5/d)(1+eps/4)T_1 + C' <= (eps/8) T_1 + C' < T_2 - T_1. So there is a good x' in [T_1,T_2]. Put u' = beta_d e^{x'}: u <= u' <= beta_d (u/beta_d)^{1+eps/4} <= u^{1+eps/3} for u >= u_0. Proposition P (K = 2) at E' = e^{-x'}:
        liminf_L L^{-3} log Tr e^{-uH_L} >= liminf_L L^{-3} log Tr e^{-u'H_L} >= c' beta_d^3 u'^{-3} >= c' beta_d^3 u^{-3-eps}. []
Theorem 2'. Lemma G(2) uses only a power bound as in (1), with 5 replaced by the exponent a. []

### 4.10 Several phases (Theorem 5). PROVED
Let B4' hold. The limit functional is the state of the vector Omega^ = (Omega_a)_a in the direct integral of the spaces H_a with weight lambda; H^ = (H_a)_a >= 0 and q^ = (q_a)_a is tempered with the common constants. Lemma 0, Lemma C and Lemma H use only H >= 0
and temperedness, so they hold for (H^,q^,Omega^). The vector R^Omega^ solves (1+lam S^)psi = Omega^ in D^, this equation holds in almost every fibre, and (1+lam S_a) is injective; so (R^Omega^)_a = R_a Omega_a, and the same for R^V^_f Omega^. Hence Lemma H reads
        < A_L Omega_L, w(LL_L) A_L Omega_L >  ->  int dlambda(a) < A_a Omega_a, w(H_a) A_a Omega_a >,                                                              (H2)
A_a being the operator of Lemma C in the phase a, all with the SAME parameters s, r_0, lam. Lemmas B, D, E, F, G are applied in each phase separately; their constants do not depend on a.
(a) Under (T), units E = 1: use q := j_1/c_*, c_* = c_*(K,d), tempered with (K/c_*,d) in every phase. In the phases with spectrum in (0,1/2), ||P_1 q P_1|| >= 1 (Lemmas E, F), so (C4), Lemma D and (a) in 4.5 give < A_aOmega_a, w(H_a)A_aOmega_a > >= 3 delta^2. By (H2) the box response is
 >= 2 mu delta^3/h_0 for large L; the end of the proof of Proposition P with a replaced by mu a gives beta_mu = mu^2 beta, log Tr >= N mu^2 a^2/(2C_2), i.e. the constant c mu^8 at u = mu^2 beta/E. []
(b),(c) The constants of Lemma G are uniform in the phases. (Measurability of X_a(E) in (a,E): it is a supremum of matrix elements over a countable dense family of vectors.) Let Lam_0 be the set of phases without gap in case (b), and the set of phases whose spectrum meets (0,u^{-1-eps}) in case (c);
 lambda(Lam_0) >= mu. Let m(x) = lambda{ a in Lam_0 : x is good in the phase a }.
 (b): d = max(ceil p, ceil(10/eta), 6). By Lemma G(2) and Fubini int_0^T (lambda(Lam_0) - m) dx <= (5T/d + C') lambda(Lam_0) for every T, so {x : m(x) < mu/2} has upper density <= 10/d <= eta.
 (c): with T_1, T_2 as in the proof of Theorem 2(b), d >= 200/eps: the same integral over [T_1,T_2] is <= ((eps/32)T_1 + C') lambda(Lam_0), less than half of (T_2-T_1) lambda(Lam_0) = (eps/4)T_1 lambda(Lam_0) for u >= u_0. So there is x' in [T_1,T_2] with m(x') >= mu/2; go on as in Theorem 2(b).
 (beta_d in the definition of T_1 is replaced by the beta obtained below, a function of (d,v,mu).)
 Fix such an x, E = e^{-x}, units E = 1. The numbers X_a = ||P_1 j_1 P_1|| of the phases in Lam_0 lie in a compact subset of (0,infinity) by Lemma G(1) and V2 (in case (c) because x <= T_2 <= log(1/(2m))). Let k run over the finite set KK of integers with 1 <= 2^k X_a < 2 for some of them; q_k := 2^k j_1 is tempered with (4,d) in the phases
 of class k in which x is good. Take lam = lam(4,d), and let V_f, S be built from j_1. For signs sig in {1,-1}^KK
        G_sig = sum_k sig_k G_k,   G_k = 2^k V_f (1 + lam 4^k S)^{-1}   (the operator G of Lemma C for q_k).
 By (C2) ||G_sig|| <= c_f^{1/2} sup_x sum_k 2^k x^{1/2}/(1+lam 4^k x) <= (c_f/lam)^{1/2} sup_y sum_k 2^k y/(1+4^k y^2) <= 4 (c_f/lam)^{1/2} = 8 g_0, independent of the number of terms, in all phases and in all boxes. So A_sig := (8g_0)^{-1} int l_0(t) e^{itH}(G_sig+G_sig^*)/2 e^{-itH}dt = (1/8) sum_k sig_k A_k
 has the properties listed at the end of 4.3. The mean over all signs of < A_{sig,L}Omega_L, w(LL_L)A_{sig,L}Omega_L > is (1/64) sum_k < A_{k,L}Omega_L, w(LL_L) A_{k,L}Omega_L >, which by (H2) and Lemma D has a limit >= (1/64) 3 delta^2 m(x) >= 3 delta^2 mu/128.
 For each large L take the signs with the largest value and conclude as in 4.5 with a replaced by delta^3 mu/(64 h_0). []

### 4.11 Theorem 6. PROVED
Run the proof of Lemma A in the vacuum representation with rho = |Omega><Omega| (S(rho) = 0, Tr H rho = 0; no trace of e^{-tH} is needed): for G_i, B_i as there and s_N the final mixture,
        S(s_N) - t Tr(H s_N) >= sum_i ( |D_i(u_i)|^2/8 - t b |u_i|/2 ) >= sum_i ( a_i^2/(8k_0^2) - t b k_1/(2k_0) ).
Take for G_i the translates of the operator A of Lemma C (radius 2r_0 in units 1/E', E' a good scale as in the proof of Theorem 2(b)) to N points of the ball with mutual distances >= 5r_0/E', B_i = i[H,G_i]/(h_0E'). The response is a_i = (2/(h_0E')) <A Omega, H A Omega> >= 6 delta^3/h_0 (4.5(a), Lemmas B, D).
With t = beta_d/E' = u', beta_d small enough, each term is >= c_0 > 0, a function of (d) only. N >= c (rE')^3 >= c r^3 u^{-3-eps}, and S - u Tr(H.) >= S - u' Tr(H.) because u <= u'. []

## 5. Checks (question (4))
- Free massless gauge field. j = :E x B:. On states of energy <= y one has ||E^-(0)P_y||, ||B^-(0)P_y|| <= C y^2 (Cauchy-Schwarz with |k|^{1/2}, |k| <= y, against H^{1/2}), so ||P_y j_i(0)P_y|| <= C y^4 for ALL y > 0, and V1-V6 hold with F = {E,B,j}. So (T) holds at every E with one K and d = 4:
  Theorem 1 gives (BB) at every scale u. Directly: log Tr' e^{-uH_L} = (pi^2/45)(L/u)^3 (1+o(1)), pi^2/45 = 0.2193. In the box the harmonic modes (compact U(1): electric rotor and magnetic fluxes, energies of order 1/L) multiply Tr by at most a power of L/u: harmless.
- Gap m > 0: L^{-3} log Tr' e^{-uH_L} -> u p_1(u), which is of size e^{-mu} for large u; the conclusion of (BB) fails, as it must. No conflict with Theorem 1: for E > 2m the spectrum does meet (0,E/2), and at u = beta/E, far above the temperature m, the gas is there.
- Topological degeneracy d_0 (or a power of L): changes log M by log d_0, invisible in L^{-3} log M. In the finite-box test of Corollary 4 a gapped theory with d_0 ground states passes only if L/u > (2 log d_0/c)^{1/3}: one must use boxes of that aspect ratio, not 6.
- A theory without stress tensor (generalised free field with gapless mass spectrum) has no reason to satisfy (BB) with this proof; the use of the momentum density in Lemmas E, F is essential for the lower bound on the matrix elements.
- Numbers (check_boxes.py, 1 second). Theorem 3 on the free lattice scalar, m = 0.001 ... 1, u = 1..5, 3u < L < 30, four shapes of w': 1280 cases, no violation. Two free massless polarisations, non-zero modes only: log M/(L/u)^3 = 0.026, 0.123, 0.171, 0.192, 0.208, 0.216
  at L/u = 1, 2, 3, 4, 6, 10 (limit 0.2193). So at L/u = 6 the black-body law holds to 5 per cent; at L/u = 1 a gapless theory shows almost nothing (e^{-2 pi}): aspect ratios of about 3 are really needed, not only by the proof.

## 6. Which difficulties are real (question (2))
- Unknown renormalisation Z(A) of the operator at scale A: not a difficulty for the momentum density. The commutator of the rotation charge with j is j itself; this fixes the normalisation, and gives the alternative "||P_E j P_E|| >= c_*(K) E^4 or no spectrum below E/2" (Lemmas E, F).
  What can go wrong is only that the matrix elements of j grow very fast above the energy E (large K in (T)); then the bounded operator A has small excitation probability. Good scales (Lemma G) avoid this; they are found in every window [x,(1+eps)x] of log-scales. So a positive density of scales is not needed for one-scale statements with loss u^{-eps}.
- Finite box against infinite volume: harmless, given B1-B4. The energy cost per copy is ||[H_L,A_L]|| <= h_0 E, exactly uniform in L, because A_L is averaged over a time of order 1/E. The excitation probability is carried over from infinite volume by the convergence of moments at ONE point (Lemma H);
  no energy density in the box, no bound uniform in L on the box operators, no uniqueness of the box ground state is used. The independence of the (LE)^3 copies uses exact commutativity (B3): this is the input that cannot be replaced by convergence of correlation functions with a fixed number of points.
- Small boxes: Theorem 3; soft.
- Several vacua: harmless if the phases without gap have positive weight in the limit of the box states (Theorem 5). REAL if their weight is zero: nothing is proved then, and nothing can follow from the box pressure in this way, because the box states never see such a phase.
- Degenerate box ground states: harmless; -S(rho) <= 0 in Lemma A works in the right direction.

## 7. The claim of R, Theorem 1045 (lines 34502-34530)
Statement: if a positive measure of the phases (characters) has no gap, then for every eta there is c_eta > 0 with lower log-density{t : t^4 p_1(t) >= c_eta} >= 1-eta; p_1(t) = limiting excess log density with one compact length t.
VERDICT: correct given its inputs. No step found that does not follow. What I checked, line by line, by re-deriving it:
  R Lemma 304/305 (11759-11830)          = Lemma A.                                                    correct
  R (2159)-(2160) (33632-33693)          = Lemma E. R has Gaussian tails and powers of log; same idea.  correct
  R records (2172), density (2188)       = Lemma G.                                                    correct (needs d > 4 and d >= p, as stated there)
  R Theorems 1033, 1034 (S-trick)        = Lemma C. Surprising (no essential selfadjointness, any polynomial bound), but correct: the point is the coercivity (C0).
  R Theorem 1037                         = Lemma B. Needs three space dimensions, one vacuum.           correct
  R Theorem 1038                         = Lemma D.                                                    correct
  R Lemmas 1039-1044 (boxes, phases)     = Lemma H and 4.10.                                           correct
  "L^{-3} log M(t;L^3) -> t p_1(t)"        = remark (1) after Theorem 3; the exchange of a -> 0 and L -> infinity is covered by R (541)-(543) (8975-9050), checked: soft, given one uniform bound on two cubes (Theorem 210).  correct
Inputs of R that I read but did NOT verify down to the lattice (B1-B4 here = R Theorem 961, 31741):
  - Energy bounds in every box, uniform (B2): Theorems 913, 914 (30238-30290), Lemma 915, Theorem 916. They carry the chessboard norm of a single cell from the cubic reference torus P^4 to any box with sides >= 8Q by trace Hoelder and reflections. Read; soft; no error seen, given the
    cell bound (1944) on the CUBIC torus (r_P(O_d) <= C h^{-d-e}, cited there from Lean files; it is Lemma 23.2, (23.12) of NOV, line 15650 ff.), its version for lattice differences, and the count bounds (540)-(543), (1692). With this bound V2 holds with every p > 4.
  - Finite speed (B3): Lemmas 934, 935, Theorems 936 (30940-31015), 937, 961. Mechanism: the relative Euclidean time of two insertions at spatial distance r is continued to a disk |s| < c r by moving one insertion along the two diagonals (positive two-step diagonal transfers, section 84; Lemma 227, 9460);
    the bad constant is removed by a mean-value argument for log|f| (Lemma 934) that uses only the power bound for one insertion. I re-derived Lemma 934 and the first half of Lemma 227 and followed 935, 936, 961: correct given (1941), (1944)-(1945), (1950), Lemma 502, of which only (1941) was read in detail.
  - Convergence of box ground states (B4): Theorem 916 plus (1972), (1975), (1976); compare Lemma I in section 8.
  - Phases, O(4) and Poincare covariance of the limit of the rectangular boxes (Theorems 943, 946-953): not checked; the corresponding statements for the limit of the cubic tori are in NOV.
  - The construction itself (everything before section 500).
Differences to my version: Theorem 1045 speaks only about a set of scales of positive density and only about infinite volume. R Theorem 1022 (33755; not checked by me) has a test at one scale t, but it also contains the pressures with two and three compact periods, (2164); with the crude bounds
known for those it loses six powers of t. Theorem 2(b) here has only the pressure p_1 at one scale and loses t^{eps}.

## 8. What the application to lattice Yang-Mills needs (labels: Lemmas I, J PROVED; the rest is a list of missing inputs)
Lemma I (real-time moments from Euclidean ones). Let tau_L = infinity, B1, B2 with constants independent of L, and suppose that for all n and t_1..t_{n-1} > 0 the Euclidean functions F_L(t_1..t_{n-1}) = omega_L( q_L e^{-t_1H_L} q_L ... e^{-t_{n-1}H_L} q_L ) converge to those of the infinite volume. Then B4 holds.
 Proof. ||e^{-aH_L}q_L e^{-aH_L}||, ||e^{-aH_L} q_L P_0|| <= C(1+1/a)^{p+1}: F_L extends holomorphically to Re t_i > 0 with bounds uniform in L on compact sets, so it converges there locally uniformly (Montel, identity theorem). For a > 0,
 omega_L( q_L(h_1)e^{-aH_L}q_L(h_2)...e^{-aH_L}q_L(h_n) ) = int prod h_i(t_i) F_L( a+i(t_1-t_2), ..., a+i(t_{n-1}-t_n) ) dt converges as L -> infinity; it differs from the moment by <= C a prod ||h_i||_(N), uniformly in L, by (0.2) and ||(1-e^{-aH})B^{-1}|| <= a. []
Lemma J (traces). Let T_a be the transfer matrix on the box at spacing a, top eigenvalue normalised to 1, and suppose H_L is spanned by vectors psi_i which are limits of lattice vectors: <psi_i^a, T_a^{t/a} psi_k^a> -> <psi_i, e^{-tH_L} psi_k> for t = 0 and t = u. Then Tr e^{-uH_L} <= liminf_a Tr T_a^{u/a} = liminf_a M_a(u;L^3).
 Proof. For finitely many independent psi_i with Gram matrix g, the trace of the compression of e^{-uH_L} to their span is sum (g^{-1})_{ik}<psi_k,e^{-uH_L}psi_i>, the limit of the same expressions at spacing a, each of which is a compression of a positive operator and so <= Tr T_a^{u/a}. Take the supremum. []
So in the notation of SETUP.md Theorem 2(b)+3 reads, for a refining sequence a -> 0 with physical lengths u, L fixed:
   if for ONE u >= u_0 and ONE L > 3u   liminf_a log M(u/a;(L/a)^3) < c (1-3u/L)(L/u)^3 u^{-eps},   then in the limit of the box states all phases outside a set of weight < mu have a gap >= u^{-1-eps}.
   Since log M <= p <= 2 log M, the same holds with p(u/a;L/a,L/a,L/a) = 2 log Z(u) - log Z(2u) in place of log M. The right side grows like (L/u)^3 at fixed u, so a bound of the form p <= kappa log(L/u) - C, or any bound p <= o((L/u)^3), at the fixed physical u suffices if L/u is large (depending on u, eps, C_F, p).
Needed from the construction, for boxes L^3 with time period infinity or L (minimal list):
   (i)   vectors and energies as in Lemma J (any space on which e^{-tH_L} and the field act; no completeness);
   (ii)  one field q_L = T_01 at a point with SOME polynomial energy bound in each box, and moments in the box ground state (or Gibbs state on L^4) bounded uniformly in L and converging as L -> infinity;
   (iii) finite speed: q_L averaged in time over |t| <= r commutes with its translate by z if |z| > 2 v r, v independent of L (used only for r of order u, L >> u);
   (iv)  in the limit: V1-V6. NOV proves them for limits of cubic tori L^4; the state of the box L^3 is then the Gibbs state tau_L = L of B4, so the STATES need no rectangular torus. But the one-sided semigroup e^{-tH_L} of (i) and the numbers M(u;L^3) are defined through tori t x L^3.
         For tau_L = L the uniform bound on the moments in B4 is a real requirement (energy bounds relative to H_L do not give it, since the total energy of the box at temperature 1/L need not be bounded); for tau_L = infinity it follows from B2 if the constants are uniform in L.
   (v)   The constants u_0, c depend on C_F, p in V2, i.e. on the unit in which the running coupling is fixed. "u >= u_0" is a fixed physical length, not a limit.
A possible route to (i)-(iii) from the CUBIC torus alone is R sections 500-503, 518-520, 535, 538: the only renormalisation-group inputs there are the cell bound (1944) on the cubic reference torus, i.e. NOV Lemma 23.2 (23.12), the same for lattice differences, and one bound on Z of two cubes (Theorem 210). (ARGUED: I read these sections but did not check every cited step.)
What this does not give: any upper bound on M. The criterion moves the question to: is the pressure at ONE low temperature 1/u smaller than a fixed small power-corrected constant? The number of levels allowed is exp( const (L/u)^3 ).

## 9. Remarks
- Sharper aspect ratio (CITED, not needed): with R Theorem 794 (T^2 times the pressure increments is nonincreasing), each of the three exchanges in Theorem 3 gains a factor u/L, and L > 3u becomes L > 3^{1/2} u, factor (1-3u^2/L^2). I did not check Theorem 794.
- Dependence on K (ARGUED): tracing the constants, g_0 ~ K^2, and a smooth cutoff in Lemma D gives beta(K), c(K) >= exp(-C (1+log K)^4). So Theorem 1 with the crude K = C_F E^{-4} gives nothing at large u (beta(K)/E does not grow); the good scales of Lemma G are essential for Theorem 2.
- The bound holds for any theory that satisfies V1-V6 with a stress tensor; no gauge symmetry, no asymptotic freedom is used.
