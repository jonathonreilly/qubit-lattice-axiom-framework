# CR213x. Which gradient modes reach two separated rows?

26 December 2026 UTC. Use the stationary isotropic four-dimensional Wilson SU(2) cylinder of [ML212c](martingale212c.md), side $s\ge4$, $\beta>0$, with the full time links, true Perron endpoints and unit round metrics. We give a comparison uniform in the amount of extra path on both sides. It concerns **row matrix elements**. Section 3 shows why controlling the whole gradient gap can demand strictly more, even for a Wilson action in a different dimension and group.

## 1. A relative estimate with arbitrary stationary boundary distances

Let $P$ be the physical row transfer in stationary coordinates, and $A$ the **unscaled** full-link gradient operator on a stationary interval of $N$ bonds. Use gauge invariants throughout. Write $J_0,J_b$ for isometric embeddings of a row reading on any two rows $b\ge1$ bonds apart in the interval, so $J_0^*J_b=P^b$. Take any self-adjoint operator $S$ with
$$
             0\le S\le I,\qquad I-S\preceq D b^2 A/\beta
$$
in forms, $D>0$. Examples are the heat at $D b^2/\beta$ and the projection through $\beta/(D b^2)$. Define $K=J_0^* S J_b$ and $C_D=1+(1+\sqrt{8D})^2$. Then
$$
 \tfrac12(I-P^b)\preceq I-\tfrac12(K+K^*)\preceq C_D(I-P^b).
 \tag{1}
$$
On centered rows let $r_j$ be the decreasing transfer ratios and $s_j(K)$ the approximation numbers (singular values for compact $K$), $j\ge1$. Then
$$
       \tfrac12(1-r_j^b)\le 1-s_j(K)\le C_D(1-r_j^b).
 \tag{2}
$$
In particular the hard spectral cut need only lose a fixed amount **between rows** in operator norm. No bound on the multiplicity of invisible gradient states is required. There is no convergence assertion here about the uncompressed gap in ML212c (5).

**Proof.** Write $J_\pm=(J_0\pm J_b)/2$, $d_f=\langle f,(I-P^b)f\rangle$. We have
$$
 \operatorname{Re}\langle f,(I-K)f\rangle
   =d_f/2+\|(I-S)^{1/2}J_+ f\|^2+\|S^{1/2}J_- f\|^2,
        \qquad \|J_- f\|^2=d_f/2.                                \tag{3}
$$
Use the prediction $U$ of [GD119 §3 (7)](singular119.md) on those $b$ bonds for input $f$, with $k=\lfloor b/2\rfloor$. This averages the $b$ bond predictions of $P^k f$. Each uses the two rows transported by the true time links and averages the posterior prediction over the added Gaussian noise. That proof gives
$$
       \langle U,AU\rangle\le (4\beta/b^2)\langle f,(I-P^{2b})f\rangle
                          \le (8\beta/b^2)d_f.
$$
The other estimate needed here is $\|J_+f-U\|^2\le d_f$. Indeed, for ratio $r$, put
$$
 a=b^{-1}\sum_{i=1}^b r^i,\qquad
 H=b^{-2}\left[br+2\sum_{i=2}^b(b-i+1)r^i\right].
$$
The cross term $\langle J_+ f,U\rangle$ has multiplier $r^k a$, and $\|U\|^2$ is bounded above in forms by $r^{2k}H$. For the first claim the two endpoint predictions of one bond are both $P$ applied to its input. For the second, distinct bonds at separation $i-1$ therefore give $P^i$ by conditioning. On one bond, Jensen before averaging the Gaussian gives the upper $P$. Now $2a-H$ is a convex combination of $r,\ldots,r^b$ with weights $1/b,2(i-1)/b^2$ for $i\ge2$ respectively. Thus
$$
 (1+r^b)/2-2r^k a+r^{2k}H
     \le(1+r^b)/2-r^{b+k}\le1-r^b,
$$
using $2k\le b$. The estimates extend from finite spectral spans by continuity and closedness of the gradient form. Use $U$ in the triangle inequality for the middle term of (3). This proves (1). For (2) restrict first to the top $j$ centered transfer modes and use (1) and min-max. For the opposite direction,
$$
                  \|K-P^b/2\|\le\|S-I/2\|\le1/2.
$$
Subtract half the first $j-1$ modes of $P^b$. The two bounds do not require $S$ to commute with time reflection or to preserve the space of row readings. It fixes constants by its form bound.

With $b\sim hm$ for fixed $h>0$, a bound $\|K\|_{\rm centered}\le1-\epsilon$ implies $-m\log r_1\ge-(m/b)\log(1-\epsilon/C_D)$. Conversely a uniform positive physical edge gives uniform loss by (2). Equation (1) applies directly to every unit survivor after any prior wait. An extra invariant state at ratio one has zero deficit, and a single collapsing physical frequency forces the norm to one regardless of its overlap with selected marks. This comparison supplies no independent positive estimate on the interacting norm.

