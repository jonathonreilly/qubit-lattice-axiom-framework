> Row 2637, snapshot of 2026-12-24T15:40Z of a run that is still going. Author: Claude Opus 5.6 at max effort. NOT CHECKED by another model.

# rect-construction: the November construction on tori with unequal sides

Author: worker (Claude, Opus 5.6), 2026-12-24. STATUS: reading finished; statements (R1)-(R10) proved relative to the text, (R11) open. Not refereed.
Text = canli/nov15-text/cym.txt, cited [p.N l.LINE] (page of the paper, line of the file). ML1, B_PROOF, TWO_CUTOFFS, REFEREE, CHECK-2619 = the five files named
in the task. "PROVED RELATIVE TO THE TEXT" means: the theorems and one-step estimates of the text are taken as given on cubic tori, their proofs were read line by
line (pp. 14-217, 260-268, 337-347) for the places where the torus enters, and for each such place the changed argument is written here.

## 0. Result

**No obstruction found.** The vacuum construction works on every torus with sides R_0,...,R_3, each an admitted length, with the constants of the text. Nothing
depends on the ratios of the sides. The delicate point (b) is settled, in a stronger form than asked for:

**At one bare coupling, the running couplings z_N, z_{N-1}, ..., z_0 on the torus R are EXACTLY those of the cubic torus Q whose side is R_min, and all terms of the effective
action whose support has diameter below R_min/4 are the same functions on both.** There is one coupling, not one per plane.

Why, in three steps.
1. The text already defines "nonwrapping" with the shortest period: the support must fit in the chart about its anchor "of radius less than one tenth of the shortest
   period" [p.44 l.2419-2421]. Only these labels enter the kinetic number eps_kin [p.187]. So eps_kin is read inside a cube of radius R_min/10, on the lift.
2. One step is local (ML1, Prop. 3.1): a label of small diameter is the same function of z, eps_kin and the small input labels on every torus on which it lifts. So the list of
   B_i that is summed to eps_kin is the same list on the torus R and on Q. On Q the text proves that the sum is a scalar. Hence it is the same scalar on the torus R.
3. Labels that wind around a short direction only, and labels that are long without winding, are "wrapping" by definition. No condition is put on their Hessian, they do not enter
   eps_kin, and they are contracted by their support weight e^{a_in d} alone. That weight beats the L^4 fine anchors per OUTPUT CELL. The volume of the torus never enters.

What unequal sides do cost: in COMPARISONS (two shapes, two spacings) the errors are linear in the volume Vol = R_0 R_1 R_2 R_3 = product of the sides, so one needs
Vol e^{-c l} << 1 (l = shortest side that is changed) and Vol a_K^D << 1. That is a restriction on log(L/u), not a loss in the construction.

| Statement (all on tori with unequal sides, shortest side >= R_adm, constants independent of the shape) | Label |
|---|---|
| (R1) prescribed kernels, arrays, matching identities, gap of the slice Hessian | PROVED RELATIVE TO THE TEXT |
| (R2) one step: Theorem 7.1 and its complex version (section 19, recursion (17.3)), same constants | PROVED RELATIVE TO THE TEXT |
| (R3) eps_kin is one scalar; it equals eps_kin of the cube of side R_min; wrapping labels are harmless | PROVED RELATIVE TO THE TEXT |
| (R4) exact reduction of the whole trajectory to that cube; shooting, uniqueness, analytic dependence on the end coupling | PROVED RELATIVE TO THE TEXT |
| (R5) Wilson start data | PROVED RELATIVE TO THE TEXT |
| (R6) unit-scale density >= 0 and e^{-C Vol} <= Z^ <= e^{C Vol} | PROVED RELATIVE TO THE TEXT |
| (R7) reflection positivity, chessboard, transfer operator; exponential moments at the unit scale for sides in 4B N | PROVED RELATIVE TO THE TEXT |
| (R8) N -> infinity at fixed shape | PROVED RELATIVE TO THE TEXT |
| (R9) scalar formula; two shapes at one bare coupling (ML1, P1, P2, B2), with a sharper bound when only some sides change | PROVED RELATIVE TO THE TEXT AND ML1 |
| (R10) two spacings: Theorem A of TWO_CUTOFFS for finite families of shapes | PROVED RELATIVE TO THE TEXT, ML1 AND TWO_CUTOFFS WITH ITS REPAIRS |
| (R11) fields and sources (F5-F7 of B_PROOF, Lemma 23.2, Part II) | OPEN here: not examined |

## 1. Setting

**Torus.** R = (R_0,...,R_3), each R_mu an admitted length: an integer divisible by 4 with R_mu >= R_adm. R_adm is the threshold of [p.196], enlarged once as in ML1 section 1
(R_adm >= 30 and 20(2 C_L r_{m-1} + 1) <= R_adm/a_{m-1} for all m). R_min = min R_mu. No upper bound on any ratio.
Level m: n_mu = n_mu^{(m)} = R_mu/a_m, Gamma_m = n_0 Z x ... x n_3 Z, T_m = Z^4/Gamma_m, n_min^{(m)} = R_min/a_m. Since a_{m-1} = L_m a_m, n_mu^{(m)} = L_m n_mu^{(m-1)}: blocks are the
text's cubes of L^4 sites. n_c = prod n_mu^{(m-1)} = Vol/a_{m-1}^4 output cells, 4 n_c output links.
Q = the cubic torus with side R_min. It is an admitted torus of the text, because R_min is an admitted length.
H = the 384 signed coordinate permutations, H_diag = the 16 sign changes. H_diag maps every T_m to itself. A permutation sigma maps T_n to T_{sigma n}, in general another torus.
d(x,y) = maximum-norm distance on the torus, diam X = max d over X (X always contains the images of all paths, windows, tests and histories of the label [p.43-44]).

**The rule on T_n.** The text puts all choices on the cover: "Paths are specified on the lattice cover, including when their data will be used on a torus" [p.36 l.1992];
"The translation kernels are first constructed without a period" [p.48 l.2686-2687]. We use the same choices (ML1's stipulation S: one translation covariant choice on the cover for paths, ties, hulls,
anchors, lifts, splittings) and periodise along Gamma_m instead of n Z^4.
**Averages over H.** The text averages complete identities over transformed copies: "take each complete transformed additive identity with weight 1/|H|" [p.41 l.2268]. Let C be the set of choices
on the cover and h in H. The transformed copy is the rule with the choices h C h^{-1}. The map h: T_{h^{-1}n} -> T_n is an isometry that sends blocks to blocks and cells to cells, so the
rule with choices h C h^{-1} on T_n is the image of the rule with choices C on T_{h^{-1}n}. Hence:
- it is defined on every T_n, and it obeys every estimate that the rule with choices C obeys on all shapes;
- the average over h of these |H| exact identities for the SAME density on T_n is an exact identity on T_n, although H does not act on T_n;
- the averaged rule F_n satisfies h F_n(D) = F_{hn}(h D) for every h in H and every density D on T_n (equivariance): h (rule with kCk^{-1} on T_n) = (rule with (hk)C(hk)^{-1} on T_{hn}) h, and k -> hk permutes H. The text averages at several stages of the step (exponent identities, rare-event split, trees, channels); each stage
  is equivariant for this reason, hence so is their composition. For h in H_diag, hn = n: honest covariance.

**The class D(T_n)** of densities (7.4) [p.45] at level m. Same norms, same caps, same conditions as in the text, in particular nonwrapping means: inside the chart about the anchor
"of radius less than one tenth of the shortest period" [p.44 l.2420-2421], i.e. radius < n_min/10 in all four directions. One line is changed. The text's "The family is covariant under translations and H" [p.44 l.2467] is replaced by
 (Cov)  E and K are covariant under translations and under H_diag (all labels);
 (Hcov) the *-small labels of E and K, lifted to Z^4, form a family that is covariant under Z^4 x| H.
A label at level m is ***-small** if diam X < kappa_m n_min^{(m)}, where kappa_m = 1/4 + (a_0 + ... + a_{m-1})/R_min. As a_j <= 3^{-j} and R_min >= 30, 1/4 <= kappa_m < 0.30.
**Transplant.** x^Q = the family on Q that has the *-small labels of x (same functions of the links of the lift, all translates) and no others. By (Hcov) and Lemma 1 it is an admissible input
of the text's Theorem 7.1 on Q, with norm <= the norm of x. x^s = the *-small part of x.
Remark on the text: for K it asks only covariance "under translations and reflections" [p.45 l.2486]. But K's enter regular output terms (as exceptional components [p.167 l.10173]), so covariance of E'
under permutations needs that of K too. It holds for the K that the averaged rule constructs ("Incoming K-variants keep their transforming label lists" [p.186 l.11229]). We put it in (Hcov). Harmless wording gap.

## 2. The delicate point (b)

**2.1 Where permutations are used in the vacuum construction (complete list from the reading).**
| Use | Page | Lives on | On T_n |
|---|---|---|---|
| symmetry channels of the kernels, H-average of paths and trees | 38, 41, 75 | cover, one cubic block | unchanged |
| r_2', alpha: one number per level, isotropic quadratic part of the period-LIMIT loop kernel | 43, 99-100, 104-106 | limit of cubic tori (auxiliary) | unchanged: keep the cubic tori |
| the constant obstruction of the two-argument lift vanishes | 41, 184 | cover; needs one reflection only | unchanged |
| covariance of the output families | 186 | the torus itself | (Cov) + (Hcov), 2.4 |
| **sum of the B_i at one root = eps_kin times the metric** | 187 l.11293-11298 | labels of radius < n_min/10 | 2.4 |
| the clover responses of the atoms of A'_base add up to abs(C)^2/2 | 188 l.11328-11335 | "Define this response on the cover even for a winding atom" | unchanged |

