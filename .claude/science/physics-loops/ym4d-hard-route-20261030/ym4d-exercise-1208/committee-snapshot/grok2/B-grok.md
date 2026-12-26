# How I would attack Yang–Mills existence and the mass gap

Revised after the lane record. Phase A is `_committee/A-grok.md`. This note keeps that target and changes the route where the record has measured it.

Nothing here is a new estimate. Claims are tagged. **Checked** means a cross-provider check in this lane, or a Lean kernel replay recorded in a receipt I read. **Proved in a note** means one author’s written proof, not a second-model check. **Argued** means a guide, a literature application, or a deduction I am not treating as a theorem. I did not replay the Lean release and I did not re-derive Balaban.

## The attack in short

The Clay statement for \(G = \mathrm{SU}(2)\) stays the target: Osterwalder–Schrader, including growth and clustering, \(O(4)\), a non-trivial continuum theory of the gauge-invariant fields, and a mass gap \(0 < m < \infty\). The record has already separated this into a conditional spectral theorem plus one missing finite-volume input. The missing input is a mesh-uniform bound on a **normalized** ratio at one physical side where the running coupling is of order one.

The two expansions that were supposed to meet in the middle do not meet, and the obstruction is exponential. On the weak-coupling side, the Sussman–Alpoge step, read off the pinned release, is only a theorem for inverse couplings above \(2^{1600}\), and the step form itself forces the coupling still higher before it applies. On the strong-coupling side, the Kotecký–Preiss landing pad that has been formalized demands a fundamental Wilson head at \(|\beta| \le 0.816\) and a single-cell remainder below \(10^{-137}\). The check of that pad says the entrance condition is the whole crossover. Tightening either expansion does not close a gap of that shape.

So the main line is no longer “run Balaban until the output sits in the Osterwalder–Seiler disk.” That composition is the inequality the record already failed. The main line is a normalized contraction, at every coupling above a human strong-coupling threshold, of one ratio of Wilson integrals (the ’t Hooft twist ratios first), averaged in the Wilson measure, with the contraction false for weak four-dimensional compact \(U(1)\) and blind to five-dimensional \(\mathrm{SU}(2)\) only if a written step uses the dimension. The existing ultraviolet theorem is an input for short-distance non-triviality and for the upper bound \(m < \infty\). It is not an engine that can be continued down to the mass.

## 1. The shape of the problem, as the record has it

### The Clay statement is still one theorem

Jaffe and Witten ask for a quantum Yang–Mills theory on \(\mathbb{R}^4\) with axioms at least as strong as Osterwalder–Schrader or Wightman, the local gauge-invariant fields, short-distance agreement with asymptotic freedom, and a gap \(0 < m < \infty\). Clustering of the vacuum correlators is a consequence of the gap. An isolated glueball eigenvalue, an area law, and fermions are further problems.

Phase A split this into an ultraviolet theorem and a gap theorem, and said the gap was the hard half. The lane has since made that split concrete, and has shown what the ultraviolet half does and does not give.

### What is actually in hand

The pinned Yang–Mills Lean release of Sussman and Alpoge, at `3932084a9b82fc79466b4a2faad9ec032b637445`, is the source the lane cites. Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, wrote that account. Two readings of it have been checked in this lane and matter for the attack.

**An extensive pressure bound at a cold scale.** `library/cmtek-checkuvanchor-astra62.md` checks the ultraviolet anchor: for every large odd block factor \(L\) there is a continuum calibration such that, at every late cutoff \(K\),

\[
0 \le \Phi_2(n L^K;\beta_K) \le S_0 n^4
\]

for lattice sides \(n\) above a finite threshold, with \(S_0\) finite and non-explicit. The same note records the spectral consequence: the bound limits the number of slow transfer eigenvalues, and it still allows an excited eigenvalue to approach the ground state. The mass gap stays open. The inverse coupling at the unit mesh satisfies \(x_K \ge 2^{1600}\). In the release’s own length unit the box is cold. The note says there is no estimate of that side in mass or confinement units.

**A conditional gap theorem, with the seed open.** `lean/gapchain/RECEIPT-final.md` records a Lean proof that a neutral rank-one hypothesis `MNeutralAll`, on cubes of one fixed side \(\ell L^k\) at all large cutoffs of the calibrated trajectory, implies a mass gap

