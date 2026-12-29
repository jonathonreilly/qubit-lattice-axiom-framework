# attack.md — check of plan-2699: the band reduction and the estimates (I) and (O)

Started 2026-12-28. Written by Claude Opus 5.6, working alone in this folder.
Labels: PROVED (complete argument, hypotheses listed) / CITED / ARGUED / GUIDE (numerical) / GUESS / FAILED.
"The plan" = drafts/push/plan-2699.md; its equation numbers are used. Norms are L^2. L = L_box = 2s, s = 2h.

## Provenance note (written before the analysis was finished)

While searching the index for context I saw the HEADLINE of item 39 of drafts/push/README.md: another session
(row 2705, "Astra 6.3 max") reports on the same question, "The two estimates of plan 2699 can hold, but a gap does
not need them; a repaired target". I read only that headline then. Before I saw it I had, on paper: the algebra of
question 1 (everything holds), the convex class satisfying both estimates, and Ising in a small field as a gapped
theory that breaks (O). The one-move form (section 2), the proofs and the model of section 4 came after it. So the
derivations below are mine, but the direction of the answer to question 2 was not blind. The report itself, 2705.md, was
opened only after sections 0-7 were finished and corrected. Section 9 compares; it takes away part of the novelty of section 2.

## 0. Answer

1. **The finite reduction is right.** Every listed step holds. Two constants are better than printed: the return to
   the actual law costs sqrt(5)/2 and not 2, and the count is 8 x 2^j and not 16 x 2^j (section 1).
2. **Neither (I) nor the bands are needed.** Move the whole exchange in ONE step instead of 64 x 2^J steps. Then the plan's
   identity (1) says exactly p_0 = 2 artanh(||f||^2), where f is the prediction of the exchange from two time slices h
   steps apart, and for a cold box it is enough that ||f|| loses ANY fixed fraction in each of enough ordinary time slabs of
   ratio two, until it is below .1042: no ends, no count, no rate (Theorem 1). The factor 2 in (I) is the price of cutting the exchange
   into 2^J pieces, not a feature of the problem. Three limits. This is a different estimate on different shells (time
   collars, which read the whole three-torus), not (O) with (I) struck out. Smallness of ||f|| at the middle slices is only
   p_0 <= 1/46 said again; the content is in the steps of a factor two. The clause about .1042 cannot be dropped.
3. **Both estimates do hold where a gap is known** (Theorem 2): free massive field, uniformly in the lattice spacing, and
   SU(2) at beta <= 1/200. In two dimensions all I predictions vanish, and on the O shells v_i -> 0 for fixed weights. So
   Wilson's theory should satisfy them if it has the expected gap (ARGUED, section 5).
4. **But neither follows from a gap, not even from an arbitrarily cold box** (Theorem 3: a sequence of gapped models, one
   for each J and m). They ask that a ratio of two numbers falls, also when both numbers are already negligible. The repair
   is to ask nothing once the prediction is small.
5. **The pair is not easier than the gap.** It implies a cold box and asks for more (section 6).

Advice for the four sessions: build on the reduction, stop the work on (I) (briefs 1 and 3 of the plan), and put brief 2
on time slabs with the function f of Theorem 1. That is the same difficulty as the gap, but nothing on top of it.

## 1. The steps, one by one

| Step | Verdict | Remark |
|---|---|---|
| (1) | holds | c = (1-g)/(1+g) = tan^2(angle/2). h odd: u = sqrt c. h even: sqrt c <= u, the direction that is used. |
| (2) | holds | Triangle inequality on the sphere. It can only lose: the sum is never below arccos b. |
| Collars, types I/O, f_{j+1} = K_j f_j | holds | The weight factorises as c_sigma x inner_sigma(X_j) x outer(X_j); the second bit and its weight sit in the outer factor, so the chain is Markov also in the mixture. |
| Count (3) | holds, with room | j initial I shells force k + 1/2 <= 2^(j+2) + 10/m, so k <= 2^(j+2) - 1: at most 8 x 2^j moves for both ends, not 16 x 2^j. |
| Even part, (4) | holds | See 1.1. |
| Return to the actual law | holds, constant improved | sqrt(5)/2 in place of 2, for all z, no case distinction. See 1.2. |
| (5) | holds | Schur test on DD^T. |
| (7), (8), (9) | hold | The mixed Hessian is at most 18 beta (6 faces x 3 links); internal and external energy are each at most 9 beta a_y; E a_y <= d_i because S_i^c contains S_{i+1}. (9) gives v^2 <= C/(1+C). |
| (11), (12) | hold | Slack (a-3b)^2 or (a-b)(a+7b); then geometric-arithmetic mean. |
| (15) | holds | With the two better constants: arccos b <= sqrt5 B_J^2 [64(2q)^J + 8 sum (2q)^j p^(J-1-j)]. With the plan's q = 1/4, p = 1/2, B = 1 this needs J = 12 and not 14. |

Not checked, because outside the list: (6), (10), (13), (14), (16), (17). The numbers of section 7 agree with the
conclusion of (10). The step from p_0 <= 1/46 to a gap was not re-derived here (one-coupling.md, checked by others).

