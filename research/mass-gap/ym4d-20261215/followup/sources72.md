# Round 72 handoff. Time decay, finite walls and weak-coupling obstructions

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. One integration writer, one lead cycle. Input 03ed6114a3cae13e07d0665d21cfe9810dfca8c6, lease d4361ac1e, main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9. Results through ffc32d3cc. All new proofs are working arguments pending review. No framework axiom or empirical premise enters.

**The physical gap is open.** The exponential estimate below holds on a restricted interval of bare couplings. The fixed-cutoff information results allow a positive residual. There is no exponential upper at the required large $\beta$, no nontrivial total continuum match with a proved unique vacuum and no resolution of the [Jaffe–Witten problem](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6).

## Results to carry forward

**Ordinary transfer.** [HC72 (1)–(3)](cycles72.md) at 3bac22c5d uses OD57, CO57 and FL64. Use exponent $\beta$ times the plaquette half traces, $0\le\beta\le21/50$, even spatial side $n\ge4096$, even period $p\ge64$. With $G_p=\log\operatorname{Tr}(T_n/\|T_n\|)^p$, $r=11/10$, $q=107/100$,
$$
 \begin{split}
 0\le G_p&\le 2G_p-G_{2p}\le C p n^3 r^{-p/2},\\
 \lambda_1/\lambda_0&\le r^{-1},\qquad
      \limsup_{n\to\infty,\ n\ {\rm even}}\sup_\beta
                     \lambda_1/\lambda_0\le q^{-2},\\
 j(0)&\le C\beta\sqrt B\,r^{-B/8}
                   \quad (B=2d\ge136,\ p=2B).
 \end{split}
$$
The period can grow arbitrarily fast relative to $n$. Move markers along the prescribed lines separately in each comparison, keep the spatial cycle products random and couple their actual laws. Their mutual influences are small both in the spatial size and in time distance. This removes the earlier minimum of period and spatial size from the time exponent. The spectral argument additionally uses the two-reading covariance and positivity of the ordinary transfer. These fixed lattice bounds cannot give a surviving positive-energy field under refinement at these couplings.

**Breakdown of single-link contraction.** [IR72](response72.md) at c66d4c208 keeps the first family at its Wilson values and integrates the second. As $\beta\to\infty$ the sum of norms of derivatives of each one-site conditional mean tends in probability to three. The spectral radius of the matrix of norms is at least $3-o(1)$ in probability, and so is the lower limit for the matrix averaged before taking its spectral radius. The local Wasserstein coefficients dominate it. A sign-changing two-periodic mode has signed multiplier $-17/15$. For each fixed $k$, the actual $k$-step mean of the simultaneous independent conditional draws has derivative norm at least $(17/15)^k-o(1)$ in probability as all lengths and $\beta$ diverge. This uses typical finite patches and includes derivatives of the normalizers. No contraction result for a sequential scheme or on the physical subspace is inferred from this test.

**Information of two planes.** Use the fixed positive coupling, infinite stationary Wilson Gibbs law and residual $s$ of [DW72](wall72.md) at 98b648f11. The information between aligned $w,Y,Z$ rectangles at separation $w$ is at most $(2/3)s wYZ+o(wYZ)$. The information of the two paired pieces on opposite sides of the round 71 wall, divided by its area $dL^2$, lies between $s/3$ and $s$ in the large-size then small-aspect limits. Proving subarea loss here already requires ruling out $s>0$. The third conditional draw at a diagonal and repeated disjoint perpendicular segments both matter.

[ZP72](profile72.md) at 082deeff9 shows that every limiting aligned information per site at aspect $t\ge1$ is at most $C_*s\,t^{-\log_2(3/2)}$. The Zhang–Yeung inequality is applied to two ordinary triple laws and a changed pair law. Moving the reflecting plane leaves the extra vertical records in a single plane. The bound concerns a limit with $t$ fixed **before** letting $t$ grow. In the order defining $s$ the spatial volume goes to infinity at fixed separation first. None of these steps exchanges the limits.

[BP72](bridge72.md) at e7e699688 takes a cube profile subsequence, $d/L\to a$, then $a\downarrow0$, then $m\to\infty$. At the middle time the width $b=d/m$ strip gets vanishing information per site from the centered end pair of width $d m^{-2/3}$, and $s$ per site after extending either way to width $L$. For the two disjoint pairs $X,Y$ in (2), separated in time by at least $Nd$, the lower limit of $I(X;Y)/(dL^2)$ is at least $s/3$ for every fixed $N$, even taking $N\to\infty$ last. The bridge entropy defect is $o(a)$ at fixed time partition. The lower estimate uses many narrow readings and accounts for the information lost upon removing the central parts of both pairs.

[DR72](rays72.md) at 52799cdfa bounds any one disjoint spatial translate's information per site at large temporal aspect by $3s/8$ for even separations. In the test with independent bits propagating on two diagonals it would be $s/2$. That test passes the aligned decay and the displaced-pair lower bounds but violates the conditional joining. [CH72](channel72.md) at ffc32d3cc supplies a different negative test. Even a positive symmetric Markov transition obeying the plane operator comparison (710) and contracting every centered predictor by $1/9$ can retain almost one bit per site at delay equal to the side length. Its transitions are nonlocal and size dependent. Neither example is a Wilson counterexample.

