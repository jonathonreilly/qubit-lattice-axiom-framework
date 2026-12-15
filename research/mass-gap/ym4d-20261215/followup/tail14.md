# A Wilson spectral density test on shrinking energy intervals

OpenAI Codex local-witness worker, 15 December 2026. This strengthens the **unseeded** part of [band14](band14.md) to a single reflected mark, growing time separation and moving energy windows, in the same pure isotropic Wilson $SU(2)$ theory. It is a working argument using the rectangle and Ward estimates of [ward10](ward10.md) on the [cylinder](cylinder11.md).

Let $a$ be the dyadic packet length, $L$ the even spatial period, and $J$ a positive integer. Along any sequence with
$$
 a,J\to\infty,\qquad L/a^2\to\infty,\qquad
 J^{20}\left(a^3\log a/\sqrt\beta+1/a\right)\to0,                 \tag{T14.1}
$$
take the one centered conditional vector $w_a$ of the right-hand sinc mark of band14, with $k=3$ and positive-time center $4a$. Use the spectral variable $E=-a\log x$ of normalized one-step transfer $R$ at eigenvalue $x$. A zero eigenvalue can be discarded because of buffering. Write $\sigma_a$ for the spectral measure of $w_a$. For **each** $0<l<r<\infty$,
$$
     J^{20}\sigma_a([l/J,r/J])\longrightarrow
         \frac{e^{-v} B^2}{6\,20!}(r^{20}-l^{20}),              \tag{T14.2}
$$
where $v$ is the limiting one-color variance. Write $A,B_s$ for the temporal and spatial bump functions of ward10 respectively. The positive constant is
$$
 B=\frac{(\int A)^2(\int B_s)^2}{2(2\pi)^3}
       \int_{\mathbb R^3}\frac{p_3^6(p_1^2+p_2^2)}{|p|}e^{-|p|}\,d^3p.
$$
Thus the quantitative conclusion concerns the Wilson transfer at the varying cutoffs themselves. For example take $\beta=a^8$, $J=\lfloor a^{1/21}\rfloor$. It provides no guarantee of a surviving excitation at any proposed physical mass scale.

## Reflection and frame error

For fixed integer $h\ge1$ the Laplace value at $4hJ$ is the connected Perron covariance of the reflected mark on the left and the translate of the original mark on the right. Their centers are separated by $D=(8+4hJ)a$ steps. The scalar test on the left has reversed temporal bump $A(-t)$, with the same spatial differences and spatial plaquette orientation. The reflected tree on the left needs attention for this **self** covariance.

In the left cell replace its reflected paths by the standard paths used in ward10. Align the two cell roots by one straight segment along time of length at most $4a$ (the other three coordinates agree). In the norm of the color packet this common alignment changes nothing. For each face base the difference of the aligned transports has second norm at most $C a/\sqrt\beta$. Indeed sort the closed walk formed by the joining segment and the two paths by coordinate, keeping the order within each coordinate. For either dyadic suffix the sum of the square roots of its segment lengths is $O(\sqrt a)$. Reflection changes signs of temporal segments only. Each exchange of perpendicular segments of lengths $u,v$ costs at most $C\sqrt{uv/\beta}$ by (W10.6) and translation invariance, also for reversed orientations by reflection. The sorted walk cancels in each coordinate. Sum the costs of all exchanged pairs by the square of the square-root sum. This includes the one extra segment and all endpoints, even when the reflected cell lies one layer off the standard cell convention.

Conjugating a curvature vector by the two transports therefore changes it by mean absolute value $O(a/\sqrt\beta)$ via Cauchy–Schwarz and (W10.2). The sum of the absolute packet coefficients is $O(a^2)$ and the sinc of the norm is one-Lipschitz as a unit-sphere average of characters. Thus replacing that mark costs $O(a^3/\sqrt\beta)$ in the bounded connected covariance. The replacement only compares expectations. It imposes no equality of the two original vectors.

## Uniformity at growing shift

By (T14.1), $D=o(a^2)$. In the proof of (W10.8) use $R_0=a^2$ for the Green cutoff radius and translate the grid to the first center. Both packet centers are still aligned with the side-$4a$ cells. Use a common cutoff that is one on the radius-$R_0$ ball of the first center. Its transition annulus is at distance comparable to $R_0$ from **both** centers, so the residual still costs $O(1/a)$ and the exact quadratic pairing holds.

