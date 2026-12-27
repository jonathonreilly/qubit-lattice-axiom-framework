# PS221c. Point returns in stationary Gibbs laws

27 December 2026 UTC. Working argument. [PS221b](matching221_power.md), hence [PS221 (1)–(3)](matching221.md) with $R=\lfloor\beta^{1/8}\rfloor$, applies to **every translation-invariant Wilson Gibbs law** on the infinite four-dimensional lattice at each sufficiently large fixed $\beta$. This includes the stationary laws and their translation-ergodic components almost surely in [QL221 §1](likelihood221.md), even if a component is absent from the support of a particular sequence of spatial limits. Use the action, Haar normalization, centering and order of refinement in PS221. The constants in the return bound are uniform over the laws.

Write $\nu$ for such a law. The DLR rule gives finite-link integration by parts and invariance under finitely supported vertex gauges. For the latter, condition outside all links meeting the changed vertices and use gauge invariance of the action and Haar measure. [CU52 §§1–3](continuum52.md) gives reflection symmetry and positivity on gauge-invariant words in every axis. Two additional points enter PS221 §2.

## Uniform single-face moments

Use the disjoint reflection packing of [MC218 §2](match218.md) and [PL220x §5](critic220x-length.md), now doubling in the Gibbs law itself. Put $M=e^{\beta(1-q_p)/2}$ at the positive face of the chosen orientation based at $(1,1,1,1)$ in the site cell $[0,4]^4$. For a product $B$ of marks in the occupied rectangle, reflect across one outer site plane by $\theta$. Reflected Cauchy against the constant gives
$$
                   (\nu B)^2\le \nu[B\,\theta B] .
$$
Double $k$ times in each of the four coordinates. With $N=4\cdot 2^k$ this gives $(\nu M)^{(N/4)^4}\le\nu\prod_i M_i$. Each of the $(N/4)^4$ subcells has exactly one reflected face strictly inside it. All the faces use only links with both endpoints in $\{0,\ldots,N-1\}^4$, even at the last layer.