\[
m = \frac{2}{\ell}\log\frac{2^{18}}{5041} > 0
\]

and a unique vacuum, for the centred positive-time action-density theory built from the release’s fixed-observable witnesses. The seed is unproved. `RECEIPT-purio.md` records a second, related theorem: if infinitely many cutoffs of a prescribed passing set are records of the one-loop table, the same witnesses give the gap. For an arbitrary infinite passing set the Lean text builds a first-passage sequence at one fixed cutoff offset, and the transport of the full continuum witness across a positive offset is open. Row 1643, in `FINISH.md`, records a correction the lead accepted: the kernel-checked `wilson_theoremS` is a periodic-cube statement at one coupling; `(PUR-io)` does not plug into it; the neutral consumer and the continuum step were hand proofs. Any citation of “the seed implies the Clay theorem” has to carry those three limits.

**A strong-coupling class with an unusable entrance.** `library/gap-effkp-fable.md` writes a Kotecký–Preiss theorem for gauge-invariant local perturbations of a Wilson head: full rooted expansion for \(|\beta| \le 7/10\), a narrower class at \(|\beta| \le 4/5\), and at \(816009490/10^9\) only the zero perturbation. `library/gap-effkp-check-opus.md` checks the class description and the arithmetic, and computes the single-cell tolerance: for any admissible \((\varepsilon,\kappa)\) it is at most about \(10^{-137}\), \(10^{-1122}\) and \(10^{-10451}\) at the three couplings. The same check says that requiring the head itself to satisfy \(|\beta_p| \le 0.816\) puts the entire weak-to-strong crossover inside the entrance. It is not a lemma one proves after the renormalization group has finished.

**The release step does not start in the middle.** `library/gap-weak-step-fable-check-grok.md` checks the negative result on the release’s step form: no such step exists for the range parameter \(R \le 2^{28}\); the locality clause forces \(x > 2^{8089}\) at the release margins; with the margins removed, the fifth-term bound still forces \(x > 2^{2881}\) under the stated constraints on \(L\), \(E\) and \(\delta_1\). A corrected intermediate still gives \(x > 2^{3457}\).

These four facts are the shape of the problem as of 7 December 2026. Existence of some continuum limit points of gauge-invariant lattice observables, at a cold scale, with an extensive free-energy bound, is the half the release is being used for. The gap, clustering strong enough to kill extra states, and uniqueness of the vacuum are one finite-volume statement on the calibrated trajectory. Full \(O(4)\) is a further clause. The complete account, as the lane’s own `GOAL.md` quotes it, does not assert clustering, vacuum uniqueness, or \(O(4)\). The far-sphere flux hypothesis that was supposed to give \(O(4)\) is described there as derived nowhere in that book.

### What the finite-volume statement actually says

The live attack in December 2026 is a smallness statement for the pressure defect \(\Phi_2\) at one fixed physical side, on infinitely many cutoffs. Call that statement \(E(r)\), in the sense of `library/cmteq-low-energy-complement.md`: \(\Phi_2 \le 1/100\) on the aligned boxes of side proportional to a fixed \(r\), along the late tail.

Two regimes have to be kept apart.

At a side fixed in the release’s unit, the theory is cold. Row 2336 argues, from the floor \(x \ge 2^{1600}\), the one-loop running, and the small-volume spectrum in van Baal’s review, that \(E(r)\) fails at the dyadic side \(s = 2\): electric flux is almost free and \(\Phi_2\) is of order ten, against a budget of \(1/100\). The proviso is explicit in that note. The anchor \(r_0\) depends on non-explicit constants, and the rejection is argued, not kernel-checked. A different cold regime is proved: row 2339 shows \(\Phi_2(n;\beta) \to \infty\) for bare Wilson \(\mathrm{SU}(2)\) along \(\beta \ge n^{32}\). I treat the cold-side failure as the expected direction, solid where it is proved and provisional where it uses the one-loop guide.

Past the confinement crossover the same \(E(r)\) is a confinement statement plus a neutral gap, at a coupling of order one, uniform in the mesh. Row 2336 proves a necessary condition for the electric half: the seven ’t Hooft ratios of ordinary Wilson integrals obey

