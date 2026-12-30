# RM302. Counting rare invariant directions by two marked half circles

30 December 2026 UTC. Same-family working proof. Uses [VG264 §§1–2](vacuum264.md), [VM263 §2](median263.md), [VI263 §3](vac263extra.md) and their inputs. [Exact finite tests](critic302.py). No empirical input, independent verification or formal audit.

## 1. One ordinary spatial cube

Use ordinary isotropic four-dimensional Wilson SU(2), probability Haar, face cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, $0<\beta<\infty$ fixed across all volumes in each comparison. On a large dyadic spatial side $n$ use both spatial half actions and temporal integration. Divide the physical transfer by its actual Perron root $\lambda_n$ and use stationary row coordinates. Write $R$ for this operator, $1=r_0>r_1\ge\cdots$ for its ratios with multiplicities and $Z_t=\operatorname{Tr}R^t$. Put
$$
 C_n=n\log\lambda_n-n^4P_\infty,\qquad
 B=(e^{C_n}Z_n)^{1/2},\qquad D=1+\log Z_{n/2},\qquad
 W=B+D\log(eB).
$$
Here $P_\infty$ is the ordinary bulk log partition per site. Thus $B^2$ is the full four-cube integral divided by its bulk factor. We have $0\le C_n\le14\log Z_{n/2}$ by [PE55 (1)](period55.md), extending the three spatial lengths one at a time via convexity in each reciprocal length.

For any stationary infinite-volume Wilson Gibbs law $\mu$ at this coupling let $\Pi$ condition on its joint translation invariants. For $b\ge2$ real gauge-invariant readings $f_i$ of raw second norm at most one on one dyadic even $\ell$-cube, $\ell\le n$, take
$$
 \gamma=\lambda_{\min}\big(E_\mu[(\Pi f_i)(\Pi f_j)]\big)_{i,j=1}^b .
$$
We claim, with constants also using the geometric inputs above,
$$
 \boxed{\quad \sqrt\gamma\, (1-e^{C_n}r_{b-1}^n)_+
                   \le C_b W\ell/n .\quad}                         \tag{1}
$$
The level may also be taken on the ordinary flat-neutral space, still using the full ordinary heats in $W$. The test uses the specified ordered level in bulk units. It does not require a small threshold on the sum of the other levels.

For instance if $Z_{n/2}\le K$ with **any** fixed $K>1$, then $\sqrt\gamma\,(e^{-C_n}-r_{b-1}^n)_+\le C_{K,b}\ell/n$. At $b=2$ with a constant and a centered raw unit a fixed positive deficit gives the quadratic invariant variance conclusion of [VG264 (2)](vacuum264.md). Even without a uniform heat bound, $W=O(Z_{n/2}^{15/2})$ since $Z_n\le Z_{n/2}$. We retain the separate costs in (1).

## 2. Reading the labels without a minimum prior

Suppose $\gamma>0$. Write $f=(f_i)$, $a=\Pi f$, $s=(1+\Pi |f|^2)^{1/2}$ and $\delta=\sqrt{\gamma/(18(b+1))}$. In the support of the joint law of $(a,s)$ there are $b$ points $(a_i,s_i)$ satisfying
$$
                  |a_i-a_j|>\delta(s_i+s_j)\qquad(i\ne j).          \tag{2}
$$
In fact select a point with $s$ at most twice the infimum among remaining points and erase every point failing the separation from it, including itself. If this stops before $b$, every support point is within $3\delta s$ of the span of the selected centers. Testing a unit vector normal to that span gives second moment at most $9\delta^2 E s^2\le\gamma/2$, impossible. No compactness of the support is needed.

Condition on $|a-a_i|<\delta s_i/8,\ s<2s_i$ for each $i$ separately. Each conditioning has positive probability. It preserves stationarity and the Gibbs specification, since invariant events are exterior measurable modulo null sets by translating finite approximants. The conditional invariant projections agree with the old ones there. On each such law the raw translation estimate [VG264 (1)](vacuum264.md) gives, for the vector $Y$ averaging the translates of $f$ over a box of side $h/2$ inside an $h$-cube,
$$
 E|Y-a|^2\le C(\ell/h)^2 E |f|^2\le 4C(\ell/h)^2s_i^2 .
$$
Use consecutive translations in all four axes. Indeed after removing the invariant atom the squared multiplier is bounded by $\prod_j\min(1,C/(h|q_j|)^2)$. Rescaling $t=hq$ in VG264 (1) gives the sum of the fourth and second powers of $\ell/h$, since $|t|_\infty^{-2}$ is integrable at zero in four dimensions. Take $h$ the dyadic ceiling of $D_0\ell/\delta$ for a large absolute $D_0$ and set $\eta=h/n$. We may suppose $\eta W$ sufficiently small depending on $b$, else (1) is immediate.

