# Stage 1 - ideas written down BEFORE reading attack.md

(Only BRIEF.txt has been read at this point. Written 24 Dec. Stage 2 marks are added at the end, in a separate section, so that this part stays as it was.)

## 0. Notation and the inequality I would guess

Periodic lattice of sides D, links U in a compact group G, weight exp(-beta S_W(U)), gluino of
bare mass M entering through a real, non-negative weight Pf_M(U) (Majorana, adjoint).
Z(D;beta,M) = int dU exp(-beta S_W) Pf_M(U); M = infinity is pure Yang-Mills.
Phi(D;beta,M) = 16 log Z(D) - log Z(2D).

Elementary reformulations that I use below.

(R1) Phi is an entropy. If T is the transfer matrix in one direction and rho = T^n / Tr T^n, then
     2 log Tr T^n - log Tr T^{2n} = -log Tr rho^2 = S_2(rho), the Renyi-2 entropy of the thermal
     state. Phi is a sum of 8+4+2+1 such entropies (double one side after the other). So Phi >= 0
     by reflection positivity, and "Phi <= 1/100" says: at temperature 1/D in the box the state is
     almost pure.
(R2) dPhi/dM = 16 D^4 [c(D) - c(2D)], where c(D) = D^{-4} d log Z / dM is the condensate density.
     So "Phi falls when the gluino gets heavier" is the same as "the condensate grows when the box
     is doubled", c(D) <= c(2D).
(R3) At large M the gluino only shifts the plaquette coupling (beta -> beta + delta, delta > 0), and
     (R2) becomes: s(D) <= s(2D) for the mean plaquette action s = <1 - Re tr U_p / N>, that is
     dPhi/dbeta >= 0 for the pure theory.

My guess for the right inequality (before reading anything):
(G)  at fixed (D, beta), with thermal boundary conditions for the gluino, Phi(D;beta,M) is
     non-increasing in M. "Heavier matter, fewer thermal states, and a larger dynamical scale."
Even (G) would only give a gap of pure Yang-Mills in units of the super Yang-Mills scale at the same
bare coupling: a*Lambda_SYM ~ exp(-pi^2 beta/3) against a*Lambda_YM ~ exp(-3 pi^2 beta/11). The ratio
goes to zero like exp(-(2/33) pi^2 beta). So (G) gives a gap on the lattice at every beta, not in the
continuum. For the continuum one needs the version at fixed physical scale (idea 13).

## 1. The ideas

### I1. Real-rootedness in the gluino mass (Heilmann-Lieb / interlacing families)
At a fixed gauge field the Pfaffian of a chirally symmetric adjoint operator is a polynomial in M with
zeros only on the imaginary axis. The average over gauge fields of such polynomials is real-rooted
(in iM) for independent Haar links in several known cases: Godsil's matching polynomial, and the
"d-matching polynomials" of random lifts (Hall-Puder-Sawin), where the hypotheses are that the
exterior powers of the representation are irreducible and distinct. TO PROVE: Z(M) has no zero in
Re M > 0 at beta = 0 (all volumes, all masses including M -> 0+), then for 0 <= beta <= beta_0 by a
cluster expansion around the Heilmann-Lieb system. SPECIAL: the number of flavours enters: exterior
powers of (rep x C^{N_f}) are not irreducible for N_f > 1, so ONE flavour is singled out. The group
enters through its exterior powers. FIRST OBSTACLE: for SO(3) the exterior powers 1,3,3,1 are not
distinct (gluino "baryons" epsilon_abc), and at large beta the thermal deconfinement transition moves
with M, so in elongated boxes zeros must pinch the positive real axis: no zero-free half plane for all
beta. At best a new region at small beta.

### I2. Multivariate stability and negative association of the mass insertions
Let the mass depend on the site, M_x. At a fixed gauge field det(diag(M_x) + D_U), D_U anti-Hermitian,
does not vanish when all Re M_x > 0 (Hurwitz stable). TO PROVE: the Haar average keeps this at beta = 0
(the one-link integral is a stability preserver in the sense of Borcea-Braenden / an Asano
contraction). Then the positions of the monomers form a strongly Rayleigh measure, hence negatively
associated, which gives c(D) <= c(2D)-type comparisons between boxes from purely algebraic facts.
SPECIAL: one flavour. FIRST OBSTACLE: a plaquette weight can itself be written as a limit of
determinants of auxiliary fermions (many flavours), and U(1) with Wilson weight has a real transition
in beta, so stability cannot survive the averaging in general; only the M direction at beta = 0 is safe.

