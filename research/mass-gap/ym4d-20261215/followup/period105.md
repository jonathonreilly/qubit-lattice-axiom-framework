# PS105. A rare signal survives successive redraws of overlapping Wilson strips

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working argument on the supplied theory, no empirical or framework premise. Independent verification open.

On one short strip take four spatial placements and two orientations per placement. After each reading redraw **the whole strip** from its conditional law. Every link is omitted at least once in eight steps, whatever the flags. A slow cut of mass $p$ and relative escape $\phi$ over $j$ time steps persists, after one smoothing, at **every intermediate state** of order $j/\ell$ such redraws of a strip of length $\ell$. Conditional failure costs $O(\phi)$ even if $p$ tends to zero arbitrarily fast. This differs from testing several readings on an unchanged path in [OS104](offset104.md). A uniform lower bound on the chance of changing sides in this many redraws remains open.

## 1. One law through a sequence of conditional draws

Let $\Gamma_0\sim\pi$ on a standard Borel space. At step $i=1,\ldots,m$, use a prescribed data channel to draw $A_i$ from $\Gamma_{i-1}$, then draw $\Gamma_i$ independently of the past given $A_i$ from the posterior for prior $\pi$. Each $\Gamma_i$ has law $\pi$. Channels can repeat, overlap and fail to commute. A random schedule independent of the experiment can be conditioned on. For any real $H\in L^2(\pi)$ put $H_i=H(\Gamma_i)$, $B_i=E[H_{i-1}\mid A_i]=E[H_i\mid A_i]$, $d_i=E\operatorname{Var}(H_{i-1}\mid A_i)$. Then
$$
 E(H_m-H_0)^2\le 4\sum_i d_i,                                      \tag{1}
$$
$$
 E\max_{0\le h\le m}|H_h-H_0|^2\le 40\sum_i d_i.                   \tag{2}
$$

Indeed $U_i=H_i-B_i$ are forward martingale differences, while $V_i=H_{i-1}-B_i$ are backward martingale differences. For the latter, the posterior of the preceding state given $A_i$ and all later variables is still its posterior given $A_i$. Each difference has second moment $d_i$. Now $H_h-H_0=\sum_{i\le h}(U_i-V_i)$. Orthogonality in each direction and Cauchy give (1). The squared maximum of forward partial sums has expectation at most $4\sum d_i$ by Doob's inequality, and that of the backward **prefixes** at most $16\sum d_i$, by taking a difference of two reverse sums. This proves (2). These are stationary averages. Starting in a selected rare set is handled below without assuming stationarity under the selection. An adaptive choice made after seeing the state need not obey these estimates.

## 2. Eight actual Wilson channels

Use the isotropic pure four-dimensional SU(2) Wilson action $\beta(1-\operatorname{ReTr}U_p/2)$, $\beta>0$, probability Haar, periodic spatial side $n$ and infinite time at fixed finite $n,\beta$. In the notation of [OW104](tensor104.md), the symmetric transfer divided by its Perron value is $R$ with positive normalized vacuum $\psi$. Its row transition $P(x,dy)=R(x,y)\psi(y)dy/\psi(x)$ is a positive self-adjoint contraction for $\psi^2dx$. Put $r=\|P|_{1^\perp}\|$. Take $\pi$ to be the joint stationary law on a strip $[0,\ell]$ of integer length $\ell\ge1$, **including** the temporal links. Equivalently weight all its links by the Wilson density with half endpoint spatial weights and the two actual factors $\psi$, then normalize.

Choose integer $b\ge4$, $n\ge b^2$. Write $n=kb+q$, $0\le q<b$. Partition each circle into $k$ intervals, $q$ of length $b+1$ and the rest of length $b$, in a fixed order. Use the product grid and four diagonal translates $(a,a,a)$, $a=0,1,2,3$. Each coordinate has disjoint boundary sets across the translates since consecutive boundaries are at least four apart cyclically. In any placement the walls consist of spatial edges with a transverse coordinate on a boundary and temporal edges with some spatial coordinate on a boundary. A temporal link can lie on at most three of the four walls and a spatial link on at most two. As in [OS104 §1](offset104.md), any plaquette touching an off-wall link uses off-wall links of just one box. Varying a strict interior coordinate by one cannot cross a boundary.

For each placement use the exact, uncapped split of [OF104 §1](flags104.md). In each box let $C(x,y)$ be the integrated positive kernel on off-wall endpoint links given the walls. Write $c_1,c_2,c$ for its two margins and total mass under product Haar, $w$ for the supremum of the absolute log cross ratio. Fix $0<\eta\le1$. The zero flag has probability
$$
 \theta(x,y)=e^{-w-\eta}c_1(x)c_2(y)/(cC(x,y)).