## 2. Ordinary circles and unrestricted update orders

On the ordinary $N$-circle use its own row marginal, centered row space, form and embeddings. Allow a different admissible $S_N$ at each $N$. At fixed $b,s,\beta$, (2) holds for **every limit point** of $1-s_j(K_N)$ at each fixed $j$. Indeed the two-row density against stationary row marginals is $p_b(x,y)p_{N-b}(y,x)/\operatorname{Tr}P^N$ in [PR212c (3)](pressure212c.md). The one-row density tends uniformly to one. Conjugate by its square root to identify the row spaces. The unfiltered two-row operator tends to $P^b$ in Hilbert-Schmidt norm, and the constant projections converge. This gives the lower deficit by subtracting half the unfiltered operator. For the upper use the same fixed $j$ transfer functions and their bond predictions in (3), centering the row functions in the actual marginal. The Gram, overlap and gradient forms on this finite span converge by the same closing kernel on the fixed segment. Only these forms enter the upper. No convergence of the filtered operators is needed. Take this temporal limit before spatial growth and refinement.

For $\beta\ge1$ an example on circles uses **any fixed list** of individual link heat-bath updates, each link visited at most $b^2$ times. If $B=Q_n\cdots Q_1$ is the product of their conditional expectation projections, take $S_N=B^*B$. With $v_i=Q_i v_{i-1}$ starting from $v$ and $w_i=v_{i-1}-v_i$, put $l=\|v\|^2-\|Bv\|^2=\sum_i\|w_i\|^2$. Then
$$
        l+\|v-Bv\|^2=2\operatorname{Re}\sum_i\langle(I-Q_i)v,w_i\rangle .