### I3. Log-convexity in log M
In a fixed topological sector Z(M) = sum_k c_k M^{2k} with c_k >= 0 (Pfaffian positivity), so log Z is
convex in t = log M; M c(M) is non-decreasing. TO PROVE: a companion inequality that controls the
DIFFERENCE 16 log Z(D) - log Z(2D), for instance that the zeros r_j(D) and r_j(2D) are ordered so that
the counting functions per volume satisfy N_D(r) <= N_2D(r); then (R2) follows by partial integration
for all M at once. SPECIAL: only positivity, so it cannot by itself be enough. FIRST OBSTACLE: convexity
of each of two extensive functions says nothing about their difference (bulk errors of order volume).

### I4. World-line expansion with signs under control
Pf_M(U) = exp( sum over closed loops gamma of a_gamma(M) chi_adj(U_gamma) ), chi_adj = |tr U|^2 - 1.
For heavy gluinos the leading coefficient is positive: the plaquette in the adjoint representation is
favoured. TO PROVE: a "ferromagnetic" representation, i.e. all character coefficients of Pf_M are >= 0
(positive definite function of the links), and then a Ginibre-type duplicate inequality "adding
positive-definite weights raises Z(twist)/Z" or lowers Phi. SPECIAL: the adjoint character is blind to
the centre, so vortices are not screened. FIRST OBSTACLE: there is no Griffiths-Ginibre inequality for
non-abelian groups; spin factors in four dimensions make a_gamma of either sign for long loops; and for
U(1) or Z_N extra ferromagnetic weight DEcreases disorder: Phi rises. The sign is the wrong one for a
gap of the pure theory except through (G).

### I5. Twisted partition functions and the exact index
With periodic gluinos and M = 0 the twisted partition functions Z_w are indices: Z_w/Z_1 is an exactly
known number in every box (1 for a purely spatial or purely temporal unit twist). So
log[Z_w/Z_1](M = infinity) = - int_0^infinity dM D^4 [c_1(M) - c_w(M)].
TO PROVE: an upper bound on the condensate difference between twisted and untwisted box, integrated over
M, that is small at one physical size. SPECIAL: supersymmetry fixes the starting value exactly at every
volume (this is stronger than a gap). FIRST OBSTACLE: the bound on the difference of condensates is
itself a clustering statement; monotonicity in M gives only the trivial direction Z_w <= Z_1.

### I6. Number of flavours as the interpolation, Pf^s
Z_s = int exp(-beta S) Pf^s, s from 1 (gluino) to 0 (pure); log Z_s is convex in s (Hoelder), and the
gap must be lost for s of order several (conformal window). TO PROVE: Phi_s is non-decreasing in s on
[0,1]: "matter screens". SPECIAL: nothing, but the statement must fail for large s at fixed physical
size or be trivially true there. FIRST OBSTACLE: same as I3 (extensive errors) - the variance of log Pf
is of order the volume in lattice units; also Pf^s is non-local for non-integer s, so there is no
transfer matrix and Phi_s >= 0 is not known.

### I7. Pure Yang-Mills as the EMPTY sector of super Yang-Mills (chiral charge as the road, not M)
H_SYM = int (E^2+B^2)/2 + lambda^dagger (-i sigma.D) lambda commutes with F = int lambda^dagger lambda.
On the Fock-empty states (F = 0, no Dirac sea) H_SYM = H_YM EXACTLY; the super Yang-Mills vacuum sits at
half filling. The algebra {Q,Q^dagger} = H gives H_YM = (1/2)(E - iB)^dagger (E - iB) and pairs every
excited pure state with a state in the one-gluino sector: spec(H_YM) minus {0} is contained in
spec(H_YM + sigma.p_A on one adjoint particle). TO PROVE: a statement about the gap as a function of the
filling F (convexity, or a Lieb-type reflection in F), or a direct lower bound in the one-gluino sector.
SPECIAL: this uses exactly the field content of N = 1 SYM (one Weyl = Majorana adjoint in d = 4) and the
Bianchi identity. FIRST OBSTACLE: exp(-CS) is not normalizable, so F = 0 has no supersymmetric ground
state; on a lattice the exact algebra is lost or doublers appear; F and half filling differ by a number
of order the number of lattice sites, so the "road" is as long as the cutoff.

