# AS320. Unbiased log costs at arbitrary Wilson pins without fitting the conditional densities

31 December 2026 UTC. Working derivation and [controls](score320.py). For [DT320 (2)](diagonal320.md) and [OP320 (3)](prefix320.md) we remove both density trials and any lower bound on the probability of a **chosen** row. We count independent draws from specified pinned laws. Constructing those draws efficiently and proving the necessary absolute upper from the dynamics remain open.

## 1. A single conditional density, even at an exceptional value

Keep the full four-dimensional isotropic pure SU(2) Wilson model of DT320 on the ordinary torus of spatial side $s\ge4$, period $t\ge4$ divisible by four, probability Haar and action $\beta(1-\operatorname{Tr}U_p/2)$ per positive face at $0<\beta<\infty$. Its row transfer includes both half weights and integrated temporal links, with the true top divisor. Restore the temporal links for conditional calculations. Fix **any** subset of the other links at any values. Denote by $f$ the marginal Haar density of one remaining link. These are canonical positive continuous versions. With that link removed from the configuration, write $Z$ for the remaining exterior and $a(Z)$ for the vector of its six weighted staples, oriented so that the link-dependent exponential is $e^{a(Z)\cdot v}$ in unit quaternion coordinates. Then
$$
 |a(Z)|\le6\beta,\qquad
 k_Z(v)=e^{a(Z)\cdot v}\big/\int e^{a(Z)\cdot w}\,dw,\qquad
 f(v)=E k_Z(v),\qquad e^{-12\beta}\le k_Z(v)\le M
$$
where $M=(3\pi^3/8)e^{1/2}(1+6\beta)^{3/2}$ by OP320 §3. The expectation takes the exterior of a draw **with the link integrated**, not pinned.

For any prescribed $u$ the following random variable $L(u)$ has
$$
 \boxed{\quad E L(u)=\log f(u),\quad
          \operatorname{Var} L(u)\le 2+36\pi^2\beta^2,\qquad
          E[\text{conditional draws}]=M+2 .\quad}                   \tag{1}
$$
Every conditional draw is fresh given its requested pins. All single-staple normalizations and coins are exact in the count.

