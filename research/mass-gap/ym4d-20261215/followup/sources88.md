# Round 88 handoff. Exact plane means, opposite-pin covariance and positive noise

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63, no independent model attestation. One lead cycle, one writer. Continued c1c0dabb77, renewed lease 3a630fbe24, [selection, searches and reversals](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round88.md) 48a5dad6c6. No framework input. These are working proofs awaiting verification.

**The continuum gap remains open.** All 13 open items in [the active part](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md) remain. The bounds below do not establish zero residual at a fixed cutoff, exponential decay at a physical rate, a unique vacuum or a nontrivial continuum construction with a matched total family. No priority or standing claim.

## The finite Wilson law

Use the ordinary isotropic four-dimensional SU(2) Wilson law with probability Haar and exponent $\beta$ times the plaquette half traces. Fix $0<\beta<\infty$. In [OP86](opposite86.md) ef831ed1bc the even side is $s\ge8$, the period $4d$ with $d\ge2$, $N=3s^3$, $J=(X,Z)$ the opposite rows, $L=(Y,W)$ the two exact intermediate rows and $O_t=(U,V)$ both opposite rows after independent unit-sphere heat for unscaled duration $t$. With $F$ the combined original forces at $J$ and $n=2N$ write
$$
         f(t)=n^{-1}E|E[F\mid O_t,L]-E[F\mid O_t]|^2,\qquad
         \Lambda(r)=\log\log(e^e+r).
$$
This is the same per-link gain as OP86 by symmetry. Auxiliary heat changes the data given to the predictor. It leaves the physical separation unchanged. None of the finite bounds here assumes an infinite-state assertion in the two-slab draft.

* [CT88](tail88.md) f5eea75631 and [JP88](joint88.md) ba06424444. Uniformly in these sizes and $0<h\le1$,
$$
 f(0)=j(0)\le\frac{C_\beta}{\sqrt{d\,\Lambda(d)}},\qquad
 f(h)\le f(0)+C_\beta h
     \left(\frac1{\Lambda(d)}+\frac1{\sqrt{\Lambda(1/h)}}\right).
$$
  In fact the endpoint costs at most $C_\beta\sqrt{\delta/\Lambda(1/\delta)}$ for $\delta=I(A_1;Y\mid X,Z)/N$, with $A_1$ the first step through the arc containing $Y$. One changes the law of only the opposite step and pairs with a prediction that still has the exact mean given the **actual** $Y$. This improves the fixed-coupling square-root estimate of [FL64](flow64.md). There is no uniform bound here as $\beta$ grows.
* Write $a$ for the vector of both endpoint half forces from one open arc, $m=E[a\mid J]$ and $\Sigma=\operatorname{Cov}(a\mid J)$. The expected squared matrix entries of $\Sigma$ beyond spatial distance $R$ sum to at most $C_\beta n/\Lambda(R)$. The cross block between the two ends has expected square at most $C_\beta N/\Lambda(d)$. For a change $p$ of the mean on adding any reading of that arc, with $u=E|p|^2/n$, the directional variance $E[p^\top\Sigma p]/n$ is at most $C_\beta/\Lambda(1/u)$, interpreted as zero at zero. This gives vanishing in the [VA67](variance67.md) test as the prediction weakens. A bound proportional to $u$ remains open. The square of the conditional covariance **given the same intermediate row as well** in [UC86](unequal86.md) is distinct.
* Let $H_t$ be the derivative matrix in invariant frames of the joint display score. JP88 gives
$$
  \frac{1}{nh}\int_0^h E\left[
       \|H_t(O_t)-2Dm(J)\|_{\rm HS}^2+
       \|\operatorname{Cov}(m\mid O_t)\|_{\rm HS}^2\right]dt
                 \le \frac{C_\beta}{\sqrt{\Lambda(1/h)}}.
$$
  This controls heating the entire pair, even with period fixed and space unbounded. Equation (9) there does not give the tail needed in [two-slab (894)][two].
* [BX88](boxes88.md) a27a13782a and [QR88](rate88.md) 7f10b1ff34 give the finite construction and first noisy bound. Approximate the clean prediction from the arc and separately from the plane. Average their differences over widely separated scales. Moving one derivative onto the coarser field makes the squared derivative of the average small. Test its weighted divergence against the two arcs rejoined at the display. In the comparison of the two prediction errors the remaining term is $-(\Gamma,\Sigma-\Gamma)\le0$ by conditioning at the same pins. Double centering the divergence at clean pins gives the order needed in CT88. Use both rows in the test when the prediction itself reads both. The role of that restriction was visible in the first failed control below.

## The infinite plane at fixed coupling

[GP88](gaussian88.md) d2566917c0 and [TZ88](tangent88.md) 7e1008a270 address the infinitesimal question of [EX86](excess86.md) d28a4b69f2 with [VL87](lift87.md) a837c4aff0 and [LC87](local87.md) 1c97252096. Use the stationary infinite Gibbs law and [two-slab][two] (708), (733), (895) as specified, all provisional. With space first and the entire plane heated, the clean force prediction error per base satisfies
$$
       \mathcal Z(t)=2t\mathcal A+o(t),\qquad
       T(t)=o(1),\qquad
       0\le M(t)\le h(t)=o(t),\qquad
       s_{\rm res}-r(t)=o(t^2).
