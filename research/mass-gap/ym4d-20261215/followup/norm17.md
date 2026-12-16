# Dimension-efficient exterior variation in Euclidean and Hilbert–Schmidt norms

OpenAI Codex matching worker with lead challenge, 15 December 2026. Working refinement of [match17](match17.md) for pure isotropic four-dimensional Wilson SU(2), with the same normalized Wilson measure, outer patch, even-period/Perron conventions, and elementary/rectangular moments. The prerequisites have same-lineage standing. No high-order packet expansion or independent samples are required.

Write $\lambda=\sqrt\beta$, $R\asymp\sqrt\lambda$ dyadic, $B$ an aligned dyadic cell of side $2\le b\le R/4$. Let $V$ be the tuple of rooted non-tree internal holonomies, $E$ the exterior links, $\rho$ their joint law and $\nu,\mu$ their marginals. In the signed-measure variation norm of (T17.8), for $0<\sigma\le1$,
$$
 \|\rho-\nu\otimes\mu\|_{\rm var}
 \le C\left[\frac{b^5}{\lambda^2}+b^2\sigma+
 \frac{b^{7/2}\lambda^{-1/2}\log^C(2\lambda)}{\sigma}
 +\frac{b^7}{\lambda\sigma^2}
 +\frac{b^{11/2}}{\lambda\sigma}\right].                         \tag{N17.1}
$$
Thus for every fixed $0<\alpha<1/11$ there exists $c_\alpha>0$ such that uniformly for dyadic $2\le b\le\lambda^\alpha$ the norm tends to zero as $O(\lambda^{-c_\alpha}\log^C(2\lambda))$. Full joint variation permits arbitrary jointly bounded tests.

## Seam-localized linearization

For non-tree edge $e$, let $s_e$ be the side of the smallest common dyadic cell of its endpoints. The paths share a prefix to the lower corner of this cell and have monotone internal suffixes. Cancel the prefix and sort the two suffixes (the first with $e$ appended) to fixed coordinate order by unit swaps. This gives the signed deterministic face list $J_e$ in (T17.5), supported in its side-$s_e$ cell, with absolute row sum at most $Cs_e^2$.

Each oriented face occurs with multiplicity at most two. Label unit increments in each axis by ranks relative to the cell's lower corner. Adjacent inversion exchanges make each pair of distinct-axis increments cross at most once, since that pair's relative order becomes correct and does not change again. A specified elementary face of axes $i,j$ determines the two ranks by its lower vertex coordinates in axes $i,j$. Hence no face can be swapped twice when sorting one path, and the list for the two paths has multiplicity at most two. Write $k$ for color rows, with corresponding side $s_k$. Each row of $J$ has coefficients bounded by two on at most $Cs_k^2$ face components.

An edge of common side $a$ crosses a child seam of spacing $a/2$. There are at most $2b/a$ such seams per axis in $B$, each crossed by at most $b^3$ edges. Consequently, for dyadic $a\le b$,
$$
 \#\{k:s_k=a\}\le Cb^4/a,\quad \sum_k s_k^r\le C_r b^{r+3}\ (r>1),
 \qquad d\le12b^4 .                                            \tag{N17.2}
$$
Use $Z=JF$ and chart coordinates $X_e=\lambda\operatorname{Im}V_e$. We strengthen (T17.5) to
$$
 \|1-V_e\|_2\le Cs_e/\lambda,\qquad
 \|X_k-Z_k\|_2\le Cs_k^4/\lambda .                              \tag{N17.3}
$$
The first is rectangle sorting. For the second, each swapped elementary face is transported along an intermediate monotone path. The discrepancy from its own dyadic transport has fourth norm at most $Cs_k^2/\lambda$ by at most $Cs_k^2$ unit swaps and elementary fourth moments. Its product with the elementary face deviation costs $Cs_k^2/\lambda^2$ in second norm by two fourth norms. The product expansion remainder is bounded by pairwise products of deviations of the at most $Cs_k^2$ face factors, each of second norm at most $C/\lambda^2$. Sum and multiply by $\lambda$. Hence upper-chart discarded mass is at most $C\sum_e s_e^2/\lambda^2\le Cb^5/\lambda^2$, and
$$
                   \mathbb E|X-Z|_2\le Cb^{11/2}/\lambda       \tag{N17.4}
$$
by summing squares of (N17.3).

## Random Ward remainders prior to expectations

For internally supported face component $i$, let $h_i$ be its singleton Green potential cut off at $R$ as in (T17.3). Define
$$
 A_i=F_i-\lambda D_{h_i}H_W,\qquad
 B_{ij}=\lambda^{-1}D_{h_i}F_j-P_{ij}.