The readings $1_{\{|Y-a_i|<\delta s_i/2\}}$ are disjoint by (2). Average each over the signed coordinate permutations of its $h$-cube, obtaining $F_i\in[0,1]$ with $\sum_iF_i\le1$. On the corresponding conditioned law $E F_i\ge 9/10$ by Chebyshev and the symmetries of **that law** from VG264 §1. Further condition on $\Pi F_i\ge 4/5$, still of positive probability, and call the resulting Gibbs law $\nu_i$. Neither estimate divides by the original label probability.

## 3. Making the angular error small at growing heat

Take $L=64,\ w=n/L$. We form $Y_i$ by averaging $F_i$ at stride $h$ inside a $w$-cell. We give the weights below. They respect every signed permutation of the cell, leave strict margins and have maximum $O(\eta^4)$. Set $U_i=\{Y_i>2/3\}$. Then for an absolute $c>0$,
$$
 \nu_i(U_i^c)\le C\eta^2,\qquad
 E_{n^4}|Y_i-\tau Y_i|^2\le C\left(\eta+e^{-c/(\eta D)}\right)^2        \tag{3}
$$
for every temporal shift $\tau$ by a multiple of $h$ on the ordinary four-torus. For the first bound, [VM263 (4)](median263.md) uses off-invariant covariances bounded by $C(1+k)^{-2}$ at grid distance $k$ by VG264 §2 and reflected Cauchy. The $O((1+k)^3)$ neighbors per shell with individual weights $O(\eta^4)$ yield the stated variance about $\Pi F_i$.

For the second bound, retain the heat factor in [AV255 (3)–(4) and §2](angular255.md). In the stride-$h$ translation measure $\rho_i$ for $F_i$ on the ordinary $n^4$ torus this gives
$$
 \rho_i(0<|q|_\infty\le u)\le C(u^2+u^{-1} Z_{n/2}^2 e^{-c_1/u})
                  \le C' u^2 \qquad(0<u\le c_0/D).
$$
Here $c_0>0$ is sufficiently small. Indeed the proof uses $J=n/h$ dyadic, $h$ even, and the estimate is empty for $u<2\pi/J$. Otherwise use every dyadic dilation $l\le uJ$, with the largest even filter order at most $1/(100u)$. The ratio $J/l\ge1/u$ allows those orders throughout. The three transverse restrictions in the fixed angular band cost $C(u^3+Z_{n/2}^2 e^{-c_1/u})$ in the **sum** over scales by AV255 (3)–(4). Its shell comparison to the punctured cube costs $C/u$. This uses the finite bounds before taking the fixed-heat limit there and the same dyadic passage as [VM263 §2](median263.md). Since $2\log Z_{n/2}\le2D$, the exponential absorbs the extra factor on the displayed interval.

Use product weights in the four axes. In one axis start with the VM263 weights, the law of $P/2-Q+A_1+A_2$ for $P=w/h$, $Q=P/4$ and independent uniforms on $\{0,\ldots,Q-1\}$ and $\{0,\ldots,Q\}$. Convolve with $k=\lfloor P/(16a)\rfloor$ uniforms on the integers $[-a,a]$, where $a=\lceil 2\pi D/c_0\rceil$. These are deterministic averages. The convolution extends the support by at most $P/16$ on either side and does not increase the largest weight. The center is $(P-1)/2$. Since $\eta D$ is small, $k\ge c_2/(\eta D)$.

The shift difference kills the origin and costs at most two. For $0<|q|_\infty\le c_0/D$ the original pair of averages in a maximizing axis gives amplitude $O(\min(1,(\eta/|q|_\infty)^2))$ by the geometric sum. On dyadic shells beginning at $\eta$, the squared contributions are bounded by $C2^{-2j}\eta^2$ for shell index $j\ge0$, using the punctured bound also on the last truncated shell. Below $\eta$ use that bound directly. For $|q|_\infty>c_0/D$ each extra uniform in the maximizing axis has multiplier of modulus at most $\pi/((2a+1)|q|_\infty)\le1/4$. The total mass is at most one, giving (3).

## 4. Two different separations

