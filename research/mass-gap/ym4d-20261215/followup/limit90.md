# LP90. The cost of heating one entire plane in a torus limit

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof after [EH90](erase90.md) a62b00021. Use [IT89](iterate89.md), [QR88](rate88.md), [TZ88](tangent88.md) and [two-slab][two] (691), (708), (733) on the supplied Wilson law. Independent check open.

At each fixed $0<\beta<\infty$ take **any** local limit $\eta$ of the ordinary OP86 tori with $s,d\to\infty$. No ergodicity or speed of convergence is assumed. In the single-plane notation of EH90, at the origin $o$, with $l(r)=\log(\mathrm e+r)$,
$$
 \boxed{\begin{split}
 \sum_{\operatorname{dist}(o,j)>R} E_\eta\|D_j b_o\|_{\rm HS}^2
       &\le C_\beta l(R)^{-\alpha},\\
 Z_o(t)&\le 2t(A_o+C_\beta l(1/t)^{-\alpha/2}),\qquad 0<t\le1 .
 \end{split}}                                                       \tag{1}
$$
Here $\alpha>0$ is the exponent from IT89. In particular EH90 (9) gives a common upper $C_\beta q l(1/q)^{-\alpha/2}$ including for the **pointwise** gain from the relative exterior tail. This controls the small-$q$ end of (1073) also on maximizing limits of (722). It leaves open a fixed interval of holes, zero residual, the physical rate and the continuum obligations.

There are two limit issues. Observing two noisy rows in a torus may have smaller prediction error than observing one in the limit. Also the plane function $v$ of IT89 §2 can read the opposite end. We pass **local tests** to the limit and do the comparison there.

## 1. Local tests and phase information

Let $X$ be the time-zero plane, $A,C$ the open upper and lower halves, reflected to face the same way, $a,c$ their half forces, $m=E[a\mid X]=b/2$, $\Sigma=\operatorname{Cov}(a\mid X)$. For a vector use the expected squared length at one base, including all three links. For a matrix use the same rows and all scalar columns. Denote these norms by $\|\cdot\|$, including the square root. In torus comparisons use the clean paired pins $(X,Z)$, restricting the output to $X$ and derivatives to $X$ only.

For each fixed continuous local test $w(X,A)$ its expectation conditional on the paired pins converges in the sense of local second moments to $E_\eta[w\mid X]$. In detail its squared norm equals the expectation of the product with its reflected conjugate. This converges by locality and the limiting product gives exactly the asserted norm by (708). Mixed moments against continuous $X$ cylinders converge by locality. Subtract an arbitrarily accurate such cylinder approximation to the limiting conditional mean. The same small error holds asymptotically in the finite laws. This also proves convergence of finite products of bounded such means in expectation, by choosing uniformly bounded approximants. It applies in particular to entries of $\Sigma$ and $D m=E[Da\mid X]+\Sigma$ by [EX86 (1)](excess86.md). Apply the uniform spatial tail in IT89 first to any finite subset of the far columns, then exhaust. This proves the first line of (1) and bounds $\|Dm\|,\|\Sigma\|$.

Fix one sufficiently large scale index $i$ of IT89 §4, $x=2^{-M^i}$, $M=2^{20}$, $B=C x^{-24}$. For one output triple take the single pair $g_x,v_x$ of (5), (8) there. At sufficiently large sizes $g_x$ uses only a bounded forward box at $X$, including its immediate exterior and the terminal row. The possibly remote arguments of $v_x$ are within distance $C x^{-8}$ of the corresponding site on $Z$. By (9) we can minimize the sum of the following two costs and the squared covariance row cost of §3 over translated origins. This gives
$$
 E[|g_x-v_x|^2+\|D_X(g_x-v_x)\|_{\rm HS}^2]
                \le C_\beta l(1/x)^{-\alpha}.                     \tag{2}
$$
Indeed the bound holds on averaging bases, allowing a factor six for restricting the output and converting from links. Translate the functions back to zero. The exact conditional mean of $g_x$ given the two pins is $m_o$ in finite notation. All individual pin derivatives through order five are bounded by $C_\beta$ as in HS89 §3. Translation of the test does not change the law.

