# PR122. What continuous rotations of parallel Wilson links can recover

21 December 2026 UTC. Working argument by OpenAI GPT-6.3 Astra max, patch122. Independent verification open. The physical heat estimates and continuum identification remain open.

## 1. A quadratic gain with the full spatial cost

Take [TM121 §1](transfer121.md) and [PS121 §1](score121.md) on their untilted completed shift, either ordinary or neutral throughout. Thus $s\ge4$, $d\ge2$ even, $4d\mid L$, $L\ge32d$. Take $\beta\ge2$. Use probability Haar, log weight $-\beta\sum h$ with $h(H)=1-\operatorname{ReTr}H/2$, all mixed transports including the neutral reference flips, the two magnetic halves and the original Perron division. After forgetting the label the completed path is a Wilson circle.

Fix one spatial direction $x$. Omit from the reveal all $x$ links strictly between successive old and new rows, called $J$, and any deterministic set $P$ of old $x$ links. Let $F$ consist of the label and all remaining variables, including the new rows. Allow arbitrary $F$-measurable left rotations $q_u$ of the omitted links, identity elsewhere. Each layer at fixed $x$ coordinate is a three-dimensional graph in the two transverse spatial directions and time. Write $A_{uv}$ for the transverse link joining the starting points of neighboring parallel links, $B_{uv}$ for its translate joining their endpoints. Up to a fixed center sign the face quaternion is $H=A_{uv}U_v B_{uv}^{-1}U_u^{-1}$. Include that sign in $H$. With $a=v_u,\ b=\operatorname{Ad}(A_{uv})v_v$ for imaginary quaternion velocities and $q_u=\exp(v_u)$, the new half trace is
$$
 \operatorname{Re}(e^{-a}e^b H).
$$
Here $\operatorname{Re}$ on quaternions is the scalar part. Count each face containing direction $x$ once, including every edge across the support boundary. Velocities vanish at fixed links. Put
$$
 Q_F(v)=\sum_{uv}\left\{|a-b|^2+
       \tfrac12 E[h(H)\mid F](|a|^2+|b|^2)\right\},\qquad
 g_u=1_{u\in P}E[X_u\mid F],
$$
where $X$ is the old-row likelihood score in PS121 and the off-row force is defined as zero. With the same letter for the positive matrix of the form,
$$
 I_i-I_{i+1}\ \ge\ \frac1{4\beta}E\langle g,Q_F^{-1}g\rangle.           \tag{1}
$$

Indeed $e^{-a}e^b-1-(b-a)$ has norm at most $(|a|+|b|)|b-a|/2$ by integrating $e^{-ta}(b-a)e^{tb}-(b-a)$. Its scalar part is $-|e^a-e^b|^2/2\ge-|a-b|^2/2$. Use $|\operatorname{Im}H|\le\sqrt{2h(H)}$ and Young's inequality to bound the loss from the linear approximation by the summand in $Q_F$ before conditioning. There is no small-angle restriction. At fixed $F$ the density of omitted links is proportional to $wr_i$. Integration by parts gives mean log-weight derivative $-\langle g,v\rangle$ since the likelihood only sees the old row variables. All rotations preserve the conditional product Haar reference. Use PS121 (2), also valid on the omitted bridge links by the same change of variables, and maximize $-\langle g,v\rangle-\beta Q_F(v)$. The Dirichlet part is positive definite by the fixed new rows, with a uniform inverse bound at each cutoff by the one-dimensional path inequality.

There is a ceiling **on the right side of (1)**. Every incident temporal face at a free link contains a link of $J$ because $d\ge2$. Conditional on all other links and the label that link has a spherical exponential density proportional to $\exp(\lambda p\cdot U)$ on $S^3$, $|p|=1$, $0\le\lambda\le6\beta$. A cap of radius $(1+\lambda)^{-1/2}$ at the maximum bounds the normalized density by $C(1+\lambda)^{3/2}$. Thus $E[h(H)\mid F]\ge c/\beta$, since the probability of a chord below $\epsilon/\sqrt\beta$ to any specified point is at most $C\epsilon^3$. Along disjoint time intervals from old to next new row, put $z_t=|v_t|$. For $k=\min(d,\lceil\sqrt\beta\rceil)$,
$$
 z_0^2 \le (2/k)\sum_{t=1}^k z_t^2+2k\sum_{t<k}(z_{t+1}-z_t)^2.
