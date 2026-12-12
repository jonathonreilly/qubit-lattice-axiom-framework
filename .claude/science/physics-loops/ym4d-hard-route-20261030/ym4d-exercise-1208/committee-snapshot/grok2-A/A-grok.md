# How I would attack Yang–Mills existence and the mass gap

Written without the team record, from the Jaffe–Witten problem statement and the public literature. Public status is used only where a 2026 assessment changes what is worth redoing. I have not read the Lean code behind that assessment, and this plan does not depend on it being right.

## The attack in short

The final target stays the one Jaffe and Witten wrote down, for \(G = \mathrm{SU}(2)\) first, with every lemma written so that the group enters only as a compact simple Lie group. The immediate target should be narrower than the package “full Osterwalder–Schrader axioms, plus \(O(4)\), plus growth, plus clustering, plus a gap.”

The theorem that contains the difficulty is a gap for the Osterwalder–Seiler transfer matrix of Wilson lattice theory, uniform in the volume and in the lattice spacing along an asymptotically free tuning, with both a strictly positive lower bound and a finite upper bound in physical units. Reflection positivity, growth, gauge-invariant local fields, and the restoration of \(O(4)\) are either classical for the Wilson measure or corollaries of that estimate. They are part of the final statement. They are not separate research programs.

The route is a renormalization-group matching across the crossover, from the weak-coupling regime already studied by Balaban to the strong-coupling regime of Osterwalder–Seiler, with the error written as a recursion on the first page of the attempt rather than the two-hundredth. The method has to be debugged on a marginally asymptotically free theory whose mass gap is already a theorem (the two-dimensional Gross–Neveu model), not on a super-renormalizable one. Every lemma has to fail on four-dimensional compact \(U(1)\) at weak coupling, where a mass gap is false.

A duality that turned \(\mathrm{SU}(2)_4\) into a gas with a convex potential, in the sense of the Brydges–Federbush proof of Debye screening, would be a shorter proof. I would give that search a deadline and a small share of the team. I would not bet the attempt on it.

## 1. The shape of the problem

### What is being asked

Jaffe and Witten, section 4 of the Clay problem statement, ask for four things for every compact simple gauge group \(G\), on \(\mathbb{R}^4\):

1. A non-trivial quantum field theory whose axioms are at least as strong as Streater–Wightman or Osterwalder–Schrader.
2. Local operators corresponding to the gauge-invariant polynomials in the curvature \(F\) and its covariant derivatives, such as \(\operatorname{Tr} F_{ij} F_{kl}(x)\).
3. Short-distance agreement with asymptotic freedom and with perturbative renormalization, including a stress tensor and an operator product expansion with the predicted singularities.
4. A mass gap: the spectrum of the Hamiltonian lies in \(\{0\} \cup [\Delta, \infty)\) for some \(\Delta > 0\). They also require the gap to be finite, \(m < \infty\). An empty theory with no propagating degrees of freedom does not count.

Clustering is not an extra axiom. It is a consequence they record in section 5: for a local operator \(O\) with \(\langle \Omega, O \Omega \rangle = 0\) and for any \(C < \Delta\),

\[
|\langle \Omega, O(x) O(y) \Omega \rangle| \le \exp(-C |x-y|)
\]

at large separation. They also say that a gap uniform in the volume is the natural tool for passing from a finite torus to \(\mathbb{R}^4\).

Footnote 2 excludes a limit obtained by compactness alone, unless other techniques establish properties of the limit, the mass gap and the axioms among them.

Section 5 is explicit about what is not required: an isolated one-particle eigenvalue above the gap, confinement, chiral symmetry breaking, matter fields, and the extension from \(\mathbb{R}^4\) to a general 4-manifold. Those are named as further problems. A proof of the area law is a different theorem from the one that closes the prize statement. For pure gauge theory the two are expected to travel together, and a method that proves one may prove the other. The contract should still be the spectral gap.

### What the object actually is

Classically, pure Yang–Mills for a compact group is the probability weight \(\exp(-S)\) with

\[
S(A) = \frac{1}{4g^2} \int_{\mathbb{R}^4} \operatorname{Tr}\, F_{\mu\nu} F^{\mu\nu}\, dx, \qquad F = dA + A \wedge A.
\]

In four dimensions \(g\) is dimensionless. The classical theory is scale invariant, the Euler–Lagrange equation is nonlinear, and the gauge orbits are an infinite-dimensional symmetry. None of that is the obstruction. The quantum theory is a measure on gauge orbits, or equivalently a consistent family of expectations of gauge-invariant observables, and the axioms are a regularity demand on that family.

The lattice theory of Wilson is a well-defined probability measure for every finite volume, every spacing, and every coupling. Links take values in the compact group, the action is a sum over plaquettes of \(\beta\,(1 - \tfrac{1}{N}\operatorname{Re}\operatorname{Tr} U_p)\), and the a priori measure is a product of Haar measures. For \(\mathrm{SU}(N)\) one has \(\beta = 2N/g^2\), so large \(\beta\) is weak coupling. Osterwalder and Seiler proved that this measure is reflection positive. Compactness gives tightness of infinite-volume limit points at every fixed \(\beta\), for free. Growth bounds on Wilson loops are free in the same way: a Wilson loop is a character, hence bounded by 1.

