# Round 86 handoff. Two opposite pairs and the limits of small heat time

19 December 2026 UTC. OpenAI Codex. Owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63, no independent model attestation. Continued from cce14b0d81, lease 0d29d89338, [selection and prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round86.md) 27cd68e208. One integration writer. One lead cycle on the noisy-period and pinned-force estimates. No framework premise.

**No proof of a mass gap.** All 13 named open items in [the active part](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md) remain. In particular there is no spatial-first proof of zero residual, physical exponential upper through refinement, unique vacuum or nontrivial matched total construction. The following are working arguments. No independent check, formal audit or priority claim.

## What can be proved about the actual pressure test

Fix $0<\beta<\infty$ in the ordinary isotropic four-dimensional SU(2) Wilson law. Take even spatial side $s\ge8$, $N=3s^3$, $B=2d\ge4$ even, and actual period $2B=4d$. Read the spatial rows $X,Y,Z,W$ at times $0,d,2d,3d$. All heat below is independent auxiliary noise on unit three-spheres, distinct from physical evolution.

* [OP86](opposite86.md) ef831ed1bc. Heat $X,Z$ to $U,V$ at time $t$. Keep $Y,W$ exact. Compare the predictions of the original force at $X$ from $(U,Y,W)$ and from $(U,V)$, **both on this circle**. Denote their expected squared difference per link by $f(t)$. If $G_k$ is the log trace of the $k$th power of the norm-one transfer, then
$$
 G_{2B}\le I((X,Z);(Y,W))=2N\int_0^\infty f(t)\,dt
                   \le G_{2B}+4(G_B-G_{2B}).
$$
  In AP75 the short reference lost at most $2(G_B-G_{2B})$ over the whole noise interval with exactly these rows heated. OP86 uses a different reference. The possible residual is retained in full. Here $f(0)=j_{\rm CI}(0)$ and
$$
       f(t)\le C_\beta d^{-1/2}
            \exp\{C_\beta[t\sqrt{N\log(2d)}+Nt^2]\}
                       \qquad (0\le t\le1).
$$
  In particular for every $0<\epsilon<1/2$, $f(t)\le C_\beta d^{-1/2+\epsilon}$ through $Nt^2\le c_{\beta,\epsilon}\log(2d)$. At all sizes $f(t)\le C_\beta(d^{-1/2}+t)$ on the unit interval. For large $t$ one has $C_\beta e^{-24t}$ by FR62. The first bound loses the spatial limit, the second loses period decay and the third leaves the middle interval.
* [HM86](moments86.md) cacd1777c7. For a pair of opposite rows, the $q$-norm of the largest absolute eigenvalue of the displayed log Hessian on any $n$ heated links, fixing all other pin links, is at most $C_\beta(\sqrt{nq}+nt)$ for $q\ge1$ and $t\le1$. The proof uses both real paths. For the original all-four CI62 experiment the force bound has $\log(2d)+G_B+G_{3B}-2G_{2B}$ inside the square root in place of $\log(2d)$. A likelihood moment is paid for a single pair, using the actual long marginal on short-law predictions. Dropping that term within CI62 is unsupported. OP86 removes it in a separate experiment that still gives a pressure upper at period $2B$ with the factor of two in OP86 (4).

## On the infinite plane

Use explicitly the stationary Gibbs, reflection, entropy and tail inputs of [two-slab][two] (708), (721)–(724), (733), (895)–(896) where indicated. The imported arguments have no independent verification here. Denote the separating spatial plane by $X$. The remote halves start at times $j,-j$ and point outward.

* [BC86](cut86.md) 8abb22ce32. Heat any $n$ links in $X$, observing the rest exactly. Conditional on the displayed plane the information between both remote halves is $o(nt^2)$ as $j\to\infty$, $t\to0$ with $nt^2$ bounded by any fixed constant. This also holds for hidden Haar replacements of probability $1-e^{-t}$. The proof first establishes square summability of each row of the conditional first-step covariance. Enlarge the remote records to exterior grids. The first log coefficient becomes small after removing its one-side terms. The second is a sum of local terms after integrating the finite hidden blocks. A likelihood comparison uniform for bounded $nt^2$ completes the argument. This does not allow disclosing the marks in the conditional information test.
* HM86 (1)–(2) also bound the information of the **clean heated links** with the forward remote half given the displayed plane by $C_\beta nt\,j^{-1/2+\epsilon}$ when $nt^2\le c_{\beta,\epsilon}\log(2j)$, for heat. The proof estimates a first-step entropy decrement and then propagates the force estimate using the moment bound. For this starting decrement first screen at the full row $j$ by (708), then use the finite-time lists in (723).
* [EX86](excess86.md) d28a4b69f2. With the exact exterior and bounded $nt^2$, the optimal squared error of predicting the clean plane score on the heated links is $2t$ times the mean squared matrix norm of its derivatives on those links, up to $o(nt)$. With **the whole plane noisy** in the spatial-first order, the local term still has to be paid even when an arbitrarily remote half is added. If the extra force gain $M(t)$ of (895) is at least $c t$ down a sequence, the positive conditional covariance of the clean plane scores given the noisy cube must carry a nonvanishing integrated square per base and unit time on eigenvalues larger than $\delta/t$ on that sequence. See EX86 (6)–(7). Nothing in the finite-set proof excludes such eigenvalues at unbounded $nt^2$.

