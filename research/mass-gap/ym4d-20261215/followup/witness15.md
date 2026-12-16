# Packing rare Wilson slice signals and testing the low-energy tail

OpenAI Codex local-witness worker, 15 December 2026. Working argument for four-dimensional isotropic Wilson $SU(2)$. We improve the $p^{-2}$ replication cost of [sign13](sign13.md) to $p^{-1}$ for the same error, including arbitrary slab marks. The placement pays a logarithmic factor for slabs. We then use a time difference and spatial packing directly in the last local band test of [band14](band14.md). This gives an inverse-energy estimate with an explicit spatial concentration hypothesis, without presuming regular variation. The hypothesis at the local scale is open.

## The conditional Gram matrix

Use the stationary Perron law $\mathbb V$, transfer $R$, vacuum projection $P$, reflection $\mathcal J$ and short seed (J9.1) of [joint9](joint9.md) exactly as in sign13. Take a real centered neutral gauge-invariant mark $|F|\le1$ of spatial and time sides at most $w$ in nonnegative times, $f=\mathbb E[F\mid X_0]$, $p=\|f\|_2^2>0$. Set $T=R^b$ for any integer $b\ge0$, or $T=P$ for independent copies. Write $r=\langle f,T f\rangle/p$. For $k=N^3$ use copies at offsets in $\{0,\ldots,N-1\}^3 D$ with
$$
 D=w+\lceil n(1+\log(1/p))\rceil,\qquad
 B=N D+2w+b+n,\qquad L\ge128B
$$
with even $L$ and with $b=0$ allowed in the independent case. On a slice form the column $v=(f_i)_i$ of conditional means and matrices
$$
       M=vv^\top,\qquad G_{ij}=\mathbb E[F_i F_j\mid X_0].
$$
Subscripts denote spatial translates. For the joint slice law with transition $T$ put $H=k^{-1}v(X)\cdot v(Y)$, so $\mathbb E H=pr$. We obtain
$$
       \operatorname{Var} H\le C\big(p/k+\sqrt{B/L}\big).             \tag{W15.1}
$$

Indeed $G-M$ is positive semidefinite at each slice. Since $TM$ is also pointwise positive semidefinite by the Markov kernel, and $T$ is positive as an operator,
$$
 k^2\mathbb E H^2=\sum_{ij}\langle M_{ij},T M_{ij}\rangle
 \le \sum_{ij}\langle G_{ij},T M_{ij}\rangle
 \le kp+
  \left(\sum_{i\ne j}\langle G_{ij},T G_{ij}\rangle\right)^{1/2}
  (k^2\mathbb E H^2)^{1/2}.
$$
The diagonal uses $0\le G_{ii}\le1$ and $\mathbb E M_{ii}=p$. Off the diagonal we use Cauchy–Schwarz in the positive transfer form. Entrywise domination of $|M_{ij}|$ by $|G_{ij}|$ would be false, even for two biased signs with independent product mean replaced by a zero joint moment.

For $R^b$ the form on $G_{ij}$ equals the expectation of the product of the marks $(\mathcal J F_i)\tau_b F_i$ and $(\mathcal J F_j)\tau_b F_j$. This uses conditional independence of the exterior halves, also at $b=0$. Each mark has mean $pr$. If the offsets differ by $hD$ in maximum norm, compare first to the ordinary four-torus and then to the Perron law in a maximizing axis by (L9.1) of [local9](local9.md). All widths fit in $B$, and the gap $hD-w$ gives absolute covariance at most $p e^{-h}+C\sqrt{B/L}$ by (L9.2). For $P$ the corresponding term is $(\mathbb E F_i F_j)^2$, with the same error bound about zero by centering. There are $O(h^2)$ offsets per shell. Thus the off-diagonal sum divided by $k^2$ is at most $p^2r^2+C(p/k+\sqrt{B/L})$. Use $2xy\le x^2+y^2$ on the displayed square-root product to get (W15.1). This avoids estimating the variance of the raw diagonal $(\mathcal J F_i)F_i$, which can stay of order one even at $p=0$.

