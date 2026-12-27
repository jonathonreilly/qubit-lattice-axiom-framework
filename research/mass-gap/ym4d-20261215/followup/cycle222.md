# CT222. A common period removes both endpoint trials

27 December 2026 UTC. Working argument on the supplied isotropic pure Wilson SU(2) model of [DI222](decrease222.md). Fix $0<\beta<\infty$, integer $u\ge1$, $b=u+1$. The spatial side is $R$, $V=R^3$. Take a time circle of $N$ steps, a multiple of $b$, with $N\ge2b$. Use the ordinary periodic law $\mu$, Haar probability and cost $\beta(1-\operatorname{Tr}U_p/2)$, integrating temporal links in the symmetric transfer $T$ with the two spatial half weights. Set $Z_N=\operatorname{Tr}T^N$, $K=T/\lambda$ in true Perron units, and $P(x,y)=K(x,y)\Omega(y)/\Omega(x)$ with positive unit Perron vector $\Omega$. Every time offset below comes from **one** field unless replication is explicit.

## 1. A normalized tensor with no optimization

Use indices modulo $N$ and define
$$
 \begin{split}
 W&=T/Z_N^{1/N},\\
 S_W&=\sum_{t=0}^{N-1}\log
      \frac{W^u(X_{t+1},X_{t+b})}{W^b(X_t,X_{t+b})},\\
 A_W(\theta)&=E_\mu e^{-\theta S_W},\qquad
 C_W(\theta)=-(\theta NV)^{-1}\log A_W(\theta).
 \end{split}                                                       \tag{1}
$$
Take transfer powers before evaluating the ratio. The exponential uses entrywise powers. The prescription
$$
 \boxed{\quad N=bR,\quad\theta=1/(b\sqrt R),\qquad
       0\le C_W(\theta)\longrightarrow
       D(u)=\min_\nu\delta_u(\nu)\quad}                             \tag{2}
$$
needs no Perron data, chosen phase, optimized boundary input, qualitative heat-density estimate or infinite-row Markov assumption. The limit is spatial at **fixed lag and coupling**. The minimum is over all translation-invariant infinite-volume Wilson Gibbs laws.

**Exact cancellation.** Let $G_N=\log\operatorname{Tr}K^N$. Then $S_W=S_K+G_N$ with
$$
 S_K=\sum_t\log\frac{P^u(X_{t+1},X_{t+b})}{P^b(X_t,X_{t+b})}.
$$
All Perron vector factors cancel over the offsets. The correction satisfies $0\le G_N\le C\beta V$ by positivity, monotonicity and the bounded one-step kernel. For each residue $a$ modulo $b$, put
$$
 H_a=\prod_{t\equiv a\bmod b}
           \frac{P^b(X_t,X_{t+b})}{P^u(X_{t+1},X_{t+b})}.
$$
Then $E_\mu H_a=1$ exactly. Replace each $K$ by $P$ in the cyclic density by telescoping. In each block write $x,y,z$ for its first, second and final rows. Integrating from $y$ to $z$ gives $P^u(y,z)$. The ratio cancels it and integration in $y$ against $P(x,y)$ gives $P^b(x,z)$. All blocks of this residue have disjoint interiors. The skeleton has its original trace normalization. Hölder, including the constant one with weight $1-b\theta$, gives
$$
        A_W(\theta)=e^{-\theta G_N}E_\mu\prod_a H_a^\theta
              \le e^{-\theta G_N}\le1\qquad(0\le b\theta\le1).     \tag{3}
$$
The offsets overlap. Dropping the factors $\Omega$ on a single residue is generally invalid.

**Upper on the cost.** For any translation-invariant Wilson Gibbs law $\nu$, restrict its actual field to links by starting sites in this box, identifying outgoing links with wrap coordinates. Its divergence to $\mu$ is at most $C\beta(V+NR^2)$ by DLR, changing only faces at seams, counting normalization and averaging over the exterior. Entropy against the tilted law gives
$$
 C_W(\theta)\le (NV)^{-1}E_\nu S_W+
                  C\beta\theta^{-1}(N^{-1}+R^{-1}).
$$
For offsets not crossing the time seam, the expectation per spatial site in $S_K$ differs from $\delta_u(\nu)$ by at most $C_\beta b/R$ by DI222 (2a). For the other $b$ offsets pay $C\beta$ each per site by the kernel comparison there. Consequently
$$
 C_W(\theta)\le D(u)+C_\beta(b+\theta^{-1})(N^{-1}+R^{-1}).         \tag{4}
$$

