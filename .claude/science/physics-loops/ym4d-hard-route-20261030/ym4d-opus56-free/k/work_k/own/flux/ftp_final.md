# Theorem FT at one fixed physical size: pure SU(2) Yang-Mills theory

24 December 2026. Written by the subagent `ftp`. This is the final copy: `work_k/ftp/ftp.md` with the corrections and additions of its hostile referee, `work_k/ref29/report.md` (F1, F3-F8), worked in by the author of attack.md. The scripts are in `work_k/ftp`.

**Sources.** CYM = `work_k/lit/src/ymg_informal/main.txt`, the public construction of the continuum limit, quoted as p. (page) and l. (line of the text file). attack.md: section 2 and Appendix E (Theorem FT, Lemma E1, Corollary FT1). `work_k/tc2/two_period.md` with the repairs of its referee, `work_k/ref24/report.md`.
**Marks.** PROVED = proved here, relative to the inputs that are named. CITED = taken from the place that is named, not checked by me. ARGUED = reasons are given, no complete proof. NUMERICAL, GUESS as usual.
Constants C, c depend on nothing that is not said. "Uniformly in N" = for all cutoff depths, with the same constants. Formula numbers that are displayed in this file are mine; all others, and always (7.4) (the class of densities, p.45 l.2573-2590), are those of CYM.

## 0. The result in short

**Statement.** Take the pure SU(2) lattice theory with Wilson action, two long directions, two short directions of S sites each, and one unit of 't Hooft flux through the short plane. Let a_0 = 1 be the scale at which the running coupling of CYM is betabar, and let the short side have the fixed physical length s a_0, s = 4 ceil((log betabar)^4), so S = s a_0/a_N at cutoff depth N.
Then there is betabar_0 such that for every betabar >= betabar_0 and **every N >= 0**, with one bare coupling beta_N(betabar) from CYM's shooting lemma:

- Phi_2^±(4S;beta_N) <= 0.0198 and R^±(2S;4S;beta_N) <= 0.164. So in each of the two sectors C_2 = ±1 the ground state is simple and the gap is >= 1/(4 s a_0) for all L_2 >= 8S, and also >= 1/(2 s a_0) for all L_2 >= 4S, uniformly in N and L_2.
- Sharp form: for every delta > 0 the gap in each sector is >= (1-delta) pi/(s a_0) for all L_2 >= 2k_0(delta)S and betabar >= betabar_0(delta), uniformly in N. The constant pi is the right one.

This is Theorem 1 (section 1.3). It is a theorem at weak coupling on all scales; the box is much smaller than 1/Lambda. It says nothing about the order of the two sectors and is no step towards four long directions.

**What it rests on.** (I) the printed one-step estimates of CYM (section 2); (II) (C1): the discrete choices of the construction are made once, on the infinite lattice; (III) the hypothesis (TW), in the weak form of section 3.3: *for real data*, the start and one renormalization step hold with the printed constants on rectangular twisted tori.
Theorem 1 is PROVED relative to (I)-(III), where (I) contains two estimates that CYM states in prose only (A10, A11 in section 2). (TW) is ARGUED: it is the result of the audit in section 3.

**The proof in six steps.**

1. *Fields.* On the cover, a field with flux is an ordinary field on which a period translation acts as a gauge transformation with values ±1. So every gauge covariant local rule is a rule on the twisted torus (Lemmas 3.1-3.6). This also covers the box with a second twist, where no flat field exists.
2. *Audit.* Three printed rules have to be changed on a twisted torus: the normalization of labels that wind (M1), the determinant of the flat field on the whole torus, which is replaced by a number of the infinite lattice (M2, Lemma 3.7), and the loop coefficients at a finite period, which are imported and not computed again (M3). No other place was found. For the twist there is a second argument (section 3.7): the twisted theories on T are sectors of the theory with the group (SU(2) x Q)/±1, Q a finite group, on the *untwisted* torus T, and CYM treats every compact group with a simple Lie algebra.
3. *One bare coupling.* No shooting is done on a twisted box. beta_N comes from the printed Lemma 16.2 on the cubic untwisted torus T_* of period s. Each of the four boxes is compared with T_*. Everything that needs complex data or continuity in parameters is used on T_* only, where it is printed.
4. *Scalars and couplings.* A label that can see the difference between two of the tori has a cover number >= c s/r_0 >= c' (log betabar)^2. So the end couplings differ by at most betabar^{0.01+o(1)} exp(-4c_2 (log betabar)^2), and n |v_0 - v_0^*| <= C betabar^2 exp(-2c_2 (log betabar)^2) -> 0. This is where the power 4 > 3 in s is used.
5. *Last integral.* Fields with a flag have a total weight exp(-varpi_0^{1/5} + O((log betabar)^{17})) relative to the main term, varpi_0 = exp((log log betabar)^2). Without flags the field is close to one of four flat orbits (Lemma 5.2, explicit constants), and the integral is Gaussian up to a factor 1 + betabar^{-1/2+o(1)}. In the doubly twisted box every field has a flag, so Z_1/Z_0 -> 0.
6. *Number.* In R^± the scalars, the powers of beta_0 and all constants cancel. CYM's metric at level 0 changes the Gaussian number by O(1/s) only (Lemma 7.2). So Phi_2^±(4S;beta_N) -> Phi_c(4) uniformly in N; Phi_c(4) = 3.28e-4 (numerical), <= 0.0075 by hand.

**Where an error would most probably be.** In (TW), that is in my reading of about 160 pages of CYM; there in M1 for the sum of the affine Hessians, p.187 (15.9), and in M2, p.136. Then in the printed estimates of CYM themselves, which I did not check. Section 9 has the full list.

**Probabilities** (my own, honest guesses).

| statement | probability |
|---|---|
| Theorem 1, given (I), (II), (III): sections 4-8 are correct up to repairs that do not change the statement | 0.94 |
| (TW) follows from the printed proofs with M1-M3 and no further change of substance | 0.90 |
| both, that is: Theorem 1 follows from the printed proofs of CYM | 0.85 |
| the printed estimates of CYM are correct | not assessed |
| the extension to a heavy gluino, M >= const·beta_N^{0.3} in lattice units (section 10, ARGUED) follows in the same way, given Theorem 1 | 0.78 |

---

## 1. Setting and statement

### 1.1 The lattice theory

SU(2) is the set of unit quaternions, |.| the euclidean norm on quaternions, r(u) = |u - 1|. The cost of a plaquette is r(u)^2/2 = 1 - (1/2) tr u.
This is CYM's cost s(U) (p.36 l.1991-1995) and the weight of attack.md.

A torus is T = Z^4/Gamma, Gamma = n_1 Z e_1 + ... + n_4 Z e_4. A *twist class* tau is a set of zero, one or two disjoint coordinate planes, for example {34} or {12,34}. The *standard cochain* eta = eta_tau is the function on
plaquettes (x;i,j) of T with eta = -1 if {i,j} is in tau and x_i = n_i - 1, x_j = n_j - 1, and eta = 1 otherwise. With dV the product of the Haar probability measures on the links

    Z_tau(T;beta) = int dV exp( - (beta/2) sum_p r(eta_p V_p)^2 ) .        (1.1)

For the sides (L_1,L_2,S,S) let Z_0(L_1,L_2) be (1.1) with tau = {34} (one unit of flux through the short plane) and Z_1(L_1,L_2) with tau = {12,34}. These are the Z_0, Z_1 of attack.md, Appendix E, for M = infinity. CITED (attack.md, Theorem FT, step (1)):

    Z^±(L_1,L_2) = (Z_0 ± Z_1)/2 = Tr[ (1 ± C_2)/2 · T(L_2)^{L_1} ] = sum_j lam_j^±(L_2)^{L_1} ,   lam_j^± >= 0, lam_1^± > 0 ,        (1.2)

symmetric in L_1, L_2. T(L_2) is the transfer operator in the direction 1 on the slice (circle of length L_2) x (twisted torus S^2), and C_2 = ±1 is the electric flux in the direction 2. Put

    R^±(t;L) = 2 log Z^±(t,L) - log Z^±(2t,L) >= 0 ,     Phi_2^±(n) = 4 log Z^±(n,n) - log Z^±(2n,2n) = 2 R^±(n;n) + R^±(n;2n) .        (1.3)

**Criterion** (CITED: attack.md, Lemma E1). Put Y(t;L) = sum_{j>=2} (lam_j(L)/lam_1(L))^t (there called S(t;L)).
(i) R(t;L) <= 1/2 implies Y(t;L) <= R(t;L). (ii) Y(n;2n) = y <= 10^{-4} implies lam_j(L) <= (4y)^{1/n} lam_1(L) for all j >= 2 and **all** L >= 2n. (iii) R(n;2n) <= 0.164 implies lam_j(L) <= e^{-1/n} lam_1(L) for all j >= 2 and all L >= 2n.
By (1.3) and R^± >= 0 the condition Phi_2^±(n) <= 0.0198 implies the hypothesis of (iii). (Corollary FT1 of attack.md asks for R^±(n;2n) <= 0.164 only.)

### 1.2 The construction and the scales

CYM = `work_k/lit/src/ymg_informal/main.txt`, quoted as page and line. Its scale zero has the spacing a_0 = 1; a_{m-1} = L_m a_m with L_m odd, >= 3; the reference couplings are bh_m = betabar + b log(1/a_m), b = 11 C_A/(24 pi^2) (p.195 l.11924-11937). The number betabar is the running coupling at scale zero.
I use the lengths and thresholds that CYM gives as its example (p.195 l.11938-11939): r_m = (log bh_m)^2, varpi_m = exp((log log bh_m)^2), t_m = bh_m^{-1/2} varpi_m, and the caps delta_m = bh_m^{-11/10}, w_m = exp(-varpi_m^{1/5}), Ups_m = 2 varpi_m^{c_loop}.
All constants of the first plateau (smoothing index J_0, block ratio L(J_0), kernels, exponents, C_J, C_L, c_J, c_L) are chosen **before** betabar (p.194-196: order of choices l.11877-11890; "Choose J_0 = j_0 >= 4, J_1 = J_0, and betabar large enough for the first plateau" l.11979). So they do not depend on betabar. This is needed below: "constant" means independent of N, of betabar and of the torus.

Throughout

    lam = log betabar ,     s = 4 ceil(lam^4) ,     S = s/a_N .        (1.4)

s is a multiple of 4. S is an integer, because 1/a_N = L_1...L_N. s is the physical short side (in units of a_0), S the short side in units of the lattice spacing at cutoff depth N.
**The bare coupling.** beta_N = beta_N(betabar) is the bare coupling that CYM's Lemma 16.2 (p.196 l.12000-12002) gives for the *cubic, periodic, untwisted* torus of physical period s and cutoff depth N: the renormalization group trajectory that starts with e^{-beta_N A_W} on this torus ends at level 0 with coupling exactly betabar. For N = 0, beta_0 = betabar.
The same number beta_N is used for all twisted boxes.

**Gaussian numbers.** For integers k, l >= 1 let

    R_c(k;l) = sum_{colours} sum_P 2 log( (1 + e^{-k|P|})/(1 - e^{-k|P|}) ) ,        (1.5)

the sum over the three colours with (e_3,e_4) = (0,1), (1,0), (1,1) and over P_2 in (2 pi/l) Z, P_3 in 2 pi (Z + e_3/2), P_4 in 2 pi (Z + e_4/2). This is the continuum limit of attack.md (E.5) without gluino. Put Phi_c(k) = 2 R_c(k;k) + R_c(k;2k).

| k | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| R_c(k;2k) | 0.06874 | 0.003363 | 0.0001635 | 7.82e-6 | 3.68e-7 |
| Phi_c(k) | 0.14313 | 0.006804 | 0.0003280 | 1.56e-5 | 7.37e-7 |

(NUMERICAL, two programs. PROVED by hand in section 7: Phi_c(4) <= 0.0075 and R_c(2;4) <= 0.105. Only these two bounds are used.)

### 1.3 The theorem

**Theorem 1.** Hypotheses:
(I) the one-step estimates of CYM, list P1-P27 and A1-A11 of section 2 (A10, A11 are prose in CYM, the others are displayed there);
(II) (C1): the discrete choices of the construction are made once, on the infinite lattice, and used on every torus (CYM p.211-212 l.12977-13016, "chosen once"). This is a convention about the construction, not an estimate;
(III) (TW) of section 3.3: with the three changes of the rules M1-M3 of section 3.4, the start (Lemma 16.1) and one step (Theorem 7.1), **for real data only**, hold with the printed constants on rectangular twisted tori whose shortest side is an admitted period.

Then, with s, S, beta_N as above:

(a) For all integers k, l >= 1: sup_{N >= 0} |R^±(kS;lS;beta_N) - R_c(k;l)| -> 0 for betabar -> infinity. In particular sup_N |Phi_2^±(kS;beta_N) - Phi_c(k)| -> 0.

(b) There is betabar_0 such that for all betabar >= betabar_0 and **all N >= 0**: Phi_2^±(4S;beta_N) <= 0.0198. Hence, for every integer L_2 >= 8S, in each of the two sectors C_2 = +1, -1 the largest eigenvalue of the transfer operator is positive and simple, and every other one is at most e^{-1/(4S)} times it: the gap in each sector is >= 1/(4S) in lattice units, that is >= 1/(4 s a_0) in physical units, uniformly in N and L_2.
Also R^±(2S;4S;beta_N) <= 0.164 for all these betabar and N, and so the same holds with 2S in the place of 4S: the gap in each sector is >= 1/(2 s a_0) for every L_2 >= 4S.

(c) For every delta in (0,1) there are k_0(delta) and betabar_0(delta) such that for all betabar >= betabar_0(delta), all N >= 0 and all integers L_2 >= 2 k_0 S the gap in each of the two sectors is **>= (1-delta) pi/S**, that is >= (1-delta) pi/(s a_0). At L_2 = 2 k_0 S it is also <= (1+delta) pi/S.

(d) (From the referee.) For every fixed integer l >= 1 the whole low spectrum converges: for L_2 = lS and every j the number -S log(lam_{j+1}^±/lam_1^±) converges for betabar -> infinity, uniformly in N, to the j-th excited level of the Fock space of free transverse gluons (energies |P| with the P of (1.5), two polarizations each). In particular the gap in each sector lies between (1-delta) pi/S and (1+delta) pi/S for every fixed l and betabar >= betabar_0(delta,l), and the first excited level consists of exactly 8 states. Proof in section 12.

Status: PROVED relative to (I), (II), (III). (III) itself is ARGUED by the audit of section 3; the three modifications of the printed rules that it needs are proved there.

*What it is not.* s is a power of log betabar and 1/Lambda is of order e^{const·betabar}, so the box is tiny in units of 1/Lambda. Everything is weak coupling. The theorem says nothing about the order of the two sectors (part (b) of Theorem FT is not uniform in the cutoff), nothing about four long directions, and no step at a coupling of order one is used or gained.

---


## 2. Inputs

All entries are CITED. For this file I read p.33-197 of CYM completely once, the parts of the sections 7, 8, 10-16 that matter for the audit a second time, and the relevant parts of p.200-217. I did not check the proofs of CYM. P1-P27 is the list of `work_k/tc2/two_period.md`, section 3.2, whose places were verified by its referee (`work_k/ref24/report.md`).
"T_*" means: used only on the cubic periodic untwisted torus, where it is printed. "all" means: used on the twisted boxes too; there it is part of (TW).

