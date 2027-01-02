# Phase A answer (Fable)

Date: 2026-12-05. Model: Fable 5.2.

## Provenance

- I wrote this from my own knowledge of the literature. I did not open the research record.
- Disclosure: my session loads a memory index automatically. It holds one-line titles about the team's work (for example, that a Balaban-type route exists). I opened no file behind it. I cannot un-see the titles.
- Literature claims are from memory unless marked "checked". Verify each one against the primary text before you rely on it.
- On 2026-12-05 I checked eight items by web search. I saw titles and abstracts only, never a full text. Section 9 lists them.
- I mark my own short derivations as "derived here". They had no second check.

## 0. Summary

1. The problem has three layers: ultraviolet existence (U), the infrared gap (I), and the composition into axioms (C).
2. Layer U has a known method (Balaban). The method is incomplete but needs labor, not a new idea.
3. Layer I has no known method of proof. It shares its core with the open mass gap problem for the 2D O(N) model with N >= 3.
4. A reduction holds, if my reading of Balaban's scope is right: Clay = (U with observables and convergence) + (a lattice mass gap at one fixed small effective coupling, for a class of actions that the renormalization group preserves).
5. The essential difficulty is a window of scales. Its core is about three octaves wide for SU(2). Inside the core no expansion works and no small parameter exists. The proof must use the non-abelian structure in a quantitative way, because 4D compact U(1) is massless at weak coupling.
6. I would attack the crux first, on the smallest models that contain it. I would search for a criterion that is one-sided, stable under coarse-graining, false for U(1), and checkable at one scale.
7. I would build layer U only after the criterion fixes the form of the output that layer U must deliver.
8. I would treat the axioms (O(4), growth, clustering) as the last step. They carry little risk.

## 1. The true shape

### 1.1 The statement

Jaffe and Witten ask for every compact simple group G. They ask for a quantum field theory on R^4 with axioms at least as strong as Osterwalder-Schrader or Wightman, and a mass gap. Their text also asks that the theory is non-trivial and that it agrees with asymptotic freedom at short distance. SU(2) first is the right order. The final claim must hold for every G, so keep each argument group-generic where that is free.

### 1.2 Three layers

- **(U) Ultraviolet.** Remove the lattice cutoff at fixed physical volume. Asymptotic freedom makes this a marginal problem, but perturbation theory controls it scale by scale. Balaban (1983 to 1989) proved ultraviolet stability of the partition function on the torus. He did not treat observables, convergence of the limit, or the return of O(4) symmetry.
- **(I) Infrared.** Take infinite volume and prove the gap. The running coupling reaches order one at the physical scale. No expansion converges there.
- **(C) Composition.** Reflection positivity, chessboard bounds and Osterwalder-Schrader reconstruction turn (U) and (I) into the axioms. These methods are standard.

### 1.3 The reduction

Balaban's transformation ends on a unit lattice. The effective coupling there is a fixed small number g_0. The effective action is not the Wilson action, but it lies in a class with uniform bounds. This gives the reduction:

> Clay follows from (U') and (I').
> (U'): the ultraviolet package with observables and convergence.
> (I'): every unit-lattice theory in the Balaban class at coupling g_0 has a mass gap m > 0, uniform in the volume and over the class.

Two consequences:

- (I') needs no sharp asymptotic scaling. Any m > 0 at one fixed g_0 gives a physical gap m / eta, where eta is the physical scale of the unit lattice.
- The heart of the problem is the old lattice problem: a mass gap at weak coupling. A proof for the Wilson action alone is not enough. The proof must hold for the class.

This is my reading of the scope of Balaban's theorems, from memory.

### 1.4 The dynamical picture

One universal curve carries the whole problem. It is the renormalized trajectory that leaves the Gaussian fixed point. The mass gap says that this curve ends in the massive (high-temperature) sink. So the problem is a connecting-orbit problem for the renormalization map in infinite dimensions.

In one variable: let u(L) be a coupling defined in finite volume L, and let sigma(u) = u(2L). The ultraviolet gives sigma(u) = u + 2 b_0 (ln 2) u^2 + ... near u = 0. The gap needs sigma(u) > u on all of (0, infinity), with the right growth at infinity. The missing theorem is "no zero of the non-perturbative beta function".

### 1.5 What the gap is not

- The classical theory has no scale. The gap is proportional to (1/a) exp(-1/(2 b_0 g^2)). It is zero to all orders in g.
- So no argument that is polynomial in g can prove it. No argument that is local in scale can prove it.
- Every correct proof contains two parts: a multiscale argument over about 1/g^2 octaves, and a non-perturbative step at the end.
- Symmetry does not force the gap. At theta = 0 no anomaly forces or forbids it. The a-theorem allows a massless Coulomb endpoint. The gap is a dynamical fact.

### 1.6 The same core in smaller problems

- 2D O(N) model, N >= 3, all beta: open since the 1970s. N = 4 is the SU(2) principal chiral model.
- 3D SU(2) lattice gauge theory, all beta: open. Its ultraviolet problem is easy.
- Hierarchical and Migdal-Kadanoff versions: treated rigorously. Mueller and Schiemann (1985, 1988) prove convergence of the Migdal-Kadanoff iteration for compact connected groups, with lower bounds on the string tension and the mass gap. Gawedzki and Kupiainen (1986) and Pordt and Reisz (1991) treat the hierarchical 2D O(N) model. A 1987 paper treats the continuum limit of a hierarchical SU(2) gauge theory in 4D. I checked titles and abstracts only. I did not check which N and which coupling ranges each result covers.
- Durhuus and Froehlich (1980) write d-dimensional lattice gauge theory through (d-1)-dimensional sigma models in external gauge fields. I recall the consequence that a uniform gap in the 2D chiral model gives confinement in 3D. I did not check the exact statement.

A team that cannot prove the 2D O(4) gap will not prove the 4D gap. The transfer in the other direction is likely but not certain.

## 2. Where the essential difficulty lies

### 2.1 The crossover window

- Rigorous weak-coupling control needs a very small running coupling.
- Rigorous strong-coupling control (cluster expansion, Dobrushin uniqueness, Bakry-Emery) needs a Wilson beta of roughly 0.1 or less. Example: Shen, Zhu and Zhu (2023) need beta < 1/(16(d-1)) in their normalization. I convert this to a Wilson beta below about 0.08 for SU(2) in 4D (my conversion, not checked).
- Lattice simulation puts the SU(2) crossover near beta = 2.2. The string-tension length 1/sqrt(sigma) is below 1 lattice unit at beta = 1 and about 5 lattice units at beta = 2.5. So the core of the window is about three octaves of scale. (Numbers from memory of the simulation literature.)
- The window also has two flanks. On each flank an expansion is accurate in practice, but the coupling lies far outside the proved range. On the weak side one octave of scale costs about 0.26 in beta (one-loop value 11 ln 2 / (3 pi^2), derived here). So the weak flank is tens of octaves long or more.
- The flanks are a problem of constants. Certified computation may help there. The core is different: it has no small parameter. Better constants on either side do not close it.

All known routes end at this window. Each new formulation of the problem meets it again in a different notation.

### 2.2 The proof must separate SU(2) from U(1)

4D compact U(1) lattice gauge theory has a massless phase at weak coupling (Guth 1980; Froehlich and Spencer 1982). So a mass gap proof for SU(2) must use the non-abelian structure, and must use it quantitatively. I know only three quantitative non-abelian inputs:

- b_0 is proportional to C_A, which is the Ricci curvature of the group manifold. It is zero for U(1).
- The group is compact, so a holonomy at a large scale can spread over the whole group.
- The center is discrete, so twisted boundary conditions exist.

### 2.3 No known non-perturbative principle applies

| Principle | Where it works | Why it fails here |
|---|---|---|
| Correlation inequalities | Ising, phi^4, some O(N) with N <= 4 | None known for non-abelian gauge fields |
| Convexity, Bakry-Emery | High temperature, convex gradient models | The bare action is not convex at weak coupling |
| Exact duality to a dilute gas | 3D U(1) (Goepfert and Mack 1982) | Non-abelian dual weights are not positive |
| Integrability | 2D models | Absent in 4D |
| 1/N expansion | 2D O(N) and Gross-Neveu at large N | SU(2) has no such parameter |
| Reflection positivity | Proves long-range order | It gives the transfer matrix, but it does not prove disorder |

### 2.4 The form of the missing statement

The window has been crossed in other models. Each crossing rests on an exact structure:

- Ising up to the critical point: Simon-Lieb inequality; Aizenman, Barsky and Fernandez; Duminil-Copin and Tassion; the log-Sobolev bound of Bauerschmidt and Dagallier. Correlation inequalities show that the worst case is zero field. The gap then follows from one finite-volume inequality.
- 3D U(1): exact duality to a Coulomb gas, then Debye screening.
- Hierarchical models: the map preserves log-concave densities (Prekopa's theorem), and the massive sink lies inside that cone. I did not check whether the published proofs use this cone.

So the missing statement has this form:

> A property P of the theory at one finite scale L such that
> (a) P at scale L implies P at scale 2L (stable under coarse-graining),
> (b) P implies exponential clustering,
> (c) P is one-sided (an inequality, not an asymptotic expansion),
> (d) P is false for 4D U(1) at weak coupling,
> (e) P can be reached from the weak-coupling side.

Items (a) to (d) are soft and I expect them to be provable for more than one candidate. Item (e) is the wall. It is the only place where a new idea is required.

### 2.5 A warning about the curvature heuristic

The Ricci curvature of the group gives a positive term in the Bakry-Emery quantity Ric + Hess S. It is tempting to read this term as a mass. That reading is wrong at fixed order. At order g^2 the fluctuation terms in Hess S cancel the curvature gain. Symmetry forbids a mass term at every finite order. Only the logarithmic running survives. So curvature is the right source of the effect, but it acts only through the accumulation over many scales.

## 3. Routes

### 3.1 The frame I would keep fixed

- **Regularization: the lattice, with a reflection-positive action.** It keeps gauge invariance and positivity exact. Positivity gives the Hamiltonian, the transfer matrix and chessboard bounds. The gap is a spectral statement, so positivity is the property to protect. O(4) returns late, because the operators that break it are irrelevant.
- **The action is a free choice.** The Clay statement fixes the continuum theory, not the regularization. Choose the action that makes an inequality true (Wilson, heat-kernel, or an improved action).
- **Infrared regulator: a torus with a center twist.** The twist removes the zero modes. In a small twisted volume the gap is of order 1/L at tree level (from memory: the twisted-tube perturbation theory of Luescher and Weisz). The center-flux free energies give a non-perturbative running coupling.

### 3.2 Route 1: the ultraviolet package (labor, low idea risk)

- E1. Balaban's stability bounds. Literature.
- E2. Stability with local sources. A source for tr F^2 is a space-dependent coupling. This gives renormalized smeared gauge-invariant fields. Gradient-flow observables are a second option.
- E3. Reflection positivity and chessboard bounds give infinite-volume limit points with Osterwalder-Schrader positivity. This step needs no infrared input. It gives "existence without the gap": no uniqueness, no clustering, no O(4) yet. This is my assessment; it depends on E2.
- E4. Convergence onto the renormalized trajectory. This gives uniqueness of the limit and O(4).
- E5. Non-triviality from the short-distance behavior.
- E6. The small-volume theorem: continuum SU(2) theory on a small twisted torus, with all axioms that make sense there and a perturbative gap.

In my judgment no step from E1 to E6 needs a new idea. Each one needs much careful work. A team of models with a proof assistant may have an advantage over people here. But do not start the heavy work before Route 2 fixes the interface (see 4, step S5).

### 3.3 Route 2: the crux (high idea risk, all of the value)

I would search for the property P of section 2.4. I see three candidates.

**2a. The curvature cone.** P is the Bakry-Emery condition Ric + Hess V >= kappa > 0 for the law of coarse variables, where V is minus the log of the density.

- The condition passes to marginals on product manifolds. Derived here: write the Hessian of the marginal potential as a mean minus a covariance, bound the covariance with the Brascamp-Lieb inequality on the fiber, and apply a Schur complement.
- The condition passes to quotients by isometric group actions (Lott 2003; Galaz-Garcia, Kell, Mondino and Sosa 2018; from memory).
- Decimation of a lattice gauge theory is a quotient by the interior gauge group followed by a marginal. Derived here: the map (U1, U2) -> U1 U2 is the quotient of G x G by an isometric G action, and the quotient metric is half of the bi-invariant metric.
- So the cone is invariant under decimation. The general theorem keeps kappa > 0 but loses constants. Exact computation on SU(2) can do better. The strong-coupling region lies inside the cone (Shen, Zhu and Zhu 2023 prove the bare case).
- Open soft item: a coarse action is non-local. Clustering then needs the cone condition in exponentially weighted metrics (a Combes-Thomas argument for the Witten Laplacian in the Helffer-Sjostrand formula). I did not prove this.
- U(1) can never enter the cone: a flat torus carries no non-constant convex potential.
- Missing: a proof that the trajectory enters the cone. Section 2.5 shows that this is not a shortcut. The candidate gives a one-sided target for the crossover, and that is all it gives.

**2b. Asymptotic freedom as an inequality.** P is a domination statement: the block system at coupling beta + delta_0 is at most as ordered as the original system at beta, with delta_0 > 0 uniform in beta.

- Take a finite-size criterion that holds at one beta. Then any delta_0 > 0 gives a lattice gap at all beta by induction on the scale. Sharp constants are not needed (section 1.3).
- In the Migdal-Kadanoff map the statement is visible. The map raises the heat kernel K_t to a power m and compares with K_{t/m}. To leading order the ratio is (phi / sin phi)^(m-1) on SU(2), which increases with the angle phi. So the power is more disordered, and the sign is the sign of the curvature. Derived here for the leading term only; the exact statement needs a proof.
- For U(1) the leading ratio is 1. The only gain comes from winding terms, and it is exponentially small in beta. So no uniform delta_0 exists for U(1), as required. In the true 4D U(1) model the gain is zero above the transition.
- Caution: the hierarchical map still sends U(1) to the sink, slowly. The theorem of Mueller and Schiemann covers all compact connected groups. So the hierarchical rung cannot run the U(1) must-fail test in its plain form. Only the uniformity of delta_0 separates the groups there.
- A domination statement needs an order on measures that controls correlations. For spin models this comes from correlation inequalities. Griffiths' second inequality holds for 3 and 4 components (Dunlop 1976, abstract checked; Kunz, Pfister and Vuillermot 1975 and 1976). The review of Monroe and Pearce (1979) states that such inequalities are lacking above 4 components. SU(2) is the 3-sphere, so N = 4 is in range. For gauge fields I know of none.
- This is close to the program of Tomboulis (arXiv:0707.2179), who compared the true theory with Migdal-Kadanoff decimations. Ito and Seiler (arXiv:0711.4930) objected that a key inequality has no proof at weak coupling, and that a general form of the argument would also apply to abelian theories, where the conclusion is false. Tomboulis disputed this (arXiv:0712.2620). Ito and Seiler maintained it (arXiv:0803.3019). I checked the abstracts only. To my knowledge the proof is not accepted as complete. The lesson I take: the comparison must fail for U(1) by construction.

**2c. The center-flux free energy.** On a torus with one twisted plane, write exp(-F_v) = Z_twist / Z. With one direction of the plane as time, the twist inserts the center operator into the trace. Derived here: exp(-F_v) = tanh(F_e / 2), where F_e is the free energy of one unit of electric flux. This is the standard relation of 't Hooft (1979). P is "F_v(L) decreases in L and tends to zero".

- F_v(L) is a running coupling with exact positivity structure. Each flux sector is a trace of a positive operator.
- The inequality of Tomboulis and Yaffe (1985, from memory) turns the decay of F_v into the area law.
- But no known theorem turns the area law into a gap in the vacuum sector. So 2c proves confinement, and Clay asks for the gap. I rank it third unless someone finds that link.

**Certified computation.** In hierarchical models the crossing is a problem in one variable. Interval arithmetic can settle it, and Lean can check the certificate. In the full model a block holds hundreds of group variables, so certified integration is out of reach. The loop-equation bootstrap (Anderson and Kruczenski 2017; Kazakov and Zheng 2022, 2024) gives rigorous two-sided bounds on small Wilson loops at intermediate coupling. This is a design constraint: prefer a property P that reads only low-order moments at one scale.

### 3.4 Route 3: a calculable corner (optional test bed)

On R^2 x T^2 with a twist, or on R^3 x S^1 with a center-stabilizing deformation, a small compact size keeps the coupling weak at all scales (Unsal and Yaffe 2008; Tanizaki and Unsal 2022). The gap there has a small parameter. A rigorous proof looks reachable with known methods. It does not solve Clay: the limit of large compact size meets the same window. Use it only to test the gluing of layer U to an infrared argument.

### 3.5 Ranking

1. Route 2 on the small models (hierarchical, then 2D O(3) and O(4), then 3D SU(2)). Candidates 2a and 2b together: 2b supplies the gain per scale, 2a supplies the invariant target.
2. Route 1 at the level of architecture and interfaces only.
3. A permanent kill-test group (section 5).
4. Route 3 and candidate 2c only if they become cheap.

## 4. First concrete steps

**S1. The interface theorem (about two weeks).** State and prove the soft reduction of section 1.3: (U') + (I') implies the target. List every hypothesis. Formalize the statement in Lean with the hard parts as hypotheses. Result: the exact list of what each layer must deliver.

**S2. The hierarchical rung (about four weeks).** Take the hierarchical SU(2) model. The 2D chiral form and the 4D Migdal-Kadanoff gauge form are the same map on class functions. Prove mass generation for every beta in three regimes:

- weak coupling: analytic bounds with explicit constants down to a fixed coupling;
- crossover: certified interval computation on a compact range of couplings, ending inside the cone of candidate 2a;
- strong coupling: analytic contraction to the sink.

Read the prior art first (section 1.6). It is substantial, so the theorem may not be new. The theorem is not the purpose. The purpose is the machine: three regimes, certified overlaps, and a test bed for the candidate orders and cones. Also prove here the exact monotone-ratio statement of candidate 2b.

**S3. Inequality scouting (continuous, cheap).** Use exact character expansions on very small complexes, with random couplings, to test candidate inequalities for SU(2):

- monotonicity of Wilson loops in each plaquette coupling;
- monotonicity of the twist ratio in beta and in the size;
- domination of block marginals (candidate 2b);
- the cone condition for coarse marginals as a function of block size over correlation length. Monte Carlo may scout here. It never proves.

Run each candidate also on U(1) and on the 2D XY model. A candidate that holds there in the same form is not the non-abelian input.

**S4. The 2D O(3) and O(4) rung.** First establish a finite-size criterion for exponential decay of the Simon-Lieb type. Simon (1980) and Aizenman and Simon (1980) are the sources. The abstract of the second paper says that some of its inequalities hold for all N >= 2 and some only for N = 2, 3, 4. I did not check which inequality covers which N. Then the open part is exact: one inequality for infinitely many beta. Attack it with the domination statement of 2b. A proof here would be a major result by itself, and it would very likely contain the tool for 4D.

**S5. The ultraviolet architecture memo.** Candidate 2a needs lower bounds on Hessians of effective actions. Candidate 2b needs an order relation between effective actions. Balaban's output is analyticity and polymer bounds. Decide how to re-express that output only after S2 to S4 produce a live candidate.

**S6. Reading list, in this order.** Balaban's stability papers (scope only); Seiler's 1982 lecture notes; Tomboulis 2007 with the criticism by Ito and Seiler; Durhuus and Froehlich 1980; Gawedzki and Kupiainen 1986; Mueller and Schiemann 1988; Simon 1980 with Aizenman and Simon 1980; Dunlop 1976; Bauerschmidt, Bodineau and Dagallier 2023 (survey); Shen, Zhu and Zhu 2023; Chatterjee's survey and his 2021 confinement paper; Kazakov and Zheng 2022.

## 5. How to know early that a route is wrong

**Must-fail tests.** Run every proposed argument on these cases. If it goes through, it is wrong.

- 4D compact U(1) at weak coupling (massless).
- 2D XY model at low temperature (massless).
- SU(2) on R^3 x S^1 with a small circle (center symmetry breaks, so Polyakov loops do not cluster).
- 5D SU(2) at weak coupling (a deconfined phase exists there; from memory).
- SU(2) with a mixed fundamental-adjoint action (a bulk first-order line exists). An argument that proves analyticity in the couplings for the whole class is wrong.

**Must-pass tests.** The argument must reproduce: the strong-coupling gap; exact 2D Yang-Mills; the exponentially small mass of 3D U(1); the hierarchical results.

**The scale test.** Find the line where the scale exp(1/(2 b_0 g^2)) enters. If no line uses about 1/g^2 scales and the value b_0 > 0, the argument is wrong. A lattice bound m(beta) >= 1/poly(beta) is wrong.

**The rung test.** Each infrared idea must prove a new theorem on a smaller model within a fixed time. Order: hierarchical, 2D O(4), 3D SU(2). An idea that cannot pass the first two rungs will not pass in 4D.

**The equivalence test.** A reformulation counts as progress only if it gives a new handle: a proved inequality that fails for U(1), or a reduction to a finite certified computation. Otherwise it is the same wall in new notation.

**The overlap test.** For each regime record the proved range with numbers. The route is alive only while the gap between the ranges shrinks. Report the two endpoints, not the effort.

## 6. What not to spend effort on

- The axioms before the crux moves. O(4), growth conditions and reconstruction are standard once the bounds exist.
- A line-by-line rebuild or a full formalization of Balaban now. Formalize new, small, load-bearing statements and certificates.
- Long manuscripts that claim the whole proof. Language models write these easily. The gap always hides at the crossover. Apply the scale test first.
- Perturbative or truncated arguments for the gap: Gribov-Zwanziger, Dyson-Schwinger truncations, functional renormalization truncations, holography.
- Soft arguments for the gap: anomalies, the a-theorem, electric-magnetic duality of flux sectors. They constrain the phases. They do not select one.
- Wider strong-coupling ranges in bare lattice units. A constant factor in beta never reaches the continuum.
- Stochastic quantization with regularity structures in 4D. The dimension is critical, so the method does not apply.
- The area law as a goal. Clay asks for the gap.
- Simulation as evidence for the gap. The truth is not in doubt. Use simulation only to scout inequalities.
- All groups, theta terms and matter fields before SU(2) is done.
- Gauge-fixed continuum formalisms. They lose positivity.

## 7. The target

Keep the final target: SU(2), full Osterwalder-Schrader axioms with O(4), growth, clustering, and the gap. Change the order of work. Organize the work around one inequality, not around the axioms.

- **Primary statement (LG):** for SU(2) in 4D and every beta, the truncated correlations of local gauge-invariant observables decay exponentially, uniformly in the volume, for an action class that the renormalization group preserves.
- **Proving ground:** the same statement for the 2D O(3) and O(4) models.
- **First existence statement:** E3, existence without the gap.

LG for the Wilson action alone, with any constants, would already settle a problem that has been open since Wilson's paper. Each of the three statements is a necessary part of the final proof. None is a scaled-down goal.

## 8. Use of the resources, and the odds

- **Models from different providers.** Use them as different derivations, not as repeated votes. One model proposes an inequality. Another tries to break it on the must-fail cases. Agreement between two runs of one method is not a check.
- **Lean.** Use it for S1, for interval and semidefinite certificates, and for each new inequality. Do not use it for bulk literature.
- **Machines.** Use them for certified interval arithmetic, exact small-lattice enumeration and semidefinite bounds.
- **The odds.** I judge the chance of a full proof as low. Route 1 will yield theorems with labor. Route 2 needs one new idea, and I cannot promise it. The plan above makes each partial result a real theorem on the path, and it shows quickly when a candidate idea is dead.

## 9. Checks made, and what stays unchecked

**Checked by web search on 2026-12-05 (titles and abstracts only):**

1. Aizenman and Simon, "Local Ward identities and the decay of correlations in ferromagnets", CMP 77 (1980) 137. Abstract: inequalities for N-component ferromagnets, some for all N >= 2, some only for N = 2, 3, 4. Companion: Simon, CMP 77 (1980) 111. <https://link.springer.com/article/10.1007/BF01982713>
2. Dunlop, "Correlation inequalities for multicomponent rotators", CMP 49 (1976) 247. Abstract: Griffiths' second inequality for 3 and 4 components. <https://link.springer.com/article/10.1007/BF01608730>
3. Monroe and Pearce, J. Stat. Phys. 21 (1979) 615. Abstract: unified proofs for n = 2, 3, 4; inequalities lacking for n > 4. (I did not confirm a link for this paper.)
4. Gawedzki and Kupiainen, "Continuum limit of the hierarchical O(N) nonlinear sigma-model", CMP 106 (1986) 533. Record only. A later paper (Wieczerkowski and Xylander, hep-lat/9505012) says that this work and Pordt and Reisz (1991) do not address the spectrum. <https://arxiv.org/pdf/hep-lat/9505012>
5. Mueller and Schiemann, CMP 97 (1985) 605, and Lett. Math. Phys. 15 (1988). Abstract of the second: convergence of Migdal-Kadanoff iterations on compact connected Lie groups; lower bounds for string tension and mass gap in hierarchical 4D gauge and 2D spin models. Also "Continuum limit of a hierarchical SU(2) lattice gauge theory in 4 dimensions", CMP 110 (1987) 261; I did not confirm its authors. DOI of the 1985 paper as given by the search: 10.1007/BF01221221.
6. Tomboulis, arXiv:0707.2179; Ito and Seiler, arXiv:0711.4930 and arXiv:0803.3019; Tomboulis, arXiv:0712.2620. <https://arxiv.org/pdf/0711.4930>
7. Shen, Zhu and Zhu, CMP 400 (2023) 805, arXiv:2204.12737. Mass gap from the Bakry-Emery condition for beta < 1/(16(d-1)) for SU(N). <https://arxiv.org/pdf/2204.12737>
8. Durhuus and Froehlich, CMP 75 (1980) 103. Preprint header: d-dimensional lattice Yang-Mills theory through (d-1)-dimensional sigma models in random external fields. <https://doi.org/10.1007/BF01222514>

**Seen in search results, not read.** Two recent papers bear on the 2D rung: arXiv:2601.19630 (mass generation for the 2D O(N) linear sigma model at large N) and arXiv:2610.16824 (small perturbations of the 2D classical Heisenberg model; its appendix reviews the N = 3, 4 inequalities). Read both before step S4.

**Unchecked and load-bearing.** Verify these first:

- The scope of Balaban's theorems, and the reduction of section 1.3 that rests on it.
- Step E3 (existence without the gap). It is my assessment, not a cited theorem.
- The quotient theorem for the Bakry-Emery condition (Lott 2003; Galaz-Garcia, Kell, Mondino and Sosa 2018).
- The exact statement of Durhuus and Froehlich.
- The numbers in section 2.1.
- The tree-level gap in a small twisted volume.

**Derived here, with no second check:** the one-loop cost of an octave (2.1); the marginal property of the cone (3.3, 2a); the quotient metric for group multiplication (3.3, 2a); the leading-order ratio for powers of the heat kernel (3.3, 2b); the flux relation (3.3, 2c). Each is short. Each needs an independent derivation or a Lean check before use.