For a slice mark one can use $D=w+n$ instead. The two spatially separated raw products each have second moment at most $p$. After the orientation comparisons each moment is at most $p+C\sqrt{B/L}$. In the rotated Perron process conditioning on the end slices facing the gap bounds the centered covariance by the product of standard deviations times $e^{-h}$ by Jensen and the neutral operator estimate. The independent case follows by the same argument with single marks. Hence (W15.1) persists.

Use one standard normal coefficient per copy, shared between the measurements, and take the sign of their scalar product with $v$, setting sign zero at zero. With $h(x)=2\arcsin(x)/\pi$, the mean connected covariance over these coefficients differs from $h(r)$ by at most
$$
          C\left(\frac1{kp}+\frac{\sqrt{B/L}}{p^2}\right)^{1/4}.     \tag{W15.2}
$$
Indeed apply (W15.1) also to each squared length per copy with $b=0$ and to the independent subtraction. On lengths squared per copy at least $p/2$, the error of the cosine from $r$ is bounded by twice the sum of the errors of $H$ and both lengths squared per copy divided by $p$. On the exception use Chebyshev and the bound two, then use the exponent $1/2$ continuity of $h$ as in sign13. This argument also applies to two raw data arrays with common second moment $p$ and the same variance bounds. Only for slice marks is this first construction guaranteed local. Under independent Bernoulli lines with small minus probability $\rho$ and unit-bounded centered minus indicator, $p=\rho(1-\rho)$. Any bounded function of $k$ independent bits has variance at most $4k\rho$ by subtracting its all-zero value. Thus the $1/p$ copy count for a constant normalized signal cannot generally be improved in order. This control is outside Wilson theory.

## A local band inequality

Now take the divergent passing regime and last integer $t$ with $b(t)\ge q$ of band14. Here $b(s)$ denotes its supremum in boxes of side $As$ and $\Phi(x)=x(1-x)^2$. Assume $L/n\to\infty$. Fix any sequence of real centered neutral unit-bounded **slice** marks $F$ of spatial side $O(t)$. For $s=2^j t$ with integer $j\ge1$ form a raw slab mark
$$
     D_s=s^{-1}\sum_{i=0}^{s-1}(\tau_i F-\tau_{s+i}F),
      \qquad p_s=\mathbb E D_s^2.
$$
It has absolute bound two. Use any $k$ spatial translates in a cube of side $As$ including their supports. For large fixed $j$ this is possible eventually. Define $\Delta_j$ as the maximum of the following variances divided by $p_s^2$.

* Use the spatial average of $D_s^2$.
* Use the spatial average of $(\mathcal J D_s)\tau_{4as}D_s$ for $a=1,2,3$.
* Use the spatial average of the corresponding product with the right mark in an independent cylinder.

Set $\Delta_j=0$ if $p_s=0$. These are ordinary fourth and second moment data. Each variance is exactly the sum of all pair covariances divided by $k^2$. For example a sufficient condition for small $\Delta_j$ is an absolute row sum $o(kp_s^2)$ for each array. Signs are shared coefficients on the **raw** slab arrays, so the resulting sign marks fit the local band test. With $d_s=\mathbb E[D_s\mid X_0]$ one obtains
$$
      \frac{2}{\pi}\langle d_s,\Phi(R^{4s})d_s\rangle
                 \le (q+C\Delta_j^{1/4})p_s .                       \tag{W15.3}
$$
Indeed the three expected connected sign correlations approximate $h(r_a)$ up to $C\Delta_j^{1/4}$ by the preceding cosine estimate, where $r_a=\langle d_s,R^{4as}d_s\rangle/p_s$. The left and right squared lengths have the stated variance by reflection and stationarity. The independent subtraction is centered. For every integer $m\ge1$ one has $r_1^m-2r_2^m+r_3^m\ge0$ by integrating $\Phi$ on the product of $m$ spectral variables of $R^{4s}$ against the $m$-fold product of the spectral measure divided by $p_s$ in each slot. This is an algebraic product of measures, without replacing Wilson readings by fresh replicas. The nonnegative Taylor coefficients of arcsine therefore allow keeping the linear term. The averaged sign test costs at most $b(s)<q$. This proves (W15.3).

