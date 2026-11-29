lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-29T15:28Z

# Row 1801, gap-su2-sheets-fable: Peierls cluster bound for thin frustrated sheets (ladder SU2, rung SW-c)

Started 2026-11-29T03:28:34Z (date -u), at commit a434beae5, by Claude Fable 5.2 at high effort on the Mac mini worker. Not checked by another model. Research-stage working state, no status.

## 0. Plan (written before any reading beyond the row brief)

Target. For 4D SU(2) Wilson at beta in [2, 8], with the exterior integrated: an activity bound

  sum over connected clusters Gamma containing a given plaquette of e^(kappa_bad |Gamma|) P(Gamma frustrated) <= 1/8,

with explicit kappa_bad > 0 and delta_0, uniform in the volume. Or a proof that no such bound holds at some beta in [2, 8], with the consequence for rung S2. Then, if time remains, the persistence radius of the certified CHIMNEY-WELL.

Steps, one per response, each appended here before the next.

1. Repo search and inputs: ladder SU2.md, row 1794 sections 5-7, row 1734, check 1800 if present, crux card section 3.
2. Kill test first: does P(Gamma frustrated) decay like exp(-c beta |Gamma|) with c large enough against the cluster count, or does TW3's n/6 power show a real obstruction?
3. Attack by the chosen method (to be fixed after step 1).
4. U(1) twin and 5D SU(2) reading of each claim.
5. Persistence radius of CHIMNEY-WELL, if time remains.
6. Ladder update and RESULT line.

## 1. Reading log and repo search (written 2026-11-29T03:43Z, date -u)

Read in full: the row brief (FINISH row 1801); GOAL.md; FINISH.md header, 'How we work', 'Working efficiently', 'Rules'; library/ladders/SU2.md; library/gap-purity-crux-card.md; row 1794 (library/gap-su2-wells-fable.md, all sections); row 1734 sections 2 to 3.5 (library/gap-largen-vort-fable.md: Lemma V1, Theorem V2, Corollary V2c); the class (6.4) and Lemma O1-STEP of row 1781 (library/gap-purity-direction-neon.md lines 196-201); repairs 7.3 of row 1783 (library/gap-o1step-neon.md); Lemma RP and Lemma CB of library/gap-s1-opus.md 3.1-3.2 (site-plane reflection positivity and the run-length chessboard proof, rebuilt there). Check 1800 (library/gap-su2-wells-fable-check-astra62.md) is not in the checkout at commit a434beae5; it was not read.

Facts taken as CITED:
- TW1 (row 1734 Lemma V1; row 1794 5.1): for a set R of free links, k: R -> {0,1}, S(k) = the plaquettes with an odd number of k-links: E[exp(-2 beta sum_(S(k)) c) | exterior] = 1.
- TW2 and TW3 (a), (b) (row 1734 Theorem V2; row 1794 5.1): on the even torus E exp(-2 beta c(U_p)) <= 1, and E prod_(p in S) exp(-2 beta c(U_p)) <= 1 for a set S of one orientation. Both rest on the chessboard estimate on the mixed unit board.
- Lemma RP and Lemma CB of library/gap-s1-opus.md: reflection positivity for site planes and the chessboard estimate on closed cells, with a full proof (two directions, a twisted measure; the proof does not use the number of directions).
- The consumer: class B of row 1781, (6.4): sup over p of sum over connected clusters Gamma containing p of exp(kappa_bad abs(Gamma)) sup_U abs(K_Gamma(U)) <= 1/8, with the bad set read on fine plaquettes (repair 7.3 (4) of row 1783): U_bad(U; delta_0) = {p : c(U_p) <= -1 + delta_0}.

Repo search (grep of library/open-core.md and the FINISH rows, relative paths): no hit for "Peierls" or "frustrated sheet" in open-core.md; "chessboard" has no hit there. FINISH rows that touch the target: 1734 (twist, one plaquette), 1794 (TW3, power n/6; "the power n/6 does not beat a cluster count at beta <= 8"), 1801 (this row). The cluster sum is not on file. Related files by name: gap-vortex-astra.md, gap-sheet-field.md, gap-long-sheet-guide-astra.md, gap-pinsheet-guide.md (not read; they concern the large-N and pinning lanes by their FINISH rows).

## 2. Kill test and choice of method (ARGUED unless marked; the proofs are in sections 3 to 6)

Convention as in row 1794: Wilson weight exp(beta sum_p c(U_p)), c = (1/2) Tr, unit quaternions, d = 4, torus (Z/L)^4. bad_delta(U) = {p : c(U_p) <= -1 + delta}. For a set Gamma of plaquettes write {Gamma bad} for the event that Gamma lies in bad_delta(U). Clusters: Gamma is connected when its plaquettes are connected through shared links. A plaquette has 4 links and each link 5 other plaquettes, so the plaquette graph has degree Delta = 20.

Count (PROVED in section 3): at most (e Delta)^(n-1) connected sets of n plaquettes contain a given plaquette. So with a bound P(Gamma bad) <= x^n the target sum is at most e^kappa x / (1 - 20 e e^kappa x), which is <= 1/8 exactly when e^kappa x <= 1/(8 + 20 e) = 1/62.37. In logarithms: -log x >= 4.134 + kappa.

