# DF121. Dyadic frames for two returning Wilson boundaries

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, theta121. Exploratory proof using [RA37 (1)](angle37.md), [TH120](theta120.md) and [RB120](ribbon120.md) at `f3bfa84d72fc304399353dce7b40dd02b8425221`. Independent verification open. The physical gap, unrestricted decision estimate, interacting match and vacuum identification remain open.

## 1. A rank estimate on the actual transfer

Use the isotropic four-dimensional pure SU(2) Wilson action with cost $\beta(1-\operatorname{ReTr} U_p/2)$, probability Haar, both magnetic halves, $\beta\ge2$ and dyadic spatial side $s\ge8$. Use either the ordinary transfer or the neutral one throughout with actual center flips in the temporal transports as in [round 119 §1](sources119-slow.md). Write $R=B^* B$ with top one, $r$ for its first level below the top, $Z_j=\operatorname{Tr} R^j$, and
$$
 W_i=(X_i+g_i X_{i+1})/2,\qquad z_i=W_i+G_i/(2\sqrt\beta)
$$
as in TH120. Here $g_i$ brings row $i+1$ into row $i$'s frame, and the $G_i$ are private standard Gaussian vectors. For a measurable binary decision $H$ on the noisy row let $a_H=\|B^*1_H B\|$. At every dyadic $1\le b\le s/8$, with absolute positive constants,
$$
 P_b=\beta/b^2+\log^2(2b)+\beta e^{-c\beta/b^2},\qquad
 1-\min(a_H,a_{H^c})\ge \tfrac14 e^{-C k P_b}                      \tag{1}
$$
whenever $H$ reads only a fixed rank-$k$ real linear projection of $z$. No invariance is required in (1). For sufficiently small absolute $c_0$ use the largest such $b$ below $c_0\sqrt{\beta/\log(2+\beta)}$, using one if necessary. Then $P_b\le C[\log^2(2+\beta)+\beta/s^2]$. This improves the $O(k\beta^{1/3})$ exponent of RB120 when that scale fits and the side is sufficiently large.

For integer $L\ge1$ and arbitrary nonnegative invariant unit endpoints $f,g$, also neutral in the neutral case, let $Q_f$ be the length-$L$ open Wilson path with $f$ at both ends, normalizer $b_f=\langle f,R^L f\rangle$, and likewise for $g$. Put $\ell=L^{-1}\log(1/(b_f b_g))$. For $F_i(D_i)$ the affinity of the laws of $D_i z_i$ under these two probabilities, each deterministic $D_i$ of rank at most $k$, we have
$$
 \frac1L\sum_{i<L} F_i(D_i)\ge
 \exp\{-C k[P_b+\ell b^2]\}.                                      \tag{2}
$$
For $\ell>0$ capping the choice of $b$ additionally at $(\beta/\ell)^{1/4}$ gives exponent at most $C k[\log^2(2+\beta)+\beta/s^2+\sqrt{\beta\ell}]$ when $\ell\le\beta$. For $\ell>\beta$ the same weaker conclusion follows from the trivial unit bound on each midpoint norm per link and the common gauge argument below. For the full reading $k=12s^3$, (2) lower bounds the cosine $\langle f,R^L g\rangle/\sqrt{b_f b_g}$ by [TH120 (8)](theta120.md). A projected affinity cannot be substituted for the full affinity in that comparison.

## 2. Endpoint estimates from a sandwich

On an incoming spatial row let $Y=\beta |1-U_{\partial D}|^2/|D|$ for an axis rectangle of positive side lengths below $s$ and area $|D|$. Write $M_h$ for multiplication by $h$. [RA37 (1)](angle37.md) gives $\|R^{1/2} M_{\exp(2cY)} R^{1/2}\|\le C$ with sufficiently small $c$. Conjugation between stationary and Haar spaces commutes with multipliers. The physical and neutral restrictions commute with this contractible mark and have the same top as the ordinary positive ground state. Hence
$$
 \|M_{\exp(cY)}R\|^2=\|R M_{\exp(2cY)} R\|\le C .                  \tag{3}
$$
Here the two outer half powers contract. This step uses the squared mark. A bare expectation against the squared arbitrary endpoint is unavailable.

For each $i$ put $M_i(f)=\max_D E_{Q_f}Y(X_i)$ over these rectangles. Choosing a maximizer separately at each time before sampling and multiplying the marked transfer norms gives
$$
 \sum_{i<L} M_i(f)\le C[L+\log(1/b_f)] .
