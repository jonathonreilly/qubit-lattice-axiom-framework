# DP252. A sharp Wilson rectangle law on the time scale of the bare coupling

28 December 2026 UTC. Assume [LL247 §§1–5](local247.md), including its reflection and ordinary mean inputs. Work with isotropic four-dimensional pure Wilson SU(2), probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ once per face, stationary time first at periodic spatial side $s\in8\mathbb N$, then $m\to\infty$, $s/m\to\infty$, $\beta\asymp\log m$. Use the **unprojected** true Markov crossing $P$ of [GH250 §1](gauge250.md), with both spatial half weights, division by the top eigenvalue and positive Perron conjugation. It acts componentwise on real quaternions with their Euclidean dot product. Its stationary pair $(X,Y)$ in temporal gauge has both Perron ends. Write $E_f$ for expectation with density $f(X_0)^2$ on this process.

For every fixed $a,C<\infty$ with $a,C>0$, every real gauge-invariant unit $f$ with $\langle f,(1-P)f\rangle\le a/m$, every oriented nearest-neighbor spatial edge $e=(u,v)$ and every integer $0\le l\le C\beta$, uniformly,
$$
 E_f[X_{0,e}\cdot X_{l,e}]=\exp(-l/(2\beta))+o(1).                 \tag{1}
$$
The dot product equals the half trace of the $1\times l$ rectangle after restoring the time links. More precisely the probability spectral law $\nu$ of $A=\beta(1-P)$ at the unit $F(X)=f(X)X_e$ tends weakly to $\delta_{1/2}$. The two propagating endpoints carry gauge charges. This measures a particular spectral law and gives no lower bound on support in the vacuum complement. The scale $l/m$ tends to zero.

## 1. The spatial resistance

Count each positive-direction edge once on $\mathbb Z^3$. A walk carries its signed traversal counts. With $I$ ranging over finite real flows of divergence $\delta_u-\delta_v$, and $\phi$ over finitely supported nonconstant real potentials,
$$
 \inf_I\|I\|_2^2
   =\sup_\phi \frac{(\phi_u-\phi_v)^2}{\|\nabla\phi\|_2^2}
   =\tfrac13.                                                       \tag{2}
$$
Subtract finite circulations from the unit edge. Their closed span has orthogonal complement equal to the closure of compact gradients. Indeed each such gradient is orthogonal, while any vector in the complement has zero circulation around all plaquettes. In Fourier space it is parallel almost everywhere to the difference vector $d_j=e^{ik_j}-1$, hence belongs to that closure by cutting away a ball at zero frequency and approximating the scalar multiplier by trigonometric polynomials. Project the unit edge onto this subspace. Its squared norm equals both extrema and is the normalized torus integral of $|d_1|^2/\sum_j|d_j|^2$, giving (2) by symmetry.

Each fixed flow can be written as $\sum_p w_p I_p$ for finitely many walks from $u$ to $v$, with signed weights summing to one. Subtract the unit edge and decompose the circulation into cycles by following positive flows after reorienting negative ones, subtracting the minimum along each cycle. Insert a cycle as a detour from the initial vertex, returning by the reversed access path, and subtract the walk without the detour. All finite objects below fit in the spatial torus eventually.

## 2. Upper on the limiting mean by changing the path

For one such fixed representation set $H=\sum_p w_p U_p$, with $U_p$ the spatial walk product, and $\widetilde F=fH$. By LL247 §2, every fixed contractible loop has mean squared chord from identity $O(1/\beta)$ under $f^2$. Indeed fill it with a fixed number of faces and use the triangle inequality, since each face has squared chord twice its action divided by $\beta$. Thus $\|\widetilde F-F\|_2=o(1)$. Stationarity and Minkowski give
$$
 \langle\widetilde F,A\widetilde F\rangle^{1/2}
 \le \left(\tfrac\beta2 E_f|H(Y)-H(X)|^2\right)^{1/2}
       + O_{I,a}(\sqrt{\beta/m}),                                  \tag{3}
$$
where constants may depend on the chosen walk representation.

The squared difference is invariant after transporting $Y$ at both endpoints by the time links to $X$. Restore these links, permitted by the invariant tilt. Put the walks inside a single LL247 box at depth comparable to $B=\lfloor\beta^{1/29}\rfloor$. Move the tilt to an exterior row at distance $O(B)$ at cost $O_{I,a}(\beta\sqrt{B/m})$ in the scaled expectation. In the common tree gauge and chart of LL247 §3, with coordinates $z$ and $M=C_0B^2\sqrt{\log\beta}$, the transported difference times $\sqrt\beta$ is, up to overall orientation,
$$
                \sum_j I_j (dz)_{0j}+O_I(M^2/\sqrt\beta).
$$
Here $0j$ denotes the temporal face over spatial edge $j$. At first order walks add signed edge coordinates. The vertical terms telescope to the two endpoints. The error tends to zero even throughout the enlarged chart.

On good exteriors the chart integral is bounded above by the full Gaussian second moment times $e^{2\delta}/(1-O(\beta^{-24}))$ for the linear expression, by LL247 (4) and its normalization argument. Per color the conditional variance is at most $\|I\|_2^2$ since the curl covariance is a projection. The conditional mean squared averaged on good exteriors is $O_{I,a}(B^{-4})$ by LL247 (5). The discarded exteriors and missed chart cost $O_{I,a}(\beta\,\beta^{-24})$ using the bounded original walks. Thus (3) gives
$$
              \limsup\langle\widetilde F,A\widetilde F\rangle
                   \le \tfrac32\|I\|_2^2.