Kill test 1 (the "no bound" side of the brief is false). PROVED in section 4 (Theorem E). The event {Gamma bad} has small Haar entropy: given all other links, one link puts its plaquette into the cap c <= -1 + delta with probability at most eps_E = e^(beta delta) D(4 beta) cap(delta), and half of the plaquettes of any Gamma can be given private links. So P(Gamma bad) <= eps_E^(n/2), for every beta, every exterior and every volume, and eps_E -> 0 as delta -> 0. So at every beta an activity bound of the target form holds for delta_0 small enough. No beta in [2, 8] kills the target. What a proof must deliver is the size of delta_0.

Kill test 2 (energy alone cannot pay at beta = 2, even with the full power). PROVED as arithmetic. The best energy weight per plaquette is exp(-2 beta (1 - delta)). At beta = 2 this is at least e^-4 = 1/54.6 > 1/62.37 e^-kappa as soon as kappa > 0.134 or delta > 0.034. So near beta = 2 a bound of the target form with a moderate delta_0 needs entropy as well as energy, or a cluster count below 20 e.

Kill test 3 (where the power n/6 comes from, and what can replace it). The twist is exact on coboundaries: P(dk bad) <= exp(-2 beta (1 - delta) abs(dk)), full power (TW1). The loss in TW3 (c) comes from mixing orientations by Hoelder. For U(1) there is no loss at all: every sign pattern lowers the partition function (Proposition U1 in section 7). For SU(2) the same statement is a positivity question for spin-foam amplitudes and is open. What is available for SU(2) is the chessboard estimate on boards whose tiles hold several orientations. Section 5 uses the board of closed unit 3-cubes in the slices x_sigma = const (three orientations in one tile) and the board of closed unit hypercubes (all six).

Method chosen: two theorems and their union.
- Theorem E (entropy; finite energy only; every exterior; power n/2). Gives delta_0 of order 10^-4 on all of [2, 8].
- Theorem T (energy; twist plus chessboard on the 3-cube board; even torus; power n/3 for every Gamma, full power for coclosed Gamma). Gives delta_0 of order 10^-1 for beta from about 6.5 to 8.
- The hypercube board with a finite exact computation of one combinatorial constant theta_Q (section 6) improves n/3.

Status at 2026-11-29T03:49Z (date -u): sections 0 to 2 written. Sections 3 to 5 below hold the proofs.

## 3. Lemma COUNT (connected sets). PROVED

**Lemma COUNT.** Let G be a graph in which every vertex has at most Delta neighbours, and v a vertex. The number of connected vertex sets with n elements that contain v is at most (e Delta)^(n-1).

Proof. Number the neighbours of each vertex from 1 to at most Delta. For a connected set S with v in S run breadth-first search inside S from v, taking neighbours in the fixed order. This gives a spanning tree of S, rooted at v, in which each vertex w has a set of children, labelled by different numbers in {1, ..., Delta}. The labelled tree is a subtree with n vertices of the infinite rooted Delta-ary tree that contains its root, and it determines S. The number a_n of such subtrees has the generating function A(x) = x (1 + A(x))^Delta, so by Lagrange inversion a_n = (1/n) binom(Delta n, n - 1). Then a_1 = 1, a_2 = Delta, and for n >= 3: a_n <= (Delta n)^(n-1)/(n (n-1)!) = Delta^(n-1) n^(n-1)/n! <= Delta^(n-1) e^n/n <= (e Delta)^(n-1), by n^n/n! <= e^n and e/n <= 1. QED

Use. Plaquette graph of Z^d or of the torus (side at least 3): vertices are plaquettes, edges join plaquettes with a common link. Delta = 4 (2(d - 1) - 1): 20 in d = 4, 28 in d = 5. Put C = 20 e = 54.366. If P(Gamma bad) <= w^abs(Gamma) for every Gamma, with C e^kappa w < 1, then for every plaquette p

  sum over connected Gamma containing p of e^(kappa abs(Gamma)) P(Gamma bad) <= e^kappa w/(1 - C e^kappa w),   and this is <= 1/8 exactly when e^kappa w <= 1/(8 + C) = 0.016034.   (3.1)

Since {Gamma bad} decreases in Gamma, the left side of (3.1) bounds E[e^(kappa abs(C_p)); p bad], where C_p is the connected component of p in the bad set. So (3.1) is stronger than the component form.

## 4. Theorem E: the entropy bound, every exterior, power n/2. PROVED

Notation. z(x) = 2 I_1(x)/x is the integral of exp(x <e, U>) over S^3 (Haar, e a unit vector). D(x) = e^x/z(x) = x e^x/(2 I_1(x)), D(0) = 1. cap(delta) = Haar{g : c(g) <= -1 + delta} = (theta - sin theta cos theta)/pi with cos theta = 1 - delta (as in row 1794, 5.4). For small delta, cap(delta) = (4 sqrt 2/(3 pi)) delta^(3/2) (1 + O(delta)).

