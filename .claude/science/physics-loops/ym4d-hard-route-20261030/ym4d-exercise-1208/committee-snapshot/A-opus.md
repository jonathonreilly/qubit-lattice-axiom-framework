# Phase A answer: how I would attack the Yang-Mills existence and mass gap problem

Author: Claude (Opus 5.5), committee member A-opus. Written 2026-12-05.

Provenance. I wrote this without opening the team record (`~/ym4d-lead`
beyond the prompt, the charter and a file listing of the committee folder;
`~/Projects/Physics`; any `ym4d` folder). One disclosure: my session
auto-loads a one-line-per-item memory index for this project, so short
hooks about the team's process were in my context. I opened none of the
files behind them and did not use them as evidence. Everything below comes
from my own knowledge of the literature and my own reasoning. Where I checked a citation against a primary or official source
during writing, I say so in Section 9. Everything else is recalled, and I mark
the claims I hold with less confidence.

Status: complete (Sections 1-9).

## 1. Summary

**True shape.** The problem is one renormalization-group trajectory. It
leaves the Gaussian fixed point along the asymptotically free direction and
must end at the massive strong-coupling fixed point. Existence is control
of the trajectory near its UV end, uniformly in the cutoff. The gap is the
statement that it reaches the IR end. Operationally, Clay for SU(2) is two
theorems plus standard packaging: Theorem U (a Balaban-type RG with
observables, down to a fixed physical scale) and Theorem X (exponential
clustering, at the asymptotic-scaling rate, for every action Theorem U can
output). The team target should add the short-distance clause of the Clay
text (agreement with asymptotic freedom), or a trivial theory can satisfy
it, and should use a mechanism that does not need the centre, because the
full problem includes G2, F4 and E8.

**Essential difficulty.** The window between rigorous weak coupling and
rigorous strong coupling. It has two layers. Layer W: a long stretch of
physically weak coupling (hundreds to thousands of RG doublings in 4D) where
rigorous large-field bookkeeping fails. Layer X: the crossover near g ~ 1,
where nothing is small. The crux cannot be routed around: the continuum gap
needs the exact asymptotic-scaling exponent, and compactness is excluded by
the Clay text itself.

**Routes.** Main route: the lattice RG, crux first. Layer X is attacked in
3D SU(2), where the window is a few doublings, with a finite-size
clustering criterion for reflection-positive gauge theories plus rigorous
(certificate-checked) bootstrap bounds. Layer W is attacked in a
hierarchical 4D model and with gradient-flow, chessboard or multiscale
convexity tools for large fields. Theorem U and packaging come after the
interface is fixed. Secondary route: a rigorous semiclassical gap for
centre-stabilized SU(2) on R^3 x S^1 at small radius. It is a real theorem
but not a solution, because continuity in the radius is the crux again.

**First steps.** A one-page target contract; a falsifier sheet; a window
audit giving today's proven endpoints; extraction of Balaban's output
format. Then three time-boxed pilots with one go/no-go each: the 3D crux
pilot, the hierarchical 4D pilot, the flow large-field pilot.

**Knowing early.** A falsifier table: 4D U(1) is massless, high
temperature deconfines, the mixed-action critical endpoint exists, theories
with many light fermions can be conformal, theta = pi has no unique gapped
vacuum, G2 has no centre, finite groups have weak-coupling gaps but no
asymptotically free continuum limit.
Plus the exact-exponent test and one progress metric: the proven window
width in RG doublings.

**Not worth effort.** Packaging before the crux, a full Balaban rebuild,
equivalent reformulations, confinement as a goal, heuristic frameworks,
Monte Carlo as proof, large N or supersymmetry, catalogues of open items,
compactness constructions.

## 2. The true shape of the problem

### 2.1 What the problem actually demands

I read the official Jaffe-Witten text for this answer (Section 9). In short:

- For every compact simple G, a non-trivial quantum Yang-Mills theory exists
  on R^4 and has a mass gap. "Mass gap" means: the Hamiltonian has no
  spectrum in (0, Delta) for some Delta > 0. The supremum of such Delta, the
  mass m, must be finite, so a theory with only the vacuum does not count.
- Existence includes axioms at least as strong as Wightman (Streater-Wightman)
  or Osterwalder-Schrader. Building the quantum Hilbert space is part of the
  solution.
- The theory must have local operators that correspond to gauge-invariant
  local polynomials in F and its covariant derivatives (for example
  Tr F_ij F_kl(x)).
- Correlations of these operators must agree at short distances with
  asymptotic freedom and perturbative renormalization. The text names a
  stress tensor and an operator product expansion as part of this.
- A footnote excludes "weak existence (compactness)" as a solution of the
  existence part, unless other methods establish the gap and the axioms
  for the limit.
- The authors' own assessment: Balaban's lattice renormalization-group work
  (3D, then 4D) is the main step toward a construction on a compact
  space-time, it must be extended to expectations of gauge-invariant
  observables, and "new ideas are needed" for a gap uniform in the volume.

### 2.2 The target

