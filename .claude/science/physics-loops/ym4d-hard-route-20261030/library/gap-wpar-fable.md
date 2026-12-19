lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-01T04:19Z

# gap-wpar-fable: lemma (W-par-LF) of row 1924, with an explicit y_a

Queue row 1949. Pinned commit 583ea9018. Started 2026-11-30T16:19Z (from `date -u`).
Not checked by another model. Research-stage working state, no status.

Credit. The release, its last-scale actions, floors and expansion are Ethan Sussman's and
Levent Alpoge's (with Claude and Codex as authors of their text). The block renormalization
group structure is Tadeusz Balaban's. Each use below names the source.

## 0. Plan (written before the work)

Target (brief): explicit y_a, 0 < delta_1 <= delta_2, theta > 3/4, C, d_0 and classes B(y),
y >= y_a, of reflection-positive effective actions with head coupling y, such that

- (i) the release's last-scale actions lie in B(y);
- (ii) every member has head large-field ratio rho_d <= C y^(-theta) for d >= d_0, and a sup
  bound on the rest;
- (iii) for every y >= y_a, one exact-marginal block step maps B(y) into B(y') for some
  y' in [y - delta_2, y - delta_1].

Three allowed outcomes: a proof with explicit y_a; a proof that it fails for every class of
the stated form; the strongest true statement toward it.

Steps.

1. Read the statement and its consumers: row 1924 (`library/gap-middle-arch-fable.md`),
   row 1751 (`library/gap-cont-ct4-fable.md` L56-L95), row 1942 section 2.3, row 1947.
2. Read the kill tests: Corollary LF (TWIN), rows 1793 and 1796 (block-map families),
   Theorems WELL and CHIMNEY-WELL.
3. Repo search for prior attacks on (W-par), (W-par-LF), (CORE).
4. Choose the attack, then do it, one step per section below.

Plan check (written at the end): steps 1 to 4 done. The attack chosen in step 4 was clause (ii)
in integrated form through Gaussian domination (sections 3 to 5); section 6 says where it stops.

## 1. Reading log and repo search (written 2026-11-30, step 1)

Read in full: `GOAL.md`; FINISH.md header, rules and row 1949; `library/gap-middle-arch-fable.md`
(row 1924); `library/gap-cont-ct4-fable.md` (row 1751); `library/gap-band-ledger-opus.md` with its
updates; `library/ladders/SU2.md`, `FLOOR.md`; `library/gap-weak-step2-fable.md` (row 1859).
Read in part: row 1942 section 2 (`library/gap-k3-tool-fable.md` L39-L82); row 1947 sections 7.3 to
7.5 (`library/gap-select-fable.md` L443-L476); FINISH rows 1860 to 1926 (RESULT texts of the
weak-side rows).

Repo search for the object. `grep -c "W-par"`: FINISH.md 4 rows (1924, 1942, 1947, 1949);
`library/open-core.md` 0; 20 library files. What is on file about a weak step (CITED, not redone):

| Item | Row (check) | State |
|---|---|---|
| (W-par) stated; count of steps; pigeonhole for the physical side | 1751 (1752) | design, ARGUED |
| Release floor y_F existential, above 2^2800; the release's step form needs 2^2881 | 1464 (1467), 1847 | CITED |
| No signed coefficient on a full C^2 band; one bare step at 2^(2^41); no repeat for straight paths, whole-face kernels, nonlinear means; star block floor 1/2 with a tunable decrement | 1766, 1770, 1793, 1796, 1799 (1769, 1791, 1795, 1798, 1803) | negative, checked |
| Cell-averaged polar block is an exact marginal (Lemma A); tree domination (Lemmas T, T2, N); (W-C); three open estimates (E1), (E2), (E3) | 1859 (1866) | A, T, N HOLD |
| (E1) conditional, gamma >= 1/250 at delta_0 = 1e-5; (E2) parts at beta >= 2^21 to 2^35; (E3) false for the carried readout | 1862, 1863, 1874, 1861 (1866) | partial |
| Ternary step, conditional floor 313600; bare Gaussian link outside its window; CURV-L dead (kappa > 44, price >= 326700) | 1860, 1868, 1880, 1883, 1901, 1922 (1926) | stopped at "the interacting return" |
| (W-par-LF): the clause theta > 3/4 from Corollary LF; kill tests | 1924 (1925) | OPEN, no route |

No row proves (W-par) or (W-par-LF) in any form, and no row refutes it. Every weak road on file stops
at the same place: the return of the class under the interacting (non-Gaussian) parent law.

## 2. What the statement says, and what it leaves free (step 2)

### 2.1 The free objects

(W-par-LF) fixes three things only by name: the block step T (any exact marginal), the number
"head coupling" of an action, and the norm of "the rest". The clause (iii) depends on these choices.

**Lemma ORBIT (PROVED; logic only).** Let T be any exact-marginal block step, E any set of actions
(the entry set), y_0 a number and delta > 0. Put B(y_0 - k delta) := T^k(E) for k = 0, 1, 2, ...,
and call y_0 - k delta the head coupling of the members of T^k(E). Then (i) holds for the entry set
and (iii) holds with delta_1 = delta_2 = delta, for every y_a.
Proof. T maps T^k(E) into T^(k+1)(E) by definition. QED

Consequences (PROVED as statements about the lemma).

1. For orbit classes the whole content of (W-par-LF) is clause (ii): bounds on the head and on the
   rest that hold for every member of T^k(E), with constants that do not name the cutoff K or the
   torus. This is ultraviolet stability in class form. The value y_a is the place where these
   bounds stop being proved. So "prove (iii)" and "prove (ii) along the orbit" are one task.
2. The two-sided decrement has content only if the head coupling is a readout Y(Phi) fixed before
   the classes. There are three readings (the first PROVED above, the others CITED).
   (a) A label: the decrement is free.
   (b) A function of the partition functions: row 1861 (check 1866) shows that the block map drops
   out, so the clause is a block-free step of the Wilson family, related to uniform STEP-1.
   (c) A local readout of the action, which must be the long-wave stiffness (row 1859, (T2a),
   (T2b)): the clause is the coupling recursion with an explicit remainder, (E3) in the sense of
   row 1859. It can be stated only for actions that already have the bounds (ii).
   In every reading the bounds (ii) along the orbit come first. This row works on (ii). The
   consumer's pigeonhole (row 1751, 3.2) needs only that the number of steps from the entry set to
   y_a does not depend on K, and that holds for labels.
3. With labels, the TWIN test (Corollary LF) is a test of clause (ii) alone: the bounds of (ii) must
   fail for the TWIN weights.

### 2.2 Pointwise and integrated large-field clauses

Clause (ii) as written is pointwise: it bounds the density of a member at each large field. The
kill test (3) of row 1924 (Theorems WELL, CHIMNEY-WELL) says that sup statements over all coarse
fields fail for stiff kernels, and that the exterior must be integrated. So I separate two forms.

- (ii-pt): for every field with a d-large plaquette, the density ratio to the peak is at most
  C y^(-theta) per large plaquette.
- (ii-int): for every set S of plaquettes, the probability under the member that all plaquettes of
  S are d-large is at most eps^(|S|), with eps = eps(y) explicit.

For a one-plaquette weight, (ii-pt) is rho_d <= C y^(-theta). With theta <= 3/4 it does not give
(ii-int) (ARGUED from Corollary LF and row 1924, 7.3 (T1): a TWIN weight at J_t has (ii-pt) with
theta = 3/4, C = 297, and a phase with plaquette mean at most 1/32). The next sections prove (ii-int) for the Wilson head with
no condition on y, by a tool that the TWIN weights do not have.

## 3. Theorem GD: Gaussian domination for the Wilson plaquette field (step 3)

Status on file before this row (CITED). `library/gap-crux-fp.md` L302 (row 712) names the method and
the bound "mean plaquette at least 1 - 2/beta" as RECALLED, with the words "the gauge form is not
proved here". `library/gap-sepinput-max.md` L210 lists it as B10, FOUND, same source.
`library/gap-d2-inputs.md` L62 and L111 (row 1000) prove a Lemma GD for a pinned slab and a sheet of
direction-1 links. I found no proof of the plaquette form on the torus, and no use of it as a
large-field bound. Greps: "Gaussian domination" (25 library files, FINISH 7 lines, open-core 0),
"1 - 2/beta" (6 library files, FINISH row 1716 only).

Credit. The method is the Gaussian domination of Frohlich, Simon and Spencer (1976), with the
Schwarz step of Dyson, Lieb and Simon (1978) and of Frohlich, Israel, Lieb and Simon (1978)
(named from memory; not opened; every step used is proved below). Reflection positivity for
lattice gauge fields: Osterwalder and Seiler (1978). Lemma GF is from row 1915.

### 3.1 Setting and statement

Lambda = product of Z/N_mu over mu = 1, ..., D, with D >= 2 and every N_mu even and at least 4.
Links carry U_l in SU(2), a unit quaternion, that is a point of S^3 in R^4. <.,.> and |.| are the
inner product and norm of R^4. For a, b in S^3: (1/2) tr(a b^(-1)) = <a, b> = 1 - |a - b|^2/2.
dU is product Haar probability. P is the set of plaquettes, x_p = (1/2) tr U_p, q_p = 1 - x_p.
For a positive function y. = (y_p) on P put

    Z(y.) = integral of prod_p exp(-y_p q_p) dU.

Z(y) is the case y_p = y for all p (the Wilson law at coupling y in the units of the band ledger).

**Theorem GD (PROVED here; author only).** For every y > 0 and every y. with 0 < y_p <= y for all p:

    prod_p (y_p/y)^2 . Z(y.)  <=  Z(y).

The same holds when y is replaced by a positive function of the orientation of p only (anisotropic
Wilson law) and y_p <= y_(orientation of p).

### 3.2 Proof

Write y_p = y/(1 + y s_p) with s_p in [0, infinity), and

    w_s(q) = (1 + y s)^(-2) exp(-y q/(1 + y s)),     Zhat(s.) = integral of prod_p w_(s_p)(q_p) dU.

So Zhat(s.) = prod_p (y_p/y)^2 Z(y.) and Zhat(0) = Z(y). The claim is Zhat(s.) <= Zhat(0).

Step 1 (a Gaussian identity). Let gamma_s be the centred Gaussian law on R^4 with covariance s
times the identity (the point mass at 0 if s = 0). For K in R^4:

    integral of exp(-(y/2) |K - c|^2) gamma_s(dc) = (1 + y s)^(-2) exp(-(y/2) |K|^2/(1 + y s)).

(The convolution of two centred Gaussian densities of R^4 with variances 1/y and s per coordinate
has variance 1/y + s; the ratio of the normalisations is (1 + y s)^(-2).) If K = a - b with a, b in
S^3 and q = 1 - <a, b>, then |K|^2 = 2 q and the right side is w_s(q).

Step 2 (one reflection). Fix a direction mu and t in Z/N_mu. Put t' = t + N_mu/2,
R_1 = {x : x_mu in {t+1, ..., t'}} and R_2 = the other sites. The reflection
theta: x_mu -> 2t + 1 - x_mu exchanges R_1 and R_2. A link is crossing if its ends lie in different
halves. The crossing links are the mu-links from x_mu = t to t+1 and from t' to t'+1. No two of
them share a site, because N_mu >= 4. So they form a forest.

The integrand of Zhat(s.) is gauge invariant. So Zhat(s.) equals the same integral over the
non-crossing links with every crossing link set to 1. This is Lemma GF of row 1915
(`library/gap-middle-fable.md` L101-L102) for this forest. Its proof here, in full: for each
crossing link l choose its end site v_l; these sites are distinct. For fixed values of the crossing
links let g be the gauge transformation with g(v_l) = U_l and g = 1 elsewhere, with the convention
U^g(l) = g(start) U(l) g(end)^(-1). Then U^g(l) = 1 on the crossing links, every other link is
multiplied on the left or on the right, or on both sides, by fixed group elements, Haar measure is
invariant under that, and the integrand does not change. So the integral over the non-crossing links
does not depend on the values of the crossing links, and it equals its value at 1. (Lemma GF*)
In this gauge:

- a plaquette with all four sites in R_i is a function of the links of R_i (links with both ends in
  R_i). Call the set of these plaquettes P_i. theta maps P_1 onto P_2;
- every other plaquette p is a (mu nu)-plaquette with two crossing links. Call this set X. For
  p in X, alpha_p is its nu-link in R_1 and beta_p is its nu-link in R_2, and beta_p is the mirror
  image of alpha_p. With the crossing links at 1: x_p = <alpha_p, beta_p>, so
  q_p = |alpha_p - beta_p|^2/2.

theta acts on configurations: it carries a configuration U' of the links of R_1 to the
configuration theta U' of the links of R_2, with (theta U')(theta l) = U'(l) for links l transverse
to mu and (theta U')(theta l) = U'(l)^(-1) for mu-links (theta reverses them). It preserves product
Haar measure, and q_(theta p)(theta U') = q_p(U') for p in P_1, because (1/2) tr is invariant under
inversion and cyclic change. Also beta_p(theta U') = alpha_p(U') for p in X.

Put F_i(U_(R_i)) = prod over p in P_i of w_(s_p)(q_p). By Step 1,

    Zhat(s.) = integral of [ prod over p in X of gamma_(s_p)(dc_p) ] I(c),
    I(c) = integral of F_1(U_(R_1)) F_2(U_(R_2)) prod over p in X of exp(-(y/2) |alpha_p - beta_p - c_p|^2) dU_(R_1) dU_(R_2).

Step 3 (the Schwarz step). exp(-(y/2) |v|^2) = integral of exp(i <k, v>) gamma_y(dk) for v in R^4.
Use this for each p in X, with independent k_p. Then

    I(c) = integral of [ prod_p gamma_y(dk_p) ] exp(-i sum_p <k_p, c_p>) A_1(k) conj(A_2(k)),
    A_1(k) = integral of F_1 exp(i sum_p <k_p, alpha_p>) dU_(R_1),   A_2(k) = integral of F_2 exp(i sum_p <k_p, beta_p>) dU_(R_2)

(F_2 is real). By the Cauchy-Schwarz inequality in L^2(prod gamma_y):

    I(c) <= ( integral of |A_1|^2 )^(1/2) ( integral of |A_2|^2 )^(1/2).

And, undoing the Gaussian integral over k,

    integral of |A_1(k)|^2 prod gamma_y(dk_p)
      = double integral of F_1(U) F_1(U') prod over p in X of exp(-(y/2) |alpha_p(U) - alpha_p(U')|^2) dU dU'.

Substitute the configuration theta U' on R_2 for U'. This is the gauge-fixed integral of

    prod over p in P_1 of w_(s_p)(q_p) . prod over p in P_1 of w_(s_p)(q_(theta p)) . prod over p in X of exp(-y q_p).

Its integrand is gauge invariant, so by (Lemma GF*) again it equals Zhat(S_1 s.), where
(S_1 s)_p = s_p on P_1, (S_1 s)_(theta p) = s_p for p in P_1, and (S_1 s)_p = 0 on X. In the same
way the second factor is Zhat(S_2 s.), built from the values of s on P_2. Neither depends on c. So

    Zhat(s.)^2 <= Zhat(S_1 s.) Zhat(S_2 s.).                                              (1)

Step 4 (the support argument). Zhat is continuous on [0, infinity)^P and
Zhat(s.) <= prod_p (1 + y s_p)^(-2), because exp(-y_p q_p) <= 1. So Zhat(s.) < Zhat(0) outside the
compact set {prod_p (1 + y s_p)^2 <= 1/Zhat(0)}, and Zhat has a maximum M >= Zhat(0) > 0. Among the
maximisers take s* with the least number n(s*) of plaquettes with s*_p > 0. Suppose n(s*) > 0 and
s*_p > 0 for p = (mu nu) at x. Take the reflection of Step 2 with t = x_mu. Then p is in X. By (1),
M^2 = Zhat(s*)^2 <= Zhat(S_1 s*) Zhat(S_2 s*) <= M^2. So S_1 s* and S_2 s* are maximisers. But

    n(S_1 s*) + n(S_2 s*) = 2 n(s* on P_1) + 2 n(s* on P_2) = 2 (n(s*) - n(s* on X)) < 2 n(s*).

So one of them has fewer positive entries than s*. This contradicts the choice of s*. Hence
n(s*) = 0, s* = 0 and Zhat(s.) <= Zhat(0) for every s. QED

The anisotropic case: the proof uses the reference law only through its invariance under each
reflection theta and through the equal coupling of p and theta p. A coupling that depends on the
orientation of p has both. In Step 1 use y of the orientation of the plaquette.

### 3.3 Corollaries (PROVED from Theorem GD)

E is the expectation of the Wilson law at coupling y on Lambda.

**(GD1) Exponential moments.** For every t. with 0 <= t_p < 1:
E[ exp( sum_p t_p y q_p ) ] <= prod_p (1 - t_p)^(-2).
Proof. The left side is Z(y.)/Z(y) with y_p = (1 - t_p) y. QED

So the field (y q_p) is dominated, in the sense of exponential moments, by independent Gamma(2)
variables. The product has no power loss and no cell structure. The constants do not depend on y,
on the torus or on D.

**(GD2) Mean plaquette.** y E[q_p] <= 2, that is E[x_p] >= 1 - 2/y, for every y > 0.
Proof. (GD1) with one t_p = t: 1 + t y E[q_p] <= E[exp(t y q_p)] <= (1 - t)^(-2). Let t -> 0. QED

**(GD3) Large-field bound, product form.** For every set S of plaquettes and numbers A_p >= 2:

    P( y q_p >= A_p for all p in S ) <= prod over p in S of (A_p/2)^2 exp(2 - A_p).

Proof. Markov with (GD1): the probability is at most prod exp(-t_p A_p) (1 - t_p)^(-2). Take
t_p = 1 - 2/A_p. QED
Values (floats, guide): the factor (A/2)^2 e^(2 - A) is 1.6e-3 at A = 12, 1.5e-6 at A = 20,
1.6e-10 at A = 30.

**(GD4) Sums.** For every S and a >= 2: P( sum over p in S of y q_p >= a |S| ) <= ((a/2)^2 e^(2 - a))^(|S|).

Proof. Markov with (GD1), t_p = 1 - 2/a on S. QED

### 3.4 What Theorem GD reads (twins; PROVED or ARGUED as marked)

- It reads the Wilson weight through one property: exp(-y q) is a Gaussian function of the chord
  a - b in R^4. PROVED: Step 3 uses nothing else of the weight.
- TWIN: the proof fails for exp(J phi_q), q >= 2 (not a Gaussian of the chord). The analogue of
  (GD2) with the coupling kappa of the quadratic form in the place of y fails too (ARGUED): at J_t
  the TWIN law has a state with plaquette mean at most 1/32 (row 1924, 7.3 (T1)), while kappa is
  above 2 x 10^282. So kill test (1) of row
  1924 is passed in the right way: a class whose head is the Wilson weight has (ii-int) by a proof
  that no TWIN weight can enter.
- U(1), SU(N), every dimension D >= 2: the same proof holds with R^4 replaced by the real matrix
  space (exponent 1 for U(1)). ARGUED (I wrote the proof for SU(2) only). So Theorem GD does not
  read the group or the dimension. It is a supporting lemma. It is no mechanism for the sign in
  (iii). Row 712 said this of the recalled method.
- 3D O(4) twin (row 1944): this is the original setting of Frohlich, Simon and Spencer.

### 3.5 Tests that tried to kill Theorem GD (guides; no proof step uses them)

- D = 2, exact (character formula of the torus: Z(y.) = sum over n >= 1 of prod_p 2 e^(-y_p) I_n(y_p)/y_p).
  The theorem holds term by term if g_n(y) = y e^(-y) I_n(y) is non-decreasing. Run (mpmath, 40
  digits, numeric lock taken and released, memory free 70 percent, 56 s, one process): g_n is
  non-decreasing on the grid y = 0.05, 0.10, ..., 200 for n = 1, ..., 60; on the 4 x 4 torus 2000
  random y. gave prod (y_p/y)^2 Z(y.)/Z(y) at most 0.070. PASS. The pass criterion was written
  in the script before the run. Script in Appendix A.
- D = 4, Gaussian regime, by hand. Lower the coupling to eps y on a set S. Then Z grows at most like
  eps^(-3 r/2), r <= |S| the number of freed directions per colour, and the prefactor is
  eps^(2 |S|). The product tends to 0. Consistent, with margin 2 against 3/2.
- (GD2) against known values (GUIDE, recalled): y (1 - mean plaquette) is 3/4 at weak coupling in
  D = 4, about 1 near y = 2.2, and y at strong coupling. It stays below 2. In D = 2 it is
  y (1 - I_2(y)/I_1(y)) <= 3/2.
- 2026-11-30T16:47Z (date -u at the append): sections 2 and 3 written.

## 4. What Theorem GD gives (step 4)

### 4.1 Clause (ii-int) for the Wilson head, at every coupling

By (GD3), for the Wilson law at any y > 0, on every torus with even sides at least 4, for every set S
of plaquettes and every d with y d >= 2:

    P( q_p >= d for all p in S ) <= ( (y d/2)^2 e^(2 - y d) )^(|S|).

This is (ii-int) of 2.2 with eps(y) = (y d/2)^2 e^(2 - y d). It needs no chessboard cells, so there
is no power loss, and no threshold in y. The price of a plaquette mark is its Gaussian price with 2
in the place of 3/4 (the true mean of y q_p at weak coupling). Compare (CITED): Theorem SHEET (row
1801, check 1806) covers plaquettes near -1 for beta in [2, 8]; row 1863 has bounds at beta >= 2^29
to 2^35; row 1862 says that the marks of (E1) at threshold q > 1.25e-7 are not paid by SHEET.

Consequence for (E1) of row 1862 (PROVED arithmetic on (GD3); the use in row 1862 is ARGUED,
because I read only its RESULT text). A plaquette mark at threshold q > tau has probability at most
(y tau/2)^2 e^(2 - y tau), in product form over any set of plaquettes. At tau = 1.25e-7 and
y = 2^28 this is below 6e-12 per plaquette (float guide: y tau = 33.55). The kernel-bond marks of
row 1862 are not plaquette events and are not covered.

Consequence for the entry prices of rows 1860, 1883, 1901 (ARGUED). Those rows price the plaquette
marks of the interacting bare law through a convex chart (the constant kappa > 44 of row 1922).
(GD3) pays plaquette marks of the interacting bare law with no chart. It does not pay marks on
link variables in a gauge, and it says nothing about the return after the step. So it removes the
chart only from the mark probability of the bare entry. It does not revive CURV-L.

### 4.2 New proved Wilson numbers at order-one coupling (for the band ledger, section 2.2)

(GD2) holds on every torus with even sides at least 4, isotropic or anisotropic in the orientation:

    mean plaquette E[x_p] >= 1 - 2/beta.

| beta | (GD2) | on file (S10, S11 of the ledger) |
|---|---|---|
| 4 | >= 1/2 | >= 1678/10001 |
| 8 | >= 3/4 | >= 1684/10001 |
| any beta > 16/7 | > 1/8 | ORD-S: > 1/8 for b >= 4/5 (better than (GD2) below about 2.5) |

For the anisotropic law of (ORD-S) (one orientation at b, the rest at beta): the mean of a
plaquette of the lowered orientation is at least 1 - 2/b. No band endpoint moves: these are
supporting bounds, and they hold for U(1) with 1 - 1/beta (ARGUED, 3.4).

## 5. Theorem FS: clause (ii-int) for the first scales of any chain (step 5)

Setting: D = 4, the Wilson law at y on Lambda, an integer l >= 1 that divides every N_mu. For a site
z and a plane (mu nu), C(z) is the l x l loop based at z in that plane and S(z) is the flat sheet
of its l^2 plaquettes. For a coarse plaquette Y = (cell Y in Lambda/l, plane (mu nu)) put

    c_l(Y) = l^(-4) sum over t in [0, l)^4 of q(U_(C(l Y + t))).

This is the cell-averaged loop cost of row 1859 (Lemma N, `library/gap-weak-step2-fable.md`
L117-L125; check 1866 HOLDS). It is gauge invariant and it names no kernel. At quadratic order it
is the mean over t of the squared fluxes of the loops. The coarse curvature of the cell-averaged
block is the mean of the fluxes (Lemma T there, item 2). So by Jensen's inequality c_l is at least
the coarse plaquette action at quadratic order: a bound on c_l is a bound on the coarse large
field in the abelian reading. For the polar block variable itself a deterministic comparison with
the fine action is not written here (a lasso bound gives one with a worse power of L; ARGUED).

**Theorem FS (PROVED from (GD1) and Lemma N; author only).** Let d > 0 and l^4 <= y d/8. For every
set W of coarse plaquettes of scale l:

    P( c_l(Y) >= d for all Y in W ) <= exp( - y d |W|/4 ).

More generally, for 0 < s < 1: E[ exp( s y sum over Y in W of c_l(Y) ) ] <= exp( 2 s l^4 |W|/(1 - s) ).

Proof. Lemma N: q(U_C) <= l^2 sum over p in S of q_p for an l x l loop. So

    c_l(Y) <= sum_p w^Y_p q_p,   w^Y_p = l^(-2) #{ t in [0, l)^4 : p in S(l Y + t) }.

A plaquette p of the plane (mu nu) lies in S(z) exactly for the l^2 sites z with the transverse
coordinates of p and with z_mu in (p_mu - l, p_mu], z_nu in (p_nu - l, p_nu]. Each z is l Y + t for
exactly one cell Y. So sum over cells Y of w^Y_p = 1, and Omega_p := sum over Y in W of w^Y_p <= 1.
Also sum_p w^Y_p = l^(-2) l^4 l^2 = l^4. By (GD1) with t_p = s Omega_p <= s:

    E[ exp( s y sum_(Y in W) c_l(Y) ) ] <= prod_p (1 - s Omega_p)^(-2) <= exp( 2 s sum_p Omega_p/(1 - s) ) = exp( 2 s l^4 |W|/(1 - s) ),

because -log(1 - u) <= u/(1 - s) for 0 <= u <= s. Markov with s = 1/2 gives
P <= exp( -|W| (y d/2 - 2 l^4) ) <= exp( -y d |W|/4 ) when l^4 <= y d/8. QED

Reading. For a chain with block side L, the first k_1 = floor( (1/4) log_L (y d/8) ) blocked
scales have (ii-int) for the averaged loops with rate y d/4, the tree coupling unchanged, at
every y, with constants that name no cutoff and no torus. Example: L = 2, d = 1/100, y = 2^28
gives l <= 24, so four dyadic scales. This is a statement about finitely many scales. The weak
zone has about (y_F - y_a)/(0.2575) dyadic scales (row 1751, ledger section 1). So Theorem FS is
an entry statement. It does not give (W-par-LF).

- 2026-11-30T16:52Z (date -u at the append): sections 4 and 5 written.

## 6. Clause (iii): where the tool stops (step 6)

(W-par-LF) needs (ii) at every scale of the weak zone. Theorem FS gives the integrated half for
the scales l^4 <= y d/8. I tried three ways to pass this limit. All three fail. Each failure is
stated with its reason.

### 6.1 Remark OPT: Theorem FS is the limit of every argument that reads only (GD1) (PROVED)

Take f = 2/sqrt(y) and the single field with constant abelian curvature in the plane (1 2):
U_p = exp(i f sigma_3) on the (1 2)-plaquettes and U_p = 1 on the others (on a torus with
f N_1 N_2 in 2 pi Z, after a small change of f). The point mass at this field satisfies (GD1):
y q_p = y (1 - cos f) <= y f^2/2 = 2 and exp(2 t) <= (1 - t)^(-2). Its l x l loops in the plane
(1 2) have q(U_C) = 1 - cos(l^2 f), which is 1 at l^2 = (pi/4) sqrt(y), that is at
l^4 = (pi^2/16) y. So no argument from (GD1) alone gives (ii-int) with d <= 1 beyond
l^4 = 0.62 y. Theorem FS reaches l^4 = y d/8. The gap is a constant.

Reason. (GD1) is a bound on diagonal sums of plaquette actions with the constant 2. The true mean
of y q_p is 3/4 at weak coupling. The difference leaves room for a coherent field. A coherent field
is excluded only by information on products of curvatures at different plaquettes.

### 6.2 Attack A1: Gaussian domination with sources that are correlated between plaquettes

Aim: E[ exp( y sum_p <c_p, K_p> ) ] <= exp( (y/2) sum_p |c_p|^2 ) for fixed vectors c_p in R^4, with
K_p = P_1(p) - P_2(p) the difference of the two two-link paths between the diagonal corners of p,
and then sources that are equal on the plaquettes of a cell, as in the abelian case below.

Fails, for two reasons.

(a) PROVED: for fixed sources the second moments carry no information between plaquettes. K_p
transforms as g(x) K_p g(x')^(-1) under a gauge transformation, with x, x' the diagonal corners of
p. Two different plaquettes have different pairs of diagonal corners. So there is a site v that
is a diagonal corner of p' and not of p. The gauge transformation g at v multiplies K_(p') by g
or by g^(-1) on one side and fixes K_p. The Haar mean of g is 0. So E[<c, K_p> <c', K_(p')>] = 0
for p != p' and all c, c'. A bound for fixed sources is a bound on diagonal sums only.

(b) ARGUED: sources that are carried to a common frame by the field do not pass the Schwarz step.
Base the source of a crossing plaquette on its nu-link in one half (K = a - u b u'^(-1), u, u' the
crossing links). Split each crossing link into two half-links, u = u_- u_+, one in each half. Put
A = u_-^(-1) a u'_-, B = u_+ b u'_+^(-1) = theta A and c^(u) = u_-^(-1) c u'_-. Then the term is
|A - B - c^(u)|^2 = |C - theta D|^2 with C = A - c^(u), D = A, both in the algebra of one half. The Schwarz step gives
the two terms |C - theta C|^2 and |D - theta D|^2. The second has no source. The first has the
source c on the link a and its mirror image on the link b: |(a - c) - u (b - c) u'^(-1)|^2. So the
source is not removed, and the support argument of Step 4 does not close. With the source on the
diagonal corners, the source is a map between a site of one half and a site of the other, and no
choice of C and D in the half algebras exists. I found no third basing.

**The abelian contrast (PROVED; the U(1) twin of this attack).** In the non-compact abelian
Gaussian model (link field A, curvature F = dA, weight exp(-(y/2) |F|^2)), the covariance of F is
1/y times the projection on the range of d. So E[exp(y <c, F>)] <= exp((y/2) |c|^2) for every
fixed c. The cell-averaged block has F' = omega F with non-negative weights, row sums L^2 and
column sums L^(2-D) (Lemma T of row 1859, item 2). By the Schur test the operator norm of omega is
at most L^((4-D)/2), which is 1 in D = 4. Hence

    E[ exp( y <c', F'> ) ] <= exp( (y/2) |c'|^2 )     at every scale, with the same y.

So in D = 4 the white-noise bound is exactly invariant under the block step, and the integrated
large-field clause holds at all scales with no loss. This is the twin statement y' = y. The
non-abelian case lacks one thing: a bound for curvatures that are carried to a common frame.

### 6.3 Attack A2: Gaussian domination for the blocked law

Aim: prove Theorem GD for the law after one exact-marginal step, with the coarse coupling.
Fails (ARGUED, by the forms of the terms). Theorem GD needs, across each reflection plane and in
the gauge with the crossing links at 1, a density F . theta F . exp(-(1/2) sum_i (C_i - theta C_i)^2)
with C_i in the algebra of one half.

- Averaged blocks. A coarse link that crosses a coarse plane is a mean of products
  A_x(U_-) B_x(U_+). For the cell average over a full block, the reflection maps the term with
  offset t to the term with offset -t, so the pairing between the two halves is not diagonal. An
  exactly normalised kernel in a mean W of paths has the factor exp(-(a/2) |W|^2) (coarse variable
  in R^4) or 1/z(a |W|) (coarse variable in SU(2), row 1741 (P1)), or it uses the polar part of W.
  For a coarse link in a plane through block centres, W = W_+ + W_- and the first form has the
  cross term exp(-a <W_+, W_->) = exp(+(a/2) |W_+ - W_-|^2) times one-sided factors. The sign is
  the wrong one for the Schwarz step.
- Straight-path decimation keeps unit coarse links, and a coarse plaquette that crosses a coarse
  plane is again a chord. But the decimated action is not a Wilson action, and row 1793 (check
  1795) excludes this family as a repeatable step.

So Theorem GD is a statement about the bare scale. It is not inherited by a member of an orbit class.

### 6.4 Attack A3: tree domination with the diagonal bound

This is Theorem FS. Lemma N bounds the coarse cost by the fine action of the cell, with weights
of sum l^4. The fine action of a cell is dominated by its short-wave part, of size (3/4) x 6 l^4.
So the bound sees a coarse large field only when y d is above the order l^4. Remark OPT shows
that this is the limit of the input, and not of the proof.

### 6.5 The statement where this row stops

**(GD-T), OPEN.** Let V^(k) be the field after k cell-averaged block steps of side L (polar parts
of the means, row 1859 section 3). For the Wilson law in D = 4 there are explicit s_0 > 0, c_0
and y_a such that for every y >= y_a, every k with running coupling at least y_a at scale L^k,
every torus and every set W of plaquettes of the k-th coarse lattice:

    E[ exp( s_0 y_k sum over P in W of q(V^(k)_P) ) ] <= exp( c_0 |W| ),

with y_k the running coupling at scale L^k (or y itself, a weaker statement by at most the factor
y_k/y).

Why the block variable and not c_l (ARGUED, abelian Gaussian guide). c_l is a mean of costs of
sharp loops. A sharp l x l loop has a flux variance of the order of its perimeter, about 4 l/y
times a constant, not of order 1/y. So a scale-uniform bound for c_l is false beyond l of order
y d. The mean of the fluxes has variance at most 1/y at every scale (6.2). Theorem FS is not
affected: its range l^4 <= y d/8 lies below l of order y d.

- It is the integrated half of (ii) along the orbit, at all scales of the weak zone.
- It is necessary for (W-par-LF) with any class whose members have (ii-int). It is not sufficient:
  it has no small-field representation and no decrement. It is weaker than (W-par-LF), not equivalent.
- Its abelian form holds in the Gaussian model (6.2). It fails for the field of Remark OPT.
  Theorem FS proves the larger statement for c_l when l^4 <= y d/8.
- Attacks A1 to A3 fail for the reasons above. I have no proof route. The known route is the
  inductive large-field analysis of Balaban, as in the Sussman-Alpoge account, which is the
  source of the floor 2^2800.

- 2026-11-30T16:55Z (date -u at the append): section 6 written.

## 7. The kill tests of the brief, applied to what is proved here (step 7)

| Test | Theorem GD, (GD1)-(GD4) | Theorem FS | (GD-T), open |
|---|---|---|---|
| (1) TWIN must not be a member (Corollary LF) | the proof needs a weight that is a Gaussian of the chord; no TWIN weight with q >= 2 is one; PROVED as a statement about the proof | same | same |
| (2) block map outside the straight-path, whole-face and nonlinear-mean families (rows 1793, 1796) | names no block map | names no block map: c_l is the averaged loop cost, a function of the fine field | same |
| (3) the exterior is integrated (Theorems WELL, CHIMNEY-WELL) | integrated statement: probabilities and exponential moments under the full law, no sup over fields | same | same |
| U(1) at weak coupling (twin T3 of row 1947) | holds for U(1) with exponent 1 (ARGUED); not selective | holds (ARGUED) | holds in the abelian Gaussian model with y' = y (6.2, PROVED); so it cannot carry the sign of (iii) |
| 3D O(4) (twin T2) | the original Frohlich-Simon-Spencer setting | not applicable (no loops) | - |
| Z_2 gauge theory, ANISO (row 1947) | same proof (chord in R^1; orientation-dependent couplings are covered) (ARGUED for Z_2) | - | - |
| 5D SU(2) | holds in every D >= 2 | written for D = 4 only | the abelian bound of 6.2 holds in D = 5 with y' = L y (operator norm L^(-1/2)); so nothing here separates D = 5 |

Verdict. Nothing proved here reads the group. All of it is supporting material for clause (ii).
None of it is a step toward the sign in clause (iii).

## 8. Summary

### 8.1 Verdict on the item

**(W-par-LF) is NOT PROVED and NOT REFUTED. No explicit y_a is proved. No band endpoint moved.**

- It cannot be refuted "for every class of the stated form" by the tests on file: the orbit class
  of Lemma ORBIT satisfies (i) and (iii) for free, and for it (ii) is ultraviolet stability, which
  is believed true at large y (the release has it above its floor, in its own form).
- It is not proved, because (ii) along the orbit is the whole of Balaban's large-field and
  small-field induction with explicit constants. This row found no way around it. The row found
  one tool that does a part of it with no induction and no threshold: Gaussian domination.

### 8.2 What is proved (author only; no other model read it)

| Item | Statement | Label |
|---|---|---|
| Lemma ORBIT (2.1) | with labels as head couplings, (i) and (iii) hold for the orbit of any entry set under any exact-marginal step; the content of (W-par-LF) is (ii) along the orbit | PROVED (logic) |
| Theorem GD (3.1) | prod_p (y_p/y)^2 Z(y.) <= Z(y) for all 0 < y_p <= y; SU(2) Wilson law, torus with even sides >= 4, D >= 2, orientation-dependent couplings allowed | PROVED by hand; self-contained (the gauge-fixing step is written out) |
| (GD1) | E[exp(sum_p t_p y q_p)] <= prod_p (1 - t_p)^(-2), 0 <= t_p < 1 | PROVED |
| (GD2) | mean plaquette >= 1 - 2/beta at every beta (1/2 at beta = 4, 3/4 at beta = 8) | PROVED; on file before only as RECALLED (row 712) |
| (GD3), (GD4) | P(y q_p >= A_p on S) <= prod (A_p/2)^2 e^(2 - A_p); the same for sums | PROVED |
| Theorem FS (5) | P(c_l(Y) >= d on W) <= exp(-y d \|W\|/4) for l^4 <= y d/8, D = 4 | PROVED given Lemma N of row 1859 (check 1866 HOLDS) |
| Remark OPT (6.1) | a constant-curvature field satisfies (GD1) and has c_l = 1 at l^4 = (pi^2/16) y; so Theorem FS is the limit of (GD1) | PROVED |
| No off-diagonal second moments (6.2 (a)) | E[<c, K_p><c', K_(p')>] = 0 for p != p' | PROVED |
| Abelian contrast (6.2) | in the abelian Gaussian model in D = 4 the white-noise bound is invariant under the cell-averaged block, with the same y | PROVED |
| Attacks A1 (b), A2 | why correlated sources and the blocked law do not pass the Schwarz step | ARGUED |
| Use of (GD3) for the marks of row 1862 and the prices of rows 1860 to 1922 | plaquette marks of the interacting bare law are paid at the Gaussian price with 2 for 3/4; no chart | arithmetic PROVED; the fit to those rows ARGUED (RESULT texts only) |

### 8.3 What stays open

- (W-par-LF) in every reading of 2.1. The weak endpoint stays the existential y_F > 2^2800.
- (GD-T) of 6.5: the integrated large-field clause at all scales of the weak zone. Only the
  statement for c_l at l^4 <= y d/8 is proved (Theorem FS). Necessary for (W-par-LF), not
  sufficient, not equivalent.
- The small-field half of (ii) along the orbit (a representation of the blocked action with
  explicit constants), and the decrement in reading (c) of 2.1. Not touched here.
- The interacting return of rows 1874 and 1878. Not touched here.

### 8.4 For the lead (ARGUED)

1. State the next weak-side target as bounds (ii) along the orbit, in two halves: (ii-int) at all
   scales, which is (GD-T), and the small-field representation. Clause (iii) adds a readout, not
   a new estimate (Lemma ORBIT, 2.1).
2. Theorem GD is short and should get a cross-provider check: Step 2 (the gauge fixing and the
   three sets of plaquettes), Step 3 (that the two factors are Zhat(S_1 s.) and Zhat(S_2 s.) and do
   not depend on c), Step 4 (compactness and the count). If it holds, (GD2) goes into section 2.2
   of the band ledger, and (GD3) replaces the chessboard price of plaquette marks in the weak-step
   designs (rows 1860 to 1883, 1862).
3. Do not queue a row that tries to extend Gaussian domination to coarse scales by sources alone:
   6.1 to 6.3 give the reasons. A row on (GD-T) needs a bound on curvatures carried to a common
   frame. That is the non-abelian content, and the abelian twin has it for free with y' = y.
4. The weak zone is not shortened by anything here. Rows 1859 to 1926 and this row agree that
   every weak road stops at the return under the interacting law.

### 8.5 Checks owed, limits, credits

- Not done: no Lean (the proofs have no computation step; the numbers quoted are float guides
  and are marked). No reading of the primary papers of Frohlich, Simon and Spencer, of Dyson, Lieb
  and Simon, or of Balaban for this row; every step of Theorem GD is written out. Rows 1862 and
  1860 to 1922 were read in their RESULT texts only. The proof of Lemma N (row 1859) was read
  once and not re-derived; check 1866 reports that it HOLDS.
- Search of main and of PR 10114 for the lemma: Appendix B (no proof of it there; one passage on
  PR 10114 states the one-direction form and leaves other variable choices open).
- Credits. Gaussian domination: Frohlich, Simon and Spencer (1976); the Schwarz step: Dyson, Lieb
  and Simon (1978), Frohlich, Israel, Lieb and Simon (1978); reflection positivity of lattice
  gauge fields: Osterwalder and Seiler (1978). The remark that the method fits the Wilson weight
  and gives 1 - 2/beta: row 712 (`library/gap-crux-fp.md` L302). Lemma GF: row 1915. Lemmas T and
  N and the cell-averaged block: row 1859, after Balaban's block average. The statement (W-par):
  row 1751; the clause theta > 3/4 and the kill tests: row 1924. The release, its floor and its
  last-scale actions: Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their
  text). The block renormalization group: Tadeusz Balaban.