\[
\sum_{v \ne 0}\bigl(1 - Z^v/Z\bigr) \le 1/100
\]

on the cube, if \(E(r)\) holds. The integer steps of that comparison are in Lean. The neutral half is not detected by those ratios. A single slow neutral state changes \(\Phi_2\) by \(O(1)\), and the proved volume bound has an extensive error, so the bound cannot see it.

\(O(4)\), factorial growth, and reflection positivity are not separate research problems beside this. Reflection positivity is the Wilson action’s. Growth of the cold-scale free energy is the anchor. Factorial growth of Schwinger functions, if the release’s fixed-observable theorem is used, has to be cited with the hypotheses the consumer actually instantiates. \(O(4)\) is the statement that hypercubic breaking is irrelevant once one normalized contraction exists. Until that contraction exists, a separate \(O(4)\) workstream has nothing to feed on.

### The immediate theorem

**Theorem T, revised.** For Wilson \(\mathrm{SU}(2)\) on the calibrated trajectory, there is one finite physical side \(r\), large enough that the running coupling at scale \(r\) is of order one, such that the ’t Hooft ratios and the neutral transfer ratio on the tori of side \(r\) obey a mesh-uniform bound strong enough to feed `MNeutralAll` or a proved substitute. The Lean implication then gives \(0 < m < \infty\) in physical units for the reconstructed theory, after the open offset-transport clause is either proved or removed from the citation.

The upper bound \(m < \infty\) is a non-zero connected correlation at distances short compared with \(r\), in the window the cold anchor already describes. It is part of T. It is the easy half only after someone writes the correlation and the distance. A short-distance stress-tensor asymptotic, by itself, does not force \(m\) to be finite. The anchor’s own check says the extensive bound does not force it either.

Every lemma is written so that a compact simple group enters through dimension, Casimir and structure constants. \(\mathrm{SU}(2)\) is the arithmetic.

## 2. Where the difficulty lies

Phase A located the difficulty in the crossover: asymptotic freedom on one side, the Osterwalder–Seiler disk on the other, and a finite matching in one norm. That location is right. The record gives the distance.

| End | What is proved | Constant on file |
|---|---|---|
| Weak coupling, pressure | Extensive bound \(\Phi_2 \le S_0 n^4\) on the release trajectory, checked | Unit-mesh inverse coupling \(x \ge 2^{1600}\) |
| Weak coupling, one step | The release step form does not apply below an enormous coupling, checked | \(x > 2^{8089}\) at the printed margins; \(x > 2^{2881}\) with those margins removed |
| Strong coupling | Kotecký–Preiss for a Wilson head plus a tiny local remainder | \(\|\beta\| \le 7/10\), and \(\le 4/5\) in a narrower class; cell tolerance \(\le 10^{-137}\) |
| Composition | The entrance to that class requires the head to be fundamental Wilson at \(\|\beta\| \le 0.816\) | The check calls this entrance the whole crossover |

A block step whose error is summable over \(n \sim \beta\) steps can tolerate \(n = 2^{1600}\) if each error is summable, for example \(O(1/j^2)\). The count of steps is not the obstruction. The obstruction is that the step we have is false as a statement below those floors, and the landing pad we have rejects every output that is not already deep in strong coupling. There is no interval of couplings in which both theorems are known.

The same notes explain why the obvious repairs die.

**An extensive free energy cannot certify a gap.** One slow state moves \(\Phi_2\) by \(O(1)\). The error term on file is extensive in the side. Any future bound with an extensive remainder is blind to \(E(r)\), to `MNeutralAll`, and to `(PUR-io)`. The object has to be a ratio: \(Z^v/Z\), or \(Z_+(2u)/Z_+(u)^2\), or a connected correlator normalized by the vacuum.

**A supremum over backgrounds, pins, or plaquette couplings is a false theorem.** The lane has checked counterexamples: a uniform tilt (Theorem D2), a uniform mixture of plaquette couplings (Lemma SHEET), and a background-uniform rate for the frameless layer (method 36, all 14 statements held under check). At large coupling the worst background orders the layer. A proof has to be an expectation in the Wilson measure.