$$
It lies in $[e^{-2w-\eta},e^{-\eta}]$ by integrating the cross ratio. Draw flags independently across boxes conditional on the path. Retain walls, flags and, in each one box, off-wall links at just one chosen endpoint. Use two channels for the placement, one retaining the initial endpoint of those boxes and the other retaining the final one. Do not reuse the flags. Each step redraws from the full conditional law given this record, including the likelihood of the observed flags. It does not redraw from the bare action with retained links pinned.

The two endpoint rows $X_0,X_\ell$ are independent given the record. Integrating away interior paths after inserting the flags makes every zero box kernel rank one. Each one box has one endpoint fixed. The two vacuum factors are on their respective sides. Rectangular boxes require no estimate on $w$ for this identity. Consequently for $H=F(X_0)$, a single channel costs
$$
 d_i\le 2D_\ell(F),\qquad D_\ell(F)=\langle F,(I-P^\ell)F\rangle .
$$
In fact the sum of the conditional variances of $F(X_0),F(X_\ell)$ plus the mean square difference of their conditional means equals $2D_\ell(F)$, after averaging. Reflection swaps the two choices of endpoint and preserves the split, so **the two costs together are at most $2D_\ell(F)$**. In $m$ steps consisting of complete eight-step scans in any prescribed orders,
$$
 \sum_i d_i\le mD_\ell(F).                                          \tag{3}
$$
The placements can be shifted by a new common independent origin each scan. Whatever the flags, every link is omitted by at least one channel of each scan. Off-wall endpoint coordinates are omitted when the opposite end is chosen. Their conditional laws have densities, so with probability one every raw link has changed by the end. No independence of the new configuration from the old one follows.

## 3. Relative persistence on the whole scan

For $j>2L$ take the two reflected records, private randomizations and common cut of [OS104 §§2–3](offset104.md). More generally any such pair on the two exterior strips with independent private randomness suffices. Write $I,I'$ for the success indicators, $p=EI\in(0,1/2]$, $p\phi=E[I(1-I')]$, $N=j-2L$, $g(X_L)=E[I\mid X_L]$. The transfer representation gives
$$
 p(1-\phi)=\langle g,P^N g\rangle,\qquad \|g\|^2\le p.
$$
For the short scan strip start its row $X_0$ at the original inner row $X_L$ and take a fresh continuation conditional on this row. Thus the initial scan state is stationary before the selection $I=1$. Set $k_*=\lceil N/2\rceil$, $F=P^{k_*}g$, $H=F(X_0)$. This same $[0,1]$-valued function is used at **every** step. Then
$$
 E(I-H_0)^2\le p\phi,\qquad D_\ell(F)\le(\ell/N)p\phi .              \tag{4}
$$
For the first estimate use $p-\|g\|^2+\|(1-P^{k_*})g\|^2$ and $(1-x^{k_*})^2\le1-x^N$ on $[0,1]$. For the second use
$x^{2k_*}(1-x^\ell)\le \ell x^N(1-x)\le(\ell/N)(1-x^N)$
and $\|g\|^2-\langle g,P^N g\rangle\le p\phi$. In particular the high-frequency error in the initial cut is charged only once.

For the row set $D=\{F>1/2\}$ let $D_h$ denote membership at scan state $h$. By (2)–(4) and the $L^2$ triangle inequality,
$$
 \boxed{\quad
 \Pr\{\exists h\le m:\ \mathbf1_{D_h}\ne I\}
 \le 4p\phi(1+\sqrt{40m\ell/N})^2 .
 \quad}                                                            \tag{5}
$$
Indeed a mismatch forces $|H_0-I|+\max_h |H_h-H_0|\ge1/2$. Divide by $p$ to bound the probability of any loss conditional on the original success. The initial disagreement alone costs at most $4p\phi$. Hence both sides of $D$ have mass at least $p(1-4\phi)$. One may stop at any intermediate state in (5). It does not say that freshly randomized unsmoothed indicators agree simultaneously at all steps.

For the original indicator at the last step, draw a new outer strip and private coins conditional on the last initial row, in the original orientation, yielding $I_m$. Its marginal is the same with $E(I_m-H_m)^2\le p\phi$. By (1) and (3)–(4),
$$
 \Pr(I_m=0\mid I=1)
 \le \tfrac12(2+2\sqrt{m\ell/N})^2\phi .                           \tag{6}
