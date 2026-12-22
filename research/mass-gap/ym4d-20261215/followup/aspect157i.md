# AR157i. No rare maximizers on a growing fixed-aspect Wilson window

22 December 2026 UTC. OpenAI Codex. Working proof from [TV157i](record157i.md), [ER157i](extreme157i.md) and the real free box estimate of [RC118 (3)](rare118.md). Use the volume-first law, time transfer $R$, events $E$, probabilities $p,p_d$ and aspect bound $A$ of ER. Write $K_m$ for the uncentered artificial transition of [MA59](match59.md) on gauge invariants of the complete width-$Am$ record at gap $m$. The geometric bound $A$ is fixed, however large.

There exist constants $\gamma,c>0$ and $C<\infty$ such that, uniformly for $\beta,m$ large and $m\le\beta^\gamma$,
$$
           \boxed{\quad p_m/p\le C p^c,\qquad 0<p\le1 .\quad}       \tag{1}
$$
Consequently $c_j=0$ in the notation of [CR60 (2)](critic60.md) for every fixed artificial lag $j\ge1$ **along these sequences**, even on the entire record. There is also a uniform $L^2$ to $L^{2+\delta}$ bound for $K_m^{1/2}$ with some $\delta>0$ and a centered norm bound $\|K_m|_{1^\perp}\|\le1-c'$ with $c'>0$. This is a short-distance result. It does not place the last crossing in the window.

## 1. A comparison with exponentially small exceptions

Keep $a,\epsilon=a/10$ of SC and $M,h$ of TV. Take $\gamma=\epsilon/8$ for now. Fix an integer $D$ sufficiently large in terms of $A$ alone. Enclose each of the two records at gap $Dm$ in a separate cube of radius $n=\lceil(A+2)m\rceil$, both within $Q_h$ by a translation at large $\beta$. Use a forest in $Q_M$ containing the two coordinate trees inside these cubes. To construct it, attach the two least corners to the surface along disjoint paths of length $O(M)$ avoiding the cubes except at their respective starting vertices. For example use one negative spatial direction with the two time coordinates distinct. Then grow by distance as in TV §3. The two trees need not be connected in the forest.

Let $G$ denote the law of the two restrictions of the centered real Gaussian of TV §1 using this forest, exponentiated in the local trees and with independent Haar vertex gauges applied on the two cubes. For **any** event $B$ of their links, with $P$ the Wilson probability, there are $t_\beta=o(1)$ and $b_\beta\le C\exp(-c_0\beta^\epsilon)$, both independent of $B$, such that
$$
 (1-t_\beta)G(B)-b_\beta\le P(B)\le
                         (1+t_\beta)G(B)+b_\beta.                   \tag{2}
$$
In applying this inequality one must keep the multiplicative error separate.

Here are the details upgrading TV. Its §2 is unchanged, since the large tree for the score is separate from this nearer forest. Its (3)–(5) apply verbatim by the path lengths. Mark as bad the inadmissible nearer boundaries and those with conditional Wilson chart exclusion probability above $\exp(-c_1\beta^\epsilon)$ for a sufficiently small $c_1>0$. By SC (1) and Markov the total bad mass is exponentially small on that scale. On every remaining boundary, the chart densities after restriction and normalization have ratio $\exp(O(\beta^{-.15}))$ in **both** directions. Each unrestricted chart mass differs from one by an exponentially small error. Thus the cost $O(\beta^{-.15})$ is relative for any event in the chart.

The simultaneous log tests in TV §4 fail with exponentially small Wilson probability, before conditioning on the nearer data, by TV (2), (3) and SC. On an admissible boundary violating TV (6), Gaussian failure has probability at least $1/2$. On the nonbad boundaries the preceding comparison gives Wilson failure at least $1/3$ there. Hence the exceptional mass for TV (6) is also exponentially small. This conclusion would not follow at this precision from additive TV alone.

Translate the centered Gaussian by extending the two restrictions of the mean separately. The construction after TV (6) applies on each cube and its doubling, which are disjoint for large $D$. The final gradient restoring the forest is constant on each tree separately. The shift in standard normal coordinates has length $\sigma\le C n^2\beta^{-a}\le C\beta^{-a/2}$. The log likelihood ratio is a one-dimensional normal with variance $\sigma^2$ and mean $\pm\sigma^2/2$ under the two measures. Except for probability $\le C\exp(-c\beta^{a/2})$ under either, its absolute value is at most $\beta^{-a/4}$. Exponentiate and average gauges as in TV. Both inequalities survive application of the common probability kernel by integrating indicators or their level sets. Integrating over nearer boundaries proves (2).

## 2. Uniform two-box Gaussian cost

Let $\mathcal H$ be the real space of curls in $Q_M$ of fields with zero tangential boundary, with counting inner product, and $Z$ the standard Gaussian in this space. Forest fixing does not change the range. For either cube $X$ let $\mathcal H_X$ be the span of the Riesz vectors for all evaluations of the curl in that cube, and $\Pi_X$ its orthogonal projection. The observed Gaussian tree coordinates there are functions of the restriction of $Z$ there, by the signed linear tree loops. The two independent gauge averages can be applied at the end.

