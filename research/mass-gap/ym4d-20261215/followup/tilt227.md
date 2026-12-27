# ST227. The sharp common radius for tilting Wilson action differences

27 December 2026 UTC. Working argument on ordinary isotropic four-dimensional pure SU(2), probability Haar, face action $H_p=\beta(1-\operatorname{Tr}U_p/2)$, $\beta\ge2$. Use periods divisible by eight, with no aspect restriction. Take the physical transfer $T$ including both half weights and temporal gauge averaging, divided by its actual Perron eigenvalue. Put $L_t=\sum_p z_{tp} H_p$ on spatial plaquettes and $A_t=e^{L_t}Te^{-L_t}$. For each fixed $0<a<1/\sqrt3$ and **all** real arrays with $\max |z_{tp}|\le a$,
$$
 \left\|\prod_{t=1}^n A_t\right\|\le e^{C_a\sum z_{tp}^2},\qquad
 1\le \frac{\operatorname{Tr}\prod_{t=1}^n A_t}{\operatorname{Tr}T^n}
    =E e^Y\le e^{C_a\sum z_{tp}^2},\qquad
 Y=\sum_{tp}z_{tp}(H_p(X_t)-H_p(X_{t+1})).                     \tag{1}
$$
The norm allows any integer $n\ge1$. The trace requires the ordinary period $n$. The small-array input is [GT226 (1)](gram226.md). **Both** conclusions fail for $a>1/\sqrt3$. At equality even the trace conclusion fails on a fixed finite torus as $\beta\to\infty$. The [endpoint argument](endpoint227.md) retains the norm bound at equality and sharpens (5). This threshold concerns high spatial frequencies and cannot supply [GA30.5](activation30.md#limits-and-discrimination).

## 1. Arbitrary sets of faces at every fixed fraction below one

For any finite set $D$ of distinct spacetime faces on this torus,
$$
 E\exp(\theta\sum_{p\in D} H_p)\le e^{C_\theta |D|},
                    \qquad 0<\theta<1.                            \tag{2}
$$
This strengthens [OL222 (5)](link222.md#a-stronger-prefactor-from-simultaneous-face-moments) in the allowed fraction. It holds for finite sets in any translation-invariant infinite Wilson Gibbs law by the disjoint-translate argument there, at fixed coupling and fixed set before the box limit.

Give each **unit four-cube** the possible mark $\exp((\theta/4)\sum_{p\subset c}H_p)$ on its 24 faces. Mark every cube incident to a member of $D$. At most $4|D|$ cubes are used. Every face belongs to four cubes, so the product dominates the desired exponential and full occupancy gives exactly $\exp(\theta\sum_p H_p)$. The log mean for any pattern is bounded by its occupied fraction times the full log mean. Indeed subtract that multiple and maximize over patterns, minimizing the number of disagreeing nearest-neighbor pairs among maximizers. If there is a disagreement, cut between its two cells and on the opposite plane. Conditional on the links in the two planes, the two open halves are independent mirror laws. Each cell mark belongs to its closed half. In particular **keep its own share of each boundary face** in that half's conditional expectation. Cauchy bounds the score by the average for the two reflected doubles. Both doubles must still maximize, but the average number of disagreements decreases. This proves the claim. Full occupation costs $\log[Z((1-\theta)\beta)/Z(\beta)]\le C_\theta W$ for $W$ sites by [PL220x (12)–(13)](critic220x-length.md#5-uniform-verification-of-the-face-input-on-arbitrary-rectangular-periods). As in [MC225 (3)](mixed225.md), split the reduced coupling equally between the triangular and commutator bounds. The factor $1-\theta$ changes the constants in the radial dilation, with $W^6$ still absorbed by the exponential.

## 2. Pay for the two opposite corner decompositions at once

At one crossing transport the next row into the first frame with the crossing links. Call the two rows $x,y$, let $u_p=\sqrt{H_p(x)}$, $v_p=\sqrt{H_p(y)}$, and write $K_e=\beta|x_e-y_e|^2/2$ for the temporal face over the edge. For any set $B$ of spatial plaquettes let $\partial B$ be the **union** of their edges, including internal edges. Then
$$
 \sum_{p\in B}(u_p-v_p)^2\le 12\sum_{e\in\partial B}K_e .          \tag{3}
$$
For each outgoing link at vertex $w$ write $d_e=x_e y_e^{-1}$, using the outgoing orientation even when the stored link has the other orientation. At a corner the distance of the two half paths is
$|x_e^{-1}x_f-y_e^{-1}y_f|=|d_f-d_e|$ by bi-invariance. The full plaquette chord to the identity is the distance between its two half paths joining opposite vertices. The difference of the two chords is bounded in absolute value by the sum of the two corner distances. Square with factor two and **average over the two possible diagonals**. This bounds $(u_p-v_p)^2$ by $\beta/2$ times the sum of the four squared corner distances.

At a vertex the corners are a subgraph of the complete tripartite graph with two rays per axis. Extend $d_e-1$ by zero on unused rays. The sum over the subgraph is at most that over all pairs of six rays, equal to six times the sum of squared distances to their mean, at most $6\sum_{\rm used}|d_e-1|^2$. Each used edge has two ends. This proves (3). Summing a separate four-edge estimate at each plaquette would give 16.

With $s=u+v$ and $d=u-v$ on $B$,
$$
 \tfrac12\sum_B (u_p^2+v_p^2)+\sum_{\partial B} K_e
 \ \ge\ \|s\|^2/4+\|d\|^2/3
 \ \ge\ \tfrac1{\sqrt3}\sum_B |u_p^2-v_p^2| .                   \tag{4}
$$
This uses the same links in both payments, without any independence assumption.

## 3. From the absolute cost to the quadratic bound

For an array supported on $N$ spacetime positions, (4) bounds $Y$ above by $\sqrt3 a$ times the action of at most $6N$ faces. The two spatial halves sum to at most one at each position. Thus (2) gives a log cost $C_aN$. The same cost bounds the log norm. For a slab operator $D=\prod A_t$, use the ordinary trace of $(DD^*)^k$ divided by $\operatorname{Tr} T^{2nk}$ as in [CL225 (1)](cluster225.md). Reflect the tilt with the slab, reversing its sign when the orientation is reversed. Each spatial face at a join still costs at most two half weights, and the number of marked positions is $2kN$. Take the $2k$-th root through $4\mid k$, then $k\to\infty$ at fixed parameters. The bare normalized trace has root tending to one. This proves the estimate even on endpoints of tiny vacuum probability.

Choose conjugate Hölder exponents $p,q>1$ with $pa<1/\sqrt3$. On positions where $|z|>c_{\rm GT}/q$ use the last estimate at tilt $pz$. There are at most $(q/c_{\rm GT})^2\sum z^2$ such positions. On the rest use GT226 at $qz$. Hölder applies to the common positive path integral, taking absolute values of the two unit end vectors for the norm. This proves the uppers in (1). Stationarity gives $EY=0$ for the trace.

## 4. Failure at and beyond the endpoint

Fix any of the allowed tori. Use $z_{tp}=(-1)^t a$ on all spatial faces. Consider the tangent field at identity with zero temporal components and spatial components
$$
 b_i(x,t)=(-1)^{x_1+x_2+x_3} c_t B_i,\qquad
 \sum_{i=1}^3 B_i=0,\qquad
 c_{2j}=1+\sqrt3/2,\quad c_{2j+1}=1-\sqrt3/2 .
$$
Here the $B_i$ are imaginary quaternions. Per spatial site the sum of the squares of the spatial curls is $4c_t^2\sum_{i<j}|B_i-B_j|^2=12c_t^2\sum_i|B_i|^2$. The temporal contribution is $(c_t-c_{t+1})^2\sum_i|B_i|^2$. Hence (4) is attained to quadratic order, including the sign of each tilt. At $a>1/\sqrt3$ the tilted action divided by $\beta$ is strictly negative at a sufficiently small fixed displacement in any of these nonzero directions. The same holds in an open set of positive Haar measure. The unmarked partition is at most one, so $Ee^Y\ge c e^{c'\beta}$. For the norm use even a single positive step with those two rows. Its unnormalized kernel integrated against constant unit ends has the same open-set lower, with crossing links near identity. The original unnormalized Perron value is at most one by the action convention.

At $a=1/\sqrt3$ the tilted action divided by $\beta$ is nonnegative everywhere by (4). Fix a spanning tree to identity as in PL220x. The number of real chart coordinates is $D=3(3W+1)$. Its Hessian at identity has a kernel of dimension at least 18. The twelve constant Lie algebra fields have zero linear curl and are independent modulo periodic gradients by their cycle sums. The six staggered fields above have zero tilted quadratic form and injective linear curl on their parameter space. Tree fixing at first order subtracts gradients, preserving these facts. A null vector for a nonnegative quadratic form lies in its kernel.

Restrict 18 such directions to a ball of radius $\beta^{-1/4}$ and their orthogonal complement to radius $\beta^{-1/2}$. The cubic Taylor term restricted to the null subspace vanishes by nonnegativity for either sign. Every mixed cubic contains at least one complementary coordinate. Thus the full tilted action is bounded there and Haar chart density stays bounded below. The tilted partition is at least $c_W\beta^{-D/2+18/4}$. For the ordinary partition PL220x (12) gives $C_W\beta^{-(D-12)/2}J(c_W\beta)$, where
$J(t)=E\exp(-t\sum_{i<j}|\operatorname{Im} g_i\times\operatorname{Im}g_j|^2)$ for four independent Haar seeds. Just retain pairs $(1,2),(3,4)$. Each costs at most $C/t$ by conditioning on the lengths, using uniform cosine on $[-1,1]$, $1-z^2\ge1-|z|$, and finiteness of the inverse squared length moment in three dimensions. Therefore
$$
                    Ee^Y\ge c_W\beta^{1/2} .                      \tag{5}
$$
All constants in this paragraph may depend on the fixed torus. No such inference is made at a growing physical period.

## 5. Discrimination and decision

For a scalar Gaussian lattice on the same tori use kinetic energy half the sum of squared differences, spatial marks half the squared individual spatial differences and nonnegative mass term. Remove the spatial constant mode at every time in the massless case. The squared spatial gradient has operator bound 12, so (3) on all spatial edges follows directly for the signed gradients, and (4) holds. Write $Y=g^*Bg/2$ in standard normal coordinates. Then $\|B\|\le\sqrt3 a$ and $\operatorname{tr}B=0$ by stationarity. More precisely $B=U^*\operatorname{diag}(z_{tp}-z_{t-1,p})U$ with $U$ the spatial gradient times inverse square root of the precision, a contraction. Thus $\operatorname{tr}B^2\le4\sum z^2$, giving (1)'s trace upper by the log determinant series. At the endpoint the massless staggered mode makes the tilted integral infinite. A mass $M/m$ with fixed $M>0$ gives a positive limiting physical lower edge. With zero mass and spatial side divided by $m$ tending to infinity there are arbitrarily slow nonzero momenta and [GA30.5 fails](activation30.md#limits-and-discrimination). Either behavior passes the strict subcritical bound, even for these **quadratic** marks. Appending a static bit also leaves the ratios unchanged.

The radius decides an actual replication cost. If $2a<1/\sqrt3$, relative variance for estimating $Ee^Y$ is at most $\exp(4C_{2a}\sum z^2)-1$. Divide by squared relative tolerance times failure probability and round up, with at least one independent ordinary period, for a Chebyshev budget. On the staggered pattern with $1/(2\sqrt3)\le a<1/\sqrt3$ the mean is bounded at fixed size while the second moment diverges at least polynomially at equality and exponentially above. Repeating one sampled period is not independent sampling. For conditioning on an event of probability $p>0$, the unconditional upper for a positive moment costs at most an additional $1/p$ on that event. The conditional mean need not be at least one.

**Decision.** Retire extending the same quadratic trace cost past the threshold or inferring the physical rate from its radius. Retain (2) for controlling simultaneous bad regions on incoming states. The remaining problem is to control their share of the actual loss after any wait, including concentration selected by the signal. The physical heat upper, uniqueness and interacting total match remain open. [Exact finite controls](tilt227.py) and [source comparison](reading227.md). Same family, separate context criticism of (2)–(4). No independent or formal verification.
