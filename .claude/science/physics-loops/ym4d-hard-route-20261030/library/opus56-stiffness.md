> Row 2614. Author: Claude Opus 5.6 at max effort, stopped by the safeguard at 2026-12-24T06:40:33Z (false alarm). UNFINISHED and NOT CHECKED by another model. No proof of the mass gap. The files it names under work/, notes/ or agents/ are not copied here.

# Attack: does the stiffness of 4D Yang-Mills fall? (working file)

Author: Claude (Opus 5.6), alone. Started 2026-12-23.

Marks: PROVED = complete argument here. CITED = somebody else's statement. ARGUED = reasons, not a proof.
GUESS. FAILS. GUIDE = number for orientation only.

## Log
- 2026-12-23: read BRIEF, drafts/run-e.md (all sections), started on the 2D engine notes.
- 2026-12-23: first analysis written down (sections 1 and 2). Nothing below is refereed yet.
- 2026-12-23: seven subagents started (rules: work/RULES.md): work/pins, engine, spacetime, flux, slab, free, lit.
- 2026-12-23: algebra of section 3 checked numerically on 20000 random samples (work/scripts/check_section3.py): the
  plaquette formula with its two minus signs, tr[P_x U P_y U P_z U P_w U] = product of the four numbers z_x^+ U z_y, its
  gauge invariance (errors below 2e-15), and r_l^2 uniform on [0,1] with uniform phase (within sampling noise).
  This checks the algebra only. N1 to N4 are still targets, not results.
- 2026-12-23: section 4 (Proposition M) written. Work on N2 and N3 stopped, see the status note in section 3.
- 2026-12-24: engine agent finished; section 1 rewritten with its corrections. Referee for its Theorem A, Corollary A1,
  Lemma I1 and for my Proposition M started (work/ref1).
- 2026-12-24, interim results of the agents (not refereed, details in their files):
  * pins: G8 is NOT only argued on record; rows 1139 and 1140 prove and check it. Section 3, N1 above is out of date on this
    point. New work under way: cubes with pins on the boundary only, and models without pins with strengths in [0,b].
  * slab: with trivial walls the start bound kappa(R) <= beta FAILS in small transverse volume, also at order-one coupling
    (L = 1, R = 2: kappa/beta = 1.13 at beta = 6, simulation). In infinite volume the one-loop term has the good sign.
  * spacetime: a monotone space-time stiffness in 4D exists in the literature (Hartman, Mathys, Stergiou, arXiv:2611.23370:
    a scale-dependent a(mu) from null energy). It falls, and it may stop at a positive value.
  * lit (finished): see the correction in section 3. Threshold for order of the 3D O(4) model by the infrared bound: b > 1.011.
  * free: a sign-free form of SU(2) theory cannot exist if SU(2) confines (the second Griffiths inequality would give a perimeter
    law at large beta). The signs can be moved, not removed.
- 2026-12-24, 00:55: two referee reports in (work/ref1/report.md on the engine; a second one on free.md). Corrections made in section 1
  (semisimple, constants, credit), section 4 (scaling sentence false, two counterexamples, repaired statement) and section 5 (restrictions).
- 2026-12-24, 00:45: sections 5, 6 and 7 added from the agents' notes (free.md, spacetime.md). Referees for both are running. I read the
  parts of run 2456 that section 7 uses ((2400)-(2462)); my own check of section 7 goes to work/lead/.

---------------------------------------------------------------------------------------------------
## 1. The 2D engine, line by line (corrected version)

Checked against the primary source by a subagent (work/engine/engine.md: line by line in B, ledger of signs in C, dimension in
E, Wess-Zumino in F, second proof in G, corrections to my first version in J). Equation numbers: O(4) paper. I have read the
subagent's notes and the reading notes in the record, not the papers themselves. Not certified by the subagent: the error
bookkeeping of (3.10), (3.15), (3.24) and subsections 3.9-3.12.