So existence of *some* infinite-volume Euclidean theory at fixed positive spacing is not the problem. The problem is the joint limit in which the spacing goes to zero, the volume goes to infinity, the bare coupling is tuned with the spacing in the way asymptotic freedom dictates, the limit is a theory of local gauge-invariant fields with the right short-distance singularities, and the Hamiltonian of that theory has a gap that is positive and finite in physical units.

### Two theorems, only one of which is hard

Split the prize statement in two.

**Theorem A, ultraviolet and reconstruction.** Along an asymptotically free tuning \(\beta(a) \to \infty\) as \(a \to 0\), gauge-invariant Schwinger functions have convergent subsequences. Every such limit satisfies the Osterwalder–Schrader axioms, has the field content of Yang–Mills, and matches perturbation theory at short distances, including a non-trivial stress tensor.

**Theorem B, the gap.** In physical units the mass gap is bounded below by a positive constant and above by a finite constant, uniformly in the spacing and in the volume, along that same tuning.

Theorem A is what Jaffe and Witten, in 2000, described as an extension and simplification of Balaban’s renormalization group: ultraviolet stability, control of large fields, and asymptotic freedom, first on a compact space. Theorem B is the sentence in which they said new ideas were required: a mass gap uniform in the volume, strong enough to take the torus to \(\mathbb{R}^4\).

The split is visible in the order of limits.

- Continuum limit inside a torus of fixed physical size, then the physical volume to infinity. This is the natural order for an ultraviolet construction. A gap proved only after the infinite-volume limit at fixed spacing does not automatically transfer to this order.
- Infinite volume at fixed spacing, then the spacing to zero. This is the natural order for a lattice spectral theorem.

The statement that serves both orders is finite-volume and uniform: on tori of every physical side length \(L \ge L_0\), for every sufficiently small spacing, the transfer-matrix gap in physical units lies in \([\Delta_-, \Delta_+]\) with \(0 < \Delta_- \le \Delta_+ < \infty\). The infimum over the volume of a lower bound is an infinite-volume statement. The upper bound is an infinite-volume statement. Both are required, because Jaffe and Witten ask for \(0 < m < \infty\).

### What a public 2026 assessment changes, and what it does not

A status note dated 30 November 2026, summarizing an assessment by a working group chaired by David Gross, reports that a Lean proof has been checked for a subsequential construction of a four-dimensional Wightman theory from Wilson lattice gauge theory, for every compact simple group, with Yang–Mills field content, asymptotic freedom, and a non-free stress-trace two-point function. The same note says the mass gap is not claimed and that the construction gives no evidence for or against a gap; that uniqueness of the infinite-volume limit is not shown; that full term-by-term agreement with perturbation theory was still under review; and that the group did not claim to understand the proof completely. The group regards the properties that were checked as going beyond the compactness excluded by footnote 2.

I have not read that code. Until someone on this team can state its hypotheses and its conclusion as ordinary theorems, it is a public claim, not a lemma we cite.

It does not change the hard step. A subsequential ultraviolet limit with the right short-distance stress tensor is evidence that Theorem A is in reach by known methods, which was already Balaban’s indication. It supplies neither a lower bound nor an upper bound on the gap that is uniform in the volume. If the claim is right, re-proving the operator product expansion is the wrong use of the team. If the claim is wrong, Theorem B still implies the part of Theorem A that the prize requires, once tightness of a generating family of gauge-invariant correlators is in hand, and tightness is the easy half of a cluster bound. Either way the work is Theorem B.

One interaction is worth writing into the target. A gap bound that holds for every large torus along the tuning upgrades *every* subsequential continuum limit to a gapped theory, and exponential clustering kills the possibility that two different phases both survive. Uniqueness of the infinite-volume limit, which the 2026 assessment leaves open, is a corollary of the same estimate. It does not need its own plan.

### The immediate target

**Theorem T.** For \(G = \mathrm{SU}(2)\), with the Wilson action, there is an asymptotically free tuning \(\beta(a)\) and constants \(0 < \Delta_- \le \Delta_+ < \infty\) such that for all sufficiently small lattice spacings \(a\) and all tori of physical side \(L \ge L_0\), the Osterwalder–Seiler Hamiltonian on gauge-invariant states of one time slice has simple vacuum eigenvalue \(0\) and spectrum in \(\{0\} \cup [\Delta_-, \infty)\), and the infinite-volume clustering rate is at most \(\Delta_+\).

Every lemma should be written for a general compact simple group, with constants allowed to depend on the group through its dimension, its quadratic Casimir, and the structure constants. Specializing the arithmetic to \(\mathrm{SU}(2)\) is then a choice of numbers, and the quantifier “for every compact simple \(G\)” is not a second project.

\(O(4)\) symmetry of the limit is the statement that hypercubic artifacts are irrelevant. Under an renormalization-group bound there is one marginal coupling and it is the Yang–Mills coupling, which is \(O(4)\)-invariant. I would treat rotational invariance as a corollary to be checked at the end, not as a workstream.

