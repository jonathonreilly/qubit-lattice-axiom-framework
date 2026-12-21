# RR137. A physical test on two strip records in four boxes

21 December 2026 UTC. Working handoff after [NP137](project137.md), [CG137](period137.md), [FB137](band137.md) and [GR137](grid137.md). The unobserved fine links can be integrated with a uniform multiplicative error in the joint law. The required separation of the two **observed** records remains open. These are conditional arguments on the cited Wilson estimates.

## 1. Set the scales and freeze the observation rule

Use four-dimensional isotropic Wilson SU(2), probability Haar and action $\beta\sum_p(1-\operatorname{ReTr}U_p/2)$. In each spatial box use its own Perron-normalized transfer $R$, including the spatial half actions, temporal integrations and gauge projection. Let $m$ be steps per physical unit, $\beta=\beta(m)\to\infty$ polynomially bounded, $M/m\to A>0$, $n/m\to D<\infty$ with $8\mid M$, $n$ even and $M\le n/32$. At this same coupling and time period use the four sorted triples with sides from $\{n,32n\}$, volume $V$ in sites.

Set $J=P_0 R^{M/2}$ for the average $P_0$ of the eight spatial center flips. Use NP137's positive circle with **one averaging seam on each arc**, at distance $M/4$ from either of the two marked rows $X,Y$. Sum the labels with the Wilson weights before normalizing. The marked law is
$$
        F(dx\,dy)=J(x,y)^2\,dx\,dy/Z_0,\qquad Z_0=\operatorname{Tr}P_0R^M .
$$
At each marked time $j$ take the full record of [FB137 §2](band137.md) in $[j-W,j+W-1]$. Denote them by $B_X,B_Y$. In particular include the time products, positions, face and cap flags and all exceptional values. Use independent local coins. Keep the widths $b,L,W=b+L$ there, replacing the logarithm in $L$ by $\log(2\beta V m)$, with $h$ a sufficiently small constant times $\min((\beta/\log(2\beta))^{1/8},m^{1/5})$ rounded down. Thus $W=o(M)$ and, for any fixed $p>0$, picking the buffer constant large enough gives
$$
                  \Delta=C\beta h^4 V e^{-cL/h^2}\le m^{-p}.          \tag{1}
$$
For each bulk strip use the Cartesian boxes of CG137 (8) separately along the actual sides. These estimates use rectangular two-box inequalities, bounded incidence and the sum of boundary gradient squares over $V$ spatial sites. Each side admits the required partition into lengths in $[h,2h)$ with at least three boxes eventually. No equal-side symmetry is needed for (1).

Each record uses $O(VW/h^4)$ ordinary quaternions. With the local tail inputs of CG137 §5 the exceptional count in expectation and the discrete flag entropy are $O_a(VW\beta^{-a})$ for each prescribed $a$, choosing the flag constants accordingly. For each individual strip use an ordinary half-circle containing it with both seams outside. One can take the ends one step inside the seam cuts by marginalizing the corresponding half with the flips assigned to its exterior. The ordinary second-moment bound in NP137 (3) costs at most eight, so double the preselection tail exponents including polynomial overhead. One needs the ordinary local tails on the rectangular tori here. These counts play no role in the error (1). Even the number of ordinary quaternions can exceed a whole row at logarithmic running.

## 2. A channel from the two records

Let $G$ be their joint law, $G^\otimes$ the product of its own marginals. Use the local kernels $T_X(dx\mid B_X)$ and $T_Y(dy\mid B_Y)$ from the actual projected law, each conditioned on just its own record. With $T=T_X\otimes T_Y$, define
$$
        \widetilde F=GT,\qquad H=F_X\otimes F_Y=G^\otimes T.
$$
Then
$$
         e^{-2\Delta}\widetilde F\le F\le e^{2\Delta}\widetilde F .    \tag{2}
$$

Indeed, condition first on $B_X$. By FB137 (2), the central framed law given the two extreme framed spatial rows has log likelihood ratio bounded by $\Delta$ relative to the central law given $B_X$ alone. The interior specification at fixed extremes is unchanged by conditioning also on $Y,B_Y$. To see this integrate the exterior up to the extreme spatial rows. Both seam labels are outside, so the exterior, including these new observations, only reweights the two extremes. All factors across the internal cuts are accounted for in the buffer integration of FB137. The exterior weights are invariant under rotations of the extreme vertices since the exterior time links are integrated and no opposite observation uses an incident link. This reasoning applies to conditioning via events and hence to regular conditional laws.

Returning to the original central row preserves the likelihood bound. In the tree change of variables rotate incident exterior links as well. Nonroot rotations act transitively on the tree values, with product Haar law independent of the framed field and opposite observations. The root values are fixed. Thus undoing the tree changes on the row is a common random channel. Mixing over the updated extremes proves
$$
       e^{-\Delta}T_X\le {\cal L}(X\mid B_X,B_Y,Y)\le e^\Delta T_X .