For $z\in\mathcal H$,
$$
                    \|\Pi_X z\|_2\le C\|z|_X\|_2 .                  \tag{3}
$$
The left side is the minimum norm of a curl with these evaluations. Choose a primitive on $X$ orthogonal to gradients by subtracting the orthogonal projection. Its free divergence vanishes and its norm is at most $Cn\|z|_X\|_2$ by RC118 (3). Equivalently in direction $i$ the free one-form Laplacian has the one-dimensional edge Laplacian in direction $i$ with squared end terms and nonnegative transverse terms. Telescoping to an end gives the required bound on the co-closed space. Fold and taper this primitive as in TV §4. The fold has bounded multiplicity. The derivative of the cutoff costs $C/n$ times the primitive norm. Extend by zero to get (3).

Every $z\in\mathcal H_Y$ of the other cube is closed and co-closed away from $Y$ in the interior. Indeed it is orthogonal to all curls of variations supported with their incident faces away from $Y$. Thus each component near $X$ is harmonic. At a face in $X$ its evaluation on $\mathcal H_Y$ has norm at most $C(Dm)^{-2}$ by the reproducing kernel $\psi_{\lfloor Dm/4\rfloor}$ of TV §2. The stencils fit since $D$ is fixed before the large-$\beta$ limit. Sum (3) squared over an orthonormal basis of $\mathcal H_Y$ and use Bessel at each face and color. For the singular values $s_i$ of $\Pi_X|_{\mathcal H_Y}$ this gives
$$
                      \sum_i s_i^2\le C_A D^{-4}.                  \tag{4}
$$
The number of observed variables can grow. No factor for that number remains after the harmonic estimate.

Whiten the two projected Gaussians in orthonormal coordinates and diagonalize the cross covariance. The joint likelihood $L$ relative to the product satisfies
$$
 E_{\rm prod} L^3=\prod_i (1-s_i^2)^{-1}(1-4s_i^2)^{-1/2}\le C_A ,
 \qquad E_{\rm prod}L^2=\prod_i(1-s_i^2)^{-1} .
$$
Indeed the covariance eigenvalues on a pair are $1\pm s_i$. Integrating its density power $q$ gives $(1-s_i^2)^{-(q-1)/2}(1-(q-1)^2s_i^2)^{-1/2}$. Take $D$ large enough that $s_i\le1/4$. The bounds persist after the separate observation kernels by conditional Jensen. In particular the joint event has Gaussian probability at most $C_A(G_X(E)G_Y(E^{\rm refl}))^{2/3}$ by Hölder. The covariance of two bounded readings is at most $C_A D^{-2}$ times the product of their suprema by the second moment.

## 3. All probabilities and the original gap

If $u=-\log p\le\beta^{3\epsilon/4}$, (2) gives each Gaussian marginal event probability at most $2p$ for large $\beta$, and $b_\beta=o(p^2)$ uniformly. Hence $p_{Dm}\le C_A p^{4/3}$ and reflection log convexity as in ER gives $p_m/p\le C_A p^{1/(3D)}$. For larger $u$ use ER (1), since $m^4+m^3\log\beta=o(\beta^{3\epsilon/4})$. This proves (1). Positivity and contraction give the same bound at every artificial lag.

For clarity, take any $1<r<2$ with $1/r<(1+c)/2$, decreasing $c$ if necessary. Then
$$
       \|K_m^{1/2}f\|_2\le C_r\|f\|_r .                              \tag{5}
$$
Indeed integrate the bound $C p^{(1+c)/2}$ for indicators by layer cake, splitting signs and using $\Pr(|f|>t)\le\min(1,\|f\|_r^r t^{-r})$. The integral converges. Duality gives the claimed $2+\delta=r/(r-1)$ exponent. In particular the centered upper bands at any fixed positive level have uniform higher moments. No last-crossing hypothesis was used.

For a centered real unit $f$ in raw second norm, truncate at absolute height $B$ and recenter. The removed part after centering has $r$ norm at most $2B^{1-2/r}$. In the reflected seminorm at gap $m$ it therefore costs at most $C_r B^{1-2/r}$ by (5), and at any larger gap it costs no more by physical transfer positivity. Fix $B$ making this less than $1/4$. Now use a **new fixed** integer $D'$ sufficiently large. By (2) and (4) at this separation the centered truncated pairing at $D'm$ is at most $C_A B^2(D'^{-2}+o(1))$, since the Wilson marginals have the prescribed zero means and (2) controls their bounded tests. Make its square root less than $1/4$. Triangle inequality gives a pairing at most $1/4$ for $f$. Interpolation with the raw bound at zero gives $\langle f,K_m f\rangle\le 4^{-1/D'}$. The constants of (5) came from the first $D$, before choosing $B,D'$. This proves the centered bound, also on the complexification.

The order here is important. An absolute Gaussian approximation does not preclude a persistent bit of mass smaller than its error. ER pays for such events without the Gaussian approximation. Conversely a separation tending to infinity in units of $m$ could lose the entire gain on returning to gap $m$. The fixed $D$ avoids that loss. This does not bound normalized returns after arbitrary physical waits or control a record of width proportional to an exponentially large inverse spacing.
