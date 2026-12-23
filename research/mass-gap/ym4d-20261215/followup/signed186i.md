# SF186i. Which slow modes contribute to the signed Wilson prediction?

23 December 2026 UTC. OpenAI Codex. Working proof on [BF186i](boundary186i.md) and [AR186i](rotation186i.md). Take the ordinary Wilson circles of AR, with $n=4R$, $R\to\infty$, $s/R\to\infty$ and $R^7=o(\beta)$. In particular one may take the spatial limit first. No assumption about the continuum inverse spacing. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round186i.md).

## 1. Result

Use BF's scalar $U,A$ with **only** row $X=X_0$ fixed for the update. Denote conditional expectation given $X$ and row $X_{aR}$ by $P_a$, $a=1,2$, and write
$$
       V=P_1 U-P_2 U,\qquad
       \sigma_R(D)=R^4\|\mathbf1_D(R^2 A)U\|_2^2,\qquad
       \mu_R(D)=R^4\langle\mathbf1_D(R^2 A)U,V\rangle .
$$
All pairings include the actual $X$ law. In particular $P_2P_1 U=P_2 U$ by separation along the first arc. By [FL64 (3)](flow64.md), or by independent duplicate halves given the opposite rows,
$$
 \boxed{\quad \frac{R^4 j(0)}{6\beta}
    =R^4\langle U,V\rangle=R^4\|V\|_2^2\longrightarrow
                \frac{\pi^2}{384},\qquad j(0)\sim\frac{4\pi^2\beta}{n^4}.\quad}   \tag{1}
$$
The six counts the two duplicate halves and three equivalent colour coordinates. This reaches a longer range than the sufficient $n^{12}\log^2(2\beta)=o(\beta)$ in [SC183i §§1,6](score183i.md) at this split. The proof below does not use that comparison.

Write $p\in\mathbb R^3$, $r=|p|$, $l=p_i^2/r^2$, $h=1-l$, $b_a=r/\sinh(ar)$, and
$$
        w_k=k\pi/4,\quad c_k=(2-\mathbf1_{k=0})/4,\quad
        x_k=r^2+w_k^2,\qquad k=0,1,\ldots .
$$
On **every bounded interval**, with any choices of endpoints, the two measures converge to
$$
 \begin{aligned}
 \sigma &=\int \sum_{k\ge0} c_k\left(l+h\frac{w_k^2}{x_k}\right)
                        \delta_{x_k}\,\frac{d^3p}{(2\pi)^3},\\
 \mu &=\int \sum_{k\ge1} c_k h\,
        \frac{w_k(b_1\sin w_k-b_2\sin(2w_k))}{x_k}
                        \delta_{x_k}\,\frac{d^3p}{(2\pi)^3}.
 \end{aligned}                                                        \tag{2}
$$
Thus for $0<u\le\pi^2/16$,
$$
             \sigma([0,u])=\frac{u^{3/2}}{72\pi^2},
                \qquad \mu([0,u])=0.                                 \tag{3}
$$
The next interval up to $\pi^2/4$ carries strictly positive signed density in its interior. The signed density is negative on other intervals. This is an explicit cancellation for the observable in the handoff. Excluding all slow modes, or using their unsigned force weight alone, would miss it. The onset in (2) is in the **update** spectrum, at an inverse square of the period in unscaled units.

## 2. Passage through the exact conditional expectations

We detail why the full raw rows cannot improve the limiting prediction of a smooth linear reading beyond its Gaussian prediction. Weak convergence of observations alone would not imply this.

Use AR (2) after (1) there, with the limiting period four and identity twist. The real Hilbert space of linear readings identifies $W(f)$ with the projection of $f$ on the closed space of exact two-forms. We use $W_R(f)$ on one turn, first for smooth tests, with general $L^2$ approximations understood by the slab estimate of AR. The following holds for conditioning on any fixed list of rows containing time zero, at fixed scaled times with integral lattice indices. For each fixed smooth reading its conditional projection can be approximated to arbitrarily small limiting second-norm error by finite linear combinations of the transported slice readings AR (4) on that list. The corresponding continuum combinations approximate its orthogonal projection on the closed span of those slices. In particular second moments and all cross pairings of such projections, **even for different lists**, converge.

