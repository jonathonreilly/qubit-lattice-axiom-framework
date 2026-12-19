# AX78. An eighth power for a spatial Wilson cube and a failure of sparse extrapolation

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [FG78](fixed78.md), [CY78](loops78.md), [two-slab][two] (721)–(723). Compare [BF74](buffer74.md) for a joint-limit lower, [DM74](domain74.md) for fixed-aspect magnetic observables and [CH74](channel74.md) for conditioning on a rectangular exterior. Independent verification open.

## 1. Statement and order

In a stationary infinite Wilson state at coupling $\beta$, write $D_L$ for **all internal spatial links** of the vertex cube $[-L,L]^3$ at time zero, and $X_j$ for the **whole** spatial plane at positive integer time $j$. Use $J_\beta(j)$ for the volume-first rate per spatial base of (721). For integers $L\ge1$, $j\ge C_0 L$ with an absolute sufficiently large $C_0$,
$$
 \boxed{\quad
 c(L/j)^8\le\liminf_{\beta\to\infty} I(D_L;X_j)
       \le\limsup_{\beta\to\infty} I(D_L;X_j)\le C(L/j)^8 .
 \quad}                                                           \tag{1}
$$
The upper remains true for the **whole four-dimensional exterior** beyond vertex radius $\lfloor j/2\rfloor$. Further,
$$
               \liminf_{\beta\to\infty} J_\beta(j)\ge c j^{-3}.    \tag{2}
$$
These statements apply to arbitrary choices of the states. Each $\beta$ limit holds $L,j$ fixed. The constants are common, but the proof gives no common threshold in $\beta$ for unbounded $L,j$.

For ergodic states let $A_j$ be the leading coefficient of CY78, with its dependence on $\beta$ understood. Both loops there are in $D_1$, and the lower in §4 below can use a single plaquette at $L=1$. Consequently
$$
    c j^{-8}\le\liminf_{\beta\to\infty} A_j
        \le\limsup_{\beta\to\infty} A_j\le Cj^{-8},\qquad
    \liminf_{\beta\to\infty}\frac{J_\beta(j)}{A_j}\ge c j^5 .       \tag{3}
$$
Thus even on the actual Wilson plane pair there is **no constant independent of coupling and lag** multiplying the initial cubic coefficient that bounds the full rate. In particular $p\,g_j(p)\le3 r_j(p)$ cannot hold almost everywhere for every such pair. For sufficiently large fixed $j$ and then sufficiently large $\beta$ it must fail on a set of positive measure. This also defeats a uniform replacement of 3 by $3+b(p)$ with $\int_0^1 b_+(p)\,dp/p<\infty$, by integrating the logarithmic derivative from positive $p$ and using CY78 (1). This is a failure at large coupling in the specified order. It does not address a constant allowed to depend arbitrarily on fixed $\beta$.

## 2. Entropy of the full graph

Choose a tree in the spatial cube. For every chord take the fundamental loop based at the same tree root and let $z_i$ be its signed one-chain, so $z_i=d^*q_i$ for a finite filling $q_i$ in that cube. Here and below cochains and chains are identified with the counting inner product. The $z_i$ are independent by their chord coordinates. In the notation of FG78 put
$$
 \Sigma_{il}=\langle Pq_i,Pq_l\rangle,\qquad
 V_{il}=\langle P_{\rm in}q_i,P_{\rm in}q_l\rangle,
$$
where $P_{\rm in}$ projects onto curls of one-forms supported strictly in the four-dimensional radius-$\lfloor j/2\rfloor$ cube, extended by zero. Take, for instance, links with both endpoints at least two layers from its boundary. Both matrices are positive definite since each independent chord current can be paired with a form on that chord. Let $Y$ be the exterior in (1) and
$$
               a=\operatorname{Tr}\big[\Sigma^{-1}(\Sigma-V)\big].
$$
We show, for $a$ smaller than an absolute constant,
$$
            \limsup_{\beta\to\infty} I(D_L;Y)\le C a^2.            \tag{4}
$$

Local vertex gauges on the graph leave $Y$ fixed. Given all tree-based loop holonomies, averaging their tree-gauge representative over independent vertex gauges samples the orbit probability. This kernel depends only on the simultaneous conjugacy class, since fixing tree links to identity leaves a common vertex rotation. The original joint law with $Y$ is recovered by this averaging. Thus the information is bounded by that of the list of scaled loop logs after one common independent uniform rotation of the three color coordinates. The latter record can also be computed from any common transported frame followed by the independent rotation.

Here are the changes to FG78 §§2–3 for this list. Use $h_i$ with
$$
          dh_i=\sum_l P_{\rm in} q_l (V^{-1})_{li}.
