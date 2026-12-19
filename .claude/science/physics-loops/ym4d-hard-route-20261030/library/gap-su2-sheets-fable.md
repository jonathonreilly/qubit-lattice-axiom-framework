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

Count (PROVED in section 3): with a bound P(Gamma bad) <= w^n for sets of n plaquettes, the target sum is at most 1/19 < 1/8 as soon as e^kappa w <= y_20 = 19^19/20^20 = 1/53.0. In logarithms: -log w >= 3.9703 + kappa.

Kill test 1 (the "no bound" side of the brief is false). PROVED in section 4 (Theorem E). The event {Gamma bad} has small Haar entropy: given all other links, one link puts its plaquette into the cap c <= -1 + delta with probability at most eps_E = e^(beta delta) D(4 beta) cap(delta), and half of the plaquettes of any Gamma can be given private links. So P(Gamma bad) <= eps_E^(n/2), for every beta, every exterior and every volume, and eps_E -> 0 as delta -> 0. So at every beta an activity bound of the target form holds for delta_0 small enough. No beta in [2, 8] kills the target. What a proof must deliver is the size of delta_0.

Kill test 2 (energy alone cannot pay a moderate delta_0 at beta = 2, even with the full power). PROVED as arithmetic. The best energy weight per plaquette is exp(-2 beta (1 - delta)). At beta = 2 the condition 4 (1 - delta) >= 3.9703 + kappa holds only for delta + kappa/4 <= 0.0074. So near beta = 2 a bound of the target form with a moderate delta_0 needs entropy as well as energy, or a cluster count below the tree count.

Kill test 3 (where the power n/6 comes from, and what can replace it). The twist is exact on coboundaries: P(dk bad) <= exp(-2 beta (1 - delta) abs(dk)), full power (TW1). The loss in TW3 (c) comes from mixing orientations by Hoelder. For U(1) there is no loss at all: every sign pattern lowers the partition function (Proposition U1 in section 7, by Fourier positivity). For SU(2) Fourier positivity is a question about spin-foam amplitudes. But the chessboard estimate on boards whose tiles hold several orientations gives the same conclusion on even tori (Theorem POS, section 5.3). Section 5 uses the board of closed unit hypercubes (all six orientations in one tile), the boards of closed unit 3-cubes in the slices x_sigma = const, and the board of row 1734.

Method chosen: three theorems and their union.
- Theorem E (entropy; finite energy only; every exterior; power n/2). Gives delta_0 of order 10^-4 on all of [2, 8].
- Theorem T (energy; twist plus chessboard estimates; even torus; the full power exp(-2 beta (1 - delta) n) for every Gamma). Gives delta_0 = 1/200 on all of [2, 8] and delta_0 = 1/10 for beta from 2.27 to 8.
- Theorem TE (energy times entropy; section 5.6): the product of the two weights. Gives delta_0 = 1/20 on all of [2, 8].
- (History of this line, kept for the record: it was first written with the power n/3, then 3n/4 with a monopole term. Both came from an incomplete list of flippable patterns. Theorem POS of section 5.3 has the complete statement. A finite exact enumeration, section 5.5, cross-checks it.)

Status at 2026-11-29T03:49Z (date -u): sections 0 to 2 written. Sections 3 to 5 below hold the proofs.

## 3. Lemma COUNT (connected sets). PROVED

**Lemma COUNT.** Let G be a graph in which every vertex has at most Delta >= 2 neighbours, v a vertex, and y_Delta = (Delta - 1)^(Delta - 1)/Delta^Delta. For 0 <= y <= y_Delta:

  sum over finite connected vertex sets S that contain v of y^abs(S) <= 1/(Delta - 1).

Also: the number of such sets with n elements is at most (e Delta)^(n-1) (not used below).

Proof. Number the neighbours of each vertex from 1 to at most Delta. For a connected set S with v in S run breadth-first search inside S from v, taking neighbours in the fixed order. This gives a spanning tree of S, rooted at v, in which the children of each vertex carry different labels in {1, ..., Delta}. The labelled tree is a finite subtree of the infinite rooted Delta-ary tree that contains its root, and it determines S. Let S_N(y) be the sum of y^(size) over such subtrees with at most N vertices. A subtree is its root together with, in each of the Delta child slots, nothing or a subtree with fewer vertices. So S_N(y) <= y (1 + S_(N-1)(y))^Delta, and S_0 = 0. Put A = 1/(Delta - 1). Then y_Delta (1 + A)^Delta = ((Delta - 1)^(Delta - 1)/Delta^Delta) (Delta/(Delta - 1))^Delta = A. By induction S_N(y) <= A for all N when y <= y_Delta. Let N grow. For the count: the number of subtrees with n vertices is (1/n) binom(Delta n, n - 1) by Lagrange inversion of A = x (1 + A)^Delta, and this is at most Delta^(n-1) n^(n-1)/n! <= (e Delta)^(n-1) for n >= 3, with a_1 = 1 and a_2 = Delta. QED

Use. Plaquette graph of Z^d or of the torus (side at least 3): vertices are plaquettes, edges join plaquettes with a common link. Delta = 4 (2(d - 1) - 1): 20 in d = 4, 28 in d = 5. y_20 = 19^19/20^20, and 1/54 < y_20 < 1/53 (exact rational check, consts3.py); -log y_20 = 3.97030. If P(Gamma bad) <= w^abs(Gamma) for every Gamma, then for every plaquette p

  sum over connected Gamma containing p of e^(kappa abs(Gamma)) P(Gamma bad) <= 1/19 < 1/8   whenever   e^kappa w <= y_20.   (3.1)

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

## 5. Theorems POS and T: every sign pattern lowers Z; the energy bound on the torus with the full power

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

### 5.3 Theorem POS: every sign pattern lowers the partition function. PROVED given Lemma CBG