**Lemma D-MON. PROVED.** D is increasing on [0, infinity). Proof. (log D)' = 1/x + 1 - I_1'/I_1 = 2/x + 1 - I_0/I_1 (by I_1' = I_0 - I_1/x), and I_0 - I_2 = (2/x) I_1 gives I_0/I_1 = 2/x + I_2/I_1 < 2/x + 1. QED

**Lemma CAP (one link). PROVED.** d >= 2, Wilson conditional law of one link l given all other links (l lies in at most 2(d - 1) plaquettes of the action). For a plaquette p at l and delta in (0, 2]:

  P( c(U_p) <= -1 + delta | all links except l ) <= eps_E(beta, delta) := e^(beta delta) D((2d - 4) beta) cap(delta).

In d = 4: eps_E = e^(beta delta) D(4 beta) cap(delta).

Proof. Write c(U_q) = <U_l, s_q> for the plaquettes q at l, with unit quaternions s_q that do not depend on U_l (row 1794, 4.1). Put g = the sum of s_q over q != p, so abs(g) <= 2d - 3, and f = s_p + g. The conditional density of U_l against Haar is exp(beta <f, U>)/z(beta abs(f)). On the event A = {<s_p, U> <= -1 + delta}: <f, U> <= -1 + delta + abs(g). Haar(A) = cap(delta). If abs(g) >= 1: abs(f) >= abs(g) - 1 and z increases, so P(A) <= cap(delta) e^(beta delta) e^(beta (abs(g) - 1))/z(beta (abs(g) - 1)) = cap(delta) e^(beta delta) D(beta (abs(g) - 1)) <= cap(delta) e^(beta delta) D((2d - 4) beta) by Lemma D-MON. If abs(g) < 1: the numerator is at most cap(delta) e^(beta delta) and z >= 1. QED

**Theorem E.** d = 4, any beta > 0, delta in (0, 2]. Let Gamma be a finite set of n plaquettes.
(i) Wilson law on a finite box of Z^4 with any frozen exterior, all links of Gamma free; or the Gibbs conditional law in any region of Z^4 of the same kind: P(Gamma bad | exterior) <= eps_E^(ceil(n/2)).
(ii) Torus (Z/L)^4, L >= 3: P(Gamma bad) <= eps_E^(m), with m = ceil(n/2) if n < L, and m >= (n/2)(1 - 1/L) in general.
In dimension d the same holds with n/2 replaced by 2n/d.

Proof. For a direction mu let Gamma_mu be the plaquettes of Gamma whose plane contains mu. Each plaquette lies in two of the four sets, so some mu has abs(Gamma_mu) >= n/2 (in dimension d: 2n/d). For p = (x; mu nu) in Gamma_mu (x the base point, the corner with the smallest coordinates) take the link l(p) = (x, e_nu). A plaquette that contains this link and whose plane contains mu lies in the plane mu nu; so the only other plaquette whose plane contains mu and which contains l(p) is (x - e_mu; mu nu). Call x_mu the level of p. (i) Order Gamma_mu by increasing level, p_1, ..., p_m (any order inside one level). Then l(p_i) lies in no p_k with k > i: such p_k has a level at least that of p_i, and the only other candidate has a lower level. So the events {p_k bad}, k > i, do not depend on the link l(p_i) once p_1, ..., p_(i-1) are removed from the product. Integrate l(p_1) first, given all other links: by Lemma CAP, E[prod_(k>=1) 1{p_k bad}] <= eps_E E[prod_(k>=2) 1{p_k bad}]. Repeat. This gives eps_E^m for the event {Gamma_mu bad}, which contains {Gamma bad}. (ii) On the torus the levels are cyclic. Choose a level a with the fewest plaquettes of Gamma_mu (none if abs(Gamma_mu) < L, at most abs(Gamma_mu)/L in general), remove these plaquettes, and order the rest by the level a + j, j = 1, ..., L - 1. The link l(p) of a plaquette of level a + 1 lies, beside p, only in a plaquette of level a, which was removed. The rest is as in (i). If n < L and abs(Gamma_mu) >= n/2 no plaquette is removed. QED

Sizes (closed forms, floats, /tmp/row1801-sheets/consts.py): D(8) = 29.82, D(12) = 53.83, D(16) = 82.18, D(24) = 149.7, D(32) = 229.6. With delta = 10^-4: eps_E <= 1.38 x 10^-4 on beta in [2, 8] (largest at beta = 8).

Twins. U(1) twin (cosine action): Lemma CAP and Theorem E hold verbatim with z = I_0, D = e^x/I_0(x) (increasing by the same computation with I_1/I_0 < 1), cap(delta) = theta/pi, of order delta^(1/2) in place of delta^(3/2). So Theorem E reads dim G in the exponent of delta and nothing else. 5D SU(2): holds with D(6 beta) and power 2n/5. It reads neither the commutator nor the sign of anything.

What Theorem E does not give. The constant D(4 beta) is the price of the worst exterior (five staples that all oppose s_p). It grows like beta^(3/2). So the bound gets weaker as beta grows, while the event gets rarer. Energy is not used.

## 5. Theorem T: the energy bound on the torus, full power minus one quarter per monopole hypercube

Torus (Z/L)^4, L even, L >= 4, N = L^4 sites. Wilson law. Z(b) for a function b on plaquettes is the partition function with couplings b_p. For a set pi of plaquettes, beta^pi is the coupling beta off pi and -beta on pi. Call pi flippable if Z(beta^pi) <= Z(beta), that is E exp(-2 beta sum_(pi) c) <= 1.

### 5.1 Reflection positivity and the chessboard estimate on mixed boards

**Lemma RP (site planes).** CITED: row 1734, 3.4 (i) (PROVED there for the Wilson law); the same proof is Lemma RP of library/gap-s1-opus.md 3.1.

**Lemma RP-L (link planes). PROVED here (a rebuild of the Osterwalder-Seiler statement; their paper was not read).** Fix a direction sigma and j. R is the reflection x_sigma -> 2j + 1 - x_sigma. Lambda_+ = {x_sigma in {j+1, ..., j+L/2}}, Lambda_- = R Lambda_+; the two sets are disjoint and cover the torus. L_+ are the links with both ends in Lambda_+, A_+ the bounded measurable functions of L_+, and (RU)_((x, mu)) = U_((Rx, mu)) for mu != sigma, (RU)_((x, sigma)) = the inverse of U_((Rx - e_sigma, sigma)). Then on real F, G in A_+ the form E[F . (G o R)] is symmetric and positive semidefinite.

Proof. Links: L_+, L_- = R(L_+), and the crossing links, which are the sigma-links from level j to j + 1 and from level j + L/2 to j + L/2 + 1. Plaquettes: those with all links in L_+, their mirror images, and the crossing plaquettes. A crossing plaquette at the first plane has two crossing links a_y, a_y' (y, y' = y + e_mu neighbours in the three-dimensional layer), one link V_e of level j + 1 in L_+ and one link of level j, which is W_e := (RU)_e, e = (y, y'). Its term is c = <a_y^-1 W_e a_y', V_e>, where <A, B> = (1/2) Tr(A B^-1) is the real inner product of R^4 on unit quaternions. It satisfies <g A h, g B h> = <A, B>. The same form holds at the second plane. Put k(W, V) = exp(beta sum_e <W_e, V_e>) and W^a_e = a_y^-1 W_e a_y'. The integral over the crossing links of the first plane is K(V, W) = integral da k(W^a, V). For every gauge function h, k(W^a, V) = k(W^(a h), V^h), and Haar measure is invariant, so K(V, W) = double integral da dh k(W^a, V^h). The kernel k is positive definite (a real inner product is; sums and, by the Schur product theorem, the exponential series keep this). So for a bounded function phi the double integral of phi(V) phi(W) K(V, W) equals the double integral of k against nu x nu, nu the image of phi(W) dW da under (W, a) -> W^a. It is >= 0, and K is symmetric. Now change variables on L_- to W = (RU) restricted to L_+ (a relabelling with inversions; it keeps Haar measure). The action is A_+(V) + A_+(W) + the crossing terms. So Z E[F . (G o R)] = double integral dV dW (F e^(beta A_+))(V) (G e^(beta A_+))(W) K_1 K_2, with K_1, K_2 the kernels of the two planes, each a positive definite symmetric kernel in the restrictions of V and W to one layer. Their product is positive definite and symmetric. QED

**Lemma CBG (chessboard, mixed boards). PROVED given the run-length argument of Lemma CB (library/gap-s1-opus.md 3.2, PROVED there for two site directions).** Split the directions into site directions S and link directions Lam. Cells: Q_t = product over i in S of {t_i, t_i + 1} times product over i in Lam of {t_i}, t in (Z/L)^4. A(Q_t) are the functions of the links with both ends in Q_t. Reflections: x_i -> 2j - x_i for i in S, x_i -> 2j + 1 - x_i for i in Lam. In each direction exactly one element of the generated group maps the cell factor at 0 to the one at t_i (the translation by t_i for even t_i; for odd t_i the reflection x -> t_i + 1 - x in a site direction and x -> t_i - x in a link direction). Call the product g_t and (theta_t f)(U) = f(g_t U). Then for bounded measurable f_t >= 0 in A(Q_0):

  E[ prod_t theta_t f_t ] <= prod_t ( E[ prod_s theta_s f_t ] )^(1/N).

Proof. The proof of Lemma CB uses, for each reflection, only that the cells of one half lie in Lambda_+ and the Cauchy-Schwarz inequality of Lemma RP; then it treats one direction after the other (its steps (3), (4)). Here: site directions by Lemma RP, link directions by Lemma RP-L. The cells with t_i in {j, ..., j + L/2 - 1} (site) or {j + 1, ..., j + L/2} (link) lie in Lambda_+. QED

Three boards are used. Board H: S = all four directions; the cells are the closed unit hypercubes, with 32 links and 24 plaquettes each; every plaquette lies in 4 cells. Board B_sigma: Lam = {sigma}; the cells are the closed unit 3-cubes in the slices x_sigma = const, with 12 links and 6 plaquettes; every plaquette perpendicular to sigma lies in 2 cells; plaquettes that contain sigma lie in no cell. Board M_(mu nu): S = {mu, nu}; every cell holds one mu nu-plaquette (the board of row 1734).

### 5.2 Classes, patterns, coboundaries

Q = Q_0 = {0, 1}^4. A plaquette q of Q has an orientation mu nu and transverse coordinates (a_rho, a_sigma) in {0, 1}^2. Its class is cl(q) = the set of all mu nu-plaquettes (x; mu nu) of the torus with x_rho = a_rho and x_sigma = a_sigma modulo 2. For T a set of plaquettes of Q the pattern is pi(T) = the union of cl(q), q in T. The 24 classes are disjoint, each has N/4 elements, so abs(pi(T)) = abs(T) N/4 and pi(T Delta T') = pi(T) Delta pi(T') (Delta = symmetric difference).

Fact P1. {g_t q : t} = cl(q), and each plaquette of cl(q) equals g_t q for exactly 4 values of t. Proof. In a transverse direction rho, g_t maps the coordinate a_rho to t_rho + a_rho (t_rho even) or t_rho + 1 - a_rho (t_rho odd); both are a_rho modulo 2. In the directions mu, nu the cell factor {0, 1} goes to {t_mu, t_mu + 1}. A plaquette of the class at (x_rho, x_sigma) lies in the cells with t_rho in {x_rho, x_rho - 1}, t_sigma in {x_sigma, x_sigma - 1}. QED

Fact P2 (coboundaries of Q give coboundaries of the torus). For a link l of Q of direction mu at transverse coordinates b, put Lam(l) = {(x, e_mu) : x_i = b_i modulo 2 for the three i != mu}. A torus plaquette (x; mu nu) contains the two mu-links at x and x + e_nu; their nu-coordinates have different parity; so it contains exactly one link of Lam(l) if (x_rho, x_sigma) = (b_rho, b_sigma) modulo 2 and none otherwise. A plaquette without direction mu contains none. So the set of plaquettes with an odd number of links in Lam(l) is the union of the classes of the three plaquettes of Q at l: d Lam(l) = pi(d_Q l). By additivity modulo 2, for every set k of links of Q: d(Lam(k)) = pi(d_Q k), with Lam(k) the sum modulo 2 of the Lam(l). The flip U_l -> -U_l on the links of Lam(k) keeps Haar measure and changes the sign of c exactly on pi(d_Q k) (this is the change of variables of TW1). Hence for every set F of plaquettes of Q and every k:

  Z(beta^(pi(F Delta d_Q k))) = Z(beta^(pi(F))).   (5.1)

Fact P3 (the cube is acyclic). A set T of plaquettes of Q is a coboundary d_Q k if and only if every one of the eight boundary 3-cubes of Q contains an even number of plaquettes of T. (Cellular cohomology of the 4-cube with Z_2 coefficients vanishes in degree 2. Checked by exact enumeration in section 5.5: the coboundaries form a space of dimension 17 = 24 - 7, and 7 is the rank of the parity map to the eight 3-cubes, whose eight parities sum to zero.) The same holds for a 3-cube: a set of its faces is a coboundary of a set of its edges if and only if its size is even.

Notation: for T a set of plaquettes of Q, dl(T) is the set of boundary 3-cubes of Q that contain an odd number of plaquettes of T (the monopole 3-cubes of T). abs(dl(T)) is even. A boundary 3-cube is (sigma, s): the face x_sigma = s. The plaquette mu nu at (a_rho, a_sigma) lies in exactly the two 3-cubes (rho, a_rho) and (sigma, a_sigma).

### 5.3 Lemma FLIP. PROVED given Lemma CBG

**Lemma FLIP.** Let T be a set of plaquettes of Q such that dl(T) is not the set of all eight boundary 3-cubes. Then pi(T) is flippable: E exp(-2 beta sum over pi(T) of c) <= 1.

Proof. Step 1 (one orientation). For a set S of mu nu-plaquettes of the torus, E prod_(p in S) exp(-2 beta c(U_p)) <= 1. This is TW3 (b) of row 1794. Proof by board M_(mu nu): f_t = exp(-2 beta c) for the cells of S and 1 for the others; Lemma CBG bounds the mean by a product of powers of E exp(-2 beta sum over all mu nu-plaquettes of c), which is 1 because the set of all mu nu-plaquettes is the coboundary of the staggered link set of row 1734, 3.4 (iv).
Step 2 (board B_sigma). Let F_0 be a set of plaquettes of Q that are perpendicular to sigma, and A_s its part in the 3-cube (sigma, s), s = 0, 1. Suppose each A_s has even size or is a single plaquette. Then pi(F_0) is flippable. Proof. Every plaquette of pi(F_0) is perpendicular to sigma and lies in two cells of board B_sigma. The cell C_t in the slice x_sigma = t_sigma, with t_sigma = s modulo 2, contains exactly the plaquettes g_t q, q in A_s (Fact P1 in the three directions of the slice; A_s is read in the 3-cube C_0). So exp(-2 beta sum_(pi(F_0)) c) = prod_t theta_t f_(s(t)) with f_s = exp(-beta sum_(q in A_s) c(U_q)) in A(C_0). By Lemma CBG the mean is at most R(A_0)^(1/2) R(A_1)^(1/2), where R(A) = E prod over all cells t of theta_t f = E exp(-2 beta sum over pi_3(A) of c), and pi_3(A) is the pattern of A in every slice: for a face mu nu of C_0 at a_rho, all mu nu-plaquettes with x_rho = a_rho modulo 2, at every x_sigma. If abs(A) is even, A is a coboundary in the 3-cube (Fact P3), so by Fact P2 in three dimensions pi_3(A) is, in each slice, the coboundary of a link set that is the same in all slices. Such a link set has no sigma-links, and a plaquette mu sigma contains its two mu-links at two neighbouring slices, both in the set or both not. So pi_3(A) is a coboundary on the torus and R(A) = 1. If A is a single plaquette, pi_3(A) is a set of one orientation and R(A) <= 1 by Step 1.
Step 3 (choice of F_0). Let W = dl(T), not all eight. Some direction sigma has at most one of (sigma, 0), (sigma, 1) in W. On each side s the six plaquettes of the 3-cube (sigma, s) are in bijection with the six other boundary 3-cubes (rho, r), rho != sigma: each face of a 3-cube lies in exactly one other boundary 3-cube. Let W' be W without the two sigma-cubes, read as a set of faces. If no sigma-cube is in W, abs(W') is even: put A_0 = W' (as faces of (sigma, 0)), A_1 empty. If (sigma, s_1) is in W, abs(W') is odd: put A_(s_1) = one element w of W', and A_(1 - s_1) = W' without w (even size). In both cases F_0 = A_0 + A_1 satisfies the hypothesis of Step 2, and dl(F_0) = W: on the cubes (rho, r) the parities are those of A_0 Delta A_1 = W' (the two sides are read in different plaquettes, one in each side, of the same 3-cube (rho, r)); on (sigma, s) the parity is abs(A_s).
Step 4. dl(T Delta F_0) is empty. By Fact P3, T Delta F_0 = d_Q k. By (5.1), Z(beta^(pi(T))) = Z(beta^(pi(F_0 Delta d_Q k))) = Z(beta^(pi(F_0))) <= Z(beta). QED