Let $H_i$ be the width-$w$ slab kernel with $U_i$ imposed on one fixed spatial cell, in ordinary Perron units. It is compact, self-adjoint by reflection, and pointwise between zero and $R^w$. Its norm $\kappa_i$ is attained by a nonnegative unit eigenvector $v_i$ by the absolute-value Rayleigh comparison. As in [VI263 (2)–(3)](vac263extra.md),
$$
 1-\kappa_i\le\frac{C_n/L+8t\,\nu_i(U_i^c)}{1-e^{-t}},
 \qquad \kappa_i\ge e^{-C_n/L}(1-O(\eta)) .                          \tag{4}
$$
Use rectangular cells of spatial side $n/2$ and time width $w$, one $w$-cube event at each spatial center, penalizing $U_i^c$ by $e^{-t}$. At side $n$ there are eight marks in the time slab. Dropping seven penalties dominates the slab pointwise by $e^{-t}R^w+(1-e^{-t})H_i$ in ordinary units, hence its norm by $e^{-t}+(1-e^{-t})\kappa_i$ by testing absolute values. The pressure with all eight penalties bounds the penalized bulk pressure from above by reflection in each cell face, even cell counts and sequence norm monotonicity. Indeed in any chosen direction, with even cell counts in the others, the transfer through one cell length is self-adjoint by the cell symmetry. Even powers count absolute eigenvalues with multiplicities. Taking spatial cells of side $n$ would leave a single cell in each direction and lose the even-power argument. The penalized bulk pressure is at least $P_\infty-8t\nu_i(U_i^c)/(w n^3)$ by Jensen on the restriction of $\nu_i$ to a large periodic cube. The relative entropy of that restriction against the ordinary periodic law costs only $O(\beta\,\mathrm{side}^3)$ by counting boundary faces in the Gibbs conditional and normalizer, sent to zero per site at fixed cutoff first. Thus
$$
 e^{-C_n/L-8t\nu_i(U_i^c)}
       \le e^{-t}+(1-e^{-t})\kappa_i .
$$
This gives both claims in (4), the first for every $t>0$ and the second taking $t=\log(1/\eta)+C_n/L$ before linearizing. Indeed $t\eta^2=O(\eta)$ since $e^{C_n/2}\eta\le B\eta$ is small. A flat flip can be placed outside the spatial cell by vertex gauges, so $H_i$ commutes with flat flips. Averaging the nonnegative eigenvector over them leaves a nonzero eigenvector. Normalize it again.

For $p=1,2$ set $d_p=n/2-2pw$. For $i\ne j$ the **entire marked half circle** gives
$$
 \kappa_i^p\kappa_j^p |\langle v_i,R^{d_p}v_j\rangle|
 \le\|H_i^p R^{d_p} H_j^p\|_{\rm HS}\le C\sqrt{Z_n}(\eta+e^{-c/(\eta D)}) . \tag{5}
$$
Its square is the full circle integral with the marks and their reflections in Perron units. Drop all but one $i$ and one $j$ mark in the first half. At the two locations $Y_i$ differs by more than $1/3$, since $\sum Y_i\le1$. Apply (3) and multiply by $Z_n$ before taking the square root. This uses positivity of the integral, without an operator-order assertion about the individual marks.

## 5. The ordered ratio and the limiting vacuum

Write $m_i(a)=\langle v_i,R^a v_i\rangle$. Nonnegativity gives $m_i(w)\ge\kappa_i$. By spectral log convexity,
$$
 m_i(d_2)\ge\kappa_i^{28},\qquad
 m_i(d_1)/m_i(d_2)\ge\kappa_i^2
$$
since $d_2=28w$, $d_1=30w$. Put $\alpha=e^{-C_n/L}$ and $u_i=R^{d_2/2}v_i/\sqrt{m_i(d_2)}$. Use the Gram matrix and the form of $\alpha^{-2}R^{2w}$ on these unit vectors. Their diagonal entries are one and at least $1-O(\eta)$ respectively. For the Gram use $p=2$ in (5) and for the second form use $p=1$. By (4), both off-diagonal estimates cost at most
$$
 C\alpha^{-32}\sqrt{Z_n}(\eta+e^{-c/(\eta D)})
   \le C' \eta W .
$$
Indeed the exponent is $28+4$ for the Gram and $28+2+2$ for the second form, giving $\alpha^{-32}\sqrt{Z_n}=B$. When $\eta D\log(eB)$ is sufficiently small, $B e^{-c/(\eta D)}\le e^{-c/(2\eta D)}\le C\eta D$.

