# cmtei-selectedfields-opus: full pressure entrance -> gap for the selected October SU(2) theory

FINISH row 2274, committee Phase I probe. Work in progress; sections are added as they are checked.

Checker: Claude Opus 5.5 (laptop subagent), 2026-12-05. Claim under check: library/cmteh-thermalport-astra62.md
(row 2245, record clone ~/ym4d-lead/clone). Pinned sources read from local clean clones verified by `git rev-parse HEAD`:
OpenAI-YM-20261028 at 3456e5e75cf8d4cd558955a5c7638fba2d68f464 and YM at 319ecd5274241200b27bb5b143a59133fd670ea6
(scratchpad/ext-2260-src/{oai,ymrepo}, `git status` clean). Line numbers below are at those pins.

## 0. Primary declarations read first

- PublicWilson.lean L20-33: plaquette U(x,i)U(x+e_i,j)U(x+e_j,i)^{-1}U(x,j)^{-1}; energy sum over Site x Directions
  (i<j, each unoriented plaquette once) of 1 - Re tr/(n+1); for SU(2) n+1=2. Law = Haar product with density
  exp(-beta*energy)/normaliser on the hypercube of side l = period p * denominator N in all four axes. CITED.
- PublicWilson.lean L50-57: mesh = 1/denominator N; place uses ZMod.valMinAbs, values in (-X/2, X/2] in lattice
  units. finiteMoment integrates the product of insertions at the single coupling beta N p. CITED.
- PublicWilson.lean L75-90: suitable = closed support strictly inside the open box (-P/2,P/2)^4 in every slot;
  Converges = for every arity, token list and separated test: eventually suitable along the order, and one row
  with a FULL-N limit at EVERY suitable index p, and the row along the order tends to the test integral of the
  unselected kernel. CITED.
- ChallengeSpec.lean L177-188: Properties (p o q) uses the refined order; wilson clause reads
  T.correlation none (T.project o v). CITED.
- ChallengeSpec.lean L12-22: WilsonRegularity has only running coupling, continuity, gauge invariance and a
  finite stencil. No translation or reflection covariance of insertions. CITED.

- YM/Euclid/Words.lean L119-148: gram a w v = S.expect(reflect w a ++ v); RP = Gram positivity over positive words
  incl. the empty word; the Euclidean `Hierarchy` = Basic, RealSpin (signed permutations + conjugation only),
  Homogeneous (all real 4-translations), RP, RPSmear, Smooth, Capped. No continuous rotation here. CITED.
- YM/OS/Dynamics.lean L57-61: a Chamber is the Gram space `Schwinger S a` (dense span of point words in `Future`,
  i.e. distinct positions at strictly positive time) with a semigroup and `atBirth`: E(t)[w] = [travel w t]. CITED.
- YM/Phase/Mixture.lean L30 omega = plant(empty word); L127-148 Selection/Certificate: per-phase Hierarchy,
  per-phase O(4) (`sym i : R.Oriented`), `heat : C.leaps.UniqueHeat` (selected vacuum unique, no rate). CITED.
- YM/EveryPhase/Pack.lean L117-132 Almanac: per-character chambers, actors, isometries J i, `links i : Attachment`,
  `baseR : actors atPoint = F.action`. YM/Fields/Spectrum.lean L103-106 `Intervenes`: isometry, intertwines all
  real 4-translations, J(vacuum) = chamber omega. YM/Next/BOUNDARY/Core.lean L198-204 `Attachment.measures`:
  Wightman momentum diagonal measure of x = chamber joint measure of Jx. Projection.lean L44-50 `boltzmann`,
  L97-100 `bHeat_pair`: <x, J* E(s) J x> = int exp(-s p_time) d(momentum.diagonal x). CITED.
- PublicView.lean L30-49: the public WightmanTheory is `view F.action`, whose EnergyMomentumMeasure is
  F.action.momentum.region; HierarchyBridge.lean L27-42: public H = stateSpace F.action, correlation s =
  S.useAt (spectator F s), selected = F.α.atPoint, centeredTrace = TraceExtension.center F. CITED.