Exception. The one class that is left is dl(T) = all eight: every 3-cube of the torus then holds an odd number of plaquettes of pi(T). Smallest example: the two 12-plaquettes of Q at (a_3, a_4) = (0, 0), (1, 1) and the two 34-plaquettes at (a_1, a_2) = (0, 0), (1, 1). Whether these patterns are flippable for SU(2) is open (OPEN item (MONO-F)). Removing any one plaquette from such a T changes two parities, so T minus one plaquette is flippable.

### 5.4 Theorem T. PROVED given Lemma CBG

For a set Gamma of plaquettes of the torus, call a unit hypercube Q_t a monopole hypercube of Gamma if each of its eight boundary 3-cubes contains an odd number of plaquettes of Gamma. M(Gamma) is the number of monopole hypercubes. A monopole hypercube contains at least 4 plaquettes of Gamma (each plaquette lies in two of the eight 3-cubes), and each plaquette lies in 4 hypercubes, so M(Gamma) <= abs(Gamma).

**Theorem T.** Torus (Z/L)^4, L even, L >= 4, every beta > 0, every delta in (0, 1], every set Gamma of plaquettes (connected or not):

  P( Gamma bad ) <= exp( -2 beta (1 - delta) ( abs(Gamma) - M(Gamma)/4 ) ) <= exp( -(3/2) beta (1 - delta) abs(Gamma) ).

