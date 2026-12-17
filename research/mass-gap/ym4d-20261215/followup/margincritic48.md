# MG48. Testing the thin resamplings and the final margin

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, margincritic48. Same-family exploratory critique of [OC48 §2](pressurecritic48.md), frozen SHA-256 prefix abea58e1730218df, for [OU48 §1](outside48.md), 36b5a88cd76cc533. I recover (B)–(C) on the stated Wilson inputs at [1442c56c](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/1442c56c61e969bf48dd42a8d426f6962e0afde6). This addresses the change in chart scale only. No independent verification or empirical premise.

## 1. Two losses that need not accumulate

Retain OC48 notation for ordinary four-dimensional Wilson SU(2), probability Haar, half trace, $\lambda=\sqrt\beta$, $\ell=\log(2\lambda)$, $K=\lceil\ell\rceil$ and fixed $p\ge2$. For $\lambda^{3/4}\le H\le C_0\lambda/\ell^b$ the period margin in [SR40 (1)–(2)](surface40.md) fits because $\sqrt\lambda\le H$. In [AF41 §1](averagedframe41.md) the spread of the translated frames costs $O_{\log}(\sqrt H/\lambda+H^2/\lambda^2)$, each averaged edge $O_{\log}(1+H/\lambda)$ in scaled units, and the fixed-point ratio $O_{\log}(H/\lambda)$. Only this existence argument is needed. For the reference use [RL40 §1](relative40.md) and the logarithmic-order Poincaré iteration in [BC43 §2](cross43.md). Thus one can choose the maximum exponent first, then the chart exponent $a$, then $b$ large enough for the Hessian and extension estimates in [SH40 §§2–3,5](shield40.md) to have relative error at most $\ell^{-60}$. All discarded tails have the original polynomial moment controls.

For a thin triple take $u\asymp t/K$ with a small fixed prefactor. Let $P_I$ be the open energy projection onto variations supported in $I$. Let $\chi$ equal one on $I$ and its neighbor layer, vanish outside $I^+$, and have gradient bounded by $C/u$. The harmonic extension $h$ of the old discrepancy $W$ satisfies
$$
 P_I W=P_I(\chi W),\qquad
 \chi h=(1-P_I)(\chi W),\qquad E(\chi h)\le CK X_t(W,I^+).
$$
The first equality follows by testing the nearest-neighbor Laplacian against variations in $I$. The neighbor layer matters. For the coupled difference $W_s$ at diffusion time $s$, one has $\chi W_s=\chi h+(W_s-h)$. Thus the near drift costs only $C\ell^{-60}(K X_t(W,I^+)+E(W_s-h))$.

In [MW44 §4](matching44.md) every further unanchored convolution costs $O_{\log}(H/\lambda)$ on a segment of polylogarithmic maxima. Restoring [OA40 (3)](annulus40.md) adds a bounded matrix times the root row. Restrict the **columns** to $I$ and the rows to endpoints on the support of $1-\chi$, choosing the flat portion of $\chi$ of width at least $u$. Each such row costs $C/u$ in counting second norm since both that endpoint and the anchor are separated from $I$. Thus [WB43 (5),(7)](bccheck43.md) give a far drift cost $O_{\log}(K H^2/\lambda^2)$ in $L^p$ by the $Ct$ testing norm. This is below $\ell^{-60}$ on increasing $b$. At every fixed diffusion time the two conditional marginals are stationary. SH40 §5 bounds the averaged failure uniformly over the cubes using one global chart cutoff. Minkowski against the damping kernel needs no simultaneous-in-time success. Restoration gives OC48's first bound with $e=W'-h$.

For $d=0,1,2$, a pole difference of the cut Green identity in SH40 (19) represents $\nabla^d h(z)$ by deterministic coefficients bounded by $C u^{-4-d}$ on a ball of radius $O(u)$, for each pole away from the boundary. Use the same cutoff for all poles in the difference stencil. Apply [MW46 (2)](matching46.md) at order $p$ as in [MC46 §1](mwcritic46.md) to the **restored** $W'$, and SH40 (4) to $e$. At each such $z$ this gives
$$
 \|\nabla^d h(z)\|_p\le C_p u^{-1-d} L,\qquad L=B+\|E(e)\|_p .
$$
Minkowski in $L^{p/2}$ on the squared counting sums for $d=0,1$ gives the next discrepancy at cost $C_p K^2 L$. For suprema apply the identity again on an intermediate cube. Hölder in the ball bounds every pole by $C_p u^{-d-4/p}$ times the counting $p$-norm of $h$ on that cube. Its probability $p$-norm is at most $C_p t^{4/p}L/u$ by the preceding pointwise estimate. The resulting scaled bound is $C_p K^{1+d+4/p}L$, enough for (B).

The recurrence is therefore $X_{\rm next}\le C_p K^2 B+\ell^{-45}X$ eventually. From an initial $O_{\log}(H^2)$ this gives $X\le C'_p K^2 B$ after $K$ steps. The last triple at $u\asymp t$ gives (C) by the same estimates and an ordinary width-$ct$ cutoff. Its leading constant is independent of fixed $D$. At $t<K^2$ the direct price $O_{\log}(t^3/\lambda)$ is $O_{\log}(t/\lambda)$. In MW46 (5) the count $(b'/t)^3$ times the weight ratio $(t/b')^2$ thus costs only $O_{\log}(b'/\lambda)(B+D^2T_R)$ on each error level. This leaves $D^{-3}D^2$ on the reflected harmonic term as required. [MW47 (8)](matching47.md) uses at most order eight for this discrepancy.

## 2. A thin margin really loses powers in the harmonic estimate

Test just the deterministic ball bounds and harmonicity in the preceding step. Set $t=Ku$, $u\ge K\ge4$ integers, $s=u/(u+1)$, $\cos\theta=1-1/[u(u+1)]$. Take one scalar link component
$$
 h_4(x)=u^{-1}s^{|x_1|+|x_2|}\cos(\theta x_3)
$$
and the others zero. It is harmonic where $x_1,x_2>0$ since $2(s+s^{-1}-2)+2(\cos\theta-1)=0$. Use a side-$t$ cube there with the other two coordinates centered about zero. On every radius-$r$ ball the absolute sums of $h$ and $dh$ cost at most $C r^2\min(r,u)^2$ times $1/u$ and $1/u^2$ respectively, by two geometric sums and the first-difference bounds. Thus all value tests at $r^{-3}$ and curl tests at $r^{-2}$ are bounded uniformly. Yet at $(u,u,0,0)$
$$
 t^{1+d}|\nabla_1^d h_4|=K^{1+d}s^{2u+d}\ge K^{1+d}/32,\qquad 0\le d\le2
$$
for forward differences. The bound uses $(1+1/u)^u\le e$ and $s\ge4/5$. At depth $\lceil t/4\rceil$ along both axes the exponential instead beats each displayed power of $K$. Thus one cannot obtain the lossless suprema from the last thin triple's deterministic tests alone even with zero remainder. This example makes no assertion about occurrence in the Wilson law.

[Exact controls](margincritic48.py) solve the interior projection equations with and without the neighbor collar and evaluate the harmonic example by rational cosine recurrence. Omitting the collar changes the projection by $151/8$ in maximum norm in that test. [Output](MARGINCRITIC48.txt).