Keep SU(2). It is the simplest compact simple group, and the lattice
methods do not depend on it. But I would change three things in how the
target is written.

1. **Add the short-distance clause.** OS axioms + O(4) + growth + clustering
   + gap can be satisfied by a generalized free field with a gap, or by a
   limit taken along the wrong path. The Clay text defines "non-trivial" through agreement with
   asymptotic freedom at short distances. The minimal working form: the
   renormalized Tr F^2 two-point function, and one nonperturbative running
   coupling (for example the gradient-flow coupling t^2 <E(t)>), match
   two-loop asymptotic freedom at short distances. The full form (stress
   tensor, OPE) can come later. It needs real further work even after a
   strong ultraviolet construction, and I see no way to get it from any
   other kind of construction.
2. **Design for all G from the start.** The full problem includes G2, F4 and
   E8, whose centres are trivial. A gap mechanism that needs the Z2 centre of
   SU(2) (centre vortices, 't Hooft flux) cannot be the whole story. It can
   prove confinement for SU(N), which is a different property. Chatterjee
   (CMP 2021) shows that a strong form of exponential decay (decay under
   arbitrary boundary conditions) plus a nontrivial centre implies
   confinement. So for SU(2) the gap, in that strong form, is the stronger
   target, not the weaker.
3. **Write the target as two theorems plus packaging.** This makes the crux
   visible and keeps packaging work from looking like progress.

   - **Theorem U (ultraviolet interface).** A Balaban-type block-spin
     renormalization group for 4D SU(2) lattice gauge theory, with
     observables, in infinite volume, uniform in the lattice spacing a. It
     runs from spacing a to a fixed physical scale where the running
     coupling reaches a set value g_*. It delivers: the effective action at
     that scale in a stated class with stated bounds; the images of local
     gauge-invariant observables; O(4) restoration (lattice O(4)-breaking
     operators are irrelevant); and the short-distance (asymptotic
     freedom) behaviour.
   - **Theorem X (lattice crux).** Every lattice gauge theory whose action
     lies in the class that Theorem U outputs has exponential clustering at
     a rate of order one in units of the output scale. For the Wilson
     action this says, in lattice units, m(beta) >= c * a*Lambda_L(beta)
     for all beta >= beta_0, where for SU(2) the two-loop form is
     a*Lambda_L(beta) = (6 pi^2 beta / 11)^(51/121) * exp(-3 pi^2 beta / 11).
     Here beta = 4/g_0^2 and b_0 = 11N/(48 pi^2).
   - **Packaging.** OS reconstruction, the gap from uniform clustering, growth
     bounds from uniform local bounds, uniqueness of the vacuum and the
     infinite-volume limit from clustering, O(4) from Theorem U. These
     steps are long but standard once U and X hold with matching
     interfaces.

   The interface between U and X is the main design decision. Theorem X
   must accept exactly the actions and observables that Theorem U
   produces. Clustering for bare unit-size lattice observables is not
   enough. The renormalization factors of local fields grow as a -> 0, so
   the gap must be proved for observables at the output scale, with
   prefactors that stay bounded.

### 2.3 One trajectory, three regimes

The whole problem is about one curve in the space of lattice actions: the
renormalized trajectory. It leaves the Gaussian fixed point (g = 0) along
the one marginally relevant direction, and it must end at the
strong-coupling fixed point (the disordered, massive one). Block-spin
steps move along it. In 4D the coupling runs logarithmically:
1/g_k^2 ~ 1/g_0^2 - 2 b_0 k ln L per step of size L.

- **UV regime (g_k <= g_U).** Small coupling. Balaban controls this
  (finite volume, partition function) for g_U "sufficiently small".
- **Window (g_U < g_k < g_X).** The coupling grows from where rigorous
  weak-coupling control stops to where a rigorous strong-coupling
  argument starts.
- **IR regime (g_k >= g_X).** Cluster expansions or convexity give
  exponential decay. This part is routine (Osterwalder-Seiler 1978 for
  small beta).

The gap is the inverse of the physical length at which the trajectory
crosses g_X. This is why the gap scales like Lambda and why its exponent
is exact.

The closest rigorous object I know is Abdesselam's complete RG trajectory
between two fixed points (CMP 2007): a 3D scalar model with a modified
propagator, from the Gaussian fixed point to a Wilson-Fisher-type one. It
has a small parameter along the whole trajectory. Yang-Mills has none in
the IR half. That difference is the problem.

The window is a fixed physical range of scales. It does not depend on a.
So in one sense it is a finite problem: a statement about one family of
effective lattice theories at bounded coupling. But its length in RG steps
is the decisive number. Orientation figures (two-loop running, not
rigorous; SU(2), Wilson normalization beta = 4/g^2):

- One doubling of the length scale lowers beta_eff by 8 b_0 ln 2 ~ 0.26.
- Monte Carlo places the crossover to strong-coupling behaviour near
  beta ~ 2.2-2.5, where the gap correlation length is a few lattice
  spacings.
- If rigorous weak-coupling control stops at beta ~ 40 (g^2 = 0.1), the
  window is about 145 doublings. If it stops at beta ~ 400 (g^2 = 0.01),
  which is closer to what polymer-expansion bookkeeping allows, the window
  is about 1500 doublings.
- In 3D the dimensionless coupling at scale l is g^2 l. It doubles with
  each doubling of l. A factor of 100 in coupling is about 7 doublings.
- The 2D O(N) sigma model (N >= 3) runs logarithmically, like 4D.

So in 4D the window is long, and most of it lies at couplings that are
physically weak. With g^2 <= 1.6 the perturbative loop factor
g^2 N/(16 pi^2) is at most about 0.02. The long window is not a physics
problem. It is a problem of rigorous constants.

## 3. Where the essential difficulty lies

### 3.1 The crux has two layers

The UV regime and the IR regime are hard but known in kind. The essential
difficulty is the window. It has two layers, and they need different
tools.

**Layer W (the long window; quantitative).** Rigorous multiscale control
must continue from g_U, where present methods stop, to couplings of order
one. In 4D this is hundreds to thousands of doublings. Physically nothing
dramatic happens there: perturbation theory is accurate. The obstruction is
bookkeeping. In Balaban-type analysis the large-field regions are
suppressed by single-plaquette Gaussian tails, roughly exp(-p^2/(c g^2))
with a small-field threshold p < 1. The polymer expansion needs this
suppression to beat the entropy of connected sets, a factor of order
exp(5) to exp(10) per site. So g must be tiny. Nobody has made this
bookkeeping work at moderate coupling for any 4D asymptotically free model,
or for the 2D O(N) sigma model. It is a constants problem, but not a small
one. I expect it to need a new idea of its own (Section 4.1, W1-W3).

**Layer X (the crossover; qualitative).** Near g ~ 1 nothing is small. A
few doublings carry the theory from "perturbative" to "cluster expansion".
As far as I know, no method crosses this region at fixed N in any
asymptotically free model with a continuous symmetry group. The rigorous gap theorems that exist at weak coupling all
use an extra small parameter: large N for the massless Gross-Neveu model
(Kopper-Magnen-Rivasseau 1995), a dilute monopole gas for 3D U(1)
(Goepfert-Mack 1982), the Higgs mechanism (Balaban-Brydges-Imbrie-Jaffe
1984), or a finite gauge group (Adhikari-Cao, Ann. Probab. 2025). None of
these exists for pure SU(2) in 4D.

### 3.2 Why the crux cannot be routed around

- **The exponent must be exact.** The continuum gap needs
  m(beta) >= c * a*Lambda_L(beta). A lattice bound m(beta) >= exp(-C beta)
  with C > 3 pi^2/11 gives zero gap in the continuum. Only an argument that
  integrates the flow through both layers produces the exact exponent and
  the power prefactor.
- **Setting the scale by the gap does not help.** One can define the
  lattice spacing by a(beta) := m(beta), so the physical gap is 1 by fiat.
  But then the short-distance clause forces m ~ Lambda. If m/Lambda -> 0
  along the sequence, the asymptotically free regime shrinks to zero
  distance in gap units and the short-distance clause fails. If
  m/Lambda -> infinity, the coupling vanishes at every finite distance, the
  limit is free, and free gluons have no gap. So the same two-sided
  estimate returns.
- **Compactness does not help.** It gives subsequential limits, but not
  uniqueness, clustering, the gap, or the short-distance clause. The Clay
  footnote excludes it for this reason.
- **Perturbation theory cannot see the gap.** The gap is of order
  exp(-1/(2 b_0 g^2)) and perturbative gluons are massless at every order.
- **Finite volume does not help by itself.** On a torus every finite-volume
  theory has a gap (Luescher's small-volume analysis gives its size when
  the box is small). The problem is the uniformity as the box grows. That
  is the window again, now in the box size.

### 3.3 Constraints any correct proof must respect

These come from models whose behaviour is known. Section 6 turns them into
tests.

1. It must use non-abelian structure in an identifiable step. 4D U(1)
   lattice gauge theory has a massless (Coulomb) phase at weak coupling
   (Guth 1980; Froehlich-Spencer 1982).
2. It must use the large size of all four directions. With one short
   (thermal) direction, SU(2) deconfines and Polyakov loops order
   (Borgs-Seiler 1983 for the lattice at high temperature).
3. It must use pure-glue dynamics, not only "asymptotic freedom + reflection
   positivity + gauge invariance". Asymptotically free gauge theories with
   enough massless fermions are expected to flow to an IR fixed point with
   no gap (Banks-Zaks). This is physics, not a theorem, but it is
   perturbatively controlled near the edge of asymptotic freedom.
4. It must use theta = 0, or positivity, somewhere. At theta = pi an
   anomaly forbids a unique gapped vacuum (Gaiotto-Kapustin-Komargodski-
   Seiberg 2017). Physics, not a theorem.
5. It must not claim a gap uniformly over a broad class of lattice actions.
   For SU(2) with a fundamental plus adjoint action, a first-order line ends
   in a critical point near the Wilson axis (Bhanot-Creutz 1981;
   numerical). The renormalized trajectory passes near it. For SU(3) the
   analogous endpoint is the usual explanation of the dip in the scalar
   glueball mass at intermediate beta; I expect the same for SU(2) but have
   not checked it.
6. If it is meant for all G, it must not need the centre (G2 has trivial
   centre and is expected to have a gap).
7. Its gap bound must vanish in lattice units at exactly the
   asymptotic-scaling rate. A bound uniform in beta proves something false.

### 3.4 Proving grounds that isolate the layers

The two layers can be separated by choosing the model.

- **3D SU(2) lattice gauge theory isolates layer X.** The UV is
  superrenormalizable (Balaban's 3D UV stability, CMP 1985), and the window
  is a handful of doublings because the coupling runs linearly. Its gap is
  also an open problem. If a crossover argument cannot be made to work in
  3D, I would not expect it to work in 4D.
- **Hierarchical (Migdal-Kadanoff-type) 4D gauge models isolate layer W.**
  On hierarchical lattices the bond-moving recursion is exact. The RG
  becomes a map on class functions on the group, and the whole trajectory
  from weak to strong coupling can be followed. This is a testbed for
  long-window tools. It is valid only if it passes the U(1) test first
  (U(1) must not flow to strong coupling in 4D). I have not checked
  whether it does.
- **The 2D O(3) sigma model contains both layers without gauge structure.**
  Its gap at weak coupling (the Polyakov conjecture) is open after more
  than forty years. It is a cheap screen for general methods. A method that
  is not gauge-specific and cannot do 2D O(3) is unlikely to do 4D SU(2).

## 4. Routes

### 4.1 Main route: lattice renormalization group, crux first

**Why the lattice.** The Wilson lattice theory is reflection positive
(Osterwalder-Seiler 1978). It is gauge invariant without gauge fixing. Its
integrals are over a compact space. Balaban's analysis exists for it. OS
reconstruction applies directly. The Clay text notes that few methods
recover reflection positivity once a regularization loses it. Continuum
regularizations keep O(4) but lose positivity or gauge invariance. O(4) is
cheaper to recover (irrelevant operators) than positivity.

**Order of work.** Layers X and W first, in the proving grounds. Theorem U
(the Balaban extension) and the packaging come after the X and W
candidates have fixed the interface. Doing U first risks years of work on an
interface that the crux argument then cannot use.

**Layer X: candidate tools.**

- **X1. A finite-size criterion for exponential clustering in
  reflection-positive lattice gauge theories.** Target form: there is an
  explicit threshold q*(L) such that if a stated finite-box quantity Q_L is
  below it, then the infinite-volume state is unique and clusters at rate at
  least c/L. Spin systems have results of this type (Dobrushin-Shlosman
  complete analyticity, Martinelli-Olivieri finite-size conditions,
  Simon-Lieb-type inequalities). The gauge version must measure the
  influence of boundary data gauge-invariantly, because there is no local
  order parameter. This is new mathematics of a known kind. It is also a
  stand-alone result. Its value: it turns the crossover from an
  infinite-volume statement into a one-box statement.
- **X2. A way to certify Q_L at moderate coupling.** Direct rigorous
  integration over a 4D box with SU(2) links is out of reach at moderate
  coupling: the dimension is too high. The candidate I would test first is
  the positivity bootstrap: loop (Schwinger-Dyson) equations plus
  positivity, solved as a semidefinite program with exact dual
  certificates. Exact rational certificates can be checked in Lean. As
  reported, Kazakov-Zheng (PRD 2023) obtained rigorous two-sided bounds on
  the plaquette in 2D-4D at large N. A follow-up for SU(2) (JHEP 2025,
  arXiv:2404.16925) uses the fact that the SU(2) lattice loop equations are
  linear and closed on single-trace loops, reaches loop length 24, and
  reports free-energy bounds within 0.1% of Monte Carlo at the relevant
  couplings in 3D and 4D. The open question is whether bootstrap bounds can
  control what a finite-size criterion needs: influences or connected
  correlations across a box of size L, tightly. Bootstrap bounds usually
  weaken with distance. That is the go/no-go test (step 5 in Section 5).
- **X3. Monotonicity plus sharpness.** For models with an FKG-type
  structure, the decision-tree (OSSS) method of Duminil-Copin, Raoufi and
  Tassion (Annals 2019) gives exponential decay throughout the region where
  correlations vanish. No such monotone structure is known for SU(2). A
  search for one (in random-surface representations of Wilson loops, or in
  the centre and coset variables) is cheap to screen numerically on small
  lattices. Low prior, high payoff.

**Layer W: candidate tools.**

- **W1. A gauge-covariant RG built on the Yang-Mills gradient flow.** Facts
  that make this attractive: the Wilson action decreases along the flow, so
  a large flowed field forces a large bare action, with no gauge fixing; the
  time-t flow map is a diffeomorphism of the configuration space (Luescher
  used this to build trivializing maps, CMP 2010); flowed observables need
  no renormalization beyond the coupling, to all orders (Luescher-Weisz
  2011). Perturbatively, the flowed field strength at radius sqrt(8t)
  fluctuates much less than a single plaquette: t^2 <E(t)> is
  3(N^2-1) g^2/(128 pi^2) at leading order. So a large-field threshold on
  flowed fields gives a tail exponent much larger than the single-plaquette
  one, by a factor I estimate at 10 or more (to be measured in step 7).
  That factor is what layer W needs. Open problems: a localized form of the
  action monotonicity (the flow is not strictly local), and a
  conditional-integration structure (the flow changes variables but does
  not coarse-grain; block averages of flowed fields would).
- **W2. Reflection-positivity (chessboard) bounds for large fields.** They
  bound the probability of a pattern of large-field events by a product of
  single-event factors, with no polymer entropy. They hold for the bare
  measure. Open problem: use them at every scale, either through
  positivity-preserving block maps or by evaluating multiscale events with
  the bare measure.
- **W3. Multiscale convexity.** The Polchinski-flow form of the Bakry-Emery
  criterion has given log-Sobolev inequalities and decay for scalar models
  (Bauerschmidt-Bodineau and coauthors). For lattice Yang-Mills,
  Shen-Zhu-Zhu (CMP 2023) prove a mass gap by Bakry-Emery for SU(N) when
  |beta| < 1/(16(d-1)) in their normalization, using the curvature of the
  group. That is a strong-coupling result. At weak coupling, in the
  small-field region, the action is close to quadratic and the group
  curvature controls the gauge directions. The open problem is to join a
  convex small-field analysis to large-field control (W1 or W2).
- **W4. Computer-assisted RG steps with rigorous truncation.** Interval
  arithmetic or Lean-checked bounds, in the style used for hierarchical
  models. Useful only after W1-W3 make the remainders small. First target:
  the hierarchical 4D model (step 6).

**The progress metric.** One number: the width, in RG doublings, between the
proven endpoints. g_U is the strongest coupling up to which layer-W control
is proven (starting from g = 0). g_X is the weakest coupling from which the
crossover and cluster argument is proven. Both must hold for the same class
of actions. Today, as far as I know, g_X corresponds to beta of order
10^-2 to 10^-1 (cluster expansions; Shen-Zhu-Zhu), and g_U is "sufficiently
small" with no explicit value. In 4D the gap between them is astronomically
many doublings. Progress means a proven endpoint moved. Reformulations do
not move an endpoint.

**Theorem U work (later).** Correlations of local gauge-invariant
observables (composite operator renormalization); infinite volume up to the
output scale (the UV steps are local, so this is natural); O(4)
restoration; the short-distance clause; the interface to X. Primary
sources: Balaban's CMP series 1984-1989 (propagators, averaging, gauge
fixing, effective actions in the small-field approximation, cluster
expansions, large-field renormalization I-II); Dimock's expository series
"The renormalization group according to Balaban" (scalar phi^4_3; recalled,
not re-checked); Magnen-Rivasseau-Seneor (CMP 1993) for the continuum
gauge-fixed alternative in finite volume.

**IR and packaging.** Cluster expansion for effective actions in the
strong-coupling class (Osterwalder-Seiler 1978 and successors). Then OS
reconstruction, the gap from uniform clustering, growth, uniqueness, O(4).
Standard, long, and last.

### 4.2 Secondary route: a regime with a small parameter, then continuity

- **S1. Centre-stabilized SU(2) Yang-Mills on R^3 x S^1_L.** With a
  double-trace deformation that keeps centre symmetry at small L
  (Uensal-Yaffe 2008), the theory abelianizes below the scale 1/L.
  Monopole-instantons then give the dual photon a mass by Polyakov's
  mechanism, with a gap of order exp(-c/g^2(L))/L. A rigorous version would
  join Theorem U (run down to scale L) to a Goepfert-Mack-type analysis of
  a dilute monopole gas (Debye screening via the sine-Gordon representation,
  Brydges-Federbush 1980). Every step has a small parameter. The result
  would be the first rigorous mass gap for a 4D non-abelian asymptotically
  free gauge theory, in a deformed theory on a small circle. The Clay text
  itself suggests that the gap may need a "duality transformation" of this
  Debye-screening kind; S1 is where that works with control.
  It does not solve the problem. "Adiabatic continuity" in L is a
  conjecture, and proving it is the crux in another form. The deformation
  must also be removed. Value: a controlled non-abelian gap mechanism, and
  a full test of the UV machinery on a real target.
- **S2. Higgs-confinement complementarity.** With a fundamental Higgs field,
  the Higgs regime has a weak-coupling gap with a small parameter
  (Balaban-Brydges-Imbrie-Jaffe 1984), and it connects analytically to the
  confinement regime in part of the phase diagram (Osterwalder-Seiler 1978;
  Fradkin-Shenker 1979). Removing the Higgs field is again the crux. Low
  value for Clay.

I would run S1 at second priority: after the main-line pilots report, or in
parallel only with spare capacity. It should have one precise theorem as
its target, not a programme.

### 4.3 Routes I would not take as main lines

- **Continuum gauge-fixed constructions.** Magnen-Rivasseau-Seneor (CMP
  1993) built SU(2) Schwinger functions in 4D with a fixed infrared cutoff,
  no ultraviolet cutoff, a regularized axial gauge and the trivial
  topological sector, and showed the Slavnov identities hold
  non-perturbatively. This is strong UV work. It leaves the IR untouched.
  Global gauge fixing has a topological obstruction (Gribov; Singer 1978),
  and positivity is not manifest.
- **Stochastic quantization in 4D.** 4D is the critical dimension for these
  SPDEs. Present gauge-covariant results are in 2D and 3D
  (Chandra-Chevyrev-Hairer-Shen). A 4D construction would still leave layer
  X.
- **Large N.** There is no solvable master field in 4D. The Clay text notes
  there is as yet no effective approach to pure glue this way.
- **Functional methods** (Dyson-Schwinger truncations, functional RG,
  Gribov-Zwanziger, Kugo-Ojima). Useful intuition. They rest on truncations
  or assumptions and do not produce proofs.
- **Extending strong-coupling series, or Monte Carlo as evidence.** Neither
  reaches the continuum or proves anything. Monte Carlo is for orientation
  and for killing candidate inequalities.
- **Tomboulis' Migdal-Kadanoff decimation argument** (arXiv:0707.2179).
  Ito and Seiler identified a missing link (arXiv:0711.4930, 0803.3019);
  Tomboulis replied (0712.2620). As far as I know the claim is not accepted
  as a proof. I have read only the abstracts for this answer. Re-entry
  needs a specific repair of the identified link, not a re-derivation.
- **Supersymmetry, Seiberg-Witten, holography.** These are theories with
  matter, or conjectural dualities. They are not pure Yang-Mills.

## 5. First concrete steps

Steps 1-4 are cheap and can start at once. Steps 5-7 are the real bets.
Each bet has one go/no-go output and a time box. Theorem U is not started
beyond step 4 until a bet pays.

1. **Target contract (days).** One page: Theorems U and X, the interface
   between them, the short-distance clause, and the all-G constraint
   (Section 2.2). Check it against the Clay text.
2. **Falsifier sheet (days).** The table in Section 6. Each entry is checked
   against its primary source before anyone uses it to judge a route.
3. **Window audit (1-2 weeks).** (a) The weakest coupling at which a
   gap is proven today for 4D SU(2) and 3D SU(2): extract explicit
   constants from the cluster expansions and from Shen-Zhu-Zhu, and improve
   them where it is cheap (Kotecky-Preiss with SU(2) character
   coefficients). (b) What Balaban's method needs of g, made explicit at
   least to order of magnitude, from the conditions in the papers. (c) The
   window width in doublings, with two-loop running and Monte Carlo scale
   setting for orientation. Output: the baseline endpoints and the metric.
4. **Interface extraction from Balaban (2-4 weeks of reading).** The exact
   form of the effective action after k steps: small-field part,
   large-field regions, norms, bounds, gauge choices. Every quoted
   statement carries a page and equation number. A second reader checks a
   sample against the papers.
5. **3D crux pilot (main bet; 4-8 weeks to go/no-go).**
   (a) State Theorem X3: for 3D SU(2) Wilson lattice gauge theory,
   m(beta) >= c/beta for all beta >= beta_0. (In 3D, a*g^2 = 4/beta, so
   this is a gap of order g^2 in physical units.)
   (b) Prove a finite-size criterion of type X1 for reflection-positive
   lattice gauge theories, first in 3D.
   (c) Bootstrap test: run SU(2) loop-equation semidefinite programs on
   the Mac mini, 3D first, with exact rational dual certificates. Check the
   certificates in exact arithmetic, then in Lean. Ask one question: can
   the bootstrap bound the inputs of the criterion, with margin, at a beta
   where the 3D window closes?
   Go: yes at some beta. No-go: the bounds loosen with L faster than the
   criterion tolerates. On no-go, move effort to X3 and to S1.
6. **Hierarchical 4D pilot (layer-W testbed; 2-4 weeks).** Implement the
   hierarchical (bond-moving) recursion for class functions on SU(2) and
   U(1), in character expansions. First check that U(1) does not flow to
   strong coupling in d = 4. If it does, the model is not faithful; stop.
   If it passes, attempt a computer-assisted proof (interval arithmetic,
   then Lean) that SU(2) flows from every weak coupling to strong coupling.
   That would be a rigorous dimensional-transmutation theorem in a gauge
   model. Record which structure made it work, and ask whether the real
   lattice has it.
7. **Flow large-field pilot (W1; 2-4 weeks).** (a) Prove or refute a
   localized action-monotonicity lemma for the lattice Wilson flow.
   (b) Monte Carlo, for orientation only: measure the tails of flowed
   block field strengths in 4D SU(2) for beta from about 2.5 to 10, on
   lattices the machines can hold, and compare the tail exponent with that
   of single plaquettes. Kill W1 if the flowed tails are not much thinner.
8. **Lean, only as the pilots need it.** Kotecky-Preiss criterion; SU(2)
   character and Bessel-function bounds; a checker for SDP certificates;
   interval-arithmetic lemmas. Do not formalize the renormalization group.
9. **Literature watch.** A weekly scan (math-ph, math.PR, hep-lat) for
   lattice Yang-Mills, constructive RG, bootstrap and SPDE results. Read the
   primary text before relying on any of it.

**Decision points.** After step 3: if the 3D window between proven
endpoints exceeds about ten doublings even with optimized constants, the
bootstrap must carry more of it; re-plan step 5. After step 5: on go, carry
the crossover tool to 4D and put the main effort on layer W; on no-go, run
the X3 search and make S1 the concrete theorem target. After steps 6-7:
choose the main layer-W tool (W1, W2 or W3).

**Use of the resources.**

- Models propose and attack. Use a model from one provider to propose and
  a model from another to attack with the falsifier sheet. But a second
  model is not an independent check. Independent means a different method:
  exact arithmetic, Lean, numerics, or a different derivation.
- Every load-bearing inequality produced by a model gets an exact or Lean
  check before anything is built on it. In long constructive arguments the
  errors hide in constants and in "for g small enough".
- One machine runs Monte Carlo and the SDPs; the other runs Lean builds.
- Lean checks certificates and finite lemmas. It is not the place to
  rebuild Balaban.

## 6. How we would know early that a route is wrong

### 6.1 Falsifier table

Before any work on a route, write its load-bearing lemma and run it past
this table. "Kills" rows: a route that would also prove the false statement
is wrong. "Must reproduce" rows: a route that claims generality must
recover the known result.

| Test model | Known behaviour | Status | The route fails if |
|---|---|---|---|
| 4D U(1) lattice gauge theory, weak coupling | massless photon (Coulomb phase) | theorem: Guth 1980; Froehlich-Spencer 1982 | its key estimate holds verbatim for U(1) (kills) |
| 4D SU(2), one short thermal direction | Polyakov loops ordered, centre symmetry broken | theorem on the lattice at high T: Borgs-Seiler 1983 | it does not use the size of all four directions (kills) |
| SU(2), fundamental + adjoint actions | first-order line ending in a critical point | numerical: Bhanot-Creutz 1981 | it proves a gap uniformly on a class containing the endpoint (kills) |
| AF gauge theory with many light fermions | IR fixed point, no gap (Banks-Zaks) | physics; perturbative near the AF edge | it uses only AF + positivity + gauge invariance (kills) |
| SU(2) at theta = pi | no unique gapped vacuum | physics: Gaiotto-Kapustin-Komargodski-Seiberg 2017 | it never uses theta = 0 or positivity (kills) |
| G2 Yang-Mills | gap with trivial centre | physics and lattice numerics | it needs the centre, if it claims all G (kills the generality) |
| Finite gauge groups, weak coupling | exponential decay, no AF continuum limit | theorem: Adhikari-Cao 2025 | it treats SU(2) like a finite group and ignores spin waves (kills) |
| Perturbation theory at any order | massless gluons | standard | its gap bound is uniform in beta, or its exponent is not 3 pi^2/11 (kills) |
| 3D U(1) lattice gauge theory | gap at all couplings | theorem: Goepfert-Mack 1982 | it claims generality and cannot recover this (must reproduce) |
| 4D SU(2) at strong coupling | gap and area law | theorem: Osterwalder-Seiler 1978 | it cannot recover this (must reproduce) |
| 2D O(2) versus 2D O(3) | O(2) massless at low T (Froehlich-Spencer 1981); O(3) gap conjectured | theorem / open | a non-gauge method does not separate N = 2 from N >= 3 (kills) |

### 6.2 Quantitative tests

- **Exponent test.** Write the route's gap bound as a function of beta. It
  must be c * a*Lambda_L(beta), with the exact exponent 3 pi^2/11 for SU(2).
- **Small-parameter ledger.** For each step, name the small parameter, or
  the inequality that replaces it. "For g small enough" in any step past the
  UV regime is a red flag.
- **Endpoint test.** At the end of its time box, did the route move a proven
  endpoint, g_U or g_X, for the same class of actions? If not, stop it.
- **Numerical kill test.** Before proving a claimed inequality, measure it by
  Monte Carlo on small lattices. If it fails with margin, drop it. Monte
  Carlo can kill; it cannot prove.
- **Dimension test.** The route must behave correctly in 3D (short window)
  and 4D (long window). A dimension-blind argument is suspect.

### 6.3 Process tests

- If the new lemma cannot be stated with all quantifiers on one page, it is
  not yet a route.
- Name the step that uses the non-abelian commutator. (This is the U(1) test
  in another form.)
- Search for prior attempts and their known failure points before deriving
  anything.
- Give every route a time box and a single go/no-go deliverable.

## 7. What a team like ours should not spend effort on

1. **Packaging before the crux.** OS axioms, O(4) restoration, growth
   bounds, Hilbert-space reconstruction, built as separate parts. Their
   form is dictated by the final construction. They are standard once
   Theorems U and X exist with matching interfaces.
2. **Rebuilding or formalizing all of Balaban before the crux has a
   mechanism.** Read it for the interface (step 4). A full rebuild is years
   of work, and its output format may not be what layer X needs.
3. **Reformulations that are equivalent to the original.** Gap,
   transfer-matrix bound, log-Sobolev constant, vortex free energy, flux
   free energies: each is a restatement until it comes with a proven
   inequality that moves an endpoint. Count only moved endpoints.
4. **Confinement as a goal.** Clay asks for the gap. For SU(2) a strong gap
   implies confinement (Chatterjee 2021), not the reverse, and G2 separates
   the two properties.
5. **General G before SU(2) works.** But keep the mechanism free of the
   centre (Section 6.1).
6. **Heuristic frameworks as proof routes.** Gribov-Zwanziger,
   Dyson-Schwinger, functional RG, Kugo-Ojima, abelian dominance,
   Hamiltonian variational methods, Karabali-Nair, Feynman's 2+1 argument.
   Use them for intuition only.
7. **Monte Carlo or series extrapolation in place of bounds.**
8. **Large N, supersymmetry, holography** as routes to pure 4D Yang-Mills.
9. **Catalogues of everything that is open.** Keep one crux statement, two
   layers, one metric.
10. **Re-running known failed proofs** without a repair of the identified
    failure point.
11. **Trusting a model-written proof of a load-bearing lemma** without a
    check by a different method.
12. **Weak-existence (compactness) constructions.** The Clay text excludes
    them unless the gap and axioms are also proved for the limit.
13. **Treating S1 as a solution.** It is a good theorem. It moves the crux
    to continuity in L; it does not remove it.

## 8. Uncertainties in this answer, and questions for Phase B

- The window numbers in Section 2.3 are orientation only (two-loop running,
  rough Monte Carlo scale setting). Step 3 replaces them with proven
  endpoints.
- Not checked: whether the hierarchical 4D U(1) model stays out of strong
  coupling; the SU(2) glueball-dip attribution; Balaban's actual constants;
  the details of Dimock's series; whether bootstrap bounds can control
  correlations across a box. I recalled the older citations (1978-1995)
  without re-reading them.
- My honest assessment: I do not know a mechanism that closes layer X, and
  I would not predict success on a schedule. The plan is built to find one,
  or to learn fast that a candidate fails. The realistic first major
  theorem on the crux path is the 3D gap (Theorem X3). The realistic first
  rigorous 4D non-abelian gap is S1. Neither is the Clay problem.
- Questions I would put to the record in Phase B: Does the team already
  have a falsifier sheet, and which rows? Does it state proven endpoints
  (g_U, g_X) with explicit values? Has it tried the bootstrap, flow-based
  large-field bounds, finite-size criteria, or 3D? Does it claim any
  result on layer X, and by what independent method was that checked?

## 9. Sources checked while writing

- **Jaffe-Witten, "Quantum Yang-Mills Theory"** (Clay official problem
  description). Fetched from claymath.org and text-extracted locally. I read
  the problem statement, the requirements on local operators and
  short-distance behaviour, the mass-gap definition, the footnote excluding
  weak existence, and the comments on Balaban, reflection positivity,
  duality and the 1/N expansion.
- **Shen, Zhu, Zhu, CMP 400 (2023), arXiv:2204.12737.** Region
  |beta| < 1/(16(d-1)) for SU(N); mass gap via Bakry-Emery. Checked
  against search-result summaries of the abstract and paper.
- **Ito-Seiler, arXiv:0711.4930 and 0803.3019; Tomboulis, arXiv:0707.2179
  and reply 0712.2620.** Abstract-level check only.
- **Kazakov-Zheng, PRD 107 (2023) L051501, arXiv:2203.11360; SU(2)
  follow-up, JHEP 03 (2025) 099, arXiv:2404.16925.** Abstract-level check.
- **Chatterjee, "A probabilistic mechanism for quark confinement," CMP
  (2021), arXiv:2006.16229.** Abstract-level check. The precise hypothesis
  (decay under arbitrary boundary conditions, nontrivial centre) should be
  read in the paper before use.
- **Adhikari-Cao, Ann. Probab. 53 (2025), arXiv:2202.10375.** Abstract-level.
- **Magnen-Rivasseau-Seneor, CMP 155 (1993) 325-383.** Abstract-level.
- **Abdesselam, CMP 276 (2007) 727-772** (a complete RG trajectory between
  two fixed points, with a small parameter). Abstract-level. Cited in
  Section 2.3 as the closest existing rigorous object to the shape of the
  problem.

All other citations are from memory.