In particular the full power exp(-2 beta (1 - delta) abs(Gamma)) holds when Gamma has no monopole hypercube: for every Gamma with at most 3 plaquettes; for every coclosed Gamma (every 3-cube of the torus holds an even number of plaquettes of Gamma: the thin closed vortex sheets); and for every Gamma all of whose plaquettes contain one common direction mu (Remark 1).

Proof. Put T_t = g_t^-1 (Gamma cap Q_t), a set of plaquettes of Q, and f_t = the indicator that c(U_q) <= -1 + delta for all q in T_t. Then theta_t f_t is the indicator that the plaquettes of Gamma in Q_t are bad (c does not see the orientation), and prod_t theta_t f_t is the indicator of {Gamma bad}. By Lemma CBG on board H, P(Gamma bad) <= prod_t P(pi(T_t) bad)^(1/N); here prod_s theta_s f_t is the indicator that all plaquettes of pi(T_t) are bad (Fact P1). For F a subset of T: P(pi(T) bad) <= P(pi(F) bad) <= E prod over pi(F) of exp(-2 beta (c + 1 - delta)) = exp(-2 beta (1 - delta) abs(F) N/4) Z(beta^(pi(F)))/Z(beta). If dl(T_t) is not all eight take F = T_t; otherwise take F = T_t minus one plaquette. In both cases pi(F) is flippable (Lemma FLIP and the Exception). So P(pi(T_t) bad)^(1/N) <= exp(-2 beta (1 - delta) e_t/4) with e_t = abs(T_t), or abs(T_t) - 1 for a monopole hypercube. Sum: the sum over t of abs(T_t) is 4 abs(Gamma). QED