Pass to a further subsequence at this **fixed** scale. There are finitely many possible local block shapes for $g_x$. The two observation precisions vary in compact intervals. For fixed geometry the normalized finite Gibbs integrals defining this test and its first three pin derivatives are continuous in all entries and precisions. This follows by the Gaussian noise representation in BX88 §1, with polynomial majorants at fixed scale. Thus take a uniform limit $g$ through three pin derivatives. The functions $v_x$ of two fixed lists of pin entries have a uniform subsequential limit through three derivatives by compactness and their derivative bounds. Call it $v(X,Z')$ using the finite limiting opposite list $Z'$. Take the joint weak limit of the whole local raw lattice and this list. The bounds (2) pass by continuity. Testing the exact conditional mean against $X$ cylinders gives $E[g\mid X]=m_o$.

We detail the treatment of $Z'$. For every bounded function $\phi(Z')$, its conditional mean given the entire first lattice belongs to that lattice's exterior tail. For any fixed finite region the joint limit still has the same interior Gibbs conditional given the exterior **and** $Z'$. Test the local specification first on continuous finite functions, since the remote list eventually avoids the region and the specification is continuous. Extend by a monotone class argument. It follows that the mean depends just on the exterior of that region, proving the assertion. By (691) it is invariant under all translations. It belongs to $\sigma(X)$ as well. Indeed (733) in both directions gives the corresponding assertion with both open halves adjoined off growing boxes. On products of upper and lower tests given $X$, the two conditional projections factor by (708), and each converges to the projection on $X$ by (733). Such products span a dense subspace. This proves the assertion for the whole exterior tail.

A bounded spatially invariant variable measurable on $X$ remains measurable on the whole noisy display $U$ at any finite $t$. Approximate it in second norm within $\epsilon$ by a polynomial in a fixed finite list of links. On this finite polynomial space invert heat for duration $t$ by a matrix exponential. The resulting bounded polynomial on the display has conditional mean the approximant. Average its translates at arbitrarily many disjoint locations. The conditional noise variance goes to zero by independence given $X$, and the averaged conditional mean is still within $\epsilon$ by invariance. Send $\epsilon$ to zero last.

Consequently the limiting joint law can be used by drawing $Z'$ from a kernel of the invariant field, and this kernel is already known from $U$. In particular adjoining $Z'$ to $U$ gives no new prediction of the first raw lattice. The kernel also has a version unchanged by finite changes of the first lattice almost surely in the conditional Haar sense, by its tail measurability. All these statements for the kernel follow by using countably many generating tests. In what follows use translates of $g$, and replace $v$ at zero by its average over this kernel with its **local** $X$ arguments held fixed. Translate the resulting test. This preserves (2) by Jensen, also on derivatives since the kernel is unchanged. For the finite flow used below it is convenient to make the following approximation first.

Partition the range of $Z'$ into sets of small diameter and replace the mark in $v$ by representatives. Approximate the resulting finite list of kernel weights by simple invariant functions, taking conditional averages on a finite invariant partition. These operations approximate value and the finitely many first derivative entries in second norm by uniform continuity and boundedness. Use the same partition for all translates. We obtain $v_\theta(X)$ depending only on the local plane and a finite invariant variable $\theta$, with the bounds on entries and derivatives maintained by averaging, and with (2) up to an enlarged constant. The variable $\theta$ is measurable on both $X$ and $U$ by the preceding argument. At each positive-probability value the conditional law is stationary and Gibbs, by tail measurability. Its conditional halves given $X$ have the original kernels. We can now calculate in these laws and average, with identical $m$, $Dm$ and display prediction. The possible size of the finite partition will incur no cost per base.

## 2. A bound with the displayed plane alone

Write $u=g-v_\theta$, $H=\operatorname{div}_X u+(a+c)\cdot u$ summed over an interior cube, with $V$ its number of bases. In the law $P$ use $U$ in the plane slot, keeping both halves. In $R$ keep each half with $U$ and draw the halves independently given $U$. Set $\Delta H$ equal to the difference of their means, with all terms evaluated in the displayed coordinates. Put $z=Z_o(t)/4$. We use
$$
 \begin{split}
 \limsup \frac{|\Delta H|}{Vt}
  &\le C_\beta\{\lambda^{-1}
    +\lambda(l(1/x)^{-\alpha}+B^4\sqrt t)+\lambda^2 B^4 t\},\\
 \lim \frac{\Delta H}V
  &= z+2t\{(B_g,B_a)-(Dm,B_g+B_a)\}+O_\beta(B^4 t^{3/2}),
 \qquad B_w=E[D w\mid X].
 \end{split}                                                       \tag{3}
$$
Here $\lambda>0$, inner products use the norms of §1 and limits are spatial limits at fixed $x,t,\lambda$. These are the single-plane versions of QR88 (3),(5). The details below specify the error control and the auxiliary conditioning.

In each conditional state use [PL75 §1](plane75.md) on a strip deeper than the local tests with its square-root terminal densities. Its normalized comparison $Q$ has conditionally independent halves at the clean row and the true interior Wilson log derivatives. On this strip use the actual heated marginal and the rejoining conditional just on the finite display. Their divergences against $Q$ are at most $C_\beta Vt^2+O_{\beta,x}(V^{2/3})$ by TZ88 §1. The constant of $Vt^2$ is independent of depth, since only the middle-row plaquettes enter the heat calculation. Drop a fixed rim from the vector field. For each bounded local product on the displayed row and the two halves the mean under the finite rejoining converges in the bulk to that under $R$. Indeed the conditional means from finite displays converge in second norm by enclosing successively larger centered boxes. Use sums of products to treat continuous tests. This works separately in each of the finitely many states at fixed scale.

