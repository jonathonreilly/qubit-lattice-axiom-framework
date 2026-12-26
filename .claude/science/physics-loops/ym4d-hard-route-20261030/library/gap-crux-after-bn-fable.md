author: anthropic/claude-fable-5-2 (laptop subagent), FINISH row 2005
started: Tue Dec  1 09:25:18 UTC 2026

# The crux after BN: direction and attack (row 2005)

Status log (times UTC from `date -u`):
- 09:25 file created; reading the crux card, GOAL.md, FINISH.md rules and rows 1992-2004.
- 09:43Z reading done; check 2004 (L123-L130) received from the lead and used; Sections 1 to 7 written below in one pass.

Labels: PROVED, CITED, ARGUED, GUESSED. Nothing here is checked by another model. No computed step is load-bearing; there is no script and no Lean file (Section 8 says why).

Credit. Theorems BN, BN' are row 1992 (check 1993). Theorem TN, Theorem OBS and Proposition F2 are row 1995 (check 2004). The chain, its exponential-family form and the one-step horizontal estimate (Proposition W) are row 941. The transfer operator and the consumer are those of Ethan Sussman and Levent Alpoge (with Claude and Codex), on Balaban's method. The sentence "integrate the relative endpoint gauge with its induced score" is check 2004, L128; Section 4 does that.

## 1. Reading log and matches

Read in full: the crux card; GOAL.md; FINISH.md L1-L82 and rows 1960-2006 (row lines); `gap-bntyp-fable.md` (row 1995); `gap-band-ledger-opus.md` Sections 2 to 5; `gap-direction-fable.md` Sections 1 to 4 (row 1967); row 1992 Section 3; check 2004 Sections 6 (end) and 7; row 941 L225-L245. Read at the RESULT line: rows 1983, 1984, 1985, 1990, 1991, 1994, 1999, 2001, 2002, 1968, 1672.

Keyword counts over `library/*.md` before deriving (files with a hit): Tomboulis 138, Mack 137, vortex free energy 45, Polyakov 107, deconfin 116, anisotrop 167, Kogut 48, electric flux 128, Casimir 171, step scaling 52, Migdal 90, hierarchical 58, Feynman-Hellmann 26, orbit space 47. So the thermal reading of the purity, transport in beta, twist ratios, vortex inequalities, anisotropy and decimation are all on file. I do not re-derive them.

Not found on file: a two-neighbour recursion that closes on gauge-invariant functions. `grep -i "orbit-space recursion|recursion on the orbit|gauge-averaged kernel|quotient chain"` has no hit in rows 1992-2003. Row 1995 Section 7 item 3 lists it as open ("no row has that"). Check 2004 L128 says what it must do. Row 941 has the one-step horizontal estimate only. Section 4 is that recursion.

## 2. Direction (ARGUED)