Growth is the same kind of item. Compactness bounds the lattice observables. Moment bounds on continuum fields smeared at a physical scale follow from a polymer estimate or a chessboard estimate if either is strong enough to prove the gap. They should be harvested from the proof, not pursued beside it.

## 2. Where the difficulty lies

Three structural facts fix it.

**The coupling is marginally asymptotically free.** The one-loop beta function of a compact simple group has the sign Gross and Wilczek, and Politzer, computed: the coupling grows toward long distances. In Wilson normalization, \(\beta\) decreases by an amount of order one per \(e\)-folding of the scale, with the constant fixed by the first coefficient

\[
\mu \frac{dg}{d\mu} = -\frac{11 N}{48\pi^2} g^3 + O(g^5).
\]

The number of block steps of fixed scale factor needed to run from a very weak bare coupling down to a coupling of order one is proportional to \(\beta\), hence only logarithmic in the ratio of scales. The ratio of scales itself is exponential: the correlation length in lattice units has the form

\[
\frac{\xi}{a} \sim C\, \beta^{p} \exp(c\,\beta),
\]

up to the usual two-loop powers. Any estimate whose error multiplies by \(1+\delta\) at each step produces an accumulated factor \(\exp(c' \beta)\) and is useless, even though the number of steps is only linear in \(\beta\). The per-step error has to be summable against an \(O(1)\) movement of \(\beta\) per \(e\)-folding.

**There is no gauge-invariant local mass parameter.** A Proca term \(A_\mu A^\mu\) is not gauge invariant. The gap is not a number one can turn up. It is a spectral property generated at the scale where the running coupling becomes of order one, and it is invisible to every finite order of perturbation theory. This is dimensional transmutation. It is why a small-coupling expansion, however accurate, cannot be the whole proof: on every scale much shorter than \(\xi\) the theory looks massless, and \(\xi\) is exponentially far from the cutoff.

**Nonabelian compactness is used in the infrared, or the statement is false.** Four-dimensional compact \(U(1)\) has a Coulomb phase at weak coupling. Guth proved a perimeter-law lower bound on Wilson loops for the Villain action at small \(g^2\), and with the Osterwalder–Seiler strong-coupling theorem this yields a phase transition. Fröhlich and Spencer proved massless phases for four-dimensional abelian lattice theories by the same circle of ideas. A proposed proof of Theorem T that applies verbatim to Villain \(U(1)_4\) at small coupling is a disproof of the proposal. The nonabelian commutator, or the compactness of a nonabelian group in the infrared, has to enter the estimate in a place where the abelian argument genuinely fails.

The essential difficulty is the crossover, stated as a matching problem. At small \(\beta\) a convergent cluster expansion gives a gap of order one in lattice units (Osterwalder–Seiler). At large \(\beta\), on scales up to a sub-exponential function of \(\beta\), the effective action stays close to Yang–Mills with a running coupling (the content of asymptotic freedom, in the form Balaban developed). Between those two regimes the coupling is neither small enough for perturbation theory nor inside the disk of the strong-coupling expansion, the volume one must control is at least as large as the correlation length, and there is no extra parameter. A proof is a quantitative implication

> asymptotic freedom, plus nonabelian compactness, plus reflection positivity, imply that the running coupling reaches the strong-coupling disk in finitely many steps, with a remainder the cluster expansion can absorb, uniformly in the volume.

Everything else in the prize statement is the bookkeeping required to turn that implication into Osterwalder–Schrader language. The bookkeeping is real, and it has to be done cleanly. It is not where a correct approach dies.

### How this differs from problems that have been solved

\(\varphi^4_4\) is the opposite ultraviolet problem. The coupling is marginally irrelevant in the wrong direction for an interacting continuum limit, and the continuum limit is Gaussian. Methods built to prove triviality use correlation inequalities Yang–Mills does not have, and they do not suggest a construction here.

Three-dimensional Yang–Mills is super-renormalizable. Balaban proved ultraviolet stability for it. The dynamical scale is a power of the bare coupling rather than an exponential, because \(g^2\) already has the dimension of mass. A proof that spends its margin on three-dimensional power counting does not lift to four dimensions. Three-dimensional Yang–Mills is a good place to debug a polymer estimate. It is a bad main stepping-stone, precisely because success there can avoid the marginal flow.

The two-dimensional Gross–Neveu model is the right comparison. It is marginally asymptotically free, the mass is generated dynamically, and the continuum theory with a mass gap was constructed by a renormalization-group expansion (Gawędzki–Kupiainen; Feldman–Magnen–Rivasseau–Sénéor). The differences are real: fermions, no gauge orbit, two dimensions. The logical shape is the same as Theorem T. A method that cannot be rewritten, line by line, as a proof of the Gross–Neveu gap is not yet a method for \(\mathrm{SU}(2)_4\).

Göpfert and Mack’s mass gap for compact \(U(1)\) in three dimensions is the comparison for a duality proof. There the monopoles are an exact Coulomb gas, the gas is transformed to a sine-Gordon theory, and a cluster expansion sees Debye screening. Jaffe and Witten flag this pattern in section 6.6 and ask whether Yang–Mills has a comparable change of variables. I come back to that below.

### Where people usually look, and why the difficulty is not there

Gauge fixing, Gribov copies, and the Faddeev–Popov operator are obstructions to a construction that takes the connection \(A\) as the random variable. They are not obstructions to a construction that takes gauge-invariant functions as the observables. The Wilson measure never requires a gauge fix. Balaban’s block transformation uses a gauge fix inside a block and has to control zero modes; that is a technical cost of his particular expansion, not a law of nature. I would stay with gauge-invariant observables for the statement of every lemma, and allow a gauge fix only inside a block estimate, with a bound uniform in the gauge-fixing parameter.

The flat directions of the magnetic potential are real. The classical action vanishes on pure gauges and is constant on the moduli space of instantons of a given topological charge. Small instantons are ultraviolet and are in the regime asymptotic freedom controls. Instantons of size comparable to \(\xi\) are strongly coupled and overlap, which is why a dilute-gas argument does not close in the infrared, the regime that would have to produce the gap. I would not try to sum them.

Reflection positivity is fragile and should be treated as a constraint on the regularization, not as a theorem to be reproved in a new way. The Wilson action has it. Many otherwise convenient cutoffs destroy it: momentum cutoffs, some covariant gauge fixes, higher-derivative regulators. A route that drops reflection positivity has to rebuild the Hilbert space and the positive Hamiltonian by hand. That is a large detour around a property the lattice theory already has.

## 3. The route I would take

### Main line: one block step, iterated, matched to a numerical strong-coupling theorem

Define a block transformation of fixed integer scale factor \(L_b \ge 2\) on gauge-invariant interactions, in a norm \(\lVert \cdot \rVert\) that the strong-coupling cluster expansion accepts as input. The object the induction carries is not an arbitrary effective action of infinite range. It is a pair \((\beta, V)\): a Wilson coupling, plus a remainder of range at most \(L_b\) whose norm is small.

The lemma that the whole proof reduces to is the following.

**Block step.** There exist \(L_b \ge 2\), a norm, a strong-coupling threshold \(\beta_\star > 0\), and a function \(\eta(\beta) \to 0\) as \(\beta \to \infty\), such that for every \(\beta\) large enough and every remainder with \(\lVert V \rVert \le \varepsilon(\beta)\), one block transformation produces a measure whose interaction is Wilson at some \(\beta'\) plus a new remainder \(V'\), with

\[
\beta' \le \beta - c \log L_b + r(\beta, V), \qquad \lVert V' \rVert \le \tfrac12 \lVert V \rVert + \eta(\beta),
\]

and the accumulated defect \(\sum r\), over the number of steps needed to bring \(\beta\) down to \(\beta_\star\), stays inside the disk where the Osterwalder–Seiler expansion converges. The constants are independent of the volume.

If this lemma is true, iteration is bookkeeping. Start from the bare Wilson action at the asymptotically free \(\beta(a)\), which has \(V = 0\). After \(n \sim \beta(a)\) steps the effective theory on the terminal lattice sits inside the strong-coupling disk. The cluster expansion on that lattice gives a gap of order one in units of the terminal spacing. The terminal spacing, measured in the original lattice, is the correlation length, exponential in \(\beta(a)\). That is the lower bound \(\Delta_- > 0\) in physical units. Volume uniformity is part of the lemma rather than a later repair, because the norm and the cluster expansion are both volume-uniform or the composition is worthless.

The upper bound \(\Delta_+ < \infty\) is the other direction and is easier, but it is not a corollary of the short-distance singularity alone. The operator product expansion as \(|x| \to 0\) is compatible with an arbitrarily large gap, just as a free massive field has a mass-independent short-distance singularity. What gives a finite \(\Delta_+\) is a non-zero connected correlation at distances \(a \ll |x| \ll \xi\), in the window asymptotic freedom actually controls. Balaban’s regime is that window. A short-distance stress-tensor asymptotic, including the one reported in the 2026 assessment, does not by itself supply \(\Delta_+\); the working group’s statement that the construction gives no evidence about the gap is consistent with this. The lower bound is the part that has to cross into strong coupling.

Two design constraints matter more than the choice of block kernel.

The norm at the output of the block step has to be the norm at the input of the cluster expansion. A Sobolev bound on an effective action and a polymer bound on activities are not automatically the same theorem. The composition should be tested on the Gross–Neveu model before anyone writes a gauge-theoretic estimate in a norm invented for the occasion.

The induction has to be written as a closed recursion for \((\beta, \lVert V \rVert)\) before the geometric details of the block are filled in. If the recursion does not close on paper with symbolic constants, no amount of later precision will close it. This is the page-20 test of section 5.

I would use the Wilson action, or another reflection-positive action in the same universality class if a heat-kernel action makes the character expansion cleaner. I would not use a regulator that breaks reflection positivity in order to make the block step look more like a continuum Polchinski equation. Continuum language can be used as private intuition. The objects in the lemma should be lattice objects, because that is where reflection positivity, compactness, and the strong-coupling expansion are simultaneous theorems.

Chessboard estimates in the sense of Fröhlich, Israel, Lieb, and Simon apply to every reflection-positive theory at every \(\beta\), and they give volume-uniform moment bounds. They do not give decay. They are a tool for controlling the large-field part of a remainder. They are not a substitute for the block step.

A one-coupling truncation is allowed only as a heuristic. The lemma above keeps the remainder in the induction. Dropping \(V\) and tracking only \(\beta\) is the approximation that fails when an irrelevant operator grows. The early numerical work on a hierarchical model can use a finite-dimensional truncation. The theorem cannot.

### The strong-coupling end has to be numerical

“There exists \(\beta_\star > 0\) such that the gap is positive” does not compose with an inductive output of the form “\(\beta_{\mathrm{eff}} \le 100\).” The Osterwalder–Seiler theorem has to be re-proved with explicit constants for \(\mathrm{SU}(2)\): a number \(\beta_\star\) and a number \(m_\star > 0\) such that for all \(\beta \le \beta_\star\) and all volumes, the lattice gap is at least \(m_\star\). The character coefficients of the Wilson weight on \(\mathrm{SU}(2)\) are modified Bessel functions and are positive, so the activities of the cluster expansion are concrete functions of \(\beta\). Computing the radius is a finite piece of analysis and interval arithmetic. It is the first deliverable of the project, and it is independently checkable.

### Why this route rather than another

It is the only route whose two ends are already theorems: Osterwalder–Seiler at strong coupling, Balaban’s control while the coupling remains weak, Magnen–Rivasseau–Sénéor for a four-dimensional construction with an infrared cutoff still in place. The missing piece is a finite matching lemma with a stated norm. That is a better shape of ignorance than a missing foundation.

It uses the three properties that the counterexamples say are essential, and no fourth miracle: the sign of the beta function, compactness and noncommutativity of the group in the infrared, and reflection positivity.

It produces Theorem T directly, and Theorem T is the prize statement plus a short reconstruction argument.

### Side bet, with a deadline: a Debye-screening duality

Section 6.6 of the problem statement says that a mass gap invisible in the classical theory may require a nonclassical change of variables, and points to Debye screening of a Coulomb gas, as proved by Brydges and Federbush, where the partition function is rewritten as a sine-Gordon theory and expanded around a minimum. I take that suggestion seriously because it is the one place in the problem statement where they describe a mechanism rather than a construction program.

I would give one person a fixed period to answer a yes-or-no question: is there an exact rewriting of the \(\mathrm{SU}(2)_4\) Wilson measure, valid at large \(\beta\), as a gas of defects with a two-body interaction to which a convergent cluster or screening expansion applies? The character expansion is exact and has positive coefficients; it is the strong-coupling gas, and its radius is finite, so it is not that rewriting. The abelian duality that produces monopoles in three-dimensional \(U(1)\) uses the abelian Hodge decomposition and does not survive the commutator. Center-vortex and instanton representations in four-dimensional \(\mathrm{SU}(2)\) are not exact at the scale \(\rho \sim \xi\), which is the scale that would have to generate the mass: the semiclassical weight \(\exp(-8\pi^2/g^2(\rho))\) is not small there, by the definition of that scale.

If at the end of the fixed period the answer is “no exact gas, and the approximate gas is not small where it would need to be,” the side bet ends. If someone finds an exact convex dual, the main line stops and the team moves to that expansion. I would not run the two as equal efforts in the meantime.

### What I would not adopt as the main line

**Stochastic quantization.** The parabolic stochastic equation for the connection has been renormalized, locally in stochastic time, in two and three dimensions, by Chandra, Chevyrev, Hairer, and Shen, with a state space of distributional connections modulo gauge. That is a real construction of a stochastic process. It is not a construction of an invariant measure, and a spectral gap for the Langevin generator is not the Osterwalder–Schrader gap. The four-dimensional equation is marginal. Asymptotic freedom is a reason to hope that a critical stochastic quantization exists, in the same way it exists for Gross–Neveu, and a reason to expect the analytic difficulty to be the same crossover as in the lattice route, translated into a different regularization. I would revisit the stochastic language only if a block estimate turned out to be easier to phrase there. I would not start a second construction.

**Ruling out a conformal field theory and declaring the gap proved.** Absence of a finite-\(\beta\) second-order transition does not exclude a Coulomb phase and does not exclude the essential singularity at \(\beta = \infty\) that the true theory is expected to have. Four-dimensional \(U(1)\) is the witness: it is massless at weak coupling without being a nonabelian conformal theory. A no-go that uses only ultraviolet asymptotic freedom, and never uses nonabelian compactness in the infrared, cannot see the difference.

**Large \(N\).** The prize allows any one compact simple group, so a theorem at \(N = \infty\) is not a theorem for \(\mathrm{SU}(2)\). A \(1/N\) expansion solves \(\mathrm{SU}(2)\) only with an error bound uniform down to \(N = 2\). That uniformity is a harder theorem than \(N = 2\), not an easier one. Kopper’s mass gap for the two-dimensional \(O(N)\) model at large \(N\) is a useful scalar rehearsal. It is not a route around \(\mathrm{SU}(2)\).

**Hamiltonian finite-size criteria alone.** A Knabe-type bound reduces an infinite-volume gap to a finite-volume gap on blocks of a fixed size, for frustration-free Hamiltonians with a gap of order one. The Kogut–Susskind Hamiltonian of lattice Yang–Mills is not frustration-free at weak coupling, and the gap one is trying to prove is exponentially small in \(\beta\). A finite-size criterion fires only if one already controls a block whose side is comparable to \(\xi\). That control is the block-step lemma again. I would use a finite-size criterion as a way to *organize* the output of the cluster expansion, because Jaffe and Witten already point to a uniform finite-volume gap as the tool for the infinite-volume limit. I would not treat it as a source of the estimate.

**Continuity of the gap in \(\beta\).** Let \(m(\beta)\) be the infinite-volume lattice gap. It is positive at \(\beta = 0\). The true answer is expected to satisfy \(dm/d\beta \ge -C m\), whose solution is \(m(\beta) \ge m(0)\exp(-C\beta)\), which is the shape of the lower bound in Theorem T. The inequality is saturated by the truth, so it is the right inequality. Feynman–Hellmann writes \(dm/d\beta\) as a matrix element of the plaquette density between the vacuum and the first excited state. Bounding that matrix element by \(C m\) is a correlation estimate of the same strength as the gap. As a bootstrap — assume the bound and prove the derivative does not push the trajectory through it — it is the block recursion in differential clothing. I would write it once. If chessboard estimates and reflection positivity do not close it, I would stop, rather than enlarge the differential inequality into its own formalism.

## 4. First concrete steps

The order is chosen so that each step has a checkable output, and so that a failure is localized. Dates below are durations, not a promise that the problem yields.

**Step 0. One page, the contract.** Write Theorem T with every quantifier, the exact class of observables, the exact normalization of the transfer matrix (Osterwalder–Seiler, gauge-invariant functions of one time slice, Hamiltonian \(-(1/a)\log T\) with vacuum energy subtracted), and the tuning \(\beta(a)\). On the same page, write the false statement obtained by replacing \(\mathrm{SU}(2)\) with Villain \(U(1)\) at small coupling, and cite Guth. Every later lemma names the hypothesis that is false for \(U(1)\). This is a few days of writing. It is the document the rest of the work is judged against.

**Step 1. The infrared anchor, with numbers.** Re-prove the strong-coupling gap for \(\mathrm{SU}(2)\) Wilson theory with explicit constants. Deliverable: \(\beta_\star\) and \(m_\star\), a norm on polymers, and a bound on the activity as a function of \(\beta\) that a second person can recompute without the first person’s text. Two models, or two people, do this independently. Lean is appropriate here: the statement, the character expansion of the \(\mathrm{SU}(2)\) heat kernel or Wilson weight, and the activity bound. Interval arithmetic on one machine is appropriate. This step does not require a new idea. If it cannot be finished, the team does not yet have a cluster expansion, and the main line waits.

**Step 2. The method anchor.** Rewrite an existing proof of a marginally asymptotically free mass gap — Gross–Neveu in two dimensions — as a block recursion in the same shape as the block-step lemma, in the team’s notation, on a few pages. The point of the exercise is to see the line on which the sign of the beta function beats the accumulation of errors, and the line on which the norm passes from the block step to the cluster expansion. A team that cannot do this does not have a notation in which \(\mathrm{SU}(2)_4\) can be discussed. This is a reading-and-rewriting step, measured in weeks.

**Step 3. The hierarchical model.** Define a hierarchical, reflection-positive, marginally asymptotically free surrogate in which the block integral is finite-dimensional: either a hierarchical version of a gauge plaquette weight, or, if defining hierarchical gauge invariance starts to consume the step, the hierarchical \(O(N)\) model at large \(N\). The comparison theorem in the non-hierarchical case is Kopper’s mass gap for the large-\(N\) sigma model with an ultraviolet cutoff; the hierarchical proof should be short enough to set beside that result and see the same beta-function contraction. Prove the block-step lemma there with explicit constants, and plot the recursion. The plot is a debugging tool. The proof is the first original theorem of the project and should be short enough to formalize.

**Step 4. The page-20 recursion for \(\mathrm{SU}(2)_4\), before the estimates.** Write the block-step lemma for four-dimensional \(\mathrm{SU}(2)\) with the constants left symbolic, and derive the inequality those constants must satisfy in order that \(n \sim \beta\) steps land inside the disk \(\beta \le \beta_\star\) of Step 1, with room to spare. This inequality is a constraint on any later estimate. Estimates that cannot meet it are stopped immediately, without being polished.

**Step 5. One Euclidean block step at large \(\beta\).** Only here does the project enter the literature that is actually hard: a single block transformation for lattice \(\mathrm{SU}(2)_4\), in a box of side equal to a fixed number of blocks, with a remainder in the norm of Step 1. The input at large \(\beta\) may quote Balaban’s bounds or re-prove a weak form of them (the plaquette expectation, and a finite-range cluster expansion up to distances \(\beta^{N}\)). The output is one contraction in the norm. If the contraction loses a factor that Step 4 forbids, the norm is wrong or the route is wrong. Either conclusion is a result.

**Step 6. Iteration and the continuum statement.** If Step 5 closes, iteration, the passage to the infinite torus, and the identification of \(\Delta_-\) and \(\Delta_+\) are a second paper. Osterwalder–Schrader reconstruction from a reflection-positive, exponentially clustering family of Schwinger functions is classical. \(O(4)\) restoration is the check that the hypercubic breaking is carried by operators the block step already shows are irrelevant. This is the step where a checked ultraviolet construction, if one is available and its hypotheses match the tuning, can be cited instead of rebuilt.

I would not open Balaban’s series as a reading project in parallel with Steps 1–4. The series is the reference for Step 5, read for one block transformation, not as a corpus to be rewritten.

### How the people, the machines, and Lean are used

Each lemma is given to two models from different providers. The second receives the statement, the definitions, and the allowed inputs, and does not receive the first proof. Its job is to prove the statement or to refute it. A third model is used as a skeptic with a narrow brief: test the lemma on Villain \(U(1)_4\), and test the error recursion against the inequality of Step 4. No model is asked to solve Yang–Mills.

One machine runs Lean and the interval-arithmetic checks of activities and of the hierarchical recursion. The other is for writing proofs and reading. Lean is used on interfaces and on finished, stable arguments: Theorem T’s statement, reflection positivity of the Wilson action, the character expansion, the activity bound, the hierarchical theorem. Lean is not used to formalize Balaban, and it is not used to search for the estimate.

A unit of work is a lemma that the second model can re-prove from the statement alone. A manuscript that cannot be split into such lemmas is not progress, however long it is.

## 5. How we would know early that a route is wrong

These are kill criteria, applied as soon as the relevant lemma is stated, not after a year of writing.

1. **The constants at the two ends do not meet.** If the block output cannot be driven below the numerical \(\beta_\star\) of the cluster expansion, with the remainder inside the norm that expansion uses, the theorems do not compose. This is checked with the symbolic recursion of Step 4, as soon as a block estimate produces a constant.

2. **The error multiplies.** If the defect after one step is \(\varepsilon\) and after \(n\) steps is not bounded by a sum \(\sum \varepsilon_j\) with \(\sum_{j=1}^{n} \varepsilon_j\) small compared with the \(O(1)\) per-step movement of \(\beta\), record the failure and stop that estimate. A factor \((1+\delta)^n\) with \(n \sim \beta\) is fatal. Do not continue in the hope that a later cancellation appears.

3. **The test model fails.** If the same scheme does not recover the Gross–Neveu gap, or does not prove the hierarchical gap, it is not ready for \(\mathrm{SU}(2)_4\). Adding gauge invariance to a broken scalar argument does not repair it.

4. **The \(U(1)\) test passes.** If the written lemma is true for Villain \(U(1)_4\) at small coupling, the lemma does not use nonabelian compactness in the infrared, and it is false for \(\mathrm{SU}(2)\) as well, because the proof would prove a false statement. This test is run on the day a lemma is stated.

5. **The bound is not uniform in the volume.** A gap of order \(\exp(-L)\) on a torus of side \(L\), or a constant that grows as a positive power of the volume, does not imply an infinite-volume gap. Volume uniformity is required in the block step itself.

6. **The bound depends on a gauge-fixing parameter.** A physical bound is a bound on gauge-invariant correlators. If the constant blows up as the gauge fixing is removed, the estimate is about a gauge artifact.

7. **The lower bound does not go to zero in lattice units.** A lattice gap bounded below independently of \(\beta\) implies that the continuum limit has no propagation at any positive physical distance. That contradicts the upper bound \(m < \infty\), and it contradicts asymptotic freedom. An estimate that produces only this bound has proved the wrong theorem.

8. **The upper bound is missing.** A lower bound alone does not give \(m < \infty\) and does not give non-triviality. If the method cannot also produce a correlation that survives at a physical distance of order one, it is incomplete. This half should be in hand from the weak-coupling analysis long before the crossover closes; its absence is a sign that the weak-coupling input is not actually understood.

9. **The dilute gas is not dilute.** For any instanton, vortex, or monopole proposal, compute the activity at size \(\rho\) equal to the would-be correlation length. If the weight \(\exp(-8\pi^2/g^2(\rho))\) is not small, or if the interaction between defects is not integrable at that scale, the expansion does not converge in the regime that had to produce the mass. Stop. This criterion can be evaluated without writing the expansion.

10. **The route proves a gap for the Langevin generator and calls it the mass gap.** Fast mixing in stochastic time is a statement about the regularization, not about the spectrum of the Osterwalder–Schrader Hamiltonian. Unless an explicit inequality converts one into the other, this is a change of subject.

A route that survives 1–4 on the hierarchical model and on Gross–Neveu, and that fails only at Step 5, has failed in the right place. The failure is then a statement about four-dimensional gauge theory rather than a confusion about the method.

## 6. What this team should not spend effort on

**Redoing the ultraviolet construction, the operator product expansion, and the stress tensor,** except for the specific bounds the block step cites as input. That is Theorem A. The public record, from Balaban through the 2026 assessment, says it is the half that yields to existing methods. A gap proof needs a weak, explicit form of asymptotic freedom in a box of size \(\beta^{N}\), not a new construction of the continuum limit.

**A separate attack on \(O(4)\) restoration, on growth bounds, or on Osterwalder–Schrader reconstruction.** These are corollaries or classical theorems. Tracked as independent targets, they absorb effort that the crossover does not spare. They should be checked when the gap estimate exists, and not before.

**Confinement, the area law, an isolated glueball eigenvalue, the \(\theta\) dependence, and theories with fermions.** Jaffe and Witten list the first two as extensions. The prize statement is the gap for pure Yang–Mills. An isolated eigenvalue above the continuum threshold is a refinement, not part of \(\operatorname{spec} H \subset \{0\} \cup [\Delta, \infty)\).

**Instanton liquids, resurgence, and semiclassical sums over topological charge,** under the kill criterion in section 5. The scale that generates the mass is the scale at which the semiclassical approximation has already failed. Small instantons matter for the ultraviolet beta function, which is an input, not the theorem.

**Supersymmetric deformations.** Localization computations in \(\mathcal{N}=2\) and \(\mathcal{N}=4\) theories produce exact results for theories that are not pure Yang–Mills. The decoupling limit that is supposed to recover pure Yang–Mills is the point at which the mass gap would have to re-enter, and the localized quantity is typically a partition function or a special correlator on a sphere, not the flat-space spectrum. A short, time-boxed check of whether any localized formula implies a numerical lower bound that survives the decoupling limit is enough. A program built around the deformation is a different problem.

**AdS/CFT, the conformal bootstrap as a numerical exclusion, and large-scale Monte Carlo.** Simulation can audit a constant in the cluster expansion. It cannot replace one. The lattice-QCD literature already supplies overwhelming evidence that the gap is positive. The missing object is a proof.

**New axiom systems.** A construction that drops reflection positivity, or that works only in a fixed gauge with ghosts, or that replaces exponential clustering by a slower decay, does not imply the statement in section 4 of the problem. Upgrading it afterwards is a second project of the same size.

**Formalizing the existing literature in Lean.** Formalize Theorem T, the infrared anchor, and each new lemma once it is stable. A formalization of Balaban is a multi-year exposition project and does not move the crossover.

**Patching a claimed proof whose gap has already been located,** unless the team can name the single false lemma and replace it with an estimate that meets Step 4. Claimed complete proofs appear regularly. Most of them fail the \(U(1)\) test, the volume test, or the composition test, and the failure is visible from the structure of the argument.

**Three-loop and higher coefficients of the beta function.** The sign and the first coefficient are the input. The second coefficient changes the power of \(\beta\) in front of the exponential for \(\xi\), which the recursion can carry. Further loops do not change the shape of the problem.

**Three-dimensional Yang–Mills as the main intermediate theorem.** Ultraviolet stability there is known. A mass gap there would be a major theorem and a reasonable debugging ground for polymer estimates. It should be undertaken with a standing rule: any estimate that uses \(d = 3\) power counting is marked as not portable, and does not count as progress on Theorem T. The portable intermediate theorems are the hierarchical model and the rewritten Gross–Neveu recursion.

**Searching for an exact solution, a hidden supersymmetry, or an integrability structure of pure \(\mathrm{SU}(2)_4\).** Nothing in the problem suggests one. Adding supersymmetry removes the mass gap rather than explaining it: the \(\mathcal{N} = 4\) theory is conformal.

## 7. What I would regard as progress in the first months

Progress is one of the following, in writing, checked by a second model:

- explicit \(\beta_\star\) and \(m_\star\) for \(\mathrm{SU}(2)\), with the activity bound;
- the Gross–Neveu mass gap rewritten as a block recursion in the team’s norm;
- the hierarchical gap, with the recursion plotted and the constants shown to land inside the strong-coupling disk;
- a proved contraction for one Euclidean block step, or a disproof of that contraction in a named norm, with the \(U(1)\) test recorded.

A manuscript that contains all four of the prize requirements in its introduction, and none of these four lemmas in its body, is not progress on this problem.

If the block step fails in every norm that composes with the cluster expansion, and the duality search has also ended, the honest output is that this route is the wrong one, together with the recursion that failed and the norm it failed in. That is a useful result. The alternative is to keep a route whose error compounds and to call the compounding a technicality. I would not do that.

## Sources I actually used

Arthur Jaffe and Edward Witten, *Quantum Yang–Mills Theory*, Clay Mathematics Institute problem statement: sections 4, 5, and 6, including footnote 2 on compactness, the discussion of Balaban, the Osterwalder–Seiler reflection positivity, and the suggestion of a duality in the manner of Debye screening.

The shape of the known ends: Osterwalder–Seiler for the strong-coupling gap and reflection positivity of the Wilson action; Balaban for ultraviolet stability of three-dimensional lattice Yang–Mills and for the four-dimensional renormalization-group analysis of asymptotic freedom; Magnen–Rivasseau–Sénéor for a four-dimensional construction with an infrared cutoff; Gawędzki–Kupiainen and Feldman–Magnen–Rivasseau–Sénéor for the Gross–Neveu mass gap; Kopper for the large-\(N\) two-dimensional sigma model; Göpfert–Mack and Brydges–Federbush for the abelian screening proofs; Guth, and Fröhlich–Spencer, for the massless phase of four-dimensional compact \(U(1)\).

The public status note of 30 November 2026 on the assessed Lean construction, used only as described in section 1. I have not read the code, the full assessment, or this team’s record.