Remarks.
1. A monopole hypercube needs plaquettes of Gamma in all eight boundary 3-cubes, and a plaquette lies in the 3-cubes of its two transverse directions only. So M(Gamma) = 0 if all plaquettes of Gamma contain one common direction mu (the 3-cubes (mu, s) stay empty), and in particular for one orientation. Sets perpendicular to one direction can have monopole hypercubes (a corner of three faces on one side and the opposite corner on the other side).
2. Sharpness of 3/4 for this method: the set Gamma = pi(T) of the Exception has M(Gamma) = abs(Gamma).
3. Theorem T bounds the event for a fixed Gamma. It uses no entropy: it is the same for delta -> 0.
4. The loss sits where it should: at 3-cubes with an odd number of bad faces, which are the Z_2 monopoles on which thin sheets end. For 127 of the 128 monopole patterns of a hypercube reflection positivity still gives the full power.

### 5.5 Exact enumeration (a cross-check of 5.2 and 5.3; not a proof step)

Script /tmp/row1801-sheets/thetaq.py (python3 -I, integers only, numpy bit tables over the 2^24 subsets of the 24 plaquettes of Q; numeric lock held; peak memory 220 MB; memory_pressure 62 percent free before the run). Results: the coboundaries d_Q k form a space of dimension 17 (131,072 sets), and each meets every boundary 3-cube evenly. The family of Step 2 has 5,683 sets. Its translates by coboundaries cover 16,646,144 = 127 x 131,072 subsets: all classes of dl but one. With e(T) = the largest size of a subset of T in this family: e(T) = abs(T) for all T with abs(T) <= 3; the minimum of e(T) is abs(T) - 1 for 4 <= abs(T) <= 20 (60 sets at abs(T) = 4); the minimum of e(T)/abs(T) is 3/4. This agrees with Lemma FLIP and the Exception. Without the translation by coboundaries (the family of Step 2 and the coboundaries only) the minimum ratio is 3/8, at abs(T) = 8.

## 6. The cluster bounds (the target of the row)