$$
Cauchy gives $l\le4\sum_i\|(I-Q_i)v\|^2$. This is Gao's quantum union bound in the vector case, cf. [Ryan O'Donnell and Ramgopal Venkateswaran](https://arxiv.org/pdf/2103.07827), §2, where the accumulated failure is paired with the individual initial losses. By the integrated two-link estimate of [HR195 (1)–(2)](refresh195.md) the form hypothesis follows with $D=4C$ there. This uses no pointwise lower on the staple norm and no bound on propagation distance. The projection argument does not apply to configuration-dependent choices of order without further justification.

## 3. An invisible excitation with sharp inverse-square cost

Take **two-dimensional U(1)** Wilson theory on a spatial circle of $s\ge3$ links, $b$ open stationary bonds, link angles of metric $d\theta^2$, $\beta=a\log m$, fixed $a>1$. Write $\gamma_b$ for its first centered invariant full-link gradient level. Uniformly in $s$, as $m\to\infty$,
$$
 \gamma_b\sim \pi^2\beta/b^2\quad(b\sim m),\qquad
 \inf_{n\ge1}\gamma_n\le O(\beta^2 e^{-2\beta})=o(\beta/m^2).      \tag{4}
$$
Meanwhile the physical excited ratios tend to zero as $s\to\infty$ at fixed $\beta$, and the normalized stationary **pair** heat passes the absolute excess test below.

Gauge-fix the time links and the initial spatial tree. The remaining coordinates are the Haar initial holonomy $\theta$ and independent plaquette angles $\phi_{xt}$ of law $\nu(dz)=e^{\beta\cos z}dz/(2\pi I_0(\beta))$, $I_n(\beta)=\int e^{\beta\cos z}\cos(nz)\,dz/(2\pi)$ over a period. Indeed successive spatial links are obtained by adding the corresponding plaquette angle, preserving Haar. No spatial plaquette occurs, and the Perron row is constant. The physical holonomy is advanced by a sum of $s$ increments, giving ratios $(I_n/I_0)^s$, $n\ne0$. Their absolute base has supremum strictly below one for fixed $\beta$ by strict positivity of the density and Fourier decay.

Every row holonomy is uniform conditionally on all plaquettes. Thus the centered sector independent of $\theta$ projects to zero at **each** row. The gradient preserves holonomy Fourier sectors by simultaneous shift symmetry. In sector $n\ne0$ the cost is at least $s n^2/(b+1)$ times the squared norm. Shifting all $s(b+1)$ spatial links by the same angle changes $\theta$ at speed $s$ and fixes $\phi$, so Cauchy gives the claim.

On the $\theta$-independent sector differentiation in the original links gives the quadratic form on plaquette derivatives with matrix
$$
  H_b=\Delta_{\rm space}^{\rm per}+\Delta_{\rm time}^{\rm Dir},
       \qquad \lambda_{\min}(H_b)=\lambda_b=2-2\cos(\pi/(b+1)).
$$
Both Laplacians are positive, acting on separate indices. A temporal link takes a spatial difference, a spatial link a temporal difference with zero exterior values.

The one-angle gap is at least $\beta-5/3$. For odd functions use $L=-\partial_z^2+\beta\sin z\,\partial_z$ with Dirichlet ends on $(0,\pi)$. An even nonconstant eigenfunction gives the same Dirichlet equation after differentiating, multiplying the derivative by $e^{\beta\cos z}$ and reflecting $z\mapsto\pi-z$. Indeed differentiation adds $\beta\cos z$ to $L$. For $v=\sin z\exp(\beta(1-\cos z)^2/6)$, $u=\cos z$, $x=\beta(1-u)$,
$$
  Lv/v=1+\beta+(1+u)\left[-4x/3+(2+u)x^2/9\right]
        \ge 1+\beta-4(1+u)/(2+u)\ge\beta-5/3 .
$$
Integrate the square $v^2 |(f/v)'|^2$ against $\nu$ for the Dirichlet lower, first on compactly supported tests and then by density. Product variance decomposition now gives the lower $(\beta-5/3)\lambda_b$ in the centered zero sector.

For the upper let $h(0)=0$, $h'(z)=1-e^{-\beta\cos z}/I_0(\beta)$, an odd periodic primitive. Write $p=I_0^{-2}$. Then $E_\nu h'=1-p$, $\operatorname{Var}_\nu h'=p(1-p)$. For the normalized first eigenvector $w$ of $H_b$ use $\sum_{x,t} w_{xt}h(\phi_{xt})$. Its quotient is exactly
$$
             \frac{(1-p)^2\lambda_b+4p(1-p)}
                         {\operatorname{Var}_\nu h}.               \tag{5}
$$
The variance term uses every diagonal of $H_b$, including time-link derivatives. Now $p\sim2\pi\beta e^{-2\beta}$ and $\beta\operatorname{Var}_\nu h\to1$ by rescaling $z$ by $\sqrt\beta$ near zero. Indeed $1-\cos z\ge2z^2/\pi^2$ on $[-\pi,\pi]$, the primitive differs from $z$ exponentially little on $[-\pi/2,\pi/2]$ and is uniformly bounded elsewhere by integration of its defining derivative. This proves (4) by taking $b\sim m$ and, separately, sending the length to infinity first in (5).

For $b=1$ write $q=\partial_\theta f$, $d_x=\partial_{\phi_x} f$. Spatial links alone give
$$
  \sum_x(|q-d_x|^2+|d_x|^2)\ge c_0(s|q|^2+\sum_x|d_x|^2),
                         \qquad c_0=(3-\sqrt5)/2.
$$
By min-max the pair heat for the gradient divided by $\beta$ is at most the product of the free circle heat at $c_0 s t/\beta$ and $s$ copies of the $\nu$ heat at $c_0 t/\beta$. For $\beta\ge4$ the latter is at most $1+C_\beta e^{-c_0 t/2}$ for $t\ge1$, by the one-angle gap and finiteness at time one. For any fixed $C,\alpha>0$, at $t=Cm\log(s/m)$ the excess is $O_m((s/m)^{-\alpha})$ as $s\to\infty$ for each sufficiently large $m$. Thus the pair test avoids this obstruction.

A product with a single independent Gaussian chain of [HT212c §4](heat212c.md), energy $\mu/m$ for fixed $\mu>\pi$, gives a nonzero normalized correlation $e^{-\mu T}$ in the physical limit and edge $\mu$. Its interval precision dominates $2\beta(\cosh(\mu/m)-1)I$ by the Neumann difference square and nonnegative endpoint terms. Hence (4) persists. The two normalized pair rates $e^{\mu/m}\pm1$ still allow a positive absolute excess exponent. Adding one Gaussian with energy $1/s$ instead forces the pair test and uniform row loss to fail, even for probes that ignore it.

**Scope and sources.** [Pietro Caputo, Sébastien Ott and Assaf Shapira](https://assafshap.github.io/papers/1D_ON_gap.pdf), (19)–(20), Lemma 2.5 and (26)–(31), factor free increments and localize the cost of changing periodic XY winding near antipodal steps. Their periodic event and temperature-scaled generator do not yield (4). Here the open primitive is weighted by a sine, and the variance of its derivative pays the rare crossings. Compare [Qian Qin](https://arxiv.org/pdf/2201.12500), §2.3, Lemma 2.1, for two orthogonal projections. The intervening $S$ in (1) need not be a projection. [Finite diagnostics](critic213x.py) exercise the inequalities and planted failures. The U(1) calculation does not identify an SU(2) topological mode. Uniform interacting row loss, total matching and vacuum simplicity remain open.