* Draw a reference link $Y$ from $f$ by an ordinary draw under the given pins.
* Given $Y$, use fresh exteriors under those same pins, **without** fixing the link to $Y$. With independent coins, accept each at probability $k_Z(Y)/M$. Stop at the first success $K$. Put $L_0=\log M-\sum_{j=1}^{K-1}1/j$.
* Join $Y$ to $u$ by a constant-speed shortest great-circle arc $\gamma$ on $S^3$ over $[0,1]$. Use a measurable choice at antipodes, for instance the normalized projection of the first nonparallel coordinate axis to choose the tangent. At coincidence take a constant arc. Draw $U$ uniform on $[0,1]$ and one new exterior $Z'$ now **with the link fixed** at $\gamma(U)$. Return
$$
                  L(u)=L_0+\dot\gamma(U)\cdot a(Z').
$$

Conditional on $Y$, the hit probability is $p=f(Y)/M$. The conditional mean stopping time is $M/f(Y)$, whose integral against $f$ is **exactly $M$**. Targeting $u$ directly in the coin can cost $M/f(u)$ instead. This can be exponential in $\beta$ for a single fixed staple field, even with all other links pinned. The reference draw removes that price in expectation. The stopping time need not be uniformly small.

For $q=1-p$, the harmonic sum has mean $\sum q^j/j=-\log p$. Its second moment is
$$
 \sum_{j\ge1} q^j/j^2 + 2\sum_{j\ge1}(q^j/j)\sum_{i<j}1/i .
$$
The second series including its factor two is $\log^2(1-q)$ by multiplying the log series and using $1/[i(j-i)]=(1/i+1/(j-i))/j$. The conditional variance is therefore at most $\sum j^{-2}<2$. This is the inverse binomial estimator of [Bas van Opheusden, Luigi Acerbi and Wei Ji Ma, equations (12)–(15)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7758077/), applied to a simulated coin. The point observation on a continuous group itself would have hit probability zero.

For the correction differentiate the *unnormalized* fixed-link integral along the path. The normalization of $f$ is constant along the path. At fixed finite parameters the integrand derivative is bounded in absolute value by $6\pi\beta$ times the integrand. Hence
$$
 \frac{d}{dv}\log f(\gamma(v))
       =\dot\gamma(v)\cdot E[a(Z')\mid \text{link}=\gamma(v)] .
$$
This proves the mean claim given **each** $Y$. The two random terms are conditionally independent and the second is bounded by $6\pi\beta$. No variance of the conditional mean remains. This proves (1). In particular the estimate does not use a distributional hypothesis on the selected $u$.

## 2. The bulk normalization and the cost of a physical test

Start with the spanning tree on a spatial row, then a fixed order of the $N=2s^3+1$ remaining links. Gauge transformations can set the tree to identity. Equivalently the tree densities, even jointly on opposite rows, are one by the independent vertex gauge actions. Use one complete value $x$ on the row, with its actual tree. At each step evaluate the logarithm of the ratio $q(v,v)/m(v)^2$ from DT320 §3 at the prescribed next value $v$. Factor the two-sided density exactly as
$$
 q(v,v)=h(v)\,h_2(v\mid v).
$$
Here $h$ is the next marginal at the first end with both prefixes imposed. For $h_2$ keep both prefixes and additionally fix this next first-end link at $v$. Evaluate the next opposite-end link at $v$. For $m$ impose just the first prefix. **All three are one-link calls** to (1). The three-way split keeps the expected stopping count linear in $M$. It does not assert independence between the two physical links.

Pick the step uniformly and take independent estimators $L_h,L_{h_2},L_m$ given the step and row. Then
$$
        S=L_h(v)+L_{h_2}(v)-2L_m(v),\qquad
        N E[S\mid x]=\log D(x),                                     \tag{2}
$$
where $D(x)=p(x,x)/\mu(x)^2$ uses the fully normalized opposite-row density $p$ and its actual marginal $\mu$. This follows by the chain rule for densities. Alternatively draw $x$ from the ordinary one-sided period-$t$ marginal each time, independently of all calls given its value. Then $N E S=\mathcal L$ of OP320. One can retain just its prefix through the chosen link.

The three density logs have absolute value at most $12\beta$ by the six-staple bound. Consequently in either case
$$
 \operatorname{Var} S\le C_\beta=6(2+36\pi^2\beta^2)+(48\beta)^2 .
$$
For absolute tolerance $\epsilon>0$, failure probability $\eta\in(0,1)$ and
$n=\lceil N^2 C_\beta/(\eta\epsilon^2)\rceil$ independent repetitions,
$$
 \Pr(|N\overline S-N E S|\ge\epsilon)\le\eta,\qquad
 E[\text{total draws}]\le n(3M+7).                                   \tag{3}
$$
This counts all three reference draws, stopping loops, arc corrections and at most one outer draw per repetition. For a deterministic cap $n(3M+7)/\eta$ one may report an inconclusive result on exceeding it, with probability at most $\eta$ by Markov. Do not keep only short completed repetitions. A row selected using earlier data must be validated on fresh draws or paid for in a simultaneous bound. Independent replicas add log costs. Reusing a single sampled exterior in a loop creates a mixture of geometric laws and can bias the result even with unlimited fresh coins.

At $\beta\asymp\log m_{\rm cut}$ and $s=2t$, $t/m_{\rm cut}\to B_*>0$, the expected conditional draw count for fixed $\epsilon,\eta$ is $O(s^6(1+\beta)^{7/2})$. This does **not** bound work per draw, sampling on an exponentially rare slice, mixing time, real-arithmetic cost or the number of trials in a search over rows. In particular no empirical estimate is being used as a uniform theorem.

## 3. Short bridges and robustness to rare conditioning

This comparison concerns an entire input law, including the exteriors used for the coins. Suppose every requested law, including one with the extra arc pin, has likelihood ratio in $[e^{-\delta},e^\delta]$ against its true law. In the approximate procedure still evaluate the **original Wilson** staple density and derivative, with exact conditional draws from the approximate laws. For each reference value $Y$ the new hit probability is within these multiplicative factors of $f(Y)/M$. Thus the change in the conditional mean of $L_0$ is at most $\delta$. The derivative correction changes by at most $6\pi\beta(e^\delta-1)$. This gives
$$
 |E L(u)-\log f(u)|\le b_\delta=\delta+6\pi\beta(e^\delta-1),
 \qquad E K\le M e^{2\delta}.                                        \tag{4}
$$
The first bound holds even conditional on the approximate reference draw. For the second use its density at most $e^\delta f$ and the lower bound on each hit probability. In particular neither bound grows with the rarity of the prescribed pin. The variance given the reference is bounded as before. In (3) replace $48\beta$ by $48\beta+4b_\delta$, and $M$ by $M e^{2\delta}$. The additional absolute bias of $N\overline S$ is at most $4N b_\delta$ for a fixed row. For an approximate outer ordinary row add at most $48N\beta(e^\delta-1)$ by the same likelihood bound.

For example on [SB320 §6](bridges320.md) take the special direct list and a periodic circle of $t=jp$ steps, $4\mid t$, where $p$ is the midpoint spacing there. The density of the whole path relative to ordinary Wilson is the product of the $j$ filled-hole ratios there times the inverse ratio of the two normalizing traces. It is within $\exp(\pm(j+1)e^{-60x_0})$, $x_0=3\beta s^3$, by the uniform power estimate including the diagonal. This bound is pointwise on continuous positive link densities. Fixing **any** subset of raw links at prescribed values costs at most twice this log error by integrating the remaining coordinates and dividing. Thus use $\delta=2(j+1)e^{-60x_0}$ in (4). At the physical aspect on the logarithmic running with the stated heat input, take $t$ a multiple of $4p$ approximating the intended length, or take it slightly shorter on the given even cube and use monotonicity of the purity. For this last choice $t$ need only be at most half the side, with ratio to that half tending to one. All extra biases tend to zero. The positive list and exact conditioned bridge laws remain substantial inputs.

## 4. Discrimination and next estimate

For a supplied complete row require $N E S<-\tfrac12\log(.79)$. For an ordinary outer row instead require $N E S<H_2((1+\sqrt{.58})/2)$ with binary entropy in nats. These are sufficient by DT320 and OP320 respectively. At the logarithmic growing-box period one may also use $\log Z_t\le\log D(x)$ pointwise, hence its expectation, with the [GA30.5](activation30.md#limits-and-discrimination) budget and separate zero-sector test. The compact tests fail for the six massless oscillators and for a collapsing sign even at vanishing stationary mass, by their purity. A symmetric sign with fixed positive physical energy passes for sufficiently long fixed physical duration. These statements test the target statistics. They do not assume a six-staple sampler for the comparisons. Any subsequent full-centered-space loss after arbitrary waits and continuum conclusion require the inputs and limit order of DT320 §4. No convergence, total interacting match, physical bound on the expectation or simple limiting vacuum is shown.

**Decision.** The absolute baseline of the log score can be recovered with no fit or lower bound on the selected density. A crude signed comparison by separate staple suprema still costs $O(N\beta)$. Next compare the three conditional responses in (2) *before* taking absolute values, with one ordinary and one opposite prefix, through the final links. Even the uniform last-bit parity example of OP320 defeats a claim from early links alone. Keep the complete-pin alternative when a diffuse tail raises the entropy. Main code and open PR searches on Wilson inverse binomial sampling and inverse binomial sampling respectively supplied no direct input. The proof above rederives the needed stopping identities. No independent or formal verification.

