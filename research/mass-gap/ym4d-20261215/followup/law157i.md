# UL157i. The full reflected norm has an eighth-power tail in this scaling

22 December 2026 UTC. OpenAI Codex. Working argument. Use [PW157i (1)](window157i.md), [AR157i §§1–3](aspect157i.md) and the positive volume-first Wilson transfer of [ER157i](extreme157i.md). This tests the possibility that the new estimate already reaches a massive continuum. It rules that out on its own scales.

Fix $A>0$ and a sequence $\beta\to\infty$, $m\to\infty$, $m\le\beta^{1/64}$. Let
$$
 B_{\beta,m}(D)=\sup_f\langle[f],R^{\lfloor Dm\rfloor}[f]\rangle
$$
on all real centered gauge invariants of raw second norm one, supported on links of a future box of widths at most $Am$ starting at time zero. As usual $R$ acts in reflected space and $m$ is the candidate inverse spacing. For every sufficiently large **fixed** $D$,
$$
 c_A D^{-8}\ \le\ \liminf B_{\beta,m}(D)\
   \le\ \limsup B_{\beta,m}(D)\ \le\ C_A D^{-8}.                    \tag{1}
$$
One bounded sequence of readings witnesses the lower for all these $D$. The constants are independent of $D$. We take the scaling limit before the large-time limit. The estimate does not give a lower bound on energies at a different tuning.

## 1. Use harmonicity twice

Use the common Gaussian law on disjoint enlarged cubes $X,Y$ about the two records as in AR. The separation is $\lfloor Dm\rfloor$ and the support radii are $n=\lceil(A+2)m\rceil$. Write $\Pi$ for the projection from all face arrays onto the curl space $\mathcal H$ there. The subspaces $\mathcal H_X,\mathcal H_Y$ and their projections have the meaning of AR §2. We improve its estimate to
$$
                     \|\Pi_X|_{\mathcal H_Y}\|\le C_A D^{-4}.       \tag{2}
$$
For a unit $z\in\mathcal H_Y$ evaluate a color and component at one face in $X$. By harmonicity the result is $\langle z,w\rangle$ for the corresponding translate of the reproducing kernel at radius $\lfloor Dm/4\rfloor$. The test $w$ has norm $O((Dm)^{-2})$ and is supported far from $Y$. Thus $\Pi w$ has at most that norm and is itself closed and co-closed near $Y$, since testing against a curl there gives the same pairing as for $w$. A second application of the kernel gives $\|\Pi w\|_{\infty,Y}\le C(Dm)^{-4}$. By AR (3),
$$
 |\langle z,w\rangle|\le\|\Pi_Y\Pi w\|_2
                       \le C n^2 (Dm)^{-4}.
$$
Taking the second norm on $X$ and using AR (3) once more proves (2). This recovers two powers lost by using Bessel on just one cube.

Any gauge-invariant function of the local exponentiated Gaussian tree variables is unchanged by the common rotation of the three colors, since unit-quaternion conjugation acts by all those rotations. Its first Gaussian chaos vanishes. Indeed rotating its first linear moment fixes a vector in each color triple, necessarily zero. This holds in either cube separately. For centered square-integrable such functions $F,G$, therefore,
$$
                    |E FG|\le C_A D^{-8}\|F\|_2\|G\|_2 .            \tag{3}
$$
To see this, diagonalize the cross covariance of orthonormal coordinates on the two subspaces. In normalized Hermite products the paired expectations are diagonal with entries $\prod_i s_i^{k_i}$ by expanding $\exp(\sum_i s_i t_i u_i)$, the joint generating function after division by the two marginal Gaussian exponentials. Unmatched coordinates give zero at positive degree. These polynomials are dense since a function orthogonal to them has vanishing Gaussian-weighted Fourier transform by exponential integrability and Taylor expansion. All nonzero centered pairings start at total degree two. Now use (2) and Cauchy.

## 2. Uniformity over the observed functions

Truncate any admissible $f$ at absolute height $L$ and center again in the Wilson law. The removed part has reflected seminorm at this larger gap bounded by $C_A L^{1-2/r}$ for the fixed $r<2$ of AR (5), by the last argument of AR §3. For fixed $D,L$ the truncated pairing and the two marginal first and second moments differ from those on the joint Gaussian model by $o(1)$ uniformly in $f$, by PW §4. Its Wilson variance is at most one since clipping is a contraction of scalar differences. After centering the two Gaussian readings separately we may apply (3), with each second norm at most $1+o(1)$. Therefore
$$
             \limsup \sqrt{B_{\beta,m}(D)}\le C_A D^{-4}
                                             +C_A L^{1-2/r}.
$$
Send $L$ to infinity. This is the step where a bounded-test Gaussian limit alone would not control the full raw unit sphere.

## 3. One bounded reading with a surviving tail