**An absolute value taken before the signs cancel is a false estimate.** Row 1127 proves that one crosscap carries a negative twist weight, and that at \(\beta \in [2.3, 2.6]\) a single observation has negative mass of order \(\exp(c n^4)\) against the full partition function. A polymer or vortex sum that groups by support and then takes absolute values pays a volume-exponential cost. Transfer-positivity bounds and cancellations performed first sit outside that obstruction. Character expansions at large \(\beta\) sit inside it.

**A step with no four-dimensional, nonabelian input is the wrong theorem.** Weak four-dimensional compact \(U(1)\) is massless (Guth; Fröhlich–Spencer). Five-dimensional \(\mathrm{SU}(2)\) at weak coupling is the other foil the lane uses. The lead note on the gap part adds a third: a step that does not use the dimension or the gauge group would also prove the open two-dimensional \(O(N)\) gap. Gross–Neveu remains the right place to debug notation. It is no longer evidence that a gauge step works.

**There is no small parameter at the place the mass is generated.** For \(\mathrm{SU}(2)\) in the Wilson normalization the lane uses, the inverse coupling moves by \(11/(3\pi^2) \approx 0.372\) per \(e\)-folding of the scale. The correlation length in lattice units is of order \(\exp(2.69\,\beta)\) up to powers. At the couplings where the strong-coupling expansion is a theorem, that length is a small number of spacings. At \(\beta\) of order a few it is already far past enumeration, and still far below \(2^{1600}\). The last stretch is order-one coupling on a box whose side is the correlation length. Asymptotic freedom describes the outside of that box. It does not describe the inside.

Row 2336 states the same point from the other direction. Every Wilson estimate on file is either an inverse coupling at least \(2^{1600}\), or a convergent expansion at small \(\beta\). Between them, no tool on file controls the measure. I agree. That interval is the problem, and it is not a bookkeeping interval.

### What this does to the Phase A route

The block-step lemma in Phase A asked for a map \((\beta, V) \mapsto (\beta', V')\) that decreases \(\beta\) by a definite amount and contracts \(V\) in the norm the cluster expansion accepts. The record is a measurement of that lemma against the two norms that were actually built.

The weak-coupling output is a background-field action at \(x \ge 2^{1600}\), plus an extensive pressure bound. The strong-coupling input is a fundamental Wilson head at \(\beta \le 0.816\), plus a remainder below \(10^{-137}\). Those are not the same object. A matching lemma would have to change one into the other. No estimate that preserves the small-field expansion, or the character expansion, performs that change: each expansion has already been pushed to the edge of its hypothesis, and the edges do not meet.

Phase A’s kill criterion 1 (“the constants at the two ends do not meet”) has fired. The route that continues is a contraction that does not factor through either expansion.

### Where the difficulty is not

Gauge fixing and Gribov copies are properties of a random connection. The statements above are about gauge-invariant integrals. The Wilson measure does not need a gauge fix. A gauge fix inside a block is a technical device, and a bound that blows up with the gauge parameter is not a bound on the ratio.

Reflection positivity should stay a constraint on the regularization. The Wilson action has it. A cutoff that drops it, in order to look like a continuum Polchinski equation, has to rebuild the Hamiltonian. The lane’s conditional theorem uses the transfer matrix. I would keep it.

The dilute instanton gas is the wrong expansion at the scale \(r \sim \xi\). The semiclassical weight is not small there, by the definition of that scale. Row 1127 is the lattice form of the same fact: the defects that would have to produce the mass are not a convergent positive gas.

## 3. The route I would take

### Main line: one normalized ratio, at every coupling above a human threshold

The lemma the proof reduces to is the following.

**Ratio step.** There exist a finite \(\beta_\sharp\) and a function \(\rho(\beta) \in (0,1)\) such that for every \(\beta \ge \beta_\sharp\), every volume, and every non-zero twist \(v \in (\mathbb{Z}/2)^3\),

\[
\frac{Z^v(\beta)}{Z(\beta)} \le 1 - \rho(\beta)
\]

on the symmetric torus of side comparable to \(\exp(2.69\,\beta)\), or a weaker mesh-uniform substitute that is still strong enough for the electric half of `MNeutralAll` after one blocking. The inequality is an expectation in the Wilson measure. It is false for Villain \(U(1)\) in four dimensions at large \(\beta\), by Guth’s perimeter law. The same written argument, with the dimension changed to five and the group left as \(\mathrm{SU}(2)\), fails at a named step.