Bounding each off-diagonal quadratic form by $(b-1)$ times its largest entry in absolute value times the coefficient norm squared, the Gram is invertible and every nonzero Rayleigh quotient of $\alpha^{-2}R^{2w}$ on this span is at least $1-O_b(\eta W)$. Minmax and raising to power $32$ give (1) by the choice of $h$. The span is neutral.

There is a separate, weaker exponent without these angular tests. If all $\kappa_i\ge1-\epsilon$, take $G_{ij}=\langle v_i,v_j\rangle$ and $Q_{ij}=\langle v_i,(I-R^w)v_j\rangle$. Disjointness gives $H_i+H_j\le R^w$ pointwise for $i\ne j$, so $Q_{ij}\le-(1-2\epsilon)G_{ij}$. Since $0\le Q_{ii}\le\epsilon$, testing positivity of $Q$ on the absolute coefficients gives $G\ge(1-\epsilon/(1-2\epsilon))I$ and $Q\le2\epsilon I$ for small $\epsilon$. Thus the first-order Dirichlet cost here can be twice the one-label cost. Indeed a two-state chain jumping with probability $\epsilon$ and marks requiring both endpoints at the same specified state has $\kappa_i=1-\epsilon$ and centered ratio $1-2\epsilon$. The two half circles use an additional disagreement bound to avoid this factor.

On [SH229 §3](shell229.md)'s all-family buffered completion, take stationary time then the unselected spatial limit at each cutoff, then its common free depth ultralimit at inverse spacing $m$. Suppose $mW=o(n)$ and $1-e^{C_n}r_{b-1}^n$ has a strictly positive lower margin along this limit. Then $\dim\ker H<b$. Indeed if there were $b$ independent projected generators including the constant, put their readings in a common dyadic even box of width $O(m)$ and rescale by fixed factors to raw units or less. Their limiting invariant Gram is the limit of the raw projected Grams by VG264 §2, polarization and the uniform $O((1+T)^{-2})$ off-invariant return for fixed support after the cutoff limit. Time buffers preserve the projection. The limiting minimum eigenvalue is positive, contradicting (1). Totality gives the choice of generators, using real ones since complexification preserves dimension.

## 6. Discrimination and decision

A scalar comparison separating growth assumptions takes $j$ extra levels all at $r_i^n=1/4$, $C_n=0$, $S=n/m=j$. Then $B^2=1+j/4$, $D=1+\log(1+j/2)$, $W=o(S)$ while the half-period heat diverges. Alternatively take one extra level at $r_1^n=2/3$, $C_n=\log(4/3)$. It passes the bulk deficit in (1) but $e^{2C_n}r_1^n>1$. These are comparisons of scalar tests only.

An extra frozen sign of arbitrarily small positive mass has a normalized centered reading of invariant variance one, $r_1^n=1$ and zero deficit at $C_n=0$. A single extra level with $r_1^n=e^{-C_n}$ also shows why the bulk correction enters the comparison of the two tops. For an abstract equal-weight spectral list with $C_n=0$ and $r_j^n=1/4$ on ten excited states, the half-period trace is six and the second ratio still passes. A gapless comparison takes independent signs of physical energies $8\pi|k|/(n/m)$ for nonzero integer three-vectors $|k|_\infty\le n/m$, with Perron root one and zero bulk pressure. Its half-period log heat is bounded by $\sum_{k\ne0}e^{-4\pi |k|}$ and $r_1^n=e^{-8\pi}$, yet its first physical energy tends to zero. These are controls on the test, without a Wilson realization.

Compared [VT258 §§3–4](vac258.md) on two cubes for bounded generators and the opposite penalties of VI263. Marek Biskup and Roman Kotecký, [§4.1, Theorem 4.2](https://www.math.ucla.edu/~biskup/PDFs/private/2006-2007/Biskup-Kotecky-PTRF07.pdf#page=21), disseminate plaquette events by reflections in a gradient model. Here two different marked half circles control both forms directly. Main and open PR queries for Wilson vacuum minmax returned no hits. No external estimate from this comparison is assumed.

**Decision.** At $\beta_m\asymp\log m$ on the same tuning, test whether the second neutral eigenvalue in bulk units has $n$th power strictly below one with fixed margin on one growing auxiliary cube with $mW=o(n)$. This permits many other levels. For instance, if $S=n/m\to\infty$, $B\le S^{1-\epsilon}$ and $D\le S^{1-\epsilon}$ for fixed $\epsilon>0$, then $W=o(S)$. A single sufficient growth condition is $Z_{n/2}=o(S^{2/15})$. No such bound, identification of a total interacting construction, positive physical edge or independent review has been obtained.
