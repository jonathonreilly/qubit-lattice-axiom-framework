# Two periods at one bare coupling

24 December 2026. Written for the audit `work_k/tc/report.md` (section 5, item R1). Everything is on paper; no numerical statement is used in a proof.

Sources.
CYM = `work_k/lit/src/ymg_informal/main.txt` ("Continuum Yang-Mills theory", 15 Nov 2026), quoted as page and line of the text file.
NOTE = `work_k/canli/src/two-cutoffs_TWO_CUTOFFS.md`. AUDIT = `work_k/tc/report.md`. LEAN = `_releases/OpenAI-YM-20261104/lean/YM` (definitions also in `_releases/OpenAI-YM-20261028/YM`).

Marks. PROVED = proved here relative to the printed inputs of section 3 (which I did not check). CITED = printed in the source. ARGUED = I give the reason, but a step is not written out or not printed. GUESS = no proof.

**Corrections after the referee report `work_k/ref24/report.md` (they replace the wording below).**
- Theorem 1: "with the schedule of CYM section 16.1" means: with a schedule as in CYM Theorem 19.1 (section 16.1 with the additional gates of section 19), with 4C_{J_m} and C_{L_m} <= bh_m^{nu'}, L_m^4 <= bh_m, kap_m <= 1/2 and rho_m >= 2.
- Section 0, item 1: "all data that fit into both tori" means: the couplings and all data whose complete support lies in a box of the physical side R/20 - 2.
- Theorem 2: the two chains lie in the class (7.4) with ||x_K|| <= 1/4 and the same step maps on both tori, and one of them is admitted from the level K to the level 0 with |beta_0 - betabar| <= 1. R_1 and C then depend also on C'.
- Theorem 3: c is given by the same formula, where a_* and betabar depend on M_0. (The gap in 8.3 (a), (b) that the referee found, F1 and F2, is closed in his report.)

---

## 0. Result in short

1. **The lemma holds, relative to CYM sections 7-19** (Theorem 1). For periods R' >= R >= R_1 and one bare coupling the couplings and all data that fit into both tori agree at level 0 up to C e^{-2cR}, and 16 R^4 |v_0(R) - v_0(R')| <= C e^{-cR}. c, C, R_1 depend on betabar and on the schedule, not on the depth N, not on R, R'. One may take c = a_*/(480 (log betabar)^2), a_* the smallest support exponent of the schedule.
2. **Where the difference of the two tori comes from.** Not from the periodized kernels: they are truncated or given label by label, and on a label that does not feel the period they are the same function on both tori. The *only* torus-dependent numbers of one step are two sums over all labels at one root: the kinetic shift eps_kin of (15.9) and the scalar. Labels of size of order R enter these sums with the printed weight e^{a_out d_r(X)}, and this gives the error

       u_m <= C bh_m^{nu'} exp( - c_1 R / (a_{m-1} r_{m-1}) )        for the step m -> m-1.

   (AUDIT section 5 has a_m r_m in the exponent. The right unit is the coarse one, a_{m-1} r_{m-1}. At the last step this is R/r_0, so the final answer is the same.)
3. **The recursion needs neither the contraction nor the convergence of sum kap_m/rho_m.** u_m grows so fast towards level 0 that a factor 2 per step is harmless.
4. **What is used beyond the displayed formulas.** (C1): all choices of the construction (paths, ties, roots, orders, lifts) are made once on the infinite lattice and used on every torus. This is how CYM describes them, but CYM states it for the comparison of two periods only in Part VII (p.930). And two estimates that CYM states in prose, not in a display (section 11).
5. **With a heavy Majorana fermion** (section 9) only the start of the recursion changes. The lemma then needs one more input that is not printed, the "new start" lemma of AUDIT section 8.
6. My probabilities: lemma right 96-97 %; this proof complete relative to the printed inputs 90 %.

---

## 1. Notation

| symbol | meaning |
|---|---|
| a_m, L_m, s_m | spacings a_0 = 1, a_{m-1} = L_m a_m, L_m odd >= 3; s_m = log(1/a_m) |
| bh_m, b | reference coupling bh_m = betabar + b s_m, b = 11 C_A/(24 pi^2) (CYM p.195 l.11925-11934) |
| r_m, varpi_m, t_m | r_m = (log bh_m)^2, varpi_m = exp((log log bh_m)^2), t_m = bh_m^{-1/2} varpi_m (p.195 l.11938-11939). In the step m -> m-1 the cover radius of the output is r = r_{m-1}, in native units of level m-1 |
| delta_m, w_m | caps bh_m^{-11/10}, exp(-varpi_m^{1/5}); delta', w', t' belong to level m-1 |
| rho_m | c_* bh_m^{1-eps}, radius of the complex discs for the coupling (called r_m in Theorem 17.4) |
| kap_m | bh_m^{-1/10+nu}, cap for the kinetic shift (called a_m in Theorem 17.4); eps, nu <= 1/50 |
| kap_b | the block noise constant (called kappa in CYM) |
| T_R | torus of physical period R; at level m it has (R/a_m)^4 sites |
| x_m | (E_m/delta_m, K_m/w_m), with the maximum of the regular norm (p.44 l.2488-2505) and the hit norm (p.45 l.2522-2529) |
| d_r(X) | cover number of a support X (p.44 l.2461) |
| psi_m | 1/(a_m r_m) |
| c_1, c_2, eta_m | c_1 = a_*/120, c_2 = c_1/2, eta_m = exp(-c_2 R psi_m), a_* = min_j a_in(j) > 0; every output exponent a_out is > a_in >= a_* |

A *chain* on T_R: start with the unnormalized Wilson weight e^{-beta_N A_W} at level N (Lemma 16.1), apply the steps m = N, ..., 1. Data at level m: v_m^R, beta_m^R, x_m^R. The density at level m is (7.4),

    rho_m = exp( v_m |Lambda_m| - beta_m A_clip - sum_i 1_{G_{X_i}} I_i ) * sum over admissible families of prod K_alpha .        (1.1)

At V = 1 every plaquette is trivial, no flag occurs, A_clip = 0, the C_3, C_4, C_2 terms vanish and E_i(1) = 0. So

    v_m^R = |Lambda_m|^{-1} log rho_m^R(1) .        (1.2)

The scalar is therefore a number attached to the density itself and not to the way it is written. PROVED (from (7.4) and E_i(1) = 0, p.44 l.2508).

**Convention (C1), "one rule on the cover".** All discrete choices of the construction - path representatives and tie rules, roots, enumeration orders, supports and halos, hulls, smooth extensions, Laurent lifts, symmetry averages - are fixed once for labels of the infinite lattice, covariantly under translations and the signed permutations H, and are used on every torus. For labels that wrap around the torus any admissible choice is allowed. The schedule (blocks, smoothing indices, thresholds, caps, profiles, kernels) is one and the same for all periods; it is built from betabar, not from the actual end coupling.

---

## 2. Statement

**Theorem 1 (two periods at one bare coupling; PROVED relative to section 3 and (C1)).**
Let G be compact and simple, with the schedule of CYM section 16.1. There are R_1, c, C, depending on betabar and the schedule only, such that the following holds for all N >= 0 and all integers R' >= R >= R_1 divisible by 4.
Let beta_N be a bare coupling for which the chain on *one* of the two tori T_R, T_{R'} is admitted down to level 0 and ends at beta_0 with |beta_0 - betabar| <= 1. Then the chain on the other torus, started with the same beta_N, is admitted down to level 0, and for 0 <= m <= N

 (i)  |beta_m^R - beta_m^{R'}| + || x_m^R - x_m^{R'} ||_short <= C exp( - c_2 R/(a_m r_m) ),   at level 0:  <= C e^{-2cR};

 (ii)  16 R^4 | v_0^R - v_0^{R'} | <= C e^{-cR} .

Here || . ||_short is the full normalized norm (exponent a_in, all derivatives, sum over all labels at a site) restricted to *short* labels: labels whose complete support, with all paths and all data they read, lies in a box of physical side <= R/20 - 2a_m. The coefficients of short labels on the two tori are compared as functions of the field on that box. The prescribed arrays (metric, r_3, r_4, loop array r_2, alpha_m) are equal on both tori, not only close.

**Theorem 2 (other starts; PROVED relative to the same inputs).** The same holds for two chains that start at a level K <= N from data with |beta_K^R - beta_K^{R'}| + ||x_K^R - x_K^{R'}||_short <= C' eta_K and |v_K^R - v_K^{R'}| <= C' eta_K, C' independent of K; only C changes.

**What the note needs** (details in 8.3).

| place in NOTE | what is used | here |
|---|---|---|
| Lemma 5 at period 2M (l.82-87) | bare coupling fixed at period M; at period 2M both depths end at h + O(e^{-cM}) | Theorem 1 (i), m = 0, R' = 2R, chain on T_M admitted |
| section 5 (l.89-93) | \|16 M^4 (v_0(M) - v_0(2M))\| <= e^{-cM}, for each depth, also for the chain rewritten at level m_1 | Theorem 1 (ii); Theorem 2 with K = m_1, and (1.2) |
| Lemma 3 (l.62-64) | at one bare coupling the end coupling converges for R' = kR, k -> infinity, with error e^{-cR} | Theorem 1 (i) for all R' >= R, uniformly in R' |

The box number is D = 16 log Z(R) - log Z(2R) with Z(R) = e^{R^4 v_0^R} Zhat(R), so D = 16 R^4 (v_0^R - v_0^{2R}) + 16 log Zhat(R) - log Zhat(2R). Theorem 1 (ii) removes the first term.

*What the theorem does not say.* Nothing about labels of size > R/20. On the two tori they are different objects, and in the normalized norm they are not small. The note never compares densities on two different tori, so this is enough.

---

## 3. Printed inputs

### 3.1 The three questions about the text

*How do kernels on the torus arise from kernels on the infinite lattice?* CITED. "The translation kernels are first constructed without a period; every periodized path-dependent kernel retains its lifted path and true length in all bounds" (p.48 l.2734-2736). F_per(x,y) = sum_{gamma} F(x, y+gamma), and periodization commutes with adjoints and products (Lemma 8.2, p.50-51 l.2884-2901). "Coefficient arrays and their paths are defined on the lattice cover and then periodized" (p.75 l.4719-4722). In the block integral the kernels l, M, N are cut at lifted length r/10^5 before they are multiplied (p.114 l.7131-7138), and the covariance is built from windows of radius r/20 (p.124 l.7864-7881).

*Which printed estimates compare or bound wrapping and non-wrapping labels?* CITED.
(a) Every norm carries e^{a d_r(X)}, X the complete image on the torus (p.44 l.2461-2468, l.2492-2505; p.45 l.2523-2529). This bounds large labels, wrapping or not.
(b) The normalization (zero affine Hessian) is imposed on nonwrapping labels only: support within a tenth of the period from the anchor (p.44 l.2463-2465, l.2508-2511; p.187 l.11469-11479).
(c) Two tori, or a torus and the infinite lattice, are compared in Part I only for prescribed kernels: loop kernel at finite period against its limit, <= C_L Ups e^{-c_L R} per coarse site (p.43 l.2424-2430; p.76 l.4794-4796; Lemma 9.3 p.93 l.5828), and the short translation kernels of section 14: the period satisfies R > 2 R_rel, and "The inequality prevents distinct cover displacements from having the same torus representative, so the cover and torus coefficients agree" (p.180 l.11094-11098).
(d) Part VII states the rule for two periods, p.930 l.54680-54685: "For a label confined to a lifted box much smaller than the period, use the same local rule when comparing periods, provided the input expansions obey that rule. [...] Terms with larger or winding supports remain in the expansion."
(e) LEAN has one step on two tori at the same coupling: equal local output where no flag occurs (`RGComparison01/Ciudad.lean:86` with `Trio/Card.lean:27`).
There is no iteration over steps, no comparison at two different couplings, and nothing about the scalar. "The per-site scalar v' retains the actual normalization; the theorem makes no thermodynamic or large-volume assertion about it" (p.47 l.2662).

*How is the scalar produced?* CITED. In one step it collects (11.3), the constants of coupling power r = -1 (p.169 l.10477-10480), and the values F_i(1) of the regular terms (p.186 l.11419-11434): "Together with (11.3), (11.4), and the earlier scalar and r = -1 contributions, this preserves the exact field-independent normalization."

### 3.2 List of inputs (all CITED)

Constants C_J, C_L, c_L are uniform in the coupling band, the period and the depth (p.39 l.2190-2198).

| no. | input | place |
|---|---|---|
| P1 | paths are "specified on the lattice cover, including when their data will be used on a torus. They are evaluated periodically, but their labels and coefficient bounds retain their lifted path lengths" | p.36 l.2028-2030 |
| P2 | block kernel Z_{beta kap_b}^{-\|E'\|} exp[-beta kap_b sum_b s(V_b Q_b^{-1})] dV with the *current* beta; Q_b reads patches of side (2J+6)L; total mass one | p.37-38 l.2042-2109 |
| P3 | trees and tags are independent for different blocks, sites, bonds, with one covariant law | p.37 l.2092-2094, p.38 l.2113-2119, p.134 l.8448 |
| P4 | thresholds, hard tests, blocks, profiles, path data are fixed by the reference sequence, before period and bare coupling | p.33-34 l.1886-1892; p.39 l.2168; p.194-196 l.11857-11999; p.340 l.20707-20711 |
| P5 | all kernels of the step are "independent of beta and translation invariant on the universal lattice"; loop array and alpha are defined by the *period limit* | p.39 l.2213; p.43 l.2416-2421 |
| P6 | d_r = least number of max-norm balls of radius r covering X with connected union; the support contains the image of every winding path and all histories | p.44 l.2461-2472 |
| P7 | norms: sup_x sum_{i: o_i = x} e^{a_in d(X_i)} \|\|E_i\|\|_k <= delta; sup_x sum_{alpha: x in X_alpha} e^{a_in d(X_alpha)} \|\|K_alpha\|\| <= w; E_i(1) = 0; zero affine Hessian on nonwrapping lifts; covariance | p.44-45 l.2488-2529 |
| P8 | the support of an output label contains "the projections of all fine variables and all fine-site tests"; block map = nearest central root, unique because L is odd, also on the torus | p.136 l.8580-8582; p.46 l.2595-2602 |
| P9 | "Every numerical evaluation and every integration or selection decision recorded by Gamma uses data on X_Gamma" | p.146 l.9120-9121 |
| P10 | "Each component's own covariance entries and the decisions to use them depend only on its retained data"; "any completion agreeing on all recorded reads gives the same entries, marginal, and eligibility values"; "The component-label list is chosen independently of V" | p.146-147 l.9144-9145, 9161-9173 |
| P11 | scalar extracted before the expansion: e^{v\|Lambda\|} Z_{beta kap_b}^{-\|E'\|} s_g^{N_nt} (det A_flat)^{-1/2}, s_g = (2 pi/beta)^{dim G/2} j(0); N_nt = number of non-tree fine bonds; det A_flat does not depend on the tree tag | (11.3), p.136 l.8534-8553 |
| P12 | log det A = sum_x tr[log(A\|O_x)]_xx - (chains x -> x with n >= 1 factors E_u); d_r(supp) <= C(n+1); for any fixed a_out the chains whose support contains a given site, weighted with e^{a_out d_r(supp)}, sum to <= C_L r^C e^{-c_L r} | Prop. 10.7, (10.24), p.126-127 l.7998-8044 |
| P13 | logarithm of the regular gas, exact restoration of exclusions, exact change of indicators | (12.14) p.159-160 l.9885-9978 |
| P14 | constants of power r = -1: only degree zero, anchored size C_L(1+r+Ups)^C g^2, "these are the only remaining constants" | p.169 l.10477-10480 |
| P15 | \|\|E_rem\|\|_{a_out, r; k, t', P} <= eps_step = (C_J/L + eps_L(g)) delta + C_L(1+r+varpi+Ups)^C (g^3 + g^{-C}(e^{-c_L r} + e^{-c_L varpi^2/(1+r)^C})); "The exponent a_out > a_in and its reserves are fixed before L" | (15.6) p.185-186 l.11380-11389 |
| P16 | v -> v - (1/n_c) sum_i F_i(1); the correction (1 - 1_G)F_i(1) goes to the forced gas | p.186 l.11419-11434 |
| P17 | sup_x sum_{i: o_i = x} e^{a_out d_r(X_i)} \|B_i\| <= C_J (t')^{-2} eps_step, B_i the affine Hessian of the *nonwrapping* label i | (15.7) p.186-187 l.11440-11450 |
| P18 | sum of the B_i at one root = eps_kin * metric; \|eps_kin\| <= C_J (t')^{-2} eps_step | (15.9) p.187 l.11480-11494 |
| P19 | atoms: remainder eps_kin * (response clover - atom), rooted cost C_J \|eps_kin\| (t')^2; "Define this response on the cover even for a winding atom" | p.187-188 l.11500-11534 |
| P20 | beta' = beta + alpha + eps_kin, \|alpha + eps_kin\| <= C_L + 1; reset discrepancies <= \|alpha + eps_kin\| C_J (t' + (t')^2) per plaquette, attached to the forced gas; beta -> beta' on the C_3, C_4 terms costs C_L (t')^3 | (15.10) p.188-189 l.11535-11575 |
| P21 | step on complex data: \|\|(E/delta, K/w)\|\| < 1 and \|z - B\| < rho_m for real B in the band [bh_m/2, 2bh_m]; output <= 1/4; \|eps_kin\| <= C_J(t')^{-2}(...) <= kap_m; holomorphic in (z, E, K); all stage constants fit bh_m^{nu'} for any chosen nu' > 0 | p.212-216 l.13041-13050, 13188-13216, 13262-13285 |
| P22 | bounds "uniform in period instead require local summation"; constants and kinetic terms are extracted with the same absolute majorants | p.216 l.13246-13261 |
| P23 | the step and its estimates are used for "arbitrary fixed finitely supported inputs at the given level in the threshold balls", padded by zero, with the linear restrictions (normalization, symmetry, support) | p.206-207 l.12731-12761 |
| P24 | Lipschitz constants on the ball of radius 1/4: data (1/3, 1/(4 rho_m)), kinetic shift (4 kap_m/3, kap_m/rho_m) | p.201 l.12383-12390 |
| P25 | Wilson start for every period: form (7.4), v_N = 0, r_2 = 0; "Take the coefficient identity on each label lift before evaluating a winding path on the torus"; no kinetic shift occurs | Lemma 16.1 p.190-193 l.11650-11848 |
| P26 | (c_beta(j) + 1)/log L(j) <= min{b/4, 1/j^2}; b log L_m <= bh_{m-1}; beta_{m-1} = beta_m - b log L_m + eps^beta_m with \|eps^beta_m\| <= c_beta(J_m) + 1; band [bh_m/2, 2 bh_m] | (16.6), (16.8) p.195-196 l.11912, 11937, 11964, 12010 |
| P27 | periods: integers divisible by 4; C_L r_{m-1} a_{m-1} <= 1/J_m on later plateaus, a finite supremum on the first; a_in(j) nondecreasing | p.194-196 l.11870, 11985-11999 |

P9-P23 are the substance. I read these pages; I did not check their proofs.

---

## 4. Geometry: short and long labels

Fix R (the smaller period) and put, for 0 <= m <= N,

    thr_m = R/20 - 2 a_m,   D_m = thr_m/a_m,   n_m = D_m/(2 r_m + 1).        (4.1)

A finite set X of sites of a torus at level m is **short** if it lies in the image of a box of side <= D_m (native units; side = largest difference of coordinates). A label is short if its complete support is short. Otherwise it is **long**. The definition uses R for both tori. For R >= 80 we have thr_m >= R/40, and with r_m >= 3 (then 2r+1 <= 3r, also if r is rounded up to an integer)

    n_m >= R/(120 a_m r_m) = R psi_m/120 .        (4.2)

**Lemma 1 (cover numbers do not see the period; PROVED).** Let P >= 2s, let Xt be a subset of a box of side s in Z^4 and X its image in (Z/P)^4. Then d_r(X) on the torus equals d_r(Xt) on Z^4, and distances between points of X are the same on both.
*Proof.* A cover in Z^4 projects to a cover on the torus; balls go to balls, connected unions to connected unions. So d_r(X) <= d_r(Xt).
Conversely let the box be [0,s]^4. Fold every coordinate: f(t) = t for 0 <= t <= s, f(t) = 2s - t for s <= t <= 2s, f(t) = 0 for 2s <= t <= P. This is well defined on Z/P and changes by at most one when t changes by one. F = (f,f,f,f) maps the torus into the box, is the identity on the box, does not increase the maximum distance, and maps neighbours to neighbours or to the same point. If balls B_r(c_j) cover X with connected union, the balls B_r(F(c_j)) of Z^4 cover F(X) = Xt, and two balls that touch are mapped into balls that touch. So d_r(Xt) <= d_r(X). For distances use |F(x) - F(y)| <= dist(x,y) in the same way. QED

**Lemma 2 (long labels are expensive; PROVED).** If X is long on T_R or on T_{R'} at level m, then d_{r_m}(X) > n_m. A path whose sites form a short set does not wind around the torus.
*Proof.* Let k balls of radius r cover X with connected union. Order them so that each one touches the union of the earlier ones, and lift them one by one. The lifted union lies in a box of side <= k(2r+1) - 1. If k <= n_m, this is < D_m, and D_m is at most a twentieth of the side of the torus. So X is short. The second claim: in an embedded box of side <= 1/20 of the period neighbouring sites of the torus are neighbours in the box, so the path lifts into the box. QED

**Lemma 3 (short labels have short parts; PROVED).** In the step m -> m-1 let the output label o be short at level m-1. Then every input label that occurs in o, and every set of fine sites that is read, is short at level m.
*Proof.* By P8 their projections lie in X_o, that is, in a coarse box of side <= D_{m-1}. The union of the corresponding blocks is a fine box of side <= L_m D_{m-1} + L_m - 1. Its physical side is thr_{m-1} + a_{m-1} - a_m <= thr_m, because thr_m - thr_{m-1} = 2(a_{m-1} - a_m) >= a_{m-1} - a_m. QED

*Consequences.* (1) Lemma 3 can be iterated up to level N: the whole history of a short label is short. So the short labels at level m, modulo translations, are the same list on T_R, on T_{R'} and on Z^4. (2) A long input label can influence a short output only through a quantity that is not a label, that is, through a number computed from the whole torus. (3) Labels do not become short by blocking: the thresholds are fixed in physical units.

**Two maps.** For a family x on T_R let sigma x be x with all long coefficients put to zero. For a family y on T_{R'} let tau y be the family on T_R that has the coefficients of y at the short labels and zero at the long ones. By Lemma 1

    || sigma x ||_{T_R} <= || x ||_{T_R},   || tau y ||_{T_R} <= || y ||_{T_{R'}} .        (4.3)

(The suprema over fields agree as well: a coefficient reads the field in its box and at most one plaquette further, and every field configuration there extends to both tori.) Both maps keep E_i(1) = 0, gauge invariance, covariance under translations and H (the notion "short" is invariant) and the condition on the affine Hessian (a short label is nonwrapping on both tori: its support is within R/20 of the anchor, less than a tenth of either period). tau y is well defined: two lifts of a label of T_R differ by a multiple of the period R, this is also a translation of T_{R'}, and y is covariant. So sigma x and tau y are admissible inputs for the step on T_R (P23). PROVED.
We write X = || sigma x - tau y ||_{T_R}. This is the norm || . ||_short of Theorem 1.

---

## 5. One step on two tori

Consider the step m -> m-1. Write L, J, t', delta', w', r = r_{m-1}, rho = rho_m, kap = kap_m, and

    q = e^{-a_out n_{m-1}},     kin = C_J (t')^{-2} eps_step   (the printed bound for eps_kin, P18; kin <= kap by P21).        (5.1)

**Lemma 4 (locality across tori; PROVED relative to P1-P23 and (C1)).** Let T be T_R or T_{R'}, x an admissible input on T with ||x|| < 1, beta in the domain of P21, and let o be a short output label at level m-1.
(a) The numbers F_o(1) and B_o, and the function F_o, depend only on beta and on the coefficients x_i of short input labels i whose projections lie in X_o.
(b) The final coefficients E'_o, K'_o depend on the same variables and on one more number, e = eps_kin computed on T. E'_o is affine in e, K'_o is holomorphic in e.
(c) The functions in (a) and (b) are the same for T = T_R and T = T_{R'}.

*Proof.* I go through the operations of the step in their order. The third column says what fixes the result inside X_o.

| | operation | what it reads |
|---|---|---|
| 1 | tree gauge, tags, predictor Q_b | one block or patch, the tags of its own sites and bonds (P2, P3) |
| 2 | small and large factors, output flags, seeds, joining of seeds (20r, 500r), halos (200r, 300r, 600r), incidence of K with seeds, coverage of flags | plaquettes, bonds and flags within a fixed multiple of r; the condition "union of D_alpha = Bad(U)" is written as a product of conditions at single sites (p.115 l.7275-7293; p.134-135 l.8459-8480; p.137 l.8586-8615) |
| 3 | rows of the energy identity (10.9) | kernels cut at lifted length r/10^5; "each numerical row in (10.9) depends only on data within r/50 of its anchor" (p.116 l.7297-7302). Longer paths are separate labels which contain their paths (p.115 l.7271-7274) |
| 4 | matrix A, windows, covariance C, mean | windows of radius r/20; "All constructed coefficients in (10.19) [...] use finite windows and finite-range matrix entries" (p.124 l.7864-7881, p.126 l.7987-7989) |
| 5 | chains for the determinants and the density ratios | ordered products; each has its complete dependency support (P12, p.126 l.8022-8028) |
| 6 | coefficient of one component Gamma | data on X_Gamma, independent of the completion outside (P9, P10) |
| 7 | logarithm of the regular gas, exclusions, change of indicators | numerical factors that depend only on which supports intersect (P13) |
| 8 | grading, first two cumulants, Taylor cut | one label, or two labels with intersecting supports, with the tag law on these supports (p.167-169 l.10319-10483) |
| 9 | subtraction of the prescribed terms (14.4) | path by path; the coefficients, among them alpha and r_2', are numbers of the infinite lattice (p.170 l.10492-10508, P5) |
| 10 | conversion to curvature terms | hulls of radius C_L r; sums over the placements rooted at one site; Laurent lifts, "identities on the cover"; "Every shifted translation identity is read on its unique lift" (p.181 l.11118-11121, p.183 l.11240-11268, p.184 l.11303-11311, p.185 l.11363-11365) |
| 11 | constants F_i(1), affine Hessians B_i, clover subtraction (15.8) | one label on its lift (P16, P17, p.187 l.11469-11479) |
| 12 | removed clovers put on a common indicator | for the attachments: B_i and the indicators of one label. For the sum: (15.9), i.e. e |
| 13 | atoms, reset of beta | prescribed coefficients, and e (P19, P20) |

Rows 1-11: every datum lies in the support of the label that is formed, and the support is recorded. Let the final label o be short. By Lemma 3 all its constituents are short, on both tori they are the same labels, their mutual intersections are the same (inside one embedded box), and by (C1) the same choices are made. So by induction over the rows the coefficient is obtained from the same formula. The infinite sums (over tuples of components with total support X_o, over repeated chains and folded paths) converge absolutely by P12, P13, P15 and are the same sums.
In row 10 the coefficient T_a of a converted label is a sum over all short analytic labels rooted at one site. These labels contain no E, no K and no seed (p.168 l.10375-10376), so T_a does not depend on x at all; it is a number of the infinite lattice times a power of beta. The comparison with the finite torus on p.179-180 is used only to *bound* it.
Rows 12, 13: the attachments of row 12 are again functions of one label. The number e is a sum over all nonwrapping labels at a root, long ones included; it is the only quantity in the output data that is not local. The terms with e are: the atoms e * (response - atom), linear; the replacement of beta by beta' = beta + alpha + e on the C_3, C_4 paths, linear; the alignment of the atoms and the clipping discrepancies of the reset, which enter the forced gas through factors exp(e f(V) + h(V)) - 1, holomorphic. The predicates do not depend on e: thresholds are fixed by the reference coupling (P4). QED

*Remark.* Two tests are formulated for the whole torus but are local: the row selector m_p(U) "runs over every plaquette q", but plaquettes at a distance beyond O_J(1 + log(1/t)) pass automatically (p.45 l.2559-2565); and the wrapping test is a test on the box around the root (p.187 l.11478), negative for every short label.

**Lemma 5 (dependence on e; PROVED relative to P13, P19-P21).** For |e_1|, |e_2| <= kin and fixed (beta, x): the short output changes by at most C_J |e_1 - e_2|/kin in the normalized norm.
*Proof.* E': by P19, P20 the change is at most |e_1 - e_2| (C_J (t')^2 + C_L (t')^3). Now kin (t')^2 = C_J eps_step, C_L t' <= 1 after the delay, and eps_step <= delta' (p.189 l.11578-11581). K': for |e| <= 1 the attachments have hits <= C_L (1+r)^C t', a power of the coupling, which is all the attachment rule asks for (p.160 l.9972-9977), and P20 is stated for |alpha + e| <= C_L + 1. So K' is holomorphic in |e| < 1 and bounded by w'/4 there. By Cauchy the derivative at |e| <= 1/2 is at most w'/2, and kin <= 1. QED

**Proposition 6 (one step, two tori; PROVED).** Let (beta, x) be an admissible input on T_R and (beta', y) one on T_{R'}, both couplings real and in the band, ||x||, ||y|| <= 1/4. Put d = |beta - beta'|, X = ||sigma x - tau y||. Then the outputs (beta_+, x_+), (beta'_+, y_+) satisfy

    | beta_+ - beta'_+ |          <= (1 + kap/rho) d + (4 kap/3) X + 4 kin q ,        (5.2)
    || sigma x_+ - tau y_+ ||     <= X/3 + d/(4 rho) + 4 C_J q .                      (5.3)

*Proof.* Let eps^T(beta, x) be the kinetic shift of the step on T, and

    e_1 = eps^R(beta, x),   e_1^0 = eps^R(beta, sigma x),   e_2 = eps^{R'}(beta', y),   e_2^0 = eps^R(beta', tau y) .

*Long labels.* By (15.9), eps^T = sum over the nonwrapping labels i with root 0 of B_i(u,u), u a fixed unit two-form with values in the Lie algebra. By Lemma 4 the terms of short labels are the same in e_1 and e_1^0, and the same in e_2 and e_2^0. The remaining labels are long, d_r(X_i) > n_{m-1} (Lemma 2 at level m-1), so by P17 each of the remaining sums is at most e^{-a_out n_{m-1}} C_J (t')^{-2} eps_step = kin q. Hence

    | e_1 - e_1^0 | <= 2 kin q ,     | e_2 - e_2^0 | <= 2 kin q .        (5.4)

*Coupling.* beta_+ - beta'_+ = beta - beta' + e_1 - e_2, because alpha is the same number (P5). On the single torus T_R both inputs (beta, sigma x) and (beta', tau y) are admissible (4.3), so P24 gives |e_1^0 - e_2^0| <= (4 kap/3) X + (kap/rho) d. With (5.4) this is (5.2).
*Data.* Let Phi(beta, xi, e) be the short part of the output as in Lemma 4. Then sigma x_+ = Phi(beta, sigma x, e_1) and tau y_+ = Phi(beta', tau y, e_2), while the step map F^R of the torus T_R has sigma F^R(beta, sigma x) = Phi(beta, sigma x, e_1^0) and sigma F^R(beta', tau y) = Phi(beta', tau y, e_2^0). By P24 the last two differ by at most X/3 + d/(4 rho). By Lemma 5 and (5.4) replacing e_1^0 by e_1 and e_2^0 by e_2 costs at most 2 C_J q each. QED

So the error of the step m -> m-1 is

    u_m = 4 C_{J_m} e^{-a_out n_{m-1}} <= 4 C_{J_m} exp( - c_1 R/(a_{m-1} r_{m-1}) ) .        (5.5)

*Why the exponent is not lost.* The long part of x_m is not small in the norm with exponent a_in; it is only bounded by 1/4. Two things save the argument: X_m contains short labels only, and the output bounds (15.6), (15.7) are printed with the larger exponent a_out.

---

## 6. The recursion

Let the two chains start at level N with the same beta_N. Put d_m = |beta_m^R - beta_m^{R'}|, X_m = ||sigma x_m^R - tau x_m^{R'}||, S_m = d_m + X_m.

**Start.** d_N = 0. By P25 the data at level N come from the Wilson action label by label, with the coefficient identity taken on each lift, no kinetic shift and no other torus-wide number; so the short labels have the same coefficients on both tori and X_N = 0. The scalar is v_N = 0 on both.

**Growth of psi.** By P26 bh_m = bh_{m-1} + b log L_m <= 2 bh_{m-1}. So r_m/r_{m-1} <= (1 + log 2/log bh_{m-1})^2 <= 3/2 if betabar >= 22, and

    psi_m/psi_{m-1} = L_m r_{m-1}/r_m >= 2 .        (6.1)

Hence psi_j - psi_m >= (2^{j-m} - 1) psi_m >= (j-m) psi_0 for j >= m.

**Conditions on R.** R >= R_1 means: (R0) R >= 80 and R >= R_adm (the common period threshold of CYM, p.196 l.11985-11999), and all hulls of radius C_L r_{m-1} that the step uses are short (possible by P27: their physical radius C_L r_{m-1} a_{m-1} is bounded over all levels); (R1) c_2 R/r_0 >= log 4; (R2) 4 C_3 e^{-c_2 R/r_0} <= 1, C_3 from the next line.

**Stage constants.** By P21 the constants 4 C_{J_m} are <= bh_m^{nu'} with nu' = 1/100. As bh_m <= 2^m betabar and psi_{m-1} >= 2^{m-1} psi_0, (R1) gives with y = 2^{m-1}

    bh_m^{nu'} e^{-c_2 R psi_{m-1}} <= (2 betabar)^{nu'} y^{nu'} 4^{-y} <= (2 betabar)^{nu'} =: C_3 ,   so   u_m <= C_3 eta_{m-1} .        (6.2)

**Solution.** As long as both chains are in the band, (5.2) and (5.3) hold. With kap_m <= 1 and rho_m >= 2,

    S_{m-1} <= 2 S_m + 2 u_m <= 2 S_m + 2 C_3 eta_{m-1} .        (6.3)

With S_N = 0,

    S_m <= 2 C_3 sum_{j=m}^{N-1} 2^{j-m} eta_j <= 2 C_3 eta_m sum_{i>=0} 2^i 4^{-i} = 4 C_3 eta_m ,        (6.4)

because eta_j/eta_m = exp(-c_2 R (psi_j - psi_m)) <= 4^{-(j-m)} by (6.1) and (R1).

**The second chain stays in the band.** Let the chain on T (one of the two tori) be the admitted one, ending at beta_0, |beta_0 - betabar| <= 1. By P26, beta_m = beta_0 + b s_m - sum_{i<=m} eps^beta_i with |eps^beta_i| <= (b/4) log L_i, so

    beta_0 + (3/4) b s_m <= beta_m <= beta_0 + (5/4) b s_m .        (6.5)

The distance to the lower end of the band is at least betabar - 1 + (3/4) b s_m - (betabar + b s_m)/2 >= betabar/2 - 1 >= 1, the distance to the upper end at least 2 betabar + 2 b s_m - betabar - 1 - (5/4) b s_m >= betabar - 1 >= 1.
Induction downwards: suppose the other chain is admitted down to level m, with S_k <= 4 C_3 eta_k for all k >= m (true for m = N). Then d_m <= 4 C_3 eta_0 <= 1 by (R2), its coupling is in the band, so its step m -> m-1 is allowed (Theorem 7.1 needs nothing else: the caps for E and K propagate by themselves). Now (6.3) holds for the steps N, ..., m, and (6.4) gives the bound at level m-1. The argument is symmetric in the two tori. This proves Theorem 1 (i): at level 0, S_0 <= 4 C_3 e^{-c_2 R/r_0} = 4 C_3 e^{-2cR} with c = c_2/(2 r_0) = a_*/(480 (log betabar)^2). QED

*Remarks.* (1) Nothing depends on N. (2) The contraction X/3 and the sum of kap_m/rho_m (CYM p.217 l.13291) are not used; they are needed only if the chains start with a difference that is not exponentially small (8.2). (3) For fixed beta_N and R' -> infinity the couplings and the short data converge at every level, with the error (i).

---

## 7. The scalar

**One step.** By P2, P11, P14, P16, with n_c = |Lambda_{m-1}|, |Lambda_m| = L_m^4 n_c, |E'| = 4 n_c, and N_nt = (4 L_m^4 - (L_m^4 - 1)) n_c = (3 L_m^4 + 1) n_c,

    v_{m-1} = L_m^4 v_m + g_m^T(beta_m, x_m),
    g_m^T(beta, x) = -4 log Z_{beta kap_b} + (3 L_m^4 + 1) log s_g - (1/2) l^T - k^T/beta - f^T(beta, x),        (7.1)

where l^T = n_c^{-1} log det A_flat, k^T/beta is the sum of the r = -1 constants at one root, and f^T(beta, x) = sum_{i: o_i = 0} F_i(1). The terms of (11.4) and the density ratios stay in the expansion; their values at V = 1 are part of f^T. Clovers, atoms and C-terms vanish at V = 1. So (7.1) is what (1.2) gives. PROVED (bookkeeping of P11, P14, P16).

**Two tori.** Claim (PROVED): with S = d + X as in Proposition 6,

    | g_m^R(beta, x) - g_m^{R'}(beta', y) | <= C_4 bh_m^{nu'} ( S + q ) .        (7.2)

- *Block normalization.* |d/dbeta log Z_{beta kap_b}| = kap_b <s> <= 2 kap_b, because 0 <= s = r^2/2 <= 2.
- *Gaussian normalization.* log s_g = (dim G/2) log(2 pi/beta) + log j(0). Its derivative is dim G/(2 beta). The number of factors per output site is the same on all tori.
- *Flat determinant.* A_flat does not contain beta. Its determinant does not depend on the tree tag (P11), so take the same tree in every block. Then A_flat is covariant under translations of the output lattice, and by P12 l^T is the sum of the terms that start in one block. Local logarithms (windows of radius r/20) and chains with short support are the same on both tori. A chain with long support has d_r > n_{m-1} and contains the starting site; by P12 all of them together are at most C_L r^C e^{-c_L r} q on each torus.
- *Constants of power r = -1.* They come from single labels or overlapping pairs in hulls of radius C_L r, without E and K. So k^R = k^{R'}, |k^T| <= C_L (1+r+Ups)^C, and the difference is |k| |1/beta - 1/beta'|.
- *The values F_i(1).* For short labels they are the same functions on both tori (Lemma 4). For long labels P15 with the weight e^{a_out d_r} gives a total of at most eps_step q for each of the four sums (x, sigma x on T_R; y on T_{R'}; tau y on T_R). There remains f^R(beta, sigma x) - f^R(beta', tau y) on one torus. f^R is holomorphic for ||x|| < 1, |z - B| < rho, and there |f^R| <= sum_{o_i = 0} sup |F_i| <= eps_step (P15, P21, P22). By Cauchy, as in P24, the difference is at most (4/3) eps_step X + (eps_step/rho) d.
All stage constants are <= bh_m^{nu'} (P21), also L_m^4/bh_m <= 1. This proves (7.2).

**Sum.** v_N = 0 on both tori, and (7.1) gives v_0 = sum_{m=1}^N a_{m-1}^{-4} g_m, because prod_{i<m} L_i^4 = a_{m-1}^{-4}. With (6.4), q <= eta_{m-1} and eta_m <= eta_{m-1}, and j = m-1,

    16 R^4 | v_0^R - v_0^{R'} | <= 16 C_4 (4 C_3 + 1) sum_{j=0}^{N-1} (R/a_j)^4 bh_{j+1}^{nu'} e^{-c_2 R psi_j} .        (7.3)

Put y = R psi_j, so R/a_j = y r_j. First, y^4 e^{-c_2 y/4} <= (16/(e c_2))^4. Second, r_j^4 bh_{j+1}^{nu'} <= C bh_{j+1} <= C 2^{j+1} betabar, and e^{-c_2 y/4} <= 4^{-2^j/4} by (6.1), (R1), so r_j^4 bh_{j+1}^{nu'} e^{-c_2 y/4} <= C betabar. There remains sum_j e^{-c_2 R psi_j/2} <= e^{-c_2 R psi_0/2} sum_j 2^{-j} = 2 e^{-c_2 R/(2 r_0)}. Altogether

    16 R^4 | v_0^R - v_0^{R'} | <= C e^{-c_2 R/(2 r_0)} = C e^{-cR} .        (7.4)

The sum is dominated by j = 0, the last step. This proves Theorem 1 (ii), and with R' = 2R the inequality that the note uses. QED

*Why this does not contradict finite-size effects of a massless field* (ARGUED; K2 is a numerical check of the linear model). v_0 is not the free energy per site. It contains only the fluctuations that have been integrated out, and these have a gap of order one in units of the current lattice. The long-range part, including the torons, stays in Zhat(R). In the solvable model (massless Gaussian field, block averages with noise, check K2) (2R)^d (v_0(R) - v_0(2R)) falls like e^{-1.9R} (d = 1) and e^{-0.93R} (d = 2), while the same difference for the full free energy (zero mode omitted) grows in absolute value like log R.

---

## 8. Other starts, and what the note needs

**8.1 Proof of Theorem 2.** Run (6.3) from level K with S_K <= C' eta_K: S_m <= 2^{K-m} C' eta_K + 4 C_3 eta_m <= (C' + 4 C_3) eta_m, because eta_K <= 4^{-(K-m)} eta_m. For the band ask (C' + 4 C_3) e^{-c_2 R/r_0} <= 1 instead of (R2). In (7.3) there is one more term, 16 (R/a_K)^4 |v_K^R - v_K^{R'}| <= 16 C' (R/a_K)^4 eta_K, which is bounded like the others. QED

**8.2 Starts that are not exponentially close (PROVED, not needed for the note).** If theta = d_K + X_K is only small, the factor 2^{K-m} is too crude. Use instead the full strength of (5.2), (5.3), the printed bound sum_m kap_m/rho_m <= 10^{-3} (p.217 l.13291-13299) and kap_k <= 2^{(i-k)/10} kap_i for i > k. The recursion is linear with nonnegative coefficients, so its solution is at most the sum of (6.4) and the solution without u_m. For the latter put D = max d. Then

    sum_i kap_i X_i <= (3/2) max(kap) X_K + (1.7/4) D sum_i kap_i/rho_i ,     D <= 1.002 ( d_K + 2 max(kap) X_K ),

and X_m <= X_K + D. So S_m <= 4 C_3 eta_m + 8 theta for all m <= K, as long as the chains stay in the band. (1.7 bounds 2^{1/10}/(1 - 2^{1/10}/3) = 1.67.)

**8.3 The three places of the note.**

(a) *Lemma 5 at period 2M (NOTE l.82-87).* The bare coupling beta_N(M; h) is chosen such that the chain on T_M ends at h, |h - betabar| <= 1. Theorem 1 with R = M, R' = 2M: the chain on T_{2M} exists and ends at h + O(e^{-2cM}). This holds for depth N and depth K separately. So at period 2M the two depths satisfy the hypothesis of Lemma 5 with e <= C e^{-2cM}. PROVED relative to Theorem 1.

(b) *Section 5 (NOTE l.89-93).* For a chain in its own rules this is (7.4). For the depth-K chain that is rewritten at level m_1 in the kernels of depth N (NOTE Lemma 2), use Theorem 2 with K replaced by m_1:
- the scalar at level m_1 does not change by the rewriting, by (1.2);
- the coupling does not change (NOTE l.57: both metrics are the identity at zero momentum, so the subtracted clovers add up to zero; on a torus also for winding atoms, if their response is defined on the cover as in P19);
- the new data of a short label are the same function of (beta, short data) on both tori, because the rewriting consists of the operations 11-13 of Lemma 4 with prescribed atoms instead of eps_kin; they are bounded and holomorphic on the complex ball, so X_{m_1} changes at most by a constant factor and by C d_{m_1}.
With Theorem 1 (i) at level m_1 this gives S_{m_1} <= C' eta_{m_1}. ARGUED, because it rests on NOTE Lemma 2 (its Read-off 4), which is prose.

(c) *Lemma 3 (NOTE l.62-64).* What is used there of two periods is that at a fixed bare coupling every reading converges for R' = kR, k -> infinity, and is within C e^{-c R/(a_m r_m)} of its limit at level m. This is Theorem 1 (i) for the pairs (kR, k'R) (PROVED), and (b) for the second reading (ARGUED). The rest of Lemma 3 (the two limits coincide) is not about two periods, and the argument in the note is wrong there (AUDIT section 3). It is not repaired here. As the AUDIT says, Corollary B does not need it.

---

## 9. A Majorana fermion with bare mass of order one

**9.1 The perturbation.** Let the fermion be in the adjoint representation, antiperiodic, with fixed bare mass M > 0 in lattice units, and put p = 4/(M+4) < 1. By Proposition E of `attack.md` (section 5) Pf[C(D_W + M)] > 0 and

    -log Pf[C(D_W + M)] = const * |Lambda_N| + P(U),    P(U) = (1/2) sum_{k>=1} k^{-1} (M+4)^{-k} Tr H(U)^k ,

H the hopping matrix. Tr H^k is a sum over closed walks with k steps on the torus: a spin factor, times the adjoint character of the holonomy, times the sign (-1)^{number of crossings of the seams}. The walks with >= k steps contribute at most 2 d p^k/(k(1-p)) per site. The constant is the same per site on every torus and drops out of D. There are two kinds of walks:
- walks that lift to closed walks of Z^4: coefficient of the infinite lattice, sign +1, the same on all tori and for periodic or antiperiodic fermions;
- winding walks: at least R/a_N steps, so at most C p^{R/a_N} per site in total. Only here do the period and the boundary condition enter. PROVED (from Proposition E).

**9.2 The additional hypothesis (new start).** CYM proves the start only for the Wilson action (Lemma 16.1). Needed is:

**(NS)** For M >= M_0 > 0 and betabar >= betabar_0(M_0) the weight e^{-beta A_W - P} has, for every admitted period and every beta in the band, the form (7.4) at level N with
- coupling beta_N = beta + eps_P, where eps_P is the zero-momentum quadratic coefficient of the sum over all closed walks of Z^4 (one number of the infinite lattice, |eps_P| <= C(M_0));
- a loop array r_{2,N} of the infinite lattice, not zero, with vanishing value and first derivatives at zero momentum and norm <= Ups_N;
- E_N, K_N with ||x_N|| <= 1/4, built label by label in the sense of (C1); a winding walk contributes to long labels only;
- v_N = -P(1)/|Lambda_N|.
This is the "new start" lemma of AUDIT section 8. It is not printed. The reason given there is convincing to me: P is O(1) per site against beta, so its cubic part is O(t^3) << delta_N, and on a flagged site it costs O(1) << varpi_N^2. The widths of the path norms of the schedule have to be chosen below log(1/p), so the schedule depends on M_0. I have not written a proof. ARGUED.

**9.3 Theorem 3 (PROVED relative to section 3, (C1) and (NS)).** Theorems 1 and 2 hold for the chains with the bare weight e^{-beta A_W - P} on T_R and T_{R'}, with the same c and with R_1, C depending also on M_0.
*Proof.* Only the start changes.
- d_N = 0, because eps_P is one number of the infinite lattice.
- X_N = 0: a walk whose image lies in a box lifts to a closed walk (Lemma 2), so short labels have the same coefficients on both tori.
- |v_N^R - v_N^{R'}| <= C p^{R/a_N}, from winding walks. This is <= C' eta_N as soon as r_0 log(1/p) >= c_2, true for betabar >= betabar_0(M_0).
So Theorem 2 with K = N applies. In the steps below, r_{2,m} and alpha_m now depend on P, but they are computed from r_{2,N} by the period-limit rules (P5) and are again the same on both tori. Sections 4-7 use nothing about the start except S_N and v_N. QED

If one defines eps_P on each torus by the nonwrapping walks only, then d_N <= C p^{cR/a_N}, which is also harmless (8.1).

**9.4 Remarks.** (1) Positivity of the weight is not used in (i) and (ii) (PROVED: sections 4-7 use absolute values only). (2) The same proof compares a periodic with an antiperiodic fermion on the same torus: only winding walks differ (PROVED relative to (NS)). (3) The start is the only place where M enters. For M -> 0 the constants in (NS) blow up, because p -> 1. (4) Nothing here applies to a fermion whose physical mass is far below 1/a. It stays in the density for about log(1/(a M_phys)) steps. Then a step has at least one more torus-wide number, the shift of the mass, and d_m becomes a vector. I expect the same structure of the proof (long labels enter only through finitely many sums with the weight e^{a_out d_r}), but the one-step estimates for this class are not printed. GUESS.

---

## 10. Attempts to break the proof

Where an entry refers to a numbered statement it has the mark of that statement; the others are ARGUED.

| attack | result |
|---|---|
| **Different schedules, block lengths, thresholds** | No. They are fixed before the period and the bare coupling (P4). It *would* break the lemma if the thresholds were computed from the actual end coupling, which depends on R: then hard tests differ on the two tori and the label lists are different. CYM and the note use betabar. This is part of (C1) |
| **Block kernels contain the running coupling** (the mistake in NOTE Lemma 3) | Two chains with beta_m^R != beta_m^{R'} are integrated with different kernels. Here this is covered: beta is an argument of the step map, and the Lipschitz constant in beta (P24) is for the complete step |
| **Maximal trees, gauge fixing** | One tree per block with random independent tags, not a tree of the torus; the determinant does not depend on the tag (P3, P11). Axial gauges are used only on hulls and for estimates |
| **Large field regions** | Built from flags by halos of fixed radii; all tests are in the support of the label. A region of size of order R is a long label. A large region of the fine field may be integrated out without leaving a flag on the coarse lattice; then it contributes to a regular output label, and so to eps_kin and to the scalar. But this output label is long, and it is contained in (5.4) and (7.2) with the weight e^{a_out d_r} |
| **Quantities normalized by a torus-dependent number** | Complete list for one step: Z_{beta kap_b}^{-4 n_c}, s_g^{N_nt}, det A_flat, (1/n_c) sum F_i(1), the r = -1 constants (all in the scalar, section 7), and eps_kin. The caps delta, w, the tag law and the Gaussian marginals of a component are local or fixed. I searched CYM l.1880-2790 (section 7) and l.7000-11900 (the step) for "scalar", "normaliz", "period", "torus", "winding", "global", "whole", "entire", "ordering", "enumerat" and looked at every hit; the only other torus-wide expressions are those of sections 14.1-14.3 (p.170-180), which serve to bound coefficients of short labels (Lemma 4, row 10) |
| **Loop array and alpha at finite period** | They are defined by the period limit (P5). If they were computed on each torus, alpha would differ by C_L Ups e^{-c_L R/a_{m-1}} (P5, p.43 l.2424-2430). Added to u_m this is harmless too |
| **Fourier analysis on the torus in section 14** | It gives a bound on coefficients which are defined by short labels, not their value: "the cover and torus coefficients agree" (p.180 l.11094-11098) |
| **The wrapping test uses a tenth of the period** | Labels of size between R/10 and R'/10 are treated differently: on T_{R'} their Hessian goes into eps_kin, on T_R it stays in E'. All of them are long, (5.4) contains them |
| **Long labels that become short by blocking** | Impossible: shortness is defined in physical units, with thresholds that shrink a little towards level 0 (Lemma 3). With thresholds in native units the argument would fail |
| **The norm hides the size of long labels** | Yes: ||x|| <= 1/4 with weight e^{a_in d} does not make the long part small. See the end of section 5: this is why X_m has only short labels and why a_out appears in u_m |
| **Labels with small support and long folded paths** | They are short, identical on both tori, with the same (tiny) coefficient |
| **Norms on different tori** | Equal on short labels (Lemma 1). The Lipschitz estimate is used on T_R only, so no estimate is needed that compares nonlinear maps on two tori at different inputs |
| **R' not a multiple of R** | Not needed. No covering map T_{R'} -> T_R is used |
| **Constants that grow with the smoothing index** | C_{J_m}, C_{L_m} grow with m without a printed rate, but the schedule delays the stages until they are <= bh_m^{nu'} (P21). Without this rule the sums in sections 6, 7 would have no proof |
| **The factor (R/a_m)^4 in the scalar** | At fine levels it is huge, but u_m falls like exp(-c 3^m R/r_m) |
| **The scalar depends on how the density is written** | No, (1.2) |
| **A solvable case** | Massless Gaussian field: the claim for the scalar is true and the same claim for the free energy is false (check K2). So the lemma is not true "by general nonsense"; what is used is the gap of the fluctuations, i.e. the finite range of the windows |

---

## 11. Additional hypotheses, and what is not proved

**For the Wilson action.**
1. **(C1), one rule on the cover.** Not stated in Part I as a rule for *two periods*. It agrees with everything I found: p.36 l.2028-2030; p.70 l.4331 ("translated fixed path and placement rules at each displacement and type"); p.73 l.4574 ("the calculation can be performed on the cover and then applied to periodic inputs"); p.75 l.4719; p.133 l.8404-8410 (hulls "lift injectively"); p.183 l.11267-11269; p.187 l.11478; p.191 l.11727; p.207 l.12748-12758 (common rule for different cutoffs); p.340 l.20707-20711; and p.930 l.54680-54685, where the rule for two periods is stated. It is a rule for *how the chains are built*, not an estimate, so it can simply be imposed. But then it is part of the words "a construction with schedule S*" in the note's theorem.
2. **Two estimates that are prose in CYM.**
   (E1) For complex data in the unit ball and complex couplings in the disc, sum_{o_i = 0} sup|F_i| <= eps_step. The display (15.6) is for real data. For complex data CYM says: "This proves the contraction (C_J/L + o_L(1)) delta as needed in (15.6)" (p.215 l.13188-13190), the terms of high grade cost C_L(1+r+varpi+Ups)^C g^3 (p.214 l.13149-13152), and the displayed bound for eps_kin is C_J (t')^{-2} times the same terms (p.215 l.13208-13211); p.216 l.13246-13251 includes "scalar and kinetic terms" in the absolute sums. Used once, for the Lipschitz bound of f^T in section 7.
   (E2) K' is bounded by w'/4 and holomorphic when eps_kin is replaced by a free complex number |e| < 1. This follows from the form of the reset (P19, P20), the attachment rule (p.160 l.9972-9977), and the remark that the charges "use this absolute bound with the actual predicates, not any reality of the shift" (p.215 l.13198-13200). Used in Lemma 5.
3. The scales r_m = (log bh_m)^2 are given in CYM as an example (p.195 l.11938). The proof works for every choice with r_m <= (3/2) r_{m-1} and r_m <= a power of log bh_m.

**For the fermion:** (NS) of 9.2.

**Not proved, and not claimed.**
- The printed inputs P1-P27.
- Explicit values of C, R_1. The order of R_1 is (log betabar)^2 times a power of log betabar.
- Anything on labels of size > R/20, on densities on different tori as functions, or on Zhat(R) against Zhat(2R).
- The second difference (two depths and two periods) that AUDIT 4.9 suggests in order to remove the condition M >= C s_K.
- NOTE Lemma 3 beyond 8.3 (c), and NOTE Lemma 2.

**Weakest step.** Lemma 4. It is a statement about an algorithm that CYM describes in words on about 75 pages (p.109-189). The proof is a reading of these pages: a table with the data that every operation reads. A torus-wide quantity that I overlooked would enter like eps_kin; if it is a sum over labels with the weight e^{a_out d_r}, it changes nothing but constants. Only a quantity without such a weight would do damage. Second weakest: (E1).

---

## 12. Probabilities

| statement | probability |
|---|---|
| the lemma (Theorem 1) is true for the construction as described in CYM, given its printed estimates | 96-97 % |
| the proof above is complete relative to the printed inputs and (C1) | 90 % |
| - of the missing 10 %: a torus-wide quantity overlooked in Lemma 4 | 5 % |
| - an input is not available in the form I use it (E1, E2, P23) | 3 % |
| - an error in sections 4, 6, 7 | 2 % |
| Theorem 3 (fermion), including (NS) | 90 % |

---

## 13. Checks run

`checks.py`, log `checks.log` (standard library, below one second, floating point, not proofs).
K1: 400 random recursions (5.2), (5.3) with u_m = C_3 eta_{m-1}, betabar between 30 and 10^4, L in {3,5,7}, N <= 25: the largest S_m/(4 C_3 eta_m) is 0.53.
K2: massless Gaussian field with block averages (L = 3) and noise: numbers quoted in section 7.
K3: Lemma 1 in two dimensions, torus of side 9, box of side 3, r = 1: 60 random sets, brute-force cover numbers on the torus and on Z^2 agree.

Read for this file: CYM sections 7, 8.7 (part), 9.1-9.2, 9.5.2, 9.6-9.7 (part), 10-16, 17.1-17.2, 18-19, p.340, p.930-931; the two LEAN files named in 3.1; AUDIT and NOTE completely. Not read in detail: CYM 8.3-8.6 and 9.3-9.6 (kernels), used only through their statements.