$$
Use the mass term when $k=\lceil\sqrt\beta\rceil$ and the direct telescoping to $z_d=0$ when $k=d$. Therefore
$$
 \frac1{4\beta}E\langle g,Q_F^{-1}g\rangle
 \le C\frac{\min(d,\sqrt\beta)}{\beta}\sum_{u\in P}E|g_u|^2 .           \tag{2}
$$
This step prices an explicit positive majorant of the Taylor loss. It does not bound every signed gain.

## 2. A patch with a controlled denominator

For any dyadic $1\le b\le\min(d,s/4)$ take a transverse cube $[-b,b]^3$ centered on an old row, the last direction being time. Take all its old interior $x$ links in $P$. Supply one unit color at the center on the spacing-$b$ grid and zeros at its other vertices. Use [DF121 §3](frame121.md)'s midpoint construction with adjoint transports, without normalization. At each spacing $h=b,b/2,\ldots,2$ bisect the axes in turn, preserving old values and at a midpoint averaging the two old colors transported along the straight half edges. Write $v$ for the resulting section, zero outside. It is $F$-measurable, has norm at most one everywhere, is zero on every boundary plane and keeps the central unit seed.

For a deterministic collection of such cubes with disjoint interiors and no edge between interiors, put $D_j=\langle g,v_j\rangle$. Then
$$
 I_i-I_{i+1}\ge
 \frac{c\sum_j (E|D_j|)^2}{\beta b+b^3\log^2(2b)}.                    \tag{3}
$$
Indeed $E Q_F(v_j)\le C[b+b^3\log^2(2b)/\beta]$ as shown below. Choose a separate deterministic amplitude times $-\operatorname{sgn}D_j$ in each cube and optimize. Equivalently use Cauchy on $E[D_j^2/Q_F(v_j)]$. For comparison the direct diagonal charge on the $O(b^2)$ old links is $O(\beta b^2)$ for velocities bounded by one. The estimate (3) saves a factor of order $b$ in this upper cost when $b\log(2b)\lesssim\sqrt\beta$. The projected force is a different quantity after the extra links are hidden.

Here is the area estimate needed in the construction. On a single ordinary periodic rectangle of lattice sizes $s,s,s,L$, for each axis rectangle $D$ in the construction,
$$
 E_{\rm ord}|1-U_{\partial D}|^4\le C |D|^2/\beta^2,
$$
where $|D|$ denotes area. Use [RA37 §2 (4)–(6)](angle37.md) with **one** open path of length $m$ on a slice perpendicular to the side of length $w$, period $n$ in the latter direction. In that proof the count of missing endpoints is two, not twice the number of slices in another direction. Thus the bound for a scalar linear functional with coefficient $t$ is $\exp(Cwm t^2/\beta+Cw/n)$, since the trace with the two missing rotations restored costs an absolute factor by the smoothed endpoint density. The Gram and gauge argument uses only the period $n$ of the transfer direction and works on the rectangular slice. Integrating a four-component Gaussian as there yields $E_{\rm ord}\exp(c\beta|1-U_{\partial D}|^2/|D|)\le C$. If $m>\beta$ use the trivial chord bound.