1. CLASS. Pinned squares Q(S), O(4) spins, strengths |b_e| <= b with ANY signs, fixed right twists U_e, any pins. Signs stay
   free up to the decay of charged functions (3.62); 0 <= b_e <= b starts in 3.11, only for neutral observables.
2. OBJECT. H_Q(F,G) = S^-2 E sum_e w_e t_e F.G - Cov(X_Q(F), X_Q(G)) (3.4): contact term minus variance of the current.
3. START. Drop the variance, |t_e| <= 1: H_Q <= b (3.5). That the bound is the SAME number at every side S is a hypothesis of
   its own: it is where d = 2 enters first.
4. SYMMETRY AND COMMUTATOR. D_eta s_e = t_e (eta_y - eta_x) + (eta_y + eta_x) x s_e (3.7). The second term is the bracket.
5. CELL STEP. The stiffness of the large box is the average cell stiffness minus the variance of the conditional current (exact).
   Gaussian noise is added that fills the stiffness of every cell up to exactly v (3.17-3.19). So only upper bounds on the
   stiffness are ever needed, and the Hessian is known whatever the coupling is.
6. NOISE. For a pure-gauge field the FREE ENERGY does not change, so the variance of its current equals its contact term, which is
   v after filling, up to a bracket error P(B)/|k| (3.35). (My first version said that such a field costs nothing on every
   configuration. That is wrong: a single configuration does pay energy.)