If this holds, the electric half of the seed is a theorem along the trajectory: the running coupling reaches \(\beta_\sharp\) after finitely many \(e\)-foldings past the cold unit, and the ratio is already bounded on that side. The neutral half is a second lemma of the same shape, on the centre-neutral transfer ratio \(Z_+(2u)/Z_+(u)^2\), and it cannot be deduced from the twist ratios. Row 2336 records a two-state spectator that the twists miss. I would not pretend the electric half is the gap. I would prove it first because it is a ratio of two ordinary integrals, it is necessary, and the neutral half has no such form on file.

The step has to be non-perturbative in the coupling. There is no small \(g\) in the statement. The small quantities available are the scale factor of one blocking, used only on irrelevant directions, and the rarity of bad regions under the Wilson measure, converted by a chessboard estimate into a volume factor. A supremum over regions is the estimate the counterexamples killed. A probability under the measure is the estimate those counterexamples do not touch.

Concretely, the argument I would try to write, and would abandon at the first kill test below, is a large-field / good-field split at order-one \(\beta\):

- The good set is defined by a gauge-invariant local event whose probability tends to one fast enough that the bad set’s contribution to \(Z^v/Z\) is below the budget. Chessboard estimates apply at every \(\beta\). They give the volume factor. They do not give the decay. They are only the price of the bad set.
- On the good set the blocked plaquette weight is bounded below in total variation by a Wilson weight at some \(\beta_{\mathrm{out}} \le \beta_\sharp\), plus a remainder the strong-coupling class can absorb. This is where \(\mathrm{SU}(2)\) has to be used in a way \(U(1)\) cannot copy. A bound that is true for both groups at the same \(\beta\) is a bound on the wrong theory.
- The comparison of \(Z\) and \(Z^v\) is performed before any absolute value. A crosscap sign is kept until it has cancelled or been paired.

I do not claim this split is true. I claim it is the shape that survives the kills on file, and that a proof attempt can be refuted by those kills on the day it is written.

### What I would stop calling the main line

**Continuing the Sussman–Alpoge induction below its floor.** The step form has been checked to require \(x > 2^{2881}\) with the margins stripped. A new small-field expansion of the same type will meet the same large-field entropy unless the large-field estimate is a different theorem. Writing more of Balaban’s series does not produce that theorem. The series remains the reference for the cold-scale anchor, which is already checked far enough to be cited.

**Pushing the Kotecký–Preiss radius from \(0.8\) toward \(2^{1600}\).** The radius of a character expansion is finite. A human improvement, from \(0.8\) to a modestly larger explicit constant, is a useful computation and does not meet the weak-coupling floor. The tolerance \(10^{-137}\) has to be rebuilt with the ratio step, not fed by it. I would keep the existing pad as the definition of “strong coupling” for kill tests. I would not staff a project whose success condition is a landing at \(\beta = 10^6\).

**Pressure doubling, collar budgets, and complete cuts at a cold side.** Rows 2326 through 2338 reduce these to the same unpaid covariance at physical separation, or they fail in a gapped comparison theory, or the flat subtraction of the periodic pressure is valid and leaves the gap untouched. Row 2336 argues that at \(s = 2\) the target is false. Further formulations of \(\Phi_2 \le 1/100\) on a side with inverse coupling \(2^{1600}\) are attempts to prove a false statement.

**A hierarchical scalar, or a rewrite of Gross–Neveu, as evidence.** I would still rewrite one marginally asymptotically free gap, once, in the notation of the ratio step, so the team can see a contraction that closes. Success there licenses nothing about \(\mathrm{SU}(2)_4\). The lead’s filter is the right one: name the four-dimensional or gauge input, or the step is not a step for this problem.

### The upper bound, as a cited input

\(m < \infty\) needs one connected correlator that stays non-zero at a physical distance inside the cold window, uniformly in the cutoff. The anchor gives the window and an extensive bound. It does not give the correlator. The release is the place to read it, against the same calibration the anchor uses. If the hypotheses match, cite it. If they do not, the missing statement is a weak-coupling computation with \(x \ge 2^{1600}\), which is the regime the release was built for. It is a finite job beside the ratio step. It is not a second crossover.