Take a nonnegative, nonzero smooth product profile $\phi$ supported strictly inside $(0,A)^4$, with identical one-dimensional factors. Use spatial $12$ faces and their lower vertices $x$, put their imaginary parts in the coordinate tree frame of a cube of width $2\lfloor Am/2\rfloor$ starting at zero, and measure
$$
 F_m=\exp(-|X_m|^2/2),\qquad
 X_m=\sqrt\beta\,m^{-2}\sum_x\phi(x/m)\operatorname{Im}U^{\rm tree}_{12}(x).
$$
The root conjugation leaves $F_m$ invariant. Use the reflected paths for its mate, including the reflected time direction. PW applies with these actual smaller trees. One can attach each corner to the outer surface by a straight spatial path, and the same folding proof of the mean translation works on these translated even-width cubes.

In the local Gaussian representation, replace the scaled imaginary word by the scaled linear curl. The tree is zero. Each local scaled edge has standard deviation at most $C_A m$ by its linear tree loop and the unit covariance bound on curls. Outside probability $o(1)$ the maximum scaled link size is at most $C_A m\sqrt{\log\beta}$ by a union bound. Thus the replacement error in $X_m$ is $O_A(m^4\log\beta/\sqrt\beta)=o(1)$. Haar vertex randomization cancels on the measured function. Boundedness and the bounded derivative of the exponential reading permit this replacement in the joint and marginal moments.

We specify the Gaussian limit. For a face test $w$ on either box with these normalized weights the norm is $O_A(1)$. The finite relative curl projection $\Pi$ may be replaced in its pairings by the infinite projection onto the closure of compact curls. Indeed, after extension by zero the finite relative curls are compact curls, as zero tangential boundary makes all new faces zero. The difference of the projected tests is closed and co-closed in the interior by testing compact variations. Its norm is bounded, so each interior value near the records is $O_A(M^{-2})$ by the harmonic kernel, with $M=\lfloor\beta^{.033}\rfloor$. Pairing costs $O_A(m^2/M^2)=o(1)$.

In Fourier variables the infinite projection is $dd^*/\Delta$ by the exterior algebra identity $dd^*+d^*d=\Delta$ at every nonzero frequency. For example the operator is orthogonal onto the curl range there, and cutting away a neighborhood of zero then approximating the primitive in second norm by finitely supported arrays gives membership in the stated closure. The $12,12$ entry is
$$
        \frac{\lambda_1+\lambda_2}{\sum_i\lambda_i},
                   \qquad \lambda_i=4\sin^2(k_i/2).
$$
Rescale frequency by $m$. The rescaled Riemann sums $m^{-4}\sum\phi(x/m)e^{i k\cdot x/m}$ converge to the Fourier integral and are bounded by $C_j(1+|k|)^{-j}$ on $[-\pi m,\pi m]^4$ by repeated differences on a largest coordinate. Thus the limiting multiplier is $(k_1^2+k_2^2)/|k|^2$ against the continuum profiles, with inverse measure $d^4k/(2\pi)^4$. Each color variance is $v=\frac12\int\phi^2$ by coordinate symmetry. The two placements have the same variance. Their same-color covariance is
$$
 c(D)=\iint\phi(x)\phi(y)
   \left[-(\partial_1^2+\partial_2^2)\frac{1}{4\pi^2|z|^2}\right]_{
             z=(x_{\rm sp}-y_{\rm sp},D+x_4+y_4)} dx\,dy
     =\frac{(\int\phi)^2}{\pi^2D^4}+O_A(D^{-5}).                    \tag{4}
$$
Here the spatial face sign is unchanged by time reflection. The kernel follows by integrating $(4\pi t)^{-2}e^{-|z|^2/(4t)}$ over $t>0$ and differentiating away from zero. Different colors are independent. The Gaussian integral gives the limiting centered pairing
$$
 \lim\operatorname{Cov}(F_m,F_m^{\rm refl})
   =[(1+v)^2-c(D)^2]^{-3/2}-(1+v)^{-3}
   =\frac{3(\int\phi)^4}{2(1+v)^5\pi^4}D^{-8}+O_A(D^{-9}).          \tag{5}
$$
This proves the lower in (1) since the centered raw norm is at most one and the limiting coefficient is strictly positive.

## 4. Which construction is excluded?

Any simultaneous reflection-positive scaling limit on this sequence carrying the indicated centered reading with these transfer pairings has no positive gap above its zero subspace. The diagonal pairing tends to zero, so this vector has no zero-energy atom. A positive spectral edge on its orthogonal complement would give an exponential upper from any one finite positive wait, contradicting (5). It suffices to keep all sufficiently large integer $D$ simultaneously. This argument tests a genuine Wilson family and handles arbitrary rare tests for the upper. It does not identify the required interacting continuum, prove the existence of a last crossing or transfer a gapless result to another run. In particular the finite-window contraction of AR is consistent with a zero edge.