$$
For the selected rectangles $D_i$ the expectation of $\exp(c\sum_i Y_{D_i}(X_i))$ is at most $C^L/b_f$. Jensen gives the claim. Likewise $\sum_i\max_e E_{Q_f}|X_{i,e}-W_{i,e}|^2\le C[L+\log(1/b_f)]/\beta$ by the mixed-face estimate of TH120 §3. In the one-bond case with $b_f\ge1/2$, (3) directly gives $E_{Q_f}e^{cY}\le C$. The same conclusions apply to $g$.

## 3. Covariant interpolation before normalization

Fix $x=X_i$. Write $T_{vu}$ for the ordered product from $v$ to $u$ on a straight segment, inverse for reversal. It acts on a quaternion at $u$ by left multiplication to give one at $v$. Put independent standard four-dimensional Gaussian quaternions at the sites of the spacing-$b$ grid, independent of the field. Call the section $U$. For $h=b,b/2,\ldots,2$ bisect the grid directions successively in order $1,2,3$, leaving all old values unchanged. At a new midpoint $v$ between old neighbors $a,a'$ put
$$
 U_v=(T_{va}U_a+T_{va'}U_{a'})/2 .
$$
A change $x_{vu}\mapsto p_v x_{vu}p_u^{-1}$ and seed rotations by $p$ give $U_v\mapsto p_v U_v$. All calculations use the same seeds through the refinement. Conditional on $x$, $E_{\rm seed}|U_v|^2\le4$ by convexity.