### 1.1 One law along a whole run
PROVED (the plan's argument, re-derived). Let a_i, b_i be the inner integrals up to X_i for the two positions, equal
coefficients. Inside the last I surface X_j everything is invariant under R up to the choice of position, so
a_i(Rx) = b_i(x) for all i <= j. The law nu changes only the factor outside X_j, to (w + w o R)/2. So nu is R-invariant,
H_i = (a_i - b_i)/(a_i + b_i) is the prediction at X_i for every i <= j, it is odd, and H_{i+1} = E_nu(H_i | X_{i+1}).
Hence z = ||H_j|| <= prod ||K_i^nu||_odd. And E_mu H_j^2 = E_nu H_j^2, because H_j^2 and a_j + b_j are even.
**Warning for users:** this needs ONE law, symmetrised at the last I surface of that move. Bounds proved for laws that are
symmetrised at each shell separately belong to different measures and must not be multiplied. nu depends on the move and on j.

### 1.2 The return, with a better constant
**Lemma 1 (PROVED).** Let |H| <= 1, E_mu H = -delta, E_mu H^2 = z^2, |delta| < 1, and let
N = E_mu[(H+delta)^2/(1+delta H)]/(1-delta^2), the plan's formula for ||f_j||^2. Then
    N = (1-delta^2) E_mu[H^2/(1+delta H)] - delta^2 <= (1+|delta|) z^2 - delta^2 <= z^2 + z^4/4 <= (5/4) z^2.
*Proof.* Pointwise (H+delta)^2 = (1+delta H)(delta^2 + (2 delta - delta^3) H) + (1-delta^2)^2 H^2. Divide by 1 + delta H, take the mean
with E_mu H = -delta, divide by 1 - delta^2: this is the first equality. Then 1 + delta H >= 1 - |delta|, and
(1+x) z^2 - x^2 is largest at x = z^2/2. QED
The plan's own derivation (density (1+delta H)/(1-delta^2), prediction (H+delta)/(1+delta H), delta = -E_mu H from fairness) is correct.
GUIDE: work/diag_fail.py, 20000 random instances with an exact involution, 60 digits: equality holds, largest ||f_j||/z = 1.038.
(A first version of the test in double precision failed an assertion 12 times; all 12 have 1-|delta| < 4e-8 and are rounding.)

## 2. (I) is not needed: move the whole exchange at once

Let T be the plan's transfer operator, H = T (x) T, S the exchange of the two copies (it commutes with H), s = 2h,
b = Tr T^(2s)/(Tr T^s)^2 = e^(-p_0). In each of two opposite layers choose H or HS with equal weights; call the choices
sigma, sigma' = +-1. For an arc I of time steps that contains the first layer and has at most h steps let X_I be the fields of both copies on
its two end sections, and f_I = E(sigma | X_I). X_tau, f_tau is the case of tau ordinary steps on each side, 2 tau + 1 <= h.

**Theorem 1 (PROVED).**
(a) E sigma sigma' = (1-b)/(1+b) = tanh(p_0/2) <= ||f_I||^2 for every such arc, **with equality if I has h steps**.
(b) f_I' = E(f_I | X_I') for I inside I'. The law is exactly invariant under exchanging the two copies on the upper section alone
    (with everything between the layers on that side), and f_I is odd under it. No symmetrisation and no return is needed.
(c) For tau_0 < 2 tau_0 < ... < 2^N tau_0 <= (h-1)/2 and v_i = ||f_{tau_(i+1)}||/||f_{tau_i}||:  p_0 <= 2 artanh(prod v_i^2).
(d) For Wilson's action (7) and (8) hold in the slabs tau_i <= |time| <= 2 tau_i (tau_i >= 128), S_i being the pair of time collars at
    distance tau_i + 16 l, with the same constants; so (9) there with a constant C_i gives v_i^2 <= C_i/(1+C_i), and
    **p_0 <= 2 artanh prod_i C_i/(1+C_i)**. (9) itself is the open hypothesis. It gives p_0 <= 1/46 if prod C_i/(1+C_i) <= tanh(1/92) = .010869:
    7 slabs with C = 1, 12 with C = 2, 48 with C = 10.
