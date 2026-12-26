> Row 2608. Author: Claude Opus 5.6 at max effort, stopped by the safeguard at 2026-12-24T06:51:05Z (false alarm). UNFINISHED and NOT CHECKED by another model. No proof of the mass gap. The files it names under work/, notes/ or agents/ are not copied here.

# Yang-Mills mass gap, blank-page attack

Status labels: [PROVED] complete argument, file named; [ARGUED] plausible, steps missing; [GUESS]; [FAILED].
Log started 2026-12-23. Sections are kept current; failed ideas are in section 9.

## 0. Summary

No proof of the mass gap. The basic tool is a one-scale criterion, proved in full in criterion.md and refereed once by a fresh
hostile reader (agents/referee_criterion.md; verdict "correct with fixes"; all fixes are now in criterion.md).

NOVELTY, corrected after the literature search (agents/lit.md). I found the criterion independently, but it is NOT new. It is the
"purity bootstrap" of autumn 2026: OpenAI (O(4) model, 23 Sept; Haldane gap, 24 Sept; d = 2, same exchange identity), Grover arXiv:2611.07400
(every dimension), Sessford (Lean, 11 Nov) and Bhattacharjee et al. (Preprints 202611.1282, four-dimensional Wilson action; the December versions
use exactly my x(L), with threshold 1/4097). Better thresholds are also public: arhancanli 0.030 at every L >= 1, Yeung 1/17 for L >= 512, SYLforge 0.058 for L >= 256; da Silva puts the limit of the method near 0.0594 (none of these proofs checked by me).
So nothing in sections 1-3 is a new input; they are kept because all later sections use them and because the proof is short and refereed.
The later sections say for each further result whether a published counterpart was found.

In words: put lattice Yang-Mills (Wilson action, any lattice spacing) in a periodic box of side 2L at temperature 1/L. If the thermal
state is nearly pure (second Renyi entropy x(L) < 1/44) at ONE size L, then every larger box of every shape has a gap at least
(1/L) log(1/(44x)), the infinite-volume state exists, is unique among torus limits, has a unique vacuum and the same gap.
The constants do not see the cutoff, the coupling or the group.

Not proved: that SU(N) at weak bare coupling meets the hypothesis at a physical size L independent of the cutoff. That is condition (H).

Newest items (24 Dec, 01:15), details in the sections and files named:
(N1) section 10, transverse.md [PROVED from the 2D O(4) theorem of OpenAI, 23 Sept 2026; hostile referee running]: SU(2) lattice Yang-Mills in four dimensions has a mass gap in infinite volume at EVERY bare coupling beta, however weak, on an anisotropic
     lattice whose spacing in two of the four directions is coarse (anisotropy xi >= a power of the O(4) correlation length at beta). The order-one region is crossed by a two-dimensional theorem. U(1) fails at the input (XY models).
     Not reached: transverse spacing small compared with the correlation length, i.e. the isotropic continuum limit.
(N2) agents/ratio_limit.md [PROVED conditional on the inside of the unrefereed OpenAI 4D construction; refereed by a fresh hostile reader, no failing step, ten local fixes included; a public counterpart of 22 Dec 2026 exists: arhancanli, TWO_CUTOFFS.md, with a better exponent]: 16 log Z(L^4) - log Z((2L)^4) has a continuum limit with one bare coupling for all boxes, and ONE lattice certificate x(n;beta) < 1/44 at ONE
     cutoff with n <= (1/a)^(1+eps) gives the gap uniformly for all finer cutoffs. So a certificate may lose a small power of the cutoff.
(N3) agents/stiffness.md [PROVED, negative; not refereed]: the mechanism that solved the 2D O(4) model has no direct 4D analogue; no argument that uses only upper bounds on the plaquette couplings can work.
(N4) Novelty, second search (agents/lit2.md): the area law of section 4, the replica form, the scaling statement of section 6 and better thresholds than 1/44 (0.058 for L >= 256) were all found in public, mostly unrefereed, texts of Nov-Dec 2026.

## 1. The criterion [PROVED, criterion.md]