Let $e_h$ be the largest $L^2(Q_f\times{\rm seeds})$ norm of $U_v-T_{vu}U_u$ along an edge of the uniform spacing-$h$ grid. At a bisection, the discrepancy along either new half edge has exactly half the norm of the old discrepancy, by straight composition. In a transverse direction, an edge between two new midpoints $v,u$ uses two matched old edges $a_\pm,a'_\pm$ with $a_\pm$ adjacent to $v$ and $a'_\pm$ adjacent to $u$. Expand its discrepancy as the half sum over signs of
$$
 T_{v a_\pm}(U_{a_\pm}-T_{a_\pm a'_\pm}U_{a'_\pm})
 +(T_{v a_\pm}T_{a_\pm a'_\pm}-T_{vu}T_{u a'_\pm})U_{a'_\pm}.
$$
The second coefficient is a rectangle chord of area at most $h^2$. The conditional seed bound controls the product even when the transports and the coefficient of a seed are dependent. Its norm costs at most $2h\sqrt{M_i(f)/\beta}$. Old transverse edges are unchanged. Tracking each direction through the three bisections gives
$$
 e_{h/2}\le e_h/2+C h\sqrt{M_i(f)/\beta},\qquad
 e_1\le C[b^{-1}+\log(2b)\sqrt{M_i(f)/\beta}],                    \tag{4}
$$
since $e_b\le4$. The exact half factor is important.

**Avoiding a small denominator.** Expand $U_v$ by following the refinement backwards, choosing either parent with probability $1/2$ at each actual midpoint. This is a finite convex expansion. The resulting path $\gamma$ ends at one of at most eight coarse vertices $y$, as its absolute travel in each coordinate is at most $b-1$. Use a common lift around $v$. There is at most one segment per axis of each length $1,2,\ldots,b/2$ in the dyadic list. Put
$$
 d_v(x)=E_\gamma |T(\gamma)-T^0_{vy}|
$$
where $T^0$ uses the signed net displacements in coordinate order. This function is invariant under row gauges and center flips since each pair of paths has identical endpoints and winding. Sort the original segments by axis via adjacent swaps, keeping segments separate until sorting is complete. Consecutive opposite steps then cancel exactly. Each swap changes the transport by a rectangle chord, with area the product of the two lengths. Since each pair swaps at most once,
$$
 \sum_{\rm swaps} \sqrt{|D|}\le
 \left(\sum_{\rm segments}\sqrt{\text{length}}\right)^2\le C_1 b.
$$
The rectangles can depend on the entire parent path and swap order. These are chosen without using $x$. Thus $d_v/(C_1 b)$ is bounded by a convex combination of $|1-U_{\partial D}|/\sqrt{|D|}$ with weights from the path probabilities and $\sqrt{|D|}/(C_1 b)$, padding with zero. Convexity of $u\mapsto\exp(c\beta u^2)$ on $u\ge0$, positivity of the kernel and (3) yield
$$
             \|M_{\exp(c_2 t d_v^2)}R\|\le C,\qquad t=\beta/b^2 .  \tag{5}
$$
No independence of the swaps, seeds in repeated paths, or Wilson positions has been used.

Write $U_v=\sum_y A_{vy} G_y^{\rm seed}$, with quaternion coefficients obtained by adding the weighted transports to each seed. Replacing each transport by its canonical path gives sum of coefficient lengths one, so $\sum_y|A_{vy}|\ge1-d_v$. Conditional covariance is $\sigma_v^2 I_4$, $\sigma_v^2=\sum_y|A_{vy}|^2\ge1/32$ off the bad event $J_v=\{d_v>1/2\}$. By (5) its one-bond probability at $b_f\ge1/2$ is at most $C e^{-c t}$. For length $L$ use
$$
 e^{c_3 t 1_{J_v}}\le 1+ e^{-c_3 t}e^{c_2 t d_v^2},\qquad c_3=c_2/8 .
$$
The marked norm costs at most $1+C e^{-c_3t}$. Taking one maximizing vertex per time as in §2 therefore gives
$$
 \frac1L\sum_{i<L}\max_v Q_f(J_v(X_i))\le
 \frac C t [e^{-c_3t}+L^{-1}\log(1/b_f)] .                        \tag{6}
$$
For $t<1$ use the trivial unit bound on the first term as needed.

Set $q_v=U_v/|U_v|$, taking any unit quaternion at zero, and $x'_{vu}=q_v^{-1} x_{vu} q_u$. Conditional on $x$ with $J_v$ absent, the conditional mean of the squared normalized discrepancy on this edge costs at most $C E_{\rm seed}|U_v-x_{vu}U_u|^2$. Indeed it is bounded by $4|U_v-x_{vu}U_u|^2/|U_v|^2$ almost surely. Regress the difference on $U_v$, writing it as $A U_v+Z$ with independent centered Gaussian residual. The expectation of the ratio without four is $\|A\|_{\rm HS}^2/4+E|Z|^2/(2\sigma_v^2)$ by the inverse squared radius in dimension four, also valid for a singular residual. On $J_v$ simply pay four. Rotate $W_i$ by the same frame. The mixed differences are preserved. From (4), (6) and §2,
$$
 \frac{\beta}{L}\sum_{i<L}\max_e E_{Q_f,{\rm seed}}|W'_{i,e}-1|^2
   \le C[P_b+b^2 L^{-1}\log(1/b_f)] .                             \tag{7}
$$
Here $\log^2(2b)\le C b^2$. The direct one-bond estimate when $b_f\ge1/2$ gives $C P_b$ without the logarithm of the return.

## 4. Common gauge, decisions and replication

Couple the two means using separate paths and seeds, followed by **one common** independent Haar gauge at each vertex of the selected row. This restores the marginal laws by gauge invariance for any choice of the previous frames. For the resulting difference, conditional on the pre-Haar fields, distinct edges have zero cross moment by a vertex sign. Each block is its squared length times $I_4/4$ by left Haar invariance. There are no parallel edges with identical endpoints. Replace each $D_i$ by orthonormal rows spanning the same row space. This preserves both measurable readings and affinities on their ranges. Equation (7) bounds the time average of $\beta E|D_i(W_i-\widetilde W_i)|^2$ in this coupling by $Ck(P_b+\ell b^2)$. Affinity of the projected Gaussian mixtures is at least the coupled mean of $\exp(-\beta |D_i(W_i-\widetilde W_i)|^2/2)$ by Cauchy on the mixing variable. Jensen proves (2).

If both $a_H,a_{H^c}\ge1/2$, use their respective nonnegative unit top vectors in the one-bond formula. The kernels are positive, compact, and projected on the physical subspace on both sides. Both returns are at least $1/2$ since $B^*1_H B\preceq R$ and likewise for the complement. The two success probabilities are $a_H/b_f$ and $a_{H^c}/b_g$ by Gaussian completion, including the center in the neutral law. Thus their projected affinity is at most $2\sqrt{1-\min(a_H,a_{H^c})}$ by Cauchy on the two decision cells. Apply the one-bond bound after (7). The other case is immediate, proving (1).

For example, at $s=m^{12}$ and the **unproved benchmark** $\beta\asymp\log m$, both losses cannot be $O(1/m)$ if $k=o(\log m/(\log\log m)^2)$. The same rank cost in (2) holds at the [TH119](theta119.md) qualifying returns with $L\gtrsim m$, since $\ell=O(\log m/L)$ there. Nonlinear decoding of these fixed readings is arbitrary. This statement covers subspaces fixed before seeing the row.

For a specified invariant decision in this class on the true $2L$ circle, let $p_H$ be the probability that all first $L$ auxiliary observations fall in $H$ with independent Gaussian noises conditional on the path. For even $L\ge4$,
$$
 Z_{2L}\min(p_H,p_{H^c})\le Z_L\exp[-(L/4)e^{-C k P_b}]
$$
by the marked trace in [TH120 (9)](theta120.md). The same upper times $e$ applies to the log events in TH120 (2). At the example rank and $L\gtrsim m$, this suppresses the restricted test if separately $\log Z_L\le m^{1-\eta}$ for some fixed $\eta>0$. No such heat input has been proved. Without it one still has the unconditional norm loss (1). Applying (1) at full rank to the nodal decision of TH120 gives $1-r\ge \frac14 e^{-12 C s^3 P_b}$, which is far too small.

For $N$ independent whole circles two frequencies have simultaneous errors at most $\epsilon\max(p,1/B')$ for their respective probabilities $p$, with failure probability at most $\alpha$ if $N\ge2B'/(\alpha\epsilon^2)$ and $B'\ge Z_{2L}$. This uses Bernoulli variance and a union bound as in TH120 §4. Each draw can use full rejection at expected proposal count at most $\exp(24\beta Ls^3)$, retaining all links and independent reference flips if neutral, then $12Ls^3$ independent scalar Gaussian draws and $L$ evaluations. The frame seeds are proof variables. This gives no free normalizer, supremum over decisions, or gain from treating positions on the same circle as replicas.

A collapsing hidden sign still matters. Append an independent symmetric two-state transfer with eigenvalues $1,\rho=\exp[-1/(mS)]$, $S=s/m\to\infty$, using its positive-entry square root for the auxiliary channel. This is a comparison outside pure Wilson. Every Wilson-only projection retains (1) because its marked transfer tensors with an operator of norm one. The hidden decision itself has both norms $(1+\rho)/2$, the diagonal of that two-state transfer. At $L=o(mS)$ the unrestricted TH120 (9) test is at least $\rho^{2L}\to1$ and the ratio after any wait on the sign is $\rho^{\lfloor mt\rfloor}\to1$ over fixed physical time $t$. A decision distributed through many coordinates of the actual pure model is still possible. Next test whether resampling a random subset of the coarse seeds can localize an unrestricted nodal reading while preserving its two small errors. The seeds alone do not randomize an invariant sign.

## 5. Reading and scope

For prior art compare Ilya Chevyrev, [Yang–Mills measure on the two-dimensional torus as a random distribution, §4.1, Fig. 3, pp. 20–22 and Theorem 4.12](https://arxiv.org/pdf/1808.09196#page=21). The first stage there halves the coarse Lie algebra element, the next uses neighboring plaquette logarithms. Its two-dimensional deterministic assumptions are separate. Here one interpolates a linear quaternion section in three spatial directions and postpones normalization. Searches for multiscale gauge interpolation and rectangular holonomy in the repository default branch, open PRs and literature, and inspection of the active record led to RA37, TH120, RB120 and that comparison. No priority claim.

Reopened [the reading record](reading-alpoge.md), [TH120 §5](theta120.md), [Levent Alpöge's November outline](https://alpo.ge/remark.pdf) pp. 1, 3 n. 4, 4 items 8–10, 12, 14–16, and selected proof steps in the two mirrors cited there. Square-root chain length for multiplicity, norm versus divisibility, a shared Bessel period and character averaging are separate ideas in the outline. In the unofficial November mirror at `dfb571ff830b527224f1af09b00c7cccfc3b7ab3`, [weighted kernel chains lines 24–45 and 59–74](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Formalism/ThetaLiftIndependence/Statement.lean#L24-L74) keep intermediate weights and multiply denominators under explicit subring hypotheses. IsotypicCorollary 28–33 includes a small-level rank equality. IteratedThetaUnfoldingOfWeilDatumDescent 15–16 invokes double unfolding and rank-zero Fubini. BesselPeriodAscentOfTowerRungs 15–41 uses both rung advances and an even top. [SeeSawDoubleStepLinearRelationsPeriods 90–149](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean#L90-L149) keeps both scalar factors, establishes rapid decay and uses one finite support before interchanging the sums. For (5) the averaging weights must likewise be fixed before the field. They sum to at most one after division by $C_1 b$. Counting all paths as separate evidence would be false.

For the separate Alpöge–Anonymous–Claude December argument see the [archive listing](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and [unofficial source mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). Reopened M40988 12–28, M29208 18–39 and 50–58 for the integral and nonnegative shares, [M56340 291–328](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M56340.lean#L291-L328) for the singleton comparison before positive weighting, M62381 21–48 for strict exponent slack and ceiling of the square root, M98999 68–105 for the cutoff and displacement split, M13249 24–37 for their conditional assembly. Here (3) first controls individual rectangles and then (5) uses positive shares. The proof owes its quantitative gain to the dyadic sum of square roots and the Wilson endpoint estimate. No arithmetic result is a premise. No archive identity check, formal replay or independent audit. [Finite diagnostics](frame121.py) only.