(e) The same with one copy, T for H, a full centre cut for S and r_1 for b.
*Proof.* (a) S commutes with H, so the weights of (sigma,sigma') are Tr H^s = (Tr T^s)^2 if sigma = sigma' and Tr H^s S = Tr T^(2s) otherwise. That gives the
first equality; (1-e^(-p))/(1+e^(-p)) = tanh(p/2). Let I' be the arc I moved by h; it contains the second layer and shares no step with I. Then sigma - X_I - X_I' - sigma' is a
Markov chain, so E sigma sigma' = E[f_I(X_I) f_I'(X_I')] <= ||f_I||^2 by Cauchy-Schwarz and the translation by h. If I has h steps, X_I and X_I' are the same two sections,
and both arcs carry the kernels of H^h and H^h S, which are symmetric because S commutes with H. So f_I = f_I'.
(b) Markov property. Exchanging the copies on the upper arc from the first to the second layer turns H into HS in both layers, so it maps
(sigma,sigma') to (-sigma,-sigma') and preserves the weights.
(c) (a) and (b), with ||f_{tau_0}|| <= 1. (d) In the plan's proof of (7), (8) only this is used: S_i separates inside from outside, S_i^c contains S_{i+1}, the
faces near S_i are Wilson faces, and the lists of links are disjoint. All this holds for time collars; at the two layers the two site averages
merge everywhere, because S commutes with the average, so there is no special vertex at all. (8) gives v_i^2 <= Var H_r <= C_i(1-v_i^2).
(e) The centre cut commutes with T and is an involution. QED
GUIDE: work/check_identity.py, exact on small Ising chains, h odd: p_0 = 2 artanh(u^2) to 1e-9, together with (1) and (2). work/check_referee.py, 200 random positive T,
h = 2..8, both parities: equality at arc length h to 1e-9, ||f_I||^2 decreasing before that.

*What this means.* The plan's (2) with a single move is an identity, and the shells around a single move are time slabs. If the exchange is cut in
c of the three space directions, one pays a count 2^(cj) and needs the rate 2^(-c) per doubling: the plan has c = 1, Theorem 1 has c = 0. By the triangle
inequality the band sum is never below the angle of the single move, and by the equality in (a) the criterion loses nothing: p_0 <= 1/46 if and only if ||f_I||^2 <= tanh(1/92)
(||f_I|| <= .10425...) for an arc of h steps. So **a box that is certified by (I) and (O), or in any other way, meets the criterion of Theorem 1 too.** (For even h, as in the plan, this
needs the arc of h steps, h/2 on one side and h/2 - 1 on the other. At the symmetric sections, arc h - 1, it can fail: .0189 at p_0 = 1/46, h = 8, two-state T.)
ARGUED: what bands buy is a smaller set of readers (the transverse torus has two directions and not three). In a massive theory this changes the distance at
which the bit is lost from about (3/2) xi log(L/xi) to about xi log(L/xi), which is no reason to accept a rate.

*What it does not mean.* (i) (I) and (O) are replaced by another inequality, for time collars. I have no proof that (O) at the ends of bands implies it, or the other way round.
(ii) At the arc of h steps the criterion is p_0 <= 1/46 in other words. Theorem 1 is a gain in form only: one function, one quadratic inequality per slab, any constant.
(iii) In the model of Theorem 3 the slabs do not lose either: there ||f_I||^2 = 2 e^(-ys)(1+o(1)) and v_i = 1 - O(e^(-ys)). So the estimate must be asked only while ||f|| is above .1042.

## 3. Where a gap is known, both estimates hold

**Theorem 2 (PROVED).** There is an absolute constant K such that in both of the following cases, for every J >= 1, every even m >= 64 (with Mm >= K in (A)) and
every move, all shells except at most K log(J+2) satisfy: on I, T_{*,i} <= 1/10 and v_i <= 1/10; on O, (9) with C = 1/100. So (I) holds with
eps = 1/40 and e_J = K log(J+2), and (O) holds.
(A) Free massive scalar field: sites of the torus s x L^3, action (1/2) sum_bonds (d phi)^2 + (1/2) M^2 sum phi^2, 0 < M <= 1, exchange of sites. K does not depend on M,
    so the statement is uniform in the lattice spacing.
(B) SU(2), Wilson action, beta <= 1/200.

**Two dimensions (PROVED; a smaller claim).** Gauge theory on the two-dimensional torus, compact group, plaquette weight sum_l d_l a_l chi_l with 0 < a_l < a_0 = 1 for l != 0.
Every move between two mixed layers has g = 1 exactly and all its predictions H_i vanish, so (I) is empty and these moves cost nothing. At the two end moves ||f_R|| = c a^((2R)^2) (1+o(1)),
a = max a_l, with c > 0 depending on the weights; so for fixed weights v_i -> 0 along the O shells. (9) is not proved here, and no constant can be uniform in the weights: for
a_l = e^(-eps l(l+2)) and eps s L -> 0 all v_i of the first move tend to 1 (work/check_referee.py). There p_0 is large, as it should be.

The proof turns the plan's own (8) around: a Poincare inequality at the scale of the shell forces the loss.

**Lemma 2 (labels; PROVED).** Let P be the actual law (label kappa = (sigma,sigma')) or nu (label (sigma,sigma',cap), cap = w or w o R). Given kappa the fields have a Gibbs law P_kappa
with the gluing pattern kappa: for cap = w o R change variables outside X_j by the reflection of the whole torus with exchange of the copies at
times 1..h. Suppose every P_kappa has Poincare constant lambda in the metric of (7), and the maximal correlation of kappa with the fields of the closed
shell i is rho_i < 1. Then (9) holds for every centred unit F of X_i, with C_i = 18 beta/(lambda n_i^2 (1-rho_i^2)). So ||E(F|X_{i+1})||^2 <= C_i, and under nu T_{*,i} <= sqrt(C_i).
*Proof.* Var H_r = E Var(H_r|kappa) + Var E(H_r|kappa) <= D(H_r)/lambda + rho_i^2 Var H_r. This is (9); with (8), v^2 <= C_i(1-v^2). For T_*: a_t = 1_{A_t} sgn f and b_t = 1_{B_t} sgn g are odd
under R, so centred under nu, and E a_t b_t <= sqrt(C_i) (P(A_t) P(B_t))^(1/2). Integrate over t with Cauchy-Schwarz; the integral of P(A_t) is E f^2 = 1. QED

**Lemma 3 (readable labels; PROVED).** If the laws P_kappa on the closed shell i differ by at most t <= 1/30 in total variation, for all pairs, then rho_i^2 <= 1/4.
*Proof.* Let psi(kappa) be centred with norm 1 and pi_0 the smallest probability of a label, so |psi| <= pi_0^(-1/2). With a reference label o,
E(psi|fields) = sum pi_kappa psi_kappa (dP_kappa - dP_o)/dP has L^1 norm <= 2t and is bounded by pi_0^(-1/2). So rho_i^2 <= 2t pi_0^(-1/2).
*Actual law:* c <= ||f_i||^2 <= E|f_i| <= t, since f_i is the difference over the sum of two mixtures of laws within t. So g = (1-c)/(1+c) >= .935 and pi_0 = g/(2+2g) >= .24.
*Law nu:* likewise |delta|^2 <= z^2 <= ||H_i||^2 <= E_nu|H_i| <= t, so (G_BB/G_AA)^(1/2) = (1+delta)/(1-delta) lies in [.69, 1.45]. In units of G_AA^(1/2) the labels (A,A), (A,B), (B,A), (B,B) have
masses 1, g, g r, r with r = (G_BB/G_AA)^(1/2), each split between the two caps (R exchanges (A, w o R, sigma') and (B, w, sigma')). So pi_0 >= .098. QED

It remains to check lambda and the total variation. Two labels that differ in one component have laws whose patterns differ only on a set Delta:
the band (inside radius m/2 + 1), the layer h (time distance h = L/4), or, for the cap, |x - c| >= d - 1 in layer 0 and layer h. The distance between Delta and the closed shell i is
>= R_i/2, >= L/50, >= R_{i+1}/3 respectively (the last one for i + 1 < j, because d >= R_j + m/2; so one shell per run is given away). A collar S separates them: in (B) S lies next to the shell, in (A) next to Delta.

**(B), proof.** In the variables links, temporal links and, at the two layers, two site variables per site, every variable lies in at most 6 plaquettes and a plaquette has at most 6 variables.
So |Hess V| <= 36 beta for every pattern, and for every convex combination V_u of two patterns. The unit 3-sphere has Ric = 2, so Ric + Hess V_u >= 2 - 36 beta >= 1.82, which is a Poincare constant
(Bakry-Emery). Merging two site variables into one link at most doubles the energy, so lambda >= .91 in the metric of (7), and C_i <= .14/n_i^2 <= 1/100 for n_i >= 4.
*Total variation.* Let |G| <= 1 depend on the shell, g = E(G|S), h = conditional heat of g on S at time 1/(36 beta), as in (7). The conditional laws on S and beyond do not depend on u, so
E_u G = E_u h for all u, and E_u|grad h|^2 <= 36 beta. With W = V_1 - V_0: d/du E_u h = -Cov_u(h,W) = -<grad h, Q^(-1) grad W>, where Q = nabla*nabla + Ric + Hess V_u on gradient fields (Helffer-Sjoestrand).
Conjugate Q by e^(theta), theta = dist(.,Delta)/2, a function of the index only: nabla*nabla + Ric is diagonal in the index, and Hess changes by at most .65 x 36 beta <= .12. So the real part stays >= 1.7 and, S including its neighbours,
|1_S Q^(-1) 1_Delta| <= e^(-dist(S,Delta)/2)/1.7. W has at most 32 L^3 variables with |grad_e W| <= 12 beta, so |grad W| <= 68 beta L^(3/2), and the total variation, half the supremum over G, is at most (1/2)(36 beta)^(1/2) 68 beta L^(3/2) e^(-dist(S,Delta)/2)/1.7 <= L^(3/2) e^(-dist(S,Delta)/2)/20.
Since L = 64 x 2^J m and R_i = 2^(i+1) m with m >= 64, three such terms add up to at most 1/30 for all i >= K log(J+2). QED

**(A), proof.** Here the mixed Hessian is <= 8, so (7), (8) hold with 8 in place of 18 beta, for every pattern; lambda = M^2. So C_i = 8 x (4/3)/(M n_i)^2 <= 10923/(M R_i)^2 <= 1/100 if MR_i >= 1046.
*Total variation.* Let S separate Delta from the collar X (the side of the shell towards Delta). Under both patterns the conditional law of phi_X given phi_S is the same N(B phi_S, K_0). Let r_l be the canonical correlations of
phi_S and phi_X under P_kappa. Then phi_X has law N(0, K_0 + Q) and K_0^(-1/2) Q K_0^(-1/2) has eigenvalues y_l = r_l^2/(1-r_l^2); so its relative entropy to N(0,K_0) is (1/2) sum (y_l - log(1+y_l)) <= (1/4) sum y_l^2, and by Pinsker two patterns
differ by at most (sum r_l^4/2)^(1/2) + the same for the other pattern, if all r_l^2 <= 1/2.
*Canonical correlations.* Let w be the distance from S to X. In all three cases w >= R_i/3 >= L 2^(i-J)/96, and the region between them has at most K w^2 L^2 sites. Cut it into p = floor(Mw/250) >= 4 parts; w/p >= 250/M >= 128. The correlation operator is a product U_p...U_1.
In one part, F -> H_F is linear and injective where U_q F != 0, H_F = <c_F, phi>, |c_F|^2 <= (8/n^2)||F||^2 and <c_F, G c_F> >= ||U_q F||^2, G the covariance. By min-max the l-th singular value satisfies
r_l^2 <= (8/n^2) x (l-th eigenvalue of 1 G 1 restricted to the part). So |U_q|^2 <= 8/(M n)^2 <= e^(-2), and sum r_l^6 <= (8/n^2)^3 Tr 1 G^3 1 (Berezin-Lieb). G^3(x,x) = int (t^2/2) e^(-M^2 t) e^(t Lap)(x,x) dt is at most
its value on the ordinary torus, since walks on the glued two-copy graph project to walks on the torus; that is <= K/M^2 in four dimensions. With n >= w/(32p) this gives |U_q|_6^6 <= K (Mw)^4 (L/w)^2, and by Hoelder for
Schatten norms (sum r_l^4)^(1/4) <= |U_1|_6 |U_2|_6 e^(-(p-2)) <= K (Mw)^(4/3) (L/w)^(2/3) e^(-Mw/250).
So the total variation is <= K (Mw)^(8/3) (L/w)^(4/3) e^(-Mw/125), which is <= 1/90 for all i >= log2(J+1) if Mm >= K. No constant depends on M. QED

**Two dimensions, proof.** Two layers with patterns A, B glue the plaquettes of the two copies to a closed surface; the two site averages at an end of a band are one branch point (four half-links meet in it). If A and B are mixed there are 4 branch
points, the Euler number is -4, and G_AB = sum_l d_l^(-4) a_l^(2 x area) does not depend on A, B. So v_A = v_B. The inner square with one branch point is a disc of twice the area for both positions, so H_i = 0. For the end moves compare
two discs, prod (sum_l d_l a_l^A chi_l) over the holonomies U and V of the two copies, A = (2R)^2, with a cylinder of the same total area, sum_l a_l^(2A) chi_l(U) chi_l(V^-1). To leading order f_R = (1/2) a^A sum d_l (chi_l(U) + chi_l(V)) over the l with a_l = a,
and U, V are nearly independent Haar variables. For the last claim G_00 -> infinity while G_0B, G_BB stay bounded, so g -> 0, c -> 1, and prod v_i >= sqrt c. QED

## 4. But a gap, or a cold box, does not give them

**Theorem 3 (PROVED).** For all J >= 1, even m >= 64 and y >= 3 there is a translation-invariant nearest-neighbour model with finitely many states per site, reflection symmetric, with strictly
positive kernel and positive semidefinite T, such that on the plan's torus, with eta = e^(-L),
 - the top eigenvalue of T is simple and the next one is at most e^(-y)(1+eta) times it, and p_0 <= 5 e^(-ys) (so the box is as cold as one likes);
 - for every move with j >= 1 initial I shells, T_{*,i} >= 1 - eta and v_i >= 1 - eta for ALL i < j;
 - for the first move, v_i >= 1 - eta on ALL its O shells.
So neither (I) nor "v_i <= p < 1 on all but o(J) O shells", which is what (9) is used for, follows from a gap and a cold box.
The model depends on J, m and y (one constant, zeta, is tuned to L): this is a sequence of theories, not one theory in growing boxes.

*The model.* At each site a label c in {0,1,2} and a spin e = +-1. Allowed neighbours: equal labels along the time and the two transverse directions; along x only (0,0), (1,2), (2,1). Each violation costs a factor eps.
On an x-bond with labels (1,2) there is a factor e^(ee')/cosh 1. Each label c != 0 costs a factor e^(-zeta). One time step: product over sites of 1[c=c'] k_c(e,e') + eps, with k_0 = 1/2, k_1 = k_2 = (1 + ee'/2)/2.
This kernel is a sum of positive semidefinite ones, so T >= 0 (not > 0: k_0 has rank one). The reflection in x is combined with 1 <-> 2. Exchange acts on sites.

*Proof.* At finite volume everything below is continuous in eps, so take eps = 0 first. Then every connected component of space-time carries one of three states: 0, or "a" (label 1 at odd x), or "b" (label 1 at even x). In state 0, T has
rank one, eigenvalue 1. In state a or b the spins form L^3/2 independent pairs along x (dimers), each with a 4 x 4 transfer matrix T_d > 0 with top eigenvalue lam, positive top vector om, next eigenvalue ratio .760. Choose zeta so that
e^(-zeta L^3) lam^(L^3/2) = e^(-y). The spectrum of T is 1, and e^(-y) times products of dimer eigenvalues. With Q = Tr T^s - 1 = 2 e^(-ys)(1+o(1)), b >= (1+Q)^(-2), so p_0 <= 2Q <= 5 e^(-ys).
*I shells.* Both layers are mixed (also for the reflected cap), so the glued graph is connected and one state rules both copies. In state 0 nothing depends on the bit: H_i = 0. In state b, for even k, the end of the band at z_k = km + 1/4 separates the sites
km, km+1, which form a dimer; the end at z_{k+1} = (k+1)m - 1/4 separates (k+1)m - 1 (odd) from (k+1)m, which do not. The inner integrals factorise over dimers, and dimers that touch or lie outside the surface do not see the bit. An uncut dimer, exchanged or not, gives
om om om om (1 + O(.76^(R_i))). A cut dimer gives om om om om (theta + O(.76^(R_i))), where theta = .746 < 1 is the purity of one half of the dimer in the normalised vector K^(1/2) M om (T_d = M K M; the exchange acts in the middle of a time step). There are L^2 cut dimers and at most (m/2+1) L^2 others in the band, so a_i/b_i <= theta^(L^2/2) for every
boundary field, R_i >= 2m >= 128. So H_i <= -1 + 2 theta^(L^2/2) in state b, and by oddness H_i >= 1 - 2 theta^(L^2/2) in state a (R maps a to b). For odd k exchange a and b. So f = H_i/||H_i|| and g = H_{i+1}/||H_{i+1}|| vanish in state 0 and are, with
the same sign, +-nu(a or b)^(-1/2) up to a factor 1 + O(theta^(L^2/2)) otherwise. Hence T_{*,i} and v_i are 1 - O(theta^(L^2/2)).
*O shells of the first move* (nothing exchanged, or the first band). If one of the two layers is mixed, both copies are in the same state. If none is, they are independent. So on the event E that the copies are in different states, f_i = 1; when both are in state 0, f_i is one constant,
the same for all i; the rest has probability O(e^(-2ys)), while P(E) >= K e^(-ys). So ||f_{i+1}||/||f_i|| = 1 - O(e^(-ys)), and e^(-ys) <= e^(-3L/2). All errors so far are far below eta = e^(-L).
Finally choose eps > 0 so small that all finitely many quantities move by less than the remaining room; ||H_i|| and ||f_i|| are positive at eps = 0. QED
GUIDE: work/dimer_model.py computes .760, .746 and the bounds over all boundary fields.

*Why it happens and what it does not show.* The prediction is carried by a rare event (the box sits in a false vacuum) that every surface can read. The absolute statement is fine: here all u_AB are at most of order e^(-ys/2), and (2) gives a cold box. Only the RATIO
does not fall. For a fixed action and L -> infinity local signals e^(-MR) with R <= L/32 beat such global events, so this is no evidence against the pair in one fixed continuum theory. It shows that "gap implies (I) and (O)" cannot be proved from locality, reflection positivity, a gap and a
cold box; one also has to exclude rare sectors.

**Repair of the pair, if bands are kept (PROVED).** Ask for v_i <= q (or p) only while the incoming norm is above the floor phi 2^(-j)/(J+1), j the number of I shells of the move. Norms do not increase along the shells, so u_AB is at most the product bound or the floor,
and the floors add at most (sqrt5/2)(64 phi/(J+1) + 8 phi J/(J+1)) <= 45 phi to sum u_AB. phi = 1/1000 costs .045 of the allowed .1038.

## 5. Wilson's theory, and the target I would use

**Proposition 4 (PROVED; what is sufficient).** For labels as in Lemma 2 let R_i* be the maximal correlation of X_i and X_{i+1} under every P_kappa. Then v_i and, on I, T_{*,i} are at most R_i* + rho_i^2.
*Proof.* For centred a(X_i), b(X_{i+1}): E ab = E Cov(a,b|kappa) + Cov(E(a|kappa), E(b|kappa)). QED
So (I) and v_i <= p follow, with 2q and p small, which is all that (3) and (15) use (not (9), which speaks of gradients), if at all but o(J) shells (M) R_i* is small and (TV) the total variation of Lemma 3 is small: distant links forget each other, and they forget where the ends are.

ARGUED: Wilson's SU(2) satisfies both if it has the expected gap 1/xi and one vacuum. The first forgetting is e^(-R/xi). For the second, two independent reasons to see the bit are weighed: local readings, total signal (L/xi) e^(-R/xi), and global rare events (a second vacuum e^(-cL^4), something winding
around the time circle e^(-L/(2 xi)), an electric flux e^(-sigma L^2/2)); the latter are far below e^(-L/(32 xi)), the smallest local signal used. Since m >= (J+1)^2 d_beta, all but O(1) shells are beyond xi log(L/xi) for large J. What is not proved is (M) for annuli (a spectral gap gives it only for flat slabs) and (TV): a spectral gap controls an L^2
distance, and at the first surface that distance is of order exp(const L^2), so a gap alone gives the loss only after a distance of order xi L^2. This is where Theorem 3 lives.

**Target (E), to replace (I) and (O).** *For one J and one A there are arbitrarily large beta and 128 <= tau_0 <= A d_beta such that in the box with h = 2^(J+1) tau_0 + 2 the function f of Theorem 1 satisfies v_i <= p in N slabs [2^i tau_0, 2^(i+1) tau_0], i < J, p^N <= .1042,
unless ||f_I|| <= .1042 already for some arc I of at most h steps.*
Any p < 1 will do (p = 1/2: N = 4; p = .954, that is C = 10 in (9): N = 48). By Theorem 1 it gives p_0 <= 1/46 with s = 2h <= A' d_beta, A' = 2^(J+2) A + 4. The last clause makes it as weak as it can be: by the equality in Theorem 1(a) it holds in every such box with
p_0 <= 1/47. So it is the cold box itself in another form, and it asks nothing that a gap with one vacuum does not give. Without the clause it would fail in the model of Theorem 3. For use by the sessions: (9) for the time collars and this one function, two ordinary Wilson copies, no ends of bands anywhere.
GUIDE, a warning for that work: do not ask for one constant C in every slab. For L >> xi the exchange stays readable up to tau of order xi log(L/xi) and then disappears at once: in the free field with mass x L = 64 the readability (section 7) is 1, .84, .011, 2e-6 at
tau = 2, 4, 8, 16 (L = 128). Nearly all of the loss sits in one or two slabs. What has to be small is the product in (d).

## 6. Is the pair easier than the gap? Where is the coupling of order one?

ARGUED, except where a theorem is named. No. The pair implies a cold box, and by Theorem 1 the box is cold exactly when one ordinary quantity, the readability of the exchange from two time slices, is small; the pair asks for that and in addition for a rate at the ends of 64 x 2^J bands, which a cold box does not need and (Theorem 3) does not imply.
In the slab form the remaining estimate, asked for all functions with the right symmetry, is the spectral gap itself: f_tau is antisymmetric in the two copies on each side, and there two copies lose the factor (lambda_1/lambda_0)^(2 tau) from tau to 2 tau. The coupling of order one is hidden in the words "for each large J" and "except o(J) shells". The bands start at
m = (J+1)^2 d_beta, and d_beta = L_RG^(K(beta)) is not the correlation length: by the comment after Theorem 1 of one-coupling.md the running coupling there is about B_0, a large constant, and a cold box needs a size of order exp(C_0 B_0) d_beta, C_0 = 3 pi^2/11. So between d_beta and xi lie about 3.9 B_0 doublings at weak coupling. There a free field is the right picture, and in the free field both estimates
sit at their critical values (section 7): the sum over bands tends to a constant as the number of bands doubles, so 2q = 1 on average, and at an end move the ratio on O shells creeps up to 1. Nothing is gained there. These shells are paid by o(J). Every gain has to come from shells at R >= xi, where the coupling is of order one or larger, and there (I) and (O) say that distant links forget, which is the gap. An expansion in g^2(R) starts from these critical values,
so a fixed eps in (I), or a fixed C in (9) over many shells, is a statement about g^2(R) of order one, whatever the method.

## 7. Numbers (GUIDE only)

Free scalar in 4D, two copies, exact determinants for every transverse momentum (work/free_scalar.py, free_shells.py, angle_middle.py). Total angle of the band path, N = L = 64:

| mass x L | 1 move | 2 | 4 | 8 | 16 moves |
|---|---|---|---|---|---|
| 1 | 1.476 | 2.403 | 3.342 | 4.018 | 4.340 |
| 8 | .652 | .869 | 1.130 | 1.336 | 1.434 |
| 16 | .141 | .188 | .247 | .299 | .326 |
| 32 | .0045 | .0061 | .0082 | .0104 | .0117 |

The massless sum converges as the bands get thinner: each move costs const/(number of moves), the marginal rate 1/2. With a mass the bands cost a factor 2 to 3 in the angle and are otherwise harmless: at mass x L = 16 the single move certifies the box (.141 < .2078), 16 bands do not (.326).
*Readability* below is sqrt(1 - BC^2), BC the Hellinger affinity of the two laws on the shell, with the opposite layer kept fixed. For a fair bit it bounds ||f|| from above and is sharp within a factor sqrt 2; it is not ||f|| itself.
Readability per doubling, L = 128, bands of width 2, R = 2, 4, 8, 16: massless 1.00, .61, .15, .036 (ratio 1/4 once R^2 > mL, nothing before; the average is 1/2, single shells are far from it), mass x L = 64: 1.00, .12, .001, 0. The global bit: massless 1, 1, 1, .91; mass x L = 64: 1, .84, .011, 2e-6.
First move, that is O shells, same rings (work/free_endmove.py): massless ratios per doubling .87, .68, .81, and .87, .90, .90 for the part with zero transverse momentum, which has a logarithm and dominates in the end; mass x L = 64: .13, .009, 0.
Angle between v_{N/4} and v_{3N/4}, massless, N = 32, 64, 128: 1.013, 1.004, 1.000. This agrees with the conclusion of (10).

## 8. Hostile reading

**The referee.** One fresh subagent (another instance of the author's own kind of model, so not an independent school) read an earlier version of sections 1.1, 1.2, 2, 3, 4, Proposition 4 and the repair, without my reasoning. It accepted
Lemma 1, 1.1, the proofs of Theorem 1, Lemmas 2 and 3, Theorem 2 (A) and (B), Proposition 4 and the repair. It found these errors; all are corrected above:
1. Theorem 1(a) had the equality for odd h only, but the boxes of the plan have even h. So the sentence "whenever (I) and (O) certify a box, Theorem 1 certifies it too" did not follow. The arcs of h steps repair it.
2. Theorem 1(d) read as if (9) were proved in the slabs. It is the open hypothesis.
3. **One claim was wrong.** Theorem 2 had a part (C) saying that (9) holds in two dimensions with absolute constants. I had not proved it, and the loss it would give is false at small area. What is left is the smaller claim in section 3.
4. Theorem 3 was stated for every eta > 0, but for fixed J and m the construction gives only a fixed, extremely small eta; and it was not said that the model changes with J and m.
5. The limits (i)-(iii) in section 2 were missing.

I verified 1 and 3 myself (work/check_referee.py); the earlier version is kept as work/attack_before_referee.md. **Nobody but me has read the corrected text.** Also not checked by anybody else: the argued part of section 5, sections 6, 7 and 9, the tables and the scripts. Theorem 3 for eps > 0 rests on continuity in a finite
system, without a value for eps. Nothing here was formalised.

**The first step that does not follow.** *In the plan*, in the stretch I was asked to read: none in the finite reduction. The first unproved statement there is GUESS I, and by Theorem 1 one can do without it. *In this file*: section 5, "Wilson's SU(2) satisfies both if it
has the expected gap". A spectral gap gives a loss per time step for flat slabs, in L^2. (M) for square annuli and (TV) need more, and I have no proof that they follow. No statement marked PROVED uses that step, but the last sentence of item 3 in section 0 does. *On the way
to the mass gap*: Target (E) itself, the loss in the slabs at tau of order xi for Wilson's action. Nothing in this file bears on its truth.

## 9. Comparison with row 2705

I read the summary and sections 2, 5, 7 and 10 of drafts/push/2705.md, and the headings of the rest. I did not check its proofs.

**Same conclusions.** Both estimates hold at strong coupling (there beta <= 1/512, on every I shell for large J; here beta <= 1/200, with K log(J+2) exceptions). Neither follows from a gap with a cold box. (I) should not be required.

**Better there.** Its counterexamples are gauge theories: SU(2) links with a periodic interaction, and one SU(2) gauge field with neutral site fields that has all lattice symmetries and defeats both estimates for every mesh. My model in section 4 is a discrete spin model for even m; its only
merit is that it is short. For the statement "a gap does not give the pair" use 2705, if its proofs stand.

**Not new here.** The identity E sigma sigma' = (1-b)/(1+b) = tanh(p_0/2) is its (29) taken with one move, and its (31) with one move is the equality in Theorem 1(a) at the middle cut. The same four weights 1, P, P, 1 are already in section 1 of the older note swaps113.md. Row 2705 also says what limit (ii) says: the exact budget is
the cold box again and "makes no independent progress". I did not search the whole record, so I claim no priority for the rest of section 2 either.

**In this file and not in the parts of 2705 that I read.** The step-by-step check with the two better constants; the free massive field, uniformly in the lattice spacing; the exact chain in ordinary time slabs, Theorem 1 (b)-(d), with the conclusion that the bands can be dropped; the repair with floors.

**The two repaired targets.** Row 2705 keeps the bands and asks that the integral of |a_A - a_B| |c_0 - c_E|, the moving end against a distant full exchange, sums to at most 2/47: its (42). I drop the bands: Target (E). **PROVED, one line:** with a single move U_0 = T in its (40), so (40) is an equality and (42) reads 2(1-b) <= 2/47, that is
b >= 46/47. For any number of moves the sum in (42) is at least 2(1-b). So a single move is the weakest case of (42) as well, and both targets come down to the same thing: p_0 <= 1/46, shown by a loss per scale at physical distances. Neither session has a proof of such a loss for Wilson's action.

RESULT: PARTIAL (new statement: Theorem 1 (b)-(d), plan 2699 with the whole exchange made in one move, a gain in form only) — the finite reduction is right, both estimates hold in the free massive field and at strong coupling but do not follow from a gap, and they can be replaced by the loss of any fixed fraction of one prediction f per doubling of an ordinary time slab until ||f|| <= .1042, so the next step I would try is (9) for the time collars and this one function f_tau.