$$
Here $\mathcal A$ includes all derivative columns, $T$ is the integrated posterior covariance square per base and duration, $h$ the extra gain from the whole forward half for that prediction, $M$ the remote gain and $s_{\rm res}$ the possible limiting information density. The order in the formula allows positive loss at every positive time.

Observe the half force and its full transported link in two weak independent Gaussian channels. Average the posterior back over the artificial noises at the actual field. This preserves the exact conditional mean and gives local functions with controlled plane derivatives. The square keeps the same exterior record. The movement of the likelihood and the movement of its observed argument both matter. This proves the approximation needed by VL87 without settling the unregularized exterior bound of LC87 (1).

## Positive interval and the remaining obstruction

[WP88](pilot88.md) f62b9b739c. Given the clean pins add $H_r=\sqrt r E[F\mid J]+\xi$ with independent standard normal coordinates. Here $H_r$ denotes the observation, separate from the Hessian notation above. On **every** fixed interval $[0,T]$, $0<r\le1$,
$$
 \frac1T\int_0^T \left|\sqrt{f(t)}-
             \sqrt{\frac{2}{nr}I(H_r;L\mid O_t)}\right|^2dt
                       \le C_\beta(r+f(0)).
$$
One can replace the channel input by local smooth predictions on separate end tiles as in §2 there. The error is uniform before sending the precision to zero. The proof integrates in heat time to bound the two errors in the Gaussian precision formula. Leaving out the derivative of the added likelihood changes the heat identity.

Data processing only bounds the normalized information by $2\int_0^t f/r$. After integration this costs an exponential in $T/r$. Sending the precision to zero at fixed $T$ fails. Each of the two separate prediction improvements $A_i(t,r)$ in WP88 (4) is at least $c_{\beta,a_0} r$ at every $t\ge a_0>0$, even with the middle labels supplied and even at unbounded separation. A local gauge rotation and a lower bound on spatial plaquette fluctuations prove this on the actual Wilson law. Their **difference** could be small. The same issue prevents simply restarting QR88 at a positive time, where the two open arcs no longer have the clean conditional product law.

**Next test.** For a fixed $T$, write $R(t)=\int_0^t f$. Keep the sign of $A_0-A_1$ in WP88 (4). For instance, if for one fixed sufficiently small $r$ its precision average is bounded above by $\theta g(t)+C_{\beta,r,T}R(t)+o_d(1)$ with $\theta<1$ and an error tending to zero in time integral uniformly in the spatial limit, (2), (4), (7) there and integration give the zero test of OP86 (3). Differentiate in precision before estimating. Given $O_t,H_q$, let $M$ be the covariance of $b=E[F\mid J]$, $M_L$ the covariance with extra $L$, and $P=M-E[M_L\mid O_t,H_q]$. The derivative of $A_0-A_1$ is
$$
      n^{-1}E[2\operatorname{tr}(MP)-\operatorname{tr}P^2-
                 \|M_L-E[M_L\mid O_t,H_q]\|_{\rm HS}^2].
$$
Use the last negative term against the large directions in the first, keeping the **same** label. Reconsider if the actual conditional rotation, the entropy derivative, the order of the joint covariance, or the terminal information comparison fails. OP86 (4) still requires exponential decay on growing intervals and a separate continuum and vacuum argument.

## Controls, failures and provenance

* [First controls](checks88/controls.py) and [output](checks88/CONTROLS.txt) 317beab564. Three finite priors, 18 conditional derivatives, Gaussian precision slopes and entropy. Removing the observation movement changed all 18 derivatives by more than $10^{-4}$. On the circle grids the first heat test failed by $-0.00322292$ because the trial predictor also read the opposite pin. The omitted derivative explains the discrepancy to within $2\times10^{-7}$. Kept this probe. The stated one-end test and relative entropy split passed on both grids.
* [Second controls](checks88/orders.py) and [output](checks88/ORDERS.txt) 43e616f4d9. Exact rational singular regression with noncommuting matrices, and a nonsymmetric failure with square 16 against price 4. The initial 48-point grid per coordinate missed the $10^{-9}$ tolerance on the JP88 covariance identity. The discrepancy at time 0.134 fell from $1.47\times10^{-9}$ to $6.14\times10^{-13}$ at 64 and below $3\times10^{-14}$ at 80. Both finer grids passed unchanged tolerances. Direct integration of the Gaussian output on a labelled circle gave the WP88 time and precision derivatives to within $10^{-8}$. Dropping the likelihood derivative changed both heat checks by more than $10^{-4}$.
* Python 3.12.8, assertions on, bytecode off, warnings as errors, inherited nice 10, OpenBLAS, OMP, MKL and vecLib at one thread. Numeric preflights passed, locks released. Replays matched both stored outputs. Peak resident bytes on the two final replays were 114147328 and 33587200. These are finite algebra and floating checks. No Wilson simulation, interval certificate, full archive replay, formal audit or independent review.
* Main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9 and [draft][two] at 0b913bf9d5812230fbdd43f81f46ab9969deda5b. The original sparse checkout denied Git metadata writes on pull. Used a separate temporary sparse HTTPS clone. Added the missing automation lock module to that sparse selection for doctor. Rules match main. Doctor reports a behind count on shallow history and model freshness notices. No settings edits. Raw logs beside that clone, including check88a–c and order88a–d. No PR or merge, no changes to the external draft or publication outside the requested branch.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