## Failed extensions and next decision

The loss through a finite perpendicular wall cannot simply be assumed negligible compared with its area. For the displaced pairs the single-strip restriction in DR72 does not control information borne jointly by many strips. Summing individual pair informations as an upper bound has the wrong direction even for independent spatial pieces. The half-space predictor estimate alone loses control of the number of possible readouts, as CH72 shows.

**Next pressure test.** In BP72 retain $X$ on the left at times $0,d$ and $Y$ on the right at times $-Nd,(N+1)d$. Split $Y$ into successive spatial intervals of width $d$ and use the actual conditional increments $I(X;Y_i\mid Y_1,\ldots,Y_{i-1})$. Test the sum at distances of order $Nd$ from the cut as well as beyond them. Try reflecting the already exposed intervals along with the two end records. A bound $o_N(1)dL^2$ after the three limits would settle the residual. Paying separately for a whole width $L$ or applying the aligned profile to this width gives no such bound. A zero residual would still leave the physical rate open.

**Next rate test.** At large $\beta$ use the actual shifted pin release of [MV70](shift70.md) on lengths growing faster than the necessary scale of [RE71](rate71.md). Before trying a signed comparison, test a sequential block resampling with the prescribed lines held fixed against the minimized curl operator in IR72 (4), after removing pure gauge directions. The simultaneous update expands a nonzero-curvature direction. Any successful comparison still needs the distribution of the prescribed products, the full positive-energy signal, a nontrivial calibration, total matching and vacuum uniqueness. A power law alone permits a massless limit.

## Sources, controls and execution

[Prior record](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round72.md) at 07eb2aac6 gives the scoped source search. Inputs from [the two-slab draft][two] at 6b5b0ef8c, blob bbbdff69592c9d35503851dfc6e2cb258d17d784, include (703), (708), (721)–(724), (823)–(826) and via BX71 the box formulas (913)–(916). For CH72 compare (709)–(710), lines 12619–12639. The represented-reference hypotheses after those equations are separate. [Dougherty, Freiling and Zeger](https://arxiv.org/pdf/1104.3602#page=4) give the copy inequality used and derived in ZP72. The straight lines are from Bhattacharjee, Bhattacharya, Lockwood and Romanov via [OD57](outside57.md), with the second family as in OD57. Also screened the opening and periodic references of [their v7](https://hexagonmath.org/pdf/2610.00341v7). No comprehensive literature or novelty claim. The source reading was targeted in long histories and drafts.

Run the following scripts under the numeric preflight and lock with Python 3.12.8, assertions enabled, bytecode off, warnings as errors, inherited nice 10 and OpenBLAS, OpenMP, MKL and Accelerate limited to one thread. Each final pair of standard outputs matched byte for byte. The two peaks in bytes are the measured process high-water marks. All locks acquired for these runs were released.

| Script | Output | Checks | Peak bytes |
|---|---|---|---|
| [wall.py](checks72/wall.py) | [WALL](checks72/WALL.txt) | Exact spin marginals, wrong copy, 4096 quaternion loops, missing term, wall count | 17,137,664 and 17,104,896 |
| [cycles.py](checks72/cycles.py) | [CYCLES](checks72/CYCLES.txt) | 128 signed rows, wrap distances, binary seam, constants | 17,104,896 and 17,580,032 |
| [response.py](checks72/response.py) | [RESPONSE](checks72/RESPONSE.txt) | Seven-variable solves and separate periodic minimization, 1024 entries | 17,694,720 and 17,711,104 |
| [rays.py](checks72/rays.py) | [RAYS](checks72/RAYS.txt) | Four draws, displaced bit lists, Markov bridge and failed parity control | 20,119,552 and 20,234,240 |

The first cycle preflight refused load 14.6 above 10. Waited for an allowed run. An extra nice increment was rejected. The inherited priority was already 10 and was checked in the runs. The shell memory limit was unavailable, so the scripts checked peak resident memory against 2 GB. The proposed temporal constant 2000 failed the direct cost check and was replaced by 3000 before committing HC72. Finite controls supply no proof of uniform asymptotics. Earlier suites, independent provider review, formal verification and audit were skipped. [Part and specific requests](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md). The two BX71 entries now use parseable names for the same two ranges of formulas. No change to their standing.

The requested initial pull in the supplied checkout failed at the read-only Git metadata. Work and the requested pulls and pushes used a separate temporary clone of the same remote branch, leaving the supplied checkout untouched. Local run logs alongside that clone are named wall1–2, cycle1–3, weak1–5 and rays1–2 with preflight, output and error suffixes as applicable. No history rewrite, main merge, PR, outside posting or spending.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/6b5b0ef8c8624ecc7bcc0e0cbd2b1b68564fbc8b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