Flow the interior pins by $u$ for time $\pm\lambda t$. The log of the density ratio times Jacobian has linear term $\pm\lambda t H$, quadratic term $(\lambda t)^2 u\cdot DH/2$ and absolute remainder $C_\beta V B^4(\lambda t)^3$, as in QR88 §1 by counting pin derivatives. Its exponential integrates to one under $Q$. At the **actual clean law** the negative mean of $u\cdot DH$ equals the second moment of $H$ by local integration by parts. The latter per base is at most $C_\beta(\|Du\|^2+\|u\|^2)$ by [VL87 §1](lift87.md). This uses only bounded incidence for the complete Hessian. Averaging over $\theta$ gives (2). Passing to $P$ costs $C_\beta B^4\sqrt t$ per base by displacement and the individual derivative bounds. In the change to $R$ the term linear in $c$ times $(Du)u$ costs $C_\beta B\sqrt t$. Indeed the conditional mean of $c(U,C)$ given $X,U$ differs in second norm from $m$ by $O_\beta(\sqrt t)$ by locality, and the centered $m$ given $U$ has this bound by [PR75 (1)](predict75.md). Apply the conditional covariance inequality using the clean conditional independence. The term $u\cdot(Dc)u$ under either law costs at most $C_\beta(\|u\|^2+B^2 t)$ per base by bounded incidence and the unchanged one-half marginal. All other terms are unchanged. Entropy duality in both signs for both laws gives the first line of (3) after taking the spatial limit. In particular the clean integration by parts need not use statistics of the comparison strip at its boundaries.

For the second line take $p_w=E[w(U,A)\mid X,U]$, $w=g,a$. Only $g\cdot c$ survives subtraction of the two expectations by their matching marginals. Its difference per base is the expected conditional covariance of $p_g,p_a$ given $U$. Write $\xi$ for the imaginary rotation coordinates of EH90 (4). Expand
$$
                   p_w=m+B_w\xi+O_{L^2,\beta}(B^2t).
$$
This uses the exact clean mean, bounded second derivatives and fourth chord moments. The projection of $B_w\xi$ on $U$ costs at most $C_\beta B t$ in second norm by the one-link tilt computation in QR88 §2 applied to the entries of $Dw$ before averaging the half. Moreover
$$
 (m-E[m\mid U],B_w\xi)=-2t(Dm,B_w)+O_\beta(B t^{3/2}).
$$
To see the sign, the unprojected product with $m$ vanishes. In the subtracted product the conditional mean of each entry of $Dw$ times $\xi_k$ is $-2t$ times the corresponding derivative plus score product, in conditional expectation, with first norm remainder $O_\beta(t^{3/2})$ as in EH90 (4), now using the full force. Replace the bounded predictor by $m$ in that coefficient using PR75 (1), then integrate by parts in the clean link. Finally the unprojected product of the two linear terms has expectation $(1-e^{-8t})(B_g,B_a)/4$ by independence. These calculations give (3), using $\|B_w\|\le C_\beta$ as justified next.

## 3. Recovering the coefficient

For the translated limiting $g$,
$$
            \|Dm-B_g\|^2\le C_\beta l(1/x)^{-\alpha}.               \tag{4}
$$
Here is a proof that does not require the separately translated tests to be one posterior. The difference equals $\Gamma_{oj}=\operatorname{Cov}(g_o,a_j\mid X)$ in each column by the exact conditional mean and (708). The extra cost in the choice of the origin in (2) is the expected squared row norm of the corresponding **finite** $\Gamma_x$ with columns on $X$. Its average is bounded by the same quantity by IT89 §§4–5, using CT88 §2 on the original, unshifted vector. For any fixed finite list of columns the squares pass to the limit by the product argument in §1. Exhaust the columns. This proves (4). The identity $Dm-B_a=\Sigma$ now gives both claimed norm bounds.

The braces in the second line of (3) equal
$$
                -\|Dm\|^2+(Dm-B_g,\Sigma).
$$
By (4) the last term is $O_\beta(l(1/x)^{-\alpha/2})$. For small $t$ take $i$ maximal with $x_i^{-1}\le t^{-1/1000}$ and $\lambda=l(1/x_i)^{\alpha/2}$. Then $B^4\sqrt t\le C t^{1/2-96/1000}$, and the consecutive logarithms have fixed ratio. Use (3) and multiply the bound for $z$ by four to get (1). Enlarge constants on the remaining bounded range by PR75. No inverse of a growing heat channel has been estimated. Inverting on fixed cylinders in §1 was used only for measurability of the invariant data.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