7. SIGNAL. Rotating the constant current about a perpendicular axis gives twice the current of the profile: d_i J(F) = 2 J(u_i F')
   (3.28). A variable whose derivative correlates with the noise must itself have variance (Cauchy-Schwarz, (3.50)).
8. GAIN. About (1/pi) log L per step for large v, and c min(v,1), without a logarithm, for small v (3.51-3.54).
9. WHY NOTHING SMALL IS NEEDED. No coupling is small. A ratio of scales B^-J is small, and it beats moments that are polynomial in
   b; this costs length, not coupling. The sign of the effect is the sign of a variance.
10. WITHOUT THE BRACKET the same lines give "the stiffness never rises" for every group, O(2) included. The bracket gives strictness.
11. THE HIDDEN HYPOTHESIS: the weight is a POSITIVE MEASURE on a space on which the symmetry acts by maps of points. The
   Wess-Zumino model and free lattice fermions with SU(2) flavour have the symmetry, the bracket, the Ward identities, dimension
   two, locality and reflection positivity, and their stiffness is constant. The lines that break are (3.5) and (3.50).
12. THE SECOND PROOF (O(n) paper) needs no induction and no closure of the class. In words: stiffness <= K(b) x (classical size)^2 /
   (one-loop bubble), K(b) finite and not small. The bubble is a sum over test functions; the state is never expanded.
13. REACH. The engine controls charged observables only. In the class defined by bounds there are neutral first-order transitions
   (van Enter and Shlosman). In Yang-Mills theory every observable is colour neutral.

ABSTRACT FORM (Theorem A of engine.md; REFEREED, holds, work/ref1/report.md). Positive real weight, finite range, bounded local
response beta (any size), exact site symmetry under SU(2) (or any compact connected SEMISIMPLE group; for O(3) x O(2) it is false),
sites Z^2: turning everything inside radius N against everything outside 2N costs at most C(beta + beta^2)/log N, for all data outside
the annulus. Corollary A1: correlations charged under that group decay faster than any power, at every coupling.
Remarks of the referee: the constants are huge (at beta = 1 the bound says something only for N > e^138), so this is a statement about
N -> infinity. It is not new in substance: OpenAI's O(n) paper, Oshikawa (arXiv:2610.41256, RP^2 and RP^3, better rate), and in our own
record library/opus56-free-d.md (general compact spins, and exponential decay). New are only the general finite-range form and the
clean list of hypotheses.

IN FOUR DIMENSIONS (engine.md, I). Colour twists of links: no symmetry, and a constant twist costs a mass of order one per plaquette.
Colour twists of sites: exact, but the stiffness is identically zero. Centre twists: exact, no bracket, only an area bound.
Space-time: symmetry and bracket in the continuum, but the contact term is of size beta N^4 against a response of order one.
Lemma I1: the only constant link-wise symmetries of the plaquette trace are the centre and the global colour rotation.

---------------------------------------------------------------------------------------------------
## 2. First analysis of the 4D side (ARGUED throughout, not refereed)

2.1 The space-time stiffness cannot carry the engine.
 - It is additive under independent products, so a free photon factor adds a constant (Lemma PT on file). All of its
   structure (symmetry, commutators, Ward identities, reflection positivity) is present for photons and for the
   Banks-Zaks theories, where it does not fall to zero. An argument from that structure alone would therefore
   prove a false statement.
 - In 2D the space-time stiffness is Zamolodchikov's c. It does fall, but it does not fall to 0 for O(2) or WZW, and
   it is not what proves the O(4) gap. The object which proves the gap there is an INTERNAL stiffness.
 - In 4D the coefficient c (= t^8 S(t)) is not monotone in general; a is.
 - What makes t^8 S(t) fall in Yang-Mills is Theta ~ beta(g) F^2, that is, colour dynamics.
2.2 A stiffness that is selective and frame-free must be charged under something only SU(2) has. The candidate is
   't Hooft flux. n12=1 alone: F_tw ~ (3/2) log(1/g^2) at small L. n12=n34=1 (Q = 1/2): F_tw ~ 4 pi^2/g^2(L), with
   one-loop fall (11/3) log 2 = 2.54 per doubling; constant for U(1); stops at a positive value for Banks-Zaks.
2.3 Power counting for the fourth-order version of the engine: the same log appears formally (|T|^2 = V int w^2 k^4,
   Q = int w d^4k, w = k^-4), but link rotations have a covariant curl of size k^2 + c/beta, so the log is cut at
   ~ sqrt(beta) lattice units. One block gives a gain ~ log sqrt(beta); at order-one coupling it gives nothing.
2.4 Structural difference. In 2D every short-range model with a site-wise non-abelian symmetry is disordered, so an
   engine for a class defined by BOUNDS can exist. In 4D a local SU(2)-gauge-invariant reflection-positive theory
   with bounded couplings can have a Coulomb phase (adjoint Higgs). So no engine whose class is defined by bounds
   alone can exist. (To be made a theorem if possible.)
2.5 Frustration: with U = (a,b;-b*,a*), 1/2 tr(U1 U2 U3^+ U4^+) contains (a1 a2 - b1 b2*) etc. The relative signs
   cannot be gauged away, so there is no Ginibre inequality; antiscreening sits in these signs.
2.6 The missing step splits in two: (i) exclude an emergent photon; (ii) exclude a conformal branch. (i) might come
   from a frame cost at every scale (selective, false for U(1)); (ii) needs the sign of the beta function at order-one
   coupling.

---------------------------------------------------------------------------------------------------
## 3. Plan after the reading (2026-12-23, second pass)

What the record already has: AH = SU(2) with an adjoint Higgs field as a comparison model, but only at belief grade
(gap-means-max.md L51, L70, L112; gap-mech-direction-fable.md L156). Theorem TWIN (rows 1915/1917): a one-plaquette
weight with a first-order transition. G8 (gap-brainstorm2-max.md L263): equal rough faces may order a thin box like an
Ising model, ARGUED. Lemma EMB (row 1011): 2D O(4) sheets inside the pinned gauge class.

Targets of this session (nothing proved yet):
 N1 (pins).   Uniformity over pins fails in 4D: a pinned slab {0,1} x Z^3 with trivial faces is the 3D O(4) model, which
              has long-range order for large b (Froehlich-Simon-Spencer). Also: make G8 a theorem.
 N2 (actions). A massless twin: an SU(2) lattice gauge theory on Z^4 with LINKS ONLY, bounded smooth finite-range
              gauge-invariant reflection-positive action, whose flux stiffness F_tw(L) stays in [c1, c2] for all L and
              all large b. Idea: composite adjoint frame phi_x from small loops; a_l = z_x^+ U_l z_y is the U(1) part of a
              link; action b Re(a1 a2 a3* a4*). In the unitary gauge this is a U(1) gauge theory whose links have a
              random length r_l <= 1, r_l^2 uniform. Ginibre + Wells compare it with the fixed-length U(1) theory, which
              has a Coulomb phase (Guth; Froehlich-Spencer).
 N3 (signs).  Sign twin: with U = (a,b;-b*,a*), 1/2 tr U_p = Re[(a1 a2 - b1 b2*)(a4 a3 - b4 b3*)* + (a1 b2 + b1 a2*)(a4 b3 + b4 a3*)*].
              Replace the two minus signs by plus signs. Then every term is ferromagnetic, Ginibre applies, and the flux
              stiffness is bounded BELOW for all L at large b. So the fall in 4D sits in those signs, and an argument
              that does not see them (as the 2D engine does not: it allows |b_e| <= b with any signs) cannot work in 4D.
 N4 (space-time). Every inequality for t^8 S(t) that uses only the algebra of the generators, positivity, SU(2) gauge
              invariance, bounds on the action holds for the twin of N2 as well.
Then: look for a positive statement that sees the signs.

STATUS of N2 and N3 (2026-12-23): targets only, NOT proved and not worked out here. My write-up was cut off by a safety
classifier of the tool I run in, and I do not know which part of the text it reacted to. So I do not continue this line in
this session. Nothing below may use N2 or N3. References that a reader would need are collected in work/lit/lit.md.
CORRECTION (2026-12-24, from the literature agent, work/lit/lit.md): the sentence "Then every term is ferromagnetic, Ginibre
applies" in N3 is NOT supported as written. Ginibre's inequality is for abelian angles; here a and b are tied by
|a|^2 + |b|^2 = 1, and for spins of dimension 3 and more the doubled-variable inequality fails in general. N3 stays a guess.
For N2 one ingredient is missing in the literature: a lower bound, uniform in the box, on the flux free energy of 4D U(1). The
agent found no proof anywhere that SU(2) with an adjoint field at finite hopping has a massless phase.

---------------------------------------------------------------------------------------------------
## 4. Why the 2D mechanism has no internal copy in four dimensions (Proposition M; superseded, see the box)

REFEREE (work/ref1/report.md, section 4): the Proposition holds as a lemma about Lie algebras. The scaling sentence in *Setting* ("the
quadratic cost of h(x/l) then scales like l^(d-2k)") and the paragraph *Meaning* are FALSE as written. Two counterexamples:
 (a) on Z^4, spins in S^2 with energy kappa sum |(Delta s)_x|^2: only constants are symmetries, but the classical cost of a slow twist is
     dimensionless in d = 4, and there is a bracket (a tuned point; fluctuations create a two-derivative term that must be tuned away);
 (b) symmetries that live on 2D planes in 4D: marginal and with a bracket. This is exactly the exception of Theorem 5.3 below.
What is true, with proof (Proposition M' of the referee): if the CONTACT TERM of the twist is bounded on every configuration by a cost with
two derivatives (the analogue of the first line of the 2D engine that is marginal in d = 4), then the linear twists x_mu b are exact symmetries, and
if this holds for all b in a semisimple algebra the interaction does not see the twist at all. So a start bound that is marginal in d = 4 and
a bracket exclude each other. Tuned models, in which only an average is marginal, are not excluded.
The text below is kept as it was, for the record.

*Setting.* A model on R^d or on a lattice with a reference measure and an action S. Let g be the Lie algebra of a compact
group. For functions h from space to g let X_h be the infinitesimal transformation that acts at the point x with h(x). It is
internal and local: X_h is linear in h, preserves the reference measure, and [X_h, X_h'] = X_[h,h'] with the bracket taken
point by point. Put Inv = { h : X_h S = 0 }. Say that the twist COSTS k DERIVATIVES if every h in Inv is a polynomial of
degree at most k-1. The quadratic cost of h(x/l) then scales like l^(d-2k). It is marginal, that is of the same size on
every scale (this is what gives the sum of |k|^-2 in 2D its logarithm), exactly for d = 2k: k = 1 in 2D, k = 2 in 4D.

**Proposition M.** Let all constants c in g belong to Inv, and let the twist cost k derivatives, k finite. If x_mu b belongs to
Inv for some direction mu and some b in g, then b commutes with g. In particular, if g is semisimple (as su(2)), then b = 0.

*Proof.* If X_h S = 0 and X_h' S = 0, then X_[h,h'] S = X_h X_h' S - X_h' X_h S = 0. So Inv is closed under the pointwise
bracket. Take h = x_mu b and a constant c. Then ad(h)^n c = x_mu^n ad(b)^n c is in Inv for every n. All elements of Inv have
degree at most k-1, so ad(b)^k c = 0. For a compact group ad(b) is skew for an invariant scalar product, hence
diagonalisable over C, and ad(b)^k c = 0 implies ad(b) c = 0. This holds for all c in g. A semisimple g has centre 0. QED

*Meaning.* Take a colour direction b. If the linear fields x_mu b are not symmetries, the cost in the direction b has two
derivatives. Then in d = 4 the cost of h(x/l) grows like l^2, there is no logarithm, and the system can order. For twists in
the direction b to be marginal in d = 4, the fields x_mu b must cost nothing (the first field that costs something is then
quadratic, like x_mu x_nu b / l^2). By the proposition such a b commutes with everything: no bracket, no gain. The other
marginal case in d = 4 is a one-form twist (cost |dB|^2, marginal for d = 2(p+1), p = 1), and one-form symmetries are abelian
(Corollary CEN2 of row 1011, on record). So in 4D an exact internal twist is either marginal or has a bracket, never both.
In 2D (k = 1, only the constants are symmetries) it is both.

*Not covered:* symmetries that move points (space-time), approximate symmetries, non-compact groups (there ad(b) can be
nilpotent, for example rotations and translations together), non-invertible symmetries. The definition of "costs k
derivatives" is an assumption on Inv, not derived from the model.

*Space-time twists, for comparison (ARGUED).* A constant shear is marginal in every dimension, because the free energy of a
box depends on its shape through a number. The commutator exists too. But the noise is missing. In the 2D engine the
longitudinal current has variance equal to its contact term, and that contact term is the stiffness itself, so a stiff system
is noisy. For space-time the contact term of a local shift is the mean stress <T>, not the stiffness t^8 S(t), and in the
vacuum <T> = 0. So there is nothing for the commutator to feed on, in agreement with free photons.

---------------------------------------------------------------------------------------------------
## 5. No regularisation has the missing symmetry (PROVED in work/free/free.md, 3A; REFEREED: Theorems 1 to 3 hold, 4 after a repair)

Referee's restrictions: finite range, translation invariance, compact bosonic variables, exact current algebra. In 5.2 the constant c is
proved only as c > 0, possibly as small as exp(-O(beta)), and it bounds the bare variance <(X_A S)^2>, not the free-energy stiffness. So "no
logarithm" is a statement about the engine's denominators for generic couplings; tuned four-derivative models (section 4, box, (a)) are not
excluded. In 5.3 the state must be invariant under the sheet symmetry and "charged" must mean that the average over the group is zero.

This replaces Proposition M: "costs k derivatives" is no longer an assumption.

K compact connected with simple Lie algebra k, variables on the cells of Z^d, finite range, smooth interaction, invariant under
constant rotations. A twist A: Z^d -> k may act on sites, links or composite links. "Free" = it changes no energy.

Theorem 5.1. The free profiles f (a.f free for all a in k) are exactly the functions constant on the cosets of a subgroup H of Z^d.
 One-line reason: [a.f, b.g] = [a,b].(fg), so the free profiles form an algebra, and an algebra of functions with unit is the algebra
 of functions constant on the classes of a partition. For abelian k this fails, and the photon lives in this exception.
Theorem 5.2. Every other twist costs at least c |grad_H f|^2 per site in the thermal average, c > 0 at every beta, uniformly in the
 box, up to second differences of f. So nothing lies between "gauge symmetry" (H = 0) and "two derivatives along H".
Theorem 5.3. In d = 4 the cost is dimensionless only for rank H = 2, a stack of 2D sheets. What is charged under one sheet has no
 correlation with anything off that sheet, so it does not survive in a 4D continuum limit.
Consequence (ARGUED, within the restrictions above). The rotation that drives the 2D proof cannot be had in a generic 4D model by a
 choice of cutoff, auxiliary field, composite link or change of variables. For Yang-Mills theory the twist has to depend on the
 field, and then its brackets close only up to terms that must be estimated at every scale.

---------------------------------------------------------------------------------------------------
## 6. Space-time stiffness: what is false, and a twin (work/spacetime/spacetime.md; referee running)

C(t) = spin-two strength (t^5 times the zero-momentum two-point function of T_12), photon = 12, SU(2) gluons = 36.
Theorem 6.1 (PROVED). C(t) is not monotone in general, not even with a gap: for the free massive vector field
 13 + (5/2)z^2 - (41/3)z^4 <= C <= 13 + (5/2)z^2, z = mt. t^8 S(t) itself falls for free scalar, Dirac and vector fields, but
 it changes when T is changed by an improvement term, so it is not a property of the theory.
Theorem 6.2 (PROVED). No cheap local space-time twist: ||traceless strain||^2 = ||rotation||^2 + (1-1/d)||div||^2 for every compactly
 supported vector field. The commutator terms of a constant shear with ripples add up like the number of modes, without a logarithm. Weyl twists commute.
Theorem 6.3 (PROVED). Positivity of the spectral measure alone gives no monotone linear functional.
Theorem 6.4 (PROVED for free theories). Photon times massive scalars has a list of fifteen standard properties (axioms, null energy,
 a-theorem with its sum rule, monotone C, pressure, ...) and no gap. So no bound C(2t) <= Psi(C(t)) with Psi(y) <= 12 for some y > 12 follows from the list.
Twin (CITED perturbation theory: Poppitz-Unsal 0910.1245). SU(2) with ONE Weyl fermion of colour spin 2: asymptotically free, no
 flavour symmetry, exact centre symmetry, one stress tensor, Theta = (beta/2g)F^2, and a weakly coupled infrared fixed point
 (alpha* = pi/53). C goes from 51 to about 51.9 and stays. All identities are those of pure Yang-Mills theory; only numbers differ
 (b0 = 2/3 instead of 22/3, b1 = -424/3 instead of 136/3).
 So a proof must contain an ESTIMATE that fails when this one fermion is added. Structure alone cannot do it.

---------------------------------------------------------------------------------------------------
## 7. A weaker first half: the stiffness only has to MOVE (Corollary MOVE; conditional, referee running)

Conditional on statements of run 2456 (record/ym4d-method-transfer-astra63/transfer.md, eqs. (2402)-(2462), by hand and unreviewed).
There the null energy tau of the trace Theta has a finite budget: S_R = int W(|y|/R)|y|^2 dtau is nondecreasing in R and at most
A_UV = 31 dim G/(12960 pi^5), and the gap is equivalent to S_R reaching A_UV.
Corollary 7.1. For every reading C_k of the spin-two measure (for example C(t)), b > 1 and eps > 0 there is delta > 0, the same in
 all phases, such that either u_R is small (then there is a gap) or |C_k(bR) - C_k(R)| >= eps forces S_{2R} - S_R >= delta.
 So if C_k changes by eps, UP OR DOWN, at more than A_UV/delta dyadic scales, there is a gap.
In words. The stiffness need not fall. A phase without a gap is a phase in which the stiffness stands still at all but N(eps) scales.
Tests. Photon: never moves. Photon times massive fields, many quarks: finitely many moves, then a standstill. No conclusion there.
What is still missing: "no standstill" at the scales where the coupling is of order one. By section 6 this is not structural.