Data: x(L) = 2 log Z(L;2L,2L,2L) - log Z(2L;2L,2L,2L). All vacuum-energy counterterms cancel, no gauge fixing, no boundary
conditions, no large-field problem. The only property used: the transfer matrix is a positive trace-class operator in each of
the four directions, and the torus partition function is symmetric in the four sides.
Mechanism: (i) sum a_k^2 <= (sum a_k)^2 squares the excited part when time is doubled; (ii) exchanging the roles of time and space shows
that doubling a space direction at most doubles it, up to a quadratic error. Net effect x(2L) <= 44 x(L)^2.

What it says about the four tests
1. U(1) and conformal theories: the theorem is true for them and its hypothesis fails at every size. Free photon: x >= 1.94 against 0.0227.
2. One fixed physical size, constants free of the cutoff: yes. But (H) must hold for all small lattice spacings at that size.
3. Nothing about decay, gap or flow is assumed.
4. For a given theory, "x(L) < 1/44 for some L" is equivalent to the gap statement on tori. The gain is that one finite box decides.

## 2. Consequences [PROVED unless marked]

2.1 Dichotomy. Either x(L) >= 1/44 for every L or x(L) -> 0 exponentially. A gapless theory in this class cannot have arbitrarily little
    entropy at low temperature: S_2 of the box (2L)^3 at temperature 1/L stays above 1/44 at all L.
2.2 Openness. For each L, x(L;beta) is continuous in every coupling of the action. So the set of couplings with a gap certified at some
    finite L is open, within actions with positive transfer matrices in all directions.
2.3 Finite certificate. For fixed computable beta each x(L;beta) is a computable number, so if x(L;beta) < 1/44 for some L, a finite computation proves the gap
    in infinite volume. On a compact interval of beta finitely many such computations suffice. (Without positivity the spectral gap problem is undecidable in general:
    Cubitt, Perez-Garcia, Wolf.)
2.4 Units. Let L(beta) = min{L = 2^k : x(L;beta) < 1/44}. If the certified phase that starts at beta = 0 ends at a finite beta_*, then L(beta) -> infinity as beta -> beta_*.
    (If L(beta_k) stayed bounded on a sequence, continuity gives x <= 1/44 at beta_* for one L, then x(2L) <= Phi(1/44) < 1/44, so beta_* would lie inside the open set.)
    In units of L(beta) the gap is bounded below by definition. So the whole mass gap problem is one upper bound on one length:
    L(beta) <= C * (perturbative length at beta).
2.5 What the ultraviolet side has to deliver. Only two numbers, log Z on the boxes (L;2L,2L,2L) and (2L;2L,2L,2L), up to a common multiple of the volume, with
    error below about 0.005 each, uniformly in the cutoff.

## 3. Sharper recursion [PROVED here, constants from calc/thr2.py]