$$
Set tree entries to zero in the larger box as there, using the boundary tree first. The differentials of the loop readings in these directions form the identity. Their energy Gram matrix is $V^{-1}$. Decompose the scaled links into these directions and an orthogonal remainder in the curl norm, separately in each color. This is a change of coordinates on the free links at fixed boundary. The Gaussian vector of coefficients has covariance $V$ per color and is independent of the remainder by the same orthogonal projection as in FG78. The vector of residual loop means has covariance $\Sigma-V$ per color. In the finite chart use the loop paths in the larger tree frame with a common rotation to the graph root. On each bounded set the map from coefficients to scaled loop logs has derivative uniformly tending to the identity. Thus the compact conditional approximation and the change of variables in FG78 apply in this fixed dimension.

For clarity on the rare complement, fix all links except the spatial graph chords. On their product manifold the negative exponent has second derivatives along unit speed geodesics bounded by $C_L\lambda^2$, by differentiating the finitely many incident plaquettes. A ball of radius $1/\lambda$ about a maximizer of the weight gives an upper bound $C_L\lambda^{3N}$ on the joint Haar density, with $N$ the number of chords. At fixed graph tree links the transformation to the loop list is separate left and right multiplication and possible inversion on each chord. The scaled principal log Jacobian cancels $\lambda^{3N}$. The additional common random rotation preserves the bound. Second moments are bounded at fixed $L$ by FG78. Thus the exceptional-set argument there applies with a polynomial density proportional to $(1+|x|)^{-3N-3}$ in dimension $3N$. Constants depending on $L,j$ in these preliminary steps disappear in the successive compact and reference limits.

Whiten by $V^{-1/2}$ on the list index, which commutes with color rotations. The remaining upper is the expected divergence from standard normal of a standard normal with mean $m$ averaged over a common color rotation, where $m$ is Gaussian with covariance $V^{-1/2}(\Sigma-V)V^{-1/2}$ per color. The trace of its full covariance is at most $3a/(1-a)$ by diagonalizing $\Sigma^{-1/2}V\Sigma^{-1/2}$. Two independent rotations in the chi-square calculation of FG78 have zero mean even though each acts simultaneously on all entries. This gives the bound $\tfrac12 E[|m|^4 e^{|m|^2}]\le C a^2$. Indeed $|m|^2$ divided by its mean is a convex combination of squares of standard normals. Use Jensen with the convex function $x^2 e^{t x}$ on $x\ge0$ for $t=E|m|^2\le1/4$, treating mean zero separately. This proves (4) with no dimension factor.

## 3. A trace estimate in lattice units

Let $G$ be the scalar lattice Green kernel in four dimensions, with Fourier multiplier $1/\sum_i|e^{ip_i}-1|^2$. For differences through order two,
$$
               |\nabla^a G(x)|\le C_a(1+|x|)^{-2-a}.
$$
To see it split a smooth neighborhood of the singularity into dyadic annuli of radius $r$. After rescaling the multiplier times difference factors and cutoff has derivatives of every fixed order bounded by $C r^{a-2}$. Fourier integration by parts gives $C r^{2+a}(1+r|x|)^{-8}$ for each piece. Sum on both sides of $r=1/|x|$ and use smooth periodic integration away from zero. Use any fixed choice of coordinate differences, with bounded shifts in their stencils.

Take linear combinations of the currents to obtain a basis $z_\nu$ orthonormal for the form
$$
            \langle z,G*z'\rangle=\langle Pq,Pq'\rangle ,
           \qquad z=d^*q,\quad z'=d^*q'.
$$
This is the Fourier formula of FG78. Their potentials $h_\nu=G*z_\nu$ satisfy $dh_\nu=Pq_\nu$ for the corresponding fillings. For any compactly supported one-form $w$,
$$
             \sum_\nu|\langle z_\nu,w\rangle|^2
                =\sum_\nu|\langle Pq_\nu,dw\rangle|^2
                \le\|dw\|^2 .                                    \tag{5}
$$
This step avoids paying the number of spatial links in the remote tail.

At $|x|\ge 10 L$ test a single potential component or its first difference. On the corresponding spatial link direction in the cube the test coefficients are $\nabla^a G(x-y)$, $a=0,1$. Subtract the constant $\nabla^a G(x)$ since every closed current sums to zero in each direction. Extend these differences to the four-dimensional radius-$3L$ cube about the origin by the same formula times a cutoff equal to one on the graph, with gradient at most $C/L$. Other link directions are zero. By the Green bounds its first differences are at most $C |x|^{-3-a}$ throughout the support, since the subtracted function has size at most $CL |x|^{-3-a}$. Thus (5) yields
$$
               \sum_\nu|\nabla^a h_\nu(x)|^2
                              \le C L^4 |x|^{-6-2a}.               \tag{6}
$$
Here one may use max norm and increase the lower distance by an absolute factor for stencil endpoints.