**2.2 Lemma 1 (small sets on T_n).** (i) If points of the circle Z/n have pairwise distances <= d < n/3, they lie in one arc of length d.
(ii) A set X in T_n with diam X < n_min/3 has a lift to Z^4 with the same diameter, unique up to Gamma_n; two subsets of X meet iff their lifts inside the lift of X meet.
(iii) A path, or a chain with jumps <= n_min/10, with image in such an X lifts into the lift of X, and it is closed iff its lift is closed (it does not wind in any direction).
(iv) For *-small X the cover number d_r(X) [p.44] is the same on T_n and for the lift. (v) diam X >= D implies d_r(X) >= D/(3r).
(vi) If an output support X' at level m-1 contains the projection pi X of X and X' is *-small, then X is *-small at level m. (vii) A label that is nonwrapping in the text's sense is *-small.
Proof. (i) All points lie within d of a chosen one, so in an arc of length 2d < 2n/3; let p, q be its extreme points of the set, lifted to Z. If q-p > d, then the circle distance <= d forces n-(q-p) <= d,
so q-p >= n-d > 2n/3, impossible. (ii) Apply (i) in each coordinate, n_mu >= n_min. (iii) Consecutive points differ, in the lift of X, by less than n_min/3 in each coordinate, and by at most n_min/10 modulo n_mu;
the two representatives differ by less than n_mu, so they are equal. (iv) ML1 Lemma 2.1: the folding map of the circle onto the arc is used coordinate by coordinate, with n_mu in place of n; it needs arcs of at most n_mu/2+1 sites
and 2r+1 <= n_min. (v) A connected union of d balls has diameter <= d(2r+1). (vi) diam X <= L diam(pi X) + L-1 < L(kappa_{m-1} n_min^{(m-1)} + 1) = kappa_m n_min^{(m)}. (vii) Radius < n_min/10 gives diam < n_min/5. QED

**2.3 Proposition 1 (locality; ML1 Prop. 3.1 for two tori with the same shortest side).** Take one step m -> m-1 on T_n and on Q, at the same z, with inputs whose *-small parts are transplants of each other. Then the lists of
*-small output labels are the same, and so are their coefficients as functions of the links of the lift:
 before removal of constants F_i, F_i(1) and the Hessians B_i of (15.7) are functions of (z, x^s) alone; after the reset the regular ones are Phi(z,x^s) + eps Psi(z), the forced ones Phi(z,x^s,eps), eps = eps_kin.