**Theorem POS.** Torus (Z/L)^4, L even, L >= 4, SU(2) Wilson, every beta > 0. For every set pi of plaquettes:

  Z(beta^pi) <= Z(beta),   that is   E exp( -2 beta sum over p in pi of c(U_p) ) <= 1.

Equality holds when pi is a coboundary (TW1).

Proof. Step 1 (one orientation; this is TW3 (b) of row 1794). For a set S of mu nu-plaquettes, E prod_(p in S) exp(-2 beta c(U_p)) <= 1. Board M_(mu nu): f_t = exp(-2 beta c) for the cells of S and 1 for the others; Lemma CBG bounds the mean by a product of powers of E exp(-2 beta sum over all mu nu-plaquettes of c), which is 1 because the set of all mu nu-plaquettes is the coboundary of the staggered link set of row 1734, 3.4 (iv).
Step 2 (patterns of a 3-cube that do not depend on x_sigma). Fix sigma. Let C be the unit 3-cube in the three other directions and A a set of faces of C. pi_3(A) is the set of all plaquettes (x; mu nu) of the torus, at every x_sigma, such that the face mu nu of C at a_rho is in A and x_rho = a_rho modulo 2. Put R(A) = E exp(-2 beta sum over pi_3(A) of c). Claim: R(A) <= 1 for every A. If abs(A) is even, A is the coboundary in C of a set k of edges (Fact P3). By Fact P2 in the three directions of the slice, pi_3(A) is in each slice the coboundary of the same link set Lam_3(k). This link set has no sigma-links, and a plaquette mu sigma contains its two mu-links at two neighbouring slices, both in the set or both not. So pi_3(A) is a coboundary on the torus and R(A) = 1. If abs(A) is odd, take a face q of C. A Delta {q} is even, so pi_3(A) = pi_3({q}) Delta (a coboundary on the torus), and the flip of that link set gives R(A) = R({q}). pi_3({q}) is a set of one orientation, so R({q}) <= 1 by Step 1.
Step 3 (board B_sigma). Let F_0 be any set of plaquettes of Q that are perpendicular to sigma, and A_s its part in the boundary 3-cube (sigma, s), s = 0, 1, read as a set of faces of C. Then pi(F_0) is flippable. Proof. Every plaquette of pi(F_0) is perpendicular to sigma and lies in two cells of board B_sigma. The cell C_t in the slice x_sigma = t_sigma, with t_sigma = s modulo 2, contains exactly the plaquettes g_t q, q in A_s (Fact P1 in the three directions of the slice). So exp(-2 beta sum over pi(F_0) of c) = prod_t theta_t f_(s(t)) with f_s = exp(-beta sum_(q in A_s) c(U_q)) in A(C_0). By Lemma CBG the mean is at most the product over t of (E prod over all cells t' of theta_t' f_(s(t)))^(1/N) = R(A_0)^(1/2) R(A_1)^(1/2) <= 1 by Step 2.
Step 4 (every pattern of the hypercube). Let T be any set of plaquettes of Q and sigma any direction. The plaquettes of T that contain sigma are e x [0, 1] for e in a set E of edges of the 3-cube (sigma, 0). Put k = E. Then d_Q k consists of these plaquettes and of plaquettes in (sigma, 0). So F_0 = T Delta d_Q k has no plaquette that contains sigma. By (5.1) and Step 3, Z(beta^(pi(T))) = Z(beta^(pi(F_0))) <= Z(beta).
Step 5 (every pi; board H). Put T_t = g_t^-1 (pi cap Q_t) and f_t = exp(-(beta/2) sum_(q in T_t) c(U_q)). Every plaquette lies in 4 closed unit hypercubes, so prod_t theta_t f_t = exp(-2 beta sum over pi of c). By Lemma CBG and Fact P1, E prod_t theta_t f_t <= prod_t (E exp(-2 beta sum over pi(T_t) of c))^(1/N) <= 1 by Step 4. QED

Remarks.
1. What the proof uses of the group: a central element -1 with c(-U) = -c(U), Haar measure, and the two reflection positivity lemmas. It holds verbatim for U(1) with the cosine action (flip by pi), for which Proposition U1 of section 7 is a second, independent proof on every finite complex.
2. Credit and prior statements. Reflection positivity of lattice gauge measures: Osterwalder and Seiler (1978). Chessboard estimates: Froehlich, Israel, Lieb and Simon (1978). Neither paper was opened for this row. Reflection positivity inequalities for centre twists on finite periodic lattices are in the literature: Tomboulis and Yaffe (DOI 10.1007/BF01206134) and Kanazawa (arXiv:0808.3442) relate a Wilson loop to the ratio of twisted and untwisted partition functions (as recorded in library/prior/gap-lit-commutator.md; I did not open the papers). I do not know a reference for the statement for every pattern, with Z_2 monopoles on the boundary of the sheet; it may well exist. Repo search (grep of FINISH.md and library/open-core.md, run at 04:18Z, date -u): "flippable" and "Z(beta^" have no hit; "sign pattern", "every sign", "negative couplings" hit rows 1190, 1198, 1085, 1358, 1361, 1556, on other objects; "vortex free energy" and "Tomboulis" hit literature rows (661, 662, 781, 792, 797, 811, 928, 995, 1567 and others), which record the twist inequalities above and not Theorem POS. The nearest proved statement on file is Lemma KER of row 1358 (the mean of exp(-2 sum over the packets around one coarse link) is exactly 1), an exact twist.
3. Dimension. In dimension d the same five steps run as an induction on the number of directions on which the pattern depends: Step 4 removes one direction (it uses no cohomology), Step 3 turns it into a link direction, and the induction ends at Step 1. I wrote this out for d = 4 only. For d = 5 it is ARGUED.
4. Not shown: the same inequality for a box with free or frozen boundary. Reflection positivity needs the torus. (For frozen exteriors it is false in general: row 1734, A2.)

### 5.4 Theorem T. PROVED given Lemma CBG

