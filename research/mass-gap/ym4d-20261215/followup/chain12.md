# A finite Ward expansion controlled by one weighted row sum

OpenAI Codex lead with the smooth residual, third iteration and adversarial workers, 15 December 2026. Working argument. We use the pure isotropic four-dimensional periodic Wilson $SU(2)$ measure. The main new bound controls the entire chain of moving-frame errors with one cutoff. Its derivative is part of the estimate. This extends [third12](third12.md) and does not require the localized higher moments for planar squares there.

## Claim and scales

Fix $0<e<1/14$. For every sufficiently large dyadic $m$, let
$$
 \lambda=\sqrt\beta\ge m^{12/7+e},\quad
 R=2^{\lceil(9/7)\log_2 m\rceil},\quad
 \delta=m^{-e/2},\quad T=m^{3+e/2}/\lambda .
$$
The two local sinc marks of [ward10](ward10.md) with $k=12$ have connected covariance at least a fixed $D_0>0$ at separation at least $m$ on every sufficiently large even periodic cube at these parameters. Thus for **every** $\epsilon>0$, all sufficiently large $n$ and any seed passing (J9.1) of [joint9](joint9.md),
$$
                         \beta\le C_\epsilon n^{24/7+\epsilon}.       \tag{C12.1}
$$
This is an upper bound on a passing coupling. There is no assumed seed in the covariance estimate. We have no matching lower bound on the tuning and no physical-scale conclusion at logarithmic coupling.

Use $J=\log(2m)$ and allow constants and fixed powers of $J$ in $\lesssim$. Fix an integer $N>1+4/e$ **before** taking $m$ large. Constants may depend on $N$. Use the grid of (T12.2), enlarging the outer side to a fixed dyadic multiple of $R$ sufficient for a ball of radius $(10N+100)R$ with room to spare. Keep the same offset modulo $16R$ and center up to that offset. Take $L$ larger than ten outer sides and at least $\log\beta$. All sums below run over the needed interior, enlarged to a common patch of radius $(10N+100)R$ if convenient. The grid estimates persist since the coarser seams form a subset of the $16R$ seams. Use the same $w,K,s_x$ and paths as there, in the maximum norm. In particular
$$
 \sum w\lesssim m^3,\quad \sum w s\lesssim m^3,\quad
 \sup K*(ws)\lesssim 1,\quad \sup K*s\lesssim R,\quad
 \sup K*1\lesssim R .
$$
Here convolution always uses zero extension of the summed patch quantity. Enlargements by fixed local offsets cost only constants.

## A uniform estimate in the actual Wilson law

Let $a_x$ be the sum over edges in a fixed neighborhood of $x$ of
$\sqrt{|1-V_b|^2+\lambda^{-2}}$, with $V_b$ the edge in the common frame. Take the neighborhood large enough to majorize both types of $|B_x|$ in (W11.4) up to constants by telescoping. Then
$$
 \|a_x\|_2\le Cs_x/\lambda,\quad
 \mathbb E\sum w a\lesssim m^3/\lambda,\qquad
 \mathbb E\max_z (K*a)(z)\lesssim R^{4/3}/\lambda .                \tag{C12.2}
$$
Centers $z$ may range over the whole patch and its enclosing grid. The first two claims use [signed11](signed11.md). We give details of the maximum, since taking the maximum of pointwise expectations would be invalid.

Work with one edge direction at a time and the **actual** smallest common side $s$ of its endpoints. Bounded shifts of the center and the smoothing floor are harmless. Sum dyadic shells of radius $d$ about $z$, starting at one, using $K\le C d^{-3}$ on the shell. For $s\le d$ a box of side $O(d)$ contains at most $Cd^4/s$ such edges. By triangle inequality its shell majorant has $L^2$ norm at most $Cd/\lambda$. Cover all centers by $O((R/d)^4)$ boxes of side $d$ and enlarge each by a constant factor to include all its shells of this radius. The expected maximum of the majorants is at most the square root of the sum of their second moments, hence $\lesssim R^2/(d\lambda)$. There is also a simultaneous bound $\lesssim d^2/\lambda$ in mean. Indeed every deviation is at most $Cs^2$ times the largest elementary face deviation in an enlarged patch, by area sorting. This largest deviation has expectation $\lesssim 1/\lambda$ by (S11.2) of [stokes11](stokes11.md) at order $O(J)$ on polynomially many faces. The count gives $Cds$ times this maximum. Taking the better estimate at $d=R^{2/3}$ gives the required power throughout.