Proof. This is ML1's proof with Lemma 1 in place of its section 2. It uses three facts. (1) Chains and paths with *-small image do not wind (Lemma 1 (iii); the jumps are <= r/10 and r is far below n_min). (2) Every constituent of a merged label
has its projected support inside the merged support (ML1 Read-off 3), so by (vi) all constituents of a *-small output label are *-small. (3) Overlaps inside a *-small set are read on the lift (Lemma 1 (ii)). Row by row (numbers of ML1's table):
| Rows | Operation | Why the shape is not seen |
|---|---|---|
| 1 | prescribed kernels, arrays, alpha | arrays on the cover; a path label with small image has one lift |
| 2 | Gram matrix, source, windows, C, mean | entries of range r/100, windows r/20, full dependence 15r [p.124]: one lift per entry when n_min >= C_L r |
| 3, 4 | selectors, seeds, required and optional factors | every test and every ordered path is part of the support |
| 5 | component integral | "determined by the recorded local data" [p.146-147]; the tag law is a product over blocks |
| 6, 7 | connected logarithm, exclusions, indicator moves | depend on overlaps only |
| 8, 9 | low-order jets, tensor T, lift T_0, Bianchi step | hulls of radius C_L r, *-small by the period threshold; T sums all translations of SHORT terms, displacements read on the cover |
| 10, 11 | F_i(1), B_i, clover subtraction | label by label; the affine test is made on the lift |
| 12 | eps_kin and the reset | eps is one number; it enters only through the atoms on the cover, the change of beta, and attachments |
The test for nonwrapping is also the same on both tori: it asks whether the radius about the tagged root is < n_min/10, and n_min is the same number. (ML1 compares two DIFFERENT periods, therefore it needs the smaller thresholds 1/20 .. 1/10. Here they are
not needed.) The nonwrapping test is made with "the fixed translation- and H-covariant wrapping test based on the max-norm box about the tagged root" [p.187 l.11291]. QED

**2.4 Proposition 2 (the kinetic number).** Let D in D(T_n) with data (z,x). Then the sum of B_i over the nonwrapping labels with output root o equals eps times the Euclidean two-form metric tensored with the Lie metric, with
 eps_kin(T_n; z, x) = eps_kin(Q; z, x^Q),                                                                                             (2.1)
and the output of the step is in D(T_{n/L}) again: (Cov) and (Hcov) hold at level m-1.
Proof. x^Q is an admissible input on Q. There the text proves: "At each output root the sum of the B_i is absolutely convergent and covariant. It must be a scalar multiple eps_kin of the Euclidean two-form metric", because "reflections kill the off-diagonal components
and axis permutations equate the diagonal ones" [p.187 l.11293-11298]. All labels in this sum are nonwrapping, so *-small (Lemma 1 (vii)); by Prop. 1 the sum on T_n has the same terms. This is (2.1). With the same z and the same eps, Prop. 1 gives: the *-small output labels, regular and
forced, on T_n are the transplants of those on Q. The latter are covariant under H (the text on Q). This is (Hcov) at level m-1. (Cov) is the equivariance of section 1 for translations and h in H_diag. The other conditions (value 0 at the identity, zero affine Hessian of nonwrapping labels, gauge
invariance, inventories) are imposed label by label. QED
*Second proof of (Hcov), without Q.* For h in H the families of F_{hn}(h D) = h F_n(D) and of F_n(D) are to be compared on *-small labels. T_{hn} and T_n have the same shortest side, and hD, D have the same *-small labels by (Hcov) at level m. By Prop. 1 (for these two tori) the *-small outputs agree
up to eps, and before eps exists the B_i agree: so the B-sum is invariant under h, eps is a scalar, and then the *-small outputs of F_n(D) are invariant under h. QED

**2.5 Labels that are not nonwrapping.** On T_n they are of four kinds: winding around a short direction only; winding around a long direction; long in a long direction without winding; radius between n_min/10 and the *-threshold. The text treats all of them in one way:
- Definition. "Every other support is wrapping" [p.16 l.859], "Otherwise it is wrapping" [p.44 l.2421]. No affine condition is imposed ("On a nonwrapping lift, the Hessian ... vanishes" [p.44 l.2464]; "If enlargement makes the label wrapping, that condition is no longer imposed" [p.187 l.11287]). They do not enter eps_kin.
  Their marginal part may be anisotropic. It is not extracted, it stays in E'.
- Contraction. The affine Hessian is used only in "The sharp estimate for small supports" [p.162 l.9925], i.e. for labels with d_{M_f}(X_i) < L^{1/3} [p.162-166]. A label of radius >= n_min/10 has d_{M_f} >= n_min/(30 M_f) > L^{1/3} by the period threshold. For d >= L^{1/3}: "use (13.5) and a spare part of the incoming cover exponent. For the chosen large L,
  that exponential absorbs the L^4 anchor count and a further L^{-1}" [p.166 l.10129-10131]; "For a large or winding support, use (10.30) separately at each coordinate ... This avoids requiring one gauge chart for the whole support" [p.162 l.9901-9904].
- Count. The output cover number is d_r(X') <= c_1(1 + d/L), so input weight against output weight gives e^{-(a_in/2) d}, d >= L^{1/3}, for L large. It has to beat the number L^4 of fine anchors over ONE output anchor (blocks are cubes: the same L^4 on every shape) and one more factor 1/L. It does, as in the text.
  The number of cells of the torus is never summed: all norms are suprema over one anchor or one hit site [p.44-45].
- So the bounds for wrapping labels are uniform in the shape, whatever the ratios. At level m such a label costs at least e^{-a n_min^{(m)}/(30 r)}; this smallness is not needed for the step, only for comparisons (R9).
If one defined "nonwrapping" with each direction's own period, the label set of the B-sum would not be invariant under permutations and eps_kin would become one number per plane. The text's definition avoids this.

**2.6 Proposition 3 (exact reduction to the cube).** Run the construction on the torus R and on Q = Q(R_min) from the same bare coupling beta (real, or complex in the disks of section 19). As long as one of the two trajectories stays in its bands, so does the other, and for all levels m
 z_m^R(beta) = z_m^Q(beta),   (x_m^R)^s = transplant of (x_m^Q)^s,   for every depth N.                                                   (2.2)
Proof. Level N: Lemma 16.1 writes the Wilson weight in labels, "on each label lift before evaluating a winding path on the torus" [p.191 l.11536], and its flag groups, attachments and the section-15 conversion of its short hulls are labelwise; the rule is averaged over H. So (2.2) holds at m = N, with (Hcov). Step: beta' = beta + alpha + eps_kin (15.10) [p.188 l.11351]; alpha is a number
of the period-LIMIT kernel [p.43 l.2374-2381], so it does not depend on the torus; eps_kin agrees by (2.1); the *-small outputs agree by Prop. 1. Downward induction. The bands and the caps for x_m on the torus R follow from (R2). QED
The finite-period error C_L Y e^{-c_L n} of the loop kernel does not appear in beta': in the text it occurs only in the BOUND of Lemma 14.1 [p.180 l.10892-10893], never in a definition.

## 3. Two lemmas on geometry

**Lemma 2 (mesh averages; replaces "R Z^4 \ {0}" in Lemmas 9.3, 9.4 and 4.1 of ML1).** Let f be 2 pi-periodic in each q_mu, analytic and bounded by M for abs(Im q_mu) <= nu. Then
 abs( average of f over the mesh prod_mu (2 pi/n_mu) Z  -  (2 pi)^{-4} int f )  <=  M [ prod_mu (1 + 2/(e^{nu n_mu} - 1)) - 1 ]  <=  C M e^{-nu n_min}   if nu n_min >= 1,   C absolute.          (3.1)
If two shapes n, n' differ only in the directions mu in A, and l_A = min of n_mu, n'_mu over mu in A, the two mesh averages differ by at most C M e^{-nu l_A}, however short the other sides are (nu n_min >= 1).
Proof. The Fourier coefficients obey |f^(k)| <= M e^{-nu |k|_1}, and the mesh average is the sum of f^(k) over k in prod n_mu Z. Summing over k != 0 gives (3.1). For the second claim the modes with k_mu = 0 for all mu in A are common and cancel; the others have some |k_mu| >= l_A, mu in A. QED
So a mesh error on T_n is at most a constant times the one on the cube of side n_min. The number of cells is divided out before the lemma is used ("division by the number R^4 of coarse cells" [p.97 l.5942]).

**Lemma 3 (gap of the slice Hessian; (8.37), (10.17)).** The gap constant c_L of [p.73-74] holds on every T_n with n_min >= C_{J,L}.
Proof. The text controls each non-tree edge by the curl and the averages in a lifted patch of side C_J L and adds the patch inequalities; a cell lies in at most C_L patches. The patches embed if n_min >= C_J. Flat fields with holonomy are included: "the same estimate controls torus cochains with global flat holonomy. Its constant is
independent of the period" [p.74 l.4569-4571]. No step uses equal sides. *Second argument, independent of the patches:* the gap for all large cubic tori and all tree choices gives it on finitely supported vectors on Z^4 for all tree choices, so on l^2(Z^4). For a Gamma_n-periodic choice of trees decompose l^2(Z^4) into Floquet fibres; the fibre at
quasi-momentum 0 is the operator on T_n, and its spectrum lies in the spectrum on l^2(Z^4). QED

## 4. Statements

**(R1) Prescribed data.** PROVED RELATIVE TO THE TEXT. On T_n the metrics, row kernels, response kernels and the arrays r_3, r_4 are the periodisations along Gamma_n of the text's arrays on the cover, r_2 and alpha are the text's numbers and arrays from the period-limit loop kernel (cubic tori, auxiliary). Then:
(a) all identities of Theorems 8.1 and 9.1 between these kernels hold on T_n (classical matching exact through degree four); (b) the finite-period loop kernel differs from the period limit, per coarse cell, by at most C_L Y e^{-c_L n_min} (Y = Upsilon, the loop bound); (c) the slice Hessian has the text's gap; (d) nothing of this depends on ratios.
Modification. (a) The identities are identities of translation invariant multilinear forms with absolutely summable arrays on Z^4 ("universal lattice" [p.39 l.2174]); they may be evaluated on Gamma_n-periodic arguments. In Fourier form: the symbols agree on the whole momentum torus (the text gets this from "density of the meshes" of cubic tori [p.88-89]),
hence on the mesh prod (2 pi/n_mu) Z. Lemma 8.2 (periodisation of absolutely summable kernels commutes with adjoints and products [p.50-51]) is stated for Gamma_in = n_in Z^4; its proof regroups a sum over a group of period translations and uses nothing else about Gamma_in. (b) Lemma 2 in Lemmas 9.3, 9.4. (c) Lemma 3.

**(R2) One step.** PROVED RELATIVE TO THE TEXT. Let the input at level m be in D(T_n) with normalised data x = (E/delta_m, K/w_m), ||x|| <= 1, and z in its band (or in the complex disk of radius r_m of section 19). Then the exact block step gives a density in D(T_{n/L}), z' = z + alpha + eps_kin, with the text's constants:
|eps_kin| <= aa_m, ||x'|| <= 1/4, Lipschitz constants (1/3, 1/(4 r_m)) for x' and (4 aa_m/3, aa_m/r_m) for eps_kin [p.201, 217]; also (13.1), (15.6), the bound of K' and the extra support exponents [p.161, 185, 189].
Proof. eps_kin and all *-small outputs: section 2. For the other labels the estimates of sections 10-15 are estimates per root, hit site, anchor, component or output cell. The torus enters them only in these ways:
| Way | Text | On T_n |
|---|---|---|
| short hulls, windows, charts must lift | period threshold C_{J,L,k} r [p.39, 111, 133, 141, 183] | the same threshold for n_min |
| counts of sites, paths, tags, anchors near one site | "a torus count is bounded by the corresponding full-ball count" [p.157] | a ball of T_n has at most as many sites as a ball of Z^4 |
| cover numbers under projection and enlargement | curves along connected covers [p.46] | the argument does not see the torus |
| sums over winding paths | rooted sums on the cover with lifted length | the same sums |
| gaps (8.37), (10.17) | patches | Lemma 3 |
| Lemma 14.1: (14.5) for the array of short differences | mesh of the R-torus, bound eps_loc + C_L Y e^{-c_L R} [p.180] | the array is a sum of short labels at one root, so it is the SAME array as on Q (Prop. 1, rows 8, 9): (14.5) on Q is the claim. (Or repeat the proof with Lemma 2 and n_c = prod n_mu.) |
| variance over tree tags | <= C n_c eps_loc^2, n_c = R^4 [p.179] | n_c = prod n_mu, used per cell |
| permutations | section 15 | Props. 1, 2 |
| wrapping test | tagged root, n_min/10 | unchanged, 2.5 |
| scalar | per output cell [p.136, 169, 186] | per output cell |
| integrals and label sums "at fixed volume" are finite, holomorphic, continuous | [p.159, 168, 189-190, 216] | T_n is finite; used qualitatively only |
No estimate absorbs a factor (number of cells) by an exponential of the period. This was checked at each occurrence of "period", "torus", "winding", "volume" in l.1200-13110. The complex version uses the closed linear space of families with (Cov) and (Hcov) and the same Cauchy estimates. QED

**(R3) One coupling.** PROVED RELATIVE TO THE TEXT. For input in D(T_n), eps_kin is one number (no index of the plane, of the direction or of the colour), equal to eps_kin of the cubic torus Q(R_min) at the transplanted input (2.1). The definition of "nonwrapping" is the text's own: radius below one tenth of the shortest period, in all directions.
Labels that wind in a short direction only, or are long without winding, are wrapping: they carry no affine condition, contribute nothing to eps_kin, and contract by their weight with constants that do not see the volume or the ratios. (Section 2.)

**(R4) Exact reduction to the cube; trajectories.** PROVED RELATIVE TO THE TEXT. (2.2) holds. Hence, for every depth N: a bare coupling is successful for the torus R with end coupling b iff it is so for the cubic torus Q(R_min); beta_N(R;b) = beta_N(R_min;b); Lemma 16.2 (shooting) [p.196] and Prop. 34.1 (one successful trial for each b in a common disk, analytic in b) [p.340] hold on the
torus R; so do (16.8), beta_m = beta-bar + b_1 s_m (1+o(1)) [p.197] and the band margin of [p.342], uniformly in the shape. All tori with the same shortest side share, at one bare coupling, all running couplings and all *-small labels.

**(R5) Start.** PROVED RELATIVE TO THE TEXT. Lemma 16.1 [p.190-193] holds on every torus R with v_N = 0 (for the unnormalised Wilson weight), start data in D(T_N) and the text's bounds. Modification: none except |Lambda_N| = Vol/a_N^4 and "shortest side" in the threshold; the row identity is taken on each label lift, flag groups and attachments are labelwise,
the short difference goes through section 15 (Prop. 1, rows 8, 9; no constant, no Hessian, no kinetic shift [p.193]).

**(R6) Unit-scale integral.** PROVED RELATIVE TO THE TEXT. At level 0 the lattice is prod Z/R_mu Z. The density rho_0 without its scalar is >= 0, and
 e^{-C Vol} <= Z^_0(R) = int rho_0 dHaar <= e^{C Vol},   the C of [p.197];   the same at level m with Vol/a_m^4.                                                                        (4.1)
Proof. rho_0 is, up to the positive factor e^{-v_0 Vol}, the image of the Wilson measure under positive Markov kernels. Lower bound: restrict each link to a small Haar ball; no plaquette is flagged; the forced gas is 1; the cost is <= C per site. Upper bound: the clipped base has the good sign, the bulk terms are bounded per site, and the forced gas "is bounded by the exponential of its
total absolute site weight" [p.197 l.11887]. Both bounds are sums over sites. QED

**(R7) Reflection positivity, chessboard, transfer operator.** PROVED RELATIVE TO THE TEXT.
(a) The Wilson measure on the torus R is reflection positive for every pair of antipodal parallel seams perpendicular to an axis mu, through sites or through link midpoints: the proof [p.260-261] uses only that R_mu/a_N is even and the half-width is at least two links. The transverse sides are arbitrary.
(b) Let s be a cell side with R_mu/s an EVEN integer for each mu (cubic cells, unequal numbers of cells). Then (23.9)-(23.11) hold with the exponent prod_mu (s/R_mu) = 1/(number of cells) in place of (s/R)^4. The proof of (23.10) treats one axis after the other ("Fix an axis and choose a maximizing assignment with a longest consecutive run of identical slices ... Repeat in the
other axes" [p.261 l.15636-15640]); doubling a run works for any even number of slices, and different axes may have different numbers.
(c) For each axis, say 0, Z = Tr T^{R_0/a_N} with T >= 0 Hilbert-Schmidt on the gauge invariant functions on the slice torus with the other three sides [p.265-266]. (23.16) holds with p_s = R_0/(2s) even.
(d) Sides in 4B N, B odd: tiles of side B have link seams (B/a_N is odd [p.261 l.15600-15607]) and R_mu/B is even. The unit-scale density itself need not be reflection positive; as in TWO_CUTOFFS Lemma 7 (iv) one applies (23.10) to the conditional expectations phi_c = E[f_c given the bare field], f_c functions of the level-0 field in the cores of the tiles. This uses the finite range of the
composed block kernels, their conditional independence and their covariance under reflections [p.37-38, 340 l.20344-20358], all local, and reflections are in H_diag. Result, with the constants of TWO_CUTOFFS: for B >= C d^9 and every set I of rows, E exp(theta sum_I Y_p) <= exp(C |I| B^4 log h), theta = 1 - C(D_1+J_0)/B, on every torus with sides in 4B N.

**(R8) Ultraviolet limit at fixed shape.** PROVED RELATIVE TO THE TEXT. Fix R and b. As N -> infinity the couplings z_m^{N,R}, the data x_m^{N,R} (in norm, all labels) and Z^_0^N(R) converge; the limits are analytic in b; Z^_0(R) > 0.
Modification. The couplings converge because they equal those of the cube (R4, Theorem 19.1 on Q). For the data repeat Theorem 17.4 and Lemma 18.4 on T_R: x_m^N is a contraction image of the levels above it, the error of starting k levels higher is <= 3^{-k}/4, and each finite step converges at a fixed finite torus [p.208-210, 216]. The label spaces are the closed linear spaces given by norm, (Cov), (Hcov) and the
vanishing conditions; orbits under these symmetries are finite, so finite truncations in whole orbits are dense [p.207 l.12525-12540]. r_2, r_3, r_4, alpha converge as arrays without a period [p.204-206]; the cubic tori of arbitrarily large period used there stay auxiliary ("The large periods in this comparison concern the auxiliary kernel alone" [p.206 l.12504]). The integral is a
continuous function of the data on finitely many links, and the denominator is positive by (4.1) [p.268 l.16041-16050].

**(R9) Scalar, and two shapes at one bare coupling.** PROVED RELATIVE TO THE TEXT AND ML1.
(a) *Formula.* Z_beta(R/a_N) = exp(Vol v_0^N(R)) Z^_0^N(R),  v_0^N(R) = sum_{m=1}^N a_{m-1}^{-4} w_m^R(z_m, x_m),
 w_m^R = -4 log Z_{z kappa} + (3L^4+1) log s_g - (1/(2 n_c)) log det A_flat^R - sum_{o_i = 0} F_i(1)      (per output cell; |E'| = 4 n_c and N_nt = (3L^4+1) n_c on every shape).
(b) *Same shortest side.* At one bare coupling, with r = r_{m-1}, D* = R_min/(12 r a_{m-1}):
 | w_m^R(z,x) - w_m^Q(z,x') | <= 2 C_L e^{-c_L R_min/a_{m-1}} + 2 M_m e^{-a D*}  if x, x' have the same *-small part;    | v_0^N(R) - v_0^N(Q(R_min)) | <= Lambda(R_min).                      (4.2)
 Lambda the function (8.1) of ML1, Lambda(l) <= e^{-c l} for large l. Proof. The first two terms of w_m are the same number. Determinant: ML1 Lemma 4.1 with Lemma 2. Constants: *-small labels agree (Prop. 1); any other label has diam >= n_min/4, so d_r >= D*, and the rooted sums of ML1 Lemma 4.2 are bounded on each torus. By (R4) there is no difference of z_m to pay for. Sum over m. QED
(c) *Only some sides change.* Let R, R' differ only in the directions mu in A, and l_A = min of R_mu, R'_mu over mu in A. Then at one bare coupling
 | v_0^N(R) - v_0^N(R') | <= 3 Lambda(l_A),     also when the common sides are much shorter than l_A.                                                                                  (4.3)
 Proof. If R_min = R'_min, all z_m and eps_kin agree exactly by (R4). Call a label A-small if its extent in each direction mu in A is < kappa_m l_A/a_m. It lifts to the partial cover Z^A x prod_{mu not in A} Z/n_mu, which is the same for R and R'. Lemma 1 holds in the coordinates mu in A, supports are monotone, and the wrapping test uses the same number n_min/10. So the proof of
 Prop. 1 gives, by induction from the start data downward, that A-small labels are the same functions on both tori. The scalars then differ only by labels of A-extent >= l_A/(4 a_{m-1}) (cover number >= l_A/(12 r a_{m-1})) and by the modes with some k_mu != 0, mu in A (Lemma 2, second claim); this is <= Lambda(l_A). If R_min != R'_min, the smaller of the two is attained in a direction of A, so l_A = min(R_min,R'_min),
 and one goes R -> Q(R_min) -> Q(R'_min) -> R' with (4.2), ML1 for the two cubes, (4.2). QED
(d) *Different shortest sides, R_min <= R'_min.* ML1 (a)-(e), P1 and P2 hold for the pair R, R' with theta_m(R_min), U_m(R_min), Lambda(R_min); Delta_m is the norm of the difference over the labels that are R_min-small in the sense of ML1 Def. 2.3. In particular at one bare coupling |z_m - z'_m| <= (20/17) U_m(R_min), and = 0 if R_min = R'_min. Proof: by (R4) couplings and small labels are those of the
 two cubes; the scalars are compared by (b) and ML1 (c), (c'). QED
(e) *Limit (B2 for shapes).* Let c_1,...,c_q be real, R^(1),...,R^(q) shapes with sum c_i Vol_i = 0, l <= min_i R^(i)_min admitted. Then sum c_i log Z_beta(R^(i)/a_N) at beta = beta_N(l;b) converges as N -> infinity, locally uniformly in b (|b - beta-bar| <= r_b/2, U_0(l) small as in P1), and the limit is continuous in b. Proof: sum c_i Vol_i v_0^N(R^(i)) = sum c_i Vol_i (v_0^N(R^(i)) - v_0^N(Q(l))); each
 difference is a sum over m with a summable bound that does not depend on N and b, and each term converges at fixed shape (the finite matrix A_flat^N converges with a common gap; the F_i(1) have a common summable bound [p.208-210, 216]); the integrals converge by (R8). QED
(f) *Example.* p(n;w) = 2 log Z(n,w) - log Z(2n,w): shapes (n,w) and (2n,w), c = (2,-1), A = {0}, l_A = n. The scalar part of p is at most 6 Vol Lambda(n), Vol = n w_1 w_2 w_3 in units of the unit scale. It is small as long as log(w_1 w_2 w_3) << c n. This holds also for w_j < n.

**(R10) Two spacings at one family of shapes.** PROVED RELATIVE TO THE TEXT, ML1 AND TWO_CUTOFFS WITH ITS REPAIRS (its Read-offs 2-4 are inherited).
*Theorem A for shapes.* Use a schedule S* (sections 1 of ML1 and TWO_CUTOFFS with the repairs: eta_j -> 0, k_0 >= 7, constants of (s2), (s3) as in CHECK-2619). For every D < 2 there are C, K_1 and an odd B, independent of the shapes, of N, K and h, such that: let c_i be real, all sides of R^(1),...,R^(q) in 4B N, sum c_i Vol_i = 0, l = min_i R^(i)_min >= C s_K, C max_i Vol_i a_K^D <= 1,
|h - beta-bar| <= eps(l), N >= K >= K_1. Then L_N = sum c_i log Z_{beta_N(l;h)}(R^(i)/a_N) obeys
 | L_N - L_K | <= C a_K^D sum_i |c_i| Vol_i.                                                                                                                              (4.4)
For p: shapes (u,w), (2u,w), c = (2,-1): |p_N - p_K| <= C u w_1 w_2 w_3 a_K^D, if u, w_j >= C s_K and C u w_1 w_2 w_3 a_K^D <= 1 (physical units).
In lattice units at spacing a_K, with a_K = exp(-(1+o(1)) C_0 beta): the volume n_0 n_1 n_2 n_3 may be as large as c a_K^{-(4+D)} = exp((4+D-o(1)) C_0 beta), D < 2, and the short side has to be at least C s_K/a_K. This is the range of (*) in SETUP.
Proof = the proof of TWO_CUTOFFS with these changes.
- Lemma 1 (kernels of two depths): arrays on the cover, no torus. Unchanged.
- Lemma 2 (depth-K chain in depth-N rules at level m_1): cover identities, label by label; "the subtracted clovers add up to zero" is an identity at one root on the cover. So coupling and scalar do not move on any shape, and the rewritten *-small labels are the same on R and Q(R_min).
- Lemma 3' (two readings): by Prop. 3, applied to each of the two sets of rules from level m_1 down, z_j and z~_j on the torus R are those on Q(R_min). So |z_j - z~_j| <= 6 U_j(R_min) is the cubic statement, and the chain in depth-N rules exists on R because it exists on Q(R_min).
- One step in difference form, Lemma 5: norms over all labels of T_R, constants of (R2). Unchanged. Lemma 4: the pairing i -> i* (inversion about the anchor) is needed only for labels with d_{M_f} < L^{1/3}; the others are contracted by their weight and stay unpaired. The labels with d_{M_f} < L^{1/3} are *-small, so the pairing and the extra average over h in H are done on the lifts, exactly as on Q. (Cov) and (Hcov) are kept.
- End couplings: all chains at beta_N(l;h) and beta_K(l;h) end within C U_0(l) <= e^{-c l} <= a_K^4 of h ((R4), P1 between cubes, Lemma 3').
- Scalars: for each depth sum c_i Vol_i v_0(R^(i)) = sum c_i Vol_i (v_0(R^(i)) - v_0(Q(l))), at most C sum |c_i| Vol_i Lambda(l) <= a_K^4 sum |c_i| Vol_i for l >= C s_K (each depth keeps its own rules; below level m_1 the depth-K chain uses the common rules, as in TWO_CUTOFFS section 5).
- Lemma 6 (filling a field): boxes of radius <= R_min/4; needs R_min >= C a^{-1/2}, a = eps t_0 a fixed number; mesh: cut each circle Z/R_mu into intervals of lengths in [2^k, 2^{k+1}) separately; the extension over 2-, 3-, 4-cells is local and uses pi_0 = pi_1 = pi_2 = 0 of G. Holonomies around short directions are no obstruction: outside the marked set the field is kept, inside the transports on the mesh edges are free.
- Lemma 7 (i)-(iii): per site and per tile. (iv): (R7)(d). Prop. 8: counts of connected sets of n sites <= C^n on any torus, forced sums per site; the identities (6.2), (6.3) are finite identities. Prop. 9: needs C_h Vol_i delta_K <= log(3/2) for each i, which is the condition C max Vol_i a_K^D <= 1. QED

**(R11) Not examined: OPEN.** Fields and sources on unequal tori: F5-F7 of B_PROOF, Lemma 23.2 and 23.4, Theorem 4.2, Part II. (The chessboard and the vacuum input they use are (R7) and (R2); I expect no new difficulty, but I did not read them for this purpose.) Shapes with a side below R_adm: not claimed.
*Sheared tori* R^4/Lambda with a period lattice Lambda that is not a product (they appear for traces with a translation, SETUP): also OPEN. Lemma 1 (iv) uses the product form (folding map per coordinate), only the inversion -1 acts on every such torus, and reflection positivity is lost in some directions. Lemma 1 (ii), Lemma 2 and
Lemma 3 have obvious versions with the shortest vector of Lambda, so I see no obstruction for the step itself, but nothing is written out.

## 5. The facts quoted by ML1, B_PROOF (sections 1-5) and TWO_CUTOFFS (with repairs)

"Uses" refers to the letters of the task: (a) equal sides, (b) permutation symmetry of the torus, (c) volume or a period-dependent constant, (d) momentum lattice, (e) limit along cubic tori, (f) wrapping conditions.
| Fact | Quoted by | Pages | Uses | On unequal sides |
|---|---|---|---|---|
| density class (7.4), norms, supports, flags | ML1 1, 2; B 5.4; TC 6 | 43-46 | a, b, f | class D(T_n) of section 1; R2, R3 |
| block kernel, its range, conditional independence, reflection covariance | ML1 1; TC Lemma 7 (iv), Read-off 5 | 37-38, 340 | b | rule covariance; for (R7)(d) only reflections: unchanged |
| recursion beta' = beta + alpha + eps_kin | ML1 1; B 5.1 | 188 | b, e, f | R3 |
| alpha, r_2' from the period limit; the finite-period error is only in a bound | ML1 1; B 5.1 | 43, 76, 104-106, 179-180 | d, e | cubic tori stay auxiliary; R1 |
| translation kernels and arrays live on the cover | ML1 1; B 5.1 | 36, 48, 50-51, 60, 69, 75-76, 88-90 | d | R1 |
| finite period against period limit, (7.2), Lemma 9.3 | B 5.1 | 43, 76, 93 | c, d, e | error e^{-c n_min}, Lemma 2 |
| schedule fixed before the period; R_adm; list of periods | ML1 1, 12; B F1; TC 1 | 14, 22, 194-196, 215 | a, c | lower bounds only; R_min >= R_adm |
| slice gap (8.37), Lemma 10.5, gap of the cut flat matrix, tree independence of det A_flat | ML1 Lemma 4.1 | 73-74, 122-123, 136, 175 | c | Lemma 3 |
| local constructions of sections 10, 11 | ML1 rows 1-5; B 5.1 | 111-148 | c, f | thresholds on n_min; R2 |
| positive tree estimate, connected logarithm, exclusions | ML1 rows 6, 7; Lemma 4.2 | 157-160 | c | per site; unchanged |
| contraction (13.1), (13.5), (13.13); affine conditions | TC 3, Lemmas 3, 4 | 161-166 | f | 2.5; unchanged |
| low-order jets, Lemma 14.1, tensor T, lift | ML1 rows 8, 9 | 166-185 | c, d | same array as on Q; R2 |
| F_i(1), B_i, eps_kin, clovers, reset | ML1 rows 10-12; TC Lemma 2, Read-off 4 | 186-189 | b, f | R3 |
| scalar: (11.3), r = -1 constants, v - sum F_i(1) | ML1 (1.1), 6; B (4.1) | 136, 169, 186, 189 | a, c | per cell; R9 |
| the text says nothing about the scalar (F8) | B F8 | 47, 212, 340 | c | supplied by ML1, R9 |
| Lemma 16.1, v_N = 0 | ML1 7; B 4; TC | 190-193 | a | R5 |
| shooting, uniqueness, analytic dependence, beta_m = beta-bar + b_1 s_m (1+o(1)), band margin | B F2, P1; TC 4, Cor. B | 196-197, 340-342 | a | R4 |
| recursion (17.3), Lipschitz constants, sum aa_m/r_m | B 5.1; ML1 5; TC 3 | 200-201, 215-217 | c | R2 |
| Theorems 17.4, 18.2, 19.1, Lemma 18.4: convergence at fixed period | B 4, P2, B2; ML1 6 | 201, 204-210, 212-216 | a, c, e | fixed shape; R8 |
| metric (17.1), recursion of the arrays | TC Lemma 1, Read-off 2 | 40, 198-200, 204-206 | none | R1, R10 |
| e^{-Cn} <= integral <= e^{Cn}; continuity of the integral | B 4, 5.3; TC Lemma 7 (iii) | 197, 268 | c | R6 |
| reflection positivity, chessboard (23.9)-(23.10) | B F3; TC Lemma 7 (iv) | 260-261 | a, c | R7 |
| transfer operator, slab operators (23.16) | B F3, F4 | 265-266 | a | R7(c) |
| one-cell bound, point correlations, limiting hierarchy (F5-F7) | B 3 | 19, 262, 270, 352, 377-381, 389 | fields | R11: not examined |
| vacuum bounds hold at a higher support exponent | B 5.1 (remark only) | 337 | c | "the sum of weighted vacuum-component bounds over supports meeting any prescribed site is at most" w_k [p.337 l.20170-20172]: per site, unchanged |

## 6. List of places

Every occurrence found by reading l.640-13130 (pp. 14-217), 15430-16062, 20180-20770, and by a search for period, torus, winding, volume, signed, permutation, reflection in l.1200-13110.
**N** = no change needed; **C** = change needed (what is changed is said, the argument is in the section named). No entry "does not go through". Quotes were compared with the text by a program (section 7).

**Definitions, sections 3-5**
| Place | Type | | Comment |
|---|---|---|---|
| "The admitted periods form an unbounded list of integers divisible by four." [p.14 l.732-733], [p.22 l.1187-1188] | a, c | C | each R_mu is admitted; only R_min >= R_adm is needed |
| "At cutoff N and period R, the lattice is" (a_N Z/RZ)^4 [p.14 l.733-734] | a | C | prod_mu (a_N Z/R_mu Z) |
| "A support is nonwrapping if its full torus image, including its paths, fits in the unique lifted chart about its anchor of radius less than one tenth of the shortest period." [p.16 l.857-858] | f | N | already the shortest side; the chart is H-invariant |
| "with the bare parameter beta_N allowed to depend on both variables" [p.22 l.1189-1190] | a | N | it depends on the shape through R_min only (R4) |
| Hyp. 5.4: "Tile an even-period cutoff torus by axis-aligned cubes of physical side s, an integer number of cutoff steps, with R/s even." [p.26 l.1440-1441] | a | C | R_mu/s even for each mu; R7(b) |
| Hyp. 5.2, 5.6: "At fixed period R, require" x_i - x_j not in RZ [p.26 l.1423]; "On a torus use the periodic distance" [p.28 l.1560] | a | - | positions of fields only; not needed here |

**Section 7 (the step, the class)**
| Place | Type | | Comment |
|---|---|---|---|
| "The tori have RL fine sites and R coarse sites in each direction" [p.36 l.1982-1983]; "There are R= R/a_m-1 coarse sites and RL_m fine sites per side." [p.38 l.2102]; "The admitted torus has LR fine sites and R coarse sites per side." [p.110 l.6739] | a | C | notation: n_mu, L n_mu |
| "Paths are specified on the lattice cover, including when their data will be used on a torus." [p.36 l.1992]; "On a torus, kernels and lifts act on periodic data while their path labels retain every winding." [p.39 l.2179-2180] | d, f | N | cover rule, any period lattice |
| "Distances in the support norms below are the maximum of the coordinate distances on the torus" [p.36 l.1994] | a | N | coordinatewise |
| "The root tests and order averages give covariance under gauge transformations and under the signed coordinate group H." [p.38 l.2071-2072] | b | C | covariance of the rule: T_n -> T_{sigma n} (section 1); honest covariance for H_diag |
| "independently across blocks with a law invariant under reflections and permutations" [p.38 l.2077] | b | N | law on one cubic block |
| "Admit only periods large enough that every finite local formula used at this step can be evaluated in its covering-lattice region." [p.39 l.2142-2143] | c, f | C | condition on n_min; lower bound only |
| "translation invariant on the universal lattice" [p.39 l.2174-2175] | d | N | |
| "take each complete transformed additive identity with weight 1/\|H\|" [p.41 l.2268] | b | C | average over the choices h C h^{-1} on the cover (section 1) |
| "Invariance under each component reflection forces this four-tensor to vanish" [p.41 l.2291-2292] | b | N | Laurent tensor on the cover; reflections only |
| "before periodization" [p.42 l.2308] | d | N | |
| "The quadratic slice Hessian is positive on every periodic slice, with bounds depending on L." [p.42 l.2349-2350] | c | N | Lemma 3 |
| "through degree four agree, on every admitted period, with those of" [p.43 l.2364] | d | N | R1(a) |
| "The Hessian varies the active slice coordinates with B fixed, and the trace is over that finite-period coordinate space" [p.43 l.2371-2372] | d | N | T_n in place of the cubic torus |
| "Compute first at finite period, then take the period limit at fixed L to obtain the Fourier kernel." [p.43 l.2374-2375] | e | N | defines alpha, r_2' once, with cubic tori |
| "the difference of finite-period and limiting coefficients tested against any unit-amplitude external plane waves, per coarse site, bounded by" C_L Y e^{-c_L R} [p.43 l.2384-2385] | c, d | C | e^{-c_L n_min}, Lemma 2 |
| "Supports and anchors transform covariantly under lattice symmetries, retaining the finite shifts needed to express transformed orientations." [p.43 l.2410-2412] | b | N | rule on the cover |
| "On a torus these are torus covers in native units." [p.44 l.2418-2419] | f | N | Lemma 1 (iv) |
| "A support is nonwrapping when its complete torus image, including every path, fits in the unique lifted chart about its anchor of radius less than one tenth of the shortest period. Otherwise it is wrapping." [p.44 l.2419-2421] | f | N | 2.5 |
| "The support includes the physical image of every winding path and dependence history, with seam crossings retained." [p.44 l.2422-2423] | f | N | |
| "On a nonwrapping lift, the Hessian" ... "vanishes on every pair of affine link fields" [p.44 l.2464-2466] | f | N | condition only for radius < n_min/10 |
| **"The family is covariant under translations and H, acting by permutations of labels."** [p.44 l.2467-2468] | b | C | (Cov) + (Hcov), section 1 |
| "is covariant under translations and reflections, including their actions on labels" [p.45 l.2486-2487] | b | C | (Cov) + (Hcov) for K |
| "the number of sites at the current lattice level, and let v be its per-site scalar log normalization" [p.45 l.2527-2528] | c | C | \|Lambda\| = prod n_mu; v per site |
| "odd L makes this assignment unique, also on the torus" [p.46 l.2550] | a | N | |
| "traverse a connected fine cover by a curve of length" C M_f d(X) [p.46 l.2559-2560] | c, f | N | does not see the torus |
| "Uniformly in the admitted tori and couplings, the Markov kernel sends" [p.46 l.2583] | a, c | C | R2 |
| "retains translation, lattice-symmetry, and gauge invariance" [p.46 l.2585] | b | C | (Cov) + (Hcov), Prop. 2 |
| "The per-site scalar v' retains the actual normalization; the theorem makes no thermodynamic or large-volume assertion about it." [p.47 l.2615-2616] | c | N | R9 |
| "At fixed period, suppose the input families vary continuously in their norms" [p.47 l.2619] | c | N | fixed shape |

**Section 8 (linear kernels)**
| Place | Type | | Comment |
|---|---|---|---|
| "The translation kernels are first constructed without a period; every periodized path-dependent kernel retains its lifted path and true length in all bounds." [p.48 l.2686-2688] | e | N | |
| "These identities also hold on a torus whose fine period is L times its coarse period, at each momentum in the discrete coarse mesh." [p.50 l.2785-2787] | d | N | mesh prod (2 pi/n_mu) Z |
| Lemma 8.2: "If the input has n_in sites per period, let Gamma_in = n_in Z4 be its period-translation lattice" [p.50 l.2836] | a, d | C | Gamma_in = prod n_mu Z; proof uses "period translations" only |
| "extend to every momentum fiber, both before and after periodization" [p.58 l.3502] | d | N | |
| "on all coordinates and on arbitrary tori" [p.69 l.4218] | a, d | N | |
| "All patch choices and identifications extend to every admitted period; the calculation can be performed on the cover and then applied to periodic inputs." [p.73 l.4501-4502]; "Thus, on every admitted period and including harmonic inputs" [p.73 l.4517] | c, d | N | |
| "We obtain a period-independent estimate at each fixed L by controlling a non-tree edge with the local curl" [p.73 l.4534-4535]; "these patches have finite size and overlap multiplicity at most C_L" [p.74 l.4563]; "The admitted period condition allows the lifted patches and extensions used above, so the same estimate controls torus cochains with global flat holonomy. Its constant is independent of the period" [p.74 l.4569-4571] | c | N | Lemma 3 |

**Section 9 (matching, loop kernel)**
| Place | Type | | Comment |
|---|---|---|---|
| "we establish this matching through fourth order on every admitted period" [p.75 l.4628] | d | N | R1(a) |
| "Coefficient arrays and their paths are defined on the lattice cover and then periodized." [p.75 l.4644-4645]; "the complete oriented channel is periodized together" [p.75 l.4647-4648] | b, d | N | |
| "on the real mesh of each admitted period, the difference from the limiting quadratic coefficient" [p.76 l.4718-4719] | c, d | C | e^{-c_L n_min} |
| "All patches are considered first on the cover; the admitted-period condition ensures that distinct sites in each such patch remain distinct" [p.79 l.4858-4859]; "The lifted incidence counts also hold after periodization because the admitted periods keep every site of the local patches distinct." [p.82 l.5059-5061] | c, f | C | n_min >= C |
| "Periodizing those coefficients, including those of the inverse, and sampling the real finite mesh gives the actual periodic matrix and its inverse." [p.85 l.5273-5274] | d | N | |
| "This will allow a single coefficient array on the cover to supply all finite-period corrections." [p.88 l.5448-5449]; "Ward and channel identities can be checked on every finite mesh and passed to the universal analytic symbols by density of the meshes and analytic continuation." [p.89 l.5466-5468] | d, e | N | identity of symbols on the whole momentum torus, so on every product mesh |
| "The output base action is gauge invariant and H-symmetric. The stationary germ has the same symmetries" [p.89 l.5474-5475] | b | N | symmetry of the cover arrays |
| "cubic matching on every admitted period" [p.89 l.5507]; "The output now agrees through degree four on every admitted period" [p.90 l.5536] | d | N | R1(a) |
| "It is independent of Phi and respects unsigned axis permutations." [p.92 l.5694-5695] | b | N | auxiliary determinant, used for the limit kernel only |
| Lemma 9.3: "As the output side length R tends to infinity through admitted periods at fixed L,J and fixed universal data" [p.93 l.5730-5731]; "the corresponding finite kernel differs from its limit by at most" C_L e^{-c_L R} [p.93 l.5735-5736] | c, d, e | C | limit: cubic tori kept; error on T_n: Lemma 2 |
| "division by the number R4 of coarse cells gives a normalized sum over internal mesh momenta" [p.97 l.5942-5943] | a, d | C | n_c = prod n_mu, product mesh |
| "The difference between the mesh average and the integral contains only the modes in RZ4 \{0}" [p.97 l.5960-5961] | d | C | modes in prod n_mu Z minus 0, Lemma 2 |
| Lemma 9.4: "At real points of an admitted external mesh, its finite symbol differs from that limit by" C_L e^{-c_L R} [p.98 l.5988] | c, d | C | Lemma 2 |
| "The fine reference also respects unsigned axis permutations." [p.99 l.6060-6061]; "The same mesh-to-integral argument gives" K_ref [p.99 l.6051] | b, e | N | limit kernel, cubic tori |
| **"these axis identities pass from the finite meshes to the limiting precision"** [p.99 l.6086]; "There is one real coefficient alpha such that" K^(2) = alpha [K']^(2) [p.100 l.6112-6113] | b, e | N | isotropy of alpha is a statement about the limit kernel only; on T_n the same number alpha is used |
| "Its momentum jets through order two vanish by (9.41) and the preceding Ward and symmetry argument." [p.105 l.6402-6403]; "After the lift and per-site pairing, the remaining coefficient error is at most" C_L e^{-c_L R} [p.106 l.6475-6476] | b, c, e | N, C | r_2' unchanged; error e^{-c_L n_min} |
| "These statements retain the exact finite-period classical matching" [p.106 l.6503]; "Replacing the internal momentum mesh by its integral has exponentially small error" [p.109 l.6688-6689]; "All matching statements remain the same identities on every admitted real period." [p.109 l.6714] | d | N, C | dependence on kappa; Lemma 2 |

**Sections 10, 11 (local Gaussian integration, expansion)**
| Place | Type | | Comment |
|---|---|---|---|
| "Products and adjoints of the full or truncated transported kernels are their counting-space products on the torus. Their absolute path estimates come from the cover even when torus locations coincide." [p.110 l.6771-6773] | d | N | |
| "A signed-coordinate transformation acts on the entire oriented construction" ... "We then average the transformed terms." [p.110 l.6776-6778] | b | C | average over transformed choices (section 1) |
| "Work first in a rectangular cover patch of side n" ~ JL, "contained in the admitted torus without identifications" [p.111 l.6833-6834] | c, f | C | n_min >= C |
| "to the cover or admitted torus before applying it" [p.117 l.7312] | d | N | |
| "The oriented kernels and truncations determine these sets geometrically, and the sets transform with translations and H." [p.119 l.7455-7457] | b | N | rule on the cover |
| "Let D denote the fixed data and sigma D their image under a signed-coordinate transformation." [p.121 l.7571] | b | N | intertwines T_n and T_{sigma n}; used through equivariance |
| "The bounds are uniform in Sigma, the shared samples and history, the period, and UF" [p.123 l.7647]; "on a fixed-L rectangular patch about each active fine link" [p.123 l.7649-7650] | c | N | gap (10.17): Lemma 3 |
| "Thus the distance is read periodically and divided by L. These windows transform exactly under signed lattice symmetries." [p.124 l.7742-7743] | b, f | N | windows are cubes of radius r/20 |
| "physical link blocks on the torus" [p.125 l.7828]; "these envelopes are uniform in V, the period apart from position displacements" [p.127 l.7940-7941] | c | N | ball counts |
| "These identities hold exactly for periodized kernels as well." [p.130 l.8089]; "or kept on the original torus with every kernel and lattice operation periodized" [p.131 l.8134-8135]; "These global matrix estimates may be applied after extending the fixed local gauge to the torus" [p.131 l.8168] | d | N | |
| "On a finite admitted torus, apply the Markov block of" ... "Translated and H-transformed copies retain their own labels." [p.133 l.8252-8256] | b | C | copies of choices, section 1 |
| "We choose the period large enough that the cover hulls used by the short rules lift injectively." [p.133 l.8276-8277] | c, f | C | n_min >= C r |
| "Let N_nt be the number of non-tree positive fine bonds on the torus; this number is independent of the tree choice." (11.3) [p.136 l.8412-8413] | a, c | N | N_nt = (3L^4+1) n_c on every shape |
| "The admitted periods contain these hulls at the small-X_i threshold." ... "winding or failure of the chart-diameter condition would require" C M_f d "to be comparable to the input period" LR [p.141 l.8700-8703] | f | C | comparable to the SHORTEST input side; so labels with d < L^{1/3} lift |
| "Average the transformed copies of this ordered identity over H when symmetry requires it." [p.142 l.8735]; "average the complete protected exponent identity over its finitely many transformed copies" [p.143 l.8818-8819] | b | C | section 1 |
| "The short-indicator bound and admitted periods ensure that the hull fits in a lift. The label retains its full H and translation conventions." [p.142 l.8778-8779] | b, f | C | n_min |
| "uniformly in period, tags, and localization radius" [p.144 l.8863] | c | N | |

**Sections 12, 13 (gas, contraction)**
| Place | Type | | Comment |
|---|---|---|---|
| "These per-root sums cover winding paths and identifications of distinct anchors on the torus." [p.149 l.9182-9183]; "The bound holds on the periodized torus with every required fixed coarse-position moment." [p.150 l.9226] | c, f | N | rooted sums on the cover |
| "These bounds justify differentiation under the integral for one component at fixed period." [p.154 l.9461]; "the bounds are uniform in the remaining V and the admitted period by the complete support rule" [p.154 l.9480-9481] | c | N | |
| "retain a result anchor as part of the label together with its translated and H-transformed images" [p.156 l.9582-9583] | b | N | labels of the rule |
| "a torus count is bounded by the corresponding full-ball count" [p.157 l.9614-9615]; "C bounds the number of sites in a r-ball" [p.157 l.9632] | c | N | |
| "At fixed volume, the sum of component hits over physical sites is finite" [p.159 l.9717-9718] | c | N | qualitative |
| "For a large or winding support, use (10.30) separately at each coordinate with the same anchor o and the same marginal" [p.162 l.9901-9902] | f | N | 2.5 |
| "All positions remain in the injective lift." [p.163 l.9948]; "a constant link field on this lift is the gradient of a linear site function extended periodically outside the tested sites" [p.165 l.10087-10088]; "Extend these data outside the lift to the torus while keeping the tested coordinates." [p.166 l.10100] | f | N | local |
| **"There are L4 fine anchors above one output anchor."** ... "that exponential absorbs the L4 anchor count and a further L-1" [p.166 l.10128-10131] | c, f | N | per output cell, cubic blocks; 2.5 |

**Section 14 (low-order coefficients)**
| Place | Type | | Comment |
|---|---|---|---|
| "Finally, Fourier tests on the real periodic momentum mesh compare the sums" [p.166 l.10146] | d | N, C | product mesh; or use the array from Q |
| "At fixed thresholds and period, the integrals and label sums define holomorphic functions" [p.167 l.10194] | c | N | qualitative |
| Lemma 14.1: "On the given torus, sum all translations, placements, and paths, reading relative placements in the unique cover patches of the short labels" [p.170 l.10351-10352] | c, d | N | the array is the same on T_n and Q |
| "fixed-L bounds uniform over the admitted periods" [p.171 l.10386]; "The gap (8.37) is real and uniform in both tree choice and period" [p.171 l.10398-10399] | c | N | Lemma 3 |
| "This conclusion holds on each torus, before comparison with the period-limit loop symbol." [p.173 l.10534] | d | N | finite-dimensional algebra |
| "Compare the cut coefficients with (14.8) at fixed L and scale on each R-torus." [p.173 l.10539-10540]; n_c = R^4 (14.10) "Thus the ordinary scalar coefficient is measured per output cell" [p.174 l.10573] | a, c | C | n_c = prod n_mu |
| "have a physical-counting gap c_L > 0 and an exponential Schur bound independent of r, uniformly in period and tags" [p.175 l.10632-10634] | c | N | |
| "on the same arbitrary admitted torus" [p.177 l.10743] | c, d | N | |
| "The first line bounds the error per output cell for both coefficients." [p.179 l.10829]; "Expose the" n_c "independent physical block tags successively" [p.179 l.10856] | c | C | variance <= C n_c eps_loc^2 with n_c = prod n_mu, divided by n_c |
| "Test the per-volume comparison with polarized coarse-mesh plane waves whose momenta sum to zero modulo the period." [p.180 l.10891-10892]; "The second term is the finite-period loop error." [p.180 l.10895]; "The sum has R4(n-1) terms, so the bound on the multiplier bounds each coefficient without a volume loss." [p.180 l.10911-10912] | a, c, d | C | (prod n_mu)^{n-1} terms, same cancellation; or take the array from Q |
| "The admitted period is chosen with R > 2R_rel, and by a sufficiently large fixed factor to absorb the loop mesh error" [p.180 l.10915-10916] | c, f | C | n_min > 2 R_rel |

**Section 15 (curvature terms, coupling, reset)**
| Place | Type | | Comment |
|---|---|---|---|
| "They are real scalar kernels invariant under color and the signed-coordinate group H" [p.181 l.10959-10960]; "The arrays, the m-valued labels, and the scalar labels may all be made H-symmetric by averaging each complete additive identity" [p.182 l.11023-11024] | b | N | short arrays on the cover |
| "For n = 2, the tensor at identity momentum may also be made exactly H-symmetric" [p.183 l.11080] ... "The period threshold of" 7.1 "includes the finitely many stage hulls and indicator translations, so the lifted coefficients are unambiguous." [p.183 l.11085-11086] | b, f | N, C | cover; n_min |
| "the possible constant obstruction is fully antisymmetric and vanishes under that symmetry at identity momentum" [p.184 l.11099-11100] | b | N | cover; one reflection is enough |
| "The translation and H covariance uses the choices already fixed in the sector construction." [p.186 l.11215]; "Incoming K-variants keep their transforming label lists" [p.186 l.11229-11230] | b | C | equivariance (section 1), (Hcov) |
| "Thus this extraction changes the per-site scalar" [p.186 l.11239] | c | N | sum over one anchor |
| "For a nonwrapping label, test its Hessian on affine coarse log-link fields" u_1, u_2 "on the chosen lift." [p.186 l.11250-11251]; "No periodic affine field is needed on the whole torus." [p.187 l.11266] | f | N | |
| "Every label still nonwrapping after enlargement has zero affine Hessian. If enlargement makes the label wrapping, that condition is no longer imposed. Labels already wrapping are unchanged." [p.187 l.11287-11289]; "Use the fixed translation- and H-covariant wrapping test based on the max-norm box about the tagged root." [p.187 l.11291-11292] | b, f | N | the box has the shortest side in all directions |
| **"At each output root the sum of the B_i is absolutely convergent and covariant."** ... "In the two-form indices, reflections kill the off-diagonal components and axis permutations equate the diagonal ones." [p.187 l.11293-11297] | b | C | Prop. 2: same sum as on Q |
| "Define this response on the cover even for a winding atom." [p.187 l.11321]; "The response sum at each root is exactly" \|C\|^2/2 [p.188 l.11328] | b, f | N | cover identity |
| "even at the ends of arbitrarily long or winding paths" [p.188 l.11377] | f | N | |
| "Fix a finite period and a closed positive coupling band." [p.189 l.11409]; "Constants at this step may depend on the fixed volume and component." [p.189 l.11432-11433] | c | N | continuity only, fixed shape |

**Sections 16-19 (start, schedule, limit)**
| Place | Type | | Comment |
|---|---|---|---|
| "For every admitted period and bare coupling" [p.190 l.11469]; "The admitted period gives unique lifted short placements" [p.193 l.11617]; "to include every mp- and rp-stencil and the shifts under H" [p.193 l.11632] | b, f | C | n_min; shifts on the cover |
| "For the Wilson probability measure, v_N = -\|Lambda_N\|-1 log Z_W" [p.193 l.11651-11652] | c | N | \|Lambda_N\| = prod |
| "Take the physical period R to be an integer divisible by four." [p.196 l.11789]; "all cover and representability requirements at a transition are bounded by" C_L r_{m-1} [p.196 l.11791]; "The resulting R_adm covers every step, top startup, and any additional finite period lists of this form." [p.196 l.11802-11803] | a, c | C | each R_mu divisible by 4, R_min >= R_adm; no upper bound occurs |
| Lemma 16.2: "For every admitted R and finite cutoff depth N, one may choose a bare Wilson coupling whose admitted trajectory reaches" beta-bar [p.196 l.11804-11807] | a | C | R4 |
| "is uniform over finer cutoffs and admitted periods" [p.197 l.11876], bounds e^{-C n}, e^{C n}, n = (R/a_m)^4 | c | C | n = prod n_mu; proof per site, R6 |
| "In particular it gives fixed-period convergence on every discrete momentum mesh including zero." [p.199 l.12006] | d | N | |
| "Fix one admissible physical period throughout." [p.200 l.12129] | a, c | C | fix one shape; R8 |
| "The meshes of arbitrarily large fixed admissible periods are dense in the real momentum torus" [p.205 l.12469-12470]; "Choose a rational real coarse momentum p that belongs to an unbounded sequence of admitted meshes at this step" [p.206 l.12496-12497]; "The large periods in this comparison concern the auxiliary kernel alone." [p.206 l.12504] | d, e | N | cubic tori kept as auxiliary |
| "restricted throughout to the linear subspaces with the indicated support, normalization, symmetry and covariance conditions" [p.206 l.12532-12535]; "Finite-label truncations in whole symmetry orbits are consequently dense." [p.207 l.12538-12539] | b | C | (Cov), (Hcov): linear, closed, finite orbits |
| "no estimate is being based on ignoring a path which winds around the finite torus" [p.207 l.12553-12554] | f | N | |
| "constants for continuity here may depend on" L_m, "thresholds and period" [p.208 l.12635-12636]; "Winding or placement classifications and any local hull enlargement are fixed by the common-list geometric choices." [p.209 l.12686-12687]; "the fixed-level represented vacuum data converge at each fixed period" [p.210 l.12712] | c, f | N | fixed shape |
| "We use no assertion of zero-freeness of an interacting torus partition function." [p.213 l.12853-12854] | c | N | |
| **"This use of domination relies on fixed period, where only finitely many anchors enter the sum over supports that hit a site. The map bounds uniform in period instead require local summation"** [p.216 l.13042-13044] | c | N | the uniform bounds are local; only the limit N -> infinity is at fixed shape |

**Sections 23, 34 (chessboard, transfer operator, end coupling)**
| Place | Type | | Comment |
|---|---|---|---|
| "Every admitted R is an integer in the reference units" a_0 = 1 "and is divisible by four." [p.260 l.15576] | a | C | each R_mu |
| "Take two parallel antipodal seams perpendicular to a coordinate axis." [p.260 l.15579-15580] | a | N | only this axis matters |
| "tile the torus by equal-axis cubes with R/s even" [p.261 l.15600-15601]; (23.9) with exponent (s/R)^4: "The exponent is the reciprocal of the number of cells." [p.261 l.15619] | a, c | C | R_mu/s even for each mu; exponent prod (s/R_mu) |
| "In each axis its orientation parity is the cell-index difference modulo two from the initial cell. These rules agree for every ordering of the axes and around the period." [p.261 l.15621-15622]; "Fix an axis and choose a maximizing assignment with a longest consecutive run of identical slices" ... "Repeat in the other axes; these copies preserve the constancies already obtained." [p.261 l.15636-15640] | a | N | axis by axis |
| (23.11): "Translate the homogeneous product for" F_u "by one site while keeping the tiling orientation fixed." [p.262 l.15650] | a | N | one axis |
| "choose one coordinate axis as time" [p.265 l.15876]; "The partition integral is" Tr T^{R/a_N} [p.266 l.15895]; "is an even integer" p_s = R/(2s) [p.266 l.15903] | a | C | T^{R_0/a_N}, slice torus with the other sides; p_s = R_0/(2s) |
| "all sums including vacuum terms and their finite-volume product gas are continuous in those norms" [p.268 l.16043-16044]; "is strictly positive by the fixed-level partition bound" [p.268 l.16049-16050] | c | N | fixed shape, (4.1) |
| "the predictor, site and bond tags, and independent noises needed for a link output lie within" C(J_m+1)a_{m-1} [p.340 l.20347-20348]; "their sampled choices are conditionally independent given the fine field" [p.340 l.20351-20352] | - | N | used in (R7)(d) |
| Prop. 34.1: "At each fixed admitted period and cutoff there is only one successful real trial for each b near" beta-bar [p.340 l.20375-20376]; "independent of cutoff and period" [p.340 l.20381] | a, c | C | R4 |

## 7. What this rests on, what is open, checks

**Inherited, not re-proved.** The estimates of the text (sections 7-19) on cubic tori. ML1: stipulation S and S', Read-offs 1-3 (bound for the constants F_i(1) before subtraction; reset with a free complex eps; no operation drops a constituent's support). TWO_CUTOFFS: Lemma 6, Prop. 8, Read-offs 2-4, repairs of REFEREE and CHECK-2619.
**New here, for a referee, in order of weight.**
1. Prop. 1 with the threshold 0.30 n_min instead of ML1's 1/10. Used facts: jumps <= r/10, monotone supports, one nonwrapping test n_min/10 on both tori.
2. The reading of the H-average as an average over CHOICES on the cover (section 1). It is what [p.110 l.6776-6778] says; it matters because permutations do not act on T_n.
3. (Hcov) for K as well as E.
4. (4.3), the comparison with only some sides changed (partial cover). Used only to have the error e^{-c l_A} when the common sides are shorter than l_A.
5. The completeness of section 6 is a claim about reading, not a proof.
**Limits.** (i) All comparison errors are linear in the volume. So "ratios unbounded" holds for the construction and its constants, while a comparison needs Vol Lambda(l_A) and Vol a_K^D small. (ii) The unit-scale integral itself is only bounded by e^{+-C Vol}; nothing is said about its dependence on the shape. (iii) R11.
**Checks run** (all small, under the lock; none is a proof). (1) rect-construction/check_shapes.py, log check_shapes.log (pure Python, floating point, 5 s; one complete run, after two starts that aborted at once: a missing shell command, and a zero pivot in the bisection for the eigenvalue, cured by another starting interval): free abelian step with L = 3, tree slice, A = d1*d1 + Q*Q, exact Bloch average over the mesh of unequal tori.
2D, distance of the per-cell log det from its value on 40 x 40: sides (n,n), (n,2n), (n,4n), (n,10n) give for n = 3: 1.3e-5, 1.5e-5, 1.5e-5, 1.5e-5; n = 4: 2.4e-6, 1.0e-6, 1.0e-6, 1.0e-6; n = 6: 3.1e-9, 1.5e-9 (three times); n = 8: 5e-12, 3e-12 (three times). So the error is set by the shortest side and does not grow with the ratio.
Smallest eigenvalue between 0.166 and 0.172 on all 20 shapes. 3D: (3,3,3) 3.8e-3, (3,3,12) 2.5e-3; (4,4,4) 3.1e-4, (4,4,12) 2.1e-4; (5,5,5) 2.9e-5, (5,5,10) 1.9e-5. One side varied at fixed short sides (2,2), n_0 = 2, 4, 6, 8, 12, 16: successive changes 2.1e-2, 1.5e-4, 1.7e-6, 2.2e-8, 4.7e-12: decay in the side that is changed, as in (4.3).
It tests Lemma 2 and Lemma 3 only.
(2) rect-construction/check_covers.py, log check_covers.log: Lemma 1 (iv) with r = 0 in 2D on tori 6x18, 8x22, 5x24, 10x14, exact Steiner search: 160 random cases, 0 differences between torus and lift; control with arcs longer than half a side: different in 24 of 40, as it must be.
The gas and Prop. 1 were checked by reading only.
(3) rect-construction/check_quotes.py compares every quotation and page/line number in this file with cym.txt: 0 mismatches. rect-construction/raw_places.txt is the raw reading log (superseded by section 6).