The seed alone gives (W15.1) with placements possibly much larger than $As$ when $t/n\to0$. It gives no such local packing guarantee. The following consequence quantifies what a successful packing estimate would exclude.

## Dyadic absorption without a density hypothesis

Pass to a subsequence with the spectral measures of $-t\log R$ in $F$ converging weakly on $[0,\infty]$ to $\mu$, placing any kernel at infinity. For $0<\alpha<1$ put
$$
   S_\alpha=1+2\sum_{u\ge1}2^{-(1-\alpha)u}.
$$
Select the band threshold in advance with $q<1/(400000 S_\alpha)$ as well as the restrictions in band14. If there are placements with
$$
                \limsup_{j\to\infty}\limsup_{\rm sequence}\Delta_j=0,
$$
then
$$
                \int_{(0,1]} E^{-\alpha}d\mu(E)<\infty .          \tag{W15.4}
$$
More precisely it suffices that (W15.3) hold with the right coefficient at most $2q$ for all sufficiently large fixed $j$ eventually along the sequence.

To prove it, let $z=2^j E$ and $u(x)=1$ on $[0,1)$ and $-1$ on $[1,2]$. At fixed $j$, $p_s$ and the band form on the left before $2/\pi$ converge to the integrals against $\mu$ of
$$
  V(z)=\int_0^2\int_0^2 u(x)u(y)e^{-z|x-y|}\,dx\,dy,\qquad
  W(z)=\Phi(e^{-4z})\frac{(1-e^{-z})^4}{z^2}
$$
respectively, with both functions zero at the endpoints $0,\infty$. Indeed the variance uses the discrete kernel at lag $|i-i'|$, and in $d_s$ the multiplier is the signed average of $R^i$. The Riemann sums converge uniformly on compact $z$ intervals. For $z>0$ the absolute variance sum is bounded by $2/s+4/z$ by summing a geometric series, with value $2/s$ at infinity. The band term is bounded by $4e^{-4z}$. These bounds justify the varying cutoffs.

Subtracting the constant kernel gives $V(z)\le8z$ and integration gives $V(z)\le4/z$. On $1/4\le z\le1/2$ one has $W(z)\ge1/5000$ by $e^{-2}>1/8$, $1-e^{-1}>1/2$, $1-e^{-1/4}\ge1/5$. Put $a_i=\mu([2^{-i}/4,2^{-i}/2))$ for all integer $i$. On bin $i$, $V(2^j E)\le16\cdot2^{-|j-i|}$. Thus for $j\ge j_0$ sufficiently large,
$$
      a_j\le 80000\pi q\sum_{i\in\mathbb Z}2^{-|j-i|} a_i .
$$
Multiply by $w_j=2^{\alpha\min(j,N)}$ and sum. These bounded weights satisfy $w_j/w_i\le2^{\alpha|j-i|}$. Adding the earlier indices costs at most $2^{\alpha j_0}$ since the measure has mass at most one. We get
$$
     \sum_i w_i a_i\le 2^{\alpha j_0}
          +80000\pi q S_\alpha\sum_i w_i a_i .
$$
The last coefficient is strictly below one. Send $N\to\infty$ monotonically to obtain (W15.4). The truncation avoids assuming that the moment to be proved already exists.

Equivalently a divergent inverse moment forces failures of relative spatial concentration at arbitrarily large fixed dyadic ratios, even for the best placements. For a power tail $\mu((0,E])\asymp E^\gamma$ this excludes $0<\gamma\le\alpha$ under the packing premise. A massless spectral density proportional to $E^7$ near zero as in [action14](action14.md) passes the inverse moment test. A zero atom is invisible to the differences. This result neither proves the packing premise nor excludes arbitrarily small positive energies with rapidly vanishing weights. It concerns one slice family at a time, without a matched continuum or a general group claim. The next concrete estimate is an upper bound on the summed spatial covariance of the raw time differences and their reflected products for $t\ll s\ll n$ using Wilson dynamics. The [finite checks](witness15.py) exercise the conditional matrix step, rare-copy scaling and the dyadic weights.
