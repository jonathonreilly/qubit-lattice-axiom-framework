# The interacting return: (GD-T-1) part (b) (FINISH row 1962)

Date: 2026-11-30. Author: Claude (Fable 5.2), laptop lane. Status: finished 2026-11-30; author only, not checked by another model. Research-stage working state; this note grants no status.

Labels: PROVED, CITED, ARGUED, GUESSED on every claim.

Credit. The release, its account and its floors: Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text). The block renormalization group and ultraviolet stability: Tadeusz Balaban. Each use below names its source.

## 0. Result in brief

**(GD-T-1) part (b) is NOT PROVED for the Wilson law and NOT REFUTED. No explicit y_a. No band endpoint moved.**

What this note proves (author only; hand proofs; no Lean; one float guide script, not a proof step):

1. Theorem BUMP (section 3). One explicit gauge-invariant law has the two exact bounds that rows 1949 and 1955 prove for the Wilson law ((GD1), and the temporal-frame bound TG for all four axes), hence all their corollaries on file, and also the open candidate (AREA-TG) for all rectangles. (Not claimed for this law: reflection positivity, and Theorem TG* of row 1955.) Its k-th block image has plaquettes with q >= (11/96) min(l^2/y, 4), l = L^k, on a set of positive density. So no property that follows from these three can be the (H_y) of (GD-T-1). The rates y/l^4, y/l^3, y/l^2 of the three tools are sharp up to constants. This turns a part of the ARGUED reach claim of row 1955, section 6.3, into a theorem.
2. Theorem WN (section 4). In the linear abelian setting (GD-T-1) holds in full, with (H_y) = the white-noise bound, y' = L^(D-4) y, y_a = 0 and explicit s_0, c_0. Its members include interacting laws: every density exp(-(y/2)|dA|^2 - Psi(A)) with Psi convex and even (given Prekopa's theorem, CITED). This is a twin. It reads no group.
3. Theorem SD (section 5). For any law and any vector field X on the fine fields, (c) at scale k follows from three first-order facts: X contracts the coarse action G at rate at most 2(1 + eta), div X >= -n, and the conditional mean of -X.S given the coarse field is at least 2(1 - eta) G - m/y. The third fact is a statement on the untilted Wilson law only. In the abelian model it holds with eta = 0 and gives the same constants as Theorem WN. For SU(2) it is OPEN; it is the same object as (E1) of row 1859.

## 1. Repo search and first consideration of the attack

- Section opened 2026-11-30 (laptop). Each item is ARGUED unless a later section proves it.

**Read in full:** `library/gap-gdt-fable.md` (row 1955), `library/gap-wpar-fable.md` (row 1949), `library/gap-wpar-class-astra62.md` (row 1959). **Read in part:** FINISH rows 1464, 1847, 1859, 1874, 1878, 1924, 1950 to 1962 (RESULT texts); `library/gap-band-ledger-opus.md`, notes of 2026-11-30; `library/sa-index/chunk-07.md` L150-L170; headings of `library/gap-wpar-astra62.md` and of the checks 1954 and 1961; `library/gap-weak-step2-fable.md` section 3 (the block map).

**Greps before calling anything new** (library file counts): Brascamp 50, Prekopa 18, data processing 48, Renyi 57, Bakry 171, Schwinger-Dyson or loop equation 141, virial 49 (the hits are the level-flow statements (VIR), another object), Yaffe 109 (the Simon-Yaffe perimeter bound is on file: rows 1145, 1460 and `library/gap-su2-cell2-astra62.md` L208), "constant curvature" 20 (Remark OPT and its uses), "white-noise bound" 4 (rows 1949, 1955 and their checks), "GD-T" (rows 1949, 1955, 1959 and checks only). I found no statement of Theorem BUMP, of Lemma ORB, of the convex members of Theorem WN, or of the criterion of Theorem SD for (GD-T).

**What (b) is.** By Lemma ORBIT (row 1949, 2.1; check 1954: holds as labelled inclusions) the largest possible (H_y) is "all block images satisfy (c) with labels y - j delta_2". So (GD-T-1) is equivalent to (GD-T) with these labels (Lemma MAX, section 2). Any shorter (H_y) must be a property that a proof can carry through one block step.

**Roads weighed, and where each stops.**