For $s>d$ there are at most $Cd^3$ edges per shell at each such $s$, so it suffices to control the expected largest deviation. Put $r$ dyadic comparable to $R^{2/3}$. For $s\le r$ use area sorting. For $s>r$ round the three original transverse coordinates down separately to the grids of side $s/2,s/4,\ldots,r$, leaving the normal coordinate fixed. At resolution $t$ there are at most $C(R/s)(R/t)^3$ representatives. At $s/2$ use the $Cs/\lambda$ second norm. At each finer $t$ the difference in deviations from the preceding representative has second norm $\le Ct/\lambda$. Indeed the two tails on each side share the prefix to the corresponding side-$2t$ corner. Close each pair by an ordered transverse displacement of length $O(t)$, and move that displacement across the single normal edge. The two tail loops have segment square-root sums $O(\sqrt t)$ and the strip costs at most $Ct$ elementary swaps. Use (W10.6) and the sorting argument of ward10. At the terminal resolution compare to all actual edges by the same geometry and the crude $Cr^2$ elementary swaps times the largest face deviation. Taking the maximum in the second-moment bound at each resolution costs at most
$$
              C R^2/(\lambda\sqrt{s t})\le C R^2/(\lambda r).
$$
This includes the initial resolution up to constants. All dyadic sums lose at most powers of $J$. This proves (C12.2), including fine changes along a common large seam.

## One restriction for all insertions

Let $S=\sum w a$ and $M=\|K*a\|_{\ell^p}$ over grid centers with $p=\lceil J\rceil$. This is within a constant of the maximum. Take $\chi=\phi(S/T)\phi(M/\delta)$ for a smooth nonnegative cutoff at most one, equal to one through 1 and zero from 2 on. Its missing probability is $\lesssim m^{-e/2}$ by (C12.2). Retain the **original** partition function. On its support,
$$
 \sum w a\le 2T,\quad \sup K*a\le 2\delta,\qquad
 \sum_v K(x-v)a_v K(v-y)\le C\delta K(x-y).                     \tag{C12.3}
$$
The last inequality follows because one distance is at least half $|x-y|$. Thus every intermediate insertion can be summed out at a cost $C\delta$ **at fixed field**. One can retain any subset of intermediate vertices by applying the inequality only in the intervening intervals. The inequality holds also for $x=y$. A terminal insertion with no outgoing kernel costs $2\delta$.

Here are useful derivative estimates. With $D_h$ the outer variation, $|D_h a_v|\le C$ by the path sums in (W11.2), hence
$$
  |D_h\chi|/\lambda \lesssim m^3/(\lambda T)+R/(\lambda\delta).
$$
For a singleton variation $b_y$ of size $CK(\cdot-y)$ in any one color, put
$$
 H_v(y)=\sum_{u\in\mathcal P_v} K(y-u)
$$
with paths and local edges as in third12. Then $|D_{b_y}a_v|\le C H_v(y)$, $\sup H_v(y)\le C$ and $\sup_y\sum_v w(v)H_v(y)\lesssim m^3$. In differentiating either cutoff the entire product rule is supported on $S\le2T,M\le2\delta$. For variable $y$, the derivative of $M$ is bounded by
$$
 C\sum_z \alpha_z\sum_v K(z-v)H_v(y),\qquad
 \alpha_z=((K*a)(z)/M)^{p-1},\quad \sum_z\alpha_z\le C .
$$
These weights, evaluated on the same field, are independent of the choice of variation. This last fact allows the sum in $y$ to precede the maximum bound.

## Uniform smooth residual

Every singleton decomposition uses cutoff radius $R$ and the same common frame. For its residual $q_y$, as in (W11.5), one has
$$
              \mathbb E\sup_y |\langle q_y,F\rangle|
                         \lesssim R^{-1}+\lambda^{-1}.             \tag{C12.4}