### \(O(4)\) and the rest of Osterwalder–Schrader

Once the ratio step gives exponential clustering in the hypercubic theory, rotational invariance is the irrelevance of the hypercubic breaking, in the same normalized norm. I would write that corollary after the ratio step, and not before. Reconstruction from a reflection-positive, clustered family is classical and is already the skeleton of the gap chain. The open offset transport in `RECEIPT-purio.md` is a finite obligation on that skeleton. It should be closed or the theorem should be stated only on the record subsequence. It should not be rediscovered in a later paper.

### Side bets I would not open

Phase A gave a fixed period to a search for an exact convex dual in the sense of Brydges–Federbush. The lane has since run vortex containers, character gases, Tomboulis-type decimations, and absolute surface sums. The positive gas is the strong-coupling expansion. The absolute surface sum is killed by row 1127. No exact convex dual is on file. I would not staff another search. A dual found by someone, with a convex potential and an activity that is small at order-one coupling, would replace the main line. I would not go looking.

Stochastic quantization, large \(N\), a Knabe bound on blocks smaller than the correlation length, and a differential inequality for \(m(\beta)\) were set aside in Phase A. The record has not made any of them into a selective estimate. They stay set aside. A Langevin gap is a statement about the regularization until an inequality converts it into the transfer-matrix gap.

## 4. First concrete steps

Each step has a written output and a kill test. The order is the order in which a failure is cheap.

**Step 0. The contract, one page, with the constants.** State Theorem T as an implication from the ratio step to the Clay conclusion, naming `MNeutralAll`, the record-cutoff theorem, and the open offset transport as three different sentences. On the same page write the false sentence “\(\Phi_2 \le 1/100\) at inverse coupling \(2^{1600}\)” and the composition inequality

\[
\text{weak-coupling floor } 2^{2881} \qquad\text{versus}\qquad \text{strong-coupling head } 0.816,
\]

with the cell tolerance \(10^{-137}\). Every later lemma either beats that inequality in a named norm or does not claim to compose the two expansions. This is a few days. It replaces Phase A’s Step 0, which had the right quantifiers and the wrong composition.

**Step 1. Fence the reduction.** One person writes the chain from the finite-volume ratio to \(m\), in the order of `lean/gapchain/`, and marks each arrow as kernel-checked, hand-proved, or open. The open arrow on file is the transport across a positive cutoff offset, and the mismatch row 1643 records between `(PUR-io)` and `wilson_theoremS`. The output is a citation rule: which hypothesis a later paper may assume. No new estimate. If this page cannot be written, the lane does not yet know what a proof of the seed would buy, and the ratio step waits.

**Step 2. The electric ratio at one order-one coupling, as a statement with foils.** Write the twist inequality of Step 0 at a single \(\beta\) in a compact interval of order one, on one sequence of symmetric tori, with the \(U(1)\) and five-dimensional foils on the page. Prove it or refute the first method that respects row 1127 and the ban on background-uniform bounds. The first method I would spend a real attempt on is the good-set split in section 3. A second model gets the statement and the foils, not the proof. Lean is for the combinatorial identities and for any finite bound whose rounding is checked. Lean is not for a search.

**Step 3. The neutral ratio, only after Step 2 has a method that is still alive.** The neutral statement is the centre-neutral doubling ratio on the same tori. Any proof that ignores the two-state spectator of row 2336 is incomplete. If Step 2 dies, Step 3 is not a rescue; it is the same estimate with fewer identities.

**Step 4. Mesh uniformity and the trajectory.** Carry the single-coupling bound up in \(\beta\) by one blocking whose output norm is the input norm, or show that the single-coupling bound plus the cold anchor already give the continuum gap. The second alternative is the one the anchor’s check says is open: a fixed further physical side, on infinitely many cutoffs. It is legal only if the side is past the crossover. A carry that multiplies the error by \(1+\delta\) at each \(e\)-folding, over a range \(\Delta x \ge 2^{1600}\), is the killed induction and stops on the day the factor appears.

**Step 5. The upper bound and \(O(4)\), as corollaries with citations.** Read the short-distance correlator off the release at the anchor’s calibration. Write the hypercubic-irrelevance corollary in the norm Step 4 used. These are papers only if Step 4 has closed.