C = 20 e = 54.366, log(8 + C) = 4.1331 (floats of closed forms, consts.py and consts2.py in /tmp/row1801-sheets, python3 -I). All sums are over connected sets Gamma of fine plaquettes that contain a fixed plaquette p; bad means c(U_q) <= -1 + delta_0.

**Corollary PE-T (energy form). PROVED given Theorem T and Lemma COUNT.** Even torus, L >= 4, any volume. If

  (3/2) beta (1 - delta_0) >= log(8 + 20 e) + kappa_bad,   (6.1)

then sum over Gamma of e^(kappa_bad abs(Gamma)) P(Gamma bad) <= 1/8. Proof: (3.1) with w = exp(-(3/2) beta (1 - delta_0)). QED

| delta_0 | kappa_bad | holds for beta at least |
|---|---|---|
| 1/10 | 1/10 | 3.136 |
| 1/4 | 1/10 | 3.763 |
| 1/4 | 1 | 4.563 |
| 1/2 | 1/10 | 5.644 |
| 0.647 | 1/10 | 8 |

**Corollary PE-E (entropy form). PROVED given Theorem E and Lemma COUNT.**
(a) Every even or odd torus with L >= 4, every beta in [2, 8]: delta_0 = 2 x 10^-5, kappa_bad = 1/10. Then P(Gamma bad) <= eps_E^(3 abs(Gamma)/8), eps_E <= 1.233 x 10^-5 on [2, 8], and the sum is at most 0.120 < 1/8.
(b) Gibbs laws of Theorem E (i) (no wrapping; every frozen exterior), every beta in [2, 8]: delta_0 = 10^-4, kappa_bad = 1/4. Then P(Gamma bad | exterior) <= eps_E^(abs(Gamma)/2), eps_E <= 1.380 x 10^-4, and the sum is at most 0.084 < 1/8. On tori with L >= 64 the same constants give at most 0.0838.
Proof. (3.1) with w = eps_E^(3/8) (Theorem E (ii): m >= (n/2)(1 - 1/L) >= 3n/8 for L >= 4), respectively w = eps_E^(1/2). For (b) on the torus with L >= 64 the terms with n >= L are bounded with the exponent (n/2)(1 - 1/L); they add at most 4 x 10^-5. eps_E increases in beta, so beta = 8 is the worst case. QED

**Theorem SHEET (union; the answer to the target). PROVED given Lemma CBG.** For 4D SU(2) Wilson on every even torus with L >= 4 and every beta in [2, 8]:

  sup over p of sum over connected Gamma containing p of e^(kappa_bad abs(Gamma)) P(Gamma lies in bad_(delta_0)) <= 1/8

holds with kappa_bad = 1/10 and
- delta_0 = 2 x 10^-5 for all beta in [2, 8];
- delta_0 = 1/10 for beta in [3.14, 8];
- delta_0 = 1/4 for beta in [3.77, 8];
- delta_0 = 1/2 for beta in [5.65, 8].
All constants are independent of the volume. The first line holds for every frozen exterior as well (with delta_0 = 10^-4 where no ring wraps the torus). The other lines are torus statements.

So the second alternative of the brief (no bound at some beta) is false: PROVED by the first line.

**What stays open in the target: a moderate delta_0 for beta in [2, 3.14).** The two mechanisms do not yet multiply. Theorem T has the energy exp(-(3/2) beta (1 - delta)) per plaquette and no entropy. Theorem E has the entropy cap(delta) per two plaquettes with the worst-case constant D(4 beta). At beta = 2 the energy alone is e^-3 = 1/20 per plaquette and the count needs 1/62.4.
ARGUED (sizes only, not proved): a combined form is within reach of the same tools. After the exact flip of a coboundary pattern the bad event becomes {c >= 1 - delta on the pattern}, which has entropy (D(6 beta) cap(delta))^(rho) per plaquette, rho the density of plaquettes with private links in the pattern. With energy power 3/4 and rho >= 1/2 this would give, at beta = 2, the condition e^(-3(1 - delta)) (53.8 cap(delta))^(3/8) <= 1/62.4, that is delta_0 about 0.011. I did not prove this: the flip of Lemma FLIP is an inequality (boards B_sigma and M), so the indicator must be carried through two chessboard steps and rho computed for each of the 127 classes. It would move delta_0 at beta = 2 from 2 x 10^-5 to about 10^-2, not to order one. An order-one delta_0 at beta = 2 is not to be expected at all: see 6.2.

### 6.1 The coarse form of class B. PROVED as arithmetic on Theorems T and E

The class of row 1781, (6.4), sums over connected clusters of coarse blocks. A coarse cell of side L_c = 4 holds 6 x 4^4 = 1536 fine plaquettes (count each plaquette in the cell of its base point). Let X be a set of m cells and B_X the event that each cell of X holds a bad fine plaquette. Choosing one bad plaquette per cell: P(B_X) <= 1536^m max over the choices of P(the m chosen plaquettes are bad). Theorems T and E hold for sets that are not connected. With cell graph degree Delta_c (8 if cells are joined through faces, 80 if through corners) and Lemma COUNT:

  sum over connected X containing a cell of e^(kappa abs(X)) P(B_X) <= 1/8   if   1536 e^kappa w <= 1/(8 + e Delta_c),

w = exp(-(3/2) beta (1 - delta_0)) (Theorem T) or eps_E^(3/8) (Theorem E). Numbers: log(1536 (8 + 8 e)) = 10.730, log(1536 (8 + 80 e)) = 12.755. So, for face-joined cells, the energy form needs (3/2) beta (1 - delta_0) >= 10.73 + kappa: delta_0 = 1/10 holds only for beta >= 7.95; the corner-joined form fails on all of [2, 8] for every delta_0. The entropy form gives delta_0 = 9 x 10^-8 (beta = 2) to 2 x 10^-8 (beta = 8) for face-joined cells with power 1/2.