Bound the two contributions to each potential separately by the respective centered profiles of ward10. In summing the local errors use radius-$20a$ balls and dyadic shells about the **respective** centers. The count in (W10.7) is unchanged because the number of fixed seams per line in an interval of length $O(b)$ is $O(b/a)$ for $b\ge a$, independently of the interval origin. The same grid shifts give the same upper bound on the probability that a fixed seam belongs to a coarser level. All shell sums for the two profiles can therefore be added with the original constants. The global path length and differentiated face costs in (W10.8) do not depend on the offset. Take infinite temporal period first as in cylinder11. This gives
$$
 \int e^{-4hJE}d\sigma_a(E)
   = e^{-v_a}\left(\frac{\sinh c_{a,D}}{c_{a,D}}-1\right)+o(J^{-20}),
$$
where $v_a\to v$ is the common scalar variance by reflection. Here $c_{a,D}$ uses the reversed scalar bump on the left and the original on the right.

## Long-distance lattice Fourier asymptotic

Write $s_i(p)=2\sin(p_i/2)$, $\gamma(p)=2\operatorname{arsinh}(|s(p)|/2)$ for three spatial frequencies. Set
$$
 A_a(y)=a^{-1}\sum_{t\in\mathbb Z} A(t/a)e^{-yt},\qquad
 B_a(p)=a^{-3}\sum_{x\in\mathbb Z^3} B_s(x/a)e^{-ip\cdot x}.
$$
The time Fourier coefficient at integer $b$ of $(2\cosh\gamma-2\cos p_0)^{-1}$ is $e^{-|b|\gamma}/(2\sinh\gamma)$ by summing two geometric series. Since $D>2a$ separates the supports, the two time sums factor with equal signs after reflection. Thus
$$
 c_{a,D}= a^{10}\int_{[-\pi,\pi]^3}
   \frac{s_3^6(s_1^2+s_2^2)}{2\sinh\gamma}\,
   e^{-D\gamma} A_a(\gamma)^2 |B_a(p)|^2 \frac{d^3p}{(2\pi)^3}.
$$
The power ten is twice the sum of two from the four-dimensional scaled packet and three from its difference normalization. Substitute $p=q/D$. Then $(D/a)^{10} c_{a,D}\to B$ by dominated convergence. Indeed $\gamma\asymp|p|$ on the cube, $A_a(\gamma)=O(e^{a\gamma})$, $B_a$ is uniformly bounded and the scaled integrand is bounded by $C|q|^7 e^{-c|q|}$ for an absolute $c>0$ once $D\ge4a$. At fixed $q$, $a/D\to0$ gives the two bump integrals by Riemann sums. Consequently
$$
 J^{20}\int e^{-4hJE}d\sigma_a(E)\to \frac{e^{-v}B^2}{6(4h)^{20}}
                       \qquad(h=1,2,\ldots).
$$
This step uses the two **independent color directions on one field**. A single direction would produce a different first nonzero power of the cross term, and independent Wilson samples would have zero connected covariance.

## Moving window

Push $J^{20}\sigma_a$ forward by $E\mapsto y=JE$, tilt by $e^{-4y}$ and push to $[0,1]$ by $z=e^{-4y}$. These positive measures have convergent total masses and every integer moment by the preceding formula with $h=1,2,\ldots$. The corresponding limiting measure comes from applying the same tilt and last pushforward to
$$
                   \frac{e^{-v} B^2}{6\,19!}y^{19}\,dy.
$$
This follows by integration by parts. Polynomial approximation on the compact interval proves weak convergence, including uniqueness at both endpoints. Undo the tilt on $[l,r]$, whose endpoints are continuity points. This yields (T14.2). For the difference vector $(I-R^{4a})w_a$, replace $J^{20}$ by $J^{22}$ and multiply the limiting density by $16y^2$, by uniform convergence on that same compact window.

The [finite checks](tail14.py) test the transfer kernel, scaling powers and moment factors. They cannot justify the prior Wilson estimates or extrapolate the shrinking weight to a fixed overlap. The next test is whether moving-window **upper** bounds can be made exponentially strong on all local marks at a scale beyond the Gaussian regime. No matched construction, general gauge group result or mass gap follows.