**Lower on the limiting cost.** Tilt $\mu$ by $e^{-\theta S_W}/A_W$. The new law is invariant under every lattice translation. Its divergence to the original law is $O(\beta\theta NV)$ by $|S_W|\le C\beta NV$. Each local weak cluster for $R,N\to\infty$, $\theta\to0$ is a Gibbs law. Indeed fix a continuous real cylinder test and subtract its conditional Wilson integral in a fixed finite set of links. Color its translates in the four-dimensional torus into boundedly many lists with disjoint enlarged supports including incident plaquettes. In each list condition on the complement of the union of updated sets. The residuals are independent, bounded and centered, so the exponential moment of their sum at $t$ costs at most $C t^2$ times the list size in logarithm by bounding the tilted second derivative. Use Hölder across colors. Entropy and optimization bound the absolute tilted mean of the one residual by $C_\beta\sqrt\theta$ by translation invariance. Take local limits and use continuous cylinder density. A tilt on a single seam would require a separate argument for time invariance.

Nonnegative divergence gives $C_W(\theta)\ge E_{\rm tilt}S_W/(NV)$. The fixed-lag tiling in DI222 (2a) identifies the limit of the latter on any converging subsequence with $\delta_u$ of its cluster, since $G_N/(NV)\to0$. This proves (2), more generally whenever $b$ is fixed, $\theta\to0$, $R\theta,N\theta\to\infty$. Every cluster minimizes the same decrease and the divergence divided by $\theta NV$ tends to zero. There is no rate in this last conclusion.

For an actual finite array use the weighted cells of [NP221 §1](pressure221.md) of diameter at most $R^{-1}$. A log path integral of length $k$ changes by $O(\beta kV/R)$ after lifting representatives to their cells, including pinned endpoints and the trace. In the log tilted partition and its normalization the total error divided by $\theta NV$ is $O(\beta(\theta^{-1}+b)/R)$. Thus the grid gives the same limit. No exact gauge projection on the grid is required.

## 2. What conditioning and replication cost

For $n$ independent fields $S_W$ adds and $A_W$ is raised to the $n$th power. Sharing one field would evaluate $A_W(n\theta)$ instead. At (2), (3) covers at most $\sqrt R$ identical factors, with no stochastic variance reduction. Under restriction to an event $E$ of probability $p$, $E_\mu[e^{-2\theta S_W}\mid E]\le e^{-2\theta G_N}/p$ for $2b\theta\le1$. The mean also changes. Independent separate rejection costs $n/p$ trials in expectation, while the product event $E^n$ has probability $p^n$.

For exact independent fields and exact kernel evaluations the unconditional relative-error probability at tolerance $\eta$ for the sample mean is at most
$$
             \frac{e^{-2\theta G_N}}{n\eta^2 A_W(\theta)^2}.
$$
The sufficient count at fixed tolerance and fixed failure probability is at most $\exp[O_\beta(\theta NV)]$ up to fixed factors by boundedness. At (2) this is subexponential in four-volume, potentially **larger** than exponential in spatial volume. It excludes sampling, trace and kernel evaluation costs. One trajectory supplies the whole common-period scalar, not $N$ independent samples.

## 3. An upper on every ordinary circle

Put $h_i=E_\mu\log K^i(X_0,X_i)$, $1\le i\le N$, and $d_i=h_i-h_{i+1}$ for $1\le i<N$. Keep the common period and its normalized expectation in every term. A useful sign and a one-step bound are
$$
 \begin{aligned}
 d_v-d_{v+1}
    &=I_\mu(X_1;X_{v+1}\mid X_0,X_{v+2})\ge0
                         &&(1\le v\le N-2),\\
 Q_{r,u}:=I_\mu(X_r;X_{r+u}\mid X_0)
    &=h_u-h_{u+r}+h_N-h_{N-r}
      \le r(d_u-d_{N-1})=r Q_{1,u} &&(r\ge1,\ u+r<N).             \tag{5}
 \end{aligned}
$$
For the first identity condition on both outer rows. The joint density divided by the product of its two marginal densities is
$$
 \frac{K^v(X_1,X_{v+1}) K^{v+2}(X_0,X_{v+2})}
      {K^{v+1}(X_0,X_{v+1}) K^{v+1}(X_1,X_{v+2})}.
$$
This also holds when the outer rows coincide at $v+2=N$. For the second use the two arcs as in [IP191 (1)](offset191.md). Bound the successive early differences above by $d_u$ and the late ones below by $d_{N-1}$. Finally $d_{N-1}\ge0$ is the mean divergence of the first circle step given $X_0$ from its true Perron transition. The extra eigenfunction logarithms cancel by stationarity.

At $u\ge2$, $l=\lfloor u/2\rfloor$, these identities give the true finite Wilson bounds
$$
 \begin{split}
 0\le C_W(\theta)-G_N/(NV)&\le d_u/V\le
         \frac{G_l-G_N}{(u-l+1)V},\quad 0<b\theta\le1,\\
 0\le Q_{1,u}/V&\le d_u/V,\qquad
 0\le d_{N-1}/V\le\frac{G_1-G_N}{(N-1)V}.                         \tag{6}
 \end{split}