**Theorem T.** Torus (Z/L)^4, L even, L >= 4, every beta > 0, every delta in (0, 1], every set Gamma of plaquettes (connected or not):

  P( Gamma bad ) <= exp( -2 beta (1 - delta) abs(Gamma) ).

Also E exp( -tau sum over p in Gamma of c(U_p) ) <= 1 for every 0 <= tau <= 2 beta.

Proof. On {Gamma bad} each factor exp(-2 beta (c(U_p) + 1 - delta)), p in Gamma, is at least 1. So P(Gamma bad) <= exp(-2 beta (1 - delta) abs(Gamma)) E exp(-2 beta sum over Gamma of c) <= exp(-2 beta (1 - delta) abs(Gamma)) by Theorem POS. For the second statement put X = exp(-2 beta sum over Gamma of c); then E X^(tau/(2 beta)) <= (E X)^(tau/(2 beta)) <= 1 (Jensen). QED

Remarks.
1. This is the n-th power of the one-plaquette bound of row 1734 for every set of n plaquettes. It replaces the power n/6 of TW3 (c).
2. Theorem T bounds the event for a fixed Gamma. It uses no entropy: it is the same for delta -> 0.
3. It is a Peierls bound for thin sheets with or without boundary. A sheet with boundary carries Z_2 monopoles (3-cubes with an odd number of bad faces). For SU(2) the Bianchi identity makes such 3-cubes costly in their other faces. Theorem T does not use this, so for open sheets it is not sharp.
4. Not proved: a version with different weights tau_p in [0, 2 beta] on different plaquettes.

### 5.5 Exact enumeration (a cross-check of 5.2 and 5.3; not a proof step) and a correction

Scripts in /tmp/row1801-sheets, python3 -I, integers only: thetaq.py and thetaq2.py (numpy bit tables over the 2^24 subsets of the 24 plaquettes of Q; numeric lock held; peak memory 220 MB; memory_pressure 62 and 67 percent free before the runs), check_facts.py (Facts P1 and P2 on the tori with L = 4 and L = 6, by direct enumeration of the classes and of the lifted link sets).
- The coboundaries d_Q k form a space of dimension 17 (131,072 sets); each meets every boundary 3-cube evenly.
- First run (thetaq.py), with a family that was too small: in Step 3 I had allowed only parts A_s of even size or single plaquettes (5,683 sets F_0). Their translates by coboundaries cover 127 of the 128 classes of dl. The class that was left is dl(T) = all eight boundary 3-cubes, with a loss of one plaquette per such hypercube. A first version of this section stated Theorem T with that loss (power at least 3n/4).
- Correction. Step 2 holds for every A: an odd set of faces of a 3-cube differs from a single face by a coboundary. With all sets F_0 perpendicular to one direction (16,291 sets) the translates cover all 2^24 subsets (thetaq2.py). This agrees with Step 4, which needs no enumeration.
- check_facts.py also confirms that the pattern of the former exception class (two opposite 12-plaquettes and two opposite 34-plaquettes of Q) puts an odd number of pattern plaquettes on every 3-cube of the torus. By Theorem POS this dense monopole pattern is flippable too.

### 5.6 Theorem TE: energy times entropy. PROVED given Theorem POS

For a set Gamma let P^Gamma be the Gibbs law with coupling -beta on the plaquettes of Gamma and beta on the others (density exp(sum_p b_p c(U_p))/Z(beta^Gamma) against Haar).

**Lemma SWAP. PROVED given Theorem POS.** Even torus, L >= 4. For every Gamma and delta in (0, 1]: P(Gamma bad) <= exp(-2 beta (1 - delta) abs(Gamma)) P^Gamma(Gamma bad).
Proof. exp(beta sum_p c) = exp(sum_p b_p c) exp(2 beta sum over Gamma of c). So P(A) = (Z(beta^Gamma)/Z(beta)) E^Gamma[exp(2 beta sum over Gamma of c); A] for every event A. On A = {Gamma bad} the exponential is at most exp(-2 beta (1 - delta) abs(Gamma)), and Z(beta^Gamma)/Z(beta) <= 1 by Theorem POS. QED