Cut each $h_\nu$ to zero outside radius $j/3$, keeping it unchanged inside radius $j/5$, with gradient $C/j$ in the cutoff. These curls are admissible for $P_{\rm in}$ at sufficiently large $C_0$. The sum of squared curl errors bounds $a$ because it is the sum of projection deficits in the orthonormal basis. By (6) it is at most
$$
      C L^4 \sum_{|x|\ge j/6}\left(|x|^{-8}
                      +j^{-2}\mathbf1_{\{|x|\le j/2\}}|x|^{-6}\right)
                 \le C (L/j)^4 .                                 \tag{7}
$$
Take $C_0$ large in (4). The remote plane is in the exterior, proving the upper in (1).

## 4. Matching lower and packing

Take a real smooth bump $b$ supported inside $(-1/4,1/4)^3$, formed as the autocorrelation of a nonzero nonnegative smooth bump of smaller support. On a spatial layer use weights $b(x/l)/l$ on the positive $12$ plaquettes. Take scaled logs transported along paths in the layer to the center, sum, and test its length by $f(r)=e^{-r^2}$. At $l=1$ this uses just the plaquette at the center. The reading fits the radius-$l$ cube. For fixed sizes FG78 applies to the lengths, since any relative rotation of the layer frames disappears in each length.

Let $B_l(p)$ denote the Fourier sum of the weights on the spatial lattice. It is nonnegative by periodization of the nonnegative Fourier transform, satisfies $|B_l(p)|\le C_n l^2(1+l|p|)^{-n}$ for each $n$ on the principal cube, and is at least $c l^2$ for $|p|\le c/l$. These follow by Fourier series of the periodized transform or by summation by parts and positivity near zero. For a common color, the covariance between a size-$L$ reading before the length test and the size-$j$ one on the plane at $j$ is
$$
  \int B_L(p) B_j(p)\,
        \frac{|e^{ip_1}-1|^2+|e^{ip_2}-1|^2}{2\sinh E(p)}
                   e^{-j E(p)}\,dp,
 \qquad 2(\cosh E(p)-1)=\sum_{i=1}^3|e^{ip_i}-1|^2 .               \tag{8}
$$
Use normalized Haar. Indeed insert $P$ from FG78 and integrate the time angle by the geometric series. The variance uses the same expression with identical weights and no exponential. It is bounded above and below by positive constants by scaling near zero. Restrict (8) to a small annulus of scale $1/j$ where the first two components have combined size at least $c/j$. This gives a lower $c(L/j)^2$ for all $1\le L\le j$.

For variances $v,w$ and covariance $u$, the covariance of the two length tests in the limit is
$$
           ((1+2v)(1+2w)-4u^2)^{-3/2}
                       -((1+2v)(1+2w))^{-3/2}\ge c u^2,
$$
by the elementary Gaussian integral in three independent color pairs. Pinsker bounds the actual information below by a constant times the squared covariance of the bounded tests. Send $\beta$ to infinity to get the lower in (1), including the single-plaquette lower for (3).

For (2) take both sizes equal to $j$, so that the limiting covariance of the length tests is at least a fixed $c>0$. The first test $S$ has a small conditional mean fluctuation given the full exterior of a radius-$Kj$ four-box about it. In fact apply FG78 (2) to the one weighted source. Its variance deficit for projection onto interior curls is at most $C K^{-4}$ by (5)–(7) with support radius $j$ and exterior at $Kj$. The particular direction of FG78 can be chosen with curl equal to that projection divided by its squared norm. Thus the limiting upper for the variance of the conditional mean is at most $C'K^{-4}$. Fix $K$ sufficiently large once.

Pack pairs into aligned large spatial cubes with spacing $4Kj$ between centers and margin $2Kj$. In any order let $D$ denote earlier first tests and $T$ the current second test. For each fixed $j$ and all sufficiently large $\beta$ the mean conditional covariance of $S,T$ given $D$ is at least $c/2$. Indeed each preceding first test is beyond the indicated exterior boundary. Subtract the covariance of conditional means from the ordinary covariance, using Cauchy and the unconditioned variance bound of $T$. This is uniform in the length of the list by conditioning down from the **full** exterior. Conditional Pinsker and Jensen give $I(S;T\mid D)\ge c'>0$. Chain the first tests against the entire second record and retain the corresponding term for each pair. Divide by the large cube volume and take its limit at that coupling. The density of pairs is at least a constant times $j^{-3}$, proving (2).

This comparison uses only the single-path moment of GX71 for the large-coupling passage in FG78. It recovers a lower of the order in BF74 in a more restricted order of limits. Neither the upper for a cube nor its lower enters the unbounded-time limit at fixed coupling without an additional uniform estimate. The comparison does not exclude a mass gap at a different calibration.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