Here is the Hilbert space verification. At nonzero spatial momentum the exact field splits into an unrestricted longitudinal electric field and
$$
        E_T=q',\qquad B=i p\wedge q,\qquad p\cdot q=0,
        \qquad \|q\|^2_{\rm form}=\int_0^4(|q'|^2+r^2|q|^2)\,dt
                                                                        \tag{4}
$$
with periodic $q$. This follows by splitting the spatial potential into its two parts and absorbing its gradient into the time potential. Use a compact annulus first so all inverses in this decomposition are bounded in space. A slice reading pairs with $r^2 q(t)$ tested in space. This follows first for a smooth temporal average by (4), then by continuity in the energy space, or AR (5). Orthogonality to all slice readings therefore says $q=0$ at the specified times almost everywhere in $p$. Indeed compact spatial test functions separate this distribution, which is tempered by the one-dimensional evaluation bound in (4) on each annulus and polynomial growth of that bound at infinity after multiplication by $r^2$. One may also approximate Schwartz tests by compact cutoffs in the slice covariance of AR §3.

The orthogonal complement within the exact forms is thus generated by $d h_0$ with smooth one-forms supported away from the specified times, compact in space. To verify density, truncate in spatial frequency to annuli, approximate the transverse functions in $H^1_0$ on the intervening intervals by smooth interior functions, and the longitudinal electric part in $L^2$ by the spatial gradients of time potentials there. The latter division by $r$ is bounded on each annulus. Spatial smoothing and cutoff of the resulting one-forms approximate their derivatives in second norm. No spatial zero atom is present. By (3) of AR and its summation by parts, $W_R(dh_0)$ has conditional expectation tending to zero **in second norm**. Indeed the approximating sum of transported scores uses only free links with paths either omitting the varied link or ending with its inverse. Each term is conditionally centered by BF §3. The second-norm residual costs $O_{h_0}(\epsilon R^{7/2})+o(1)$. Conversely each transported slice has vanishing distance to the raw pin functions by AR §3, including the trivial frame at time zero. Approximate the two pieces separately by finite sums. The unconditional squared error of the resulting decomposition tends to the continuum one by AR §§1–2. Contract in conditional expectation and then let the approximation errors tend to zero. This proves the assertion, including the case of a single pin.

## 3. From a single face to a smooth reading

Use the positive lattice Laplacian on electric arrays now on $0,\ldots,n-1$ with both ends reflecting, and the full spatial lattice. For each fixed $\tau>0$ let $f_\tau$ be the scalar heat from the point at time zero and spatial origin, in the chosen $0i$ component, at heat time $\tau$ on $[0,4]\times\mathbb R^3$ with Neumann ends. Then in all joint second moments with the readings and projections above,
$$
          R^2 e^{-\tau R^2 A}U
                \quad\text{is represented by}\quad
          W(f_\tau)-P_X^{\rm lin} W(f_\tau) .                         \tag{5}
$$
Here $P_X^{\rm lin}$ is the linear slice projection of §2. Representation means approximation in second norm by common sampled tests with the corresponding limiting pairings. We give the boundary and cutoff details.

Start as in BF §4 with heat coefficients $a_t$ on the finite time interval and cut **only in space** at $K R$, $K$ large fixed. Denote the cut coefficients by $a_t^K$. At the upper boundary the uncentered tangential face is $O$ times its time-zero value. When computing (5) of BF by summation by parts, the only extra term after centering is, up to sign,
$$
              C_X\langle d_s a_t^K(n-1,\cdot), B_n\rangle ,           \tag{6}
$$
where $B_n$ is the transported scaled magnetic field and $a_t^K(n-1,\cdot)$ is read as a spatial one-form in direction $i$. Indeed the free-link divergence still uses the relative adjoint. The temporal cube touching $n$ loses precisely its last magnetic face in the relative curl. Pair this missing face with the spatial curl of the electric test. At the lower end the same term is killed by $C_X$. The score and resampling estimates of BF §§2–3 still apply up to the last time step. In particular the temporal links at the seam are free. Each path to a measured base uses the temporal line at most once. The omitted tangential cells at $n$ enter only (6).

For $0\le t\le \tau R^2$, (6) is $o(R^{-4})$ in second norm uniformly for fixed $K,\tau$. In fact $R^4 a_t^K(n-1,\cdot)$ in scaled spatial variables lies, up to vanishing differences through order two, in a compact family of smooth profiles. This follows from the image sum for the lattice heat (sources at $2jn,2jn-1$, $j\in\mathbb Z$). For $t/R^2$ bounded away from zero, rescale the Fourier integral of BF §4 and its spatial derivatives, using Gaussian domination on the principal frequency cube. For the sum of distant images use the difference bounds there to any fixed order by the same proof. At $t/R^2\to0$ all images at this endpoint are distant on the heat scale, giving the zero profile. These bounds apply to scaled first and second lattice differences as well. For vanishing profile errors the proof of AR (5) and its time average uses only those difference bounds. Thus after multiplication by $R^4$ the term is approximated by $C_X O Z_0(g)$ in AR notation. Replace $O$ by identity at vanishing second-norm cost using AR (1) and uniform integrability, first on a finite net of profiles. The centered result is zero.

For the other terms apply the proof of BF (7) with $H$ a fixed multiple of $(K+4)R$. In (4) there split time into four pieces as in AR §1, keeping the square sum bound with absolute constant and path error $C\epsilon\sqrt H\|a\|_1$ since the crossing is already temporal. The image sums for the first differences have first norm at most $C_\tau(1+t)^{-1/2}$ by folding. The spatial cutoff commutator has the same bounds as in BF §4 with radius $KR$, constants depending on $\tau$ by the summable image bounds. Duhamel thus costs, after multiplying by $R^2$, at most
$$
           C_{K,\tau}\epsilon R^{7/2}+o_{K,\tau}(1)
                    + C_{\tau,m} K^{-m}
$$
for arbitrarily large fixed $m$. The second term includes the integrated (6). At the final time, $R^4 a_{\tau R^2}^K$ converges on the scaled grid to the cut continuum heat by the same Fourier argument. Use the slab bound, then remove $K$ by the heat tail. This proves (5).

We also need to remove smoothing **after projecting on the distant observations**. For $a=1,2$,
$$
 \lim_{\tau\downarrow0}\limsup
         R^2\|P_a(U-e^{-\tau R^2 A}U)\|_2=0 .                        \tag{7}
$$
This time use the original half-space construction of BF §4 cut at $H=\lfloor R/2\rfloor$ in all directions, and $0<\tau<1/16$. Write its smooth approximation as $g_t$. For any test of the two pinned rows $P_a A g_t=0$: at fixed other colours the active links on the observed row are disjoint from those used by $g_t$ and independent of them. The origin row is already frozen. More explicitly, pairing each $B_cg_t$ with the test is zero. In the first line of BF (5) the error term involving $A^{1/2}$ came only from $E_c$ in BF (6). It too pairs to zero, by the same disjointness for the transported scores and their paths. Consequently
$$
   \|P_a\partial_t g_t\|_2\le
       C_m\left(\frac{\epsilon\sqrt H}{\sqrt{1+t}}+
        (1+t)^{-2}(\sqrt{1+t}/H)^m\right)
$$
by that proof. Integrate, and bound the discrepancy of the true heat at the upper end by BF (7). The scaled limiting upper is $O_m(\tau^{m/2-1})$ for $m>4$. This gives (7) without using a sharp propagation speed for the semigroup.

## 4. Evaluation and sign

Under (4) the transverse potential in the linear reading covariance has periodic precision $-\partial_t^2+r^2$ and the longitudinal electric covariance is identity. On removing its prediction from time zero the transverse remainder $\xi$ has Dirichlet Green function
$$
             G(t,v)=\frac{\sinh(r\min(t,v))\sinh(r(4-\max(t,v)))}
                                  {r\sinh(4r)} .                     \tag{8}
$$
This follows from the zero-trace orthogonal complement in §2 and the derivative jump. The prediction of $\xi'(t)$ from $\xi(a)$ has coefficient $\partial_t G(t,a)/G(a,a)$. At $0+$ this equals $b_a$. Hence by (5)–(7), $R^2 V$ is represented in the same approximation sense by the transverse $i$ component at the spatial origin of
$$
                            b_1\xi(1)-b_2\xi(2)
$$
in momentum notation. Indeed convolve the piecewise derivative coefficient with the Neumann kernel at zero and multiply by $e^{-\tau r^2}$. On $t\le1/2$ the coefficient is bounded by $C(1+r)e^{-r/2}$, and on the rest by $C(1+r)$ with heat mass $O(e^{-c/\tau})$. With the bounded variances (8), these give second-norm convergence on integrating momentum, including zero. This verifies existence of the limiting point prediction although the unsmoothed point force itself has divergent scaled variance.

By (8) its variance per transverse polarization is
$$
 b_1^2 G(1,1)-b_2^2 G(2,2)=r/\sinh(2r)
$$
since $b_1 G(1,2)=b_2 G(2,2)$. Integrating with $h$ gives
$(3\pi^2)^{-1}\int_0^\infty r^3/\sinh(2r)\,dr=\pi^2/384$
by expanding on odd integers. This proves (1).

Finally expand (8) in orthonormal Dirichlet sines $\sqrt{c_k}\sin(w_k t)$, $k\ge1$, with coefficients $1/x_k$. Their derivatives are $w_k$ times the corresponding Neumann cosines. The longitudinal white noise uses **all** Neumann cosines, including the constant. Testing the smoothed field of (5) against itself and against the limiting difference gives respectively the Laplace transforms of (2) at $2\tau,\tau$. These pairings suffice for interval convergence. Indeed the positive measures weighted by $e^{-x}$ have convergent moments in $e^{-x}$ including mass. The weighted mixed measures have uniformly bounded variation by Cauchy against $\sigma_R$ and (1), and their moments converge too. For sharp endpoints use $|\mu_R|(D)\le\sigma_R(D)^{1/2}R^2\|V\|_2$ on shrinking neighbourhoods and atomlessness of $\sigma$. This proves (2) and (3). No unconditional summation of the signed limiting series at infinity was required.

At $k=1$ the bracket in (2) is positive since $b_2/b_1\le1/2$. For $k=8j+5$ it is strictly negative. On $x\in[w_k^2+1,w_k^2+2]$ for large such $k$, the latter term has density negative of order $1/k$ after radial integration. Each lower index has $r\ge c\sqrt k$, so their total is at most a polynomial in $k$ times $e^{-c\sqrt k}$, and no higher index occurs. Thus negative bands really occur after the spatial integration.

**Limit of the conclusion.** Even the positive contribution above (3) concerns a short-period scaling. For $R$ comparable with the inverse spacing on a proposed interacting tuning the errors here can be much larger than the main term. At fixed coupling this proof does not give exponential decay as $R$ tends to infinity. No identification of a total continuum system, vacuum simplicity or independent check is claimed.