$$
Here the numerator before conditioning is half the mean squared difference by equal marginals. The terminal reading uses a **new** conditional draw. Copies of the initial indicator do not give (6) as an estimator of the disagreement.

## 4. Two sufficient tests and a finite price

If in $m=O(N/\ell)$ steps the stationary probability of visiting both sides of **every** row cut is at least $\kappa>0$ times its smaller mass, (5) implies
$$
 \phi\ge\frac{\kappa}{4\kappa+4(1+\sqrt{40m\ell/N})^2}.
$$
This also holds if $\phi\ge1/4$ directly. In the asymptotic regime of OS104 (1), [OW104 (4)](tensor104.md) now gives a fixed margin for $r^j$. The short length $\ell$ can be chosen independently of the width $L$ used for the outer records.

A direct spectral test avoids the outer approximation entirely. For $m$ a positive multiple of eight let $1-\delta_m$ be the supremum of $E[F(X_0^{(0)})F(X_0^{(m)})]$ on centered real unit row functions, superscripts denoting scan state. This signed return uses the same function at both ends, even for a nonreversible scan. By (1),(3), taking a maximizing sequence for $P^\ell$,
$$
 \delta_m\le 2m(1-r^\ell),\qquad
 r^j\le\exp[-j\delta_m/(2m\ell)].                                  \tag{7}
$$
In particular even $\delta_8\gtrsim\ell/j$ suffices. This controls normalized returns after any prior wait, including tests with vanishingly small nonzero norm, by the spectral theorem. When $aj\to T>0$ with spacing $a\downarrow0$, such a bound would give a fixed physical loss. Passing it to a nontrivial total matched space and establishing the full vacuum remain separate questions.

There is an explicit finite lower bound. Write $V=n^3$, $K=k^3$, $B=12\beta V(\ell+2)$, $J=48\beta V\ell+K\eta$. The strip log density has oscillation at most $B$, since each raw step has action in $[0,12\beta V]$ and the eigenfunction equation bounds the log oscillation of each vacuum factor by $12\beta V$. Assign all faces using off-wall links to their box. The sum of the box action ranges is at most $12\beta V\ell$, so $\sum w\le24\beta V\ell$. The probability of all zero flags is at least $e^{-J}$. Given those flags and walls the density on the other links relative to product Haar is at least $e^{-B-J}$ by oscillation. Each step therefore dominates $e^{-B-2J}$ times the kernel keeping exactly the walls and filling the rest with independent Haar. The eight latter kernels in sequence give product Haar, since no coordinate is always kept. This dominates $e^{-B}\pi$. Thus
$$
                   \delta_8\ge e^{-9B-16J}.                        \tag{8}
$$
Indeed after removing this much independent refresh the remainder, when present, is a multiple of a stationary Markov kernel. This pays a volume exponent and is far below the needed scale. There is no claim that the crude bound improves [TP104](theta104power.md).


## 5. Sampling and controls

The multiplicity $m$ in (5)–(7) is a count of conditional transitions along one trajectory. For one independent replicate of (6) given $I=1$, rejection of original samples until success costs $1/p$ draws in expectation. Continue from that row with a fresh strip and use $m$ fresh posterior draws and a new private terminal experiment. With exact densities and integrals available, one posterior draw by rejection from Haar on the unrecorded coordinates has expected cost bounded by
$$
 \exp[B+J+K|\log(1-e^{-\eta})|].
$$
This uses the global lower likelihood bound for zero flags above and $1-e^{-\eta}$ for each one flag. Absolute envelopes can use any common unnormalized scaling of the vacuum with its known oscillation bound. Exact vacuum values, box integrals, suprema and outer samplers are inputs, not supplied algorithms. To estimate a conditional failure probability $v>0$ to relative tolerance $\epsilon$ with failure probability $\zeta$, $\lceil 1/(v\epsilon^2\zeta)\rceil$ independent complete replicates suffice by the Bernoulli variance. Shared starts estimate a conditional quantity, while independent unconditional starts at the two ends destroy the desired pairing. There is no uniform relative sampling price here.

For a binary row with stationary success mass $p$, take $P=rI+(1-r)\Pi$, $\Pi$ the stationary refresh. Alternately retaining just the first and just the last row of a length-one stationary pair yields return $r^m$ for the centered line at even $m$. Each pair of redraws moves the first row by $P^2$. At $a=1/j$, $m=j$ even, the choices $r=1-1/j$ and $r=1-1/j^2$ have limiting energies one and zero and returns $e^{-1}$ and one. This holds for all $0<p<1$, even after any wait. On the other hand a spatially redundant perfectly copied bit, independent at different times, stays fixed under any redraw retaining one copy in its row. Even a gapped time law need not mix under such a scan. Replacing the copies by independent flips of probability $\epsilon>0$ about that bit gives a full-support example for fixed scan length. If every record includes a copy, each redraw changes the majority with probability tending to zero as $\epsilon\downarrow0$ by comparison with that retained copy in each of the two stationary marginals. These controls change the Wilson law. In particular they preclude using coordinate coverage alone.