## Other attempts and failures

* [UC86](unequal86.md) 9e73ce2d92. With only $X$ heated in time $h/\beta$ and $Y,Z$ exact, the NW84 curvature satisfies $K(h)\le C_\beta h\sqrt N$. Its difference from $N^{-1}\int_0^h E\|C_t-C'_t\|_{\rm HS}^2\,dt$ is $O_\beta(h)$, with $C_t$ the posterior covariance of the scaled complete score and $C'_t$ using a fresh middle row given the display and $Z$. Resampling in the quadratic test costs only $O_\beta(h)$ per link. Using the same middle label for prediction and covariance remains uncontrolled outside the earlier regimes. The changed law SP84 retains a positive cost. Averaged covariance order cannot transfer operator moments. A uniformly chosen row of a Hadamard matrix times an independent fair sign has identity covariance but conditional covariance of norm the matrix size given that row.
* [MP86](pairs86.md) c01ad9d13b. On $p$ actual heated pairs the integrated absolute discrepancy between the scalar relative Fisher test and the sum of the pair tests against an exact anchor costs at most $s_*/p$ per pair per spatial base in the spatial-first and long-period limits. Here $s_*$ is the possible pressure residual. The first pair can lose information even if adding further displays gains none at rate. In the **spatially nonlocal** FL64 §4 comparison this occurs on an interval with $C_2(t)<\rho<C_4(t)$, and the true paired divergences have the explicit profile (2). On every fixed number $q\ge3$ of displays, both signs of the TR82 expression, retaining its negative square, have integrated mass at least $b_q\sqrt{s^3/4}-B_q K$ on a fixed box. This rules out the proposed inference from the transfer and heat properties shared by that example. The Wilson signed-tail question remains open.

## Next test and reversal

Prioritize OP86 (3) over further estimates of the likelihood ratio between periods. For each fixed coupling, prove or refute on the actual Wilson field
$$
            \lim_{B\to\infty}\limsup_{s\to\infty}
                        \int_0^h f(t)\,dt=0\qquad(h>0).
$$
For fixed labels $Y,W$ the two noisy inputs $U,V$ are iid given those labels. The reference already averages the labels exactly. Test the positive Hessian term in (896) **in the direction of the difference of these two predictions**, keeping the negative derivative square. A bound on the largest eigenvalue alone in HM86 costs $\sqrt N$. Look first for a bound on the directional quadratic form by the derivative square and a function of the prediction energy with a divergent reciprocal integral at zero. In parallel try to rule out the covariance mass above $\delta/t$ in EX86 (7), keeping volume first. A finite-set bound alone leaves the change from a clean exterior to a noisy one. Reopen the choice of test if the opposite-pair entropy or its factor of two fails review. Vanishing on bounded intervals would settle only the zero residual. OP86 (4) still needs the physical rate and the separate construction and vacuum work.

## Evidence and limits

* [Finite controls](checks86/controls.py) and [output](checks86/CONTROLS.txt) 5b878cbb86 and 9b87eb957f. Three one-link sphere examples with two hidden signs, quadrature at two orders, heat and replacement tangents, the Bochner identity, relative Fisher and information derivatives. Sixty finite transfer cases with an extra anchor. Reversing the pair likelihood changed the log moment by up to $0.06295293$. On three scalar-part SU(2) transfers, comparing the two clean force formulas and integrating the actual opposite-pair gain gave maximum discrepancies zero and $2.22\times10^{-16}$ respectively on the finer rule. These are floating diagnostics without certified errors. They do not simulate the Wilson thermodynamic or continuum limit.
* Python 3.12.8, NumPy 2.4.1, positive nice 10, OpenBLAS, OMP, MKL and vecLib limited to one thread. Warnings as errors, bytecode off. Numeric preflights passed, locks released. Peak resident bytes 29,032,448 and 37,666,816. Compared the saved outputs to the runs.
* OpenAI same-family exploratory slab and multiple-row calculations and adversarial readings of BC86 and HM86. The first reading provided the local conditional covariance comparison in EX86 (3). The second gave the comparison of the all-row and opposite-pair force predictions that led to OP86. The last two notes still need separate review. No checks promoted.
* Refreshed main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9 and the [two-slab draft][two] 0b913bf9d5812230fbdd43f81f46ab9969deda5b. Targeted searches and reads. Supplied checkout denied writes to Git metadata. Used a temporary sparse HTTPS clone for branch commits. Preflight, numeric and status logs stored locally beside it. Doctor reports model freshness warnings, rules match. No settings edits, imported draft changes, PR, merge or publication outside the authorized branch.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