$$
Use (3) and Jensen, then sum the decreasing sequence starting at $l$. Indeed $h_l-h_N\le G_l-G_N$ by kernel Cauchy, since the row density is $e^{-G_N}K^N(x,x)$ and Jensen applies to the ratio of the two diagonals. For $d_{N-1}$ start at 1. These inequalities remove the extensive static term and gain one power of the lag over the raw heat bound. They still allow the massless rate. In (6) the upper from $Q_{1,u}/V+d_{N-1}/V$ may be much better than the heat comparison.

In particular whenever the ordinary circles have a local limit $\nu$ at fixed $u,\beta$ with $N,R\to\infty$, $Q_{1,u}/V\to\delta_u(\nu)$ by (6) and DI222 (2a). This experiment can retain a different phase from (2). For an upper on $D(u)$ one such limit suffices. There is no converse here.

## 4. A fixed square root at one random link

Order the $3V$ spatial links of $Y=X_1$ deterministically. Draw a uniform index $i$ independently of the field. With $x=X_0,z=X_{1+u}$ compare the conditional Haar densities at that link
$$
 f_i=p(Y_i\mid x,Y_{<i},z),\qquad
 g_i=p(Y_i\mid x,Y_{<i}),\qquad
 J=1-\int\sqrt{f_i g_i}.
$$
Both use the actual **same observed prefix**. The densities in this display are functions of a free link argument. Before conditioning on a prefix they come from the respective full-row densities
$$
 \frac{K(x,y)K^u(y,z)}{K^{u+1}(x,z)},\qquad
 \frac{K(x,y)K^{N-1}(y,x)}{K^N(x,x)} .
$$
Integrate the suffix including $i$ for the prefix normalizer, and just the strict suffix for the numerator. Singular vectors, Perron data and pointwise powers of an extensive likelihood are unnecessary. At every finite size in the ordinary nondegenerate geometry,
$$
  0\le J\le1,\qquad
  6 E J\le Q_{1,u}/V\le C(1+\beta) E J .                            \tag{7}
$$
There are six incident plaquettes, so after any of these conditionings a single-link density is between $e^{-12\beta}$ and $e^{12\beta}$ by the full conditional and projection. With $w=f_i/g_i$, use
$$
 (\sqrt w-1)^2\le w\log w-w+1
       \le C(1+\log^+ w)(\sqrt w-1)^2.
$$
For the lower subtract the square to obtain $2\sqrt w(\sqrt w\log\sqrt w-\sqrt w+1)$. For the upper the ratio is continuous with removable value 2 at one, bounded through four, and for $w\ge4$ the square is at least $w/4$. Integrate against $g_i$ and apply the chain rule over all links. At fixed cutoff the comparison loses no exponential rate. This is a fixed fractional comparison on **one conditional link**. The corresponding inference from a fixed fractional power on the whole row would lack this uniform log ratio.

For $n$ independent draws of the experiment, exact conditional integration assumed, the chance of error above $\eta E J$ is at most $1/(n\eta^2 E J)$ for $E J>0$, using $J^2\le J$. At a proposed absolute upper $a$ the chance of error above $\eta a$ is at most $1/(n\eta^2 a)$ when $E J\le a$. These counts at a given threshold have no spatial volume charge, apart from drawing and evaluating each sample. The per-link affinity $1-J$ multiplies for independent copies at their own prefixes. Reusing a field does not give those independent draws.

## 5. Discriminating tests

For the real massless oscillator comparison remove the zero mode. Use independent standard stationary Gaussian coordinates of one-step ratios $r=e^{-\omega}$, $\omega=2\pi|k|/R$ on the frequency grid. Close the Gaussian transitions at period $N$ with trace normalization. This control is noncompact, so check (2) directly. At fixed $u$, on $1\le u\omega\le2$ the mean of $S_K/N$ per coordinate tends uniformly to
$$
             \tfrac12\log\frac{1-r^{2b}}{1-r^{2u}}\ge c/u.