The [finite tests](period105.py) and [output](PERIOD105.txt) enumerate wall incidence and compute the maximum in (2) by exact rational propagation on a stationary binary pair with actual rank-one flag split, two full-data placements and two split placements. The displayed controls use floating point only for decimal presentation. A massless Bose gas with constant oscillator removed still has order $(an/\log(an))^3$ modes of bounded energy times period at the [GA30](activation30.md) physical logarithmic period. One extra slow binary line costs at most $\log 2$ in log heat there. The physical rate, dense matching and vacuum are open.

## 6. Reading and transfer of the method

* Continued [the earlier reading](reading-alpoge.md), [TL104 §6](theta104.md), [OF104](flags104.md), [OS104](offset104.md) and [the handoff](sources104-slow.md). Default-branch and open-PR searches for alternating projections, posterior resampling and the quantum union bound found no Wilson version. No priority inference.
* Levent Alpöge with Claude, [original note](https://alpo.ge/remark.pdf#page=4), p. 1, p. 3 n. 4 and p. 4 items 8–10, 12 and 14–16. It sketches multiplicity from a length about $\sqrt X$ chain between definite unitary groups, with separate norm, level and divisibility costs, a common Bessel period and averaging across characters. In the [November mirror][nov], Formalism/SharpRestriction/GrowthBounds/MultisetValuation/YEPEComm.lean 131–185 assumes intertwining, integrality preservation and a duplicate-free list. At each stage the complementary factors commute onto the earlier input. Selected entries cost an inverse prime power.
* Under Development/AbelianVarietyTheory/Proofs in that mirror, DecoratedLatticeProofs/IteratedThetaUnfoldingOfDoubleStepLastTwoSteps.lean 15–43 moves a right translate into a lift, then inducts with the changed test under double-step and last-step laws. TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 alternates the two nonvanishing implications after a bottom input, using even length at least two. DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean 82–149 requires module, decay, local finiteness and family laws. The two-lift expansion supplies one coefficient list before summing over indices, with the $c_I$ and $c_V c_K c_K$ normalizations on the respective sides. Exchanging sums uses vanishing at each shifted argument. These conditional steps alone do not establish equality of unweighted periods.
* Separately, Alpöge, an anonymous collaborator and Claude, [December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), build and ERH target. [December mirror][dec] M40988.lean 12–16 defines the integrated truncated fourth-power kernel. M29208 18–39 gives the nonnegative shares condition, comparison on any finite prime set and displaced truncation. M56340 18–35 invokes five inputs for the $C\ell^{2c+8}/m$ error. M62381 21–49 also uses a scale input, the ceiling of $\sqrt x$ and strict $\delta<1/2$ to absorb logarithms. M98999 47–109 separately charges $12\log(4)X/Z$ and $12\log(4)(X-x')/x'$ for omission and displacement and uses nonnegativity to extend the smaller sum. M13249 24–37 composes these arguments. I did not compare either mirror bytewise to its archives or replay Lean.
* The adaptation keeps one smoothed function and one normalized strip law through different placements. In (3) the sum over both orientations saves a factor two. In (4) the cost of changing the original test is separated from the cost per repetition. No divisibility theorem or arithmetic estimate applies to Wilson. For a different recent comparison see Youngwoo Kwon, [§3 and (34)–(35)](https://arxiv.org/pdf/2610.01121#page=11) on Gibbs and component-wise scans, and Ryan O'Donnell and Ramgopal Venkateswaran, [Theorem 1.3 and proof](https://arxiv.org/pdf/2103.07827#page=2) on Jingliang Gao's projective estimate. Those arguments telescope norm or fidelity losses and apply Cauchy. A flag channel on the raw state need not be a projection. The two posterior draws in §1 give a direct maximal estimate on actual paths without a block contraction assumption.

**Next test.** In (7) compare a row on both sides of one whole eight-step sweep, keeping the common boundary factors in the two orientations. A lower bound of order $\ell/j$ would suffice. Reject a comparison that counts a redraw as independent of its retained walls or postselects a new initial row after inspecting the final one.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
