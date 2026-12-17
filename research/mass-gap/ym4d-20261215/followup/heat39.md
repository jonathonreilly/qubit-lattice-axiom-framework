# HI39. Paired information at the logarithmic period of CE37

17 December 2026 UTC. Working implication by heat39, OpenAI GPT-6.3 Astra at max. Ordinary isotropic Wilson SU(2), using the [WM39 §1](critical39.md) packet comparison specified below. Together they give a **lower** bound ruling out the proposed heat upper bound at this calibration. No assumption of independence of neighboring Wilson boxes.

Take the even spatial Perron cylinder, spatial side $n$, genuine top-normalized transfer $R$, $Z_j^0=\operatorname{Tr}_{\rm neutral}R^j$ on gauge and flat-sign invariants. For dyadic $M\to\infty$, $n/M\to\infty$ and $M^{1.499}\le\lambda=\sqrt\beta\le M^{10}$, the packet estimate below implies for every $1\le u\le M$
$$
 \log Z_{2u}^0\ \ge I(\sigma;\tau)\ \ge c(n/M)^3 .                  \tag{1}
$$
The array has $O((n/M)^3)$ binary entries per side and natural log units. In particular take [CE37](coexist37.md) with $a=1/m$, $L=n/m$, $n/m^2\to\infty$, $n/m^3\to0$, $2u/m\sim C\log L$, $C>0$, and $M$ the dyadic ceiling of $u$. The crossing bound $c_q m^3\le\beta\le m^{18}$ from [PA37](pairs37.md) supplies both inequalities on $\lambda$, eventually, since $\log L=O(\log m)$. Then $\log Z_{2u}^0\gtrsim (L/\log L)^3$, incompatible with **any** fixed power below three, including [GA30.5](activation30.md) and the log-heat premise of [SI38](sieve38.md). This does not by itself bound information on the specific one-time signs of [TH37](theta37.md).

## Packet input and a nonzero paired test

Take the spatial face 12 packet with weights $M^{-2}\phi(z/M)$ on lattice spacetime sites $z$, where $\phi$ is a nonnegative nonzero smooth product bump inside $(0,1)^4$. Translate to two time cells $[-M,0]$ and $[M,2M]$ with identical spatial support. Use deterministic coordinate-ordered paths from each cell's corner to its faces. Denote the three-component sums of [PC39](paths39.md) by $X,Y$. For the comparison extend both path systems by prefixes from a common root, preserving lengths of the sums. Use the exterior version of WM39 (2) for a common-root linear frequency $W=p\cdot X+r\cdot Y$, $|p|,|r|\le1$. Uniformly for $|B|\le1$ supported outside the pair's enlarged box of side $O(DM)$,
$$
 |\mathbb E B(e^{iW}-e^{-V/2})|\le C_1 D^{-2}+o_D(1),                \tag{2}
$$
where $D$ is large then fixed, the error vanishes as $M\to\infty$, and $V$ is the variance in the two-packet Gaussian comparison with covariance $\langle f_i,d d^*\Delta^{-1} f_j\rangle I_3$. A limiting covariance works equally well. Interior estimates here are on the ordinary stationary law. For the sharp order (1), apply (2) at the **enlarged** packet scale $M$.

Here is a scalar way to pass from a Ward score to (2), specializing the semigroup method in Robert E. Gaunt, Frédéric Ouimet and Donald Richards, [Stein's method for the matrix normal distribution](https://arxiv.org/pdf/2601.11422), Theorems 1–2, (6), (10), and proofs pp. 13–15. For $f(x)=e^{ix}$, set
$$
 U(x)=-\int_0^\infty [e^{i e^{-s}x-(1-e^{-2s})V/2}-e^{-V/2}]\,ds .
$$
Differentiating the exponential in $s$ gives $V U''-x U'=f-e^{-V/2}$, and the derivatives of orders one and two have sup bounds $1$ and $1/2$. Thus a uniform signed Ward error for $\mathbb E B(Wg(W)-Vg'(W))$ on $g(x)=e^{itx}$, $0\le t\le1$, gives (2) with the same error by integrating $U'$. This also covers $V=0$ directly. No estimate at a prescribed exceptional boundary is needed.