Write lam(m;t) = log(1+S(m;t)), c(m) = log mu_0(m), e(r) = lim_T c(T,r)/T, w(M;r) = c(M,r) - M e(r).
Lemma A. For M' >= M: lam(M',r;t) <= (M'/M) [ lam(M,r;t) + t w(M;r) ].
Proof. c(T1+T2,r) <= c(T1,r) + c(T2,r) (sum a^(T1+T2) <= sum a^T1 sum a^T2), so c(M,r) >= M e(r) by Fekete. Hence lam(M',r;t) = F(t;M',r) - t c(M',r)
<= F(t;M',r) - t M' e(r). By exchange F(t;M,r)/M = log of the l^M norm of the eigenvalues in the channel of length M, which is non-increasing in M. So
the right side is <= (M'/M)(F(t;M,r) - t M e(r)), and the bracket is lam(M,r;t) + t w(M;r). QED
Lemma B. w(M;r) <= M sum_{k>=0} lam(2T_k,r;T_k)/(2T_k^2), T_k = 2^k M. Proof. Telescope c(T)/T; T(2c(T)-c(2T)) = lam(2T;T) - lam(T;2T) by exchange. QED
With M = 2t and s = S(2t,r;t): S(4t,r;t) <= h(4 log(1+s)), then S(4t,r;2t) <= psi(s) := h(4 log(1+s))^2, and so on, which gives
t w <= W(s) := sum_{k>=0} 4^(-k-1) log(1+psi^(k+1)(s)). One step t -> f t of all sides maps s to (exp(G(G(G(log(1+s)))))-1)^f, G(y) = f(y + W(e^y - 1)).
Four steps f = 5/4, 6/5, 7/6, 8/7 make one doubling. Result: the hypothesis S((2L)^3;L) < 0.0209 (L divisible by 4) is enough, against 0.0115 for the
plain doubling. More steps make it worse again (one error term per step). Lemma A was tested on exact Ising and Potts spectra (calc/factB.py).

## 4. Area law from the same number [PROVED under x < 1/44, agents/area_law.md; two hostile reads by fresh agents; NOT NEW in substance]

Setting d = 4, SU(N), Wilson action. If x = x(L) < 1/44 at ONE L, put lam = log(1/(44x)) and sigma_0 = lam/(2L^2) for x <= 1/176, else lam^2/(6L^2). Then
(a) on all cubes of side >= 9L' (L' = L, or 2^j L if x > 1/176) every electric flux e != 0 satisfies -log(Z_e/Z) >= sigma_0 * area;
(b) in the infinite-volume state |w(R,T)| <= exp(-sigma_0 R T) for all rectangles R,T >= 1 and every irrep of non-zero N-ality;
(c) V(R+1) - V(R) >= sigma_0 at every distance R. This is the form that survives a continuum limit, where w itself vanishes through self-energies.
So one number gives both the gap and confinement, with constants free of beta, N and the cutoff.
Independent check: agents/indep_physics.md (an agent that had not seen this) proves a weaker version, sigma >= min(1/(2L^2), m^2/390), by another route.
Novelty (corrected after agents/lit2.md): the statement "one number gives an area law in infinite volume" is NOT new. In d = 4: E. Yeung's notes YM-R118/R119 (11 Dec 2026; SU(2), x <= 1/80, tension 1/(28 t^2)) and SYLforge, center-area.tex,
Theorem 2 (12 Dec; x <= 0.058, L >= 256, tension 1/(280000 L^2)); in d = 3: Sussman-Alpoege (1 Nov; same form of the constant as here). Not found in d = 4: the constant log(1/(44x))/(2L^2) and the explicit force bound (c).
The step from flux free energies to loops is Tomboulis-Yaffe / Kanazawa.

## 5. A regime where the hypothesis can be verified: R^2 x T^2 with 't Hooft flux [agents/twisted.md; one fresh referee, repairs checked only by its author]

Use the flux-summed partition function Z# (projection to zero electric flux in the large plane) on Z^2 x (Z/n)^2 with one unit of 't Hooft flux through T^2. (S) in the plane and (P) hold;
the d = 2 criterion applies with threshold 1/4.6.
5.1 [PROVED] For every N >= 2, n >= 1, eps > 0 there is beta_0(N,n,eps) such that for beta >= beta_0 the infinite-plane limit has gap >= (1-eps) 2 arcsinh sin(pi/(Nn)).
    beta_0 depends on n, so this is not a continuum statement. For SU(2) Misumi, arXiv:2612.00849 (1 Dec 2026, unrefereed) has this and more.
5.2 [PROVED implication] The continuum theory on R^2 x T^2_l with flux has a gap >= c/(N l) if limsup_{a->0} D# < 1/4.6 on the single box (Nl,2Nl,l,l), l small. The Gaussian value is 0.069.
    That condition is a weak-coupling ultraviolet statement. It is open only because no construction controls ratios of partition functions of two tori.
5.3 [PROVED, negative] No inequality gap(2l) >= c gap(l) that holds at all large beta has c > 1/2. So nothing universal carries this gap to l = infinity (test 1: conformal adjoint theories
    have the same small-l gap).

## 6. Weaker than (H): a certified gap at arbitrarily weak coupling, with no rate [PROVED in scaling.md; refereed by a fresh hostile reader, fixes included]

Novelty (after agents/lit2.md): the scaling statement 6.2 and the divergence 6.1 have public counterparts (Sessford, Lean, Theorems 5.9 (iii)-(iv), 4.12, 5.18; Remondiere, Zenodo 24287758, Cor. 8.7), the replica form 6.5 and the finite certificate 6.6 too
(rStation note 4, Prop. 6.1; Smith; Sussman-Alpoege C-361-5 in d = 3). Not found elsewhere: the 16-copy form on ONE torus and the remark that undecidability of the general gap problem does not apply. All found independently here.

Call beta certified if x(n;beta) < 1/44 for SOME n, with no bound on n.
6.1 For SU(N) and every fixed n: liminf_{beta->infinity} x(n;beta) >= log 2 (twisted against untwisted partition function, ratio <= C beta^(-(N^2-1)/2)). So the certified size must diverge as beta -> infinity.
6.2 Theorem 4. If arbitrarily large beta are certified (condition (Q)), then for every theta < 1/44 there are beta_j -> infinity and sizes 2^(k_j) -> infinity with x = theta exactly. In the unit l_j = 2^(k_j) lattice steps the spacing tends to
    0 while gap >= log(1/(44 theta)) and string tension >= sigma_0(theta) hold on every torus with sides >= 2, for every j. These are bounds along the sequence; no limit of correlation functions is constructed.
6.3 Unconditional: every SU(N) has such a sequence along beta_k increasing to beta_*, the end of the certified region that starts at beta = 0. Open: (Q).
6.4 What this does not do. The uniformity is moved into the unit l_j, not removed. (Q) is weaker than (H) but still open and of the same kind. The two really differ: compact U(1) in d = 3 has a gap at every beta, yet its continuum limit
    in the natural unit is a massless photon. The bridge from (Q) to (H) is a cutoff comparison of x; with a power-law error it tolerates a certified size up to (perturbative length)^(1+delta).
6.5 Replica form [PROVED]. exp(-x) is the free-energy cost of a permutation twist: the swap of two copies of the theory in the time direction, on the SAME torus at the SAME coupling. With 16 copies everything lives on one cubic torus, and
    R(L) = 16 log Z(L^4) - log Z((2L)^4) >= x(L), so R < 1/44 suffices. The twist is a global symmetry, so local counterterms and vacuum energies are the same in both partition functions.
6.6 Finite certificate [PROVED implication]. Given explicit constants in the cutoff comparison, a continuum gap in the sense X(l) -> 0 has a proof that is one finite-dimensional integral.
For N >= 5 the Wilson action is believed to have a first-order bulk transition, so "gap at every beta" is probably false there; (Q) avoids this.

## 7. Numbers (evidence, not proof)

7.1 Size where the hypothesis holds, from published spectra (agents/physical_size.md, sqrt(sigma) = 440 MeV): S < 1/88 at box side 2L = 1.91 fm (SU(2)), 2.04 fm (SU(3)); with the finer
    threshold 0.0209: 1.81 and 1.93 fm; about 10% scale ambiguity. (My earlier rough estimate 1.6-1.8 fm was a little low.) Small-volume analytic methods end near side 0.75 fm. So the hard region is a factor
    2.5-3 in box side. At threshold 40-50% of S is the 0++ glueball with momentum, 27-44% is electric flux.
7.1b Monte Carlo of x at L = 4 (calc/D_l4.dat, D_l4b.dat, calc/integ4.py; trapezoidal rule, statistical errors only): SU(2): -0.41(22), -0.49(25), 1.45(27), 5.21(29), 7.72(30) at beta = 2.1, 2.2, 2.3, 2.4, 2.5; so x(4) is compatible with 0 up to beta = 2.2
    and leaves zero near 2.3, while x(2) does so near 1.4-1.6: the certified size grows with beta, as asymptotic freedom demands. U(1): 7.5 to 8.4(8) for beta = 1.03 to 1.6, the same plateau as at L = 2 (8.0 to 8.8): scale invariance.
7.2 Monte Carlo of x at L = 2 lattice units (calc/D_l2b.dat, statistical errors only): SU(2): 0.060(13), 0.250(19), 1.289(27), 5.87(4), 12.17(5) at beta = 1.4, 1.6, 1.8, 2.0, 2.2.
    U(1): 1.27 at 0.8, 5.33 at 0.9, 8.48 at 1.0, then 7.97 to 8.77(18) for beta = 1.1 to 2.0: a plateau, as scale invariance demands.

## 8. Literature (agents/lit.md)

8.1 Criterion: known, see section 0. 8.2 Continuum limit: a 2026 construction for cubic tori is accepted by five reviewers as a Wightman theory without gap; its theorem excludes the scalar normalisation. The missing comparison of two tori is supplied, conditionally on that
text, in agents/ratio_limit.md; Sussman's SU(2) text and A. T. Smith (Zenodo 24094979) have versions of it. 8.3 The gap is proved only at strong coupling (refereed: beta < 1/12 for SU(2), 3/16 for SU(3)).
8.4 The only model where the order-one region has been crossed is d = 2, O(4) (OpenAI, 23 Sept 2026). Its two inputs: (A) a gap at each fixed coupling with a length bound exp(pi beta + C sqrt(beta log beta)), from an exact
    inequality for the running stiffness; (B) a cutoff comparison of x at equal terminal coupling. The criterion then gives the uniform gap.

## 9. Failed or limited ideas

- Criterion using only the twist ratio Z_twist/Z at one scale [FAILED]: a monopole-free U(1) theory at large e^2 has this ratio near 1 at all scales
  and a massless photon.
- General principles alone (positivity, convexity, symmetry) [FAILED]: Coulomb and conformal phases satisfy all of them.
- Migdal-Kadanoff comparison x_exact <= x_MK [FAILED]: it would give U(1) a gap, because the recursion drives U(1) to strong coupling too.
- Bulk free energy by bounds from both sides [FAILED]: x needs log Z to absolute accuracy 0.005 in a volume where log Z itself is of order (L/a)^4.
- Extrapolating from small tori by analyticity [LIMITED, ARGUED]: in the continuum Z is analytic in each side separately in the right half plane, hence
  (theorem on separately analytic functions on a cross) in the joint region sum |arg z_i| < pi/2, hence Z(lambda n) is analytic in log lambda in a strip of half-width pi/8.
  So the weakly coupled small tori determine all larger ones exactly. But the stability is poor: an error eps at size M_0 becomes about
  eps^(c R^-4) at size R M_0. From 0.7 fm to 2 fm this needs eps far below any perturbative error.
- Thermodynamics alone does not exclude a transition [ARGUED]: if the specific heat is bounded, convexity in beta gives d log L/d beta <= C L^2, that is
  L(beta) >= c (beta_*-beta)^(-1/2) near an end point beta_*. This is consistent with a divergence, so it proves nothing about SU(N).

## 10. Lattice Yang-Mills with coarse transverse directions: a gap at every beta, crossing the order-one region [transverse.md; referee running]

10.1 Theorem W [PROVED from one external input, transverse.md]. SU(2), d = 4, Wilson action with couplings beta_a in the 12-plane, beta_b in the planes 13, 14, 23, 24, beta_c in the 34-plane.
     Input (O4): Theorem 3.1, eq. (3.3) of the OpenAI manuscript on the 2D O(4) model (23 Sept 2026, unrefereed). Then there is C_0 such that for EVERY beta_b >= 0, if beta_a >= C_0 Xi(beta_b)^100 and 0 <= beta_c <= beta_a^(-4/5),
     Xi(b) = exp[pi b + C sqrt((1+b) log(2+b))], the infinite-volume state is unique among torus limits and has a mass gap in every direction (in-plane >= c (log beta_a/beta_a)^(1/2), transverse >= c log beta_a, lattice units).
     On the physical line beta_a = beta xi^2, beta_b = beta, beta_c = beta/xi^2 (anisotropy xi) this is a gap at every bare coupling beta for coarse enough transverse spacing.
     Mechanism: the links in directions 3 and 4 are 2D O(4) spins in the 12-plane, coupled through an in-plane gauge field that is nearly frozen. The O(4) theorem supplies the disorder at the scale Xi(beta_b), where the effective coupling is of order one;
     the diamagnetic inequality and a cluster argument with nearly rank-one slab operators carry it to the gauge theory; the criterion of section 1 with a vector of box sizes turns it into a gap.
     Test 1: for U(1) the input is false (XY model: massless above the Kosterlitz-Thouless point). Test 2: not met in the continuum sense: the bound is not uniform when the transverse spacing goes to 0.

10.2 Theorem W' [PROVED from (3.61)-(3.62) of the same manuscript; my derivation, not refereed]. Limit beta_a = infinity (in-plane links equal to 1 on a simply connected piece of the 12-plane). Transverse sites y in any graph Y of degree <= 4,
     links V_j(x,y) in SU(2), couplings beta_b between V_j(x,y) and V_j(x+mu,y), any transverse plaquette term beta_c in [0, infinity] at each x. Then every bounded observable O that is charged under one of the constant rotations G(y)
     (average over V_j(.,y) -> k V_j(.,y), V_j(.,y-e_j) -> V_j(.,y-e_j) k^(-1), k in SU(2), equal to zero), with in-plane support A, satisfies
         |<O O'>| <= C |A| |O| |O'| exp(-c d/Xi(4 beta_b))     for every bounded O' at in-plane distance d, with C, c independent of beta_c and of Y.
     Proof. Fix y and put V_j(x,y) = u(x) V~_j(x,y), V_j(x,y-e_j) = V~_j(x,y-e_j) u(x)^(-1) with independent Haar u(x), x in the plane. This is a Haar-preserving change of variables. The transverse plaquettes at x are invariant under u(x), so beta_c drops out of the
     conditional law of u given V~. The in-plane terms of the four attached links at the bond e = (x, x+mu) add up to beta_b Re[u(x) (sum of 4 unit quaternions depending on V~) u(x+mu)^(-1)] = b_e Re[u(x) U_e u(x+mu)^(-1)], 0 <= b_e <= 4 beta_b, U_e in SU(2).
     This is the class of (3.61): nearest-neighbour O(4) model with |b_e| <= b and arbitrary fixed right twists, for which left rotations are a symmetry. (3.61): for boundary values of u fixed at distance r from A, a bounded O whose average over common left rotations vanishes
     has |E O| <= C |O| |A| exp(-c r/s(b)), s(b) <= Xi(b), uniformly in twists, signs and boundary values. Condition on u outside the r-neighbourhood of A, r = d/3, and on V~: O' is then a constant, and |E[O|...]| obeys the bound. QED
     Consequences. (i) <(1/2) tr V_j(x,y) V_j(x',y)^(-1)> <= C exp(-c|x-x'|/Xi(4 beta_b)): R x 1 loops in the mixed planes decay exponentially in R for every beta_b and beta_c. The same bound holds for R x n loops, but with the rate not growing in n: no area law.
     (ii) What is NOT controlled is the sector neutral under all G(y): the transverse loops. At beta_c large these are the 4D gauge-invariant fields. So in this limit the whole difficulty of the problem sits in the neutral sector.
     (iii) No general argument leads from decay of charged observables to decay of neutral ones [ARGUED]. Example: 2D O(4) spins with bond weight 1 + kappa exp(b u_x.u_y). Writing it as a sum over neutral bond variables (coupling 0 or b) and using (3.61) for each choice, charged observables decay
     at the rate c/Xi(b) for every kappa >= 0. But for b large the weight is a narrow well like the one of van Enter and Shlosman (cond-mat/0205455, n-vector models, d >= 2), and their contour argument gives a first-order transition in kappa, that is, two states that differ in a neutral
     observable (the density of aligned bonds). I have not written out the contour estimate for this weight.

10.3 The ladder. Number of directions in which the lattice spacing may be taken to zero with a proved gap: 0 (strong coupling, Osterwalder-Seiler 1978); 1 (Hamiltonian lattice at strong coupling); 2 (transverse lattice: this section, see also agents/transverse_uniform.md); 4 is the problem.

## 11. Barriers: what any proof must use

11.1 A family with every structural property and no uniform bound [PROVED]. Take SU(2) with a unit vector n_x in S^2 in the adjoint representation at each site and weight exp(beta sum_p (1/2) tr U_p + kappa sum_{x,mu} n_x . Ad(U_{x,mu}) n_{x+mu}), beta, kappa >= 0.
     For every kappa the torus partition function has (S) and (P): the time-like part of the kernel is a product of exp(beta (1/2) tr U U'^(-1)) and exp(kappa n.n'), both of positive type, followed by the projection on gauge-invariant functions. Centre symmetry and
     reflection positivity hold. kappa = 0 is pure SU(2) Yang-Mills (times a trivial factor). On a FIXED finite torus kappa -> infinity forces n_x . Ad(U) n_{x+mu} = 1; in the gauge n = e_3 the links become U = diag(e^{i t}, e^{-i t}), each link contributes the same factor
     (Laplace's method: Ad(U)_{33} depends only on the coset), and (1/2) tr U_p = cos t_p. So x_kappa(L;beta) -> x_{U(1)}(L;beta) for each L. For beta in the Coulomb phase of U(1) (perimeter law: Guth 1980, Froehlich-Spencer 1982) x_{U(1)}(L;beta) >= 1/44 for EVERY L,
     because x < 1/44 would give an area law (section 4; the proof uses centre twists only and applies to U(1) with a finite subgroup). Hence for fixed large beta the certified size of the family is not bounded uniformly in kappa.
     Consequence: an argument for x(L) < 1/44 that uses only gauge invariance under SU(2), centre symmetry, positivity, symmetry of the torus and bounds uniform in kappa is wrong. It must use the absence of matter quantitatively.
11.2 Only upper bounds on the plaquette couplings are not enough [PROVED, stiffness.md Theorem C]. On the subcomplex Z^2 x (boundary of a square) with couplings 0 or beta there is long-range order at large beta. In d = 2 the O(4) proof works for all couplings 0 <= b_e <= b; nothing like that is true in d = 4.
11.3 The mechanism of the O(4) proof is not term by term in d = 4 [ARGUED]. In d = 2 the running stiffness decreases by a commutator term of definite sign. In d = 4 the one-loop coefficient 11/3 = 4 - 1/3 appears after the cancellation of quadratically divergent pieces: a cost of order L^2 (a mass-like term) against a gain of order log L.
     Any inequality of this type must first have the quadratic pieces cancelled by exact gauge invariance.
11.4 "A gap at every bare coupling" is false for some actions with all the good properties [PROVED from a published theorem]. van Enter and Shlosman (arXiv cond-mat/0306362, Theorem 2; Comm. Math. Phys. 255 (2005) 21) show with reflection positivity and
     chessboard estimates: lattice gauge models with plaquette action ((1 + L(U_p))/2)^p, L the normalised trace, in d >= 3 have for large p a coupling beta_t where the free energy is not differentiable (they write out U(1) in d = 3 and state the general case for U(1), SU(n)).
     Take SU(2), d = 4, integer p: the weight exp(beta ((1 + (1/2)tr U_p)/2)^p) is a class function of positive type, so (S), (P), reflection positivity, gauge invariance and centre symmetry hold, and the naive continuum limit at large beta is Yang-Mills.
     Claim: x(n;beta_t) >= 1/44 for ALL n. Proof: if x(n;beta_t) < 1/44, then x(n;.) < 1/44 - delta near beta_t; criterion.md, Theorem 2 gives a gap uniform in the volume there, so the plaquette correlations are summable uniformly, the second derivative of log Z/V is bounded
     uniformly in V, and the free energy is C^1 at beta_t, a contradiction. QED
     So an argument for the gap at every beta that uses only these properties is wrong; a proof must use either the Wilson action itself at intermediate beta, or only weak bare coupling. For the Wilson action with N >= 5 the same phenomenon is believed to occur (numerical evidence).
11.5 Window [ARGUED]. The criterion needs a box larger than the correlation length (about 1.9 fm for SU(2)), while constructive ultraviolet methods stop where g(L) is of order one (about 0.75 fm). Twisted boundary conditions, sharper thresholds and unequal sides move both ends, but none that I know closes the factor 2.5-3.