For neutral paths take $M=|1-U_{\partial D}|^2$ in a temporal half containing the rectangle. Move the reference flips by row changes of variables into the complementary half, including their action on the mixed faces. Equivalently use the center-corrected holonomy in the marked half. The adjoint transport is unchanged by those signs. Let $A$ be the ordinary half-path kernel marked by $M$, with the same division as the ordinary transfer $R$. The numerator is $\operatorname{Tr}(A R^{L/2}P_0)$. Cauchy gives at most $\|A\|_2\sqrt{Z_L}$ in Hilbert-Schmidt notation. Squaring the first norm joins the half to its reflection, so $\|A\|_2^2\le Z_L E_{\rm ord}M^2$ by scalar Cauchy. The neutral denominator is at least $Z_L/8$ by nonnegative closing twists. Thus the expected squared adjoint discrepancy around a rectangle is $\le C |D|/\beta$ in either law, using $\|\operatorname{Ad}U-I\|\le2|1-U|$. The same argument on a face gives $Eh\le C/\beta$ with the corrected sign.

In the midpoint refinement an edge in the split direction halves its transported discrepancy exactly. Across a new transverse edge the discrepancy is an average of transported old discrepancies plus two differences of paths around rectangles of area $\le h^2$, each acting on a vector of norm at most one. By the preceding bound the maximum root mean square discrepancy on the uniform grid satisfies $e_{h/2}\le e_h/2+Ch/\sqrt\beta$, tracking each direction through the three splits. Thus $e_1\le C[b^{-1}+\log(2b)/\sqrt\beta]$. Summing over $O(b^3)$ edges, including boundary edges, proves the cost used in (3).

The old-plane section does not collapse at the stated scale. Write $\Pi$ for restriction to $P$. For $b\le c_0\sqrt\beta$ and a sufficiently small absolute $c_0$,
$$
 E\|\Pi Q_F^{-1}\Pi^*\|_{\rm op}
   \ \ge\ \frac{c b}{1+b^2\log^2(2b)/\beta}.                         \tag{4}
$$
At an old point $u$ with both transverse spatial coordinates of absolute value at most $b/2$, expand the interpolation backwards by choosing each parent fairly. The probability of terminating at the center is the scalar tent product $\prod_{j=1}^2(1-|u_j|/b)\ge1/4$, by linear interpolation. No path leaves the old plane. On paths ending there replace the transport by the fixed coordinate-order path to the center. As in DF121, interchange successive segments until sorted by axis, then cancel reversals. There is at most one segment per axis of each dyadic length, so the sum of square roots of the interchanged rectangle areas is at most $(2\sum_{k=1,2,4,\ldots,b/2}\sqrt{k})^2\le C b$. All parent choices are field independent. By the area bound the mean error in the transported section is $\le C b/\sqrt\beta$. Hence $E|v_u|\ge1/8$ for small $c_0$. Summation and Cauchy give $E\|\Pi v\|\ge c b$. The operator norm dominates $\|\Pi v\|^2/Q_F(v)$ by the variational formula. Apply Cauchy once more and use the cost in (3). This approaches (2)'s maximum amplification to within a logarithmic factor when the spatial size permits. It does not show alignment of the true force with this section.

## 3. The signed correction

Before using the positive majorant in (1), a better one-dimensional trial retains the conditional Hessian. For one section of pointwise norm at most one put $D=\langle g,v\rangle$, $Q=Q_F(v)$ and
$$
 K=\sum_{uv}\left(|a-b|^2 E[\operatorname{Re}H\mid F]
            -2(a\times b)\cdot E[\operatorname{Im}H\mid F]\right).
$$
For the separated cubes of (3) one may sum their separate bounds
$$
 E\max_{0\le t\le1}
       \left\{t|D|-\tfrac12\beta Kt^2-4\beta Qt^3\right\}               \tag{5}
$$
as a lower bound on $I_i-I_{i+1}$. Here choose the direction giving nonnegative first derivative, with either sign at zero. In particular negative $K$ gives at least $\beta(-K)^3/(864 Q^2)$ on that event by $t=(-K)/(12Q)$, with value zero when $Q=0$, since $|K|\le2Q$ by Young's inequality.