I would not open the Balaban series as a reading project beside Steps 0–2. The lane has already ported the pieces the anchor uses. The series is the source of the cold theorem. It is not the source of the ratio.

### People, machines, Lean

The lane’s rule is the right one. Two models, different providers, the same statement, the second proof written without the first. A third model’s only job is the \(U(1)\) foil, the five-dimensional foil, and the composition inequality of Step 0. Exact integer or rational checks go through the Lean kernel, with the trusted base stated. Floating point is a way to kill a claim. It is not a step. Monte Carlo is not a step.

A unit of work is a lemma the second model can re-prove from the statement, or a kill with a counterexample the second model can check. A manuscript that repeats \(E(r)\) in new notation is not a unit of work. The lane has already adopted that standard. I would keep it.

## 5. How we would know early that a route is wrong

Several of Phase A’s tests have already fired. They stay in force. The new ones come from the kills on file.

1. **Composition.** A proposed step that is valid only for \(x > 2^{2881}\), or whose output is a small-field action rather than a ratio bounded at \(\beta \le \beta_\sharp\), does not meet the pad. Stop that step. Do not improve its constants.

2. **Extensive remainder.** If the error after the estimate is \(C(\log x)\, n^4\), or any extensive quantity, the estimate cannot see one slow state. Stop.

3. **Cold side.** A sufficient condition for the gap that fails when the inverse coupling at the box is \(2^{1600}\) is a sufficient condition for a false statement, if the argued small-volume rejection holds up. Even before that rejection is promoted from argued to proved, a program whose only tractable side is the cold side is aimed at the wrong regime. Row 2339 is the proved special case \(\beta \ge n^{32}\).

4. **Uniformity over the wrong variables.** A hypothesis quantified over all backgrounds, all pins, or all plaquette-coupling fields is dead on the examples already checked. Do not reopen it.

5. **Absolute values first.** A vortex, character, or surface sum that takes absolute values of twist-odd weights, and then hopes for a cancellation in the sum, contradicts row 1127 at \(\beta \in [2.3, 2.6]\). Stop.

6. **The foils.** A lemma true for Villain \(U(1)_4\) at large \(\beta\), or whose every step is valid in five-dimensional \(\mathrm{SU}(2)\), or which nowhere uses the dimension or the nonabelian group, is not a lemma toward this gap. This is checked on the day the lemma is stated.

7. **Equivalence.** A restatement of `MNeutralAll`, of `(PUR-io)`, or of \(E(r)\) is not progress. The electric twist bound is progress only because it is strictly weaker than the full seed and still necessary. If a proposed “weaker” bound implies the seed by an identity, it is the seed.

8. **The two-state spectator.** A neutral-sector argument that a product of the vacuum with an extra neutral two-state system also satisfies is not a bound on the neutral ratio.

9. **Volume.** A rate \(\exp(-L)\) on a torus of side \(L\), or a constant that grows as a positive power of the volume, does not pass to infinite volume.

10. **Gauge-fixing parameter.** A constant that blows up as the gauge fix is removed is a bound on a gauge artifact.

11. **Wrong gap.** A lattice gap bounded below independently of \(\beta\), for all large \(\beta\), says the continuum theory does not propagate. The ratio \(\rho(\beta)\) has to be allowed to be as small as \(\exp(-C\beta)\). An estimate that produces only a \(\beta\)-independent lattice gap has proved the wrong theorem.

12. **Langevin.** A spectral gap for the stochastic generator is a different operator. It counts after an inequality that returns the transfer-matrix gap, and not before.

A route that dies at the good-set split in Step 2, with the foil named, has died in the right place. A route that dies because it restated \(E(r)\) has not started.

## 6. What this team should not spend effort on

**More of the cold renormalization group, aimed at the gap.** The anchor is checked. The step form is checked to stop above \(2^{2881}\). Further ports of Balaban, further pressure identities at the unit scale, and further subtractions of the periodic free energy do not move the ratio. The ultraviolet construction is cited, not rebuilt.

**A separate attack on \(O(4)\), on factorial growth, or on Osterwalder–Schrader reconstruction.** They are corollaries or they are already the skeleton of the gap chain. The one piece of that skeleton still open as a citation problem is the offset transport. That is Step 1. It is not a program.

