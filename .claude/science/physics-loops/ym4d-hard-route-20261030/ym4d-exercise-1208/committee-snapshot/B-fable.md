# Phase B answer (Fable)

Date: 2026-12-05. Model: Fable 5.2, max effort. Status: FINAL for Phase B.

Labels used below.

- **CITED**: the record says it. I name the row or file and who checked it.
- **ARGUED**: my own reasoning in this session. Nobody has checked it.
- **GUESSED**: my conjecture.

## 0. Summary

1. Per the record, other people built the existence layer in Lean: OpenAI, and Ethan Sussman and Levent Alpoge with Claude and Codex, both building on Tadeusz Balaban's work, as the record describes them. Our own Lean consumer turns one lattice statement into the SU(2) mass gap. So for us the whole problem is one statement about the Wilson measure at very weak bare coupling: (PUR-io), or its split form P4 + M4 + M2b.
2. That statement is a **lower bound on fluctuations** at every scale up to the physical scale. Expansions prove upper bounds on fluctuations around a known measure. This is why no expansion reaches it. The natural tools are one-sided: trial maps, integration by parts, Cauchy-Schwarz.
3. The posted 2D O(N) proofs are the only crossing of this crux that I found in the record for a model of fixed small rank. Their engine is a one-sided induction on a stiffness. It has five parts: a start, a closed class, a long step, a short step and an exit. In 2D the crossover is the easy part.
4. I now put the essential difficulty in a **missing object**, not in a missing estimate inside a window of three octaves. The object is a closed family of stiffness forms for the actual Wilson measure (averaged over the field, not uniform over boundary data), in which the mass-like cost of a twist cancels exactly.
5. Routes. R1: build that engine in the 2D order, and start at weak coupling, where the truth is computable. R2: use 3D SU(2) as the place where closure and exit can fail fast, with no sharp constant in the way. R3: check the 2D engine we copy, and redo its long step in averaged form. R4: keep the consumer, watch the two side inputs (M2b and the neutral exit), keep the engine free of the centre.
6. Stop: rows that move the bare-coupling strong endpoint, effective-action polymer rows, weak-floor rows inside the release's step form, statements uniform over backgrounds, reformulation rows, mechanism tests at $\beta = 2$ on one-site boxes, and kill rules that close a line after one trial field.
7. I do not have the closing idea. I say where I would look, in what order, and what counts as a result.

## 1. Provenance and limits

- Phase A: `~/ym4d-lead/committee/A-fable.md`. I wrote it without the record.
- I did **not** read the other members' answers (`A-opus.md`, `B-opus.md`, `codex-A/`, `codex-B/`). I want Phase C to be a real cross-review.
- I edited no repository. I committed, pushed and posted nothing. I wrote only this file.
- My knowledge ends in June 2026. The OpenAI existence result, the Sussman-Alpoge release, the 2D O(N) proofs and the Alpoge RH proof are later. I cannot confirm them from memory. Below they are record claims.
- Earlier Fable runs wrote rows 697, 1011, 2033, 2142, 2192 and 2195. My agreement with those rows is not independent evidence.

Read in full: `GOAL.md`; `library/gap-purity-crux-card.md`; `library/gap-direction-1201-fable.md`; `library/gap-h1w-var-astra62.md` (row 2090); the committee charter and log.

Read in part: `FINISH.md` (rules; rows 1006-1016, 1440-1469 headers, 1776, 1831, 1846-1847, 2076-2091 in part, 2131, 2138-2148, 2189-2197; most of rows 280-2075 unread); `parts/gap.md`; `library/gap-crux-restate.md` (lines 1-130); `library/prior/gap-o4-pinned-cell-read-opus.md` (lines 25-423); `library/gap-pinned-cell-gauge-max.md` (lines 102-599); `library/gap-band-ledger-opus.md` (lines 1-130); `lean/gapchain/RECEIPT-offset.md`; `library/gap-p4-band-carbon.md` (row 2078: sections 3, 4, 5.2, 6.1-6.3); `library/gap-next-neon.md` (section 2); verdict lines of `library/gap-p4-1w-carbon-check-astra62.md` (row 2091).