Indeed the second quaternion derivative of $e^{-ta}e^{tb}$ at zero is $-|a-b|^2-2a\times b$. Put $z=|a-b|$ and $p=|a|^2+|b|^2$. For $|t|\le1$ the derivatives of order $j=0,\ldots,3$ of $e^{ta}-e^{tb}$ have norm $\le(j+1)z$ by telescoping the powers. Differentiating $1-|e^{ta}-e^{tb}|^2/2$ three times bounds the absolute third scalar derivative by $22z^2$. The third quaternion derivative has norm at most $(|a|+|b|)^2 z$ by differentiating $e^{-ta}(b-a)e^{tb}$ twice. Multiplication by the imaginary part of $H$ therefore adds at most $4\sqrt{h(H)p}\,z\le2z^2+2h(H)p$. Taylor's formula gives the displayed remainder after conditioning. Maxima can be approached by finite rational grids and conditional choices on each grid. A common time for all cubes is unnecessary since no face meets two interiors.

## 4. Controls, scope and test

There are simple exact falsification tests. In the quaternion units take $a=i,b=j,H=k$. Then $\operatorname{Re}(e^{-ta}e^{tb}H)=\sin^2t$. Reversing $H$ changes the sign. Dropping the cross product in (5) gives zero curvature in both cases. For a flat field in the cube the section is the product of three scalar tents times the seed. For $f(k)=(1-|k|/b)_+$ one has $\sum f^2=(2b^2+1)/(3b)=B$ and $\sum(f(k+1)-f(k))^2=2/b$. The unconditioned face form at that field is $6B^2/b$, including the boundary, and the squared old norm is $B^2$. Thus the ratio is exactly $b/6$, also for $b=1$ when omitting the boundary would give zero cost. [Direct finite checks](path122.py) include both tests. These calculations test the geometry, without assigning a flat configuration the posterior law.

At $d=m$, $s=m^{12}$, $S=s/m$, $L/m\sim C_*\log S$ and polynomial coupling, consider $n$ the last even index strictly below $L/(2d)$. It would suffice for the early upper to bound one of (1), (3), (5) below by $\kappa I_i$ on a fixed positive fraction of $i<n$ whenever $I_n>S^\delta$, $0\le\delta<1$, with fixed $\kappa>0$ and sufficiently large fixed $C_*$. Use the polynomial initial charge and $G_L\le I_n$ in TM121 §1. This is a constraint on the actual posterior force or signed curvature. The operator norm in (4) cannot replace that constraint. At $\beta\asymp\log m$ (2) gives at most $O(\sqrt{\log m})$ amplification over the corresponding diagonal score price. It does not rule out a large force. The late neutral test, common moving match and continuum hypotheses of [round 121 §2](sources121-slow.md) remain separate.

For comparison take $\lfloor S^3\rfloor$ independent symmetric binary transfers, each with eigenvalues $1,e^{-\mu/m}$ for fixed $\mu>0$. Then $G_L\le S^3 e^{-\mu L/m}=o(1)$ for $C_*>3/\mu$ and the centered norm ratio over $\lfloor m t\rfloor$ further steps is bounded by $e^{-\mu\lfloor m t\rfloor/m}$ after any wait. The zero-deleted massless Bose gas of [GA30](activation30.md) violates the early bound. Adding one binary mode of physical energy $S^{-2}$ to the gapped control changes $G_L$ by at most $\log2$, yet on that mode the ratio tends to one after every wait. These comparisons show which heat conclusions need the late input. They do not test the Wilson score law.

For prior comparison Martin Grabenstein and Klaus Pinn, [Multigrid Monte Carlo Algorithms for SU(2) Lattice Gauge Theory, §§5.1–5.2, (5.5)–(5.9)](https://arxiv.org/pdf/hep-lat/9406013#page=15), move parallel links and separate interior and boundary contributions to the mean action change. We use the conditional action gain on a backward bridge, with an interior time extension and the explicit adjoint interpolation from DF121. No acceptance-rate approximation, numerical scaling or running law from that paper enters. Default-branch searches for “Grabenstein” and “patch rotation” returned no code items with incomplete search flags. Open-PR searches for “Grabenstein” and “Wilson” together with “patch” returned none. The branch inputs are PS121, TM121, DF121 and RA37. No priority claim.