**Pushing either expansion toward the other.** Improving \(2^{1600}\) to \(2^{1000}\), or \(0.816\) to \(2\), does not compose. A computation that produces an explicit strong-coupling constant is worth doing only as a kill tool for the ratio step, so the output of a good-set estimate has a number to miss.

**Confinement as an area law, an isolated glueball, \(\theta\), and fermions.** The twist ratio at one finite side is a confinement fact of a weak kind. The area law in the continuum is a different theorem, and row 2336 already notes that a twist bound competes with perimeter renormalization before it becomes an area law. I would not spend the next attempt on the area law.

**Instanton liquids, resurgence, and absolute vortex gases.** Killed by the dilute test and by row 1127.

**Supersymmetric deformations, AdS/CFT, the numerical bootstrap, and Monte Carlo as evidence.** The lattice measurements are why the statement is believed. They are not a step. A localized supersymmetric quantity that survives a decoupling limit to pure Yang–Mills and bounds the flat-space gap would be a different theorem. Nothing on file is that quantity.

**New axiom systems, and formalizing Balaban in Lean.** Formalize the contract, the citation rule of Step 1, and a ratio lemma after it is stable. A formalization of the cold expansion does not move the crossover.

**Another committee pass over \(E(r)\) at a side chosen in the release’s unit.** The December rounds kept returning the same unpaid covariance. The owner’s pause, recorded at row 2340, matches the mathematics: a new formulation at the cold side is not a new mechanism. A mechanism earns a run by naming the Wilson expectation it bounds, the foil it fails, and the kill on this list it does not hit.

**Three-dimensional Yang–Mills as the main intermediate theorem, large \(N\), and a search for an exact solution of pure \(\mathrm{SU}(2)_4\).** Unchanged from Phase A. Three-dimensional power counting does not port. Large \(N\) with an error uniform down to \(N = 2\) is a harder theorem. Nothing in the problem suggests an exact solution, and adding supersymmetry removes the gap.

**Gross–Neveu, the hierarchical scalar model, and the two-dimensional \(O(N)\) gap, as substitutes.** They are open problems of the same logical shape only when the gauge input is deleted. Deleting it is the failure mode. One rewrite, as notation, is enough.

## 7. What I would regard as progress

Progress is one of these, in writing, checked by a second model:

- the citation page of Step 1, with the kernel-checked arrows and the open arrow separated;
- a proved electric twist bound at one order-one \(\beta\), with the \(U(1)\) foil failing at a named step;
- a killed good-set split, with the killed hypothesis written so that the next split cannot repeat it;
- a mesh-uniform carry of that bound up to the cold trajectory, or a disproof of the carry in a named norm.

A note that reproves \(\Phi_2 \le S_0 n^4\), or that restates \(E(r)\), is not on this list. The lane has those.

If the good-set split fails in every form that stays an expectation, keeps the signs, and fails for \(U(1)\), the honest output is that this route is wrong, together with the killed hypotheses. The two expansions on file will not replace it. I would not go back to them.

## Sources in the record I used

I read `GOAL.md`, the standing sections of `FINISH.md`, the queue rows that fix the current constants, `parts/gap.md` through the route registry and the method list, `lean/gapchain/RECEIPT.md`, `RECEIPT-final.md`, `RECEIPT-purio.md`, `library/cmtek-checkuvanchor-astra62.md`, `library/cmteq-low-energy-complement.md`, `library/gap-weak-step-fable-check-grok.md`, and `library/gap-effkp-check-opus.md`, plus the result lines of the Kotecký–Preiss note and of rows 2336–2340. I used `library/open-registry.md` only as a snapshot synced at row 391; it is not the live gap status.

`~/Projects/Physics/AGENTS.md` points at the qubit-lattice rules on `origin/ai/execution` and at science status on `origin/main`. This lane’s target is the Clay statement, and the notes above are the record of that attack. I did not re-audit the axiom ledger, and I did not treat it as an input to Theorem T.

Phase A’s public sources remain the problem statement, Osterwalder–Seiler, Balaban, the Gross–Neveu proofs, Guth, and Fröhlich–Spencer. The 30 November 2026 status note is superseded, for this team, by the receipts above. The release is a source of cited theorems with the scopes those receipts state. It is not a proof of the gap.