- 2026-11-30T16:59Z (date -u at the append): sections 7 and 8 written.

## Appendix A. The guide run of 3.5

Not a proof step. The script is kept in the worker's scratch folder, not in the repository. It can
be rebuilt from this description. Run: `python3 -I gd2d.py`, mpmath 1.3.0 at 40 digits, one
process, 56 s, under the numeric lock (taken and released), memory free 70 percent at the start.

- Part (a): g(n, y) = y exp(-y) I_n(y). For n = 1, ..., 60 and y = k/20, k = 1, ..., 4000, count the
  steps with g(n, y + 1/20) < g(n, y). Pass criterion, written first: the count is 0.
- Part (b): Z(y.) = sum over n >= 1 of prod over the 16 plaquettes of 2 exp(-y_p) I_n(y_p)/y_p, the
  sum stopped when a term is below 10^(-35) of the partial sum. For 2000 trials (seed 1949): y from
  {0.3, 1, 2, 4, 8, 20, 60}; y_p = y u^e with u uniform on (0, 1) and e from {0.2, 1, 3}, not below
  y/10^6. Compute prod (y_p/y)^2 Z(y.)/Z(y). Pass criterion, written first: the maximum is at most 1.
- Output: "(a) decreasing steps: 0  min ratio g(y+0.05)/g(y): 1.00012549473"; "(b) max of prod
  (y_p/y)^2 Z(y.)/Z(y) over 2000 trials: 0.0699182206328"; "PASS".