**2.1 Why the frame-space family stops.** Rows 1992-2004 work on M = (S^3)^E, the slices in temporal gauge. Three of their limits are facts about frames, not about the theory:
- the zero-field floor beta >= sqrt 3 of (BN') needs y_2 = -x. On a torus with even periods, -x = x^g with g = (-1)^(x_1+x_2+x_3). So -x and x are one gauge orbit;
- pattern a, the worst pair of the GUIDE runs, is (h, h^g) with g = (-1)^(x_3): again one orbit;
- F2 uses u = <c, w_e>, a pair of static charges. Check 2004 L125: on invariant functions this test drops out.
The fourth limit is real: the hypothesis takes a supremum over the pinned ends (Theorem OBS shows the middle slice cannot be averaged in the class C of row 1995).

**2.2 What a full solution needs (all on file; rows 1672, 1940, 1967).** (W): an explicit weak step from the release floor 2^2800 down to order one. (M): a decay statement at order-one effective coupling for the actions that the chain produces, with typical and not worst-case environments. A decay statement for the Wilson weight at one beta near 1 is an exit only if it survives the change of action. So row 2006 (move the lower endpoint to 1.02) is on the path only through the method, not through the number.

**2.3 The choice.** I looked for a line with a provable first step that is not the seed and not on file. I found one that changes a tool on the critical path: put the BN recursion on the orbit space, and at a time scale N. Reasons:
1. It removes the three frame limits of 2.1 by proof (Section 4.4).
2. Its hypothesis at scale N has a margin of order one at the physical scale, for every finite torus (Section 5). The frame-space hypothesis has a margin of order 1/beta^2 at best (F2) and a true margin of order (m a)^2 for the neutral part.
3. It uses no bilinear form of the coupling. So it applies to any reflection-symmetric nearest-slab effective action. This is what an exit of a scale chain needs (2.2).
4. It answers the owner's second question in a precise form (Section 3.2).
It does not supply (W) or (M). It is a consumer with the right variables. The producer is still open, and Section 6 says exactly where.

## 3. The owner's two questions

**3.1 Must the cell be the cube with six links per site? (ARGUED from first principles.)** No law forces the cube. Three things are needed and each can be kept on other cells. (a) A transfer operator and reflection positivity in time need only a product structure: any spatial cell complex times the time axis. Theorem G-BN of Section 4 uses only this: a compact slice space, a symmetric positive kernel and a compact symmetry group. (b) Fewer links per site, or fewer plaquettes per link, raise every worst-case threshold on file by a constant factor (the thresholds 1/3, 0.36, 2/3, 1.01 of the ledger, Section 2.3, are counts of neighbours). (c) Anisotropic couplings (strong in time) turn the slice chain into a heat-kernel chain and make the time-like factor of every bound closer to a Gaussian. But the band is not a constant. Its width is more than 2^2800 in beta because the trajectory needs beta -> infinity on every lattice: a change of cell changes the scale parameter by a finite factor, so it moves the strong endpoint by a constant and the weak endpoint not at all. The cost is the rest of the account: the Lean definitions (`CubicPeriodSublattice`), Balaban's cubic blocks and the port of the Sussman-Alpoge account, the hypercubic step to O(4), and for anisotropy one more parameter to tune (the speed of light). One geometry does change the problem: a hierarchical (Migdal-Kadanoff) lattice makes the block step exact at every coupling, but it has no reflection positivity and no Euclidean limit, so it is a model and not a regularisation. Verdict: keep the cube for the trajectory; use other cells only as test beds for a method at order-one coupling.

**3.2 Are the rare configurations the mechanism? (PROVED parts are in Section 4.4; the rest ARGUED.)** Two kinds must be kept apart.
(i) *Centre-twisted frames* (pattern a, the pair (x, -x), a single-site centre flip). These are not configurations of the theory. They are two names of one orbit. In the invariant chain they are not bounded, they are summed: the law of the middle slice given the two neighbour orbits is the mixture over all relative frames g, with weight proportional to the partition function Z(beta(x + y^g)) (Section 4.1). A frustrated frame has a weight that is exponentially small in beta times the number of mismatched links. The sum over frames is what projects on states without static charge. So for charged sectors the twisted frames are the mechanism: without them every charge sector would have the vacuum energy. For the neutral gap they are neither obstacle nor mechanism, once the recursion is on orbits.
(ii) *Frustrated patterns of the field itself* (negative plaquettes, thin vortices, large-field regions). Here "rare" depends on the scale. A pattern with probability e^(-c beta) per cell has about e^((12 pi^2/11 - c) beta) copies in a correlation volume, since (m a)^(-4) = e^((12 pi^2/11) beta) on the trajectory (W2 of the ledger). So a pattern with c < 12 pi^2/11 = 10.77 is dense at the physical scale and cannot be an error term there; it must be part of the estimate. A single negative plaquette has c about 2. The smallest closed thin vortex (one link at -1, six plaquettes) has c = 12 > 10.77 (pi^2 < 11): thin closed vortices are just rare enough to be errors, so they are not the mechanism at weak coupling. What is dense at scale 1/m is thick structure, smooth at the lattice scale, and Balaban's large-field regions at the last scales (their probability per block is small only while the effective coupling is small). A proof can use this in one way only: carry the bad set as a random environment with its own law, and prove decay through the typical environment. Row 859 and row 1967 name this tool; Theorem OBS (row 1995) proves that in a general chain it cannot be done by averaging the response; rows 1984 and 1991 show the layer form gives an area law at best. What is new in this note for the question: on the orbit space the worst pairs found so far are not in the supremum at all (Section 4.4), and at time scale N the supremum over ends has a margin of order one (Section 5). So the part of "worst case" that was a frame artefact is removed, and the part that is real is isolated as hypothesis (H_N).

## 4. Theorem G-BN: the two-neighbour recursion on the orbit space (PROVED by hand; unchecked)

### 4.1 Setting and definitions

Setting of row 1992, 3.1: Lambda a finite three-dimensional torus, M = (S^3)^E, sigma, S, beta, the chain W_n, T, Omega, P, nu. Let K be a closed subgroup of the gauge group G = SU(2)^(sites), acting on M by w -> w^g. Facts used (each is immediate from the definition): the action is by isometries of M; sigma and S are invariant; <x^g, w^g> = <x, w>. K = G is the case of interest; K = {1} gives the frame-space recursion; K = the centre gauge group is a middle case.

Free-end kernels: L_n^x is the law on M^n with density proportional to exp(beta <x, y_1> + beta sum_(j<=n) S(y_j) + beta sum_(j<n) <y_j, y_(j+1)>), and Q_n(x, .) the law of y_1. A function is *invariant* if it is K-invariant. If f is invariant then Q_n f and P f are invariant (the law L_n^(x^g) is the image of L_n^x under the diagonal action).

For x, y in M put

    Phi_y(w) := integral over K of exp(beta <y^g, w>) dg,        mubar_(x,y)(dw) proportional to exp(beta <x, w> + beta S(w)) Phi_y(w) sigma(dw),
    nubar_(x,y)(dw) proportional to exp(beta S(w)) Phi_x(w) Phi_y(w) sigma(dw).

Phi_y is K-invariant in w and in y. nubar is a K-invariant law, symmetric in (x, y). For K = G, Phi_y(w) is the partition function of a fundamental Higgs field of unit length in the gauge field w with hopping given by y, and nubar_(x,y) is the three-dimensional gauge law with two such fields integrated. For invariant f, mubar_(x,y)(f) = nubar_(x,y)(f) (average the change of variable w -> w^g over K). Put Gbar(x, y) := nubar_(x,y)(f). It is smooth, symmetric, and invariant in each argument.

**The response constant.** abar_K := sup over x, y in M and smooth invariant f with nubar_(x,y)(abs(grad f)^2) > 0 of

    abs(grad_x Gbar(x, y)) / ( nubar_(x,y)(abs(grad f)^2) )^(1/2),       grad_x Gbar(x, y) = Cov_(nubar_(x,y))( f, s_x ),   s_x(w) := grad_x log Phi_x(w).

s_x is the induced score of check 2004: s_x(w) = beta times the mean of the tangent part at x of w^(g^(-1)) over g with weight proportional to exp(beta <x^g, w>). It is horizontal at x. The supremum reads only the orbits of x and y.
**The base constant.** b_K := sup over x and invariant f of beta abs(Cov_(m_(beta x))(f, w)^tan) / ( m_(beta x)(abs(grad f)^2) )^(1/2) (the free-end one-step law; this is beta (kbar_h/gamma_c)^(1/2) of row 941 for the law m_(beta x) in place of pi_x).

Both constants are finite: the densities are smooth and positive on a compact manifold, so each law has a Poincare inequality with a constant uniform in (x, y), and abs(s_x) <= beta abs(E)^(1/2).

### 4.2 Statement

**Theorem G-BN.** Fix beta, Lambda, K. Assume (a) abar_K < 1/2 and (b) b_K < kappa_+ := (1 + (1 - 4 abar_K^2)^(1/2))/(2 abar_K). Let cosh(omega) = 1/(2 abar_K). Then for every smooth K-invariant f:

    abs(grad P f)^2 <= e^(-2 omega) P( abs(grad f)^2 )   pointwise on M;

the spectrum of P on the K-invariant mean-zero part of L^2(nu) lies in [0, e^(-omega)]; and for the stationary chain, abs(Cov(F(X_0), G(X_t))) <= norm(F)_2 norm(G)_2 e^(-omega abs(t)) for K-invariant F, G in L^2(nu). For K = G this is exponential clustering along the time axis of all gauge-invariant functions of one slice, in the Gibbs state of Lambda x Z, with m = omega. If (a), (b) hold with one abar_0 < 1/2 and one b_00 < kappa_+(abar_0) for a family of tori, the rate is uniform in the family.

### 4.3 Proof

*Step 1 (the bridge identity).* Let n >= 2, f invariant and smooth. Then

    Q_n f(x) = E[ Gbar(x, y_2) | y_0 = x ],      and the same with abs(grad f)^2 in place of f.            (4.1)

Proof. The density of L_n^x is exp(beta <x, y_1> + beta S(y_1) + beta <y_1, y_2>) R(y_2, ..., y_n), and R is invariant under the diagonal action of K on (y_2, ..., y_n). Let rho be the measure R dy_2 ... dy_n. Change variables (y_2, ..., y_n) -> (y_2^g, ..., y_n^g) and average over g in K: for every bounded function A(y_1) B(y_2) with B invariant,
    integral of A(y_1) B(y_2) dL_n^x = c integral of rho(dy_2 ...) B(y_2) integral of A(w) exp(beta <x, w> + beta S(w)) Phi_(y_2)(w) sigma(dw).
With A = f this is c integral rho B Zbar(x, y_2) Gbar(x, y_2), and with A = 1 it is c integral rho B Zbar(x, y_2), where Zbar is the normaliser of mubar. So E[f(y_1) B(y_2)] = E[Gbar(x, y_2) B(y_2)] for every invariant B; take B = 1. abs(grad f)^2 is invariant because K acts by isometries. QED

*Step 2 (two terms).* Differentiate (4.1) at x in a tangent direction: grad Q_n f(x) = T1 + T2 with T1 = E[ grad_x Gbar(x, y_2) | y_0 = x ] and T2 = grad( Q_n Q_(n-1) phi )(x), phi(y_2) := Gbar(x_0, y_2) with x_0 = x frozen. (The law of y_2 given y_0 = x is (Q_n Q_(n-1))(x, .): given y_1, the slices after it have the law L_(n-1)^(y_1).) **phi is K-invariant.** This is the point: on M the frozen function m_(beta(x + y_2))(f) of rows 1992 and 1995 is not invariant; the mixture is.

*Step 3 (constants).* Let kappa_n be the least constant with abs(grad Q_n f)(x) <= kappa_n (Q_n abs(grad f)^2 (x))^(1/2) for all x and all smooth invariant f. It is finite (uniform Poincare inequality of Q_n(x, .), and grad Q_n f(x) = beta Cov(f, w)^tan under that law).
T1: abs(grad_x Gbar(x, y_2)) <= abar_K (nubar_(x,y_2)(abs(grad f)^2))^(1/2); take the mean, use the Cauchy-Schwarz inequality and (4.1) for abs(grad f)^2: abs(T1) <= abar_K (Q_n abs(grad f)^2 (x))^(1/2).
T2: Q_(n-1) phi is invariant and smooth, so abs(T2) <= kappa_n kappa_(n-1) ( (Q_n Q_(n-1)) abs(grad phi)^2 (x) )^(1/2). By the symmetry Gbar(x, y) = Gbar(y, x), abs(grad phi(y_2)) = abs(grad_y Gbar(x, y_2)) <= abar_K (nubar_(x,y_2)(abs(grad f)^2))^(1/2). The mean over y_2 is again Q_n abs(grad f)^2 (x) by (4.1). So abs(T2) <= kappa_n kappa_(n-1) abar_K (Q_n abs(grad f)^2 (x))^(1/2).
Hence kappa_n <= abar_K + abar_K kappa_n kappa_(n-1), and if abar_K kappa_(n-1) < 1 then kappa_n <= abar_K/(1 - abar_K kappa_(n-1)) (kappa_n is finite, so the linear inequality can be solved).

*Step 4 (induction and limit).* kappa_1 <= b_K by definition (Q_1(x, .) = m_(beta x)). The map k -> abar/(1 - abar k) and the base condition are those of Theorem TN of row 1995, 3.3 (scalar case): kappa_n -> kappa_- = e^(-omega). As n -> infinity at fixed Lambda the density of Q_n(x, .) and its x-gradient converge uniformly to those of the kernel of P (row 1992, 3.3 Limit; check 1993 Sections 3, 6). So abs(grad P f) <= e^(-omega) (P abs(grad f)^2)^(1/2) for invariant f. P is compact and positive on the closed invariant subspace; an eigenfunction f = P f/r with r > 0 is smooth and invariant; integrate against nu to get r <= e^(-omega) (row 941, Proposition W). The covariance bound follows from the spectral theorem. QED

### 4.4 What changes against rows 1992 and 1995 (PROVED unless marked)

1. **Pattern a and the zero-field pair leave the supremum.** abar_G reads (x, y) only through the orbits. (h, h^g) is (h, h). On an even torus (x, -x) is (x, x). So the proved floor beta >= sqrt 3 of (BN') and the all-ends exclusion beta >= 2 + 2 sqrt 3 of check 2004 are not floors of (a), (b) by their own proofs. For the centre subgroup alone the same holds, because both gauge functions are centre-valued.
2. **F2 does not apply.** Its test function is not invariant. The ceiling that remains is the true one: e^(-omega) is at least the largest Rayleigh quotient of P on invariant mean-zero functions, so omega <= the neutral gap of Lambda x Z.
3. **The frame mixture is explicit.** For K = centre, Phi_y is a finite sum, and mubar_(x,y) is the mixture over z of m_(beta(x + y^z)) with weights proportional to Z_(beta(x + y^z)). At (h, h) the term z = 1 has field 2 beta everywhere; a term with r flipped links has a field 0 on r links.
4. **Free photon (ARGUED; the group of the Gaussian model is not compact, so the theorem is not applied, the modes are computed).** Precision beta(2 + d^* d) on 1-forms, quotient by exact forms: the invariant chain is the chain of co-closed modes, and the response of the mode k is 2 abar(k) = 2/(2 + k^2), so cosh(omega_k) = 1 + k^2/2. The recursion is exact in every physical mode and has no response on the gauge modes, where rows 1992 and 1995 had eps = 1. On a torus the least k^2 tends to 0: the hypothesis fails uniformly in the torus, as it must for a massless theory.
5. **What does not change.** The supremum over the two end orbits stays. Theorem OBS (a chain with trivial K) shows it cannot be replaced by a mean over the middle slice in a group-blind way. At large beta the margin 1 - 2 abar_G is at most about (m a)^2/2. So at N = 1 this is still a tool for order-one coupling. Section 5 treats that.
6. **Scope.** The theorem gives the cylinder state of each spatial torus (form (1) of Theorem TN-M1r). The passage to every Gibbs limit (check 1993 Section 10) uses pinned ends z in M; an invariant version needs kernels with an end pinned up to gauge. Not done here.

## 5. The same recursion at time scale N, for a general symmetric kernel (PROVED by the same lines; unchecked)

Let k(x, y) be any continuous strictly positive symmetric kernel on M x M, smooth in each variable, diagonally K-invariant, with positive integral operator T (for example T^N of Section 4, or the slab-to-slab kernel of a reflection-symmetric effective action). Let Q_n be the free-end kernels of the chain with weight k(x, y_1) k(y_1, y_2) ... and P its Doob transform. For invariant f put Gbar(x, y) := E[ f(y_1) | y_0 = x, y_2 in y K ] (the midpoint of the bridge with the far end pinned up to K). Then Step 1 holds with the same proof (only the invariance of the weight of the slices from y_2 on is used), Gbar(x, y) = Gbar(y, x) by the symmetry of k, and Steps 2 to 4 hold word for word with

    a_k := sup over x, y, invariant f of abs(grad_x Gbar(x, y)) / ( E[ abs(grad f(y_1))^2 | x, yK ] )^(1/2),     grad_x Gbar = Cov( f(y_1), grad_x log kbar(x, y_1) | x, yK ),   kbar(x, w) := integral over K of k(x^g, w) dg.

**Corollary G-BN-N.** Apply this to k = T^N (N time steps of the Wilson chain). Call a_N its constant and b_N its base constant. If (H_N): a_N < 1/2 and b_N < kappa_+(a_N), then abs(grad P^N f)^2 <= e^(-2 omega_N) P^N abs(grad f)^2 for invariant f, cosh(omega_N) = 1/(2 a_N), and the neutral gap of Lambda x Z is at least omega_N/N.

**Proposition MARGIN (PROVED for each fixed torus).** For fixed beta and Lambda, a_N -> 0 as N -> infinity. Proof: T^N(x, w)/lambda_0^N -> Omega(x) Omega(w) uniformly with its x-gradient (T^N = T T^(N-2) T, the kernel of T is smooth, T^(N-2)/lambda_0^(N-2) converges in operator norm to the rank-one projection). So grad_x log kbar(x, w) -> grad log Omega(x) uniformly in w, a constant in w, and its covariance with f tends to 0 relative to (Var f)^(1/2). The bridge laws have densities bounded above and below uniformly in N, so one Poincare constant serves all of them. QED
So for every finite torus (H_N) holds from some N on. The criterion is complete: it has no floor in beta. With a_N of order e^(-m N) the rate omega_N/N tends to the true gap (ARGUED). All content is in the uniformity of N in the torus, and N must be of order 1/(m a).

**Reading.** (H_N) is a statement about a slab of thickness 2N with both ends pinned up to gauge: the gauge-invariant content of the middle slice responds to the orbit of an end with energy-norm constant below 1/2. At N of order the correlation length this is a statement with margin of order one, about one law (the slab law), in invariant variables. It is the form in which an exit of a scale chain can be stated for an effective action: only the symmetry and positivity of the slab kernel are used.

## 6. What failed, and what is left

- **The crux is not proved.** No statement on the calibrated trajectory is proved. No band endpoint moved.
- **(H_N) uniformly in the torus is equivalent in content to the neutral gap at that coupling, plus worst-case ends.** I did not prove (H_N) at any coupling above the range of row 836. At N = 1 and beta = 51/50 the supremum over end orbits is open; rows 1994-2003 bound frame-space responses and their obstructions (the orbit obstruction of row 2002) concern recovery of a source on an orbit, which the invariant form does not ask for. Whether they transfer is not checked.
- **Tried and dropped: a proved floor for (a) at large beta.** A candidate end is a layer of 3-links alternating i sigma_3 and -i sigma_3: the bridge law then has a two-dimensional layer with a continuous symmetry at leading order, and a toron-like slow invariant mode. I could not turn this into a proved lower bound on abar_G (it needs a variance lower bound in an interacting law). GUESSED: abar_G >= 1/2 on large tori at large beta. It does not affect Section 5, where N grows.
- **Tried and dropped: a proved floor for (TN-a) from a single-site centre flip (a Gribov-type degeneracy of the frame).** Check 2004 already excludes all-ends TN above 2 + 2 sqrt 3; not needed.
- **Twin test.** Theorem G-BN and Corollary G-BN-N hold verbatim for U(1) and in every dimension. They are consumers and read no group. The U(1) hypothesis fails in the Coulomb phase by the conclusion. So this note is not a gate instance of the card (Section 3 of the card); it changes the variables of the tool, not the physics input.
- **Left, in order.** (1) A cross-provider check of 4.3 Step 1 and Step 3 (the symmetry of Gbar and the use of (4.1) for the second term). (2) GUIDE: measure a lower bound for abar_G at 51/50, 1.30, 1.60 with invariant test functions (plaquette and 1 x 2 loop sums against the score) and flat, twisted-holonomy and rough ends; compare with 0.58, 1.48, 4.5 of row 1992. (3) A typical-end form: Theorem OBS forbids a plain mean; a weight on end orbits (row 1995 Section 7 item 2) is now a statement on the orbit space, where the wells of a slice are physical. (4) The pinned-up-to-gauge end kernels, to reach every Gibbs limit.

## 7. Summary

| Statement | Label |
|---|---|
| The zero-field floor of (BN'), pattern a and the all-ends exclusion of TN use pairs of slices that lie on one gauge orbit (even tori) | PROVED |
| Bridge identity (4.1): for K-invariant f, Q_n f(x) = E[Gbar(x, y_2)], Gbar the mean of f in the frame-mixture law; Gbar is symmetric and invariant in both ends | PROVED by hand, unchecked |
| Theorem G-BN: abar_K < 1/2 and the weak base condition give gradient contraction and time clustering for K-invariant functions, cosh(omega) = 1/(2 abar_K); K = G: all gauge-invariant slice observables | PROVED by hand, unchecked |
| F2's ceiling and the two proved floors do not apply to the hypothesis of Theorem G-BN; the remaining ceiling is the neutral gap | PROVED (the non-application); no positive range proved |
| Free photon: exact in every co-closed mode, no gauge-mode response | ARGUED (mode computation) |
| Corollary G-BN-N: the same for any symmetric positive K-invariant kernel, in particular T^N and slab kernels of effective actions | PROVED by the same lines, unchecked |
| Proposition MARGIN: for each finite torus a_N -> 0, so (H_N) holds for large N; the criterion has no floor in beta | PROVED (fixed torus) |
| (H_N) uniform in the torus at any coupling in the band | **OPEN** |
| Owner question 1 (cell geometry): constants only; the cube stays for the trajectory | ARGUED |
| Owner question 2 (rare configurations): twisted frames are summed, not bounded, on the orbit space; density count 12 pi^2/11 separates error patterns from mechanism | PROVED part in 4.4; count ARGUED |
| A floor for abar_G at large beta | GUESSED, not proved |
| (PUR-io), (W), (CUB-SEED), (EC), (M-1r) | OPEN, unchanged; no band endpoint moved |

## 8. Computation and Lean

No proof step in this note is a computation. The one numeric comparison (12 > 12 pi^2/11, that is pi^2 < 11) is in an ARGUED paragraph. So there is no script and no Lean file under `ym4d-after-bn/` (the folder is empty). No Monte Carlo was run. No subagent was used. Only this file was written.

Log: 09:25Z start; 09:40Z prior-work greps done; 09:43Z Sections 1 to 8 written; end 09:43Z.

RESULT: Crux NOT PROVED; no band endpoint moved. Direction: leave the frame space, not the recursion. PROVED by hand (author only, unchecked): Theorem G-BN, the two-neighbour recursion of rows 1992/1995 closed on gauge-invariant functions by integrating the relative end gauge (bridge law = three-dimensional gauge law with the two neighbour slices as integrated Higgs fields; response = covariance with the induced score); abar_G < 1/2 with a weak base condition gives time clustering of all gauge-invariant slice observables on Lambda x Z at rate arccosh(1/(2 abar_G)). The zero-field floor sqrt 3, pattern a, the all-ends exclusion 2 + 2 sqrt 3 and the charged test of F2 are frame artefacts (pairs on one orbit, or a non-invariant test) and do not bound this hypothesis. Corollary G-BN-N: the same for any symmetric positive invariant kernel (T^N, slab kernels of effective actions); Proposition MARGIN: on each finite torus the scale-N hypothesis holds for large N, so the criterion has no floor in beta and an order-one margin at the physical scale. Group-blind and dimension-blind (a consumer, not a gate instance). OPEN: (H_N) uniform in the torus at any band coupling; a typical-end form; every Gibbs limit; (PUR-io), (W), (CUB-SEED), (EC), (M-1r) unchanged. Owner questions answered in Section 3.