- Construction.lean L15-40 `constructed`: for each order p there are q, S, F, L (Almanac), ... with Properties,
  Contacts, Reconstruction and per-phase Wightman axioms. CITED (Lean source not rebuilt by me; the source's own
  `Challenge.lean` L6 `sorry` is the challenge statement, not used by `constructed`; not re-verified here).

## 1. Finite statement (target slice, all characters, non-dyadic X)

Hypotheses as in the brief: beta = beta_{N,P} > 0 fixed on all auxiliary cubes, 3 <= D <= X = P/a, aD <= r,
Phi_2(D) <= 1/100, full untwisted periodic Z (all eight electric characters, all eigenvectors with multiplicity).
Inputs: positive rectangular transfer in each direction (Z(L) = sum_j lambda_j^{L_i}, lambda_j >= 0 with multiplicity)
and the dyadic contraction Phi_2(2t) <= 70 Phi_2(t)^2 on Phi_2(t) <= 1/100 (row 2206 checked it).

1a. PROVED (re-derived line by line). p(L) = log Z(L)/prod L_i decreases in each side: with three sides fixed,
    p = V_3^{-1} log ||lambda||_u and l^u norms decrease in u. Put s_k = Phi_2(2^k D), q = 7/10. Induction:
    70 s_0 <= 7/10 and 70 s_{k+1} <= (70 s_k)^2, so 70 s_k <= q^{2^k} and every s_k stays in the sublevel.
1b. PROVED. Non-dyadic X: choose k with Y = 2^k D <= X < 2Y (exists since D <= X). Then
    Phi_2(X) = 16 X^4 (p_X - p_{2X}) <= 16 X^4 (p_Y - p_{4Y}) (p_X <= p_Y; 2X < 4Y gives p_{2X} >= p_{4Y} after four
    one-side moves) = 16 (X/Y)^4 (s_k/16 + s_{k+1}/256) < 256 (17/256) s_k <= (256/15) s_k, using s_{k+1} <= s_k and
    17*15 = 255 <= 256. Auxiliary cubes up to side 4Y <= 4X are used, all at the same beta.
1c. PROVED. Doubling time first: Phi_2(X) = 8 d_t + 4 d_1 + 2 d_2 + d_3 (expanded: F((2X)^4) = 16F - 8d_t - 4d_1 - 2d_2 - d_3),
    each single-direction defect >= 0. So d_t <= (32/15) s_k <= (32/1050) q^{2^k}.
1d. PROVED. With p_j = lambda_j^X / sum lambda^X over ALL eigenvectors (multiplicity, all characters),
    e^{-d_t} = sum p_j^2 <= p_0 = max p_j, so S_X := (1 - p_0)/p_0 <= e^{d_t} - 1 <= 2 d_t (d_t <= 1/2).
    2^k > X/(2D) and q < 1 give
        S_X <= (64/1050) exp(-log(10/7) X/(2D)) <= (64/1050) exp(-m P),  m = log(10/7)/(2r),
    the last step from X/D >= Xa/r = P/r. Any repeated top eigenvector would put a 1 into S_X; 64/1050 < 1, so the
    top is simple. rho = largest excited ratio satisfies rho^X <= S_X, so rho <= (64/1050)^{1/X} e^{-c/D} <= e^{-ma}.
    The statement in the brief is CONFIRMED, including X = D, odd X and X not of the form 2^k D.
1e. Budget for multiplicities and thermal wrap. Both error terms of Section 3 below are controlled by S_X and
    theta = S_X/(1+S_X), which are full traces with multiplicity: the bound needs no count of distinct levels and no
    sector bookkeeping. Section 6 (shortcut S1) shows the multiplicity count is necessary and the inequalities are
    sharp, so "distinct eigenvalues only" fails.

## 2. The centered estimate by a second, basis-free route

Notation of the note (cmteh L93-114): T = T_raw/lambda_0 >= 0, P_Omega, P_perp = 1 - P_Omega, n = X, Z_* = Tr T^n =
1 + S_X, slab operator B (width w) centered so Tr(B T^{n-w}) = 0, g = g_0 + j, g' = n - 2w - g, Q = B* T^g B >= 0,
four-copy gaps h_0, h' with h_0 + h' = n - 4w - 2g, so g' = n/2 + (h_0+h')/2 and n - w = g/2 + g'/2 + n/2.