Write $v$ and $c_*$ for limiting diagonal and off-diagonal scalar covariance. Both are finite by the bounded projection. For $c_*>0$, put $\phi=\alpha\otimes b$ in time-space order. In the spatial Fourier representation of [AR30 §6](array30.md) the time kernel is
$$
 (h_1+h_2)e^{-\omega |t-s|}/\sqrt{h(h+4)},\quad
 h_j=4\sin^2(k_j/2),\quad h=\sum_{j=1}^3h_j,\quad
 \omega=2\operatorname{asinh}(\sqrt h/2).
$$
It is obtained by solving the one-dimensional Green recurrence. With $k=p/M$ and $(t-s)/M\to\delta$, the kernel times $M$ is asymptotic away from the spatial axes to $(p_1^2+p_2^2)e^{-|p|\,|\delta|}/(2|p|)$ for $p\ne0$. The two spatial transforms of the weights supply $M^2$, the time sums another $M^2$ and the volume element $M^{-3}$. Repeated summation by parts in the sampled bump gives arbitrary inverse powers of $1+|p|$ after normalization, while the scaled kernel costs at most $C|p|$. Thus the Riemann limits exist and the off-diagonal integral is positive on a small open region near zero, since $\widehat b(0)>0$.

On each cell use a private sign of mean $\tfrac12\operatorname{sinc}|X|$ or $\tfrac12\operatorname{sinc}|Y|$ with $\operatorname{sinc}(t)=\sin(t)/t$ extended at zero. Average (2) on unit frequency spheres, since their characteristic function is sinc. For a single sign the comparison mean is $b_0=e^{-v/2}/2$. For the product it is $b_0^2+\gamma$, where
$$
 \gamma=\tfrac14 e^{-v}\big(\sinh(c_*)/c_*-1\big)>0 .
$$
Indeed the dot product of two independent uniform directions in three dimensions is uniform on $[-1,1]$. Prefixes and root choices drop out of these radial tests.

## Charging histories

Pack $N\ge c_D(n/M)^3$ spatially separated translates with disjoint enlarged boxes. Let $h_i=\mathbb E[\sigma_i\mid\sigma_{<i}]$. From (2), $\mathbb E|h_i-b_0|\le\epsilon=C_2 D^{-2}+o_D(1)$ by testing the sign of the error and averaging earlier private coins into $B$. No predictor on the observed pair itself is inserted. The product and later marginal each have unconditional error at most $\epsilon$, so
$$
 \mathbb E[(\sigma_i-h_i)\tau_i]\ge\gamma-3\epsilon\ge\gamma/2
$$
for fixed sufficiently large $D$, then sufficiently large $M$. Conditional binary Pinsker and Jensen give $2I(\sigma_i;\tau\mid\sigma_{<i})\ge(\mathbb E[(\sigma_i-h_i)\tau_i])^2$. Sum in the chain rule. These finite histories can also be used on ordinary temporal circles before passage to the Perron limit, at each fixed $n,M$.

The two observation channels factor through cut slices at $0,u$ by the Wilson Markov construction. Their conditional probabilities are invariant under the gauge group and the flat signs since each mark uses only contractible loops and adjoint paths. Thus the cut density on the joint orbit space is the stationary kernel of the neutral $R^u$. Its squared integral against the product stationary law equals $Z_{2u}^0$ by self-adjointness. Data processing and Jensen prove the upper side of (1). The heat counts the whole neutral space even if the probes are incomplete.

If a single correlated fair pair is copied at every site, its paired covariance stays positive and total information stays bounded. The predictor step fails. A massless Bose spectrum has log heat of order $(L/\log L)^3$ at the stated period with zero oscillator removed. Unit mass instead gives $O((L/\log L)^3 L^{-C/2+o(1)})$ by $\sqrt{1+|p|^2}\ge(1+|p|_1)/2$ and geometric sums. Extra static factors of bounded dimension add bounded log heat. Consequently this comparison separates these examples, but a large heat lower bound alone says nothing about a vacuum multiplicity, spectral edge after waits or interacting matching. See the distinct [local spectral calculation](matching39.md). Main and open PR searches for Wilson paired information gave no matching results. The working antecedents are AR30 §§1–6, TH37 §§2–3 and SI38 §2. The [finite diagnostic](heat39.py) and [output](HEAT39.txt) address exponents, row costs and histories. There are no simulated Wilson data.