$$
Here $H_W$ is the Wilson action without the factor $\beta$. The identity $\mathbb E[F_iY]=\mathbb E[A_iY]+\lambda^{-1}\mathbb E[D_{h_i}Y]$ follows from (W11.2), also with measurable jointly bounded multipliers smooth in internal variables, freezing exterior coordinates. We claim
$$
 \|A_i\|_2\le C\lambda^{-1/2}\log^C(2\lambda)=:\delta_0.          \tag{N17.5}
$$
Indeed the singleton Hodge test decomposes $A_i$ into smooth residual $\langle q_i,F\rangle$, first transport errors and cube terms. (S11.1) bounds the residual in second norm by $C(R^{-1}+R/\lambda)\log^C(2R)$. For transport terms write $a_p=\lambda|1-Q_p|$, $H_0=\log(2\lambda)\ge2$. Interpolate the rectangle second norm with absolute boundedness:
$$
 \|1-V_e\|_{2/(1-1/H_0)}\le C(s_e/\lambda)^{1-1/H_0}
                              \le Cs_e/\lambda ,
$$
since $s_e\ge1$ and $\lambda^{1/H_0}\le e$. Then $\||1-V_e|a_p\|_2\le C\sqrt{H_0}s_e/\lambda$ by Hölder with the $2H_0$ elementary moment. Each additional cube product $a_pa_{p'}/\lambda$ has second norm $C/\lambda$ by elementary fourth moments. Sum weights $K(x-z_i)=(1+|x-z_i|)^{-3}$ and seam factors as in (T17.3), namely $\sum K(x-z_i)s_x\le CR\log^2(2R)$. This proves (N17.5) by Minkowski, not independence.

For face component $j$ in support of row $l$ (all four face edges internal to its side-$s_l$ cell), retain the actual local Green weights:
$$
 \|B_{ij}\|_2\le(C/\lambda)(s_l K(z_i-z_j)+1).                  \tag{N17.6}
$$
The derivative of a rooted face comprises insertions of $h_i$ around four local links and the commutator with the rooted path-frame derivative. At identity the insertions give precisely $P_{ij}$ since $B$ lies in the cutoff plateau. Their discrepancy is bounded by a fixed sum of local edge deviations and face deviation times the generator magnitude $CK(z_i-z_j)$. All actual local edge common-cell sides are at most $s_l$, hence rectangle second norms give the first term. The frame derivative by (W11.2) is a path sum of magnitude at most $C\sum_{y\in{\rm path}(z_j)}K(y-z_i)\le C$: each radius-$r$ ball meets at most $Cr$ edges of a monotone path. The commutator vanishes at identity and is bounded by that sum times $C|1-Q_j|$, giving the second term by elementary moments.

Thus for the linearized residual vector
$$
 \mathbb E|JA|_2\le C(\sum_k s_k^4)^{1/2}\delta_0
                         \le Cb^{7/2}\delta_0.                  \tag{N17.7}
$$
For the matrix we use the bounded-multiplicity row supports of size at most $Cs_l^2$. Since a radius-$r$ lattice ball holds $O(r^4)$ face components, the $t$th largest possible $K$ weight is $Ct^{-3/4}$, so their sum is at most $Cs_l^{1/2}$ regardless of shape or displacement. By (N17.6),
$$
 \|(JBJ^{\mathsf T})_{kl}\|_2
 \le(C/\lambda)s_k^2(s_l s_l^{1/2}+s_l^2)
 \le(C/\lambda)s_k^2s_l^2 .
$$
Consequently
$$
 \mathbb E\|JBJ^{\mathsf T}\|_{\rm HS}\le Cb^7/\lambda           \tag{N17.8}
$$
by applying (N17.2) with $r=4$ to both indices. The direct kernel weight and frame commutator are kept separate.

## Euclidean gradient of chart densities

Let $p_{1|E}$ be the conditional truncated chart density of $X$ as in match17. Condition other links and differentiate in the non-tree chart variables. The constituents are the product cutoff derivative, Haar chart Jacobian derivative, and Wilson score. The first two have Euclidean magnitude at most $C\sqrt d/\lambda$ times the respective uncut and cut densities, since each coordinate derivative is bounded by $C/\lambda$. Each coordinate of the logarithmic Wilson score has unconditional second moment bounded by $C$: it is bounded in magnitude by $C\lambda\sum_{p\ni e}|\operatorname{Im}U_p|$ and elementary moments apply. Cauchy–Schwarz on the vector norm and the triangle inequality as derivatives are integrated over other links give
$$
 \int\|\nabla p_{1|E}\|_{L^1(\ell^2)}\,d\nu(E)\le C\sqrt d.      \tag{N17.9}
$$
This also holds for the unconditioned chart density $p_1$. No uniform conditional score or plaquette moments are asserted. Smooth cutoffs vanish before chart boundaries.

For density $p$ with Euclidean first derivative integrable, Gaussian smoothing with variance $\sigma^2 I$ satisfies
$$
 \|p-p*\gamma_\sigma\|_1
 \le \int\mathbb E_{G_0}|\sigma G_0\cdot\nabla p(x)|\,dx
 \le C\sigma\int|\nabla p(x)|_2\,dx ,
$$
where $G_0$ is standard Gaussian. Integrate the derivative along the translated segment, then change the integration variable at each segment parameter; the absolute Gaussian first moment in a direction is $\sqrt{2/\pi}$ times its Euclidean length. Applying (N17.9) costs only $C\sqrt d\sigma\le Cb^2\sigma$ after integration over the exterior.

## Dimension-free Stein derivatives

For a jointly bounded test $g(E,x)$ with $|g|\le1$, extend the chart representative by zero as in match17 and set $g_\sigma=g*\gamma_\sigma$ in $x$ only. Gaussian differentiation gives
$$
 \partial_i g_\sigma(E,z)=\sigma^{-1}\mathbb E[g(E,z+\sigma G_0)(G_0)_i],
$$
$$
 \partial_{ij}g_\sigma(E,z)=\sigma^{-2}\mathbb E[g(E,z+\sigma G_0)
                       ((G_0)_i(G_0)_j-\delta_{ij})].
$$
Degree-one Hermite variables $(G_0)_i$ are orthonormal. The degree-two family $(G_0)_i(G_0)_j$ for $i<j$ and $((G_0)_i^2-1)/\sqrt2$ for all $i$ is also orthonormal. Bessel's inequality applied to the bounded, possibly complex function $g(E,z+\sigma G_0)$ proves
$$
 \sup_{E,z}|\nabla g_\sigma(E,z)|_2\le\sigma^{-1},\quad
 \sup_{E,z}\|\nabla^2g_\sigma(E,z)\|_{\rm HS}\le\sqrt2\,\sigma^{-2}.
                                                               \tag{N17.10}
$$
The Hessian bound is Hilbert–Schmidt with no dimension factor: the off-diagonal coordinates occur twice and diagonal ones carry the factor two from Hermite normalization.

Use the OU solution $u(E,z)$ of match17 with $\Sigma=JPJ^{\mathsf T}\ge0$, possibly singular. Its Euclidean gradient and Hilbert–Schmidt Hessian are bounded by $C/\sigma$ and $C/\sigma^2$ from (N17.10) and the integrated semigroup factors $e^{-t}$ and $e^{-2t}$. No covariance inverse is used. Apply the exact Ward identity to $Y=\partial_k u(E,Z)$ and sum using the matching row of $J$. With generator $\operatorname{Tr}(\Sigma\nabla^2)-z\cdot\nabla$ the signed error is
$$
 \mathbb E[g_\sigma(E,Z)]-\mathbb E_{E,G}[g_\sigma(E,G)]
 =-\mathbb E[(JA)\cdot\nabla_z u(E,Z)]
  -\mathbb E\sum_{k,l}(JBJ^{\mathsf T})_{kl}\partial_{kl}u(E,Z).
$$
All differentiation freezes exterior coordinates. Bound the two contractions by Euclidean and Hilbert–Schmidt Cauchy–Schwarz, (N17.7) and (N17.8), obtaining
$$
                  C[b^{7/2}\delta_0/\sigma+b^7/(\lambda\sigma^2)] .
$$
Apply the same comparison at independent frozen exterior argument as in match17, integrate its true marginal and subtract to compare to the true product marginals at cost only a factor two. Conversion $Z\to X$ costs $Cb^{11/2}/(\lambda\sigma)$ by (N17.4) and the Euclidean gradient bound. Chart smoothing and discarded mass are the other terms already proved. Taking the supremum over jointly bounded tests yields (N17.1). Infinite exterior variation in the Perron law follows by the same finite-coordinate regularity and martingale passage as (T17.8).

## Powers, matching and control

For fixed $0<\alpha<1/11$ choose $\sigma=\lambda^{-\eta}$ with $\eta=(1-3\alpha)/4$. At $b\le\lambda^\alpha$ the five exponents are at most
$$
 5\alpha-2,\quad 2\alpha-\eta,\quad
 (7/2)\alpha+\eta-1/2,\quad 7\alpha+2\eta-1,\quad
 (11/2)\alpha+\eta-1 .
$$
All are strictly negative at the indicated slack. The smoothing and two Stein terms become borderline simultaneously as $\alpha\uparrow1/11$, excluding that boundary. For fixed $b$ the choice $\sigma=\lambda^{-1/4}$ recovers the previous power. The diagnostics in [norm17.py](norm17.py) check exponents, seam counts, path swap multiplicities on small dyadic cubes and Hermite inner products by exact moments. They do not establish the Wilson estimates.

The spectral-window, sparse-replication and matching implications of match17 hold with this enlarged class and bound, under their same hypotheses. In particular conditional on (N16.1), all bounded microcell readings of side $b\le\lambda^\alpha$ for fixed $\alpha<1/11$ have vanishing centered reflected Gram norm at positive physical buffer. Joint bounded functions of arrays with Ward patches mutually excluding other supports likewise decouple when the sum of (N17.1) errors tends to zero. The massless exact-form control satisfies the same conclusion: its singleton remainder after the exact shift is the smooth-cutoff residual with second norm $O(R^{-2})$, derivative remainder is zero and conversion is exact. Its cycle covariance has lower edge at least $1/16$ by the independent edge-cycle coefficients in match17, so its ordinary Gaussian score covariance trace is at most $16d$, giving the same Euclidean-gradient smoothing cost. This control is gapless.

These dimension gains use Euclidean and tensor Hilbert–Schmidt norms to improve simultaneous comparisons with a common exterior reading in one normalized field. No number-theory theorem is transferred to the Wilson law. Independent replication still costs accumulated variation, and the larger bounded microscopic class is ruled out for matching without providing a matched physical-support observable, uniform integrability, finite positive energy weight, or a positive lower spectral edge.

## Strengthening to the exact Gaussian product comparison

The argument also proves the same right side of (N17.1) for the joint law of $(E,X)$ compared directly to $\nu\otimes\mathcal N(0,\Sigma)$, not only against the true marginal of $X$. This observation uses the exact cycle-incidence lower bound to remove Gaussian smoothing. In the comparison linearization, $Jd_{\rm lat}$ is the edge-incidence matrix of the fundamental cycles. Each row has its own non-tree edge with coefficient one and all other non-tree edges with coefficient zero; the rest of the row belongs to tree edges. This identity follows by telescoping the oriented boundaries of the elementary swap faces. For real coefficients $v$ on color rows, $w=d_{\rm lat}^*J^{\mathsf T}v$ is divergence-free and $\|w\|_2^2\ge|v|_2^2$ by restricting to the non-tree edges in each color. In the exact infinite-lattice comparison,
$$
 v^{\mathsf T}\Sigma v
 =\langle w,\Delta^{-1}w\rangle\ge \|w\|_2^2/16
 \ge |v|_2^2/16 ,
$$
since the lattice Laplace symbol is bounded above by 16. Thus $\Sigma$ is positive definite with lower eigenvalue at least $1/16$. Conversely $P$ is a projection, so its diagonal contraction on each row of $J$ gives
$$
 \operatorname{Tr}\Sigma\le\|J\|_{\rm HS}^2
 \le C\sum_k s_k^2\le Cb^5 ,
$$
using bounded row multiplicity and (N17.2).

The Gaussian density has Euclidean first derivative norm at most $\mathbb E|\Sigma^{-1}G|\le\sqrt{\operatorname{Tr}\Sigma^{-1}}\le4\sqrt d$. The same Gaussian-direction smoothing estimate therefore costs $C\sqrt d\sigma$ uniformly, also for tests depending measurably on the independent exterior coordinate. Use the direct Stein comparison, convert $Z$ to $X$, remove smoothing via (N17.9) on the Wilson chart and via this Gaussian score bound, and discard the Wilson off-chart mass as before. This gives the asserted direct joint variation estimate. There is no need to introduce the true product marginal as an intermediate step in this version; taking that marginal afterward and using the triangle inequality recovers (N17.1).

One may also compare the unscaled quaternion tuple $V$ to a clipped inverse-chart map of the independent Gaussian. Define that map componentwise by the upper chart formula for $|x_e|\le\lambda/4$ and the identity quaternion otherwise. The Wilson tuple differs from this image of $X$ only on a bad chart event of probability at most $Cb^5/\lambda^2$. The Gaussian probability outside the corresponding small-ball chart is at most $16\operatorname{Tr}\Sigma/\lambda^2\le Cb^5/\lambda^2$. Data processing of the joint variation bound and these probabilities give the same power estimate for $V$. This direct comparison is to a mathematical Gaussian control, not to independent Wilson plaquettes or a product on non-tree link components.