Condition on the exterior of the positively oriented links whose starting sites are in this last box. Compare with the $N^4$ periodic integral by identifying outgoing links with wrap links. Only $O(N^3)$ plaquettes touching the boundary change, hence the density ratio after normalization is bounded by $e^{C\beta N^3}$, uniformly in the exterior. Every marked face is unchanged by this identification. Since the faces are distinct and each cost is nonnegative,
$$
  (\nu M)^{(N/4)^4}
        \le e^{C\beta N^3}\frac{Z_N(\beta/2)}{Z_N(\beta)}
        \le \exp(C\beta N^3+C' N^4).
$$
The last estimate is the partition comparison in PL220x §5, (12)–(13) and the four-holonomy integral comparison, with absolute $C'$ for $\beta\ge1$, $N\ge8$. Take roots and send $k\to\infty$ **at fixed $\beta$**. This gives all fixed moments of $\sqrt\beta |1-U_p|$ uniformly in $\nu,\beta$.

## Reflection of a color test at a common root

In [PS221 §4](matching221.md) let $\mathbf U$ be the full three-component upper vector, based at a root on the fixed site plane. For a unit vector $v$ let $F_v=f(v\cdot\mathbf U)$ with $f(t)=t,t|t|$ or $t^3$ as required. The two vectors in a reflected square rotate by the same root rotation. Thus
$$
          G=\int_{S^2}(\theta F_v)F_v\,d\sigma(v)
$$
is gauge invariant, for uniform probability $\sigma$. By global color invariance on the finite support, $\nu G=\nu[(\theta F_v)F_v]$ for each fixed $v$. The individual halves need not be gauge invariant, so the positivity assertion for gauge-invariant halves alone is insufficient.

Apply the proof of CU52 §§2–3 to this $G$, rescaled together with its halves to have $|F_v|\le1$ at the fixed cutoff and support. In open temporal gauge along the reflection normal, the two halves use their shared root on the fixed row. The integral can be uniformly approximated by a finite convex combination of reflected squares by joint continuity on compact sets. Each half in this gauge is a continuous function of its rows. The site-cut construction of CU52 §2 permits such half functions separately. Use the same corrected half on both sides of each square. The resulting insertion on the cut is a finite positive sum of operators $B_v^* B_v$ with the convex weights. The total path error can be made below any $\eta>0$. Only the original $G$ has to be gauge invariant before this gauge fixing.

For precision, place $m_N\asymp_{\eta,G}N^4$ copies on the CU52 grid with disjoint enlarged supports on the same cut and disjoint interiors of the slabs on different cuts. The convex combinations preserve the simultaneous insertion identity by multilinearity. For a corrected reading $\widetilde G$ with positive cut operator $A$, the factor $1-t\widetilde G$ inserts $I-tA$ of norm at most one when $t\|A\|\le1$. For $0<t\le1/4$, $\eta\le1$, one has
$e^{-tG}\le (1-t\widetilde G)e^{\eta t+4t^2}$.
Apply the CU52 §3 boundary comparison to the original gauge-invariant exponential and then the cut norm bound in the open cylinder. Jensen and translation invariance give
$$
 -t m_N \nu G\le \log\nu e^{-t\sum_i G_i}
     \le C_\beta N^3+m_N(\eta t+4t^2).
$$
First send $N\to\infty$, then $t\downarrow0$, then $\eta\downarrow0$. Hence $\nu[(\theta F_v)F_v]\ge0$. Gauge averaging also transfers reflection symmetry of the marginal moments. With the one-edge base change of PS221 §4 this is exactly the sign used in its (9), including for the sixth-moment argument of PS221b.

These are all the changed inputs. No single phase was assumed, and no lower bound on its occurrence in a periodic approximation was used. At $\beta_m\asymp\log m$ this still gives no positive limiting scalar ratio at a fixed extra physical time. The extension has no separate numerical or independent verification. The boundary comparison and simultaneous positive insertions require direct review.

## A quantitative consequence for the information test

The following lower uses [QL221 §2](likelihood221.md), [RG219 (3)–(5)](gradient219.md) and PS221b. Write $r=\lfloor\beta^{1/8}\rfloor$ for the length here to reserve $R$ for the side in QL221. For absolute positive constants, all sufficiently large $\beta$, all the indicated laws and every integer $u\ge1$,
$$
       \liminf_{R\to\infty} R^{-3} i_{R,u}(\nu)
          \ \ge\ c\,\beta^{-2}r^{-17}\exp(-C u/r).                  \tag{1}
$$
This does not require the heat-density upper for existence of a limit.

Use the magnetic part $h_B$ of the centered point action, retaining just the twelve spatial faces and the same coefficient $\beta/24$. It is on a single row. The proof of PS221 (2), with the mixed estimate of PS221b, works term by term on this sublist, giving
$$
 C_B(t)=E_\nu[h_B(0)h_B(te_0)]
     =C_{{\rm G},B}(t)+O(t^{-4}r^{-4}+r^{-8}),
 \qquad t^8 C_{{\rm G},B}(t)\to 1/(8\pi^4)
$$
for $4\le t\le r$ in the estimate and $t\to\infty$ for the free term. Three of the six squared orientations remain. Choose $d=\lfloor c_0 r\rfloor$ with $c_0>0$ small and fixed. Put
$$
     S(u)=C_B(u)-2C_B(u+d)+C_B(u+2d) .
$$
By the spectral representation on a single row this inserts the nonnegative factor $(1-z^d)^2$, so all time invariants drop out. At $u=d,2d$ one has $S(u)\asymp d^{-8}$ uniformly. Indeed the free leading differences of $x^{-8}$ are strictly positive, and the relative errors are $O(c_0^4+c_0^8)+o(1)$. By monotonicity and log convexity as in PS221 §6,
$$
                         S(u)\ge c r^{-8} e^{-C u/r}
$$
for every $u\ge1$.

On the two arms in QL221 (6) use $X_i=h_{B,i}(0)-h_{B,i}(-d)$ and $Y_i=h_{B,i}(u)-h_{B,i}(u+d)$ at $N\asymp R^3$ interior positions with disjoint spatial supports. Under the first reference arm, for every fixed second list,
$$
 \int\exp\{t\sum_i X_iY_i-C t^2\beta^2 d\sum_i Y_i^2\}\le1 .
$$
Indeed telescope each row difference on that arm inside the exponent. Apply RG219 (5) for the actual polynomial $h_{B,0}/\beta$ at each step. The inserted product between the two convolution square roots costs at most $\exp(Ct^2\beta^2\sum_i Y_i^2)$ per step. Take the operator norm between the unit $\sqrt p$ ends in place of trace Hölder in RG219 §3. The half factors have squared norm one after Perron division, with the gauge projection retained as in QL221 (6). The other reference arm has mass at most one. Entropy against this tilted product, **including** the random quadratic compensation, gives
$$
 t N S(u)\le i_{R,u}+ C_\beta(u+2d)R^2+C t^2\beta^2 dN .
$$
Here $E_\nu Y_i^2\le C$ by the face bound above. Optimize in $t$, then send $R$ to infinity at fixed parameters. This proves (1).

Thus optimizing the information over arbitrary stationary Gibbs phases cannot give a lattice edge faster than order $\beta^{-1/8}$ through this test. The lower still allows the desired exponential upper at rate of order $1/m$ when $\beta\asymp\log m$. On a separate fast trajectory $m=o(\beta^{1/8})$ it rules that upper out. This is an obstruction for the information estimate, with no inference that its converse must hold.
