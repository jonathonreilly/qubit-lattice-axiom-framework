# CG215. Two bounded point signals and the array test

27 December 2026 UTC. Free-field controls for [LN215](line215.md), not Wilson examples. In the four-dimensional Gaussian model of [FL213x §3](floor213x.md) with multiplier $[\delta^2+\sum_j4\sin^2(p_j/2)]^{-1}$, take
$$
   \delta=\mu_m/m,\qquad \mu_m=1\ \text{or}\ m^{-1/2},
   \qquad h_m=m\sin(X/m).
$$
Use infinite-volume centering (zero) and normalize $g_m=h_m/\sqrt{C_m(2m)}$ by its infinite-volume axial return. For $d=\lfloor bm\rfloor$, each fixed $b>0$,
$$
                         J_d(g_m)\asymp_b 1/\mu_m .                  \tag{1}
$$
Both choices have all fixed separated product limits, nonzero and with simple vacuum. The first passes the array test, the second fails.

Write $G$ for the infinite covariance. The sine formula gives $C_m(k)=m^2 e^{-G(0)/m^2}\sinh(G(k)/m^2)$, hence $C_m(2m)\asymp m^{-2}$ by the free axial scaling. At fixed separated positions $m^2G$ tends to the continuum kernel at mass $\lim\mu_m$ by the same spatial Fourier scaling with translation phases. In the signed-exponential expansion of a fixed sine product every surviving term has cross factors meeting every vertex. Each cross factor after subtracting one is $O(m^{-4})$. Each normalized insertion costs $O(m^2)$, so only pairings survive and give the corresponding Gaussian limits. The one-particle mass is respectively one and zero. The constant is the sole time invariant in either Gaussian Fock space because the zero momentum point has zero one-particle measure.

On a torus of side $2dp$ use the same positive-mass Gaussian action. The slab kernels are selfadjoint Hilbert–Schmidt with polynomial insertions by the positive mass on both ends. Empty kernels are positive by the exponential series for $\exp(\sum x_i y_i)$ after the Gaussian half weights. Thus the root limit argument of [AN215 §2](analytic215.md) applies, using Lebesgue integrals and restricting the empty integral to $[-1,1]$ at each site for the lower. The mixed array inequality [PH215 (4)](phase215.md) applies to the point polynomials and absolute powers too, by bounded truncation in each finite Gaussian integral.

The torus covariance is the sum of the positive infinite covariances over the images. This follows by periodizing the massive Green equation, with absolute convergence by the axial bound below. Positivity also follows from the random-walk expansion. At maximum distance $k\ge1$, $G(x)\le C k^{-2}e^{-c\delta k}$ by using a longest coordinate as time and bounding the spatial phases by one as in FL213x. Hence the off-diagonal row sum on the regular grid is at most
$$
 \sum_{r\in\mathbb Z^4\setminus\{0\}}G(2dr)
     \le C_b m^{-2}\sum_{k\ge1} k e^{-c_b\mu_m k}
     \le C_b (m\mu_m)^{-2}.
$$
Including the diagonal adds at most a fixed constant, since its nonzero images are already covered by this infinite-grid bound. Wick pairing of one $X$ per vertex gives $J_{d,p}(X)\le C_b/(m\mu_m)$ by summing partners for the first remaining vertex recursively. Cauchy followed by Wick pairing of six slots per vertex likewise gives $J_{d,p}(|X|^3)\le C_b$, using the full row sum and at most six slots at each site. By the same multilinear expansion as PH215 (4),
$$
 |J_{d,p}(h_m)-J_{d,p}(X)|\le J_{d,p}(h_m-X)
                      \le (6m^2)^{-1}J_{d,p}(|X|^3).
$$