### I8. Nicolai map: transport instead of interpolation
In a supersymmetric gauge theory the Pfaffian is (perturbatively) the Jacobian of a change of variables
that turns the interacting measure into a Gaussian one. TO PROVE: the map exists as a transport of
measures in a finite box with a Lipschitz bound; then a concentration or gap estimate is carried from the
Gaussian to the M = 0 theory, and a flow in M (Poisson equation for the density Pf_{M+dM}/Pf_M) carries it
further. SPECIAL: supersymmetry of N = 1 (exists for d = 3,4,6,10). FIRST OBSTACLE: known only as a formal
series in g; degree theory says that the map covers the Gaussian space "index" many times, so it is not a
bijection; and a Gaussian massless field has no gap, so the Lipschitz constant must blow up.

### I9. Majorization: a stronger and cleaner form of (G)
(G) is a statement on Renyi-2 entropies. Natural strengthening: the thermal state at mass M is
majorized by the thermal state at mass M' > M (all Renyi entropies ordered), which holds as soon as the
ORDERED level spacings of H_M do not decrease with M. TO PROVE: rho_M = E(rho_M') for a doubly stochastic
(unital, trace preserving) channel E, constructed from the gluino (for example "add a gluino pair and
trace it out"). SPECIAL: such a channel must know the coupling; a neutral spectator field with an
arbitrary M-dependence is an immediate counterexample to any general principle of this kind.
FIRST OBSTACLE: finding E. Data processing goes the wrong way for entropies in general (only relative
entropies are monotone), and entanglement between gluino and glue allows S(full) < S(part).

### I10. Decoupling as an inequality
For all gauge fields the resolvent of an anti-Hermitian nearest neighbour operator plus M decays like
exp(-arcsinh(M/4)|x-y|) (Combes-Thomas), so Pf_M = exp(const + delta-beta * adjoint plaquette + rest)
with a quasi-local rest. TO PROVE: Phi_pure(D;beta') <= Phi_M(D;beta) + eps with eps -> 0 when M grows with
the cutoff but stays below it. SPECIAL: nothing. FIRST OBSTACLE: M at the cutoff only changes the bare
action by an O(1) irrelevant term, so one needs universality (insensitivity of Phi at one physical size to
the irrelevant terms), which is a renormalization group statement at weak coupling (within reach of
Balaban-type methods?), and it gives nothing unless SYM_M has a gap up to M of order the cutoff.

### I11. Centre-stabilized small circle, adiabatic continuity
On R^3 x S^1_L with periodic gluinos the centre is unbroken for small L and small M, the theory
abelianizes and has a semiclassical gap (monopole-instantons, bions). TO PROVE: (a) a rigorous
Goepfert-Mack/Polyakov type theorem in that corner, uniformly in the cutoff; (b) no transition along a path
from (L small, M small) to (L large, M infinite). SPECIAL: exactly adjoint periodic fermions with
n_f >= 1 Majorana flavour; U(1) has no monopoles after the cutoff is removed. FIRST OBSTACLE: (b) contains
the whole problem; no monotone quantity in L is known, and part of the path crosses a real transition
(centre breaking) if M is raised at small L.

### I12. Twisted boxes, where nothing is soft at any size
With one 't Hooft flux the flat connections are isolated, so Phi (built from 3^4 = 81 boxes, because
2 x 2 fluxes cancel for SU(2)) stays bounded for L -> 0 and tends to 0 for L -> infinity. With
supersymmetry and periodic gluinos it is identically zero in units of the vacuum degeneracy at every L.
TO PROVE: that along M it stays below the threshold of a "tripling" criterion. SPECIAL: needs twist eaters,
that is a simple group with centre. FIRST OBSTACLE: scale invariance of the free twisted theory: Phi is a
positive constant c_0 for all small L, so the threshold of any correct theorem is below c_0: weak
coupling can never start the induction. Periodic gluinos destroy reflection positivity for 0 < M < infinity.

### I13. The gluino mass as a renormalization scale: comparison ACROSS cutoffs
At fixed beta a gluino of mass M makes the coupling run more slowly between 1/a and M. So (beta, M) looks
at long distance like the pure theory on a finer lattice. TO PROVE (the fixed-scale version of (G)):
Phi(2D; beta + delta_k) <= Phi(D; beta) with sum of (delta_k - asymptotic freedom value) finite, i.e. a
one-sided comparison between a lattice and its refinement, where lowering M is used as a CONTINUOUS
refinement parameter with an exact derivative formula. SPECIAL: b_0 and the loop expansion of the
Pfaffian. FIRST OBSTACLE: the derivative formula contains bulk condensates that must cancel against
d/dbeta: along the curve beta(M) one needs c(D)-c(2D) = -beta'(M)[s(D)-s(2D)] up to a summable error, a
"local Ward identity" (trace anomaly) with a rigorous remainder at order-one coupling.

### I14. Conformal completion: N = 4 with masses (N = 1*, N = 0*)
N = 4 SYM is finite, so with masses M for the adjoint multiplets the continuum limit is taken at FIXED
coupling g^2, and Lambda_YM = M exp(-8 pi^2/(b_0 g^2)). In N = 1* the confining vacuum is the S-dual of
the Higgs vacuum, which at weak dual coupling has a classical gap. TO PROVE: gap of N = 0* at large g^2 from the
dual weakly coupled Higgs phase, then monotonicity in g^2 at fixed M (one parameter less than before: no
cutoff). SPECIAL: exact S-duality, simple group. FIRST OBSTACLE: S-duality and the continuum N = 4 theory
are unproven; scalars bring flat directions and sign problems; the way from g^2 large to g^2 small is again
an order-one coupling stretch - but now in the bare coupling of a finite theory.

### I15. Softly broken N = 2 (Seiberg-Witten)
Monopole condensation gives confinement and a gap for N = 2 broken to N = 1, exactly computable; the
gluino mass is a further soft breaking. TO PROVE: persistence for soft masses up to the scale Lambda, then
beyond. SPECIAL: holomorphy, simple group (U(1) N = 2 is free, no monopole points). FIRST OBSTACLE: no
non-perturbative construction with exact holomorphy; soft breaking is controlled only for masses small
against Lambda; adds scalars that must be decoupled again.

### I16. Mass profiles and reflection positivity
Reflection positivity in a plane between two half-lattices with masses M and M' gives
Z(M|M')^2 <= Z(M) Z(M') (interface tension >= 0) and chessboard estimates for arbitrary patterns of masses
in blocks. TO PROVE: an inequality that compares a 2D-box filled with M with 16 D-boxes filled with M' by
reflecting patterns (so that bulk terms cancel exactly, which is what killed I3 and I6). SPECIAL: Majorana
reflection positivity for the adjoint gluino. FIRST OBSTACLE: chessboard estimates always bound a mixed
pattern by the pure ones, never one pure pattern by another; the wanted statement compares pure ones.

### I17. Conditioning on the coset: Z_2 gauge theory in random couplings
U = sigma V with sigma in Z_2; Pf_M depends on V only. So all theories 0 <= M <= infinity share the same
conditional law of the signs sigma (a Z_2 gauge theory with couplings beta |tr V_p|/2 and frustration given
by the Z_2 monopoles of V). TO PROVE: (a) Pf_M / Pf_M' is an increasing function of the "order" of V, so the
law of V is stochastically ordered in M; (b) Griffiths inequalities for sigma. Then Z_twist/Z is monotone
in M. SPECIAL: adjoint matter, Wilson plaquette in the fundamental representation. FIRST OBSTACLE: no
Griffiths inequality in the presence of frustration; FKG for coset variables is not available.

### I18. Stability of the finite-box criterion, with an explicit interval
Phi(D;beta,M) is continuous in M, so "Phi <= 1/100 at one size" is an open condition: a gap at M_0 implies a
gap in an interval. TO PROVE: the length of the interval in physical units: |dPhi/dM| = 16 D^4 |c(D)-c(2D)|
must be bounded by a constant times L^4 Lambda^3, a renormalized quantity. SPECIAL: at M = 0
supersymmetry gives the exact condensate and vacuum energy to first order. FIRST OBSTACLE: a bound of the
gluino bilinear by the Hamiltonian, int lambda lambda f <= eps H + C(eps), uniformly in the cutoff.

### I19. Curvature of the orbit space and gap comparison (Andrews-Clutterbuck, Bakry-Emery)
A/G has non-negative sectional curvature (Singer, Babelon-Viallet); a gluino multiplies the measure by
Pf_M. TO PROVE: Ric + Hess(beta S_W - log Pf_M) >= kappa > 0 on horizontal vectors, or a comparison of the
modulus of log-concavity of the ground state for two values of M, which orders the gaps. SPECIAL: O'Neill's
term contains the structure constants f_abc: zero for U(1), positive for simple groups. FIRST OBSTACLE: the
positive curvature term is of order one per link and is beaten by Hess S_W of order beta; only the
regularized trace (order log of the cutoff) helps, and no Bakry-Emery bound sees traces.

### I20. Sandwich by boundary conditions: periodic below, antiperiodic above
Z_anti/per = Tr(+-1)^F T^n. Pure Yang-Mills is the common limit M -> infinity of both families, and
|Z_per| <= Z_anti for every M. At M = 0 the lower family is exactly known (an index). TO PROVE: Phi_per is
non-decreasing and Phi_anti non-increasing in M, so that Phi_pure lies between an exact number and the
thermal SYM value. The difference log Z_anti - log Z_per sees only fermion-odd states, whose correlators
obey pointwise bounds (heavy valence gluino). SPECIAL: supersymmetry, spin-statistics. FIRST OBSTACLE:
without a gap the monotonicity of Phi_anti is (G) again; for periodic gluinos there is no transfer-matrix
positivity, so Phi_per has no reason to be monotone, and only an UPPER bound of Phi_pure is useful.

### I21. Replace the Wilson weight itself: gauge action induced by heavy flavours
exp(beta Re tr U_p) is a limit of products of determinants of auxiliary heavy fermions living on
plaquettes, so (beta, M) becomes a pure "random covering" problem with Haar links: average characteristic
polynomials, finite free convolution, strong convergence (Haagerup-Thorbjoernsen, Bordenave-Collins) for
large N. TO PROVE: a spectral gap statement for the averaged determinant at N = infinity and its
stability at finite N. SPECIAL: works for the class of determinantal weights; the Wilson weight is on its
boundary. FIRST OBSTACLE: with many auxiliary flavours real-rootedness fails (U(1) and Z_N have
transitions), so one needs to use non-abelian Haar measure beyond exterior powers.

### I22. Trace anomaly and spectral positivity
L d/dL log Z(L) = -L^4 <T_mumu>_L, and Phi(L) = -(integral over scales of) differences of <T_mumu>.
Low-energy theorems express M- and beta-derivatives of condensates by integrated correlators, which are
positive at non-coincident points by reflection positivity. TO PROVE: sign of s(2D)-s(D) (pure theory,
all four sides doubled) from positivity of <T(x)T(0)> plus control of the contact term. SPECIAL:
nothing except asymptotic freedom (sign of the beta function). FIRST OBSTACLE: contact terms have the
opposite sign and dominate; doubling one side at a time, energy density and pressure enter with
opposite signs, so convexity (log Tr T^n) fixes one combination only.

### I23. Large N: Phi/N^2 as an order parameter
At N = infinity Phi/N^2 is zero in a centre-symmetric phase (volume independence) and positive otherwise.
TO PROVE: the centre-symmetric region in the (1/L, M) plane, known to contain M = 0 (periodic gluinos), extends
to M = infinity for L > L_c. SPECIAL: adjoint matter, large N. FIRST OBSTACLE: the zero of Phi/N^2 is weaker
than a gap; and volume reduction itself presupposes unbroken centre, i.e. confinement at leading order.

### I24. Computer-assisted proof plus one monotonicity
The criterion at one size is a finite-dimensional statement for each beta. If a one-sided scaling
inequality (I13) or a monotonicity in beta were known, ONE verified box (interval arithmetic, positivity
bootstrap of loop equations with a positive Pfaffian) would give infinitely many beta. TO PROVE: the
monotonicity; the rest is computing. FIRST OBSTACLE: the monotonicity in beta at fixed D goes the wrong way
for the continuum (Phi grows with beta); one needs D and beta moved together.

### I25. Parisi-Sourlas reduction: a gauge theory in d = 4 with a solvable partner in d = 2
Four-dimensional gauge theory with OSp(4|2)-type supersymmetry (random-force Yang-Mills) equals
two-dimensional pure Yang-Mills for planar observables: exactly solvable, area law and gap for simple G
at every coupling. TO PROVE: a gap in the full four-dimensional theory at the symmetric point, then a road
to pure Yang-Mills by giving mass to the ghosts. SPECIAL: Casimir gap of the group in d = 2 - but U(1) has
an area law in d = 2 as well. FIRST OBSTACLE: U(1) test: the same construction works for U(1), whose
endpoint has no gap, so the road must detect the group, and only it.

### I26. Weingarten-Vafa-Witten ordering of parity-odd and parity-even gluino states
At M = 0 the lightest fermion-odd and fermion-even states are degenerate (supermultiplet). For M > 0
fermion-odd correlators are averages of single propagators, with pointwise bounds uniform in the gauge
field. TO PROVE: m_even(M) >= c m_odd(M) for M of order Lambda, with c explicit. SPECIAL: supersymmetry and
the adjoint representation (odd states exist only because gluon-gluino bound states are colourless).
FIRST OBSTACLE: known mass inequalities bound states by the pseudoscalar connected channel, which here is
unphysical; disconnected (glueball) correlators are not bounded by propagators; for M -> infinity m_odd
-> infinity, so c -> 0.

### I27. Exchange twist: Phi as a disorder operator of two replicas
Phi(one side) = -log <SWAP> in two independent copies, i.e. the free energy of an exchange twist in the
theory with group (G x G) x Z_2. In SYM with periodic gluinos the exchange-twisted partition function is again an
index (N against N^2). TO PROVE: a Tomboulis-Yaffe type inequality for the exchange twist, and an
interpolation in which the twist cost is bounded by its value in SYM. SPECIAL: exact index of the
wreath product theory. FIRST OBSTACLE: same as I5: exact numbers at one end and an unsigned derivative.

## 2. Ranking before reading attack.md
Most promising as a definite statement: I1/I2 (zero-free region at small beta including M -> 0, special
for one flavour), (G) with its limits R2/R3 (I9, I22), I13 (comparison across cutoffs), I7 (empty sector of
SYM), I12/I20 (exact twisted values), I17 (conditional law of the signs is independent of M).
Least promising: I3, I6 (extensive errors), I11(b), I14, I15 (no rigorous end point).
A filter I expect to be decisive: an inequality for Phi must survive (a) adding a decoupled neutral
field, (b) tensor powers, (c) U(1) and Z_N at weak coupling. Any argument that uses only positivity,
reflection positivity and adjointness satisfies (a)-(c) only if its conclusion is false or trivial there.

---

# Stage 2 - marks after reading attack.md (sections 0, 2, 3, 4-6, 7, 8, 9, 10, App. B.1, C)

(G) = the project's (ORD). R1, R2, R3 are its readings (2), (4.1) and Proposition H. So my guess was the same.
THERE = already in attack.md; KILLED = refuted by a counterexample there or by a short argument here;
OPEN = not there, not refuted, but no handle; NEW = survives and is pushed in Stage 3.

| Idea | Mark | Reason |
|---|---|---|
| I1 real-rootedness in M | THERE, KILLED as an exact statement | 7.5, 9: three-gluino singlet (Y = 1 +- i); Theorem Z is what is left at small beta |
| I2 multivariate stability, negative association | KILLED for SU(2) | same reason; for O(N) links in `zf.md`; two flavours on one plaquette have zeros with Re M > 0 |
| I3 convexity in log M | THERE (Lemma 1) | too weak; C1(iii). Ordering of counting functions needs zeros on a line, which is false |
| I4 character positivity | KILLED | Theorem R (Z_N) |
| I5 twisted partition functions, index | partly THERE (C.6, C.7); index: KILLED | an index does not see massless supermultiplets (SYM times a free multiplet), so no start |
| I6 number of flavours | THERE (9), KILLED | bulk line of the mixed action; extensive errors |
| I7 pure YM = empty sector of SYM | KILLED here | needs a conserved gluino number and one Weyl species on a lattice: Nielsen-Ninomiya. With 8 doublers the start is not asymptotically free, hence gapless |
| I8 Nicolai map | THERE (9) | no control of 0++ |
| I9 majorization | KILLED (ARGUED) | stronger than (ORD); single higher levels move down with M near M_s (8.2, sigma terms) |
| I10 decoupling | THERE (5) | Proposition E, (DEC) |
| I11 small circle | THERE (7.1, 7.2) | Theorem C is its rigorous shadow |
| I12 twisted boxes | KILLED here | free twisted theory is scale invariant: box number constant c_0 > threshold for all small l |
| I13 comparison across cutoffs | THERE as (CMP) with beta' < beta, and (TC) | |
| I14, I15 N = 4, N = 2 | THERE as cited roads | no rigorous end point, no control beyond soft masses << Lambda |
| I16 mass profiles, chessboard | KILLED | works for Z_N, where (ORD) is false |
| I17 conditional law of the signs | THERE in the slab (Theorems G, T); in 4D blocked by frustration | |
| I18 stability interval | THERE (Theorems B, B2) | can be improved, see Stage 3 |
| I19 orbit space curvature | OPEN, no handle | U(1) has none, good; but the order-one curvature is beaten by the Hessian of order beta |
| I20 sandwich by boundary conditions | KILLED here | by Proposition H the leading heavy-mass term (plaquette) has the same sign for periodic and antiperiodic gluinos, so for n >= 5 both families approach pure Yang-Mills from ABOVE |
| I21 induced gauge action, free probability | KILLED | auxiliary flavours destroy real-rootedness (one plaquette, two flavours) |
| I22 trace anomaly sign | THERE as the heavy end | not a general law (O(N) model in 2+1 dimensions) |
| I23 large N | THERE, reading (4) of (ORD) | |
| I24 computer + one monotonicity | OPEN | the monotonicity is (ORD) |
| I25 Parisi-Sourlas | KILLED here | the start has no positive transfer matrix, and it works for U(1) too, so the comparison would have to do everything |
| I26 mass inequalities | THERE (Proposition F, sigma terms) | |
| I27 exchange twist | THERE ("swaps of two copies") | |

Two ideas that came up while reading and that are not in the file (developed in Stage 3):
- **N1. Zeros at all scales together (an Osgood criterion).** Proposition K2 needs a zero-free width c/log n for all large n.
  The gap scale m and the distance L along the road obey d(log m)/dL <= C/width(m). So the gap can be lost only if the
  widths are SUMMABLE over the dyadic scales. This is weaker than K2 and links the speed of the zeros to the speed of the gap.
- **N2. Phase variance instead of susceptibility.** Zeros in M are excluded by a small variance of the PHASE of the Pfaffian
  in a positive (phase quenched) ensemble. Only the fluctuation over the gauge field counts, not the large
  ultraviolet part of the susceptibility that limits Proposition J.

Found later, during Stage 3 (all developed in `report.md`):
- **N3. A gluino on a coarser lattice.** The road needs neither positivity nor as many gluino modes as gluon modes; with a coarse gluino the bound (UV), the decoupling (DEC), the
  matching of couplings and the tuned mass disappear, and the end of the road is pure Yang-Mills theory at the same beta (Theorem 1).
- **N4. A square root in the stability interval.** Phi >= 0 has a small slope where it is small: distance n^{-2} instead of n^{-4} (Proposition 7).
- **N5. Other starts.** Once the end is exact, any theory that differs from pure Yang-Mills theory by a bounded factor of finitely many coarse variables can be the start (Theorem 1', Proposition 8).
- **N6. A coarse gluino with reflection positivity.** Frames on the faces of blocks give coarse links that respect positivity; the transfer operator is self-adjoint for every real mass (Lemma T). So one box number <= 0.0198 at the
  light end and zero-free widths c/log l, any c > 0, are enough (Theorem 2). An earlier note of mine that this fails for a -> 0 was wrong.
- **N7. Boxes with even sides.** There the transfer matrix need not be positive, only self-adjoint; so everything holds for all real gluino masses, not only M > -1 (Lemma E).
