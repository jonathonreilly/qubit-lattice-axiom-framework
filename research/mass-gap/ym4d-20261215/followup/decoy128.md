# DC128. Which part of the Wilson decoy cost survives on a longer circle?

21 December 2026. Working argument, same-family review only. Pure isotropic four-dimensional Wilson SU(2) with probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, both half spatial weights and all temporal transports. Divide by the actual Perron value. Use the flat spatial center projection $P_0$ in **each gap** unless otherwise stated. Take even $p$ and write $Z_t=\operatorname{Tr}P_0R^t$, $g_t=\log Z_t$. No empirical input or continuum identification.

## 1. Three rows, including the price of the pair of sources

Put $K=P_0R^{p/2}$ and $L=K^2$ (composition). The antipodes at period $p$ have density $F(x,y)=K(x,y)^2/Z_p$. Write $\mu(x)=L(x,x)/Z_p$, $\nu_x=F(dy\mid x)$. Take three consecutive quarter rows $X,Y,X'$ on the true circle of length $2p$ with four projected gaps. By composition the first and third rows have density $\alpha=L(x,x')^2/Z_{2p}$ and the middle row has conditional density $\rho=K(x,y)K(y,x')/L(x,x')$. Write $c=\int\sqrt{\nu_x\nu_{x'}}$. Then
$$
 \rho=\sqrt{\nu_x\nu_{x'}}/c,\quad
 \frac{d\alpha}{d(\mu\otimes\mu)}=e^B c^2,\quad
 B=2g_p-g_{2p}.
$$
In particular
$$
 \boxed{ B=D(\alpha\Vert\mu^{\otimes2})+
 E_\alpha[D(\rho\Vert\nu_X)+D(\rho\Vert\nu_{X'})]. }                 \tag{1}
$$
The second term is $-2E_\alpha\log c$. In [OP127 (2a)](outside127.md) $X'$ is independent of the true pair. Here matching the sources already costs the first term. It equals $I_\alpha(X;X')+2D(\mu_{2p}\Vert\mu)$, with $\mu_{2p}$ the new one-row law. By Jensen on the affinity with its product of marginals, $I_\alpha\ge g_{2p}$ since $\sqrt\alpha=L/\sqrt{Z_{2p}}$ has operator norm $1/\sqrt{Z_{2p}}$.

Observe $Y$ by any common binary string channel. Along its actual prefix let $H_1$ sum the squared differences of the next probabilities of one under $\nu_X,\nu_{X'}$. Each bit adds at least that squared difference to the sum of bridge divergences in expectation, by the chain rule and $2[(r-u)^2+(r-v)^2]\ge(u-v)^2$ for bridge prediction $r$. Thus
$$
 E_{2p}H_1+2D(\mu_{2p}\Vert\mu)\le2(g_p-g_{2p}).                    \tag{2}
$$
This controls a disagreement on the true longer path. It cannot bound even the drop in the opposite direction by itself.

**All three rows noisy.** Apply [OP127 §2](outside127.md)'s cell code to complete rows, same independent channel per placement, at $s=m^{12}$, $S=s/m$, $p\sim Cm\log S$, $\beta$ polynomially bounded. For every fixed $a>0$ choose the resolution and $O_a(\log m)$ length per link sufficiently large. Use the corresponding observed $\alpha,\rho,\mu,\nu$ in (1). The right side lies in $[B-m^{-a},B]$. Equation (2) holds with additive $m^{-a}$. The bridge need no longer be the normalized geometric mean.

Indeed let $T$ be the law of all four noisy rows $(X,Y,X',Y')$ at $2p$. Let $A=F(X,Y)F(X',Y')$ now use the observed period-$p$ table, and $A'$ its exchange. The full unobserved four-row law is their raw normalized geometric tilt by [CI62](circle62.md). So $D(T\Vert A)\le B$ by data processing. Reversal through $X,X'$ preserves $T$ and interchanges the assignments, hence for $U=\sqrt{AA'}/Q_2(F)$,
$$
 D(T\Vert A)=-\log Q_2(F)+D(T\Vert U).
$$
The coding proof applies also to complete rows by omitting lift matching. Thus $-\log Q_2(F)\ge B-m^{-a}$, with smaller error as needed. The divergence on the left equals the right side of (1) plus $I_T(Y;Y'\mid X,X')$ by reversal and the chain rule. This last term is at most $D(T\Vert U)$ since $U$ has conditionally independent middle rows. This proves the bracket. At $2p$ use the ordinary mutual information of its antipodes directly. Replacing densities by cell averages loses $O(\beta s^3 m^{-J})$ in mutual information by the joint and marginal log oscillation estimates of OP127. Whole-string decoding errors are polynomially small to any prescribed order by its Hamming separation and independent flips. The conditional entropy of the cell index given the noisy word is bounded by the binary error entropy plus error probability times the log alphabet size $O_J(s^3\log m)$, by revealing the error flag. Losing at most this amount on each side proves $I_\alpha\ge g_{2p}-o(m^{-a})$. This proves the noisy (2).

### Exponential rather than mean cost

On the first middle row $Y$ reveal any finite list of successive readings, using common conditional channels given its underlying raw value. Include the raw residual value as a final reveal. At each step form the two conditional laws of the next reading under $\nu_X,\nu_{X'}$, given the same prefix. Set $J(Y)$ to the sum of minus log affinities of these laws, including that last residual. Then for real $f\in L^2(\mu)$,
$
 \begin{aligned}
 E_{2p} f(X)f(X')e^{J(Y)}
   &= e^{g_p-g_{2p}}\langle f\sqrt\mu,L f\sqrt\mu\rangle,\\
 E_{2p} e^{J(Y)+J(Y')}&=e^B .                                      \tag{2a}
 \end{aligned}
$
Here $Y'$ is the other middle row with fresh readings. Indeed the product of the sequential geometric means times $e^J$ integrates to one by backward integration. Thus under $\rho$ with fixed endpoints the expectation of $e^J$ is $1/c$. Use conditional independence of the two bridges, (1), and $c=L(x,x')/(Z_p\sqrt{\mu(x)\mu(x')})$. The first expression has supremum $e^{g_p-g_{2p}}$ over unit $f$, attained by dividing the Haar Perron function by $\sqrt\mu$. Omitting the residual gives upper bounds for nonnegative $f$.

For the noisy complete rows of §1 with only the bit reveals, Cauchy in the channel fibers gives $T\le e^B\sqrt{AA'}$ pointwise. Integrate the $Y$ factors after multiplying by $e^J$ as above. The remaining factor averages the observed $c$ over independent observed sources. This is at most $\|\sqrt F\|_{\rm op}^2\le e^{-g_p+m^{-a}}$. For the last bound the cell table square-root operator costs a multiplicative $e^{O(\beta s^3 m^{-J_0})}$ by spreading cells uniformly, with $J_0$ the chosen resolution exponent. The noisy square-root matrix is bounded entrywise by $C_X\sqrt{F_{\rm cell}}C_Y^*$ for the entrywise channel roots. Their squared operator norms are $1+o(m^{-a})$ by OP127's Gram bound. Hence
$
             \Pr_{2p}\{H_1>2(g_p-g_{2p}+t+m^{-a})\}\le e^{-t}
              \qquad (t>0),
$
using $J\ge H_1/2$ by binary total variation versus affinity. This is a Wilson bound at arbitrarily small tail probabilities. A single bridge with both sources drawn this way still sees just a drop.

## 2. Failure even with binary factors

Take $s^3$ independent two-letter comparison chains. Each has half-period transfer $K=\lambda I+(1-\lambda)\Pi$ with $\Pi$ the uniform redraw, $\lambda=1-s^{-2}$ and one-step eigenvalue $\lambda^{2/p}$. The Markov transfer is strictly positive and positive definite. Both endpoint marginals are uniform. Per factor
$$
 Z_p=1+\lambda^2,\quad Z_{2p}=1+\lambda^4,\quad
 c_{\ne}=(1-\lambda^2)/Z_p,\qquad
 \alpha(X\ne X')=(1-\lambda^2)^2/(2Z_{2p}).
$$
Consequently the total drop is asymptotic to $s$ but the entire middle price in (1) is $O(s^{-1}\log s)$. The excess $I_\alpha-g_{2p}$ carries the drop. The physical edge $-2m\log\lambda/p$ tends to zero. Even many independent local factors defeat an inference based on midpoint agreement. These are controls, without Wilson plaquettes.

## 3. A scale-sensitive test with an independent decoy

Return to one true pair and independent $X'$ with law $\mu$. On the true prefix set $d_i=1-\operatorname{Aff}(\nu_{X,i},\nu_{X',i})$ for the two current conditional bit laws. For any common order and equivalent conditional laws put
$$
 V=E\min(1,\textstyle\sum d_i),\qquad D_*=1-E\sqrt{\nu_{X'}(Y)/\nu_X(Y)} .
$$
Then
$$
 V/10\le D_*\le22V,\qquad D_*\le1-Q_2(F)\le2D_* .                 \tag{3}
$$
The second assertion follows by averaging $1-c$ and $1-c^2$ over independent sources. For the first let $M_i$ be the square root of the prefix likelihood ratio with $M_0=1$. Stop at the first exit of $M_i$ from $[1/2,2]$, first cumulative deficit $\ge1$, or final bit, whichever comes first. Then
$$
 D_\tau=1-EM_\tau=\tfrac12 E(M_\tau-1)^2
        =E\sum_{i\le\tau}M_{i-1}d_i\le D_* .
$$
Indeed $M_i^2$ is a mean-one martingale and $E(M_i\mid{\rm past})=M_{i-1}(1-d_i)$. Overshoot is at most one, giving $D_\tau\le4V$. Also $V\le2D_\tau+\Pr(\text{exit at stop})\le10D_\tau$. On exit $M_\tau\le2(M_\tau-1)^2$. On an early stop without exit it is at most two and the total deficit reaches one. Hence $D_*-D_\tau\le E[M_\tau;\text{early stop}]\le4D_\tau+2V$. For exact continuous rows take generating bits of $Y$. At each fixed Wilson cutoff likelihood ratios are bounded by compactness and strict positivity, so the finite proofs pass by martingale convergence and monotone convergence.

For full rows $Q_2=e^{-B}$ and $g_p\le B\le2g_p$. Thus $V\to0$ detects even a **single** neutral level with $e^{-pE_m/m}$ bounded below, in the sense that such a level forbids this limit. More quantitatively $V=O(S^{-b})$, $b>0$, would give every nonvacuum neutral level physical energy at least $b/C-o(1)$ at this side, since $Z_p-1=O(S^{-b})$. The same follows on noisy complete rows with coding error $o(S^{-b})$. This is stronger than a sublinear log price. One level $E_m=S^{-2}$ passes the latter, and a level $E_m=(\log S)^{-1/2}$ can pass mere vanishing of $V$. The zero-deleted free massless gas already fails the weaker heat test by [GA30](activation30.md). These finite-size comparisons give no identification with the phase spectrum.

For general observations in two slabs of width $h$, $p=2(r+h)$, [CY126 §3](cycle-critic126.md) gives a useful converse **without a constant error**. The affinity with independent stationary slabs is
$$
 Z_p^{-1/2}\langle \sqrt{K_r},(R^h)^{\otimes2}\sqrt{K_r}\rangle
 \ge Z_p^{-1/2}(\int\sqrt{K_r})^2\ge Z_p^{-1/2}Z_{2r}^{-1}
$$
in Perron coordinates, $K_r=P_0R^r$. Use positivity on the orthogonal complement of constants and interpolate $\int K_r=1$ between $\int\sqrt{K_r}$ and $\int K_r^2=Z_{2r}$. Separate channels increase the affinity with this product, hence the square-root kernel norm is at least this large. Its fourth power bounds $Q_2$ below. Thus $-\log Q_2\le2g_p+4g_{2r}$. For the wall records retain [WT126 (1)](cycle126.md) in the other direction.

**Decision.** Retire testing midpoint agreement alone on the longer circle. Seek an upper on the full independent-decoy cost including both sources, keeping all prefix pins. For a replication with hidden fair source orientation, a posterior sign has conditional mean $b$. The deficit $D_*$ equals $E(1-\sqrt{1-b^2})$, so $E b^2$ is between $D_*$ and $2D_*$. Two fresh posterior draws give an unbiased signed product for $E b^2$, whereas reusing one gives one. For complete rows, propose the orientation and remaining links of two circles from Haar with the observed rows pinned, an independent seam choice per gap, and accept by the original product of face weights. The second circle carries only the unused source. This costs at most $\exp(24\beta ps^3)$ proposals in expectation per posterior draw since there are $12ps^3$ faces. This bound supplies no efficient sampler. [Finite checks](decoy128.py) test (1)–(3), observation loss and the obstruction. Independent and formal verification remain open.