$$
For each fixed $L>0$ apply the bounded truncation $\min(A,L)$, replace $\widetilde F$ by $F$, then take the infimum over fixed flows in (2). Hence $\limsup\int\min(\lambda,L)d\nu\le1/2$. This gives tightness along every cutoff sequence and mean at most $1/2$ in every weak limit. It does not bound the untruncated limiting sequence of means by $1/2$.

## 3. Upper on the inverse moment by gauge differentiation

Fix $\phi$ in (2) with $\Delta=\phi_u-\phi_v\ne0$. Choose fixed paths from $u$ to each vertex in the support and its neighbors, with products $L_w(X)$, $L_u=1$, $L_v=X_e$. For each of the three imaginary quaternion units $b$, set $b_w=L_w^{-1}bL_w$. At fixed $X$ differentiate the gauge change of $Y$ by $g_w(r)=\exp(r\phi_w b_w)$ at zero, identity off the support. Call this derivative $D_b$. The only varying factor of the conditional probability density in $Y$ is the temporal interaction, giving logarithmic derivative
$$
                         S_b=\beta\sum_j X_j\cdot D_bY_j.
$$
Take $G$ transforming like the link $e$ under vertex gauges. Then $D_bG(Y)=\phi_u bG(Y)-\phi_v G(Y)b_v$. Since $F(X)b_v=bF(X)$, Haar integration by parts against the pair density gives
$$
 -3\Delta\langle F,PG\rangle
       =E\left[(G(Y)-G(X))\cdot\sum_b bF(X) S_b\right].
$$
Indeed $(D_bG(Y))\cdot bF(X)=\Delta G(Y)\cdot F(X)$. Only derivatives along gauge orbits occur. For the resolvent used below equivariance follows by commutation and a continuous version exists because $P$ has a continuous kernel on the finite compact row space. Orthogonality of the three $bF$ and Cauchy give
$$
 9\Delta^2|\langle F,PG\rangle|^2
       \le 2\langle G,AG\rangle\,\beta^{-1} E_f\sum_b S_b^2.        \tag{4}
$$

A second integration by parts gives $E_f S_b^2=-E_fD_b S_b$. On an edge $j=(w,z)$,
$$
 D_b^2Y_j=-(\phi_w^2+\phi_z^2)Y_j-2\phi_w\phi_z b_wY_j b_z.
$$
Both imaginary multipliers are skew and commute as left and right operators. Hence $X_j\cdot b_wY_j b_z=(b_w X_j b_z)\cdot Y_j$, differing from $-X_j\cdot Y_j$ by at most $|b_w X_j-X_j b_z|$. On the finitely many edges with nonzero cross term this has expectation $O_{\phi,a}(\beta^{-1/2})$ by the loop estimate of §2 on $L_w X_j L_z^{-1}$. It follows that
$$
          \beta^{-1} E_f S_b^2\le\|\nabla\phi\|_2^2+o_\phi(1).
$$
The replacement of the two transported generators by a common one is used only in this averaged bound.

For $d>0$ let $G=(A+d)^{-1}PF$ and $Z=\langle F,PG\rangle=\langle G,(A+d)G\rangle$. By (4), including $Z=0$,
$$
 Z=\int \frac{(1-\lambda/\beta)^2}{\lambda+d}\,d\nu(\lambda)
       \le\frac{2\|\nabla\phi\|_2^2}{3\Delta^2}+o_\phi(1).
$$
Removing the numerator changes the integral by at most $2/\beta$ since $0\le P\le1$. Pass to a weak limit, optimize over fixed $\phi$ by (2), then let $d\downarrow0$. Every limit has inverse moment at most two. Its mean is at most one half. Equality in Cauchy forces concentration at $1/2$.

## 4. Conversion, comparison and limits

The scalar $\langle F,P^lF\rangle$ integrates $(1-\lambda/\beta)^l$ against $\nu$. On compact $\lambda$ intervals this differs from $e^{-l\lambda/\beta}$ by $o(1)$ uniformly for $l\le C\beta$. Tightness and concentration give the right side of (1). Changing the last $f$ to the first costs at most $\sqrt{2al/m}$ by stationary displacement. All bounds used fixed comparison objects independent of the sequence of tilts and placements, giving the stated uniformity. With the additional fixed-$K$ posterior inputs of [RE251 (2)](repeat251.md), for its band and observed times, replacing both links by those directions costs $O(\beta^{-1/2})$ in (1).

At $l/\beta\to0$ this says only that the return approaches one. It gives no derivative there. A mass $1/L$ escaping to spectral location $L$ changes a first moment by order one without changing the weak limit as $L\to\infty$. Nor does a single rectangle bound arbitrary functions of many observations. Tensoring an independent stationary fair sign with persistence $\exp(-1/m^2)$ preserves the original untilted rectangle while allowing a centered energy tending to zero in physical units. A static sign permits another invariant. These controls change the dynamics.

Compare [GH250 (2)](gauge250.md) on all local charges, [RE251 §1](repeat251.md) on the displacement upper, and P. Boyle and G. S. Bali, [The Static Potential to second order in lattice perturbation theory](https://arxiv.org/pdf/hep-lat/0110118), §§1–2, especially (3) on a large-time logarithmic derivative. No perturbative coefficient or infinite-time static potential is imported. Here the bare time is at most a fixed multiple of $\beta$ and the tilt may be arbitrarily rare. Main searches for “Wilson dipole” and “Wilson effective resistance” and the open PR search for “Wilson dipole” returned no matching statement.

**Decision.** Use the transported score and path optimization to test higher representations or several intervals. A limiting first character cannot settle an all-event pressure bound. The total interacting match, unselected vacuum and physical gap remain open. Same-family exploratory derivation and [finite controls](dipole252.py). No empirical or framework input.