So in the coarse form the proved bounds pay the fine bad set with a moderate delta_0 only at the top of the window. This is the factor 1536 and not a defect of the sheet bounds.

### 6.2 What the frustrated plaquettes do to rung S2 (ARGUED; one size from memory)

1. Thin closed sheets are not the problem. A coclosed Gamma has the full weight exp(-2 beta (1 - delta) abs(Gamma)) (Theorem T), and the smallest one has 6 plaquettes (the coboundary of one link).
2. The loss of Theorem T sits only at monopole hypercubes. For SU(2) the Bianchi identity makes a 3-cube with an odd number of faces near -1 costly in the other faces, but Theorem T does not use this. A bound that does would restore the full power for all Gamma. The open statement is (MONO-F): flippability of the one remaining class.
3. At beta near 2 a fine bad set with delta_0 of order one cannot be dilute at the scale of an L_c = 4 cell. Size: at beta = 2 the mean plaquette is about 1/2 (standard numerical value, from memory, not verified here). In the one-plaquette approximation the density of c(U_p) is proportional to sqrt(1 - c^2) e^(b c) with b between 2 and 2.5, which gives P(c <= -1/2) of 2 to 3 percent, so 30 to 40 bad plaquettes per cell at delta_0 = 1/2. In the same approximation P(c <= -1 + delta) is about 0.05 delta^(3/2), so P < 1/1536 needs delta below about 0.05, and the coarse activity form with its count 1/(8 + 8 e) needs delta below about 0.006. This is GUESSED from an approximation; the rigorous lower bound on file (Remark LOW of row 1794) is far too small to prove it. If it is right, then at the bottom of the window the repair 7.3 (4) of row 1783 cannot use a threshold delta_0 above about 10^-2 (order of magnitude) in coarse clusters, whatever is proved about sheets. Then the regular class must itself hold plaquettes with c between -1 + 10^-2 and 0, and every second well with its frustrated plaquette in that range lies in the regular class. This is why the persistence radius (section 8) decides the fate of the repair.
4. A probability bound under the integrated law is the size that an activity must have. It is not the sup-norm bound of (6.4) (same caveat as row 1794, 6.1).

## 7. Twins and the 5D reading

**Proposition U1 (the U(1) twin is stronger). PROVED.** Compact U(1), weight exp(sum_p b_p cos theta_p) on any finite cell complex of plaquettes (a box with free boundary links, or a torus), real couplings b_p. Then abs(Z(b)) <= Z(abs(b)). So every set pi of plaquettes is flippable, and for every set Gamma: P(cos theta_p <= -1 + delta for all p in Gamma) <= exp(-2 beta (1 - delta) abs(Gamma)), full power, no monopole term.
Proof. exp(b cos theta) = sum over integers n of I_n(b) e^(i n theta), absolutely convergent, with I_n(-b) = (-1)^n I_n(b) and I_n(b) > 0 for b > 0. Integrating the links, Z(b) = sum over integer plaquette fields n with zero oriented sum at every link of prod_p I_(n_p)(b_p). Each term changes at most its sign when b_p -> abs(b_p). QED
For SU(2) the same expansion has the factors a_j(-b) = (-1)^(2j) a_j(b) with a_j > 0, but the link integrals are contractions of intertwiners (6j-type symbols) and their sign is not known to be positive. Call the statement "Z(beta^pi) <= Z(beta) for every pi, SU(2)" (POS-A). It is OPEN; it would give the full power for every Gamma. (MONO-F) is its smallest open case.

| Claim | U(1) twin (cosine action, flip by pi) | 5D SU(2) |
|---|---|---|
| Lemma COUNT | not about the group | Delta = 28 |
| Lemma CAP, Theorem E | hold verbatim with D = e^x/I_0, cap = theta/pi (order delta^(1/2)); at delta = 10^-4 eps_E is 0.03 to 0.06 on [2, 8], so PE-E needs a smaller delta_0 | hold with D(6 beta), power 2n/5 |
| Lemma RP-L, CBG | hold verbatim (unit complex numbers in place of quaternions; the kernel is positive definite by the same line) | hold in every dimension |
| Lemma FLIP, Theorem T | hold verbatim; superseded by Proposition U1 (no exception class) | Facts P1, P2 hold; the analogue of Lemma FLIP for the 5-cube (80 plaquettes, 40 boundary 3-cubes) was not worked out. Proved in 5D: the one-orientation bound and Hoelder, power n/10 (TW3 (c)); and for sets perpendicular to one direction the 4D theorem on board B_sigma is expected but not checked |
| PE-T, PE-E, SHEET | hold (PE-T with full power: beta (1 - delta_0) >= 2.07 + kappa/2) | not evaluated |

Reading (PROVED by the table). Nothing in this row reads the group or the dimension in the sense of the crux card. The centre flip is in U(1). The one place where the groups differ goes the wrong way: U(1) has the full Peierls power for every set, SU(2) is proved only up to the monopole term. These are support lemmas for the large-field step of rung S2. They are not candidates for the estimate Lambda of the card.

Status at 2026-11-29T03:52Z (date -u): sections 3 to 7 written. Next: section 8, the persistence radius of CHIMNEY-WELL.