$$
By exchange, then averaging out $X$, the analogous bound holds for $Y$ given $B_X,B_Y$. Multiply the conditional inequalities and integrate to obtain (2). This allows fully dependent records, singular conditional pins and all seam posteriors.

For example the relative entropy of $F$ against $\widetilde F$ is at most $2\Delta\tanh\Delta$. Bound $z\log z$ on $[e^{-2\Delta},e^{2\Delta}]$ by its secant and integrate the mean-one likelihood $z$. For $k$ independent replications the pointwise two-sided cost becomes $2k\Delta$ in logs and the relative entropy bound multiplies by $k$. Any fixed polynomial replication budget can therefore be accommodated by a longer logarithmic buffer. A draw from $GT$ uses a true joint record pair and **independent** conditional completions at the respective records. Full conditioning can still have the inverse flag-probability cost of CG137 §7. The unconditioned projected Haar rejection cost there is at most $e^{12\beta MV}$ trials in expectation. These statements give no efficient estimator.

## 3. The open inequality and its payoff

Write $\mathcal A(U,V)=\int\sqrt{dU\,dV}$ in a common dominating measure. Then
$$
 Z_0^{-1/2}\ \ge\ \mathcal A(F,H)\
       \ge e^{-\Delta}\mathcal A(\widetilde F,H)\
       \ge e^{-\Delta}\mathcal A(G,G^\otimes).                       \tag{3}
$$
The first inequality pairs the nonnegative $J$ of norm one with two unit marginal roots. The next uses (2). The last follows by conditional Cauchy under a common kernel. Thus a sufficient **open** target, eventually on the four boxes, is
$$
                 \boxed{\mathcal A(G,G^\otimes)\ge 9/10.}           \tag{4}
$$
An alternative is to reveal $B_X$ and then $B_Y$ in any fixed coordinate order, retaining every pin. With the respective conditional densities $f_i,h_i$ under $G,G^\otimes$, seek
$$
 E_G\left[1\wedge\sum_i\int\frac{(f_i-h_i)^2}{2(f_i+h_i)}\right]
                               \le 1/32.                             \tag{5}
$$
Encode absent coordinates by a separate symbol. The two record laws are equivalent, since the underlying disjoint strips with their coins are equivalent to independent Haar strips with independent coins before taking the local observations. Use conditional dominating measures, including the discrete flags. The bounded potential of GR137 §2 gives affinity at least $1-3.24/32$ in (5). This is slightly below (4), yet both bounds exceed $\sqrt{4/5}$ with room for (1). Either would give $Z_0-1<1/4$. No row suffix has to be appended to (5).

By [GR137 §§3–4](grid137.md) this would give the ordinary bulk pressure estimate there. First take spatial volume to infinity at fixed cutoff and period in that argument. On [DB130](doubling130.md)'s phase, information and tail hypotheses, after physical scaling the centered common fixed-time Gram completion would have lower edge at least $1/(8A)$. This controls arbitrary prior waits there. Neither the records nor that implication establish a nontrivial interacting reconstruction or totality.

**Falsification.** An extra neutral level with physical energy tending to zero gives $\liminf Z_0\ge2$. The retained pair of the zero-deleted massless parity control of GR137 contributes at least $e^{-4\pi M/n}>1/4$ on the smallest cube. Equation (3) excludes both from (4) and (5) when (2) holds with vanishing error. An omitted fair bit shared between the two rows can give independent records even though the rows have affinity $1/\sqrt2$ with their product. It violates (2). Conversely for a symmetric two-state chain of physical mass $\mu>0$ on the circle, use the two entire raw strips as records. Relative to independent stationary strips the two intervening kernels contribute factors $1\pm e^{-\mu(M/2-2W+1)/m}$ divided in product by $1+e^{-\mu M/m}$. This yields affinity approaching one as $\mu A$ grows. These are controls of the test. They are not Wilson estimates.

**Decision.** Attack (4) directly or the signed conditional sum (5) including the flag pattern. A useful next split reveals the second record's ordinary products, then the flags, then each exceptional value. Control the latter two conditional costs without multiplying the unconditional rare-event bound by all sites. [SH137](shell137.md) and CG137 bound many individual forecasts but still pay volume for their sum. The [unequal-width tensor estimate](tensor137.md) retains polynomial decay compatible with a massless spectrum. Reuse the two distinct source records of NP137 §5 and CG137, with independent completions as above. Keep [CR137](critic137.md)'s single-box pressure test as a backup and [EA137](match137.md)–[FO137](extra137.md)'s conditional finite-particle isometries separate. An occupied shell with the required regularity is still missing, and even the isometries allow a massless spectator. [Checks](records137.py) test the channel, perturbation, constants and adverse examples. No independent verification.