$$
Indeed the transition at length $k'$ is Gaussian of mean $r^{k'}x$ and variance $1-r^{2k'}$. The cyclic covariance at separation $j$ is $(r^j+r^{N-j})/(1-r^N)$, by summing translates of the infinite covariance, or inverting the cyclic squared-difference form. This gives convergence of all needed fixed moments. The log ratio sum is a constant plus a quadratic form involving fixed shifts. The form and covariance both have operator norms bounded uniformly in $N$ on this shell at fixed $u$, by absolute row sums. Whitening and diagonalizing thus bounds the centered log moment at $-\theta$ by $C_u N\theta^2$ for small $\theta$, using $-x-\log(1-x)=O(x^2)$. The shell costs at least $c/u$ per mode in the limit before spatial division. All other mode costs are nonnegative by (3) with $K$. The shell has at least $cV/u^3$ modes. Thus (2) fails the needed exponential upper by at least $c/u^4$ even with no vacuum degeneracy.

A [stronger determinant test](shell222.md) works at every admitted tilt on the shell. The one-coordinate test fails as well, in **any orthonormal basis of the retained real modes**. Conditional on $X_0$, the squared correlation of $Y$ and $z$ in one mode is
$$
 \rho^2=\frac{\sinh(\omega)\sinh((N-b)\omega)}
                {\sinh(b\omega)\sinh((N-1)\omega)}
              \le 1/b .
$$
Substitute the cyclic covariance in the conditional two-by-two matrix, using $\sinh(b\omega)\ge b\sinh(\omega)$. On the shell it is at least $c/u$ in the fixed-$u$ limit. Hence the conditional information per spatial volume is at least $c/u^4$. In matrix order the conditional covariance of $Y$ with $z$ also observed dominates $(1-1/b)$ times that without $z$. The comparison survives a common basis change and the same preceding coordinates by minimizing the residual variance over linear predictors. Thus at any step the fractional variance removed, $x$, lies in $[0,1/b]$. The mean affinity of the two conditional scalar laws is
$(1-x)^{1/4}/\sqrt{1-x/4}$, by integrating the two normal square roots and averaging the normal shift of variance fraction $x$. Its deficit is comparable to $x$ on $[0,1/2]$, as is the conditional information $-\log(1-x)/2$. This recovers the lower for the average deficit without applying the compact-link density bound to Gaussians.

For independent symmetric bits at one-step ratio $e^{-M/m}$, (6) suffices since $d_u$ per bit tends to the information difference in DI222 §5. The elementary two-state argument for (7) uses the bounded likelihood at each fixed cutoff. A common invariant label, as well as individual finite-side states of vanishing weight, can escape these densities. This test does not replace [AT221](anchored221.md) on arbitrary torus directions.

**A joint physical test.** For the separate order in IP191 take $R=mL$, $u\sim C_*m\log L$, $N=4u$, $r=\lfloor u/2\rfloor$ along admissible integer sizes there. Apply (5)–(7), which do not require divisibility by $b$ for the information identities or link comparison. It now suffices to prove
$$
           (1+\beta_m)m^4 E J\le L^{\delta-3+o(1)},\qquad \delta<3   \tag{8}
$$
together with its vanishing exterior prediction input. Indeed $Q_{r,u}\le C u(1+\beta_m)V E J\le L^{\delta+o(1)}$. Thus IP191 gives centered norm at most $\exp[-(3-\delta)t/(2C_*)]$ at fixed physical time $t>0$ on the hypothesized total nontrivial matched system. The shell above still has squared conditional correlation at least $c/u$ when $N=4u$ since the second hyperbolic ratio stays bounded below. With $R/u\to\infty$ this defeats (8). The exterior prediction for growing physical words does not follow from fixed-cutoff compactness.

## 6. Decision

The pointwise test at one link uses a fixed square root because the single-link comparison has a controlled likelihood range. Neither (3) nor a whole-row bound at $\theta=1/b$ gives the derivative upper in (2). Indeed for a binary unit vector $\Omega^2=(1/5,4/5)$ on counting measure, take $K=\Omega\otimes\Omega$. The isolated open tensor
$$
  A(x,z)=K^b(x,z)^\theta\int K(x,y)K^u(y,z)^{1-\theta}\,dy
$$
has singular norm $(\sum\Omega^{2-\theta})(\sum\Omega^{2+2\theta})^{1/2}>1$ by strict Jensen under weights $\Omega^2$. The true information decrease is zero. Positive definite perturbations retain the finite norm defect. In contrast (3) gives equality in this rank-one example. Use all offsets or keep the individual transition factors.

For logarithmic running and space first, seek
$$
       \lim_{R\to\infty} C_W(1/(b\sqrt R))\le e^{-2Mu/m+o(u)}
$$
on unbounded lags at each large cutoff for one $M>0$. An upper at that rate on the mean one-link deficit (7) along ordinary circles at each fixed lag suffices. In fact (6) makes the same-scale upper on $d_u/V$ sufficient. A lower on the selected cost that decays only polynomially would retire this sufficient route. Use (8) separately for joint limits. Neither exponential estimate, a nontrivial total match, unselected vacuum uniqueness nor a physical edge has been proved.

[Source transfers](reading222.md), [cycle controls](cycle222.py), [singular-vector and slab controls](singular222.py) and [Gaussian checks](shell222.py). The tests use Python 3 with assertions and NumPy where imported. Finite diagnostics and same-family readings only.