Not read: the 2D papers themselves; the Sussman-Alpoge account and Lean release; Balaban's papers on file; row 1007's reading of Ding, Huang and Yang; the notes behind rows 2141-2148; `~/Projects/Physics` beyond its entry files. Memory notes served as pointers only.

## 2. What the record changed in my Phase A answer

| Phase A | After the record |
|---|---|
| Three layers: ultraviolet, infrared, composition. Do the ultraviolet package ourselves (my Route 1). | CITED: the ultraviolet layer exists in Lean from others. The lead replayed the Sussman-Alpoge release in the kernel (row 1455). Our rule is to port it. My Route 1 is no longer our work. |
| Clay = (U') + (I'), and (I') needs no sharp scaling. | Wrong as stated for the routes on file. (PUR-io) needs the sharp exponent up to a constant. The split form needs a rate above $2/3$ of one loop, and a second open input (M2b). See 3.2. |
| The difficulty is a crossover window of about three octaves. | The stretch with no rigorous control runs from the release floor $y_F > 2^{2800}$ down to order one. That is about $2^{2802}$ doublings. Most of it is weak coupling. See 3.3. In 2D the crossover itself was the easy part. |
| Find a property P: stable, implies clustering, one-sided, false for U(1), reachable. | CITED: P exists and is Lean-checked: the seed of Theorems D and S (row 697; checked by Opus, row 698, and Astra, row 699), and (PUR-io) with its consumer. Only "reachable" is open. |
| Candidate 2b: asymptotic freedom as an inequality. | CITED: this is the mechanism of the posted 2D proofs. Its gauge port fails for a located reason (row 1011, checked rows 1014 and 1020). I keep 2b and change the order of work. |
| Candidate 2a: curvature (Bakry-Emery). | CITED: closed. The curvature is $1 - 8\beta_W$, negative above $1/8$ (rows 812/815; kill list under rule 13). |
| Candidate 2c: centre flux. | CITED: it is the exit of the engine on file (flux sectors in Theorems D, S). It is not a way to reach the seed. It also cannot be the general mechanism: $G_2$, $F_4$, $E_8$ have no centre. |
| Rungs: hierarchical model, 2D O(4), 3D SU(2). | Hierarchical: retired by the record as group-blind. 2D O(4): posted proofs exist. 3D SU(2): still the right rung; row 1078 found no supplier for it. |
| My early-kill tests (must-fail twins, equivalence test, overlap test). | The record has sharper forms. Its danger is now the opposite one: over-constraint. See section 9. |

## 3. The true shape

### 3.1 What exists

- CITED. OpenAI's Lean theorem `YangMills.jointExistence` gives the Wightman axioms for a selected phase, for every simple compact group, along a subsequence of volumes. It has no mass gap and no unique infinite-volume limit.
- CITED. The Sussman-Alpoge Lean release gives a subsequential 4D SU(2) Wilson continuum limit. Its moments are a mixture of components with the full OS axioms, O(4) invariance and clustering without a rate.
- CITED. Our consumer `GapChain.Offset.su2_fixed_observable_gap_of_infinite_passing` (author row 1679; reproduced by Opus, row 1691; axioms `propext`, `Classical.choice`, `Quot.sound`) takes (PUR-io) and returns, on the release's fixed-observable witnesses, OS axioms, Euclidean invariance, a non-Gaussian theory, a mass gap $(2/\ell)\log(2^{18}/5041)$ and a unique vacuum.
- CITED. The engine at fixed coupling: one small seed on one box gives a gap on all larger boxes (Theorems D and S, Lean `wilson_theoremS`).

So the ultraviolet layer and the composition layer exist, as far as the record can show. One input is missing.

### 3.2 The one open statement

**Form 1, (PUR-io)** (CITED, crux card). For one admissible $L$, calibrated $M$ and $g_0$, and one $\ell$ with $1024 \mid \ell$, infinitely many cutoffs $k$ pass. Cutoff $k$ passes when every periodic cube of side $\ell L^k$ has purity at least $457/625$ at time side/512, at the coupling $\beta_k$ of the calibrated trajectory.

In plain words (ARGUED): at coupling $\beta_k$ the correlation length is at most a fixed multiple of $L^k$ lattice units. Since $\beta_k/(k\log L) \to 11/(3\pi^2)$, this is asymptotic scaling with the sharp exponent, up to a constant factor, along a subsequence of couplings. Late cutoffs have $\beta_k > 2^{2800}$.

**Form 2, the split** (CITED: Carbon, row 2078, Theorem 5.2; rows 2090 and 2091 say row 2082 checked the start and the sewing identity). Three hypotheses give the same conclusion.

- P4: a stiffness falls by at least $(2/3+\eta_0)\,g_1\log L_{\rm step}$ per scale step, from the bare start down to a fixed level $h_{\rm exit}$. Here $g_1 = 11/(3\pi^2)$.
- M4: a stiffness below $h_{\rm exit}$ on a cube gives the seed.
- M2b: at a fixed physical box, the seed quantity moves by at most $C\,n_0^4 L^{-2K}$ per cutoff step.

All three are open. The number $2/3$ comes from M2b (ARGUED from the proof of Theorem 5.2): an engine slower than the true running by a factor $r$ reaches the seed on a box that grows like $L^{(r-1)K}$ in physical units, and $n_0^4 L^{-2K}$ kills that growth only if $r < 3/2$.

So my Phase A claim needs this correction. Either the engine is sharp up to a constant (Form 1), or it is sharp within a third and we also need an ultraviolet rate that the release does not state (Form 2).

### 3.3 Anatomy

Take the stiffness $y$ at scale $d$ as the coordinate. It starts at the bare $\beta$ and must reach order one.

| Stretch | Stiffness | What is needed | State |
|---|---|---|---|
| Start | $y = \beta$ at one lattice spacing | a trivial bound | CITED: $H_{1w}(a) \le \beta$ (Carbon, row 2078) |
| Weak ladder | from $\beta > 2^{2800}$ down to about $10$ | the one-loop decrement $0.2575$ per doubling, with a loss below a third of it, about $2^{2802}$ times | open; the truth is perturbative, the proof is not |
| Crossover | from about $10$ to order one | a fixed fractional gain per step; no sharp constant | open |
| Exit | order one or below | small stiffness gives the seed, neutral sector included | charged part CITED (rows 2072/2076); neutral part open |

Three remarks (ARGUED).

- The weak ladder is not a side issue. On the calibrated trajectory it is all but a bounded number of the steps that P4 asks for.
- Additive losses of order one per doubling are fatal on the weak ladder. They are harmless per **long** step, because a long step gains $g_1\log L$ with $\log L$ large. The 2D proof works this way: its long-step error is $C[\log B + (\log L)^2/v]$ against a gain $(\log L)/\pi$.
- The record's own rows agree: row 2192 says a construction at small $y$ "needs stiffness to relative precision ~1/y per step".
- In the 2D proof, as row 1009 restates it, the crossover is one short-step lemma with gain $c\min(v,1)$. The work sits in the class and in the long step. This is my reading of a reading.

### 3.4 Three points on the target

- **All groups.** Jaffe and Witten ask for every compact simple $G$. SU(2) first is right. But an engine that needs the centre cannot be the final one. Carbon's criterion K4 in row 2078 already asks for this. I would keep it as a hard requirement on R1.
- **Fixed observable.** The consumer gives the axioms for the Schwinger functions of one observable. The committee should decide once whether that meets the Jaffe-Witten wording, or whether a family of local gauge-invariant fields is needed. This does not change the crux.
- **Mixture.** The release gives a mixture of components. The gap consumer returns a unique vacuum. I did not check how the two fit.

## 4. Where the essential difficulty lies

### 4.1 The direction of the inequality

The gap needs disorder at the physical scale. Disorder is a lower bound on fluctuations: a twist of the boundary data must cost little. All constructive tools on file (cluster expansions, Balaban's method) bound fluctuations from above near a known measure. They stop where the coupling stops being small in their own sense.

The numbers show that the two families cannot meet (ARGUED from the ledger's figures). The release floor is $y_F > 2^{2800}$. The best strong endpoint is bare $\beta = 0.816$, and the ledger says that for effective actions "there is no proved strong endpoint at any y > 0". Between them lie about $2.69 \cdot 2^{2800}$ e-folds of scale. An effective floor of $y_F = 100$ would still leave about 270 e-folds.

Lower bounds on fluctuations have soft tools. A trial map or a trial vector field gives one. This is the Mermin-Wagner direction. The 2D proofs are a quantitative Mermin-Wagner argument with a non-abelian gain. The 4D problem is the same argument for vortices: the classical cost of a thick vortex is scale-invariant in 4D, and the non-abelian term must lower it by a logarithm.

### 4.2 Five requirements

| | 2D O(N), as read by Opus in rows 1007/1009/1010 (the notes say "Restated, not checked") | 4D SU(2) today |
|---|---|---|
| S1 start | stiffness $\le b$ for every pin | $H_{1w} \le \beta$ at thickness one, flat walls (row 2078). False for rough pins: growth like $b N_t^2$ (row 1011 B'; row 2078 Theorem 2.2) |
| S2 closed class | all pinned squares, all pins; closed under conditioning on rings | none known. Worst case over backgrounds is false (D2, SHEET, Method 36). An averaged class is not defined |
| S3 long step | $\mathrm{Var}\,J \ge (\log L)/\pi - C[\log B + (\log L)^2/v]$ | open. One trial, at thickness 1 to 2 and $\beta = 2$ (row 2090) |
| S4 short step | gain at least $c\min(v,1)$ | open |
| S5 exit | cheap rotations, disagreement percolation, FKG | charged part exists; neutral part open; row 2091 found the neutral exit claim of row 2083 equivalent to the seed |

In 2D all five hold because a rotation is an exact symmetry that acts on every pin. Lemma CEN2 (row 1011) states the gauge obstruction exactly: no Wilson gauge theory has a link twist that is an exact symmetry on every configuration and also has a bracket term. U(1) has the twist and no gain. SU(2) has the gain and no twist.

### 4.3 The frame and the mass-like cost

This is the technical core (ARGUED; the record has the pieces).

- The continuous twist of a gauge field is a constant abelian boundary field. It is a shift of the potential, not a symmetry. For the ramp $a = t\,H\,ds$ the second-order cost is $|d_A a|^2 = 1 + t^2\,|[A_\perp,H]|^2$. On rough fields $\beta\,E|[A_\perp,H]|^2$ is of order one. So the cost grows like the square of the thickness.
- The record sees this term three times: Carbon's $\Theta(b N_t^2)$ (row 2078, Theorem 2.2), the spatial cost $M = 2.71$ per site at $\beta = 2$ in row 2090, and item (N2) of row 1011.
- In perturbation theory the variance of the current cancels it. Carbon's Theorem 4.2(1) has the Gaussian mechanism: a shift of the momentum label. The cancellation is exact, by gauge covariance. An estimate cannot replace it: a residual mass $m^2$ costs $m^2 R^2$ on a region of size $R$.
- A fixed colour direction cannot give the cancellation. Any map "gauge rotation plus abelian shift along a fixed $H$" keeps a mass-like cost of order $f^2R^2$ per unit volume for field $f$ on a region of size $R$. Stokes' theorem forbids a bounded potential for a constant field.
- So the trial map must carry the fine fluctuations along with a local frame, scale by scale. With frames at scales $\ell_k$ the residual is of order $f^2$ per scale. Summed over scales this is a logarithm with the **screening** sign. It is the orbital part of the one-loop coefficient. The gain is the spin (bracket) part. Row 1011 (N3) records the split $11/3 = 4 - 1/3$.
- This split gives a budget. Suppose we prove a fraction $p$ of the spin gain and $q$ times the orbital loss. P4 then needs $12p - q > 22/3$. With $p = 1$ the frame may lose a factor $4.6$ in the orbital term. With $p = 0.8$ it may lose $2.2$. The frame construction can be lossy. The spin part must be at least 70 percent sharp.

### 4.4 The sewing identity carries no recursion

ARGUED from row 2078, section 3.2. The identity $H_{1w}(Ld) = \frac{Ld}{nA}\,E_P[u_d(z)]$ is the law of total variance for the wall score, with conditional mean zero on every cut slice (Theorem 3.2(1)). It does not relate the stiffness at thickness $Ld$ to the stiffness $u_d(\mathbf 1)$ at thickness $d$. The band lemma (6.1) is the step itself, written out. Carbon's audit calls it an engine target, and I agree.

So the one-wall line has a start, a consumer bridge and exact bookkeeping. It has no step mechanism. Row 2090 was the only attempt at a mechanism.

### 4.5 Nothing on file uses dimension four

CITED: Proposition NEG (row 1386) says every proved statement on file with order-one content is lattice-local, an identity or a negative, and holds in 5D. The first lemma that is false in 5D and false for U(1) will be a long step with the gain $g_1\log L$. No such lemma is proved at any scale ratio.

### 4.6 The exit

- CITED: a product with a massless neutral factor has the same stiffness and no gap (wall S2). The neutral sector with vacuum subtraction has stopped four lines (row 2100's text).
- ARGUED: 3D U(1) is a second twin for the exit. Its twist stiffness is small at scales between $\beta$ and $e^{c\beta}$, and its photon is still free there. An exit proof must fail for it at those scales.
- ARGUED: the stiffness and the centre twist are two samples of one function. Let $c_0$ be the least positive number with $\exp(c_0H) = -1$. A winding gauge rotation of the wall shows that the wall partition function $Z(\theta)$ has period $2c_0/n$, and that a shift by $c_0/n$ is the centre twist of the slab. So $H_{1w}$ is the curvature of $W = -\log Z$ at $0$, and the slab twist free energy is $W(c_0/n) - W(0)$. A curvature bound $v$ along the flat family gives a twist free energy at most $v c_0^2/2$ on a cube. The flat family has one parameter and flat walls; it is not a worst case over pins.

## 5. Routes

Ranking and share of effort: R1 about 55 percent, R2 about 20, R3 about 15, R4 and one free slot about 10. I keep SU(2) as the first target.

### R1 (main). Build the stiffness engine in the 2D order, and start at weak coupling

**Why this route.** It is the only architecture with a posted crossing of the same crux. Its inputs are one-sided. Its parts can be proved and checked one at a time. The record already holds several parts:

- the start and the consumer bridge (Carbon, row 2078);
- the variational inequality (V): for every vector field $V$ on the interior links, $H_{1w} \le \frac{d}{|\Sigma|}\big(E[-\partial_\theta^2 A] - 2E[V(\partial_\theta A)] + E[(\mathrm{div}_\mu V)^2]\big)$ (Neon, row 2085);
- the one-loop slope $g_1\log L$ with no wall loss (Carbon, row 2078, Theorem 4.1);
- energy bounds of Gaussian-domination type on even periodic tori (row 1949, checked by Astra, row 1954, as cited in row 2090).

**What I would change.** The record tested the step mechanism once: thickness 1 to 2, $\beta = 2$, a ramp and two local fields (Astra, row 2090). Then rule 13 (c) ended the line. I read that test differently (ARGUED).

- The Monte Carlo guide in the same row gives a positive decrement on the $4^3$ torus at all four couplings: 0.297, 0.444, 0.346, 0.324 at $\beta = 1, 2, 4, 8$. All four lie above the benchmark 0.1717. The first three clear it by three standard errors; at $\beta = 8$ the row calls the size test inconclusive. The named inequality looks true. The row itself says it is "neither proved nor refuted".
- The one-site torus, where the decrement turns negative, has only constant modes. It cannot show the response.
- The two response fields had range one. By 4.3 the cancellation needs a response whose range is the slab thickness. A response of range $r$ leaves a mass-like cost of order $1/r^2$ of the original. The measured residual, 0.65, is what one expects from range one.
- $\beta = 2$ at the lattice scale is the worst place for a first lemma. It has no separation of scales and no small parameter.

So the line ended on a weak test of a strong idea. I would reopen it with a different first lemma.

**The lemma ladder.** The statements are targets. The methods are my suggestions.

- **LS, the long step at weak coupling.** There are $\gamma > 0$, $C$, $\beta_0$ and $\kappa > \frac23 g_1$ such that $H_{1w}(da, T_n^3; \beta) \le \beta - \kappa\log d + C$ for all $\beta \ge \beta_0$, all $2 \le d \le \beta^{\gamma}$ and all large even $n$. On the calibrated trajectory this is the first stretch of P4, in telescoped form. It is false for U(1), where the gain is zero. In 5D it has no logarithm. It would be the first theorem on file that uses dimension four and the bracket together. It splits in two.
  - **LS-orb.** $H_{1w}(da) \le \beta + c_{\rm orb}\log d + C$. This is the cancellation of the mass-like term, as a theorem. It is trivial for U(1). Its proof needs a trial map that rotates the fine fluctuations with a frame.
  - **LS-spin.** The variance of the spin current is at least $c_{\rm spin}\log d - C$, by integration by parts with the bracket. It is the direct analogue of the 2D variance bound.
- **CL, closure.** State the class at scale $d$ and prove two long steps in a row. This is the crux of R1. Nothing on file supplies it.
- **SS, the short step.** For the class, a gain of a fixed fraction per step while the stiffness is of order one.
- **EX, the exit.** Small stiffness for the class gives the seed. The charged part can use the periodic function $W$ of 4.6 or the nonsinglet bound of rows 2072/2076. The neutral part needs a new bridge. It must fail for the spectator product and for 3D U(1).

**Why LS may be within reach by soft means** (GUESSED). Take $d \le \beta^{\gamma}$ with $\gamma < 1/2$. In temporal gauge from the flat wall the links then stay near the identity in second moment, given energy bounds for the slab. With a field $V$ of finite range, (V) needs only expectations of local polynomials; row 2090 notes the identity $N Q_{XY} = -\langle X\,\delta_Y\rangle$ that makes the cost local. Schwinger-Dyson equations with a priori moment bounds fix such expectations to leading order. The slab energy bounds should follow from reflections in the spatial directions, which flat walls respect. A step of length $\beta^{\gamma}$ gains $\gamma g_1\log\beta$, which is large, so an additive constant is affordable. None of this is proved.

**Closure: three candidates** (GUESSED).

1. An averaged class. The induction hypothesis is an upper bound, in expectation under the Wilson measure, on the quadratic cost of dressed block-scale deformations. The 2D long step looks as if it survives averaging: $(E\,c)^2/E\,v \le E[c^2/v]$ lets Cauchy-Schwarz pass through the average over boundary data. R3 tests this.
2. Frames from Balaban. Port his covariant averaging maps as **definitions** of block variables and frames. Do not port his estimates; they need tiny coupling. One-sided bounds on expectations may not.
3. The gradient flow as the covariant smoothing that defines "fluctuation at scale $d$".

I do not know which of these works, or whether any does.

### R2. The 3D SU(2) rung

ARGUED. In 3D the stiffness in units of the scale falls like $\beta a/d$ by dimension alone. The weak ladder needs no logarithm and no sharp constant. LS-orb with $c_{\rm orb}\,d$ in place of the logarithm, up to $d \sim \varepsilon\beta$, already brings the scaled stiffness to order one. After that a contraction factor $\theta < 1$ per doubling is enough, so losses of order one per step are affordable.

So 3D isolates the parts of R1 that I cannot see how to do: the frame beyond the range of temporal gauge, closure, the short step and the exit. They can fail there quickly, with no sharp constant in the way. 3D U(1) is the twin for the exit.

CITED: row 1078 found no volume-free mixing bound for 3D SU(2) outside strong coupling. The rung is open mathematics. I rank it as a tool builder. Every lemma proved there must be stated so that the dimension enters only through the gain per step.

### R3. The 2D engine: check it, average it, state it

1. **Check.** The reading notes mark the 2D proofs as "Restated, not checked", and row 1007 says "checked by no one". R1 copies that engine. A provider that did not write the reading checks the long step line by line: the Hessian identity (3.16), the Gaussian augmentation (3.19), the variance identity (3.21) and the variance bound.
2. **Average.** Redo the 2D O(4) long step with expectations under the Gibbs measure in place of the supremum over pins. In 2D the frame is trivial, so this tests closure alone. If it fails, averaged engines do not close and R1 must change. If it holds, it is the template for CL.
3. **State.** Write the engine as one theorem: hypotheses S1 to S5, conclusion "seed". One page now. Lean-check it when a class exists. It tells each later row what to supply.
4. **Second mechanism.** Read the loop-soup proof of Ding, Huang and Yang for a mechanism that is not a stiffness induction. Its gauge analogue would be random surfaces; row 2141 ranks the surfaces of Cao, Park and Sheffield. I did not read either. I make no claim about them.

### R4. Keep and watch

- Keep the Lean consumer as it is.
- M2b: find out by reading whether the release's machinery gives a rate for a finite-volume free-energy ratio. No proof lane until P4 is alive.
- Hold "no centre" (K4) as a requirement on R1.
- Keep one free slot. Each new top model gets the crux card and the five requirements, and no opening.

### What I rank lower

- **An effective Balaban floor.** It shortens the weak ladder. It leaves the crossover and the exit untouched. It is needed only if the soft engine cannot run at weak coupling. LS decides that.
- **The probes of rows 2141 to 2148** (neutral positivity bootstrap, random surfaces, twist defect, orbit-space log-Sobolev, zero-free lens, vertex dilution). I read only their RESULT lines. None shows a start, a step and an exit with a precedent. My ranking of them is weak for that reason.

## 6. First concrete steps

Steps 1 to 5 can run in parallel. Step 6 needs 4 and 5.

1. **Check the 2D long step** (R3.1). Decides whether the template is sound.
2. **Average the 2D long step** (R3.2). Decides whether an averaged class can close.
3. **Numerical guide: fit the response field.** Slabs of thickness 2, 4, 8 on tori up to $8^3$ or larger, at $\beta \in \{2.3, 4, 8, 16\}$. Use families of covariant trial fields of growing range: ramp, commutator fields, transported staples, temporal-link fields. Solve the least-squares problem of (V) with the measured Gram matrix, as row 2090 did with three fields. Report the excess over the measured stiffness against the range. Also measure $H_{1w}(d)$ itself for $d \le 8$. Decides whether finite-range covariant fields converge, and at what range. It is a guide, not a proof step.
4. **Gaussian design, exact.** In the slab, in temporal gauge from the flat wall, at one loop: solve for the response field. It is a linear map on the fluctuation and solves a Lyapunov equation. Split it into the orbital part and the spin part. Recover Carbon's slope. Output: an explicit kernel, and the constants of its truncation to finite range. Decides whether a truncation of range comparable to $d$ meets $12p - q > 22/3$.
5. **Slab energy bounds.** Prove the bounds of row 1949 for the slab with flat walls, by spatial reflections. Small, checkable, and used by every later step.
6. **LS-orb, then LS-spin, then LS.**
7. **3D.** Write the 3D ladder. Attempt LS-orb in 3D up to $d \sim \varepsilon\beta$. This is the first place where the frame must work beyond temporal gauge.
8. **CL as a named open problem.** Give it to each top model with the requirements only.
9. **Two decisions for the owner and committee.** The fixed-observable question of 3.4. The yardstick question of section 9.

## 7. Early signs that a route is wrong

For R1:

- Step 2 fails: the 2D long step has no averaged proof. Then the averaged class is the wrong object.
- Step 3: on the largest tori the excess does not fall as the range grows. Then finite-range covariant fields are the wrong family.
- Step 4: no truncation meets $12p - q > 22/3$ even at Gaussian level.
- A proof of LS-orb needs a bound uniform over pins or backgrounds. Those bounds are false (D2, SHEET, B').
- A step proof gives a positive gain for U(1), or a logarithm in 5D.
- A scheme loses an additive constant per doubling on the weak ladder.
- After LS, two serious attempts by different providers produce no class for which the second step can even be stated. Then closure is the wall, and the committee should meet again on that one question.
- An exit proof also applies to the spectator product or to 3D U(1) at intermediate scales.

For R2: LS-orb in 3D fails beyond $d \sim \sqrt\beta$ for a structural reason. Then the frame problem does not depend on sharp constants, and R1 fails with it.

For R3: an error in the 2D long step that we cannot repair.

For every route: a new input that a check shows to be equivalent to the seed. The record already applies this test.

## 8. What not to spend effort on

- **The strong endpoint in bare coupling.** The value 0.816009490 (rows 2186/2187) is about the bare Wilson action at a coupling the continuum chain never visits. No theorem on file consumes it. Opus's check in row 2197 says that entry into the effective-action polymer regime "contains the whole weak-to-strong crossover".
- **Effective-action polymer bounds** at $\varepsilon = 10^{-22}$ (rows 2194/2195). Row 2195 says no source hands over such an action.
- **A lower $y_F$ inside the release's step form.** Rows 1842, 1847 and 2124 say it cannot be done.
- **Statements uniform over tilts, pins, coupling fields or backgrounds.** They are false.
- **Exact reformulations and bridges.** Ten families failed in row 1016. Rows 2083 and 2091 show how a bridge turns into the seed.
- **Gap proofs for the bare Wilson action at a fixed coupling in the band.** They have no consumer (row 2033; row 2005 as cited by Neon).
- **Local-update and pointwise worst-case methods.** Their ceilings sit near bare $\beta = 1$.
- **Large N, hierarchical models, Bakry-Emery, layer comparisons over worst-case backgrounds.** The record closed or parked each for a stated reason.
- **Mechanism tests on one-site tori, and first lemmas at the lattice scale with coupling of order one.**
- **A second derivation of the ultraviolet layer.**
- **Lean replays of arithmetic inside guide rows.** Row 2090's replay ran 31 minutes without finishing and nothing depended on it.
- **Further strategy consults after this committee.**

## 9. Process notes for the committee

The owner said the lead over-constrains the models and chases proxies. In the record I see three places where this happens.

1. **The yardstick.** The band is measured in bare coupling. The chain consumes stiffness along the calibrated trajectory. I report the endpoints as the record has them: strong 0.816009490 in bare coupling, weak $y_F > 2^{2800}$, existential. I would stop spending rows to move them. A yardstick that the chain consumes is this: the largest thickness $d^*(\beta)$ up to which a one-sided running bound $H_{1w}(d) \le \beta - \kappa\log d + C$ with $\kappa > \frac23 g_1$ is proved. The chain needs $d^* = e^{\beta/\kappa}$. Today $d^* = 1$.
2. **Rule 13 (c).** It says: "two rounds of a line without a proved lemma at a named coupling in the band end that line". This rule ended the one-wall stiffness line within about two days of its start (rows 2078, 2083, 2090). An engine with five parts cannot show a band lemma in two rounds. I would judge a line by its ladder. Is the next rung stated? Is it false for the twins? Did the last attempt kill the rung, or only one method?
3. **Rule 13 (a).** The rule asks for "one inequality, at a named coupling or scale". Read together with "a named coupling in the band" in (c), it pushed the test to $\beta \in \{1, 2, 4, 8\}$ at the lattice scale. Name a stiffness level on the trajectory, or a scale ratio, instead.

The record does several things well. Keep them: saying who checked what, the kill kinds K1 to K4 with repair rounds, guides before proofs, and the must-fail twins.

For briefs: CL and EX get the target and the five requirements, with no opening. LS has a known opening and its brief may name it.

## 10. Odds, and what I did and did not check

- **Odds.** Low, in my judgment. Two rungs, CL and the neutral part of EX, need ideas that nobody has. I say this without any proposal to change the goal. The plan makes each rung a yes-or-no fact and puts the cheapest decisive tests first.
- **What would raise them.** A proved LS. An averaged proof of the 2D long step. Any proved second step.
- **A changed view.** The record says four of the five answers in the consult of rows 2084 to 2088 advised a push on the certified strong endpoint, and one of the five was a Fable run. I now advise against that push, for the reason in section 8. Neon's answer in that consult proposed the direction I rank first.
- **Not checked by me.** Every claim about work after June 2026. The 2D proofs. The Lean release and our consumer; I read the receipt only. Carbon's theorems; I followed the proofs of 3.1 and 3.2 as a reader, which is not a check. The numbers of row 2090; they are guides.
- **Unchecked arguments of mine.** The reading of (PUR-io) as sharp scaling and the origin of $2/3$ (3.2). The counts in 3.3 and 4.1. The frame argument and the budget $12p - q > 22/3$ (4.3). The reading of the sewing identity (4.4). The periodicity of $Z(\theta)$ and its link to the centre twist (4.6). The 3D ladder (R2). The claim that the 2D long step survives averaging (R1, R3). The feasibility of LS is a guess.
