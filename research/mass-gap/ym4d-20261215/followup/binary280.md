# BC280. Two nested events on the actual Wilson boundary pair

29 December 2026 UTC. Working proof on [SH229 §§2–3](shell229.md), [AP233 §§1–3](pins233.md), [MT200 §§1–4](match200.md) and their inputs. [Finite controls](binary280.py). The rare-event refinement in §4 also uses [AD164i (1)](adaptive164i.md). Same-family work. No empirical premise.

## 1. One pair, two thresholds

Use ordinary isotropic pure Wilson SU(2) in four dimensions, probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive square. At each inverse spacing $m$ with $\beta\asymp\log m$ take stationary time in finite periodic space using both spatial half weights, integrated temporal links and that cylinder's own Perron value. Take the unselected local spatial limit first, with the translation invariance, Wilson conditionals, axial and coordinate-swap symmetries, reflection positivities and cones of MT200.

Take an integer $K\ge 2$, $r=\lceil Km\rceil$, $n=2\lceil K^2m/2\rceil$. Let $X,Y$ be the tangential links on two radius-$r$ cubical surfaces in four dimensions with their near faces $n$ steps apart in time, identified by reflection including link inversions. Use their true joint law and common marginal $\pi$. Define
$$
 C_{m,K}=\inf_{S\subseteq B}
 \frac{\Pr(X\in S,Y\notin B)}{p(1-q)},\qquad
 0<p=\pi(S)\le q=\pi(B)\le\min(8p,1/2).                         \tag{1}
$$
Allow equality of the sets. Use Borel events of the gauge orbits. Use one for an empty infimum. Sets, including their probabilities, may vary at every cutoff. Write $a$ for the centered operator norm in SH229 (4). That formula follows by conditioning the two interiors on their boundaries, then independently gauge averaging each boundary. The joint form is symmetric positive semidefinite by reflection, and the centered form remains so because the constant is a unit eigenvector. The norm on the orbit space therefore equals the supremum of $\operatorname{Cov}(f(X),f(Y))$ over real unit-variance readings. Write $C=C_{m,K}$, $D=1-C$.

With $0\log 0=0$ the bounds are
$$
 \boxed{0\le D\le \min(1,4a),\qquad
          a\le D(1-\log D),\qquad C\le16(1-a).}                 \tag{2}
$$
Indeed $S=B$ gives nonnegative covariance, and the covariance of the two indicators divided by $p(1-q)$ is at most
$a\sqrt{(1-p)q/[p(1-q)]}\le4a$.

For the last inequality take a centered unit reading $f$ with quotient at least $a-\epsilon$. Subtract a median and split into its two nonnegative parts. Their squared norms sum to at least one, and their energies $\tfrac12 E(h(X)-h(Y))^2$ sum to at most $1-a+\epsilon$ by the scalar difference inequality. Choose a nonzero part $h$ with energy at most $(1-a+\epsilon)E h^2$. Its positive set has mass at most half. Take $S_t=\{h>2t\}$, $B_t=\{h>t\}$ with masses $p_t,q_t$ and integrate over $t>0$ against $d(t^2)$. The integrals of $p_t,q_t$ are $E h^2/4,E h^2$. Discarding $q_t>8p_t$ leaves integral of $p_t$ at least $E h^2/8$. The remaining integral of $p_t(1-q_t)$ is at least $E h^2/16$. Crossing requires $h(X)-h(Y)>t$, so the integral of its probability is at most $E(h(X)-h(Y))_+^2$, equal to the energy by symmetry. Apply (1) and send $\epsilon$ down to zero. Neither a density bound nor a lower on the mass of the selected event enters.

## 2. Keeping the exponential rate