For the lower take $p$ through multiples of an even $q\asymp1/\mu_m$, $q\ge2$. Each block of $q^4=M$ grid points has pair covariances at least $c_b\delta^2$. Indeed the maximum separation is $\le C_b/\delta$. In the representation $G(x)=\int_0^\infty e^{-\delta^2 t}\prod_{i=0}^3\Pr(N_i-N'_i=x_i)\,dt$, use independent Poisson variables of mean $t$ (Fourier transform gives the stated multiplier). On $[A_b/\delta^2,2A_b/\delta^2]$ choose $A_b$ so $|x_i|\le\sqrt t$. Each difference probability is at least $c/\sqrt t$ by summing $\asymp\sqrt t$ pairs of counts within $2\sqrt t$ of the mean, each count of probability at least $c/\sqrt t$ by Stirling. Integrate to obtain the lower bound. Retain only Wick pairings inside each block. Their root is at least
$$
              ((M-1)!!)^{1/M}\sqrt{c_b}\,\delta
                   \ge c'_b \sqrt M\,\delta\ \ge c''_b/(m\mu_m).
$$
Take the root limit, apply the sine error and normalize. This proves (1). It shows a genuine limitation even with local bounded marks, matching at every fixed order and simple vacuum. The same two bounds on the root hold uniformly for $m^{-1}\le\mu_m\le1$. Indeed the full row sum stays bounded throughout this range, the block argument uses $q\asymp1/\mu_m$ without changing any constants, and the normalization comparison is uniform by taking convergent subsequences of $\mu_m\in[0,1]$. No conclusion is drawn from that argument about smaller masses.

## A gapless signal that passes

On the same $\delta=m^{-3/2}$ trajectory take the hypercubic radius-two field
$Y=\sum_{j=0}^3\Delta_j^2 X$, where $\Delta_j=T_j+T_j^{-1}-2$, and the bounded mark $h=\sin Y$. Write $s_j=2\sin(p_j/2)$, $S=\delta^2+\sum_{j=1}^3s_j^2$ and $\cosh\omega=1+S/2$. For a longest coordinate $k=|x_0|>4$, the spatial multiplier of the covariance of $Y$ is
$$
              \left(S^2+\sum_{j=1}^3s_j^4\right)^2
                        \frac{e^{-k\omega}}{2\sinh\omega}.
$$
Indeed a normal second difference acts by $2\cosh\omega-2=S$ away from contact. The expression is bounded by $C(\delta+|p|)^7 e^{-c k(\delta+|p|)}$. Thus the covariance is $O(k^{-10})$ in every direction. At $k=\lfloor Tm\rfloor$, $T>0$, zero spatial displacement and $\mu_m\to\mu_*\in[0,1]$, the axial covariance multiplied by $m^{10}$ tends to
$$
 \int_{\mathbb R^3}\frac{(\lambda^4+\sum_j u_j^4)^2}{2\lambda}
              e^{-T\lambda}\frac{d^3u}{(2\pi)^3},
                  \qquad \lambda=\sqrt{|u|^2+\mu_*^2}.
$$
Indeed set $u=mp$ and use $m\omega\to\lambda$, with the displayed exponential bound for domination. The same convergence with spatial phases holds for convergent bounded physical displacements with positive time gaps. In the case here $\mu_*=0$, so scaling gives a positive constant times $T^{-10}$. The spacing limit is taken before sending $T$ to infinity. At each cutoff the energy at zero momentum is strictly positive.

On a side-$2dp$ torus let $G_{ij}$ be these covariances between regular array points. By the image sum $R=\max_i\sum_{j\ne i}(e^{|G_{ij}|}-1)=O_b(m^{-10})$, using summability in four dimensions. Expand the sines into exponentials with signs $\sigma_i=\pm1$ and the cross factors into $1+(e^{-\sigma_i\sigma_j G_{ij}}-1)$. With $N=p^4$, a surviving graph must touch every vertex by the sign average. For $0<R\le1$ it follows that
$$
 \left|E_{\rm tor}\prod_i\sin Y_i\right|
    \le R^{N/2}\prod_{i<j}\left(1+\frac{e^{|G_{ij}|}-1}{R}\right)
    \le(eR)^{N/2}.
$$
The zero case is immediate. The variance of $Y$ stays bounded and converges by dominated convergence of its four-dimensional Fourier integral (the numerator vanishes to order eight). The infinite-volume normalization divisor is therefore comparable to $m^{-5}$ by the sine formula. Hence the normalized root stays bounded at each fixed $b>0$. For fixed order, a cross factor on a separated configuration costs $O(m^{-10})$ and each normalized insertion costs $O(m^5)$. Only perfect matchings survive, with the variance factors canceled by the normalization. The limiting normalized axial return is $(2/T)^{10}$, excluding both a static component on that vector and a positive edge. Thus the signed array bound alone is compatible with a gapless detected sector even for a bounded local hypercubic mark.

[Finite controls](control215.py) check Gaussian pairing costs, sign cancellation and the normal difference formula including a failing contact. No independent or formal verification.