| Road | What it would give | Where it stops |
|---|---|---|
| Domination or divergence classes: mu <= e^(c vol) x reference, or a Renyi divergence bound to a reference family; data processing keeps them under a block step | return for free, (c) by Hoelder | the reference family must return itself; with a Wilson reference the error per step is of order 1 per cell (rows 1953, 1959: order-y non-plaquette terms), and the triangle inequality adds L^4 per step. A strong data-processing constant below L^(-4) would be needed; that is the contraction of irrelevant terms, the effective action again |
| A relaxation map: an injective T with S(T U) <= S(U) - s sum_W q(V_P) + c/y per plaquette and Jacobian >= e^(-c per plaquette) | (c) in one line | pointwise it needs the cross term between the rough field and the smooth move to be small; its sup is of order l^2 Phi^2/sqrt(y), so l^4 below y (regime I). The integrated form is Theorem SD |
| Chessboard for the block law | reduces every W to the periodic pattern | the corner-based block of row 1859 is not symmetric under coarse site reflections; and the periodic pattern is the hard case anyway (row 1955, section 2) |
| Conditional slices: given the half-time flat variables of Theorem TG*, the time slices are independent and each is a pinned 3D field | Brascamp-Lieb for slice functions, a route to (DAV) | a regime II tool; the pinned weight is convex only where spatial plaquettes are not large; it does not smear the time-like sides (row 1955, 9.3) |
| Convex classes (Prekopa, Brascamp-Lieb) | exact return with y' = y | holds for abelian non-compact laws (Theorem WN). SU(2): the Wilson action is not convex in any chart, and a class with fixed stiffness contradicts the expected running |
| Exponential moments of sharp loops | a property that is easy to state | Simon-Yaffe (on file): a sharp loop has cost of the order of its perimeter over y; Theorem BUMP: the true rates do not see a coherent field |
| Schwinger-Dyson with a coarse dilation field | (c) from first moments | Theorem SD; the open input is the conditional virial inequality (S3') |

**Decision.** I found no proof of (b) for the Wilson law. Three things could be proved and are new on file: the no-go for every property implied by the tools on file (section 3), the complete abelian twin with interacting members (section 4), and the first-moment reduction (section 5). I wrote these.

## 2. What part (b) asks (logic; PROVED)

Notation. T is one cell-averaged polar block step of side L (row 1859, section 3: blocks B(y) = y + [0, L)^4; comb paths Gamma(y, x) that move first in direction 0, then 1, 2, 3; V_c = polar part of the mean W_c). q(u) = 1 - Re u. A law mu "satisfies (c) at label y" if E_mu[exp(s_0 y sum_(P in W) q(U_P))] <= exp(c_0 |W|) for every set W of plaquettes.

**Lemma MAX (PROVED; logic).** Fix s_0, c_0, y_a, delta_2, L. Let (H*_y) be: "for every j >= 0 with y - (j - 1) delta_2 >= y_a or j = 0, the law T^j mu satisfies (c) at label y - j delta_2". Then (H*_y) has (b) and (c). Every (H_y) that has (b) and (c) implies (H*_y). So (GD-T-1) holds for some (H_y) if and only if the Wilson law at y has (H*_y) for every y >= y_a.
Proof. (c) is the case j = 0. (b): if mu has (H*_y) and y >= y_a, then T mu has (H*_(y - delta_2)), because T^j (T mu) = T^(j+1) mu and the labels agree. Conversely let (H_y) have (b), (c). By induction T^j mu has (H_(y_j)) with y_j >= y - j delta_2 as long as the earlier labels are at least y_a, and (c) at a larger label implies (c) at a smaller one (the left side grows with the label). QED

**Remark K (PROVED from Theorem BV of row 1955; check 1961 HOLDS).** A fixed number of steps is free. For k <= K, Theorem BV gives E[exp(s_K y sum_W q(V^(k)_P))] <= exp(c_K |W|) with s_K = 1/(2 (B_L M_L)^K), c_K = 2 (B_L/M_L)^K, because s_K <= s_k and c_k <= c_K. So the first K images of the Wilson law satisfy (c) at the label y itself, with (s_0, c_0) = (s_K, c_K), for every y > 0. The content of (GD-T-1) is that s_0 and c_0 do not depend on the number of steps, which is about (y - y_a)/delta_2. 
**Remark MULT (PROVED from (GD1) of row 1949 and Lemma POLAR of row 1955).** (GD-T-1) holds with a multiplicative decrement: y' = y/B_L^2 (L = 2: y/784), s_0 = 1/2, c_0 = 2, y_a = 0. Take (H_y) to be: "E[exp(y sum_p t_p q_p)] <= exp(4 sum_p t_p) for all weights 0 <= t_p <= 1/2". (a): (GD1) and -2 log(1 - t) <= 4 t on [0, 1/2]. (c): t_p = 1/2 on W. (b): by Lemma POLAR, sum_P t'_P q(V_P) <= sum_p t_p q_p with t_p = B_L sum_P t'_P beta^P_p <= B_L M_L/2 and sum_p t_p <= B_L^2 sum_P t'_P. Put theta = 1/(B_L M_L) and y_1 = theta y. Then E[exp(y_1 sum_P t'_P q(V_P))] <= E[exp(y sum_p theta t_p q_p)] <= exp(4 theta B_L^2 sum_P t'_P) = exp(4 (B_L/M_L) sum_P t'_P). Jensen's inequality with the power M_L/B_L < 1 gives the bound exp(4 sum_P t'_P) at the label y' = y_1 M_L/B_L = y/B_L^2. QED (Laws that charge the set where some r_c = 0 are left out; the Wilson law and its images do not charge it, Lemma A of row 1859.) This is Theorem BV in class form. The reach is log y steps. The task is the additive decrement.

- 2026-11-30T18:53Z (date -u at the append): sections 0 to 2 written.

## 3. The properties on file contain no returning property (PROVED)

Rows 1949 and 1955 prove two exact properties of the Wilson law, and row 1955 names a third as an open candidate. This section builds one law that has all three, and whose block images have coherent plaquettes. The construction extends Remark OPT of row 1949 from the diagonal bound to the temporal-frame bound, and from sharp loops to the block variable itself.

### 3.1 The three properties

Lattice: a torus with even periods N_0, ..., N_3, all multiples of L^k. A law is a probability measure on the link fields.

- **(P-GD)_y** (this is (GD1) of row 1949): E[exp(sum_p t_p y q_p)] <= prod_p (1 - t_p)^(-2) for all 0 <= t_p < 1.
- **(P-TG)_y** (this is the statement of Theorems TG and TG-inf of row 1955, asked on the torus): for every axis mu taken as time, every window of T < N_mu consecutive layers, with the temporal frame anchored at the first layer of the window, and every family of vectors h_(t,l) in R^4: E[exp(y sum <h_(t,l), K_(t,l)> - (y/2) sum |h_(t,l)|^2)] <= 1. Here K_(t,l) = phi_(t,l) - phi_(t+1,l), and |K_(t,l)|^2 = 2 q of the plaquette over the link l between the layers t and t+1 (row 1955, 4.1).
- **(P-AR)_y** (this is (AREA-TG) of row 1955, 6.2, an open candidate for the Wilson law): for every R x T rectangle C in every plane and 0 <= s < 1: E[exp(s y q(U_C)/(R T))] <= (1 - s)^(-2).

These results of rows 1949 and 1955 follow from (P-GD)_y and (P-TG)_y for any law: (GD2) to (GD4), Theorems FS and BV (with the deterministic Lemmas N and POLAR), (TG1), (TG2) and Theorem FS-T. (PROVED there; I re-read the proofs for this use: each reads the law only through (GD1) or through the statement of Theorem TG.) Not covered: Theorem TG* of row 1955 (sources carried by the flat variables of one half-time slice); it is a statement on the transfer operator, and I do not know whether the law of 3.4 has an analogue. For the Wilson law on one torus (P-TG)_y is not proved; row 1955, 9.1 proves it for limit states. This section does not need it: the no-go grants the three properties.

**Orbit laws.** For a fixed field U let nu_U be the law of U^g, with g_x independent Haar variables at all sites and U^g(l) = g(start) U(l) g(end)^(-1). nu_U is gauge invariant. Every gauge-invariant function has the value at U with probability one.

### 3.2 Lemma ORB: when an orbit law has the three properties (PROVED)

Call a stack the set of the plaquettes of one orientation (mu i) over the translates of one i-link along the axis mu, restricted to a window.

**Lemma ORB.** Let U be any field (abelian or not).
(i) If y q_p(U) <= 2 for every plaquette, then nu_U has (P-GD)_y.
(ii) If y sum_(p in stack) q_p(U) <= 1/3 for every stack, then nu_U has (P-TG)_y.
(iii) If y q(U_C) <= 2 R T for every R x T rectangle C, then nu_U has (P-AR)_y.

Proof. (i) and (iii): the left sides are numbers, and e^(2t) <= (1 - t)^(-2) for 0 <= t < 1, because -log(1 - t) >= t.

(ii) Fix the axis and the window. A gauge transformation g turns the transport P from the anchor layer to the layer t into g(anchor, x) P g(t, x)^(-1). So phi_(t,l)(U^g) = gamma_x phi_(t,l)(U) gamma_(x')^(-1), with x, x' the ends of the spatial link l and gamma_x = g(anchor layer, x). The gamma_x are independent Haar variables. Hence K_(t,l)(U^g) = gamma_x K_(t,l) gamma_(x')^(-1), with K = K(U) fixed vectors.

Split the spatial links into six classes: direction i (three choices) and parity of the coordinate x_i of the start site. The periods are even. Two different links of one class share no site. By Hoelder's inequality with six factors,

    E[exp(y sum_(t,l) <h_(t,l), gamma_x K_(t,l) gamma_(x')^(-1)>)] <= prod over the classes c of ( E[exp(6 y sum_(l in c) sum_t <h_(t,l), gamma_x K_(t,l) gamma_(x')^(-1)>)] )^(1/6).

In one class the links use disjoint pairs of sites, so the expectation is a product over l. For one link write <h, gamma K gamma'^(-1)> = <gamma, h gamma' conj(K)> (inner product of quaternions; Re(ab) = Re(ba)). So sum_t <h_(t,l), gamma K_(t,l) gamma'^(-1)> = <gamma, w>, with w = sum_t h_(t,l) gamma' conj(K_(t,l)) and |w| <= sum_t |h_(t,l)| |K_(t,l)| <= |h_l| kappa_l^(1/2), where |h_l|^2 = sum_t |h_(t,l)|^2 and kappa_l = sum_t |K_(t,l)|^2 = 2 sum_(p in stack of l) q_p.

For gamma uniform on S^3 and z >= 0: E[exp(z gamma_0)] = sum_(j >= 0) (z^2/4)^j/(j! (j+1)!), because the density of gamma_0 = cos(theta) is (2/pi) sin^2(theta) and the integral of sin^2 cos^(2j) over [0, pi] is pi (2j)!/(2 4^j j! (j+1)!). Since 2^j <= (j+1)! for every j >= 0, the sum is at most sum_j (z^2/8)^j/j! = exp(z^2/8). With z = 6 y |w|:

    E_gamma[exp(6 y <gamma, w>)] <= exp(36 y^2 |w|^2/8) <= exp((9/2) y^2 |h_l|^2 kappa_l),   for every value of gamma'.

So the left side of (P-TG) without its last factor is at most exp((9/2)(1/6) y^2 sum_l |h_l|^2 kappa_l) = exp((3/4) y^2 sum_l kappa_l |h_l|^2). This is at most exp((y/2) sum |h|^2) when y kappa_l <= 2/3 for every l, that is when y sum_(stack) q_p <= 1/3. QED

Reading. The temporal-frame bound allows any field whose plaquette action is summable along every line of every axis, with a small sum. It does not ask more. A coherent field in a box of side lambda passes it when y lambda f^2 is small.

### 3.3 Theorem CC: the block image of a constant-curvature field (PROVED)

Let J be a fixed imaginary unit quaternion. An abelian field is U_l = exp(J a_l) with a real 1-cochain a. Write F = da for the real 2-cochain, F_(rho mu)(x) = a_rho(x) + a_mu(x + e_rho) - a_rho(x + e_mu) - a_mu(x) = -F_(mu rho)(x). For a path, U(path) = exp(J a(path)), with a(path) the signed sum of a along the path.

**Theorem CC.** Fix a plane (mu_0 nu_0), a real f with L^2 |f| < 2 pi, a coarse site y (a fine site in L Z^4) and a coarse plaquette P at y in a plane (mu nu). Let Q(P) be the set of the fine sites y + [0, 2L - 1] in the directions mu, nu and y + [0, L - 1] in the two other directions. Suppose that on Q(P) the field is abelian with F_(mu_0 nu_0) = f and F = 0 for the other five planes, on every plaquette with all corners in Q(P). Then the four coarse links of P have r_c > 0, they are V_c = exp(J a'_c) with real numbers a'_c that depend on the link c only, and

    V_P = exp(J L^2 F_(mu nu)):   exp(J L^2 f) if (mu nu) = (mu_0 nu_0), and 1 for the other five planes.

Proof. Let c = (y', mu) be one of the four coarse links of P (so y' is y, or y plus L times a unit vector of the plane of P; the letter mu now names the direction of c), and x in B(y'). Put theta_(c,x) = a(Gamma(y', x)) + a([x, x + L e_mu]) - a(Gamma(y' + L e_mu, x + L e_mu)), so h_(c,x) = exp(J theta_(c,x)). All links used, and all plaquettes named below, lie in Q(P). As in step (b) of Lemma POLAR (row 1955, section 5) follow the path Gamma(y', x) step by step. A step in the direction mu changes nothing. A step in a direction rho other than mu, at the site x_(j-1), adds the sum of a around the 1 x L rectangle in the plane (rho mu) at x_(j-1). For real cochains this sum is exact (Stokes): it is sum over i in [0, L) of F_(rho mu)(x_(j-1) + i e_mu). So

    theta_(c,x) - theta_(c,y') = sum over the steps of Gamma(y', x) in directions rho != mu of sum_(i < L) F_(rho mu)(x_(j-1) + i e_mu).

With the constant curvature this is L f (x_(mu_0) - y'_(mu_0)) if mu = nu_0, it is -L f (x_(nu_0) - y'_(nu_0)) if mu = mu_0, and 0 otherwise. Hence, with the sign + for mu = nu_0 and - for mu = mu_0,

    W_c = exp(J theta_(c,y')) L^(-1) sum_(j < L) exp(+-J L f j) = exp(J (theta_(c,y') +- L (L - 1) f/2)) sin(L^2 f/2)/(L sin(L f/2)).

The last factor is positive because L^2 |f|/2 < pi (it is 1 for f = 0). So r_c > 0 and V_c = exp(J a'_c) with a'_c = theta_(c,y') +- L (L - 1) f/2, and a'_c = theta_(c,y') for mu outside the plane. The shift is the same for the two coarse links of one direction in a coarse plaquette, so it cancels there. The four numbers theta_(c,y') are the sums of a along the sides of the L x L loop at y. Their signed sum is the sum of F over the L^2 plaquettes of the loop. QED

**Corollary CC-k (PROVED).** A link of the j-th block lattice at the coarse site Y, in the direction mu, is a function of the fine links with both ends in L^j Y + ([0, 2 L^j - 1] in the direction mu) x ([0, L^j - 1] in the other directions). (Induction on j: the extents E_j along the link and T_j across it satisfy E_j = max(L^(j-1)(2L - 1) + T_(j-1), L^(j-1)(2L - 2) + E_(j-1)) and T_j = max(L^(j-1)(L - 2) + E_(j-1), L^(j-1)(L - 1) + T_(j-1)), with E_0 = 1, T_0 = 0; the solution is E_j = 2 L^j - 1, T_j = L^j - 1.) So a plaquette of the k-th block lattice at the fine site z, in the plane (mu nu), is a function of the fine links in the box Q_k(z) = z + [0, 2 L^k - 1] in the directions mu, nu and [0, L^k - 1] in the two others. If the fine field is abelian in Q_k(z) with constant curvature f in one plane and 0 in the others, and L^(2k) |f| < 2 pi, then by Theorem CC applied k times the plaquette is exp(J L^(2k) F_(mu nu)). (Induction: the plaquettes of the (k-1)-th block lattice with all corners in the set Q(P) of the last step have their own boxes Q_(k-1) inside Q_k(z), by the same count; so the (k-1)-th block field is abelian there, with the real cochain a' and constant curvature L^(2(k-1)) f.)

Guide check (not a proof step): `ym4d-return/cc_bump_guide.py` builds the field of 3.4 with a pseudo-random gauge transformation and applies the block map with quaternions. For (L, k, f) = (2, 1, 0.05), (2, 2, 0.03), (3, 1, 0.02), (2, 1, 0.7) the plaquettes inside the box agree with 1 - cos(L^(2k) f) to 7e-16 and the other planes give q below 5e-16. Output "PASS".

### 3.4 Theorem BUMP (PROVED)

**The field.** Let l = L^k and lambda = 4 l. Take a torus with N_1 a multiple of 16 l, N_2 a multiple of 8 l, and N_0, N_3 multiples of 4 l (all even). Let c(x_1) = min(x_1, lambda) for 0 <= x_1 <= N_1/2 and c(x_1) = lambda - min(x_1 - N_1/2, lambda) for N_1/2 <= x_1 < N_1; c is periodic. Put

    a_2(x) = f c(x_1) if 0 <= x_2 < lambda (mod N_2), and a_2(x) = 0 otherwise;   a_0 = a_1 = a_3 = 0;   U^(f) = exp(J a).

Then F_12 = f on the box 0 <= x_1, x_2 < lambda, F_12 = -f on the box N_1/2 <= x_1 < N_1/2 + lambda, 0 <= x_2 < lambda, and F = 0 on all other plaquettes (a_2 does not depend on x_0, x_3, and F_12(x) = a_2(x + e_1) - a_2(x)).

Convention. For a law that charges the set where some r_c = 0, the block step gives V_c a fixed value there (say 1). Nothing below depends on this choice: on the plaquettes that the theorem names, r_c > 0 by Theorem CC.

**Theorem BUMP.** Let y > 0, L >= 2, k >= 1 with l = L^k >= 3, and f = min(1/(2 l sqrt(y)), 1/l^2). The orbit law nu of U^(f) has (P-GD)_y, (P-TG)_y and (P-AR)_y. For the nine sites z with z_1, z_2 in {0, l, 2l}, and every z_0, z_3 in l Z, the plaquette of the k-th block field at z in the plane (1 2) has, with probability one,

    q(V^(k)_P) = 1 - cos(l^2 f) >= (11/96) min(l^2/y, 4).

So the k-th block image of nu satisfies (c) at a label y_k only if y_k <= (96 c_0/(11 s_0)) max(y/l^2, 1/4).

Proof. (i) q_p <= f^2/2 and y f^2/2 <= 1/(8 l^2) <= 2.
(ii) Stacks. Along the axis 1, over a 2-link: at most 2 lambda plaquettes with q = 1 - cos f <= f^2/2, so the sum is at most lambda f^2 <= 4 l/(4 l^2 y) = 1/(l y) <= 1/(3 y). Along the axis 2, over a 1-link: at most lambda such plaquettes. All other time-like plaquettes have q = 0.
(iii) Rectangles. In a plane other than (1 2) the holonomy is 1. In the plane (1 2) the flux is f times (the number of plaquettes of C in the first box minus the number in the second), so its modulus is at most |f| min(R T, lambda^2), and q <= flux^2/2 <= f^2 R T lambda^2/2 <= 2 R T/y.
By Lemma ORB, nu has the three properties.
The box Q_k(z) of Corollary CC-k lies in the first box for the nine sites (its sites have coordinates at most 4 l - 1 in the directions 1 and 2), and there a_2 = f x_1 is the cochain of constant curvature f in the plane (1 2). Also l^2 f <= 1 < 2 pi. So V^(k)_P = exp(J l^2 f), and this is a gauge-invariant statement, so it holds for U^g. For |u| <= 1: 1 - cos u >= u^2/2 - u^4/24 >= (11/24) u^2. With u = l^2 f = min(l/(2 sqrt(y)), 1) this gives the bound. For W the set of these plaquettes, (c) reads s_0 y_k (1 - cos u) |W| <= c_0 |W|. QED

**The same field with larger f, for fewer properties (PROVED; same proof).**

| Properties asked | Largest f used | q of the block plaquettes at scale l | (c) at the label y_k needs | Theorem on file for this tool |
|---|---|---|---|---|
| (P-GD)_y | 2/sqrt(y), for l^4 <= y/4 | >= 11 l^4/(6 y) | y_k <= (6 c_0/(11 s_0)) y/l^4 | FS, BV: content for l^4 below y d/8 |
| (P-GD)_y, (P-TG)_y | 1/sqrt(12 y l), for l^3 <= 12 y | >= 11 l^3/(288 y) | y_k <= (288 c_0/(11 s_0)) y/l^3 | FS-T: content for l^3 below y d/16 |
| (P-GD)_y, (P-TG)_y, (P-AR)_y | 1/(2 l sqrt(y)), for l^2 <= 4 y | >= 11 l^2/(96 y) | y_k <= (96 c_0/(11 s_0)) y/l^2 | none ((AREA-TG) is open) |

(First row: y q_p <= y f^2/2 = 2. Second row: stack sums at most lambda f^2 = 1/(3 y), and y f^2/2 <= 2.) So Theorems FS and FS-T have the right power of l, and (AREA-TG), if it is proved, gives at most the rate y/l^2.

**Corollary NO (PROVED).** Let (H_y) be a property such that every gauge-invariant law with (P-GD)_y, (P-TG)_y and (P-AR)_y has (H_y). Then (b) and (c) of (GD-T-1) cannot both hold, for any constants s_0, c_0, y_a, delta_2 and any L.
Proof. Suppose they hold. Let k >= 2 be the least integer with L^(2k) >= 192 c_0/(11 s_0). Take y with y > 2 k delta_2, y >= y_a + k delta_2 and y - k delta_2 > 24 c_0/(11 s_0). The law nu of Theorem BUMP has (H_y). By (b), used k times (the labels stay at least y_a), T^k nu has (H_(y_k)) with y_k >= y - k delta_2 > y/2. By (c) and Theorem BUMP, y_k <= (96 c_0/(11 s_0)) max(y/L^(2k), 1/4) <= max(y/2, 24 c_0/(11 s_0)). This contradicts the choice of y. QED

**Corollary SENS (PROVED; what a returning property must see).** Let (H_y) have (b) and (c), let y >= y_a, and let k >= 1 be an integer with y - k delta_2 >= y_a and L^k >= 3. Then the orbit law of the field U^(f) built with l = L^k does not have (H_y) for any f with 24 c_0/(11 s_0 y_a) < (L^(2k) f)^2 <= 1.
Proof. (b) applies k times. q = 1 - cos(L^(2k) f) >= (11/24)(L^(2k) f)^2 on the nine plaquettes per coarse (x_0, x_3), and (c) at the label y_k >= y - k delta_2 >= y_a needs s_0 y_k q <= c_0. QED

Reading (ARGUED). The interval of f is not empty when 24 c_0 < 11 s_0 y_a, that is where (c) has content. The number of allowed steps is about (y - y_a)/delta_2. So (H_y) must reject a coherent curvature of size about y_a^(-1/2) L^(-2k) per plaquette on a box of side 4 L^k, for every such k, while the Wilson law has plaquette fluctuations of size y^(-1/2). To see such a mean against that noise one must add about L^(4k) y_a/y plaquette curvatures in one frame. A property with a tolerance that is fixed in units of the plaquette fluctuation cannot do this. This is the reason, in one line, why (H_y) must hold the effective action at every scale.

Limits of this section. The no-go is for properties implied by the three listed. It does not cover: reflection positivity (nu is not claimed to be reflection positive), Gibbs or effective-action classes (rows 1953 and 1959 treat fixed-range ones), or bounds on smeared observables. It is the statement "the tools on file reach only log y scales" in a proved form, for these tools.

- 2026-11-30T18:57Z (date -u at the append): section 3 written; guide script run (PASS).

## 4. The abelian linear twin: (GD-T-1) holds, with interacting members (PROVED; twin only)

Row 1949, 6.2 proved that the white-noise bound of the non-compact abelian Gaussian model is invariant under the cell-averaged block. This section makes it a property of a law, proves that it returns for every law that has it, and shows that interacting (non-Gaussian) laws have it. So the abelian form of "the interacting return" is a two-line statement. It names what SU(2) lacks.

### 4.1 Setting

Torus Lambda in dimension D >= 2, periods multiples of L. A field is a real 1-cochain A (one component; n independent components change only the exponent in (c)). F = dA. The linear block Q is the block of row 1859 written for phases:

    (Q A)_c = L^(-D) sum over x in B(y) of [ A(Gamma(y, x)) + A([x, x + L e_mu]) - A(Gamma(y + L e_mu, x + L e_mu)) ],   c = (y, mu).

**Lemma W (PROVED here; row 1949, 6.2 quotes the same weights from Lemma T, item 2, of row 1859).** d'Q = omega d, with omega_(P,p) = L^(-D) #{ t in [0, L)^D : p in S(y + t) } >= 0 for the coarse plaquette P at y, where S(z) is the sheet of the L x L loop at z in the plane of P. Every row sum is L^2. Every column sum is L^(2-D).
Proof. Fix the offset t = x - y in the four coarse links of P. The comb paths cancel in pairs (each Gamma(y', y' + t) occurs once with each sign). What remains is the sum of A around the L x L loop at y + t, that is the sum of F over S(y + t). Row sum: L^(-D) L^D L^2. Column sum: the sites z = y + t run over all fine sites once as (y, t) varies, and p lies in S(z) for L^2 sites z of its plane. QED

**(WN_y).** A law of A has (WN_y) if E[exp(y <c, F>)] <= exp((y/2) |c|^2) for every real 2-cochain c.

### 4.2 Theorem WN

**Theorem WN.**
(1) Return. If a law has (WN_y), its image under Q has (WN_(y')) with y' = L^(D-4) y. In D = 4: y' = y.
(2) Clause (c). If a law has (WN_y), then for every set W of plaquettes and 0 <= s < 1: E[exp(s y sum_(P in W) F_P^2/2)] <= (1 - s)^(-|W|/2). The same bound holds with 1 - cos F_P in the place of F_P^2/2.
(3) Members. (i) Every centred Gaussian law with covariance of F at most 1/y. (ii) Every law with density Z^(-1) exp(-(y/2) |dA|^2 - Psi(A)) on the space of 1-cochains, with Psi convex, even, and 0 < Z < infinity (given Prekopa's theorem, CITED). (iii) Mixtures and weak limits of members.

So in this setting (GD-T-1) holds with (H_y) = (WN_y), delta_2 = 0 in D = 4, y_a = 0, any s_0 < 1 and c_0 = (1/2) log(1/(1 - s_0)).

Proof. (1) By Lemma W and the Schwarz inequality, |omega^T c'|^2 = sum_p (sum_P omega_(P,p) c'_P)^2 <= sum_p (sum_P omega_(P,p)) (sum_P omega_(P,p) c'_P^2) <= L^(2-D) L^2 |c'|^2. So E[exp(y' <c', F'>)] = E[exp(y <(y'/y) omega^T c', F>)] <= exp((y'^2/(2y)) L^(4-D) |c'|^2) = exp((y'/2) |c'|^2).
(2) Let the c_P, P in W, be independent centred Gaussians with variance s/y, and c = 0 off W. Then E_c[exp(y <c, F>)] = exp(s y sum_W F_P^2/2) and E_c[exp((y/2)|c|^2)] = (1 - s)^(-|W|/2). Use Fubini. And 1 - cos F <= F^2/2.
(3) (i) E[exp(y <c, F>)] = exp((y^2/2) <c, Cov(F) c>). (iii) is clear. (ii) Let c be a 2-cochain and dv its orthogonal projection on the range of d. Then <c, dA> = <dv, dA> and

    E[exp(y <dv, dA>)] = Z^(-1) integral of exp(-(y/2)|dA|^2 + y <dv, dA> - Psi(A)) dA = exp((y/2)|dv|^2) G(v)/G(0),
    G(v) = integral of exp(-(y/2)|dA|^2 - Psi(A + v)) dA

(complete the square and substitute A -> A + v). G is even, because Psi is even (substitute A -> -A). The function (A, v) -> (y/2)|dA|^2 + Psi(A + v) is convex. By Prekopa's theorem (a marginal of a log-concave function is log-concave; CITED: A. Prekopa 1973, also Brascamp and Lieb 1976; named from memory, not opened) G is log-concave. So G(0) >= (G(v) G(-v))^(1/2) = G(v). Hence E[exp(y <c, F>)] <= exp((y/2)|dv|^2) <= exp((y/2)|c|^2). QED

Examples of (ii): Psi(A) = (eps/2)|A|^2 + sum_p u(F_p) with u convex and even, for example u(F) = g F^4. These are interacting laws. Their block images are not of this form with a local u, and the theorem does not need that: the class is the property (WN_y), and it returns as a property.

### 4.3 Reading for SU(2) (ARGUED)

- The abelian proof has two parts. Part (1) uses only that the curvatures of one block can be added: one frame for all plaquettes. Part (3) (ii) uses convexity, to get the white-noise bound for an interacting law.
- For SU(2) a bound with sources fixed in no frame is diagonal (row 1949, 6.2 (a)); a bound with sources in sharp frames holds only along one axis (Theorem TG of row 1955); and section 3 shows that these do not return. A frame for all plaquettes of a block exists only where the block is a small field. This is where every weak road on file stops.
- Twin readings. D = 5: y' = L y. D = 3: y' = y/L. The theorem does not read a group. It holds for the non-compact abelian models only. The compact U(1) Wilson law is not covered (its block is the polar block, and its weight is not convex).

## 5. Theorem SD: (c) at scale k from first moments (PROVED), and the open inequality for SU(2)

### 5.1 The identity and the criterion

M = SU(2)^E with Haar measure. The left-invariant fields e_(l,a) (link l, a = 1, 2, 3) satisfy integral of e_(l,a)(phi) dU = 0 for every C^1 function phi (Haar measure is invariant under right translations). For a C^1 vector field X = sum X^(l,a) e_(l,a) put div X = sum e_(l,a)(X^(l,a)).

**Theorem SD (PROVED).** Let A and G be C^1 functions on M, G >= 0, y > 0, s > 0, and mu_lambda = Z_lambda^(-1) exp(-A + lambda y G) dU for 0 <= lambda <= s. Let X be a C^1 vector field, and let eta_1, eta_2 in [0, 1) and n, m, e_2 >= 0 be numbers with

- (S1) -X.G <= 2 (1 + eta_2) G + e_2 on M (X lowers G at a rate of at most about 2 G);
- (S2) div X >= -n on M;
- (S3) E_lambda[-X.A] >= 2 (1 - eta_1) y E_lambda[G] - m for every lambda in [0, s].

If s (1 + eta_2) < 1 - eta_1, then

    E_0[exp(s y G)] <= ( (1 - eta_1)/(1 - eta_1 - s (1 + eta_2)) )^(N/(2 (1 + eta_2))),   N = n + m + s y e_2.

Proof. The integral of div(X exp(-A + lambda y G)) is zero. So E_lambda[div X - X.A + lambda y X.G] = 0 (the Schwinger-Dyson identity for X). With (S1), (S2): E_lambda[-X.A] <= n + lambda y (2 (1 + eta_2) E_lambda[G] + e_2). With (S3): 2 y E_lambda[G] (1 - eta_1 - lambda (1 + eta_2)) <= N. Now (d/d lambda) log Z_lambda = y E_lambda[G]. Integrate from 0 to s. QED

**Lemma S3' (PROVED).** Let G = g o pi for a measurable map pi from M to a space M' (the k-fold block map). Put eps(v) = E_0[-X.A | pi = v]. Then E_lambda[-X.A] = E_lambda[eps(pi)] for every lambda. So (S3) follows from

- (S3') eps(v) >= 2 (1 - eta_1) y g(v) - m for almost every v with respect to the law of pi under mu_0.

Proof. The density of mu_lambda with respect to mu_0 is (Z_0/Z_lambda) exp(lambda y g(pi)), a function of pi. QED

So (S3') is a statement on the untilted law only: a lower bound on the conditional mean, given the block field, of the rate at which X lowers the fine action. With A = y S, G = sum_(P in W) q(V^(k)_P), n and m of order |W|, the theorem gives (c) at scale k with explicit constants.

Remarks. (a) For the polar block G is smooth off the closed null set where some r_c = 0. I state the theorem for C^1 data. To use it for the polar block, X must vanish near that set, or G must be replaced by a C^1 majorant; this step is not written here. (b) (ARGUED; formal, for smooth data.) If X is a lift of a vector field D on the block fields (pi o flow_X = flow_D o pi), and e^(-A') is the density of the block law, then eps(v) = -(D.A')(v) - E_0[div X | pi = v] + div D(v). So (S3') is a one-sided bound on one first derivative of the effective action A', along the direction D that lowers g. It asks no small-field representation and no analyticity. It asks the bound for every v.

### 5.2 The abelian instance (PROVED): the criterion is exact there

Setting of section 4, with A(A) = (1/2) <A, K A>, K = y d^T d + eps > 0, on the vector space of 1-cochains (the identity of 5.1 holds there by integration by parts, because the density decays). Let omega^(k) be the product of the k weight matrices, T = (restriction to W) omega^(k) d, and G = (1/2)|T A|^2 = (1/2) sum_(P in W) F^(k)_P^2. Put Sigma = T K^(-1) T^T, N' = K^(-1) T^T Sigma^+ T (Sigma^+ is the inverse on the range of T), and X(A) = -N' A. Then:

- T N' = T, so X.G = -<T A, T N' A> = -2 G: (S1) with eta_2 = 0, e_2 = 0;
- div X = -tr N' = -rank T >= -|W|: (S2) with n = |W|;
- -X.A = <N' A, K A> = <T A, Sigma^+ T A> >= |T A|^2/||Sigma||, and ||Sigma|| <= ||omega^(k)||^2 ||d K^(-1) d^T|| <= L^(k(4-D))/y. So -X.A >= 2 y_k G pointwise, with y_k = L^(k(D-4)) y: (S3) with y_k in the place of y, eta_1 = 0, m = 0.

Theorem SD gives E[exp(s y_k G)] <= (1 - s)^(-|W|/2). This is the bound of Theorem WN (1), (2) after k steps, with the same constants. So the criterion loses nothing in the abelian model. The field X is the block field's dilation, lifted with the propagator K^(-1).

### 5.3 SU(2): what is open (ARGUED)

- The lift of the coarse dilation needs the propagator of the fine field in the rough background. It exists where the fine field is small in a block-local gauge. There -X.S = 2 (block action) + (terms that are quadratic in the rough field and linear in the coarse field). The sup of these terms over the rough field is of order l^2 Phi/y per coarse plaquette of flux Phi; their conditional mean is of the order of (b log L) Phi^2/y per step (the one-loop term). So (S3) cannot be checked pointwise beyond l^4 of order y (regime I), and (S3') can only hold through the conditional mean. That mean is a property of the fluctuation law at fixed block field: estimate (E1) of row 1859.
- What Theorem SD changes: the target for (c) at scale k is a first moment, at each v, of one explicit function under the fluctuation law. No exponential moment of a remainder, no analyticity and no cluster expansion appear in the statement. Large block fields are not excluded from (S3'), but there the right side 2 (1 - eta_1) y g(v) is large and a relative accuracy of order one is enough.
- What it does not change: (S3') at scale k is a statement on the k-th effective action. I have no proof of it, and no induction that carries it from k to k + 1 with constants that do not grow (an additive slack m per plaquette in (S3') at scale k becomes L^4 m at scale k + 1 when it is carried through the conditional identity of remark (b)).

## 6. Twins and kill tests

| Claim | Label | 4D U(1) | TWIN weights | 5D SU(2) |
|---|---|---|---|---|
| Lemma MAX, Remarks K, MULT | PROVED (logic; given (GD1), POLAR, BV) | hold | (GD1) fails for TWIN, so MULT fails | hold with other counts |
| Lemma ORB, Theorem CC, Theorem BUMP, Corollaries NO, SENS | PROVED | hold with other constants in Lemma ORB (the circle in the place of S^3; ARGUED) | name no weight; the three properties are those of the Wilson weight | Theorem CC as written is for D = 4; in D = 5 the coarse curvature is still L^2 f and the marginal label is L y |
| Theorem WN | PROVED (Prekopa CITED for (3) (ii)) | non-compact abelian only | not applicable | y' = L y |
| Theorem SD, Lemma S3' | PROVED (C^1 data) | holds for any compact group; abelian instance exact | holds for any weight; (S3') is the content | holds |
| (S3') for the SU(2) Wilson law at scale k | OPEN | must hold with y_k = y | must fail at J_t | - |

Kill tests of row 1924. (1) No TWIN weight enters: section 3 uses the properties (GD1), TG, which the TWIN weights do not have. (2) The block map is the cell-averaged polar block of row 1859, outside the families of rows 1793 and 1796. (3) All statements are integrated. Nothing here separates 4D SU(2) from its twins, and nothing here is meant to.

## 7. Summary

### 7.1 Verdict

**(GD-T-1) (b), the interacting return, is NOT PROVED for the Wilson law and NOT REFUTED. No explicit y_a; no floor below the account's counts. No band endpoint moved; the weak edge stays the existential y_F > 2^2800.**

### 7.2 What is proved (author only; hand proofs; no Lean; no computation step; one float guide script)

| Item | Statement | Label |
|---|---|---|
| Lemma MAX (2) | (GD-T-1) holds for some (H_y) if and only if the Wilson law has (H*_y): all block images satisfy (c) with the labels y - j delta_2 | PROVED (logic; Lemma ORBIT of row 1949 in this form) |
| Remarks K, MULT (2) | any fixed number of steps is free; (GD-T-1) holds with the multiplicative decrement y' = y/B_L^2, s_0 = 1/2, c_0 = 2, y_a = 0 | PROVED from (GD1), Lemma POLAR |
| Lemma ORB (3.2) | the gauge-orbit law of any field U has (GD1) if y q_p <= 2, the temporal-frame bound TG for all axes if y (sum of q over each stack) <= 1/3, and the area-form bound if y q(U_C) <= 2 R T | PROVED |
| Theorem CC, Corollary CC-k (3.3) | the cell-averaged polar block sends constant abelian curvature f to constant curvature L^2 f, exactly and locally; the k-th block plaquette at z reads the box z + [0, 2 L^k - 1]^2 x [0, L^k - 1]^2 | PROVED; float guide PASS |
| Theorem BUMP (3.4) | a law with (GD1), TG (all axes) and the area-form bound whose k-th block image has q >= (11/96) min(l^2/y, 4) on a set of positive density; rates y/l^4, y/l^3, y/l^2 sharp for the three tools | PROVED |
| Corollary NO (3.4) | no property implied by (GD1), TG and the area-form bound can be the (H_y) of (GD-T-1) | PROVED |
| Corollary SENS (3.4) | a returning (H_y) must reject the orbit law of a coherent curvature f with 24 c_0/(11 s_0 y_a) < (L^(2k) f)^2 <= 1 on boxes of side 4 L^k, for all k up to (y - y_a)/delta_2 | PROVED (its reading ARGUED) |
| Theorem WN (4) | abelian linear setting: the white-noise bound returns with y' = L^(D-4) y and gives (c); members include all densities exp(-(y/2)|dA|^2 - Psi), Psi convex and even | PROVED; (3) (ii) given Prekopa's theorem (CITED) |
| Theorem SD, Lemma S3' (5.1) | (c) at scale k follows from (S1), (S2) and the conditional first-moment inequality (S3') of the untilted law | PROVED for C^1 data |
| Abelian instance (5.2) | the criterion is exact in the abelian model, with the lifted dilation field | PROVED |
| Reading of (S3') as a derivative of the effective action; the size of the SU(2) terms (5.1 (b), 5.3); the roads of section 1 | | ARGUED |

### 7.3 What stays open

- (GD-T-1) (b) for the Wilson law, in every form. In the form of section 5: construct X with (S1), (S2) for the polar block, and prove (S3') at every scale of the weak zone, with constants that do not grow with the scale.
- Whether any exact property of the Wilson law beyond (GD1), Theorem TG and Theorem TG* exists that survives the test of section 3 (Corollary SENS).

### 7.4 For the lead (ARGUED)

1. Do not queue rows that search for (H_y) among the consequences of (GD1), Theorem TG or (AREA-TG): Corollary NO closes this. (AREA-TG) and (DAV) stay regime II statements; the table of 3.4 gives their best possible rates.
2. Any candidate (H_y) can be tested first on the orbit law of the field of 3.4: it must fail there (Corollary SENS). The test costs one page.
3. If a row is queued on Theorem SD, its first target is one step from the bare Wilson law: a field X with (S1), (S2) and a proof of (S3') with eta_1 of order 1/y at an explicit y. That would give (c) at k = 1 with s_0 near 1 (Theorem BV has 1/1400). It is a test of the method, and it is the bare-law form of (E1). The induction over scales is not solved by it.
4. A check of this note should read: Lemma ORB (ii) (the six classes, the moment series on S^3, the constant 1/3); Theorem CC (the swept rectangles and the sign of the Dirichlet factor); Corollary CC-k (the extents); Theorem BUMP (i) to (iii) and the nine sites; Corollary NO (the choice of k and y); Remark MULT (the Jensen step); Theorem WN (the Schwarz step and the use of Prekopa's theorem); Theorem SD and 5.2 (the identity, the operator N').

### 7.5 Checks owed, limits, credits

- No independent check. No Lean file: no proof step is a computation. The script `ym4d-return/cc_bump_guide.py` (floats, pure Python, under one second, run with `python3 -I`) is a guide for Theorem CC and the field of 3.4; no proof uses it.
- Prekopa's theorem is CITED from memory and is used only in Theorem WN (3) (ii). The other proofs are self-contained, given the results of rows 1859, 1949 and 1955 that they name ((GD1), Lemma POLAR, Theorem BV, the identity |K|^2 = 2 q; checks 1866, 1954, 1961).
- Not read in full: rows 1862, 1863, 1874, 1878 (RESULT texts only), `library/gap-wpar-astra62.md` (headings and RESULT), the Sussman-Alpoge repository (only `library/sa-index/chunk-07.md` L150-L170). No statement of the account is used beyond the pointer that its large-field scheme is the one known returning (H_y).
- The smoothness step for the polar block in Theorem SD (remark (a) of 5.1) is not written.
- Plan check: section 1 chose three provable items; sections 3, 4, 5 are these. Part (b) itself was not proved.
- Credits. The block renormalization group, the block average and ultraviolet stability: Tadeusz Balaban. The release and its account: Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text). Gaussian domination: Frohlich, Simon and Spencer; Theorem GD, Remark OPT, Lemma ORBIT, (GD-T): row 1949. Theorems TG, BV, Lemma POLAR, (AREA-TG), (GD-T-1): row 1955. The cell-averaged block, Lemmas A, T, N, estimate (E1): row 1859. Log-concavity of marginals: A. Prekopa; Brascamp and Lieb. The perimeter bound for sharp loops: Simon and Yaffe (on file, rows 1145 and 1460; not used in a proof here). Schwinger-Dyson identities are standard; the use for (c) is this note's.

- 2026-11-30T18:57Z (date -u at the append): sections 4 to 7 written. Row finished.

RESULT: (GD-T-1) (b), the interacting return, is NOT PROVED for the Wilson law and NOT REFUTED; no explicit y_a, no floor below the account's counts, no band endpoint moved (weak edge stays the existential y_F > 2^2800). PROVED here (author only, hand proofs, no Lean, no computation step; one float guide script PASS): (1) Theorem BUMP with Lemma ORB and Theorem CC: the gauge-orbit law of one explicit abelian field (curvature f = min(1/(2 l sqrt(y)), 1/l^2) on two boxes of side 4 l, l = L^k >= 3) has (GD1), the temporal-frame bound TG of row 1955 for all four axes, and the area-form bound (AREA-TG) for all rectangles, and its k-th cell-averaged polar block image has plaquettes with q = 1 - cos(l^2 f) >= (11/96) min(l^2/y, 4) on a set of positive density (the polar block sends constant curvature f to L^2 f exactly); hence Corollary NO: no property implied by (GD1), TG and (AREA-TG) can be the (H_y) of (GD-T-1), for any constants, and the rates y/l^4 (Theorems FS, BV), y/l^3 (Theorem FS-T), y/l^2 ((AREA-TG), if proved) are sharp up to constants; Corollary SENS: a returning (H_y) must reject coherent curvature of size about L^(-2k) y_a^(-1/2) on boxes of side 4 L^k for every k up to (y - y_a)/delta_2. (2) Lemma MAX and Remarks K, MULT: (GD-T-1) is equivalent to (GD-T) with labels y - j delta_2; any fixed number of steps is free; (GD-T-1) holds with the multiplicative decrement y' = y/B_L^2 (L = 2: y/784), s_0 = 1/2, c_0 = 2, y_a = 0, so the whole content is the additive decrement. (3) Theorem WN (twin; reads no group): in the linear abelian setting (GD-T-1) holds in full with (H_y) = the white-noise bound E[exp(y <c, F>)] <= exp((y/2)|c|^2), y' = L^(D-4) y, y_a = 0, c_0 = (1/2) log(1/(1 - s_0)), and its members include the interacting laws exp(-(y/2)|dA|^2 - Psi(A)) with Psi convex and even (Prekopa's theorem CITED). (4) Theorem SD with Lemma S3': for any vector field X on the fine fields with -X.G <= 2(1 + eta_2) G + e_2 and div X >= -n, clause (c) at scale k follows, with explicit constants, from the conditional first-moment inequality (S3') E[-X.S | block field = v] >= 2(1 - eta_1) g(v) - m/y of the untilted law (Schwinger-Dyson identity); it is exact in the abelian model with the lifted dilation field (eta = 0, same constants as Theorem WN). ARGUED: for SU(2), (S3') is a one-sided bound on one first derivative of the k-th effective action and is the same object as (E1) of row 1859; it cannot be checked pointwise beyond l^4 of order y; an additive slack does not survive an induction over scales. OPEN: (GD-T-1) (b) in every form; in the form of this note, a field X with (S1), (S2) for the polar block and (S3') at every scale of the weak zone with constants that do not grow.