$$
Indeed take the aligned square recursion of stokes11 in $L^1$. At an internal size $s$ the product errors times $\lambda$ have first norm $\le Cs^2/\lambda$ by two rectangular second moments. At each generation the areas add. The absolute field sum **after summing with signs on one square** thus has first norm $\lesssim s+s^2/\lambda$ including the leading boundary. More precisely this is the norm of $|\sum_{x\in S'} F_{ij}(x)|$ on any aligned square $S'$ of side $s$. For all centers simultaneously, at size $s\le R$ the dyadic mean coefficients are at most $CsR^{-5}$ and there are at most $C R^4/s^2$ squares over the entire enlarged patch per orientation. Bound by the sum of absolute square sums times the common coefficient bound. This costs $\lesssim R^{-1}+s/(R\lambda)$ at that size. This proof needs no conditional expectation or independence between the residual and previous factors.

## The finite expansion

Use $X,Y,f,h,l$ from signed11 with the present scales, $Y=e^{itX}$, $0\le t\le1$. All link variations have zero Haar divergence by the tree property. Carry out the first step of third12 with multiplier $\chi Y$. The main term in $\mathbb E[\chi Y X]$ is $it\langle Pf,f\rangle\mathbb E[\chi Y]$. Besides the cutoff derivative above, the errors external to the chain are bounded by
$$
  \lesssim m^2(m/R)^{12}+m^3/\lambda^2+m/\lambda+
                  (m^2/\lambda)(1/m+m/\lambda).
$$
These are respectively the packet residual, cube real parts, local derivative and frame derivative from third12. That argument uses only $k\ge3$ for the weight decay and the aligned packet oscillation estimate.

At depth $j\ge1$ a continuing term has $j$ coefficients $B_i$ at $x_i$, a component of $F_{x_j}$, and weights bounded by
$$
                   C_N w(x_1)\prod_{i=2}^j K(x_i-x_{i-1}).
$$
Each $|B_i|\le C a_{x_i}$. At the last site the component of the coefficient matches the color component of the field. This follows inductively by applying the singleton decomposition to that component, then (W11.4) to its two potentials with multiplier $\chi Y\prod_{i=1}^j B_i$. The potentials are deterministic kernels in one basis color. The new field comes with its own contracted coefficient and there are only boundedly many orientation and color choices per step. The cube real terms are discarded each time as in signed11. Index shifts bounded at each step are absorbed in the kernel constants and the local neighborhood. There is exactly one derivative of the current multiplier in a stopped term. No differentiated term is expanded further.

Write $y=x_j$. The absolute incoming mass on the cutoff is at most $C_N T\delta^{j-1}$ by (C12.3). Consequently the costs at depths $1\le j<N$ of the singleton residual and discarded cube terms are respectively
$$
 \lesssim T\delta^{j-1}(1/R+1/\lambda),\qquad
 \lesssim T\delta^{j-1} R/\lambda^2.
$$
Use (C12.4) and the first moment of the maximum of a fixed power of $\lambda|1-Q|$ over the patch, bounded by powers of $J$ by (S11.2). For the cube terms sum the additional kernel at cost $O(R)$. At depth $N$ the entire unexpanded field costs $\lesssim T\delta^{N-1}$ by that same maximum bound. This is why no convergence as the number of steps goes to infinity at fixed parameters is needed.

## All differentiated terms

For a singleton step every differentiation below carries the prefactor $1/\lambda$. On cutoff support the incoming mass density at $y$ is bounded by $C_N m^{-1}\delta^{j-1} a_y$ by summing backwards. For a path point $u$, summing this against $K(u-y)$ therefore gives $C_N\delta^j/m$. In expectation one can instead use $\mathbb E a_y\le Cs_y/\lambda$ to obtain $\lesssim R\delta^{j-1}/(m\lambda)$ for this sum.

* For $D_{b_y}\chi$ use the first bound on each path point for $M$, and the expected bound for $S$ (whose exterior weights are deterministic). The costs are
$$
 \lesssim \frac{R^2\delta^{j-1}}{m\lambda}
       +\frac{m^3 R^2\delta^{j-1}}{m\lambda^2 T}.
$$
Indeed the paths in $H_v$ have length $O(R)$, the weights $K(z-v)$ sum to $O(R)$, the weights $w(v)$ sum to $O(m^3)$ and the $\alpha_z$ have bounded total mass. The expected estimate is never used under a field-dependent choice of center.
* For $D_{b_y}Y$ the local insertion in $D_{b_y}F/\lambda$ equals $db_y$ up to $C K(z-y)a_z$ at face $z$ as in third12. Hence the cost is $\lesssim T\delta^{j-1}/m^2$ by $\|db_y\|_1\lesssim1$, (C12.3) and the packet supremum. For the frame term first retain the sum over path points $u$ of the packet. At $j=1$ use $\sum_x w(x)s_x K(x-u)\lesssim1$ and Cauchy–Schwarz with the face. At $j\ge2$ collapse all interiors of the chain leaving $x=x_1,y=x_j$, at cost $C_N\delta^{j-2}$ by (C12.3). In the remaining expectation use
$$
 \mathbb E[a_x a_y |F_z|]\lesssim s_xs_y/\lambda^2
$$
by the interpolation of (W11.6) at orders $2/(1-1/J),2/(1-1/J),J$. Then $\sum_{x,y} w(x)s_x K(x-y)s_y K(y-u)\lesssim R$. Summing over the path and packet gives respectively $\lesssim m^2 R/\lambda^2$ and $\lesssim m^2 R^2\delta^{j-2}/\lambda^3$.
* The derivative of the last $B_j$ costs $\lesssim T\delta^{j-1}/\lambda$. The same-color zero of (W11.7) gives $|D_{b_y}B_j|\le C a_y$ pointwise. This bound would be false for an arbitrary choice of the singleton color.
* When the derivative hits $B_i$ with $i<j$, the bound is $C H_v(y)$ at $v=x_i$. Collapse intermediate factors by (C12.3), retaining the first, differentiated and last sites. If $i=1$, use $\mathbb E a_y\le Cs_y/\lambda$. If $1<i<j$, use $\mathbb E a_x a_y\le Cs_xs_y/\lambda^2$ on the surviving ends. It remains to bound the two sums
$$
 \sum_{v,y} w(v) K(v-y) s_y H_v(y),\qquad
 \sum_{x,v,y} w(x)s_x K(x-v) K(v-y)s_y H_v(y).                 \tag{C12.5}
$$
Neither estimate assumes a color cancellation.

For the first sum group $|v-y|$ in dyadic shells of size $d\ge1$, including zero. On a shell $\sum_y K(v-y)H_v(y)\le C/d$ by the monotone path argument at the end of third12. Write $M_v(d)=\max_{|y-v|\le2d}s_y$. Then $\sum_v w(v)M_v(d)\lesssim m^3 d$. Indeed on a ball about zero of radius $u\ge m$ seam sizes are at most $C(u+d)$. For $d\le u$ the sites within $O(d)$ of a seam at spacing $s$ number at most $C u^4\min(1,d/s)$ for $s\le Cu$, by counting coordinate lines. Summing with weight $Cs$ gives $\lesssim u^4 d$. For $d>u$ use $M_v(d)\le Cd$. Apply the weight on dyadic shells from $m$ up. Thus the first sum is $\lesssim m^3$.

For the second, uniformly in $v$, $\sum_{y\ {\rm in\ shell}}K(v-y)s_y H_v(y)\lesssim R/d^2$. For the $O(d)$ path points within $4d$ of $v$ use $K(v-y)\le Cd^{-3}$ and $\sup K*s\lesssim R$. For the rest use the tail $O(d^{-2})$ in $H_v$ and the same convolution bound. This gives $\lesssim m^3 R^2/d^2$ after summing $v,x$. Alternatively $H_v\le C$ and
$$
 \sum_{v:\ |v-y|\ {\rm in\ shell}} K(x-v)K(v-y)\le C d K(x-y).
$$
To see this, bound one factor by $C K(x-y)$ according to which distance is larger, and sum the other on a ball of radius $2d$ at cost $O(d)$ even if its center is shifted. This gives $\lesssim m^3 R d$. Taking the better bound at $d=R^{1/3}$ yields $\lesssim m^3 R^{4/3}$ in total. Including the prefactors, the two costs from (C12.5) are at most
$$
      \lesssim m^3\delta^{j-2}/\lambda^2,\qquad
      \lesssim m^3 R^{4/3}\delta^{j-3}/\lambda^3
$$
in the respective ranges. Coincident sites are included.

## Conclusion, controls and source use

The largest displayed power of $m$ is at most $-e/2$. For example $R^{4/3}/(\lambda\delta)$ and $T/R$ are both of order at most $m^{-e/2}$. The terminal cost has exponent at most $9/7-e/2-(N-1)e/2$. Thus
$$
 \left|\mathbb E e^{iX}-e^{-\langle Pf,f\rangle/2}\right|
                       \lesssim m^{-e/2}.
$$
Indeed integrate the scalar characteristic equation for $\mathbb E[\chi Y]$ starting from $\mathbb E\chi$ and pay the missing probability again. Apply the two independent unit-color averages on **one** field from ward10. Its positive limiting scalar cross covariance for fixed $k$ gives the asserted lower bound for the two bounded gauge-invariant marks, since the common trunk cancels in each norm. Their supports do not grow with $N$. For (C12.1) choose $2e<\epsilon$ and take the first dyadic $m\ge A n$ for fixed $A$ with $e^{-A}<D_0/2$ (here the exponential denotes the natural exponential). Send the even period to infinity at fixed $n,\beta$ as in (L9.1). A passing seed at $\lambda\ge m^{12/7+e}$ would violate that upper correlation estimate. All constants may deteriorate as the exponent slack shrinks. This argument neither reaches the endpoint nor permits a coupling-dependent number of insertions at fixed $m$ with the same constants.

The [rational and combinatorial checks](chain12.py) exercise the powers, nested labels, weighted kernel products and failing choices of radius and depth. At zero slack the residual estimate wants $R\gg m^3/\lambda$, while the row bound wants $R\ll\lambda^{3/4}$. This explains the exponent in this proof. The failure of these two estimates at a smaller coupling is no impossibility theorem.

The precise source record and qualifications are in [third12](third12.md), [reading-openai](reading-openai.md) and [reading-alpoge](reading-alpoge.md). The shared-label count in (C12.2) uses one common choice for the two endpoint labels. At a spacing $s$ and finer resolution $t$ the normal bit pattern fixes the seam residue, leaving at most $C(R/s)(R/t)^3$ choices, with the parent a deterministic restriction. It is important here to pay the norm loss on the still-free low bits. The group-code rank alone is insensitive to the Wilson weights. Unlike the arithmetic comparisons we have no divisible minor, height or simultaneous place law. The repeated common-integral test motivated by the separate iterated-lift approach uses the original normalization throughout. Each further interior summation earns $C\delta$ on the restriction, with bounded multiplicity per step. There are up to $j$ choices of differentiated factor, accounted for inside constants depending on $N$. In particular it would be wrong to raise an unconditional one-factor saving to the $j$th power.

For $h$ independent normalized Wilson samples the tensor product characteristic error costs at most $h$ times the one-sample estimate by telescoping, and their discarded probability is at most $h\mathbb E(1-\chi)$. Copying the same field leaves one bad event and changes the frequencies by addition, so neither comparison gives a free gain in depth. In the massless Gaussian exact-form control of ward10 the characteristic equation is exact, with no transport chain. It too has the positive separated packet signal at every large scale. The new bound restricts the scale at which the Wilson dynamics can cease to exhibit that signal. It does not establish confinement, existence or matching of a nontrivial continuum field, vacuum uniqueness for that field, or a strictly positive physical gap, even for this group.

Next try to gain transverse cancellation in (C12.4), where the absolute sum over parallel planes loses all averaging, or reduce the cost of taking the maximum over disjoint boxes in (C12.2). Both issues concern the original coupled Wilson law.