| no. | input | place in CYM | used on |
|---|---|---|---|
| P1 | paths, labels and coefficient bounds are specified on the lattice cover and evaluated periodically | p.36 l.2028-2030 | all |
| P2 | block kernel Z_{beta kap_b}^{-\|E'\|} exp(-beta kap_b sum_b s(V_b Q_b^{-1})) dV, total mass one | p.37-38 l.2042-2109 | all |
| P3 | trees and tags: independent for different blocks and bonds, one covariant law | p.37 l.2092-2094, p.38 l.2113-2119, p.134 l.8448 | all |
| P4 | thresholds, hard tests, block ratios, path data are fixed by the reference sequence, before period and bare coupling | p.33-34 l.1886-1892, p.39 l.2168, p.194-196 l.11857-11999, p.340 l.20707-20711 | all |
| P5 | all prescribed kernels are independent of beta and translation invariant on the universal lattice; the loop array and alpha_m are defined by the period limit | p.39 l.2213, p.43 l.2416-2421 | all |
| P6 | cover number d_r(X); supports contain the image of every path and all histories; "nonwrapping" = radius less than one tenth of the **shortest** period | p.44 l.2461-2472 | all |
| P7 | norms: sup_x sum_{o_i = x} e^{a_in d(X_i)} norm(E_i) <= delta; sup_x sum_{x in X_alpha} e^{a_in d(X_alpha)} sup\|K_alpha\| <= w; E_i(1) = 0; zero affine Hessian of nonwrapping labels; covariance | p.44-45 l.2488-2532 | all, with M1 |
| P8 | the support of an output label contains the projections of all fine variables and tests; nearest central root unique, L odd | p.136 l.8580-8582, p.46 l.2595-2602 | all |
| P9 | every numerical evaluation recorded by a component uses data on its support | p.146 l.9120-9121 | all |
| P10 | covariance entries and decisions of a component depend on its retained data only; completions do not matter; the label list does not depend on V | p.146-147 l.9144-9173 | all |
| P11 | scalar of one step: Z_{beta kap_b}^{-\|E'\|} s_g^{N_nt} (det A_flat)^{-1/2}, s_g = (2 pi/beta)^{dim G/2} j(0); det A_flat does not depend on the tree tag | (11.3), p.136 l.8534-8553 | T_*; on twisted tori with M2 |
| P12 | log det A = sum of local window terms minus window chains; all chains whose support contains a given site, weighted with e^{a_out d_r}, sum to <= C_L r^C e^{-c_L r} | Prop. 10.7, (10.24), p.126-127 l.7998-8044 | all |
| P13 | logarithm of the regular gas, restoration of exclusions, change of indicators | p.159-160 l.9885-9978 | all |
| P14 | the constants of coupling power -1 go to the scalar; anchored size C_L (1+r+Ups)^C g^2 | p.169 l.10477-10483 | all |
| P15 | norm_{a_out}(E_rem) <= eps_step := (C_J/L + eps_L(g)) delta + C_L(1+r+varpi+Ups)^C (g^3 + g^{-C}(e^{-c_L r} + e^{-c_L varpi^2/(1+r)^C})), a_out > a_in | (15.6), p.185-186 l.11380-11389 | all |
| P16 | extraction of the values F_i(1) into the scalar | p.186 l.11419-11434 | all, with M1 |
| P17 | sup_x sum_{o_i = x} e^{a_out d_r(X_i)} \|B_i\| <= C_J (t')^{-2} eps_step, B_i the affine Hessian of the nonwrapping label i | (15.7), p.186-187 l.11440-11450 | all |
| P18 | the sum of the B_i at one root is eps_kin times the metric, \|eps_kin\| <= C_J (t')^{-2} eps_step | (15.9), p.187 l.11480-11494 | all |
| P19 | atoms: the remainder is eps_kin (response clover - atom), the response defined on the cover "even for a winding atom" | p.187-188 l.11500-11534 | all |
| P20 | beta' = beta + alpha + eps_kin; cost of the reset | (15.10), p.188-189 l.11535-11575 | all |
| P21 | the step on complex data: norm(E/delta, K/w) < 1, \|z - B\| < rho_m, B real in the band; output norm <= 1/4; \|eps_kin\| <= kap_m := bh_m^{-1/10+nu}; holomorphic; all stage constants <= bh_m^{nu'} for any prescribed nu' > 0 | p.212-216 l.13041-13050, 13188-13216, 13262-13285 | T_* |
| P22 | absolute summability; per-root bounds for the complexified operations | p.215-216 l.13188-13211, 13246-13261 | T_* |
| P23 | the step may be applied to arbitrary finitely supported inputs in the unit balls that satisfy the linear restrictions | p.206-207 l.12731-12761, discharged p.212 l.13042-13044, p.217 l.13309 | T_* |
| P24 | Lipschitz bounds by Cauchy's estimate | p.201 l.12379-12387 | T_* |
| P25 | Wilson start for every admitted period: form (7.4), v_N = 0, no kinetic shift, "Take the coefficient identity on each label lift before evaluating a winding path on the torus" | Lemma 16.1, p.190-193 l.11650-11848 | all |
| P26 | (c_beta(j)+1)/log L(j) <= min(b/4, 1/j^2); b log L_m <= bh_{m-1}; beta_{m-1} = beta_m - b log L_m + eps^beta_m, \|eps^beta_m\| <= c_beta(J_m)+1; band [bh_m/2, 2bh_m] | (16.6)-(16.8), p.195-196 l.11912, 11937, 11964, 12010 | all |
| P27 | periods divisible by 4; C_L r_{m-1} a_{m-1} bounded over all levels; a_in(j) nondecreasing | p.194-196 l.11870, 11985-11999 | all |
| A1 | metric: c_J <= H <= C_J on real momenta, H(0) = 1, H and ell = (H - c_d)^{1/2} with exponential kernel bounds at rate c_J, H intertwines the action of the signed permutations | item (1), p.40 l.2236-2254 | level 0 |
| A2 | the density class (7.4): e^{v\|Lambda\| - beta A_clip - sum_i 1_{G_i} I_i} times the sum over admissible families of forced terms; the empty family is admissible exactly when there is no flag | p.45 l.2533-2590 | level 0 |
| A3 | bounds at the end of a step: norm(E') < delta', norm(K') <= e^{-c_L varpi^2} < w' | p.189 l.11576-11587 | all |
| A4 | the printed chain has norm(E_m/delta_m, K_m/w_m) <= 1/4 at every level, also at the start | p.215 l.13205, p.216 l.13219-13222 | T_* |
| A5 | the final flag predicate may read one plaquette further than the support | p.44 l.2473-2487 | all |
| A6 | a step may be made whenever the coupling is in the band; the caps then propagate by themselves | Theorem 7.1 p.46-47, p.196 l.12005-12007 | all |
| A7 | order of the choices; first plateau before betabar | p.194-196 l.11877-11890, 11919-11922, 11979 | all |
| A8 | Lemma 16.2: a bare coupling with beta_0 = betabar exists for every admitted period and every N | p.196-197 l.12000-12066 | T_* |
| A10 | (E1) of two_period.md: for complex data in the unit ball and \|z - B\| < rho_m the sum over the labels with root 0 of sup\|F_i\| is <= eps_step (prose) | p.214-215 l.13149-13152, 13188-13211 | T_* |
| A11 | (E2) of two_period.md: K' is holomorphic in a free variable e in the place of eps_kin for \|e\| < 1, and bounded there by w'/4 (prose) | p.160 l.9972-9977, p.215 l.13198-13200 | T_* |
| A9 | Lemma 14.1 with (14.5) and Theorem 9.1: the translation-summed coefficients of the short analytic labels minus the prescription are <= C_L(1+r+Ups)^C e^{-c_L r} | p.170 l.10515-10530, p.74-106 | T_* (see M3) |

Conditions on the schedule from ref24 (F4, F5): 4C_{J_m}, C_{L_m} <= bh_m^{nu'}, L_m^4 <= bh_m, nu' = 1/100, kap_m <= 1/2, rho_m >= 2. They hold for betabar large, because the first plateau is fixed before betabar and the later stages are delayed (P21).

From this project: attack.md, Lemma E1 and (E.3) (section 1.1); two_period.md, Lemmas 1-5 and sections 6, 7, in the form repaired by ref24. I state again what I use, with the changes for unequal and twisted periods.
**A10 and A11**, called (E1), (E2) in two_period.md, are two estimates for complex data that CYM gives in prose (p.213-216). They are used here on T_* only, as there: A11 in Lemma 4.2, A10 in Proposition 4.4.

---


## 3. The audit: renormalization group steps on a rectangular twisted torus

### 3.1 Twisted fields on the cover

Cochains have values ±1. For a function z on links, dz(x;i,j) = z(x,i) z(x+e_i,j) z(x+e_j,i) z(x,j); for a function chi on sites, d chi(x,i) = chi(x) chi(x+e_i). A function eta on the plaquettes of T is *of class tau* if it is closed (the product over the six faces of every cube is 1) and its product over each
coordinate two-torus in the plane (i,j) is -1 for {i,j} in tau and +1 otherwise. The standard cochain is of class tau. pi: Z^4 -> T is the projection.

**Lemma 3.1 (lifts; PROVED).** (a) If eta, eta' are of the same class on T, there is a function zeta on the links of T with eta' = eta · d zeta. The substitution V -> zeta V preserves the Haar measure and maps the weight (1.1) with eta into the one with eta'.
(b) If eta is of class tau, there is z on the links of Z^4 with dz = eta o pi. Two such z differ by a factor d chi. For gamma in Gamma there is chi_gamma on the sites of Z^4 with z(. + gamma) = z · d chi_gamma.
*Proof.* (a) eta eta' is closed and has the product 1 on the six coordinate two-tori. These six products are a basis of the dual of H^2(T;Z_2), so eta eta' is a coboundary. (zeta V)_p = d zeta_p V_p. (b) H^2(Z^4;Z_2) = H^1(Z^4;Z_2) = 0, and z(. + gamma) has the same d as z. For the standard cochain of a plane {i,j} one can take
z(x,j) = (-1)^{floor(x_i/n_i)} if x_j = -1 mod n_j, and z = 1 on all other links. QED

The *lift* of a field V on T is U = z · (V o pi). Then

    U_p = eta_p V_p  for all plaquettes,     U(x+gamma, i) = chi_gamma(x) U(x,i) chi_gamma(x+e_i)  for gamma in Gamma.        (3.1)

So a period translation acts on the lift as a gauge transformation with values in the centre, and another choice of z changes U by such a gauge transformation. For tau = {12,34} there is no flat field, but the lift exists all the same.
*Remark (another form of the same theory; PROVED).* Let tau = {34} and U(x+S e_mu,nu) = Om_mu U(x,nu) Om_mu^{-1} with Om_1 = Om_2 = 1, Om_3 = i sigma_1, Om_4 = i sigma_2. Put V = U Om_mu on the links that cross the boundary in the direction mu, V = U on the others. For the corner plaquette of the (3,4) plane one gets
U_p = V_3 V_4' [Om_4^{-1} Om_3^{-1} Om_4 Om_3] V_3'^{-1} V_4^{-1} = - V_p, and U_p = V_p up to conjugation for all others. This is (1.1) with the standard cochain. The form (3.1) has the advantage that it also covers tau = {12,34}.

**Lemma 3.2 (covariant rules descend; PROVED).** Let F_x(U) be a rule that attaches to a link field U on Z^4 and a place x a value which is computed from U and from data that are periodic (tags, flags); let the rule commute with translations. If F is gauge invariant, or takes values in the adjoint representation at a site, then F_x(U), U the lift of V, is a Gamma-periodic function of x and does not depend on z: it is a function of V on T. If F takes values in the group and transforms like a transport from a to b, F_{x+gamma}(U) = chi_gamma(a) F_x(U) chi_gamma(b).
*Proof.* F_{x+gamma}(U) = F_x(U(. + gamma)) = F_x(chi_gamma U), and Ad(±1) = 1. QED
So signs are visible only in group valued objects. In CYM these are the links, the copied field, the frames h_{y,x} and the predictor Q_b, all of them on patches that embed; and they enter the density only through r(U_p), k(U_p), the noise s(V_bQ_b^{-1}) and the relative coordinates U_e (copied field)^{-1}. All transports along long or winding paths are adjoint (p.40 l.2250-2251, p.70 l.4340).

**Lemma 3.3 (one exact block step; PROVED).** Let T' = (LZ)^4/Gamma be the coarse torus, eta' of class tau on T' and dz' = eta' o pi'. For a fine link e of Z^4 put z(e) = z'(b) if e crosses from the block of y to the block of y + e_i, b = (y,i), and z(e) = 1 if e lies inside a block. Then dz = eta o pi with eta of class tau on T. With this eta: the lift U equals V on all links inside blocks; the tree gauge, the copied field and the block kernel

    Z_{beta kap_b}^{-|E'|} exp( - beta kap_b sum_{b in E'} s( U'_b Q_b(U)^{-1} ) ),   U' = z' V',  U = z V,

are functions on T, T'; the kernel has total mass one for every V. So the exact step maps densities of class tau on T to densities of class tau on T', and the gauge fixing and the change of variables of one step are the printed ones.
*Proof.* Let p = (x;i,j) with x in the block of y. If p crosses block boundaries in at most one of its directions, say i, its two i-links cross the same coarse link and its j-links are internal: dz(p) = z'(b)^2 = 1. If it crosses in both directions, dz(p) = z'(y,i) z'(y+e_i,j) z'(y+e_j,i) z'(y,j) = eta'(y;i,j). So dz is periodic and closed, and in each coordinate two-torus of the fine lattice there is exactly one doubly crossing plaquette for each plaquette of the coarse two-torus. So eta is of class tau.
By Lemma 3.1 (a) every density of class tau can be written with this eta. The translation by gamma acts with chi_gamma(x) = chi'_gamma(root of x), constant on blocks. CYM's tree gauge uses transformations that are 1 at the roots, inside each block, where U = V. The copied field is U'_b on crossing links, that is z(e) times the copied V'. Q_b(chi_gamma U) = chi'_gamma(y) Q_b(U) chi'_gamma(y+e_i) by the covariance of the predictor (p.37 l.2040-2042, p.38 l.2109), so each term of the exponent is periodic. For fixed V substitute V'_b -> z'(b) V'_b Q_b(U) and use Haar invariance. QED

**Lemma 3.4 (embedded boxes; PROVED).** Let B be a box in Z^4 on which pi is injective. The map V|_{pi(B)} -> U|_B = z V o pi is a bijection between all link fields on pi(B) and all link fields on B, it preserves the Haar measure and commutes with left multiplications of the links. So a function of the links of B, its indicators, suprema, and the derivative norms of P7 are the same on every torus and for every twist class on which B embeds. If pi is not injective on a support X, the lifted fields form a subset of all link fields on the cover, and suprema over fields can only be smaller. QED

**Lemma 3.5 (signed permutations; PROVED).** Let h be a signed permutation of the axes. It maps a field V on (T,eta) to a field hV on hT, and the weight with eta to the weight with h eta, which is of class h tau. So by Lemma 3.1 (a) densities on (T,tau) and on (hT,h tau) correspond to each other, and lifts correspond up to centre valued gauge transformations.
*Proof.* h eta is closed and its products over coordinate two-tori are permuted; orientations do not matter for signs. QED
*Consequence.* CYM works with one orientation channel and averages complete identities over H (p.41 l.2309-2323). An identity or an estimate for the channel h on (T,tau) is the one for the canonical channel on (h^{-1}T,h^{-1}tau). So it is enough that a statement for the canonical channel holds for a class of tori that is invariant under H. No torus has to be cubic.

**Lemma 3.6 (signed periodization; PROVED).** Let chi: Gamma -> {±1} be a character and F, G translation covariant kernels on Z^4 (or between Z^4 and (LZ)^4) with absolutely summable rows and columns. On functions with f(x+gamma) = chi(gamma) f(x) the kernel F acts as F^chi(x,y) = sum_gamma chi(gamma) F(x,y+gamma). Then (FG)^chi = F^chi G^chi, (F*)^chi = (F^chi)*, the row and column sums of abs F^chi are at most those of F, and on the momenta p with e^{i p·gamma} = chi(gamma) the operator F^chi is multiplication by the symbol F(p).
*Proof.* These functions are bounded functions on the cover; every identity between absolutely summable kernels holds there. QED
So CYM's identities "at every momentum fibre, before and after periodization" (p.58 l.3560, p.50 l.2834-2837) hold with half-integer shifts of the momenta, because they hold for every real p. For tau = {34} the three colours see at the flat field the characters given by (e_3,e_4) = (0,1), (1,0), (1,1): no momentum is zero.

### 3.2 How a torus can enter a step at all

A step is an exact identity together with absolute estimates. Reading p.36-197 I found four ways in which the torus enters.

- **(U1)** as the finite index set of sums, products and integrals: product Haar measure, gauge fixing, one Gaussian change of variables, expansions of exponentials, the logarithm. This is algebra and does not depend on the shape or the twist (Lemma 3.3).
- **(U2)** through functions of the field that are evaluated on a lift, estimated by suprema and absolute path sums. |Ad| = 1, r <= 2, |k| <= r; signs and shapes do not matter (Lemmas 3.2, 3.4, 3.6).
- **(U3)** through counting: balls, sites in a ball, cover numbers, distances. The torus has at most as many sites in a ball as Z^4, torus distances are at most cover distances. No equality of the sides is used. Only the shortest side has to be large enough.
- **(U4)** through quantities that belong to the torus as a whole. The complete list for one step: (a) the scalar: |E'|, N_nt, det A_flat, the constants of power -1, sum F_i(1); (b) the kinetic shift eps_kin; (c) finite-period stationary actions and loop coefficients, and Fourier analysis on the momentum mesh (sections 9 and 14); (d) shooting and continuity in parameters (15.2, Lemma 16.2). Referee ref24 found the same list for the untwisted torus.

(U4)(a), (b) need the modifications M1, M2. (c) is not repeated on the twisted torus (M3). (d) is used only on the cubic untwisted torus of period s.

### 3.3 The hypothesis (TW)

Fix a finite set K_0 of positive integers with 1 in K_0. **TT(s)** is the set of all pairs (T,tau) such that the four physical sides of T are in {k s : k in K_0} and tau is a set of zero, one or two disjoint coordinate planes. It is invariant under H. s is a multiple of 4, s >= 80, and s >= R_adm, the common period threshold of CYM (p.196 l.11985-11999). At level m the torus has the sides k s/a_m in lattice units.

A finite set of sites at level m is **liftable** if it lies in the image of a box of Z^4 of physical side <= s/4 - 2 a_m. Then the box with one more layer on each side embeds in every T of TT(s). A label is liftable if its complete support is. (PROVED:)
- (F1) A nonwrapping label (P6) is liftable: radius < s/10 gives a box of physical side <= s/5 <= s/4 - 2a_m.
- (F2) All constituents of a liftable output label are liftable: a coarse box of physical side <= s/4 - 2a_{m-1} comes from a fine box of side <= s/4 - 2a_{m-1} + a_{m-1} - a_m <= s/4 - 2a_m (P8). By induction the whole history of a liftable label is liftable.
- (F3) Modulo translations the list of the liftable labels is the same on Z^4 and on all T in TT(s), and it is invariant under H.

**(TW).** For every (T,tau) in TT(s), every N >= 0 and every m, the printed rules with the modifications M1-M3 below give:
- **(TW1) start.** For beta_N in the band the weight (1.1) is exactly of the form (7.4) at level N, with v_N = 0, the prescribed arrays, norm(E_N) <= delta_N, norm(K_N) <= w_N.
- **(TW2) step.** Let a density of class tau be of the form (7.4) at level m with a **real** coupling beta_m in the band, norm(E_m) <= delta_m, norm(K_m) <= w_m. Then the step gives exactly a density of the form (7.4) at level m-1, with beta_{m-1} = beta_m + alpha_m + eps_m^T, the bounds (15.6), (15.7), (15.9), norm(E_{m-1}) <= delta_{m-1}, norm(K_{m-1}) <= w_{m-1}, with the printed constants, and the scalar (3.3).
- **(TW3) local rule.** The coefficient of a liftable output label is a function on Z^4 (Lemma 3.4). It is computed from beta_m, from the number e = eps_m^T, and from the coefficients of those liftable input labels that lie in its support, by one rule on Z^4, the same for all (T,tau) in TT(s), and this rule is covariant under translations and H.

*What is not in (TW):* no statement on complex couplings or complex data, no Lipschitz bound, no continuity in parameters, no shooting, no loop coefficient at a finite period, nothing about the sizes of scalars. So (TW) is much less than "sections 7 to 19 hold on twisted tori".

### 3.4 The three modifications

**M1 (normalization of large labels).** On the twisted tori the conditions E_i(1) = 0 and covariance under H are imposed, and the constants F_i(1) are extracted (P16), for the *liftable* labels only; the Hessians B_i are extracted for the nonwrapping labels, as printed. Labels that are not liftable keep their function F_i.
*Why it is needed.* A label whose support winds around both directions of a plane of tau has no value "at V = 1": there is no trivial field, and for tau = {12,34} no flat field at all.
*Why it is enough (PROVED relative to (TW3) and the places quoted).*
(1) For a liftable label the value at the trivial field and the affine Hessian are those of its function on Z^4.
(2) For input labels the normalization is used at one place only, for the degree-four Taylor argument on supports with d(X_i) < L^{1/3} (p.162 l.10092-10095, p.165 l.10248 - p.166 l.10270). Such a support has a physical diameter <= C_L r_m a_m, so it is nonwrapping (P27). For d(X_i) >= L^{1/3} only the norm is used, (13.5) p.162 l.10058-10066: "For a large or winding support, use (10.30) separately at each coordinate". Labels that are not liftable have d(X_i) >= L^{1/3}, because s >= R_adm.
(3) (15.9) needs that the sum of the B_i over the nonwrapping labels at one root is invariant under H and under colour rotations. By (F1) and (TW3) these B_i come from a family of functions on Z^4 that is covariant under H and gauge invariant (induction from level N; the number e does not disturb this). So the sum is a multiple of the metric, by the printed argument p.187 l.11480-11485. The test "nonwrapping" is a box test around the root with the radius s/10, the same for all directions (p.187 l.11478).
(4) The bounds do not change: for liftable labels they are the printed ones; for the others nothing is subtracted, and (15.6) holds as it stands.
The scalar f of one step is then f = sum over the liftable labels with root 0 of F_i(1).

**M2 (the determinant of the flat field).** CYM extracts (det A_flat)^{-1/2}, A_flat the truncated Gram matrix "with the same tree tag, empty Sigma, and V = 1" on the **whole torus** (p.136 l.8534), and expands -(1/2)(log det A - log det A_flat) (11.4). On a twisted torus this matrix does not exist as such. Replace log det A_flat by n_c l_inf, n_c the number of coarse sites, with the number l_inf of the next lemma.

**Lemma 3.7 (PROVED relative to P11, P12 on cubic untwisted tori).** Let theta be tree tags on Z^4 that are periodic under some Gamma in (LZ)^4, and A_flat(theta) the flat truncated Gram matrix on Z^4. For a link block x put

    ell_x(theta) = tr[log(A_flat|O_x)]_xx - sum_{n >= 1} (-1)^n int_0^inf tr(R_u E_u^n)_xx du    (chains on Z^4 from x to x).        (3.2)

The series converges absolutely, and there is a number l_inf, which depends on the step only and not on Gamma or theta, such that sum of ell_x(theta) over the fine links x of Z^4/Gamma = |(LZ)^4/Gamma| · l_inf.
*Proof.* Convergence is (10.24), whose bounds do not see the period. Let R be a multiple of all periods of Gamma and take the cubic untwisted torus T_{jR} of side jR, j = 1, 2, .... The tag theta descends to T_{jR}. By P11 (p.136 l.8536-8547) log det A_flat on T_{jR} does not depend on the tag; compare theta with the tag theta_0 that has the same tree in every block. By P12 on T_{jR}, log det A_flat = sum_x (local term) - (chains). Chains whose support embeds are the chains of Z^4; the others have a cover number >= c jR/r,
so on T_{jR} and on Z^4 they add up to at most C_L r^C e^{-c_L r} e^{-a_out c jR/r} per site. Divide by the number of coarse sites of T_{jR} and let j -> infinity: the averages of ell over a period cell for theta and for theta_0 are equal. For theta_0, ell is periodic under (LZ)^4, so its average is one number l_inf. QED

So on a twisted torus the scalar and (11.4) become e^{-n_c l_inf/2} and

    -(1/2)(log det A - n_c l_inf) = -(1/2) sum_x { tr[log(A|O_x)]_xx - tr[log(A_flat|O_x)]_xx } + (1/2) sum_x { chains of A on T at x } - (1/2) sum_x { chains of A_flat on Z^4 at x } .

The first bracket is one label with the hull of the window O_x, which embeds; at the trivial field it is zero, and its linear term vanishes by the printed argument (p.151 l.9414-9420: a constant colour rotation *of the hull*). The second and the third sum have the bound of P12, the third one is a constant; "The chain tails may be kept either as differences or as separate signed chain terms" (p.136 l.8561-8563). For a liftable chain label the two agree at V = 1, so its difference is normalized as printed.
The identity is exact, because the same number is extracted and put back. The other statement in which the flat determinant occurs, "The common flat determinant in (11.3) stays outside these integrations" (p.147 l.9206), holds for any constant. PROVED.

**M3 (prescribed arrays and summed coefficients).** The arrays r_3', r_4', r_2', the numbers alpha_m and the coefficient sums T_a of the conversion (15.3), as well as the "summed matching" of the start (p.193 l.11803-11812), are taken from the infinite lattice. The estimate (14.5) for the T_a and the bound for the summed matching are *imported* from the cubic untwisted torus, where they are printed for every admitted period and every coupling of the band.
*Why this is allowed (PROVED relative to A9 and (TW3)).* The T_a are sums over the short analytic labels rooted at one site. These labels contain no E, no K and no seed (p.168 l.10375-10376), so they depend on beta and on the step only, and they are liftable with range C_L r: by (TW3) they are the same functions, and the T_a the same numbers, on T and on a cubic untwisted torus; "the cover and torus coefficients agree" (p.180 l.11094-11098).
*Why it is necessary.* The proof of Lemma 14.1 cannot be repeated on a twisted torus: it uses the colour rotation of the whole torus (p.172 l.10637), arbitrary periodic fields b (p.173 l.10709), the variance over all tags (p.179 l.11032), plane waves "whose momenta sum to zero modulo the period" (p.180 l.11071) and Fourier inversion on the mesh with R^{4(n-1)} points (p.180 l.11085-11091). The same holds for section 9 (Theorem 9.1, Lemma 9.3). This is not needed, because the result is a statement about finitely many numbers of the infinite lattice.

*The scalar recursion on a twisted torus.* With M1 and M2, and with P2, P14,

    v_{m-1} = L_m^4 v_m + g_m^T,    g_m^T = -4 log Z_{beta_m kap_b} + (3 L_m^4 + 1) log s_g(beta_m) - l_inf,m/2 - k_m/beta_m - f_m^T,     v_N = 0,        (3.3)

k_m a number of the infinite lattice (P14), f_m^T = sum of F_i(1) over the liftable output labels with root 0. On T_* the printed recursion has l^{T_*} = n_c^{-1} log det A_flat in the place of l_inf and the sum over all labels.


### 3.5 The table

Every place in sections 7-16 that I found where periodicity, equal sides, a zero mode, a real momentum mesh, the trivial bundle, or a quantity of the whole torus is used. Codes: U1-U3 = survives for the reason given in 3.2; M1-M3 = modified as in 3.4; T_* = used on the cubic untwisted torus only. L3.n = Lemma 3.n.

**Section 7 (block kernel, norms, density class, Theorem 7.1)**

| place | what is used there | on a rectangular twisted torus | code |
|---|---|---|---|
| p.36 l.2018-2019 | RL fine and R coarse sites "in each direction" | only the counts \|Lambda_m\| = L^4 \|Lambda_{m-1}\|, \|E'\| = 4n_c and the coordinatewise nearest-root map (L odd) are used; n_i = L n_i' in each direction | U1 |
| p.36 l.2028-2031 | paths on the cover; torus maximum norm | evaluation on the lift (L3.2); torus distance <= cover distance | U2, U3 |
| p.37 l.2043-2097 | frame patches, minimizers, fallback sampling, tags | patches of side (2J+6)L embed; rules covariant under gauge transformations; "every lifted copy uses the same tag": tags are periodic data | U2 |
| p.37-38 l.2100-2112 | product kernel, mass one, covariance under H | L3.3; covariance is a property of the rule on Z^4 and enters on T through L3.5 | U1 |
| p.38 l.2113-2124 | tree gauge U = 1 inside blocks, product Haar measure on the slice | L3.3: z = 1 inside blocks, so it is the usual tree gauge for V | U1 |
| p.38 l.2126-2131 | relative coordinates a_e; "Evaluation at flat field means evaluation at the trivial field" | a_e transforms by Ad at the initial block; the trivial field is used on lifts; for the whole torus only in det A_flat and F_i(1) | M1, M2 |
| p.38 l.2140, p.39 l.2181-2188 | one period R; admitted periods | the condition is that finite local formulas are evaluated in the covering region: a condition on the shortest side | U2 |
| p.39 l.2204-2211, p.40 l.2239 | real momenta in (R/2 pi Z)^4, analytic strip | flat kernels are defined for all real p, so also for half-integer shifts (L3.6) | U2 |
| p.39 l.2213-2219 | kernels on the universal lattice, periodized, "path labels retain every winding" | signed periodization, L3.6; absolute bounds unchanged | U2 |
| p.41 l.2298-2300 | the identities M*M + N*N = 1 etc. hold "including harmonic inputs" | identities for bounded fields on the cover; on T there are no harmonic inputs, nothing is lost | U2 |
| p.41 l.2309-2323 | averages over H, channels | TT(s) is invariant under H (L3.5) | U1 |
| p.42-43 l.2383-2430 | stationary germ "on an admitted torus", slice Hessian on every periodic slice, coefficients on every admitted period, finite-period loop, error on the real mesh | defines and bounds the universal arrays; imported, not repeated | M3 |
| p.44 l.2461-2472 | cover number; nonwrapping = less than a tenth of the shortest period | formulated for unequal sides already | U3 |
| p.44 l.2507-2513 | E_i(1) = 0, zero affine Hessian, covariance under translations and H | for liftable, resp. nonwrapping, labels | M1 |
| p.45 l.2529-2532 | K covariant under translations and reflections | L3.5 | U1 |
| p.45 l.2542-2567 | clipped base, row (ell_U k)_p along all lifted paths, selector m_p over "every plaquette q" | windings carry Ad(±1) = 1 and adjoint transports of norm one; plaquettes beyond O_J(1 + log(1/t)) pass automatically | U2 |
| p.45 l.2573-2590 (7.4) | product Haar measure, factor e^{v\|Lambda\|}, admissible families | number of sites; exclusions are local conditions | U1 |
| p.46 l.2595-2626 | fine supports to coarse supports, \|X\| <= C(1+r)^4 d_r(X) | counting | U3 |
| p.46-47 l.2626-2665 | Theorem 7.1, "Uniformly in the admitted tori" | this is (TW2) | - |
| p.47 l.2666-2673 | continuity in parameters at fixed period | not needed on T | T_* |

**Section 8 (flat kernels)**

| place | what is used there | on a rectangular twisted torus | code |
|---|---|---|---|
| p.48 l.2716-2736 | identities "include harmonic fibers, also on every admitted torus"; "The translation kernels are first constructed without a period" | L3.6 | U2 |
| p.50 l.2834-2837 | adjoints with the counting measure "on a torus whose fine period is L times its coarse period, at each momentum in the discrete coarse mesh" | same at shifted momenta, n_i = L n_i' in each direction | U2 |
| p.50-51 l.2884-2912, Lemma 8.2 | periodization with Gamma_in = n_in Z^4 commutes with products and adjoints | its proof (grouping by representatives) works for any period lattice and any character: L3.6 | U2 |
| p.57 l.3390, p.58 l.3560, p.66 l.4077, p.69 l.4287 | identities at the harmonic momentum; "on arbitrary tori" | universal kernel identities | U2 |
| p.70 l.4340-4350 | transported kernels on a torus keep lifted lengths; channel weights | U2, L3.5 | U2 |
| p.72-73 l.4540-4590, (8.35), (8.36) | linearized predictor Q_r, tree response A_tr; "the calculation can be performed on the cover and then applied to periodic inputs" | the same with twisted-periodic inputs | U2 |
| p.73-74 l.4607-4650, (8.37) | gap of the tree slice, "This includes harmonic modes"; "controls torus cochains with global flat holonomy" | the proof is a sum of inequalities on embedded patches with bounded overlap; constant independent of the period | U2, U3 |

**Section 9 (stationary action, loop coefficients)**

| place | what is used there | on a rectangular twisted torus | code |
|---|---|---|---|
| p.74 l.4659-4666, p.75 l.4703-4723, p.76 l.4768-4796 (Theorem 9.1) | "Fix an admitted period", matching on every admitted period, period limit of the loop, mesh error C_L Ups e^{-c_L R} | the result is a set of arrays on Z^4 and the number alpha_m | M3 |
| p.82-85 l.5142, 5179-5359 | Bloch fibres for every real p, inverse on the finite mesh | proof of the same theorem | M3 |
| p.85-90 l.5368-5626 | stationary formula at finite period, external plane waves, Fourier inversion on the mesh; p.89 l.5574 colour tensors "equivariant under constant global elements" | same | M3 |
| p.93 l.5820-5836 (Lemma 9.3), p.97 l.6039-6062 | finite-period determinant kernels, mesh against integral | same | M3 |
| p.97-106 l.6075-6610, p.109 l.6797-6823 | Ward identities on meshes, kinetic coefficient of the period limit, cumulative bounds | same | M3 |

**Section 10 (local geometry, Gaussian comparison)**

| place | what is used there | on a rectangular twisted torus | code |
|---|---|---|---|
| p.110 l.6849-6886 | torus conventions; products and adjoints are "counting-space products on the torus", path estimates "come from the cover"; signed coordinate transformations | operators on adjoint valued functions on T, reversal of paths gives the adjoint | U1, U2 |
| p.111 l.6920-6938 | distances between supports, transformed locations in the torus | L3.5 | U3 |
| p.111-112 l.6944-6986, (10.1), (10.2) | axial gauge on "a rectangular cover patch [...] contained in the admitted torus without identifications" | embeds; closed loops of the patch are contractible, U_p = eta_pV_p | U2 |
| p.114 l.7131-7138 | kernels cut at lifted length r/10^5 | no winding path is left in ell, M, N of the step | U2 |
| p.115 l.7244, (10.9) | exact energy identity; "The linear terms cancel by adjointness" | finite-dimensional algebra on T | U1 |
| p.116 l.7297-7310, Lemma 10.3 | rows depend on data within r/50; energy of a seed component | local | U2 |
| p.117 l.7428-7429, (10.13) | logarithms on a patch extended by zero "to the cover or admitted torus" | extend to the cover | U2 |
| p.122-123 l.7748-7799, Lemma 10.5 | gap c_L <= A <= C_L uniformly in the period | sum of the local inequalities behind (8.37) "in their local axial gauges" | U2, U3 |
| p.124-126 l.7864-7995, Lemma 10.6 | windows of radius r/20 in torus distance, conjugation with 1-Lipschitz functions of the distance, a ball has at most C_L(1+r)^4 blocks "on the torus" | the same | U2, U3 |
| p.126-127 l.7998-8075, Prop. 10.7 | log det A, log det C, C^{-1} - A as sums of chains on the torus; bounds "uniform in [...] the period" | the same; chains may wind, they carry their full support | U2, U3 |
| p.129-133 l.8165-8372, (10.28), Lemma 10.8 | comparison field B_ext "to the cover or the whole torus"; (10.28) "hold[s] exactly for periodized kernels as well"; extension of a local gauge to the torus "by the identity outside a buffer" | use the extension to the cover, or by the identity on the lift of an embedded box; no periodic trivial extension of V itself is needed | U2 |

**Section 11 (exact regrouping)**

| place | what is used there | on a rectangular twisted torus | code |
|---|---|---|---|
| p.133 l.8384 | "This decomposition also retains configurations with small plaquettes and nontrivial periodic holonomy" | so no step assumes that V is close to 1 up to a gauge transformation on the whole torus. This is what makes the twist harmless | - |
| p.133 l.8404-8410 | period large enough that hulls lift injectively | shortest side | U2 |
| p.134 l.8451-8461 | gauge fixing to the tree slice; every tagged outcome is preserved | L3.3 | U1 |
| p.134-135 l.8462-8500 | flag coverage as a product of conditions at single sites; seeds; incidence of K | local | U1 |
| p.135 l.8515-8530 | one Gaussian change of variables on all regular links, covariance C > 0 | C is positive by Lemma 10.6 on T | U1 |
| **p.136 l.8534-8569, (11.3), (11.4)** | **det A_flat: V = 1 on the whole torus**; its independence of the tag by d_1 d_0 = 0 on the torus | there is no such matrix on T | **M2** |
| p.136-138 l.8583-8665 | seed components, halos | connected sets of balls; they may wind | U3 |
| p.140-142 l.8800-8850, 8918-8921 | tails with winding paths; hulls of remote labels; "winding or failure of the chart-diameter condition would require C M_f d_{M_f} to be comparable to the input period" | the shortest side enters | U2, U3 |
| p.144 l.9000-9012 | analytic windows, gap "uniformly in period" | local | U2 |
| p.145-148 l.9098-9226, Lemma 11.1 | exact gas; completions "by the actual output flags of V"; "The common flat determinant in (11.3) stays outside" | algebra; V is given on all of T, so completions exist | U1, M2 |

**Section 12, 13 (gas estimates, contraction)**

| place | what is used there | on a rectangular twisted torus | code |
|---|---|---|---|
| p.149 l.9330-9334 | path sums "cover winding paths and identifications of distinct anchors on the torus" | absolute sums on the cover | U3 |
| p.150 l.9376 | linear coefficients of mismatches, "on the periodized torus" | row sums on the cover | U2 |
| p.151 l.9414-9420 | the paired local logarithm has no constant and no linear term: "invariant under the same color rotation at every site" | a function of the links of one hull; rotate on the hull (L3.4) | U2 |
| p.154 l.9635 | domination "uniform in the remaining V and the admitted period by the complete support rule" | same | U3 |
| p.157 l.9771-9772 | "a torus count is bounded by the corresponding full-ball count" | same | U3 |
| p.159-160 l.9876, 9926, (12.14) | sums over physical sites at finite volume, logarithm | finite sums | U1 |
| p.162 l.10058-10066, (13.5) | large or winding supports: coordinate by coordinate, "This avoids requiring one gauge chart for the whole support" | no normalization of E_i is used | U2 |
| p.162-166 l.10092-10290 | supports with d < L^{1/3}: E(1) = 0, zero affine Hessian, invariance under constant colour rotations; extensions "periodically outside the tested sites" (l.10253), "outside the lift to the torus while keeping the tested coordinates" (l.10266) | such labels are liftable and normalized; the extension is used only to read E_i, so an extension on the embedded box is enough (L3.4) | M1 |

**Section 14, 15 (cumulants, conversion, coupling)**

| place | what is used there | on a rectangular twisted torus | code |
|---|---|---|---|
| p.166-169 l.10312-10483 | first two cumulants of short labels; constants of power -1 | labels with range C_L r; the constants are numbers of Z^4 | U2 |
| **p.170-180 l.10515-11100, Lemma 14.1** | ideal Gaussian on the torus, global colour rotation (l.10637), every torus field b (l.10709), variance over all tags (l.11032), plane waves (l.11071), Fourier inversion on R^{4(n-1)} mesh points (l.11085), R > 2R_rel (l.11095) | the conclusion is imported | **M3** |
| p.181-185 l.11118-11380 | conversion on injective lifted hulls, Laurent lift "read on the chosen lift", Bianchi identity on cubes (15.5) | local; the cube identity for U = zV is the one for U_p = eta_pV_p, eta closed | U2 |
| p.186 l.11388-11415 | covariance of the families | L3.2, L3.5 | U1 |
| **p.186 l.11419-11434** | extraction of F_i(1) | for liftable labels | **M1** |
| p.186-187 l.11435-11479, (15.7), (15.8) | affine Hessian on the lift, clover subtraction, "No periodic affine field is needed on the whole torus", wrapping test | as printed | U2 |
| **p.187 l.11480-11494, (15.9)** | the sum of the B_i at one root is a multiple of the metric: colour invariance, reflections, axis permutations | the labels in the sum are functions on Z^4 from an H-covariant family, although T is not invariant under H | **M1** |
| p.187-188 l.11500-11534 | atoms at every winding length; "Define this response on the cover even for a winding atom" | as printed; the response sum at a root is exact on the cover | U2 |
| p.188-189 l.11535-11587 | reset beta -> beta', final bounds | per plaquette and per path | U2 |
| p.189-190 l.11597-11645, section 15.2 | continuity at fixed period | not needed on T | T_* |

**Section 16-19**

| place | what is used there | on a rectangular twisted torus | code |
|---|---|---|---|
| p.190-191 l.11650-11735, (16.1), (16.2) | start: exact row identity, "on each label lift before evaluating a winding path on the torus" | finite matrix identities for the lift; two chords in each correction, so all terms vanish on every flat field | U2 |
| p.192-193 l.11746-11812 | regular terms, conversion, "Summed matching" of the short terms | conversion as in section 15; matching imported | U2, M3 |
| p.193 l.11826-11848 | flags of the start, energy of flagged sites, v_N = 0 | local; v_N = 0 for the unnormalized weight | U2 |
| p.194-196 l.11857-11999 | schedule; common period, divisible by 4 "for the reflection arguments" | schedule independent of the torus; reflections are not used here (s is a multiple of 4 anyway) | U3 |
| p.196-197 l.12000-12066, Lemma 16.2 | shooting | on the cubic untwisted torus of period s only | T_* |
| p.197 l.12067-12088 | bounds of the partition function; the lower bound uses links near 1 | not used. (It holds for tau = {34} with links near a flat field, and is false for {12,34}, section 6) | - |
| p.197-217, sections 17-19 | complex couplings, holomorphy, absolute sums at a fixed period | not needed on T | T_* |

### 3.6 Result of the audit

- **No place was found where the step needs a cubic or untwisted torus, apart from the ones that M1, M2, M3 deal with.** Three possible dangers are answered by the text itself: covariance under H is used for the rules on the cover and for the sum of the B_i at one root, not for a torus; the finite-period loop computation defines numbers of the infinite lattice; harmonic modes are never excluded or treated separately in a step, so their absence costs nothing.
- To test completeness I searched the lines 1985-12110 for torus, tori, period, harmonic, mesh, holonomy, winding, global, cubic, wrap, volume, Fourier, plane wave, zero mode, whole, per site, "each direction", "every site" (509 lines, many of them only because "tori" is part of "factorization" and "histories"), and the lines of the step (6825-11860) for every use of the flat field ("V = 1", "at flat", "at the identity", "zero value", A_flat; 34 lines). I looked at every hit. Each is in the table, or is a statement about kernels on Z^4, or is local.
- *Traps that I looked for.* (1) Group valued holonomies along winding loops, which on a twisted torus are defined up to a sign only: none enters a label as such; all long transports are adjoint, and a label with a winding support is defined by an integral over links of T of factors that are functions on T (Lemma 3.2). (2) Positivity: a step uses absolute values and a positive Gaussian covariance only (CYM p.213 l.13066-13067: "We use no assertion of zero-freeness of an interacting torus partition function"), so it does not matter that Z_1 has no classical minimum of cost zero. (3) A torus-wide normalization that is not in the list (U4): none found, by me and by ref24. (4) Uniformity of constants in the *ratios* of the sides: every constant is "independent of [...] the period" (p.39 l.2191-2196), and the proofs use the period only as in (U2), (U3).
- **Status.** Lemmas 3.1-3.7 and the reasons under M1-M3 are PROVED relative to the places quoted. That the table is complete, and that the printed proofs of (15.6), (15.7), (15.9), (12.14), (13.1) and Lemma 16.1 go through line by line with these changes, is a statement about 160 printed pages that I have read, not formalized. So **(TW) is ARGUED (relative to the printed proofs)**; my probability is in section 0. For the twist, as opposed to the shape of the torus, there is a second and independent argument in 3.7.

### 3.7 A second look at the twist: a larger group on the untwisted torus

CYM proves its theorems for every compact group with a simple Lie algebra and a faithful unitary representation (p.14 l.733-734). Groups with several components are included (p.71 l.4405, p.89 l.5574). This gives a check of the twist that does not depend on the table.

Let X_1 = i sigma_1 ⊗ 1, X_2 = i sigma_2 ⊗ 1, X_3 = 1 ⊗ i sigma_1, X_4 = 1 ⊗ i sigma_2 in U(4), and let Q be the group that they generate: 32 elements ±X_1^a X_2^b X_3^c X_4^d, the centre is ±1, all other elements have trace 0, and X_iX_jX_i^{-1}X_j^{-1} is -1 for {i,j} = {1,2}, {3,4} and 1 for the other pairs. Put

    G^ = { u ⊗ q : u in SU(2), q in Q }, a subgroup of U(8) .

It is compact, its Lie algebra is su(2), its identity component is G^_0 = SU(2) ⊗ 1, and its 16 components are labelled by Q/{±1} = Z_2^4. For a field g on links let g~ be its field of components.

**Lemma 3.8 (PROVED).** (a) CYM's cost for G^ is s(u ⊗ 1) = r(u)^2/2 on G^_0, and s = 1 (chord r = 2^{1/2}) on all other components.
(b) Let D = {3,4} or {1,2,3,4}. For V: links of T -> SU(2) let g_l = V_l ⊗ X_i on the links that cross the boundary in a direction i in D, and g_l = V_l ⊗ 1 on the others. Then g~ is flat, g_p = (eta_p V_p) ⊗ 1 with the standard cochain eta of tau = {34} resp. {12,34}, and the Wilson weight of G^ at g is the weight (1.1) at V.
(c) Let U be a field for G^ with flat U~. Then the predictor Q_b(U) lies in the component given by the transport of U~ from root to root. So a block step for G^ whose kernel is restricted to V_b Q_b(U)^{-1} in G^_0, and normalized, preserves the flatness and the holonomies of the field of components. On the fields of (b) it is the twisted SU(2) step of Lemma 3.3.
*Proof.* (a) s(u ⊗ q) = 1 - Re(tr u · tr q)/8, and tr q = ±4 or 0. For q = -1 write u ⊗ (-1) = (-u) ⊗ 1. (b) For a plaquette that crosses in one direction the factors X_i, X_i^{-1} cancel, for one that crosses in two directions they give the commutator. (c) On a patch D_y a gauge transformation with values in Q makes U~ trivial, so all transports lie in SU(2) ⊗ 1.
All frames of one minimizer are close to one group element (p.70-71 l.4360-4405), so they lie in one component; the root frame is 1; so they are the minimizers for SU(2). The axial fallback frames lie in SU(2) as well. For the bond, Q in another component has the objective 1 > delta_Q. Back in the original gauge, the component of Q_b is the transport. The coarse field has the components of Q_b. QED (Checked with 8 x 8 matrices: section 11, check 5.)

*What follows (ARGUED).* Put the factor prod_p 1{U~_p = 1} into the start, and the factors 1{V_bQ_b^{-1} in G^_0} into the block kernels. By (c) all twist classes on T, the trivial one included, are then sectors of **one** chain for the group G^ on the **untwisted** torus T, and the chain of (T,tau) is its restriction to one sector.
A plaquette with U~_p != 1 has the chord 2^{1/2} > t, and so has a noise variable outside G^_0. So these factors are equal to 1 wherever the default factor chi of (10.10) (p.115 l.7278) is not zero, and they can be absorbed into the large factors: 1{...} = chi + (1-chi) 1{...}. They are locally constant, gauge invariant, covariant, local, and take the values 0 and 1; of the large factors the proof uses the support, the smoothness and the bound 1. On regular links the restriction holds automatically, because a_e is small.
Hence on a cubic torus the printed proof for the group G^ contains the twisted chains. (The scalar is then that of the chain for G^, so the reference chain on T_* has to be run with G^ too.) V = 1 is an allowed output field there; so the printed normalizations E_i(1) = 0 and det A_flat can be kept, M1 and M2 are not needed, and all twist classes on T have the *same* scalar. All printed norms are suprema over all fields of G^, in all sectors: an estimate that needs the trivial bundle would be an error of CYM for the group G^ on its own tori.

In this formulation only the shape of the torus is left of (TW): four periods that are not equal. (The shape can be put into the group as well: `work_k/ref29/report.md`, F2; see section 12.) Here the points are (U3), the sum (15.9) (M1 (3)) and M3. CYM itself formulates the wrapping test with the "shortest period" (p.16 l.874, p.44 l.2464-2465).

---

## 4. Couplings and scalars: twisted boxes against one untwisted cube

### 4.1 The two chains

T_* = the cubic, periodic, untwisted torus of physical period s. On T_* the chain with the bare coupling beta_N is the printed one: it ends at beta_0^* = betabar (A8), its data x_m^* = (E_m^*/delta_m, K_m^*/w_m) have norm <= 1/4 at every level (A4), and by (P26), as in two_period (6.5),

    betabar + (3/4) b s_m <= beta_m^* <= betabar + (5/4) b s_m ,    s_m = log(1/a_m) .        (4.1)

Let (T,tau) be in TT(s). The chain on T starts with the same beta_N and uses (TW). Its data are beta_m, x_m = (E_m/delta_m, K_m/w_m), v_m. I compare T with T_*. No shooting is done on T.

*Constants.* c, C, C_J, C_L etc. do not depend on N, betabar, T. a_* = min_j a_in(j) > 0 is the exponent of the first plateau (P27), c_1 = a_*/120, c_2 = a_*/240, psi_m = 1/(a_m r_m), e_m = exp(-c_2 s psi_m), nu' = 1/100, C_3 = (2 betabar)^{nu'}.
As in two_period (6.1), psi_m/psi_{m-1} >= 2 if betabar >= 22; r_0 = (log betabar)^2 = lam^2, so by (1.4)

    s psi_0 = s/r_0 >= 4 lam^2 .        (4.2)

### 4.2 Short labels

Let thr_m = s/20 - 2a_m. A set of sites is **short** at level m if it lies in the image of a box of physical side <= thr_m. Short sets are liftable, and nonwrapping both on T (radius < s/10) and on T_*. Put ell_m = thr_m/(a_m(2r_m+1)) >= s psi_m/120 (s >= 80, r_m >= 3).

**Lemma 4.1 (PROVED).** (a) For a set X in the image of a box of physical side <= s/2 the cover number d_r(X) and the distances between its points are the same on T, on T_* and on Z^4.
(b) If X is not short at level m, on T or on T_*, then d_{r_m}(X) > ell_m.
(c) All constituents of a short output label at level m-1 are short at level m; the whole history of a short label is short.
*Proof.* This is two_period, Lemmas 1-3, for unequal periods. (a) Let the box be [0,D]^4 in lattice units, D <= n_i/2 for all i. The folding map f_i(t) = t on [0,D], 2D - t on [D,2D], 0 on [2D,n_i] is well defined on Z/n_i and changes by at most one when t does. (f_1,...,f_4) maps T into the box, is the identity on the box, does not increase the maximum distance and maps neighbours to neighbours or to one point. So it maps a cover of X with connected union to such a cover in Z^4; the other direction is the projection.
(b) k balls of radius r with connected union lift to a set in a box of side <= k(2r+1) - 1. If k <= ell_m this is < thr_m/a_m. (c) As (F2) with s/20 in the place of s/4. QED

For a family x of coefficients let sigma x be its short part. By (TW3) and Lemma 3.4 the short part of a family on T can be read as a family on T_*; I write it with the same letter. It satisfies the linear restrictions of the printed class on T_*: short labels are liftable and nonwrapping, so E_i(1) = 0 and the affine Hessian vanishes; the family is covariant under translations and H, because it consists of the values of a covariant rule on Z^4 (TW3). By Lemma 4.1 (a) and Lemma 3.4

    norm(sigma x_m)_{T_*} <= norm(x_m)_T <= 1 .        (4.3)

So sigma x_m is an admissible input of the printed step on T_* whenever its norm is < 1 (P23).
Put d_m = |beta_m - beta_m^*| and X_m = norm(sigma x_m - sigma x_m^*)_{T_*}.

### 4.3 One step

Let q_m = exp(-a_out ell_{m-1}) (the step m -> m-1), kin_m = C_J (t')^{-2} eps_step <= kap_m <= 1/2 the printed bound for the kinetic shift.

**Lemma 4.2 (PROVED relative to (TW), (C1), P1-P24, A11).** Let beta_m be in the band, norm(x_m) <= 1, X_m <= 1/4, d_m <= 1. Then

    d_{m-1} <= (1 + kap_m/rho_m) d_m + 2 kap_m X_m + 4 kin_m q_m ,      X_{m-1} <= X_m/2 + d_m/(4 rho_m) + 4 C_J q_m .        (4.4)

*Proof.* By (TW3) on T and by its printed counterpart on T_* (two_period, Lemma 4, whose table of 13 operations lists what each operation reads), the short part of the output is Phi(beta, sigma x, e), with one function Phi for T and T_*, e the kinetic shift of the step on the torus in question. Let
e = eps^T(beta_m, x_m), e^* = eps^*(beta_m^*, x_m^*), and let e_0 = eps^*(beta_m, sigma x_m), e_0^* = eps^*(beta_m^*, sigma x_m^*) be the shifts of the *printed* step on T_* for the short inputs. The inputs are admissible on T_*: norm(sigma x_m) <= 1/4 + X_m <= 1/2.

*Long labels.* By (15.9) a kinetic shift is the sum of B_i(u,u) over the nonwrapping labels at one root, u a fixed unit two-form. In e and e_0 the terms of the short labels are the same functions of the same data (Phi and the B_i of a short label do not contain e, two_period Lemma 4 (a)). All other labels have d_r > ell_{m-1} (Lemma 4.1 (b)); by (15.7), on T by (TW2) and on T_* as printed, they contribute at most kin_m q_m each time. So |e - e_0| <= 2 kin_m q_m and |e^* - e_0^*| <= 2 kin_m q_m.

*Lipschitz bounds, on T_* only.* On T_* the map (z, x) -> eps^*(z,x) is holomorphic and bounded by kap_m for norm(x) < 1, |z - B| < rho_m, and the output data are bounded by 1/4 there (P21). Between two inputs in the ball of radius 1/2 Cauchy's estimate gives the constants kap_m/(1/2) and (1/4)/(1/2) for x, kap_m/rho_m and 1/(4 rho_m) for the coupling. So |e_0 - e_0^*| <= 2 kap_m X_m + (kap_m/rho_m) d_m, and Phi(beta_m, sigma x_m, e_0) and Phi(beta_m^*, sigma x_m^*, e_0^*) differ by at most X_m/2 + d_m/(4 rho_m).

*Coupling.* beta_{m-1} - beta_{m-1}^* = beta_m - beta_m^* + e - e^*, because alpha_m is the same number (P5, M3). *Data.* For fixed (beta, x) the short output changes by at most C_J |e_1 - e_2|/kin_m when e_1 is replaced by e_2, |e_i| <= kin_m <= 1/2 (two_period, Lemma 5, with F5 of ref24: E' is affine in e, K' holomorphic for |e| < 1 and bounded by w'/4). This is again a statement about the one function Phi, used on T_*. It is applied twice, with |e - e_0|, |e^* - e_0^*| <= 2 kin_m q_m. QED

The twisted torus enters this proof only through the *real* bounds (15.6), (15.7), (15.9) for its own data, and through (TW3).

### 4.4 The recursion

Put S_m = d_m + X_m. *Start:* d_N = 0. X_N = 0, because the start (Lemma 16.1) computes the coefficients label by label on each lift, with no kinetic shift and no other quantity of the whole torus, so that the short labels have the same coefficients on T and T_*. v_N = 0 on both.
With kap_m <= 1/2, rho_m >= 2, 4C_{J_m} <= bh_m^{nu'}, a_out >= a_*, ell_{m-1} >= s psi_{m-1}/120, (4.4) gives

    S_{m-1} <= 2 S_m + 2 u_m ,    u_m = 4 C_{J_m} q_m <= bh_m^{nu'} exp(-c_1 s psi_{m-1}) <= C_3 e_{m-1} ;        (4.5)

the last step is two_period (6.2) and needs c_2 s/r_0 >= log 4. As e_j <= e_m 4^{-(j-m)} for j >= m, the solution is

    S_m <= 2 C_3 sum_{j=m}^{N-1} 2^{j-m} e_j <= 4 C_3 e_m .        (4.6)

*The hypotheses of Lemma 4.2 persist.* Suppose they and (4.6) hold at the levels N, ..., m. If

    16 C_3 exp(-c_2 s/r_0) <= 1 ,        (4.7)

then d_m, X_m <= 1/4; by (4.1) beta_m is in the band [bh_m/2, 2bh_m] (the distance of beta_m^* from its ends is at least betabar/2 - 1); norm(x_{m-1}) <= 1 by (TW2). So the next step may be made on T and (4.6) holds at level m-1. This proves by downward induction, for every N:

**Proposition 4.3 (PROVED relative to (TW), (C1), P1-P27, A1-A11).** If betabar is so large that s >= R_adm, all hulls of radius C_L r_{m-1} of the step have a physical diameter <= s/40, and (4.7) holds, then for every (T,tau) in TT(s) and every N the chain on T that starts with the bare coupling beta_N of T_* is admitted down to level 0, with norm(x_m) <= 1 at every level, and

    |beta_0^T - betabar| <= 4 C_3 exp(-c_2 s/r_0) .        (4.8)

*The conditions hold for large betabar.* As bh_j <= 2^j betabar and a_j <= 3^{-j}, r_j a_j <= r_0 = lam^2 for all j. So the numbers C_L r_{m-1} a_{m-1} are at most C lam^2 on the first plateau, with a constant that is fixed before betabar, and at most 1/J_m on the later ones, by the choice of the schedule (p.196 l.11990-11991).
R_adm is a threshold of the same form: the period errors need "only a fixed enlargement of the same bound", and on the first plateau one takes "a threshold above its finite supremum" (p.196 l.11987-11999). So R_adm and all hull diameters are O(lam^2), against s >= 4 lam^4. In (4.7), c_2 s/r_0 >= 4 c_2 lam^2 against log(16 C_3) = O(lam).

### 4.5 The scalars

**Proposition 4.4 (PROVED relative to the same).** Let n_T be the number of sites of T at level 0. Then, with K = max K_0,

    n_T |v_0^T - v_0^*| <= C_5 K^4 betabar^2 exp( - c_2 s/(2 r_0) ) ,        (4.9)

C_5 independent of betabar, N, T.
*Proof.* In (3.3) and its printed counterpart on T_* the terms are compared one by one, for the step m -> m-1:
- *block normalization:* |d/dbeta log Z_{beta kap_b}| <= 2 kap_b;
- *Gaussian normalization:* (3L^4+1)(3/2) log(2 pi/beta): the derivative is <= C L_m^4/bh_m <= C;
- *flat determinant:* l_inf on T; on T_* n_c^{-1} log det A_flat. By P12 and the proof of Lemma 3.7 the difference consists of chains with a cover number > ell_{m-1}: at most 2 C_L r^C e^{-c_L r} q_m;
- *constants of power -1:* the same number k_m, |k_m| <= C_L (1+r+Ups)^C, divided by beta_m or beta_m^*: difference <= |k_m| 4 d_m/bh_m^2;
- *the values F_i(1):* for short labels the same functions of (beta, sigma x). The labels that are not short contribute at most eps_step q_m to each of f^T(beta_m,x_m), f^*(beta_m, sigma x_m), f^*(beta_m^*, sigma x_m^*), f^*(beta_m^*, x_m^*), by (15.6) with the weight e^{a_out d_r}; on T this is (TW2). On T_*, f^* is holomorphic and bounded by eps_step on the complex ball ((E1) of two_period), so f^*(beta_m,sigma x_m) and f^*(beta_m^*,sigma x_m^*) differ by at most 2 eps_step X_m + (eps_step/rho_m) d_m.

All stage constants are <= bh_m^{nu'}. So |g_m^T - g_m^*| <= C_4 bh_m^{nu'} (S_m + q_m) <= C_4 (4C_3 + 1) bh_m^{nu'} e_{m-1}, with a pure number C_4; here q_m <= e_{m-1} and e_m <= e_{m-1}. By (3.3), v_0 = sum_{m=1}^N a_{m-1}^{-4} g_m, and n_T <= K^4 s^4. With j = m-1

    n_T |v_0^T - v_0^*| <= K^4 C_4 (4C_3+1) sum_{j >= 0} (s/a_j)^4 bh_{j+1}^{nu'} exp(-c_2 s psi_j) .        (4.10)

Put y = s psi_j, so s/a_j = y r_j. Use y^4 e^{-c_2 y/4} <= (16/(e c_2))^4 and r_j^4 bh_{j+1}^{nu'} e^{-c_2 y/4} <= C bh_{j+1} 4^{-2^j/4} <= C' betabar, because bh_{j+1} <= 2^{j+1} betabar, psi_j >= 2^j psi_0 and c_2 s psi_0 >= log 4. There remains sum_j e^{-c_2 s psi_j/2} <= 2 e^{-c_2 s/(2r_0)}. The powers of betabar are betabar · betabar^{nu'}. QED

*Remarks.* (1) (4.9) holds for the four boxes of the theorem with one and the same v_0^*. In R^± only the differences between the twisted boxes enter. (2) A solvable test of (4.9), the free field with one exact block step, is in section 11 (check 3): n_T times the difference of the scalars of a twisted box and of the untwisted cube with the same short side decays like e^{-1.1 s}, although the free energies per site of the two tori differ by powers of 1/s.

### 4.6 The powers of betabar

lam = log betabar, s = 4 ceil(lam^4), n = n_T <= K^4 s^4 = O(lam^{16}), r_0 = lam^2, varpi_0 = exp((log lam)^2). Every power of s, of lam and of varpi_0 is betabar^{o(1)}; varpi_0 is larger than every power of lam.

| error | where | bound | why it tends to 0 |
|---|---|---|---|
| coupling at level 0 | (4.8) | 4 (2 betabar)^{1/100} exp(-4 c_2 lam^2) | lam^2 against (1/100) lam |
| scalars | (4.9) | C betabar^2 exp(-2 c_2 lam^2) = C exp(2 lam - 2 c_2 lam^2) | same; c_2 does not depend on betabar |
| (9/2) n log(beta_0^T/beta_0^{T'}) | (8.2) | C n (coupling error)/betabar | same |
| regular terms at level 0 | (5.2) | C n varpi_0^3 betabar^{-1/2} | betabar^{-1/2+o(1)} |
| cubic terms, Jacobian | (5.12) | C s^{19} varpi_0^3 betabar^{-1/2} | betabar^{-1/2+o(1)} |
| Gaussian tail beyond t_0/5 | (5.12) | C n exp(-c varpi_0^2/s^2) | varpi_0^2/s^2 = exp(2 (log lam)^2 - 8 log lam - C) exceeds log n |
| fields with flags | (5.13) | exp(-varpi_0^{1/5} + 7 n lam), n lam = O(lam^{17}) | varpi_0^{1/5} = exp((log lam)^2/5) exceeds C lam^{17} once log lam > 85 + o(1) |
| second twist | (6.1) | the same | same |
| metric H in the Gaussian number | Lemma 7.2 | C/s = O(lam^{-4}) | **the largest error** |
| lattice sums against R_c(k;l) | Lemma 7.3 | o(1) as s -> infinity | dominated convergence |

*Which s is allowed?* The scalars ask for c_2 s/(2 r_0) - 2 lam -> infinity: every s = lam^p with p > 3 works, also s = K lam^3 with K large. From above only n lam = o(varpi_0^{1/5}) is needed, so every fixed power works. The bounds are uniform for s in 4Z with lam^{p_1} <= s <= lam^{p_2}, 3 < p_1 < p_2.
betabar_0 is astronomically large: with (5.13) as it stands log log betabar_0 > 85. With the stronger printed bound e^{-c_L varpi^2} for the forced terms (A3) the condition becomes 2 (log lam)^2 > 17 log lam + C. The theorem is qualitative in this respect.

---


## 5. The last integral

At level 0 the lattice spacing is 1. T = (Z/k_1 s) x (Z/k_2 s) x (Z/s)^2 with k_1, k_2 <= K, n = k_1 k_2 s^4 sites, 4n links. eta is the standard cochain. C, c denote positive constants that depend on K and on the first plateau only. Write beta_0 = beta_0^T; |beta_0 - betabar| <= 1 by (4.8).

### 5.1 The density and the two regions

By (TW2) the partition function (1.1) is Z_tau(T;beta_N) = int dV rho(V), dV product Haar measure on the 4n links, because every step preserves the integral (Lemma 3.3), and by A2, with U the lift of V,

    rho = exp( v_0 n - beta_0 A_clip(U) - sum_i 1_{G_i} I_i ) · sum over admissible families of prod K_alpha ,   I_i from { beta_0 C_3 r_3, beta_0 C_4 r_4, C_2 r_2, E_i } .        (5.1)

A site is flagged if it is incident to a plaquette with r(U_p) = r(eta_p V_p) > t_0.

**Lemma 5.1 (PROVED relative to (TW)).** (a) A_clip >= 0, and |sum_i 1_{G_i} I_i| <= delta_tot on all fields,

    delta_tot := C n ( beta_0 t_0^3 + beta_0 t_0^4 + Ups_0 t_0^2 + betabar^{-11/10} ) <= C' n varpi_0^3 betabar^{-1/2} .        (5.2)

(b) If no site is flagged, the family sum is 1 and A_clip is the unclipped base action A_base = (average over channels of) sum_p [ (c_d/2) r(U_p)^2 + (1/2) |(ell_U k(U))_p|^2 ].
(c) If at least one site is flagged, the family sum is at most e^{n w_0} - 1 in absolute value.
*Proof.* (a) On its indicator a term of C_3, C_4, C_2 has all curvatures bounded by t_0 in absolute value, and the coefficients, summed over all terms with one fixed plaquette, are bounded by C_J, C_J, Ups_0 (p.42 l.2367-2372). The E_i with one anchor add up to at most delta_0. (b) An admissible family covers the flags exactly, and each member has a non-empty flag set. If r(U_q) <= t_0 for all q, every selector m_p is 1 and every direct term is on its quadratic branch (p.45 l.2542-2557). (c) The families are finite sets of labels, so the sum over the non-empty ones is at most sum_{k>=1} (sum_alpha sup|K_alpha|)^k/k!, and sum_alpha sup|K_alpha| <= sum_x sum_{alpha: x in X_alpha} sup|K_alpha| <= n w_0. QED

Write Z_tau(T) = Z^nf + Z^f, the integrals over the fields without and with flags. By the lemma

    |Z^f| <= e^{v_0 n + delta_tot} ( e^{n w_0} - 1 ) <= 2 n w_0 e^{v_0 n + delta_tot} .        (5.3)

### 5.2 Fields with small plaquettes are close to one of four flat orbits

For tau = {34} and e = (e_1,e_2) in {±1}^2 let V^e be the field that is 1 on all links that do not cross the boundary, and on the links that cross in the direction mu equal to om_mu: om_1 = e_1, om_2 = e_2, om_3 = i sigma_1, om_4 = i sigma_2 (orthogonal imaginary unit quaternions). Then eta_p V^e_p = 1 for all p. Put c_K = 4(2K+1)(2K+5) + 1 (so c_4 = 469, c_8 = 1429).

**Lemma 5.2 (PROVED).** Let t > 0, c_K s^2 t <= 1/10 and r(eta_pV_p) <= t for all p.
(a) tau = {34}: there are e and a gauge transformation g such that every link of gV has a distance <= c_K s^2 t from V^e. For c_K K s^3 t < 1/4 the sign e is unique.
(b) tau = {12,34}: there is no such field V.
*Proof.* Work in the cell 0 <= x_i < n_i. *Axial gauge:* choose g such that the links in the direction 4 are 1 for x_4 < n_4 - 1; those in the direction 3 are 1 for x_3 < n_3 - 1, x_4 = 0; those in the direction 2 are 1 for x_2 < n_2 - 1, x_3 = x_4 = 0; those in the direction 1 are 1 for x_1 < n_1 - 1, x_2 = x_3 = x_4 = 0. These links form a tree. An inner link in the direction i is compared with the tree by moving it towards 0 in the directions j > i, one plaquette per step, all of them inner (eta_p = 1). There are fewer than (K+2)s steps, so

    |V_l - 1| <= (K+2) s t      for every inner link l.

*Crossing links.* Let h_i(x) be the link in the direction i at x_i = n_i - 1, as a function of the other three coordinates in the cell. Moving it by one step inside the cell in a direction j costs one plaquette, which is not a corner plaquette, and two inner links: at most t + 2(K+2)st <= (2K+5)st. Any two points are connected by fewer than (2K+1)s steps. So h_i(x) differs from h_i := h_i(0) by at most del_2 := (2K+1)(2K+5) s^2 t.
The plaquette at x_i = n_i - 1, x_j = n_j - 1 consists of four crossing links and gives

    |h_i h_j - eta_ij h_j h_i| <= t + 4 del_2 <= eps := c_K s^2 t <= 1/10 ,     eta_ij = -1 for {i,j} in tau, else 1.        (5.4)

*The directions 3 and 4.* Write h_i = a_i + b_i, a_i real, b_i imaginary, a_i^2 + |b_i|^2 = 1. For i, j = 3, 4

    |h_3h_4 + h_4h_3|^2 = 4 [ (a_3a_4 - b_3·b_4)^2 + |a_3b_4 + a_4b_3|^2 ] = 4 [ a_3^2 + a_4^2 - a_3^2a_4^2 + (b_3·b_4)^2 ] .        (5.5)

As a_3^2 + a_4^2 - a_3^2 a_4^2 >= max(a_3^2, a_4^2), (5.4) gives |a_3|, |a_4|, |b_3·b_4| <= eps/2. By a constant gauge transformation (it keeps the tree links equal to 1) let b_3/|b_3| = i sigma_1 and let i sigma_2 be the normalized part of b_4 orthogonal to b_3. Then |h_3 - i sigma_1| <= 0.51 eps. Put c = b_3·b_4/(|b_3||b_4|), |c| <= 0.505 eps. The difference h_4 - i sigma_2 has the real part a_4, the component |b_4|c along i sigma_1 and the component |b_4|(1-c^2)^{1/2} - 1 along i sigma_2;
these are at most 0.5 eps, 0.505 eps and 0.03 eps in absolute value, so |h_4 - i sigma_2| <= 0.75 eps.
*The directions 1 and 2, tau = {34}.* For i = 1, 2 and j = 3, 4: |h_ih_j - h_jh_i| = 2|b_i x b_j| <= eps. For unit vectors u, w with u·w = c one has |b x u|^2 + |b x w|^2 = 2|b|^2 - (b·u)^2 - (b·w)^2 >= (1-|c|)|b|^2. With |b_j|^2 >= 1 - eps^2/4: |b_i|^2 (1-|c|)(1-eps^2/4) <= 2 (eps/2)^2, so |b_i| <= 0.73 eps, and |h_i - e_i| <= 0.75 eps with e_i = sign a_i.
So all inner links are within (K+2)st and all crossing links within del_2 + 0.75 eps <= eps of V^e; (a) follows. *Uniqueness:* the trace of the holonomy of a closed straight line in the direction 1 is gauge invariant, equal to 2e_1 for V^e, and changes by at most 2·Ks·c_K s^2 t < 1/2 along the way; the same for the direction 2.
*(b)* For tau = {12,34} the estimates for h_1, h_2 against h_3, h_4 are the same, so |b_1|, |b_2| <= 0.073 and |a_1|, |a_2| >= 0.997. But (5.4) for {1,2} asks |h_1h_2 + h_2h_1| <= 1/10, while this number is >= 2(|a_1a_2| - |b_1||b_2|) >= 1.9. Contradiction. QED

With t = t_0 = betabar^{-1/2} varpi_0 the conditions hold for large betabar, because s is a power of log betabar.

### 5.3 The Coulomb slice at a flat field

Fix e. Functions xi: sites -> R^3 = su(2) and X: links -> R^3 carry the counting scalar products. A field near V^e is written e^{iX}V^e, that is e^{iX_l·sigma}V^e_l. Put

    (d_0 xi)(x,mu) = Ad(V^e_{x,mu}) xi(x+e_mu) - xi(x) ,   Delta_0 = d_0^* d_0 .        (5.6)

The three colours decouple. For the colour with (e_3,e_4) (section 1.2) the momenta are p_1 in 2 pi Z/n_1, p_2 in 2 pi Z/n_2, p_3 in 2 pi (Z+e_3/2)/s, p_4 in 2 pi (Z+e_4/2)/s, and Delta_0 is multiplication by |q|^2 = sum_mu 4 sin^2(p_mu/2), q_mu = e^{ip_mu} - 1. As (e_3,e_4) is not (0,0),

    Delta_0 >= 4 sin^2(pi/(2s)) >= 4/s^2 ,     norm(Delta_0^{-1} d_0^*) = norm(Delta_0^{-1/2}) <= s/2    on l^2.        (5.7)

The gauge transformation e^{i xi} maps e^{iY}V^e to e^{iX}V^e, X = Y - d_0 xi + N(Y,xi), with |N(Y,xi) - N(Y,xi')|_l <= C_0 (|Y|_l + |xi|_l + |xi'|_l) |xi - xi'|_l, N(Y,0) = 0; |xi|_l is the maximum over the two ends of l (Baker-Campbell-Hausdorff, small arguments).

**Lemma 5.3 (PROVED).** Let betabar be large. Every field V without flags on T, tau = {34}, is of the form g(e^{iX}V^e) with one e, a gauge transformation g, and

    d_0^* X = 0 ,     |X|_inf <= rho_0 := C s^5 t_0 .        (5.8)

If two pairs (g,X), (g',X') with |X|_inf, |X'|_inf <= rho_0 and d_0^*X = d_0^*X' = 0 give the same field for the same e, then g' = ±g and X' = X.
*Proof.* *Existence.* By Lemma 5.2, gV = e^{iY}V^e with |Y|_inf <= 1.1 c_K s^2 t_0, so norm_2(Y) <= (4n)^{1/2}|Y|_inf <= C s^4 t_0. Look for xi with xi = Theta(xi) := Delta_0^{-1}d_0^*(Y + N(Y,xi)); this is d_0^*X = 0. By (5.7) norm_2(Theta(0)) <= R/2 with R := C_1 s^5 t_0. On the ball norm_2(xi) <= R (then |xi|_inf <= R) Theta has the Lipschitz constant (s/2) C_0 (|Y|_inf + 2R) 8^{1/2} <= C s^6 t_0 <= 1/2, each site belonging to 8 links. So there is a fixed point in the ball, and |X|_inf <= |Y|_inf + 2R + C_0(|Y|_inf+2R)R <= rho_0.
*Uniqueness.* Let h = g'^{-1}g. Then h(x) e^{iX}V^e_l = e^{iX'}V^e_l h(x+e_mu), so |h(x) - V^e_l h(x+e_mu) V_l^{e,-1}| <= 2 rho_0 for all l. Write h = a + b, real and imaginary part. Going once around the torus in the direction 3, Ad(i sigma_1) reverses two components of b: each of them is <= rho_0 s in absolute value; the direction 4 with Ad(i sigma_2) gives the third one. So |b| <= 2 rho_0 s everywhere, |a| is close to 1, and a cannot change its sign along a link. So h = ± e^{i xi} with |xi|_inf <= 3 rho_0 s. Now X' = X - d_0 xi + N(X,xi), and d_0^* gives xi = Delta_0^{-1}d_0^*N(X,xi), norm_2(xi) <= (s/2) C_0 (rho_0 + 3 rho_0 s) 8^{1/2} norm_2(xi) <= C s^2 rho_0 norm_2(xi). As s^2 rho_0 = C s^7 t_0 -> 0, xi = 0. So h = ±1 and X' = X. QED

So for each e the map (g,X) -> g(e^{iX}V^e) from SU(2)^n x { X in ker d_0^* : |X|_inf <= rho_0 } onto its image is exactly two to one, the images for the four e are disjoint (by the traces of the holonomies in the directions 1 and 2, as in Lemma 5.2 (a), because K s rho_0 < 1/4), and together they contain all fields without flags.

**Lemma 5.4 (Jacobian; PROVED).** For |X|_inf <= rho_0 the Haar measure dV in these coordinates is (1/2) J(X) dg dX, dg normalized Haar measure on SU(2)^n, dX Lebesgue measure on ker d_0^* (dimension 9n), with

    J(0) = (2 pi^2)^{-3n} det(Delta_0)^{1/2} ,     |log( J(X)/J(0) )| <= C s n rho_0 .        (5.9)

*Proof.* By invariance of dV under g it is enough to compute at g = 1. The Haar density of SU(2) at 1 is 1/(2 pi^2) in the metric |X|. The differential is the linear map M_X(xi,Y) = D_X Y - D'_X xi on su(2)^n + ker d_0^*, where D_X is multiplication by the differential of the exponential map at X_l and (D'_X xi)(x,mu) = Ad(e^{iX}V^e) xi(x+e_mu) - xi(x). So J(X) = (2 pi^2)^{-4n + n} |det M_X|. M_0(xi,Y) = Y - d_0 xi; as ker d_0^* is orthogonal to the image of d_0, |det M_0| = det(d_0^*d_0)^{1/2}.
M_X = M_0 + P_X, where P_X is a sum over the 4n links of operators of rank <= 3 and norm <= C rho_0 (the components of the link l depend on Y_l and xi(x+e_mu) only). So the trace norm of M_0^{-1}P_X is at most norm(M_0^{-1}) C n rho_0 <= C s n rho_0, which is small, and |log det(1 + M_0^{-1}P_X)| <= 2 C s n rho_0. QED

**Lemma 5.5 (action; PROVED relative to A1).** Let H_0 be CYM's metric at level 0, d_1 the exterior derivative on links twisted by Ad(V^e), and Q = d_1^* H_0 d_1. For |X|_inf <= rho_0

    | A_base(e^{iX}V^e) - (1/2) <X,QX> | <= C n rho_0^3 ,     Q >= 4 c_J/s^2   on ker d_0^* .        (5.10)

*Proof.* U = e^{iX}V^e (lifted) has k(U_p) = (d_1X)_p + O(|X|^2) and r(U_p)^2 = |k(U_p)|^2 (1 + O(|k|^2)), because eta_pV^e_p = 1. The transports along a path of length l in ell_U differ from those of V^e by at most l |X|_inf, and the path sums of ell with a power of l are bounded by C_J (A1). So (ell_U k)_p = (ell_{V^e} d_1X)_p + O(|X|_inf^2). In each channel c_d + ell^*ell = H_0, and H intertwines the channels (p.40 l.2241-2247); on the flat field V^e the kernels act on each colour as signed periodizations (L3.6). This gives the first claim, with O(1) terms per plaquette.
On ker d_0^*, <X, d_1^*d_1X> = <X,(d_1^*d_1 + d_0d_0^*)X>, and the Hodge operator on one-forms over a flat field on Z^4 is the scalar operator Delta_0 on each component, >= 4/s^2. And H_0 >= c_J. QED

### 5.4 The value of the integral

**Proposition 5.6 (PROVED relative to (TW), (C1), P1-P27, A1-A11).** Let tau = {34} and

    G(T) := 2 [ (2 pi^2)^{-3} (2 pi/beta_0)^{9/2} ]^n det(Delta_0)^{1/2} det(Q | ker d_0^*)^{-1/2} .        (5.11)

Then Z_{34}(T;beta_N) = e^{v_0 n} G(T) (1 + zeta), with

    |zeta| <= C [ s^{19} varpi_0^3 betabar^{-1/2} + n exp(-c varpi_0^2/s^2) + exp( -varpi_0^{1/5} + 7 n lam ) ]  -> 0  for betabar -> infinity,        (5.12)

uniformly in N.
*Proof.* *Upper bound for Z^nf.* By Lemmas 5.1 (b), 5.3, 5.4, 5.5

    Z^nf <= e^{v_0n} e^{delta_tot} sum_e (1/2) J(0) e^{C s n rho_0 + C beta_0 n rho_0^3} int_{ker d_0^*} e^{-(beta_0/2)<X,QX>} dX = e^{v_0n} G(T) e^{O(zeta_1)} ,

because there are 4 values of e, 4/2 = 2, and det(Delta_0), det Q do not depend on e (Ad(±1) = 1). zeta_1 = delta_tot + s n rho_0 + beta_0 n rho_0^3 <= C s^{19} varpi_0^3 betabar^{-1/2}, by rho_0 = C s^5t_0 and n <= K^2 s^4.
*Lower bound.* If |X|_inf <= t_0/5, all plaquettes of e^{iX}V^e satisfy r(eta_pV_p) <= 4t_0/5: no flags. So Z^nf is at least the same expression with e^{-O(zeta_1)} and the Gaussian integral restricted to |X|_inf <= t_0/5. Under the normalized Gaussian measure each of the 12n components has a variance <= s^2/(4c_J beta_0), so the restriction costs a factor >= 1 - 24 n exp(-c beta_0 t_0^2/s^2) = 1 - 24 n exp(-c varpi_0^2/s^2).
*Fields with flags.* G(T) >= exp(-6 n lam) for large betabar: det(Delta_0) >= (4/s^2)^{3n}, Q <= 16 C_J, beta_0 <= betabar+1, so log G(T) >= -n [ (9/2) lam + 3 log s + C ]. With (5.3)

    |Z^f|/(e^{v_0n}G(T)) <= 2 n w_0 e^{delta_tot + 6 n lam} <= exp( -varpi_0^{1/5} + 7 n lam ) .        (5.13)

QED

*Remark.* Nothing was assumed about the sign of the forced terms; the density at level 0 is non-negative anyway, being a conditional integral of a positive weight.

---

## 6. The second twist

**Proposition 6.1 (PROVED relative to the same).** For the same sides, Z_{12,34}(T;beta_N)/Z_{34}(T;beta_N) -> 0 for betabar -> infinity, uniformly in N:

    | Z_1/Z_0 | <= exp( -varpi_0^{1/5} + 8 n lam ) .        (6.1)

*Proof.* For tau = {12,34} every field has a flag (Lemma 5.2 (b) with t = t_0). So by (5.3) |Z_1| <= 2 n w_0 e^{v_0^{(1)} n + delta_tot}, with the scalar v_0^{(1)} of the doubly twisted box. By (4.9), n|v_0^{(1)} - v_0^{(0)}| <= 1. With Proposition 5.6 and G(T) >= e^{-6 n lam} the claim follows. QED

The scalar of the doubly twisted box is defined by (3.3); this uses M2, because no flat field exists there. On the fine levels fields with small plaquettes do exist in the doubly twisted box: its classical minimum has plaquettes of order (a_m/s)^2, far below t_m. They become flags when a_m comes near to 1: at level 0 the minimum has plaquettes of order s^{-2} >> t_0. The step does not have to know this.

---


## 7. The Gaussian number

By (5.11), log det(Delta_0) and log det(Q | ker d_0^*) are sums over the three colours and the momenta p of T. For one colour and one momentum the links give C^4, ker d_0^* gives the orthogonal complement of q = (q_1,...,q_4), and Q(p) = (q ^ .)^* H_0(p) (q ^ .), H_0(p) a 6 x 6 matrix. Q(p) q = 0, so the determinant of Q(p) on q^perp is e_3(Q(p)), the third elementary symmetric function of its eigenvalues.

**Lemma 7.1 (PROVED relative to A1).** (a) With D(p) = e_3(Q(p))/|q(p)|^6

    (1/2) log det Delta_0 - (1/2) log det(Q | ker d_0^*) = sum_{colours} sum_p f(p) ,     f(p) = - log|q(p)|^2 - (1/2) log D(p) .        (7.1)

(b) c_J^3 <= D <= C_J^3, D = 1 if H_0 = 1. (c) For real p in [-pi,pi]^4, p != 0, and every multi-index alpha, |d^alpha log D(p)| <= C_alpha |p|^{1-|alpha|}, uniformly in N.
*Proof.* (a) (1/2) log|q|^2 - (1/2) log(|q|^6 D) = -log|q|^2 - (1/2) log D. (b) The map q ^ . from q^perp onto W = q ^ C^4 is |q| times an isometry, so e_3(Q) = |q|^6 det(P_W H_0 P_W | W), dim W = 3. (c) e_3(Q(p)) is a polynomial in the entries of H_0(p), q and conj q, of degree 6 in (q, conj q). H_0 is analytic in a strip of fixed width with bounds uniform in N (A1), H_0(0) = 1.
So n(p) := e_3(Q(p)) - |q(p)|^6 is smooth with uniform bounds and all its derivatives of order <= 6 vanish at p = 0: |d^alpha n| <= C|p|^{7-|alpha|} for |alpha| <= 7, and <= C <= C'|p|^{7-|alpha|} for larger |alpha|. As |d^alpha |q|^{-6}| <= C|p|^{-6-|alpha|}, the function R = D - 1 = n/|q|^6 satisfies |d^alpha R| <= C|p|^{1-|alpha|}. The derivatives of log(1+R) are sums of products of derivatives of R divided by powers of 1+R = D >= c_J^3. QED

For a function f of the momentum let, for integers k, l >= 1, with t = ks, L = ls,

    R_f(t;L) = 2 sum_{p in M(t,L)} f(p) - sum_{p in M(2t,L)} f(p) ,        (7.2)

M(t,L) = the set of momenta (with colour) of the torus with the sides (t,L,s,s).

**Lemma 7.2 (the metric does not matter; PROVED relative to A1).** For fixed k, l: |R_{log D}(ks;ls)| <= C(k,l)/s, uniformly in N.
*Proof.* Fix the colour and p' = (p_2,p_3,p_4); |p'| >= pi/s. Let u(p_1) = log D(p_1,p') and hat u(j) = (2 pi)^{-1} int_{-pi}^{pi} u(p_1) e^{i j p_1} dp_1. For the mesh (2 pi/t)Z mod 2 pi: sum u = t sum_{j in Z} hat u(tj). So

    2 sum_{mesh t} u - sum_{mesh 2t} u = 2t sum_j hat u(tj) - 2t sum_j hat u(2tj) = 2t sum_{j odd} hat u(tj) .        (7.3)

Six partial integrations and Lemma 7.1 (c) give |hat u(j)| <= C|j|^{-6} int (p_1^2 + |p'|^2)^{-5/2} dp_1 <= C'|j|^{-6}|p'|^{-4}. So (7.3) is <= C'' t^{-5}|p'|^{-4}. The points p' lie on shifted lattices with spacings 2 pi/(ls), 2 pi/s, 2 pi/s and |p'| >= pi/s; so sum_{p'} |p'|^{-4} <= C(l) s^4. Together <= C(k,l) s^{-1}. QED

**Lemma 7.3 (PROVED).** With f_1 = -log|q|^2: R_{f_1}(ks;ls) -> R_c(k;l) for s -> infinity, for all k, l >= 1.
*Proof.* For fixed p' let om > 0 with sinh^2(om/2) = sum_{j=2,3,4} sin^2(p_j/2). Then prod_{p_1 in mesh t} |q|^2 = prod (2 cosh om - 2 cos p_1) = e^{t om}(1 - e^{-t om})^2, so with x = e^{-t om} the sum (7.2) over p_1 is -4 log(1-x) + 2 log(1-x^2) = 2 log((1+x)/(1-x)). With P' = s p': t om -> k|P'| for fixed P'. Domination: sin^2(p/2) >= p^2/pi^2 and arsinh y >= 0.76 y for 0 <= y <= 3^{1/2} give om >= 0.48|p'|, so t om >= 0.48 k |P'| with |P'| >= pi, and sum_{P'} e^{-0.48k|P'|} is finite. QED

**By hand: Phi_c(4) <= 0.0075 (PROVED).** Let k = 4 and l = 4 or 8. In (1.5) |P| >= (|P_2| + |P_perp|)/2^{1/2}, so 4|P| >= 2·2^{1/2}(|P_2|+|P_perp|), and 2 log((1+x)/(1-x)) <= 4x/(1-x^2) <= 4.001 x, x = e^{-4|P|} <= e^{-4 pi}.
sum_{P_perp} e^{-2·2^{1/2}|P_perp|} <= 5.68e-4: the colours (0,1) and (1,0) have two points each with |P_perp| = pi, together 4 e^{-8.886} = 5.53e-4, the colour (1,1) has four with |P_perp| = 2^{1/2} pi, 1.39e-5, and the rest is below 1e-6.
sum_{P_2} is (1+y)/(1-y) with y = e^{-2^{1/2} pi} for l = 4 and y = e^{-pi/2^{1/2}} for l = 8, that is 1.024 and 1.244. So R_c(4;4) <= 2.33e-3, R_c(4;8) <= 2.83e-3, and Phi_c(4) = 2R_c(4;4) + R_c(4;8) <= 7.5e-3 < 0.0198. The numerical value is 3.28e-4.

**By hand: R_c(2;4) <= 0.105 (PROVED).** Now x = e^{-2|P|} <= e^{-2 pi} < 0.0019, 2 log((1+x)/(1-x)) <= 4.001 x, and |P| >= 0.9|P_perp| + 0.435|P_2|, because 0.9^2 + 0.435^2 < 1.
sum_{P_perp} e^{-1.8|P_perp|} <= 4e^{-1.8 pi} + 4e^{-1.8·2^{1/2} pi} + 4e-5 <= 0.01401 + 0.00135 + 0.00004 = 0.0154. P_2 runs through (pi/2)Z, so its sum is (1+y)/(1-y) <= 1.685 with y = e^{-0.435 pi} = 0.2550. The product 4.001 · 0.0154 · 1.685 is 0.1039. The numerical value is 0.0687.

**Decay in k (PROVED).** For k >= 2, with x = e^{-k|P|} <= e^{-(k-1) pi} e^{-|P|},

    4 e^{-k pi} <= R_c(k;2k) <= C_R k e^{-(k-1) pi} .        (7.5)

(The lower bound is one term with |P| = pi; the number of P_2 with |P_2| <= 1 is O(k).)

---


## 8. Conclusion

### 8.1 Proof of Theorem 1

*(a)* Let k, l >= 1 and take K_0 = {1, k, 2k, l}. Consider the boxes T_c = (ks,ls,s,s) and T_b = (2ks,ls,s,s), with tau = {34} and tau = {12,34}; n_b = 2 n_c. Let betabar be so large that Propositions 4.3, 4.4, 5.6, 6.1 apply. By Proposition 6.1 and (1.2), Z^±(T) = (1/2) Z_0(T)(1 + o(1)) for both signs. By Proposition 5.6 and (7.1)

    log Z^±(T) = v_0^T n_T + n_T c(beta_0^T) + sum_{p in M(T)} f(p) + o(1) ,    c(beta) = (9/2) log(2 pi/beta) - 3 log(2 pi^2) .        (8.1)

The factor 2 of the four orbits cancels against the 1/2 of the projection to a sector; no constant is left. So in R^±(kS;lS) = 2 log Z^±(T_c) - log Z^±(T_b)

    R^±(kS;lS;beta_N) = n_b (v_0^{T_c} - v_0^{T_b}) + (9/2) n_b log( beta_0^{T_b}/beta_0^{T_c} ) + R_{f_1}(ks;ls) - (1/2) R_{log D}(ks;ls) + o(1) .        (8.2)

The first term tends to 0 by (4.9), used for T_c and T_b with the same v_0^*; the second one by (4.8), since n_b e^{-c_2s/r_0} -> 0; the fourth one by Lemma 7.2; the third one tends to R_c(k;l) by Lemma 7.3. All bounds are uniform in N. This is (a) for R^±, and Phi_2^±(kS) = 2R^±(kS;kS) + R^±(kS;2kS).

*(b)* Phi_c(4) <= 0.0075 by hand, so by (a) there is betabar_0 with sup_N Phi_2^±(4S;beta_N) <= 0.0198 for betabar >= betabar_0. As R^±(4S;4S) >= 0, R^±(4S;8S) <= 0.0198 <= 0.164, and the criterion (iii) with n = 4S gives the gap >= 1/(4S) for all L_2 >= 8S. With S = s/a_N this is 1/(4S a_N) = 1/(4s) in units of 1/a_0. In the same way R_c(2;4) <= 0.105 by hand, so sup_N R^±(2S;4S;beta_N) <= 0.164 for betabar large, and the criterion (iii) with n = 2S gives the gap >= 1/(2S) for all L_2 >= 4S.

*(c)* Let n = k_0 S. By (a) and (7.5), for betabar >= betabar_0(k_0), y := Y^±(n;2n) <= R^±(n;2n) <= 2 R_c(k_0;2k_0) <= 2C_R k_0 e^{-(k_0-1) pi} <= 10^{-4} for k_0 large (criterion (i)). By (ii) every eigenvalue other than the largest is, for all L_2 >= 2n, at most (4y)^{1/n} times the largest one, and

    -log (4y)^{1/n} >= (1/S) [ (1 - 1/k_0) pi - log(8 C_R k_0)/k_0 ] >= (1-delta) pi/S

for k_0 >= k_0(delta). *Upper bound at L_2 = 2k_0S =: L.* Let e^{-gam/S} be the ratio of the second to the first eigenvalue in a sector and k' > k_0 an integer. As Y^±(k'S;L) <= Y^±(k_0S;L) e^{-gam (k'-k_0)}, and R/2 <= log(1+Y) <= Y <= R (the last one by (i)), we get e^{-gam(k'-k_0)} >= R^±(k'S;L)/(2R^±(k_0S;L)). By (a) with l = 2k_0 the right side is at least R_c(k';2k_0)/(8R_c(k_0;2k_0)) >= c(k_0) e^{-k' pi} for betabar >= betabar_0(k',k_0); the last step is one term of (1.5) with |P| = pi. So gam <= (k' pi + C(k_0))/(k'-k_0) <= (1+delta) pi for k' large. QED

### 8.2 The quantifiers, and the limit N -> infinity

- *Order.* First the schedule of CYM with its first plateau (independent of betabar); then delta, k_0, K_0; then betabar_0; then betabar >= betabar_0 and s = 4 ceil((log betabar)^4); then **every** N >= 0, the bare coupling beta_N(betabar); then every L_2 >= 2k_0S. betabar_0 exists by estimates with constants that CYM does not compute. No limit in N is taken anywhere.
- *N -> infinity.* The bounds are uniform in N, so nothing has to converge. On each lattice, connected correlations of bounded observables in the ground state of a sector decay like e^{-gap · time}; so every limit point for N -> infinity, on R x (circle of length >= 2k_0 s a_0) x (twisted torus of side s a_0), inherits the decay with the rate (1-delta) pi/(s a_0). I do not claim that the limit exists with twisted boundary conditions; CYM's convergence theorem (Part I, section 17-19) is for the periodic torus. With (TW3) and the method of section 4 the convergence of the couplings, of the short data and of the last integral should follow in the same way. (ARGUED, not needed.)
- *All small physical sizes.* betabar is a continuous parameter. Let Lambda be defined as usual from the running coupling betabar at the scale a_0. For betabar -> infinity the size l = s a_0 in units of 1/Lambda goes to 0 (log(1/(l Lambda)) is of the order of betabar), and every small value of l Lambda occurs: l Lambda is a left-continuous function of betabar that jumps only upwards and tends to 0. So the theorem says: *in the box R x (circle L_2) x (twisted torus of side l)^2 the gap in each of the two flux sectors is pi/l (1 + o(1)) for l -> 0, uniformly in the ultraviolet cutoff and, for the lower bound, in L_2 >= 2k_0 l.*
- *Which bare coupling?* beta_N is defined by the untwisted cube of period s. By (4.8) the twisted boxes end at couplings that differ from betabar by less than 4C_3 exp(-4c_2 (log betabar)^2). Shooting on another torus of the family, or with another period, would change nothing in the proof.

---


## 9. What is weak

### 9.1 Order of weakness

1. **(TW), by reading.** The lemmas of 3.1 and the modifications M1-M3 are short and can be checked. That nothing else is needed is my reading of p.36-197. The sensitive pages are: p.136 (M2); p.186-188 (M1: the sum of the affine Hessians at one root on a torus that is not invariant under H); p.145-148 (the exact component gas, which must not use a global trivial field); p.122-133 (gap and windows, where the period enters). An independent reader should start with these, about 25 pages. The argument of 3.7 covers the twist on cubic tori independently of the table; it does not cover unequal sides.
2. **(TW3), the local rule.** It is Lemma 4 of two_period.md for a larger class of tori. A quantity of the whole torus that I overlooked would do damage only if it does not come with the weight e^{a_out d_r}; ref24 looked for one as well and found none.
3. **Two estimates for complex data that are prose in CYM** ((E1), (E2) of two_period.md): used on T_*, in Lemma 4.2 (dependence of K' on eps_kin) and Proposition 4.4 (Lipschitz bound of the scalar).
4. **The order of the choices in the schedule.** c_2 = a_*/240 and the constants of the first plateau must not depend on betabar. CYM says so (p.194-196). If c_2 were a negative power of log betabar, a larger power in s would repair it; if it were an uncontrolled function of betabar, (4.9) would fail.
5. **The printed estimates themselves.** I did not check them. CYM is a very long recent text; my result is worth what (15.6), (15.7), (15.9), (10.24), (12.14), Lemma 14.1 and Theorem 9.1 are worth.
6. **betabar_0 is not explicit** and astronomically large (4.6). The theorem is qualitative.

### 9.2 Attempts to break the proof

| attack | answer |
|---|---|
| The four boxes have different scalars, times n = lam^{16} sites | (4.9): the difference is exp(-c lam^2); lam^2 beats every power of betabar = e^{lam} only because s/r_0 >= 4 lam^2, that is p > 3 |
| The scalar of the doubly twisted box is defined with a flat field that does not exist | M2, Lemma 3.7: l_inf is a number of the infinite lattice |
| Z_1 might be as large as Z_0 on a deep lattice, where the doubly twisted box has fields with tiny plaquettes | it is so at fine levels, but Z_1 = e^{v_0 n} (integral at level 0), and at level 0 every field is flagged; the exponentials of the scalars are equal up to e^{o(1)} |
| Constants per box (factor 4 of the orbits, stabilizer, sectors) | log 2 - log 2 = 0; otherwise R^± would keep a constant. The factor was checked against attack.md (E.4) and by its referee (exact calculation on one site, simulations) |
| A term (1/2) log betabar from zero modes | none: 9n transversal and 3n gauge directions, no harmonic modes, so all powers of beta_0 are proportional to n. (On the untwisted cube T_* there are harmonic modes; its last integral is never used) |
| The unflagged region might contain fields far from the flat ones, e.g. windings | Lemma 5.2, for plaquettes <= t_0 on a lattice with s^2 t_0 << 1. This is where s = power of log betabar is needed from above; at finer levels the claim would be false |
| The metric H_0 is not 1, so the number is not the one of the Wilson action | Lemma 7.2: O(1/s); check 2 |
| The metric depends on N | only the bounds (A1) are used, uniform in N |
| The bare coupling is tuned on a torus with a different topology | the tuning defines a number; Proposition 4.3 shows that the twisted boxes, started with this number, stay in the band |
| Sizes: is "short" compatible with 4 unequal sides? | short = s/20 with the shortest side s; Lemma 4.1 for unequal periods |
| Does the proof use a coupling of order one? | no: beta_m >= betabar/2 at every level |

### 9.3 What does not work (for the record)

- *Deducing (TW) from the printed theorem as a black box.* The twisted box is the quotient of an untwisted torus with short sides 2s by a group of four twisted translations. The densities of the invariant fields are not marginals of the density on the cover: suprema are inherited, integrals are not. So the printed theorem on the double cover does not give the step on the quotient; one needs the proof.
- *Shooting on the twisted boxes.* It would need the continuity statement 15.2 on them, and then the comparison of four different bare couplings. Shooting once on the printed torus avoids both.
- *Avoiding Z_1.* Z^+ >= Z_0/2 and Z^± <= Z_0 follow from positivity, but the box number of a sector needs log Z^± up to o(1), so one needs Z_1/Z_0 -> 0; I knew no way to see this without a second chain. The referee found one (section 12), so the boxes without a flat field are not needed in (TW).
- *Using errors relative to e^{C n_m} at deep levels.* The bounds of the partition function p.197 lose e^{C_m n_m} and are useless for m > 0; at level 0 the loss e^{C n lam} is affordable because w_0 is smaller.

### 9.4 Not claimed

Explicit betabar_0; the order of the two sectors, or the gap of the whole theory (the splitting of the two lowest levels at fixed physical size is exponentially small in 1/g^2 and is not controlled by these bounds); the existence of the continuum limit with twisted boundary conditions; any size l that is not small against 1/Lambda; four long directions.

*Credit.* For a short side that is fixed in lattice units the gap of pure SU(2) theory in this geometry, in infinite volume, is a theorem of T. Misumi (arXiv:2612.00849); see attack.md, Appendix E, remark (5).

---

## 10. Optional: a heavy gluino (ARGUED)

One adjoint Majorana gluino with a bare mass M (in units of the lattice spacing a_N) in [bh_N^{0.3}, infinity], antiperiodic in the directions 1, 2 and periodic in 3, 4. Claim: Theorem 1 holds uniformly in M (with a coupling beta_N(M) from the shooting for the modified start on T_*). I give the reasons; nobody has written the modified start out.

- *The weight.* -log Pf[C(D_W+M)] = const |Lambda_N| + P(U), P a sum over closed walks of k >= 4 steps with coefficients (M+4)^{-k} times spin factor and adjoint character. For M >= bh_N^{0.3} the number of walks 8^k is beaten, and the terms rooted at one site add up to O(M^{-4}) = O(bh_N^{-1.2}), below the cap delta_N = bh_N^{-1.1}, with any support exponent. (This needs an exponent x in M >= bh^x with 4x > 1.1.)
- *The class (7.4).* Each closed walk gives a gauge invariant function of Ad U on its support: constants go to the scalar, the affine Hessians of short walks (order M^{-4}) go by the clover subtraction (15.7)-(15.9) into a shift eps_P = O(bh_N^{-1.2}) of the coupling, the rest is a regular family of norm O(bh_N^{-1.2}); on flagged fields the same bound, and the corrections attach to flags as in Lemma 16.1.
- *Boundary conditions.* They are seen by winding walks only, of total size (8/(M+4))^{S}. By M1 covariance under H is needed for liftable labels only, so the mixed conditions are allowed on the twisted boxes; on T_* take the gluino antiperiodic in all directions.
- *The rest.* Short labels are the same on all tori, so S_N = 0 and |v_N^T - v_N^*| is exponentially small in S; sections 4-8 do not change. The number f_z of attack.md (E.4) is part of the scalar here.
- *Missing:* the modified Lemma 16.1 with its constants, uniformly in M, and Lemma 16.2 for it. This is the hypothesis (NS) of two_period.md in its easiest range (single walks are summable, ref24 F3).

---

## 11. Checks (floating point, no proofs)

All in `scripts/`, plain python or C, a few seconds each.

1. `rG.py`, `phiG.py` (two independent programs): the table in 1.2; Phi^G(4s;s) for H = 1: 6.242e-4, 3.886e-4, 3.540e-4, 3.424e-4, 3.316e-4 for s = 4, 8, 12, 16, 32, limit 3.27993e-4.
2. `gauss.c`, mode 0: the Gaussian box number (k = 4) with the exact quadratic form after N block steps (block averages with L = 3, noise kap = 1, H determined by the recursion m^{(n+1)}(p) = 1/kap + sum over aliases). s = 4, 6, 8, 10, 12, 16: 3.539e-4, 3.393e-4, 3.343e-4, 3.320e-4, 3.308e-4, 3.296e-4 for N = 1; s = 4, 6: 3.307e-4, 3.292e-4 for N = 2. So the metric changes the number by O(1/s) or less, as in Lemma 7.2, and improves it.
3. `gauss.c`, mode 1: the claim on the scalars in the solvable model (free field, one exact block step). n_b (v(twisted 4s) - v(twisted 8s)) = 3.2e-4, 3.9e-6, 5.6e-8 for s = 2, 3, 4. Against the untwisted cube of side s (this is T_* of section 4), n_b (v(twisted 8s) - v(cube s)) = -126, -47.2, -16.5, -5.58, -0.604, -6.30e-2, -6.40e-3, -6.4e-4 for s = 3, 4, 5, 6, 8, 10, 12, 14: exponential decay, about e^{-1.1 s}, although the free energies per site of the two tori differ by powers of 1/s. (n_b = 64 s^4. With the cube of side 2s the numbers are seven times smaller.) This is the mechanism of (4.9).
4. `twist.py`: the quaternion identities (5.5) and |h_1h_3 - h_3h_1| = 2|b_1 x b_3| (2.7e-15); the four fields V^e are flat; the blocked sign cochain is in the class tau (no mismatch, also for the double twist); Lemma 5.2 in four random examples, with a large margin.
5. `ghat.py`: Lemma 3.8: Q has 32 elements, two of them with trace not 0; the commutators; s(g_p) = r(eta_p V_p)^2/2 on a 3 x 2 x 2 x 2 torus with random V for both twists (4e-16).
6. `where.py`, `page.py`, `phrases*.txt`: page and line of the quotations.

## 12. Additions of the referee (`work_k/ref29/report.md`)

**Part (d) of Theorem 1 (PROVED relative to the same).** By (1.3) and Y = Y^±, R(t) = 2 log(1+Y(t)) - log(1+Y(2t)). So

    log(1+Y(t)) = sum_{j<J} 2^{-j-1} R(2^j t) + 2^{-J} log(1+Y(2^J t)),

and the last term lies between 0 and 2^{-J} log(1+Y(t)). By part (a) every R converges, uniformly in N. J -> infinity gives log(1+Y(kS;lS)) -> sum_{j>=0} 2^{-j-1} R_c(2^jk;l) = -2 sum_P log(1-e^{-k|P|}). For the last step put x = e^{-k|P|} and b_j = 2^{-j} log(1-x^{2^j}); as 2 log((1+x)/(1-x)) = 2 log(1-x^2) - 4 log(1-x), the sum over j is 2 sum_j (b_{j+1}-b_j) = -2b_0. So all power sums sum_j x_j^k, k = 1, 2, ..., of the numbers x_j = (lam_j/lam_1)^S, j >= 2, converge to those of the Fock space. The finite measures sum_j x_j delta_{x_j} on [0,1] have convergent moments, so they converge weakly, and so do the atoms with their multiplicities. Uniformity in N: apply this to an arbitrary sequence (betabar_i,N_i) with betabar_i -> infinity. The lowest |P| in (1.5) is pi, for the colours (0,1) and (1,0), with two momenta and two polarizations each: 8 states. The next level is min(2^{1/2},(1+4/l^2)^{1/2}) pi. QED

**Z_1/Z_0 -> 0 without a second chain (PROVED relative to the same, tau = {34} only).** L_2 = lS is fixed. Let x_i be the eigenvalues of T(L_2) in both sectors divided by the largest one, p(t) = sum_i x_i^t, R_0(t) = 2 log p(t) - log p(2t). By (8.1) without the projection R_0(kS) -> log 2 + R_c(k;l), so log p(kS) <= R_0(kS) is bounded. Let W(x_1) be half of the trace of the product of the level-0 links along the closed line in the direction 2 through (x_1,0,0,0). The N block kernels are Markov kernels with independent noise at different places and with a total range w = O((log betabar)^2) << s. So for |x_1-x_1'| > 2w the conditional expectation of W(x_1)W(x_1') given the fine field U is F_{x_1}(U)F_{x_1'}(U), where F_{x_1} depends on U in a slab of width 2w around x_1 only, |F| <= 1, and F changes its sign under C_2. Take L_1 = 2a, a = kS/2. Fields with flags have the probability o(1), and without flags W(x_1) = e_2 + O(s^3t_0) for all x_1 with one sign e_2. So <F_0F_a> >= 1 - eps with eps -> 0, uniformly in N.
Let m = 2w/a_N be the width of a slab and X the operator with the kernel of T^m with F_0 inserted, divided by lam_1^m. Then ||X|| <= 1, C_2XC_2 = -X, so its matrix elements X_ij vanish unless i, j belong to different sectors, and with b = a - m, q = p(2a), q' = p(2b) the Schwarz inequality gives sum_ij x_i^bx_j^b|X_ij|^2 >= (1-eps) q. As sum_j|X_ij|^2 <= 1, sum_i|X_ij|^2 <= 1 and 2xy = x^2+y^2-(x-y)^2, the numbers sum_i x_i^{2b}(1-sum_j|X_ij|^2) and sum_ij|X_ij|^2(x_i^b-x_j^b)^2 are at most 2Delta, Delta := q' - (1-eps) q. Hence |sum_{i in +} x_i^{2b} - sum_{j in -} x_j^{2b}| <= 2Delta + 2(Delta q')^{1/2} and |Z_1(2a)|/Z_0(2a) <= [3Delta + 2(Delta q')^{1/2}]/q. As log p is convex and decreasing, 0 <= log q' - log q <= (2m/(2b-S)) log p(S) = O(w/s) for k >= 2, so Delta/q -> 0. QED (The case k = l = 1 follows from the moment argument above.)

**All boxes as sectors of one chain (group identities PROVED, the rest ARGUED).** Let Pi = Z_M x Z_M permute M^2 sheets and G_K = {block matrices with the blocks u_i ⊗ q at (i,pi^{-1}i)}, pi in Pi, u_i in SU(2), q in {±1,±i sigma_1,±i sigma_2,±i sigma_3}. A G_K field on the cubic untwisted torus T_* whose field of components is flat with the holonomies (M/k,M/l,i sigma_1,i sigma_2) is the same thing as M^2/(kl) disjoint SU(2) fields with flux {34} on the torus with the sides (ks,ls,s,s). So all boxes that are compared here are sectors of one chain on T_*, with one scalar and one coupling, and rectangular tori, the modifications M1-M3 and section 4 are not needed. The price is that CYM has to be read for the group G_K, whose Lie algebra su(2)^K is not simple. The three facts for which CYM uses simplicity hold for G_K (`work_k/ref29/report.md`, F2 (d)). The referee gives 0.95 for the statement that at least one of the two ways works.