PROVED (my route: Hilbert-Schmidt Cauchy-Schwarz, no eigenbasis, no dropping of off-diagonal entries).
 (i)   Z_* F(g) = Tr(Q T^{g'}) = <Omega, Q Omega> + L,  L := Tr(Q T^{g'} P_perp)   (T^{g'} = P_Omega + T^{g'} P_perp).
 (ii)  <Omega,Q Omega> = ||T^{g/2} B Omega||^2 = |x|^2 + ||T^{g/2} P_perp B Omega||^2, x = <Omega,B Omega>, and
       ||T^{g/2} P_perp B Omega||^2 <= rho^j ||T^{g_0/2} P_perp B Omega||^2 <= rho^j Z_* F(g_0)   (by (i),(ii) at j=0).
 (iii) Wrap: by cyclicity L = Tr( (T^{h_0/2} Q T^{h'/2}) (T^{n/2} P_perp) ), so
       L <= ||T^{h_0/2} Q T^{h'/2}||_2 ||T^{n/2} P_perp||_2 = sqrt(Z_* F_4) sqrt(S_X),
       since ||T^{n/2}P_perp||_2^2 = Tr(T^n P_perp) = S_X and ||T^{h_0/2}QT^{h'/2}||_2^2 = Tr(Q T^{h_0} Q T^{h'}) = Z_* F_4.
 (iv)  Mean: 0 = Tr(B T^{n-w}) = x + Tr(B T^{n-w} P_perp), and Tr(B T^{n-w} P_perp) = Tr((T^{g/2} B T^{g'/2} P_perp)(T^{n/2}P_perp)),
       so |x|^2 <= ||T^{g/2} B T^{g'/2} P_perp||_2^2 S_X = Tr(Q T^{g'} P_perp) S_X = L S_X.
 Together: Z_* F(g) <= rho^j Z_* R_0 + (1 + S_X) L, hence
       0 <= F(g) <= e^{-m a j} R_0 + (1 + S_X) sqrt(theta) sqrt(F_4),
 which is the note's (1) (cmteh L136). Trace-class: T^{n/2} is Hilbert-Schmidt because Tr T^n = Z_* < infinity;
 B, Q are bounded. All operators commute with T where used. rho = 0 is allowed (then (ii) gives 0).
 Agreement with the note's eigenbasis proof (cmteh L118-138): same three inequalities; my (iii) does not drop the
 off-diagonal Q_{ki}, so it is a different derivation of the same constant.
 GUIDE (floating point, not a proof step): cmtei-selectedfields-opus/trace_check.py tests (i)-(iv) and (1) on random
 positive T with repeated eigenvalues, random complex non-diagonal B; see Section 7.

## 3. One explicit mixed positive-time word through the four copies

Word: W = (O(v,f) - c_1)(O(z,h) - c_2), v ~ Theta_c = TraceExtension.center F (degree 4), z ~ J_00 - J_11
(J = F.sector.energy, indices 0,1 spatial, time = timeAxis = Fin.last 3, Space/Index.lean L20). f,h complex
C_c^infinity, disjoint supports in times [delta, b], 0 < delta < b. O(v,f) = a^4 sum_x f(place x) O_{N,p}(v,x), and
O_{N,p} carries a^{-4} (degree 4), so the smear of an n-slot list carries a^{4n}: a^8 (W), a^16 (one pair),
a^32 (two pairs) (Lean `counts`).

3a. Reflection signs. CITED, concrete family (YM/Source/Construction.lean L71-98: `translation` literal,
    `reality`, `rotated` for signed s) and YM/Extraction/Pairs.lean L17-19 `reflectedK`:
    C.seen(reflectedToken v)(reflect P) u = star(C.seen v P (pullC u)) for C.ref v.1 <= N. PROVED from these:
    Theta W(U) := conj W(theta* U) = a^8 sum conj f(place x) conj h(place y) O(v_dag, theta x) O(z_dag, theta y) (minus
    constants), with v_dag, z_dag the raw reflected tokens. Under the time mirror R = diag(1,1,1,-1) a tensor
    component J_{mu nu} gets R_mu R_nu: J_00 and J_11 each get (+1)^2, so J_00 - J_11 is even as a class; a mixed
    component J_{0,time} would be odd (sign -1). Theta_c is real and mirror-even: CITED Centered.lean L76-78
    `trace_adj` (S.adj ... timeAxis (theta T J) = theta T J). Reality: `trace_real` (Centered.lean L69).
    At finite mesh the raw reflected representatives are kept; only the continuum reading needs the class
    (`S.at_project`, HierarchyBridge.lean L53-54). Seam: place(theta y) = -place(y) except at the coordinate P/2
    (Pairs.lean L26-60 `native_tie`), excluded by strict suitability.
3b. Mesh rounding. l = floor(delta/a) - R, u = ceil(b/a) + R (R = stencil time radius incl. mirror), w = u - l,
    j = floor(t/a), h_0 = ceil(eta/a), d = 2u + j + h_0. Copy windows (lattice time): [-u,-l], [l+j, u+j],
    [-u+d, -l+d], [l+j+d, u+j+d]; gaps g = 2l + j, h_0, wrap h' = X - 4w - 2g - h_0 > 0. In physical units
    a j -> t, a h_0 -> eta, a d -> d_* = 2b + t + eta; the train spans (-b, 3b + 2t + eta), so P/2 > 3b + 2t + eta
    plus margins makes all four copies suitable in the unshifted valMinAbs chart (re-derived; agrees with cmteh L91).
3c. The eight-slot reading. Slots (z_dag, v_dag, v, z | z_dag, v_dag, v, z), anchors
    (theta y, theta x, x' + j e_t, y' + j e_t | theta y'' + d e_t, theta x'' + d e_t, x''' + (j+d) e_t, y''' + (j+d) e_t),
    weight a^32 conj h conj f f h conj h conj f f h at the placed anchors. U = W - M deletes slots: each of c_1, c_2,
    M, conj M removes its slot or copy, so F_4 is a finite polynomial in (M, conj M) with coefficients that are
    smears of lists of arity 0, 2, 4, 6, 8, each with a product test supported in a compact subset of the
    separated set (within a copy: f, h disjoint; between copies: time gaps >= 2 delta and eta). PROVED.
3d. Moving tests. The lattice translate by aj samples f(. - aj e_t) on the placed sites (literal `translation`
    plus no seam crossing). f(. - aj e_t) -> f(. - t e_t) in every C^k seminorm on a common compact K. At fixed p,
    uniform boundedness on the Frechet space D_K (each L_{N,p} continuous, pointwise bounded because the full-N row
    limit exists for every f in D_K, PublicWilson.lean L87-89) gives sup_N |L_{N,p} f| <= A max_{|g|<=s} ||d^g f||_inf,
    so moving tests converge to the fixed-test row value. PROVED (standard Banach-Steinhaus for Frechet spaces;
    re-derived; agrees with cmteh L159-168). No sup-norm bound of the insertions in N is used anywhere: only smeared
    readings at fixed p appear, which is why "insertions can grow with the cutoff" does not matter.
3e. Order of limits. (1) holds at every jointly good N for this p, with theta_N <= (64/1050) e^{-mP} uniform in N.
    Full-N row limits exist (all lists, all fixed tests), so the limits along the good N exist and equal the rows:
        F_p(t) <= e^{-mt} R_p + (1 + eps_P) sqrt(eps_P) sqrt(F_{4,p}(t)),  eps_P = (64/1050) e^{-mP}.
    Then p runs along the good cofinal part of the SAME refined order; each row converges along the order to the
    unselected integral (PublicWilson.lean L90), so F_{4,p}(t) is bounded and the error -> 0. No diagonal (N(p), p)
    sequence is used. PROVED. Result (2): 0 <= omega(Theta W tau_t W) - |omega(W)|^2 <= e^{-mt}(omega(Theta W W) - |omega(W)|^2),
    omega = S.read = the unselected (mixed) table (AcceptanceSpec.lean L47; HierarchyBridge.lean L44-56).

## 4. Phase mean, variance, support, continuity

PROVED (re-derived; my D_i >= 0 step uses the chamber norm directly instead of the RP clause).
 - Point words: for a finite combination A of distinct strictly-positive-time point words, replace each slot by a
   unit-mass bump on a shrinking ball; (2) holds for each smear, and both sides converge by continuity of the
   unselected kernel on conf (Table.Smooth / `smooth` with s = none). So (2) holds for A at every t >= 0.
 - D_i(t) >= 0: in any chamber of (F.α.ensemble i) (Almanac.chambers i, Pack.lean L118), with v_i = [A] - m_i Omega_i,
   m_i = omega_i(A) = <Omega_i,[A]> (Mixture.lean L30, gram with the empty word), D_i(t) = <v_i, E_i(t) v_i>
   = ||E_i(t/2) v_i||^2 >= 0 (E_i self-adjoint semigroup, E_i(t) Omega_i = Omega_i).
 - Mixture: omega(Theta A tau_t A) - |omega(A)|^2 = int D_i(t) dmu + int |m_i - m_A|^2 dmu (mu probability,
   CITED HierarchyBridge.lean L82 `normalized`; mixture identity for each distinct word L105-112;
   Theta A tau_t A is a sum of distinct words because the reflected part lies at negative time).
 - The variance term does not depend on t and is <= e^{-mt} D_omega(A,0) -> 0. So it is 0.
 - i -> m_i is continuous (HierarchyBridge.lean L96-104 `characterContinuity`), mu has full support (L82 `support`);
   a nonzero |m_i - m_A|^2 at one character would be positive on an open set of positive measure. Hence
   omega_i(w) = omega(w) for EVERY character and every distinct positive-time word w; by `Homogeneous` (all real
   translations) for every distinct word. No almost-everywhere intersection over uncountably many words is used.
 - Control (PROVED, agrees with cmteh L214): two constant deterministic phases with a_1 != a_2 and weights pi, 1-pi
   are each RP and clustering; the mixture has connected correlation pi(1-pi)|a_1-a_2|^2 at every t. So the mixed
   rate (2) is exactly what forces the means together; centering phase by phase first would hide it.

## 5. Dense vectors, the real-time identity, and the excitation

5a. Which vectors are dense. In a Chamber the dense set is span{[w] : w in Future} (Kolmogorov.lean L34-38 `Gram`, `dense` at L37;
    Schwinger.lean L26 `Future` = words with distinct positions at strictly positive time; empty word allowed).
    These are POINT words, so the bump step of Section 4 is needed and suffices. v_A = [A] - omega(A) Omega runs
    over P_perp(dense set), dense in Omega^perp. At fixed t both sides of (2) are bounded quadratic forms, so
    <v, E(t) v> <= e^{-mt} ||v||^2 on all of Omega^perp of the selected chamber (Gram = selected readings = mixed
    readings by Section 4). PROVED. The Wightman-side `OperatorContent.dense_words` (AcceptanceSpec.lean L124) is NOT
    used: density on the Euclidean side plus an isometry is enough in this direction.
5b. The identity tying the heat reading to real time. CITED: for x in the Hilbert space of `actors i`,
        <x, J_i* E_i(s) J_i x> = int exp(-s p_time) d mu_x(p),   mu_x = (actors i).momentum.diagonal x
    (Projection.lean L97-100 `bHeat_pair`, from `Attachment.measures` Core.lean L198-204 = equality of the Wightman
    momentum measure and the chamber joint measure through the isometry, and `boltzmann` Projection.lean L44-50).
    At i = atPoint, `baseR` (Pack.lean L132) gives actors atPoint = F.action, and the public theory is
    `view F.action` with EnergyMomentumMeasure F.action.momentum.region (PublicView.lean L40-49).
    PROVED from these: J isometric and J Omega_W = omega (Spectrum.lean L104-106) give <J x, omega> = <x, Omega_W>,
    so x perp Omega_W implies J x perp omega and int exp(-s p_t) d mu_x <= e^{-ms} ||x||^2 for all s >= 0. For b' < m,
    mu_x{p_t <= b'} <= e^{-(m-b')s} ||x||^2 -> 0. Translation invariance of Omega_W (FieldCore.covariance) gives
    mu_{Omega_W} = delta_0. Hence momentum.region{p_t < m} = P_{Omega_W}: simple vacuum, time spectrum in
    {0} u [m, inf). Neither surjectivity of J nor the spectrum condition is needed for this direction.
5c. The excitation is in the same space. In chambers atPoint (a Chamber of the selected ensemble), w = one token
    of Theta_c at time r/2. <Omega,[w]> = selected Euclidean VEV of center F = 0 (Centered.lean L66
    `centerIn_vac`; WilsonTrace.lean L48 `center`, L53 `euclidean`). ||[w]||^2 = selected reading at (-r/2, r/2) of (adj Theta_c, Theta_c)
    = euclidean r by `trace_adj`, and r^8 log^2(1/r) traceTwo(r) -> 3 dim g/pi^4 > 0 (ChallengeSpec.lean L173-174),
    so ||[w]|| > 0 for small r. [w] is in Omega^perp of the SAME chamber on which 5a acts. J atPoint is onto
    (Projection.lean L20-25 `reaches`), so some x != 0, x perp Omega_W has J x = [w]; mu_x is a nonzero measure on
    {p_t >= m}. Nonempty excited spectrum, bottom in [m, inf), exact value undetermined. PROVED from CITED.
    Second route (mine, needs no centering clause): for the raw one-token word the connected norm is
    euclidean-type reading minus |VEV|^2; the reading blows up like r^{-8} log^{-2}(1/r) while |VEV|^2 is
    r-independent (Homogeneous), so the connected vector is nonzero for small r. ARGUED (same trace_adj input).

## 6. False shortcuts (each with an explicit allowed counterexample)

S1. Dropping thermal multiplicities. PROVED counterexample (numbers Lean-checked, `R2274.multiplicity`).
    T = diag(1, 1/2, 1/2, 1/2, 1/2) (one top, one excited LEVEL of multiplicity K = 4), w = 1, g = 2, h_0 = h' = 1,
    n = 10, g' = 6. B diagonal with B_ii = 1 (i > 0) and B_00 = x = -4 * 2^{-9}, so Tr(B T^{n-w}) = 0. Then
    L = 4 * 2^{-8} = 2^{-6}, Z F_4 = 2^{-28} + 2^{-4}, S_X = 4 * 2^{-10}, while the multiplicity-free count is
    S'_X = 2^{-10}. Times 2^38: L^2 = 2^26 > S'_X Z F_4 = 2^24 + 1, but L^2 <= S_X Z F_4 = 2^26 + 4. Mean:
    |x|^2 = 2^{-14} = S_X L (equality) > S'_X L. So both wrap inequalities fail by the factor K without
    multiplicities, and the full-trace inequalities are sharp. In the Wilson transfer the multiplicities come from
    the eight electric characters, the cubic and translation degeneracies; the full trace Z counts them all.
    GUIDE: exact rational random test (trace_exact.out): 600 cases, no failure of (i)-(iv) or (1);
    sup L^2/(S_X Z F_4) and sup |x|^2/(S_X L) reach 1 (sharpness). A first floating-point run reported
    "violations" up to 10^6 (trace_check_float_FAILED_rounding.out). ARGUED cause: cancellation in P_perp and in the centering when S_X is tiny (down to ~1e-30 there); not diagnosed case by case. The exact rerun of the same inequalities has no failure.
    Not a counterexample; recorded as a failed numerical route.
S2. Choosing a different Euclidean extension on a coincidence set. PROVED counterexample to "the gap gives clustering
    of the October contact distributions". `Hierarchy.Contacts` (ContactSpec.lean L12-14) is a separate existential
    for each (s, n, labels), with no uniqueness and no cross-arity consistency. Given an admissible family D_n, set
    D'_4(f) = D_4(f) + c int f(x, x, y, z) dx dy dz (c != 0), keep D'_2 = D_2. This functional is continuous on all
    compactly supported smooth tests and vanishes on every f with tsupport in the separated set (x_1 = x_2 there is
    excluded), so D'_4 is admissible. For f supported near the diagonal x_1 = x_2 at negative times and g its
    positive-time translate, D'_4(Theta f tau_t g) - D'_2(Theta f) D'_2(g) = [old value] + c (int f(x,x)dx)(int g) does
    not tend to 0. So clustering, and any OS positivity, of contact-extended distributions are not consequences of
    (2); the spectral statement is unaffected because chambers use only distinct point words.
S3. Neutral trace instead of the full entrance. PROVED (re-checked by hand; same example as cmteh L56): on two
    configurations swapped by the cut, T_s = (1/2)[[1+s,1-s],[1-s,1+s]], 0 < s < 1, strictly positive entries; even
    vector eigenvalue 1, odd vector eigenvalue s. Every neutral projected trace is 1 (zero neutral defect), while
    S_X = s^X -> 1 as s -> 1 at fixed X. So a neutral-sector pressure bound cannot bound S_X or theta.
S4. One growing period-mesh diagonal. PROVED (cmteh L185): a_{N,p} = 1_{N > p} has row limit 1 at every p but is 0
    on the diagonal N = p. Bounds proved only along one diagonal give no row value, hence nothing about the
    public `Converges` reading; the argument above never uses a diagonal.

## 7. Scope: spectrum conclusion versus a full mixed OS construction

Inherited from the October source (CITED, not rebuilt by me):
 - per-phase Euclidean Hierarchy (Basic, RealSpin = signed permutations + conjugation, Homogeneous, RP, RPSmear,
   Smooth, Capped) (Words.lean L141-148; Mixture.lean L141); O(4) covariance on separated configurations for the
   mixed table (`motion : X.turns.Oriented S`, Spec/Closed.lean L39) and every phase (Mixture.lean L142);
 - per-phase Wightman axioms incl. Poincare covariance and the forward-cone spectrum (FieldCore, Core.lean L34-44;
   Construction.lean L27 `(view (L.actors i)).Axioms`); selected vacuum uniqueness WITHOUT rate
   (Mixture.lean L148 `heat`; every phase: EveryPhase/Vacuum.lean L146);
 - existence of contact extensions per (s, n, labels) (ContactSpec.lean L12-14; Construction.lean L22);
 - Capped: derivative bounds on spaced configurations with constants depending on arity, labels, order
   (Table.lean L97-100); scalar OS + arity-linear growth ONLY for the selected centered trace on
   ZeroDiagonalSchwartz (AcceptanceSpec.lean L68-79).
New from the argument, conditional on the entrance (PROVED here from CITED inputs):
 - exponential clustering (2) of the MIXED table on every separated registered-field polynomial, rate m;
 - omega_i = omega on every distinct word for EVERY character (the mixture collapses on separated configurations);
 - mixed chamber vacuum simple; selected (indeed every phase's, using links i and cores i) Wightman time
   generator has simple vacuum and spectrum in {0} u [m, inf), with nonempty excited part.
Still required for an unrestricted mixed-field OS construction (not supplied by the argument):
 (a) a canonical or at least cross-arity-consistent contact extension, its OS positivity and clustering on
     non-separated tests (S2 shows these do not follow);
 (b) identification of Wilson smears with overlapping supports with that extension (Converges only covers
     separated tests, PublicWilson.lean L73, L87);
 (c) E0'-type growth uniform in arity for all fields on full Schwartz tests (Capped constants depend on arity and
     labels; the source's arity-linear growth is for one scalar on diagonal-flat tests);
 (d) O(4) and permutation symmetry of the extended distributions (Oriented is stated on conf n);
 (e) independence of the refinement / uniqueness of the limit (not claimed by anyone; JW does not require it);
 (f) the entrance itself on the refined October periods (P1).
NOT CHECKED by me: cmteh L235 (character space is a singleton via `Resolution.Out.onto`, Mixture.lean L78-86) and
cmteh L248 (equality of phase boundary distributions). ARGUED route: Section 4 gives character_i(slot w) = omega(w)
for all i (`receives`, Mixture.lean L89-91); if the compression algebra is generated by slot operators, injectivity
in `onto` forces one character. I did not verify the generation step. Neither claim is used for the spectrum.

## 8. Verdicts

1. Finite statement: CONFIRMED (PROVED, re-derived). S_X <= (64/1050) exp(-log(10/7) X/(2D)) for every integer
   X >= D (non-dyadic included), all characters and multiplicities; simple top; rho <= e^{-ma};
   theta <= (64/1050) e^{-mP}. Centered bound (1) re-derived by a basis-free Hilbert-Schmidt route.
2. Selected registered-field statement: HOLDS, conditional on (P1) the entrance as stated, (P2) correctness of the
   pinned October Lean declarations (cited, not rebuilt: concrete insertion covariances, chambers, Almanac,
   Attachment, bHeat_pair, Reconstructed fields), (P3) the brief's finite inputs (positive rectangular transfer
   and the dyadic contraction for the PublicWilson action at beta_{N,P} > 0). Simple vacuum and spectrum of the
   actual F.action time generator in {0} u [m, inf), m = log(10/7)/(2r), excited part nonempty. No step failed.
3. Claimed OS scope: the note's own scope paragraphs (cmteh L264-268) are accurate. The argument does NOT give an
   unrestricted mixed-field OS construction; items (a)-(f) of Section 7 remain. A claim that the gap yields
   clustering or positivity of the contact-extended distributions is false as stated (S2).

## Verification record

- Lean 4.36.0 (commit 611c117bfaf7) on the Mac mini, folder "/Volumes/SANDISK SSD/lean-replay/r2274", run as
  `lean -j1 -M 4000 R2274.lean` at 67 percent free memory; plain `decide`, Nat only. Exit 0. Verbatim:
  ```
  'R2274.constants' does not depend on any axioms
  'R2274.multiplicity' does not depend on any axioms
  'R2274.counts' does not depend on any axioms
  ```
  Negative control R2274neg.lean (`2^26 <= 2^24 + 1 := by decide`) rejected: "decide proved that the proposition
  ... is false", exit 1. Files: cmtei-selectedfields-opus/R2274.lean, R2274.log, R2274neg.lean, R2274neg.log.
- Guide scripts (not proof steps): trace_exact.py / trace_exact.out (exact rationals), trace_check.py /
  trace_check_float_FAILED_rounding.out (float, failed by rounding).
- Independence: I am the same model as the row-2260 checker of this note; I saw only its FINISH summary line, not its
  file. This check is not independent of row 2260 in the sense of the working rules. My derivations of (1) and of
  D_i >= 0 use different routes from cmteh.
- Not done: rebuild of the October or YM sources; check of `Resolution.Out` generation; check of Frequencies.lean
  sign convention (cited by cmteh L246 only; my 5b uses only the momentum measure as the public theory defines it).

RESULT: The finite statement is PROVED (re-derived; S_X <= (64/1050)exp(-log(10/7)X/(2D)) for every X >= D, all
characters with multiplicity; the centered four-copy bound (1) re-derived by a basis-free Hilbert-Schmidt route,
constants Lean-checked, no axioms). The selected registered-field statement HOLDS conditionally: under the entrance,
the cited October declarations and the brief's finite inputs, the mixed table clusters at rate m on all separated
words, every phase has the same separated readings, and the actual F.action time generator has a simple vacuum and
spectrum in {0} u [m, inf) with a nonzero excited vector (the centered trace) in the same chamber. No step failed.
Shortcuts that fail, with counterexamples: dropping multiplicities (sharp, Lean-checked numbers), a neutral trace,
a single diagonal, and choosing contact extensions (the gap does not give clustering or positivity of October's
contact distributions). OS scope: no unrestricted mixed-field OS construction follows; contact uniqueness and
positivity, overlapping-support Wilson limits, arity-uniform full-Schwartz growth and extended O(4) remain open.
First unproved step: the entrance itself, Phi_2(D) <= 1/100 at beta_{N,P} on cofinal refined October periods.