**Lemma CAP' (one link, mixed signs). PROVED.** Let the couplings of the plaquettes at a link l be +beta or -beta, in any pattern. For a plaquette p at l: P(c(U_p) <= -1 + delta | all links except l) <= eps_S := D(6 beta) cap(delta) (in dimension d: D(2(d - 1) beta)).
Proof. The conditional density of U_l against Haar is exp(beta <f', U>)/z(beta abs(f')), f' the signed sum of the staples, abs(f') <= 6. It is at most e^(beta abs(f'))/z(beta abs(f')) = D(beta abs(f')) <= D(6 beta) (Lemma D-MON). The event is a cap of Haar measure cap(delta). QED

**Theorem TE.** Torus (Z/L)^4, L even, L >= 4, every beta > 0, delta in (0, 1], every set Gamma of n plaquettes:

  P( Gamma bad ) <= exp( -2 beta (1 - delta) n ) min(1, eps_S)^(m),   eps_S = D(6 beta) cap(delta),   m >= (n/2)(1 - 1/L) >= 3n/8.

Proof. Lemma SWAP, then the proof of Theorem E (ii) for the law P^Gamma: that proof uses the law only through the one-link bound, which is Lemma CAP' here. QED

Sizes: D(12) = 53.83, D(48) = 420.1. The entropy factor helps only where D(6 beta) cap(delta) < 1: for delta below about 0.1 at beta = 2 and below about 0.025 at beta = 8. At beta = 2, delta = 1/20: e^(-3.8) (53.83 x 0.00668)^(3/8) = 0.01523 < y_20 = 0.01887.

Twins. U(1): Lemma SWAP, Lemma CAP' and Theorem TE hold verbatim with D = e^x/I_0 and cap = theta/pi. 5D SU(2): Lemma CAP' with D(8 beta) and m >= (2n/5)(1 - 1/L), given the 5D form of Theorem POS (ARGUED). Nothing reads the group or the dimension.

## 6. The cluster bounds (the target of the row)

y_20 = 19^19/20^20 = 1/53.0, -log y_20 = 3.9703 (Lemma COUNT). Floats of closed forms: consts.py to consts5.py in /tmp/row1801-sheets, python3 -I. All sums are over connected sets Gamma of fine plaquettes that contain a fixed plaquette p; bad means c(U_q) <= -1 + delta_0.

**Corollary PE (fine cluster sum). PROVED given Theorems T, TE and Lemma COUNT.** Even torus, L >= 4, any volume. Put w = exp(-2 beta (1 - delta_0)) min(1, D(6 beta) cap(delta_0))^(3/8). If e^(kappa_bad) w <= y_20, then

  sum over Gamma of e^(kappa_bad abs(Gamma)) P(Gamma bad) <= 1/19 < 1/8.

In particular this holds when 2 beta (1 - delta_0) >= 3.9704 + kappa_bad (energy alone, Theorem T). Proof: (3.1). QED

Largest delta_0 with kappa_bad = 1/10 (floats; w increases in delta_0):

| beta | 2 | 2.1 | 2.2 | 2.27 | 2.5 | 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|---|---|---|---|
| delta_0 | 0.058 | 0.070 | 0.084 | 0.100 | 0.186 | 0.322 | 0.491 | 0.593 | 0.661 | 0.746 |

From beta = 2.27 on the entry is the energy value 1 - (3.9704 + kappa_bad)/(2 beta); below, the entropy factor carries it.

**Corollary PE-E (entropy alone, every exterior). PROVED given Theorem E and Lemma COUNT.**
(a) Every torus with L >= 4 (even or odd), every beta in [2, 8]: delta_0 = 2 x 10^-5, kappa_bad = 1/4: P(Gamma bad) <= eps_E^(3 abs(Gamma)/8), eps_E <= 1.233 x 10^-5, e^(1/4) eps_E^(3/8) <= 0.01852 < y_20.
(b) Gibbs laws of Theorem E (i) (no wrapping; every frozen exterior), every beta in [2, 8]: delta_0 = 10^-4, kappa_bad = 2/5: P(Gamma bad | exterior) <= eps_E^(abs(Gamma)/2), eps_E <= 1.380 x 10^-4, e^(2/5) eps_E^(1/2) <= 0.01752 < y_20.
In both cases the sum is at most 1/19. Proof. (3.1) with w = eps_E^(3/8), respectively eps_E^(1/2); eps_E increases in beta. QED

**Theorem SHEET (the answer to the target). PROVED given Lemma CBG.** For 4D SU(2) Wilson on every even torus with L >= 4:

  sup over p of sum over connected Gamma containing p of e^(kappa_bad abs(Gamma)) P(Gamma lies in bad_(delta_0)) <= 1/19 < 1/8

holds, with all constants independent of the volume, for
- every beta in [2, 8] with delta_0 = 1/20, kappa_bad = 1/10 (Theorem TE; the worst case is beta = 2, where e^(1/10) w = 0.01683);
- every beta in [2.27, 8] with delta_0 = 1/10, kappa_bad = 1/10 (Theorem T alone);
- every beta in [2.72, 8] with delta_0 = 1/4, kappa_bad = 1/10;
- every beta in [4.08, 8] with delta_0 = 1/2, kappa_bad = 1/10;
- every beta in [3.32, 8] with delta_0 = 1/4, kappa_bad = 1;
- in general whenever 2 beta (1 - delta_0) >= 3.9704 + kappa_bad.
For every frozen exterior (no torus, no reflection positivity) the bound holds on all of [2, 8] with delta_0 = 10^-4, kappa_bad = 2/5 (PE-E (b)).

So the second alternative of the brief (no bound at some beta) is false, and the first holds with explicit constants on the whole window.

**What stays open in the target.** (i) At beta = 2 the proved delta_0 stops at 0.058 (kappa_bad = 1/10). A larger delta_0 there needs a count below the tree count y_20, or the Bianchi cost of open sheets. An order-one delta_0 at beta = 2 is not to be expected in the coarse form: see 6.2. (ii) The energy lines are torus statements. For a frozen exterior only the entropy line is proved, and Theorem POS is false for general exteriors. (iii) These are probabilities under the bare Wilson law. The class of rung S2 also needs them for the blocked actions of the later steps, which are not Wilson actions.

### 6.1 The coarse form of class B. PROVED as arithmetic on Theorems TE and E

The class of row 1781, (6.4), sums over connected clusters of coarse blocks. A coarse cell of side L_c = 4 holds 6 x 4^4 = 1536 fine plaquettes (count each plaquette in the cell of its base point). Let X be a set of m cells and B_X the event that each cell of X holds a bad fine plaquette. Choosing one bad plaquette per cell: P(B_X) <= 1536^m max over the choices of P(the m chosen plaquettes are bad). Theorems T, TE and E hold for sets that are not connected. With cell graph degree Delta_c (8 if cells are joined through faces, 80 if through corners) and Lemma COUNT:

  sum over connected X containing a cell of e^(kappa abs(X)) P(B_X) <= 1/(Delta_c - 1)   if   1536 e^kappa w <= y_(Delta_c),   y_8 = 7^7/8^8 = 1/20.4,  y_80 = 1/216,

with w as in Corollary PE. Numbers: log(1536/y_8) = 10.351, log(1536/y_80) = 12.713. Largest delta_0 with kappa = 1/10 (floats):

| beta | 2 | 3 | 4 | 5 | 5.5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| face-joined | 1.0 x 10^-6 | 2.4 x 10^-5 | 6.3 x 10^-4 | 0.014 | 0.050 | 0.129 | 0.254 | 0.347 |
| corner-joined | 1.5 x 10^-8 | 3.6 x 10^-7 | 9.6 x 10^-6 | 2.7 x 10^-4 | 1.4 x 10^-3 | 6.8 x 10^-3 | 0.085 | 0.199 |

So in the coarse form the proved bounds pay the fine bad set with a moderate delta_0 only in the upper part of the window, beta above about 5.5 (face-joined) or 7 (corner-joined). This is the factor 1536 per cell and not a defect of the sheet bounds: Theorem T has the full power.

### 6.2 What the frustrated plaquettes do to rung S2 (ARGUED; one size from memory)

1. Thin sheets are not the problem, closed or open. Every Gamma has the full weight exp(-2 beta (1 - delta) abs(Gamma)) (Theorem T). The fine cluster sum converges on all of [2, 8].
2. For SU(2) the Bianchi identity makes a 3-cube with an odd number of faces near -1 costly in its other faces. Theorem T does not use this. A bound that does would be stronger for open sheets, and single bad plaquettes are open sheets. It is not needed for the fine cluster sum.
3. At beta near 2 a fine bad set with delta_0 of order one cannot be dilute at the scale of an L_c = 4 cell. Size: at beta = 2 the mean plaquette is about 1/2 (standard numerical value, from memory, not verified here). In the one-plaquette approximation the density of c(U_p) is proportional to sqrt(1 - c^2) e^(b c) with b between 2 and 2.5, which gives P(c <= -1/2) of 2 to 3 percent, so 30 to 40 bad plaquettes per cell at delta_0 = 1/2. In the same approximation P(c <= -1 + delta) is about 0.05 delta^(3/2), so P < 1/1536 needs delta below about 0.05, and the coarse activity form with its count y_8 = 1/20.4 needs delta below about 0.007. This is GUESSED from an approximation; the rigorous lower bound on file (Remark LOW of row 1794) is far too small to prove it. If it is right, then at the bottom of the window the repair 7.3 (4) of row 1783 cannot use a threshold delta_0 above about 10^-2 (order of magnitude) in coarse clusters, whatever is proved about sheets. Then the regular class must itself hold plaquettes with c between -1 + 10^-2 and 0, and every second well with its frustrated plaquette in that range lies in the regular class. This is why the persistence radius (section 8) decides the fate of the repair. Section 8 finds delta_out between 0.006 and 0.012 for the certified family, the same order as this ceiling. So at beta = 2 the coarse form is decided by constants, not by an order of magnitude.
4. A probability bound under the integrated law is the size that an activity must have. It is not the sup-norm bound of (6.4) (same caveat as row 1794, 6.1).

## 7. Twins and the 5D reading

**Proposition U1 (the U(1) form of Theorem POS, on every finite complex). PROVED.** Compact U(1), weight exp(sum_p b_p cos theta_p) on any finite cell complex of plaquettes (a box with free boundary links, or a torus), real couplings b_p. Then abs(Z(b)) <= Z(abs(b)). So every set pi of plaquettes is flippable, and for every set Gamma: P(cos theta_p <= -1 + delta for all p in Gamma) <= exp(-2 beta (1 - delta) abs(Gamma)), the full power, with free boundary or on a torus.
Proof. exp(b cos theta) = sum over integers n of I_n(b) e^(i n theta), absolutely convergent, with I_n(-b) = (-1)^n I_n(b) and I_n(b) > 0 for b > 0. Integrating the links, Z(b) = sum over integer plaquette fields n with zero oriented sum at every link of prod_p I_(n_p)(b_p). Each term changes at most its sign when b_p -> abs(b_p). QED
For SU(2) the same expansion has the factors a_j(-b) = (-1)^(2j) a_j(b) with a_j > 0, but the link integrals are contractions of intertwiners (6j-type symbols) and their sign is not known to be positive. So for SU(2) the statement "Z(beta^pi) <= Z(beta) for every pi" is proved here only on even tori, by reflection positivity (Theorem POS). On a box with free boundary links it is OPEN for SU(2) (call it (POS-F)); for U(1) it holds there by this proposition.

| Claim | U(1) twin (cosine action, flip by pi) | 5D SU(2) |
|---|---|---|
| Lemma COUNT | not about the group | Delta = 28, y_28 = 1/74.8 |
| Lemma CAP, Theorem E | hold verbatim with D = e^x/I_0, cap = theta/pi (order delta^(1/2)); at delta = 10^-4 eps_E is 0.03 to 0.06 on [2, 8], so PE-E needs a smaller delta_0 | hold with D(6 beta), power 2n/5 |
| Lemma RP-L, CBG | hold verbatim (unit complex numbers in place of quaternions; the kernel is positive definite by the same line) | hold in every dimension |
| Theorem POS, Theorem T | hold verbatim (same proof); Proposition U1 is an independent second proof of both, valid on every finite complex | ARGUED: the five steps run as an induction on the dimension (Remark 3 of 5.3); written out for d = 4 only. PROVED in 5D without it: the power n/10 (TW3 (c)) |
| Lemma SWAP, CAP', Theorem TE | hold verbatim with D = e^x/I_0, cap = theta/pi | hold given the 5D form of Theorem POS, with D(8 beta) and power 2n/5 |
| PE, PE-E, SHEET | the energy lines hold with the same constants; the lines that use entropy need a smaller delta_0 (cap of order delta^(1/2)) | given the 5D form of Theorem T: 2 beta (1 - delta_0) >= 4.3141 + kappa (y_28), so delta_0 = 1/10 for beta >= 2.46 |

Reading (PROVED by the table). Nothing in this row reads the group or the dimension in the sense of the crux card. The centre flip is in U(1), and every proved line holds for the U(1) twin verbatim. These are support lemmas for the large-field step of rung S2. They are not candidates for the estimate Lambda of the card.

Status at 2026-11-29T03:52Z (date -u): sections 3 to 7 written. Next: section 8, the persistence radius of CHIMNEY-WELL.

## 8. Persistence radius of the certified CHIMNEY-WELL (float guide; nothing in this section is a proof)

What the Lean file certifies (lean/well/ChimneyCert.lean, row 1789; read: the declaration list and header): unit points, gradient_zero, a positive definite negative Hessian in the chart, staple_cap, bottom_holonomy, height_margin 218/10000 < F(U**) - F(U*), well_of_chart. So: U* is a strict local maximum and not global, at the exterior H^bot = (1, 1, 1, -1), H^top = (1, 1, 1, 1), staples f of row 1783, 3.3. It certifies no radius.

Two radii must be kept apart.
- Inner radius r_in: every exterior within r_in of the certified one has two wells.
- Frustration radius delta_out: the largest delta = 1 + c(U_(p_0)) of the frozen bottom plaquette p_0 at which the two wells of this family still exist. This is the number that the threshold delta_0 of a fine bad set must exceed (row 1794, 5.2: "for which delta the open set of well exteriors lies inside N_delta").

Method (script /tmp/row1801-sheets/chim3.py, python3 -I, numpy floats, one process, 101 s, 53 MB; numeric lock held; memory_pressure 64 percent free). The action (3.1) of row 1783 with the printed data. Reproduced: F(U*) = 12.44983, F(U**) = 12.47170, max abs(f_A), abs(f_B) = 1.8008, max abs(f_M) = 0.0261, gradient at U* 3 x 10^-16, Hessian at U* negative definite with largest eigenvalue -0.00997 (the five softest: -0.065, -0.050, -0.036, -0.014, -0.010). The upper well (ascent from U**, then Newton) has F = 12.47681 and softest mode -0.0164. Both wells are followed by Newton continuation while the exterior moves; the two-well structure ends at the first fold (a Hessian eigenvalue reaches zero) of either well.

Results.

| Experiment | Exterior change | First fold |
|---|---|---|
| E1 | H^bot_3 = -1 replaced by exp((pi - theta) m), staples fixed; 40 axes m | theta_c from 0.011 to 0.109, median 0.033. In delta = 1 - cos theta: 6 x 10^-5 to 5.9 x 10^-3, median 5.5 x 10^-4. The lower well folds on 29 axes, the upper on 11 |
| E2 | all 8 ring links rotated by angle t and all 12 staples moved by t, random directions, 40 samples | t_c from 0.0024 to 0.093, median 0.0125 |
| E3 | staples only | t_c from 0.0038 to 0.055, median 0.017 |
| E4 | the 8 ring links only | t_c from 0.0037 to 0.085, median 0.018 |
| E5 | staples scaled, f -> lambda f, then E1 on 12 axes | two wells exist for lambda from 0.25 to 2.08 (lost at 2.09; max staple norm 3.6 at lambda = 2). Largest theta_c: 0.021, 0.043, 0.065, 0.109, 0.111, 0.120, 0.138, 0.157 at lambda = 0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2. Largest delta: 2.3 x 10^-4, 9.2 x 10^-4, 2.1 x 10^-3, 5.9 x 10^-3, 6.1 x 10^-3, 7.1 x 10^-3, 9.6 x 10^-3, 1.2 x 10^-2 |

Reading (GUESSED from floats).
- r_in is about 2 x 10^-3 in the joint metric of E2 (a sample minimum; the true infimum is not larger).
- delta_out of the certified well is about 6 x 10^-3 (sample maximum over 40 axes). Along the scaled family it stays below about 1.2 x 10^-2. For small staples it scales like the square of the staples: delta_out is about 3.7 x 10^-3 lambda^2 for lambda <= 0.75.
- So the certified well is a property of exteriors whose frozen plaquette is within about 0.11 radian of -1. It is thin in the frustration coordinate.

Mechanism (ARGUED from Lemma CHIM-RED of row 1794 and Step 1 of row 1783, 3.2). At zero staples and bottom holonomy exactly -1 the maximisers form a sphere S^2 of axes n (the direction in which the flux pi is unwound), and the staples select two wells on this sphere. If the bottom holonomy is exp((pi - theta) m), the distance in SU(2) between Q = exp(phi n) and the bottom holonomy is pi - phi - theta (n . m) + O(theta^2). So by Lemma CHIM-RED the zero-staple maximum along the sphere gets the dipole term sin((pi - phi_*)/4) theta (n . m) = 0.61 theta (n . m), with phi_* in (1/2, 13/25). The pole-to-pole tilt is 1.22 theta. A well of the staple potential with depth h_b is removed when the tilt is of the order of h_b: theta_c of order h_b/0.6, delta_out of order 1.4 h_b^2. With staples of size r the depth is of order r, so delta_out is of order r^2. This agrees with E5 (the factor 4 from lambda = 0.25 to 0.5) and with the sizes: the two certified wells differ by 0.027 in height and fold at theta between 0.011 and 0.109.

Consequence for the threshold of the fine bad set (GUESSED sizes, PROVED bounds).
- Fine form, all beta in [2, 8]: Theorem SHEET holds with delta_0 = 1/20, which is 4 times the largest delta_out seen in the scaled family and 8 times that of the certified well. So on the whole window the bad class of the proved fine cluster bound contains the certified chimney wells and their continuation in the frustration coordinate. From beta = 2.27 on, delta_0 = 1/10.
- Coarse form (6.1), face-joined cells: the proved threshold exceeds 0.012 only for beta >= 5 (0.014 at beta = 5). Below that the certified family is not inside the bad class that the proved coarse bound can pay.
- Not explored: wells that are not continuations of the certified one. The growth of delta_out with the staples was followed along one family only, up to lambda = 2.08 (quadratic for lambda <= 0.75, slower above). Whether staples near the caps (4 b and 3 b) with another geometry carry a second well at a frozen plaquette far from -1 is rung SW-e (necessity), still OPEN. A rigorous r_in would need a third-derivative bound for the Taylor remainder at U*; with the softest mode 0.01 it would come out many orders below the float value, and I did not compute it.

Status at 2026-11-29T04:11Z (date -u): sections 0 to 8 written. At 2026-11-29T04:18Z (date -u) sections 3, 5.3 to 5.5, 6 and 7 were rewritten after two improvements found on re-reading: the sharper count of Lemma COUNT and the complete flip statement, Theorem POS. Section 5.6 (Theorem TE) was added and section 6 rewritten again at 04:20Z. The file was proofread once and closed at 2026-11-29T04:22Z (date -u); sections 9, 'Ladder update' and the RESULT line are the verdict.

## 9. What is proved, what was corrected, what is left

Written at 2026-11-29T04:21Z (date -u). Author only. Checked by no other model. No Lean.

Proved in this row:
1. Lemma COUNT (section 3): the sum of y^size over connected sets through a vertex is at most 1/(Delta - 1) for y <= (Delta - 1)^(Delta - 1)/Delta^Delta. No input.
2. Lemma D-MON, Lemma CAP, Theorem E (section 4): entropy bound eps_E^(n/2) for every exterior. No input.
3. Lemma RP-L (link-plane reflection positivity, rebuilt), Lemma CBG (chessboard on mixed boards; its run-length step is the proof of Lemma CB in library/gap-s1-opus.md, read there, not rewritten here), Facts P1 to P3 (section 5.1, 5.2).
4. Theorem POS (section 5.3): on every even torus every sign pattern of the plaquette couplings lowers the SU(2) Wilson partition function. Theorem T (5.4): P(Gamma bad) <= exp(-2 beta (1 - delta) abs(Gamma)) for every set Gamma.
5. Lemma SWAP, Lemma CAP', Theorem TE (5.6): the product of the energy weight and the entropy weight.
6. Corollaries PE and PE-E, Theorem SHEET, the coarse arithmetic (section 6).
7. Proposition U1 (section 7): the U(1) form of Theorem POS on every finite complex, by Fourier positivity.

Cited, not re-proved: TW1 and the staggered coboundary (row 1734, Lemma V1 and 3.4 (iv); check 1742); site-plane reflection positivity (row 1734, 3.4 (i); Lemma RP of library/gap-s1-opus.md); the run-length chessboard proof (Lemma CB there); the chimney data and certificate (rows 1783, 1786, 1789); Lemma CHIM-RED (row 1794, unchecked). Credit: Osterwalder and Seiler (reflection positivity), Froehlich, Israel, Lieb and Simon (chessboard estimates), Tomboulis and Yaffe, Kanazawa (twist inequalities by reflection positivity); Sussman and Alpoge, with Claude and Codex as authors of their text, for the chessboard statement CA-II 8.7 that check 1742 read; Gemini Neon for the chimney construction (row 1783).

Status of the numbers. The theorems are hand arguments. The numerical instances (the tables, delta_0 = 1/20 with kappa_bad = 1/10, the thresholds 2.27, 2.72, 4.08) are float evaluations of closed forms (exponentials, I_1, arccos), with margins of 1 percent or more; only 1/54 < 19^19/20^20 < 1/53 was checked in exact rationals. Under the rule of GOAL.md each instance is a gap of the kind "computation specified, not formally checked": a rational enclosure of D(12), cap(1/20) and e^(-3.8) would close the main line (margin 11 percent: 0.01683 against 0.01887).

Corrected inside the row (kept for the record).
- Theorem T was first written with the power n/3, then with 3n/4 and a monopole term. Both were too weak: I had listed too few flippable patterns. The enumeration of 5.5 showed one class left, and the re-reading of Step 2 removed it.
- The count was first (e Delta)^(n-1) with the threshold 1/(8 + 20 e) = 1/62.4. The generating-function form gives 1/53.0.
- A combined energy and entropy bound was first written as ARGUED through two chessboard steps. Lemma SWAP makes it a two-line proof.

Guide computations (prove nothing): the enumeration over the 2^24 plaquette sets of the hypercube (cross-check of 5.3); check_facts.py (Facts P1, P2 by enumeration at L = 4, 6); the float continuation of the chimney wells (section 8).

Left open.
- (O1) Fine form at beta = 2: delta_0 above 0.058. Needs a cluster count below the tree count, or the Bianchi cost of open sheets.
- (O2) Coarse form for beta below about 5.5: the factor 1536 per L_c = 4 cell. Not a sheet question. Options to test: bound P(a cell holds a bad plaquette) directly and not by a union; smaller cells for the bad set (an L_c = 2 cell holds 96 plaquettes); a threshold delta_0 that depends on beta.
- (O3) Other laws. Theorems POS, T, TE are for the bare Wilson law on an even torus. For frozen exteriors only Theorem E holds. For the blocked actions of later S2 steps nothing is proved: Theorem POS needs a reflection positive law and an action in which the flip of a link set changes the sign of single plaquette terms. Whether a blocked action can be put in this form was not examined.
- (O4) Rung SW-e (necessity) and the wells off the certified branch: section 8 follows one branch only. A rigorous inner radius of the certified well.
- (O5) Theorem POS in dimension 5 written out (the induction of Remark 3), and its Z_N form for N >= 3 (reflections reverse the orientation, so the patterns carry charges +j and -j; not examined).
- (O6) Rational enclosures of the constants; Lean.
- (O7) The step from probabilities to the sup-norm activities of (6.4).

Scripts (scratch folder /tmp/row1801-sheets, may be cleared): thetaq.py, thetaq2.py, check_facts.py (exact integers); consts.py to consts5.py (floats of closed forms); chim2.py, chim3.py (float continuation). All run with python3 -I. The numeric lock (python3 scripts/lab_ops.py numeric-lock) was held for the enumerations and for the continuation runs; memory_pressure showed 62 to 67 percent free before each. One run (chim.py, an unvectorised first version) was stopped after 10 minutes without output and replaced by chim2.py.

## Ladder update

Proposed changes to library/ladders/SU2.md (the lead copies them; this row edits no ladder file).

| Rung | Statement | Status after this row | Label | Next |
|---|---|---|---|---|
| SW-c | Weight of centre-frustrated classes, exterior integrated; thin-sheet cluster sum at beta in [2, 8]; persistence radius | Fine cluster sum DONE, unchecked: Theorem SHEET, sum over connected Gamma through p of e^(kappa_bad abs(Gamma)) P(Gamma bad) <= 1/19 on every even torus, with delta_0 = 1/20, kappa_bad = 1/10 for all beta in [2, 8], and delta_0 = 1/10, 1/4, 1/2 from beta = 2.27, 2.72, 4.08. The power n/6 of row 1794 is replaced by the full power n (Theorem T). Persistence radius: quantified by floats only | PROVED given Lemma CBG (hand proofs; the numerical instances are float evaluations of closed forms) | other-provider check of Lemma RP-L, Lemma CBG, Theorem POS (five steps), Lemma SWAP, Theorem E, Lemma COUNT |
| SW-c1 (new) | Theorem POS: on every even torus, Z with the sign of beta changed on any set of plaquettes is at most Z | DONE, unchecked. Holds verbatim for U(1); dimension 5 ARGUED | PROVED given Lemma CBG | the check above; a literature look for a prior statement (Tomboulis-Yaffe, Kanazawa prove twist inequalities) |
| SW-c2 (new) | Coarse form of the bad-set activity for L_c = 4 cells (1536 fine plaquettes per cell) | PARTIAL: with the proved weights, face-joined cells allow delta_0 = 0.014 at beta = 5, 0.13 at beta = 6, 0.35 at beta = 8, and only 10^-6 at beta = 2. GUESSED: at beta = 2 the true threshold is about 10^-2 | arithmetic PROVED; the size at beta = 2 GUESSED | decide the form of the bad set at the bottom of the window (direct cell bound, smaller cells, beta-dependent delta_0) before any more sheet work |
| SW-c3 (new) | Persistence of the certified CHIMNEY-WELL | Floats: two wells while the frozen plaquette is within 0.011 to 0.109 radian of -1 (delta_out about 6 x 10^-3; at most 1.2 x 10^-2 along the scaled staple family, lost at scale 2.09); inner radius about 2 x 10^-3 in the joint exterior metric; law delta_out of order abs(f)^2 for small staples, with the mechanism (dipole tilt 0.61 theta on the sphere of axes) ARGUED from Lemma CHIM-RED | GUESSED (floats) and ARGUED | an exact rational certificate at one perturbed exterior, if the lead needs the radius as a proof step; else none |
| SW-e | Necessity | unchanged, OPEN. Section 8 follows one branch of wells only | | as before |
| S2 | add: for bare Wilson on even tori the fine bad set of repair 7.3 (4) has a convergent cluster sum, at most 1/19, with delta_0 = 1/20 and kappa_bad = 1/10 on all of y in [1/2, 2]; this threshold is 4 to 8 times the frustration radius of the certified chimney family (floats). The coarse-cell sum of (6.4) is paid with delta_0 >= 0.014 only for beta >= 5. Probabilities under the integrated law, not sup-norm activities; bare Wilson only, not the blocked actions | | PROVED / GUESSED as marked | SW-c2 |
| THM-T VORT (parked ladder) | add: for SU(2) the one-plaquette bound of row 1734 holds as a product over every set of plaquettes (Theorem T of row 1801) | | PROVED given Lemma CBG | none while parked |

RESULT: SW-c fine form closed (author only, unchecked): the first alternative of the brief holds and the second is false. PROVED given the chessboard estimate on mixed boards (Lemma CBG; link-plane reflection positivity rebuilt here, run-length step read from library/gap-s1-opus.md): Theorem POS (on every even torus every sign pattern of plaquette couplings lowers the SU(2) Wilson partition function), Theorem T (P(all plaquettes of Gamma have c <= -1 + delta) <= exp(-2 beta (1 - delta) abs(Gamma)) for every set Gamma, the full power in place of n/6), Theorem TE (the same times (D(6 beta) cap(delta))^(3n/8)), Theorem E (entropy bound eps_E^(n/2) for every frozen exterior), Lemma COUNT (cluster sums at most 1/19 below y_20 = 19^19/20^20), and Theorem SHEET: sum over connected Gamma containing p of e^(kappa_bad abs(Gamma)) P(Gamma frustrated) <= 1/19 < 1/8, uniformly in the volume, with delta_0 = 1/20 and kappa_bad = 1/10 for all beta in [2, 8], delta_0 = 1/10 from beta = 2.27, 1/4 from 2.72, 1/2 from 4.08 (numerical instances by float evaluation of closed forms, margins at least 1 percent, not Lean-checked); for every frozen exterior delta_0 = 10^-4, kappa_bad = 2/5. Every claim holds verbatim for the U(1) twin (Proposition U1 gives a second proof there) and, with Theorem POS in 5D only ARGUED, for 5D SU(2); nothing reads the group or the dimension. GUESSED from floats: the certified CHIMNEY-WELL keeps two wells only while its frozen plaquette is within about 0.11 radian of -1 (delta_out about 0.006, at most 0.012 along the scaled staple family; inner radius about 0.002), so delta_0 = 1/20 contains that family. OPEN: the coarse-cell form of the activity for beta below about 5.5 (factor 1536 per L_c = 4 cell; delta_0 only 10^-6 at beta = 2 by the proved bounds); delta_0 above 0.058 at beta = 2; the same bounds for frozen exteriors and for blocked (non-Wilson) actions; necessity SW-e and wells off the certified branch; sup-norm activities; rational enclosures and the other-provider check.