- What it can show: a failure would refute Theorem GD in D = 2. What it cannot show: anything in
  D = 4, where the plaquettes share links in a way that the D = 2 formula does not have.

## Appendix B. Search of main and of PR 10114 for the lemma

Method: a bare, depth-1, blobless fetch of `main` and of the head of PR 10114 into the worker's
scratch folder, then `git grep -l -i -E 'gaussian domination'` on the YM4D paths. PR 10133, 10134,
10141 and 10144 were not searched in this row.

- `main`: no hit.
- PR 10114: 34 files have the words. In 32 of them the words mean a Gaussian majorant for
  integrability or holomorphy, another object. Two passages are on the Frohlich-Simon-Spencer form:
  `agents/ym4d-proof/TQ55.md` section 2.2 (b), L231-L238, and its answer 2.6, L308-L311 (under
  `.claude/science/toe-ruleset-20261021/`). They say (ARGUED there): in temporal gauge the
  time-like plaquettes have the Frohlich-Simon-Spencer form in one direction only, for
  gauge-variant link variables; other directions need incompatible axial gauges; the torus keeps
  Polyakov loops; the output is a one-direction bound with no decay information; "I did not rule
  out cleverer variable choices".
- Comparison. Theorem GD uses sources that are isotropic Gaussian vectors. After the integral over
  the sources the integrand is gauge invariant. So each reflection may use its own gauge fixing of
  its two layers of crossing links, all directions are available, and no Polyakov loop enters.
  The price is the one that 6.2 (a) proves: the result is a bound on diagonal sums of plaquette
  actions, not on a two-point function. This agrees with the verdict of that passage (no decay
  information) and adds the diagonal statement, which that passage does not have.