The middle inequality in (2) uses Rémi Peyre, [Sharp equivalence between ρ- and τ-mixing coefficients, Theorem 3.1, (17), proof from §3.2](https://www.impan.pl/shop/publication/transaction/download/product/89353#page=7), with his normalized indicator coefficient (2). In this application the coefficient equals the supremum over **one** event on both sides. Indeed Cauchy for the centered positive form bounds each pair by the geometric mean of the two diagonal quotients. Complementing a diagonal event preserves its quotient. Thus the coefficient is at most $D$. Here is a direct verification of the bound in this setting.

For a bounded nonconstant real $f$, integrate the upper-level indicators of $f$ over the interval from its essential infimum to its essential supremum. This recovers $f$ up to a constant. For levels with probability $0<p<1$ place weight $\sqrt{p(1-p)}\,dt$ at $x=\tfrac12\log(p/(1-p))$, obtaining a finite positive measure $\nu$. Nestedness on a single copy gives
$$
 \operatorname{Var} f(X)=\iint e^{-|x-y|}\,d\nu(x)d\nu(y).
$$
Indeed the covariance of two nested indicators of masses $p\le q$ is $p(1-q)$. This is also the upper bound for any two events of these masses. Across the two copies the normalized covariance is additionally bounded above by $D$, so the return is at most the same integral with kernel $k_D(u)=\min(D,e^{-|u|})$. For $0<D\le1$ put $b=-\log D$. Integrating separately on $[0,b]$ and $[b,\infty)$ gives
$$
 \widehat k_D(\xi)=\frac{2D}{1+\xi^2}
            \left(\cos(b\xi)+\frac{\sin(b\xi)}{\xi}\right)
         \le D(1+b)\frac2{1+\xi^2}.
$$
Use the continuous value at zero. Both transforms are integrable, so Fourier inversion against $|\widehat\nu|^2$ proves the inequality. Zero is immediate and truncation extends the result to all square integrable readings. This checks the comparison without assuming that clipping preserves positive definiteness.

## 3. Physical order and controls

Use one fixed free ultralimit $\omega$ for the all-family buffered Gram construction of SH229 §3. Include constants and every sequence of gauge-invariant future readings of uniformly bounded raw second norm in a fixed physical box, given any fixed strictly positive physical buffer. Products must satisfy the same requirements. Assume the stated strongly continuous reflected evolution there. Write $g$ for the bottom of its generator on the orthogonal complement of the constant, with $+\infty$ for an empty complement. For $C_K=\lim_\omega C_{m,K}$,
$$
 \boxed{\begin{aligned}
 g&=\lim_{K\to\infty}-K^{-2}\log(1-C_K),\\
 1-C_K&=O(K^{-2}) &&\text{for a simple vacuum},\\
 C_K&=O(K^{-2}) &&\text{for an additional invariant}.
 \end{aligned}}                                                       \tag{3}
$$
In fact $\lambda_K=\lim_\omega a$ has exponential rate $g$ by the proof of SH229 (6). A near optimizer with physical buffer $d\in(0,K^2/2)$ gives the upper $e^{-(K^2-2d)g}$, and any centered buffered generator of nonzero squared weight $w$ below $E$ gives the lower $w e^{-K^2 E}$ for all sufficiently large $K$ after scaling to raw norm at most one. For $D_K=1-C_K$, (2) gives $\lambda_K/ (1-\log D_K)\le D_K\le 4\lambda_K$ when $D_K>0$. Also $D_K(1-\log D_K)\le c_\epsilon D_K^{1-\epsilon}$ for every $0<\epsilon<1$, so the rates agree even at endpoints.

When the vacuum is simple, the positive band contributes $O(K^{-2})$ by MT200 (6a) and the invariant part vanishes after the inner limit, even on near optimizers. An extra invariant gives $\lambda_K\ge1-O(K^{-2})$ by averaging a generator of positive invariant weight on the spatial grid in SH229 §3. The invariant part stays fixed while the squared raw residual is $O(K^{-2})$. Apply (2). Thus unbounded $K^2 C_K$ suffices for simplicity. The usual common-threshold Cheeger argument alone gives a necessary $O(K^{-1})$ crossing for an extra invariant. Allowing a larger target set while controlling its mass removes that square root here. Only two actual surfaces enter. The many-copy integral of SH229 and the pin redraws in AP233 are unnecessary for this criterion.

A genuine exponential upper $1-C_K\le e^{-\gamma K^2}$ on any unbounded sequence with $\gamma>0$ would imply $\|e^{-TH}v\|\le e^{-\gamma T}\|v\|$ for every $T>0$ on the entire centered completion, including normalized survivors after arbitrary physical waits. Conversely any uniform strict contraction at one fixed physical increment there forces a positive rate by the spectral theorem. Neither passage normalizes a vanishing cutoff state before taking the limit.

### The same binary reading before and after a fixed increment

Suppose the complement is nonempty. In (1) take just $S=B$. At each $m,K$ choose one such indicator whose normalized covariance is within $1/m$ of the diagonal supremum, and center and scale it to raw variance one. The rare-event restriction in §4 is optional. Call this reading $f$. For **the same** $f$ set
$$
 b_K(T)=\lim_\omega\langle[f],R^{n+\lfloor mT\rfloor}[f]\rangle,
 \qquad T\ge0,
$$
where $R$ is the cutoff reflected time contraction. Then for every fixed $T>0$
$$
 \boxed{\qquad \lim_{K\to\infty} b_K(T)/b_K(0)=e^{-Tg} .\qquad}          \tag{4}
$$
In fact $b_K(0)$ lies between zero and $\lambda_K$, and §2 gives
$\lambda_K\le b_K(0)(1-\log b_K(0))$. Hence $b_K(0)$ is positive eventually and has rate $g$. Before the mesh limit, spectral Jensen on the positive contraction, padding the reflected norm to one at zero, gives a lower bound on the later return by the earlier one to power $1+\lfloor mT\rfloor/n$. Thus the ratio is at least $b_K(0)^{T/K^2}$. Above, delay by $n/2$ steps first. This is a fixed positive physical buffer at each fixed $K$, so the remaining quotient is the Rayleigh quotient of $e^{-TH}$ on the centered buffered vector. It is at most $e^{-Tg}$. This proves (4), without taking a ratio at vanishing limiting mass for any of the retained $K$. Optimizing again at $T$ would give a different test.

As a control, take a stationary two-state chain refreshing from its own Bernoulli marginal of mass $p\in(0,1/2]$ with probability $1-e^{-E/m}$ per step. For point observations on this chain $S=B$ is the only possibility in (1), so $1-C=e^{-nE/m}$ independently of $p$. Even $p\to0$ permits the raw unit centered indicator in the all-family test. Fixed $E>0$ passes and $E=1/m$ leaves a second invariant. For two independent fair chains with one-step ratios $u<v$ in $(0,1)$, the event that both signs are positive has normalized return $(u^l+v^l+(uv)^l)/3$ at step $l$, by expanding its centered indicator in the three nonconstant sign products. Its successive ratio approaches $v$.

For an explicit simple-vacuum control without an edge take the free Gaussian scalar in four dimensions. For a smooth compact spatial smear $\varphi$ with nonzero integral the time covariance at mass $M\ge0$ is
$$
 A(t)=\int_{\mathbb R^3}
 \frac{|\widehat\varphi(p)|^2e^{-t\sqrt{M^2+|p|^2}}}{2\sqrt{M^2+|p|^2}}
 \frac{d^3p}{(2\pi)^3}.
$$
Use the sign of this smeared reading. Its normalized return is $(2/\pi)\arcsin(A(t)/A(0))$, by the angle of the two half-planes in an isotropic two-normal representation. At $M=0$ rescale $p$ by $1/t$ to obtain $A(t)\sim c t^{-2}$. At $M>0$ rescale by $1/\sqrt t$ to get $A(t)\sim c_M t^{-3/2}e^{-Mt}$. Dominated convergence follows respectively from the radial exponential and $t(\sqrt{M^2+|p|^2/t}-M)\ge c_M\min(|p|^2,|p|)$ for $t\ge1$. Thus a fixed-increment ratio tends to one in the first case and $e^{-MT}$ in the second. In the ordinary free reconstruction the constant is the vacuum and nonempty particle energies are sums of the displayed frequencies. These are spectral controls, without a compact Wilson input.

At the logarithmic period of [GA30](activation30.md#limits-and-discrimination) the massless Bose log heat grows at least as $(L/\log L)^3$ even after deleting its zero oscillator. A single collapsing bit costs at most $\log 2$ there and is killed by the spatial differences.

## 4. A probability cutoff for Wilson events and three failure tests

At each fixed $K$ one may discard from (1) **all** $p<\exp(-r^3\beta^{-1/2+2\epsilon})$ for any fixed $0<\epsilon<1/4$, on [AD164i (1)](adaptive164i.md) and its inputs. Indeed put
$$
 M=C_\epsilon\beta^\epsilon(r^3/\sqrt\beta+\beta).
$$
The radius-$2r$ enlargement about $Y$ misses $X$ for all sufficiently large $m$. Compare any two fillings against the whole-space event in AD164i, then mix one pin law conditional on $X$ and the other unconditionally. The Wilson spatial Markov property at that surface gives
$$
 e^{-M}\pi(A)\le\Pr(Y\in A\mid X)\le e^M\pi(A)
$$
for every event up to the usual null sets. Fixed-cutoff fillings have strictly positive densities. Hence $C_{m,K}\ge e^{-M}$ and the contribution of an individual pair to the supremum defining $D$ is at most $2e^M q\le16 e^M p$. The positive part of the discarded supremum tends to zero at each fixed $K$, before increasing $K$. Use one as the capped infimum if all remaining ratios exceed one. This rules out extremely small events even in (3), with no assumption on the unknown value of $g$. A strictly positive lower bound on event mass independent of the cutoff would instead miss the vanishing Bernoulli class above.

The following are symmetric positive semidefinite pair laws, without a Wilson identification.

* On an even path of $N\ge4$ points with uniform law, move to each available neighbor with probability $1/4$ and otherwise stay. Replace the move by an independent draw with probability $\eta=N^{-2}$. The path Laplacian has norm at most four by the squared difference inequality. Thus the kernel is positive semidefinite. Its centered norm has $1-a$ between $\eta$ and $\eta+3/(N^2-1)$ by testing the linear coordinate. Every nontrivial set has a boundary edge. With $S=B$ the best crossing is $\eta+(1-\eta)/N$, attained on a half path. Taking just one endpoint and allowing its neighbor in $B$ gives $C=\eta$, the lower bound from refresh. This exhibits the square-root loss for a common threshold.
* A rank-one centered kernel has pair density $1+t h(x)h(y)$ against the product with $E h=0$. Take three masses $p=L^{-4}, b=(1-p-L^2p)/(L+1),1-p-b$, values $L,1,-1/L$ and $t=1-1/L$ for large $L$. The density is strictly positive and $a=tE h^2=O(1/L)$. For $S$ the first state and $B$ the first two, the ratio is $1/L$. Dropping the relative mass constraint thus fails even for these small norms.
* In the same kernel take masses $4^{-i}$ and values $2^i$ for $1\le i\le N$. Put the remaining mass at state zero and choose its value to center, of modulus at most $3/2$. Take $t=2^{-N}/4$. The density is strictly positive and $a=t(N+O(1))$. Any event of mass at most half excludes state zero. With least included index $i$, its integral of $h$ is at most $2^{1-i}$ while its mass is at least $4^{-i}$. Thus every normalized diagonal covariance is at most $8t$, and a singleton gives at least $t$. Centered Cauchy as in §2 and the mass ratio give $t\le D\le32t$. Thus the order $D\log(1/D)$ is necessary even for positive pair laws.

**Decision.** On the [UV235](outside235.md) trajectory test first the lower for (1) on rare nested pairs. For the physical edge bound the deficit from one with the same actual joint law. The ratio in (1) can still need extreme relative precision. No such Wilson bound, nontrivial total interacting identification, unselected simplicity or physical gap has been obtained. The full completion can be larger than a prescribed separable match. A failure on extra families need not transfer to that match.

Compared SH229 (4)–(6), AP233 (3)–(6), GP274 (1)–(3) and Peyre (2), (17) with proof from (18). Default branch search for Bilu Linial Wilson inverse mixing and open PR search for Wilson binary event Cheeger returned no matches. No priority claim.