- 2026-11-30T17:04Z (date -u at the append): Appendix B written; row finished. Nothing committed or pushed (no
  push rights; the relay copies the file). No other file of the repository was edited.

RESULT: (W-par-LF) is NOT PROVED and NOT REFUTED; no explicit y_a; no band endpoint moved (weak edge stays the existential y_F > 2^2800). PROVED here (author only, unchecked, hand proofs, no Lean): Lemma ORBIT (with labels as head couplings, clauses (i) and (iii) hold for the orbit of any entry set under any exact-marginal step, so the content of (W-par-LF) is clause (ii) along the orbit, that is ultraviolet stability in class form); Theorem GD, Gaussian domination for the SU(2) Wilson plaquette field on even tori with sides >= 4 in every dimension (prod_p (y_p/y)^2 Z(y.) <= Z(y) for 0 < y_p <= y; on file before only as a recalled method), with (GD1) E[exp(sum t_p y q_p)] <= prod (1 - t_p)^(-2), (GD2) mean plaquette >= 1 - 2/beta at every beta (1/2 at beta = 4, 3/4 at beta = 8), (GD3) P(y q_p >= A_p on S) <= prod (A_p/2)^2 e^(2 - A_p) in product form at every coupling, which is the integrated large-field clause for the Wilson head and which no TWIN weight has; Theorem FS (given Lemma N of row 1859): the cell-averaged loop cost at scale l has P(c_l >= d on W) <= exp(-y d |W|/4) for l^4 <= y d/8, so the first (1/4) log_L(y d/8) blocked scales of any chain have the integrated clause; Remark OPT (a constant-curvature field satisfies (GD1) and has c_l = 1 at l^4 = (pi^2/16) y, so Theorem FS is the limit of the diagonal bound); in the abelian Gaussian model in D = 4 the white-noise bound is invariant under the cell-averaged block with y' = y. None of this reads the group; it is supporting material for clause (ii) and no step toward the sign in clause (iii). Three attacks to carry the bound through a block step fail (fixed sources: no off-diagonal second moments, PROVED; field-carried sources and the blocked law do not pass the Schwarz step, ARGUED; tree domination with the diagonal bound stops at l^4 of order y). OPEN: (W-par-LF) in every reading; (GD-T), the integrated large-field clause for the block-averaged field at all scales of the weak zone (necessary, not sufficient, no route beside Balaban's induction); the small-field representation with explicit constants; the interacting return of rows 1874 and 1878.
