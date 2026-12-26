# SC207. Almost simultaneous Wilson observations on all spatial scales

26 December 2026 UTC. Same assumptions and normalization as [PC207](poisson207.md), $\beta\ge1$. [The parity control](parity207.md) can amplify the boundary price under exact synchrony. [WL207 (2)](walls207.md) reads one box completely before the next. Here one cut can remain fully synchronous and on the second **no two observation times ever need differ by more than a prescribed $\delta$**, however small. The spatial error costs only one inverse power of that spread.

## 1. Uniform spatial tail of the positive contributions

Use $s=2^k$, $0<\delta\le1$, and for every dyadic box $D$ of side $r=2^b$ draw independently
$$
                 h_D\sim{\rm Unif}[0,\ell_b],\qquad
                 \ell_b=\frac{\delta}{2(1+b)^2}.
$$
The shifts are known and independent of everything else. For a type $j$ in the second list $C$, let $h_j$ be the sum of shifts of boxes containing its link's start. It lies in $[0,\delta]$. Reveal $A$ everywhere to $u\in[0,1]$ and each $C_j$ to $[v+h_j]_0^1$ at $v\in[-\delta,1]$, where brackets clip to $[0,1]$. Use this **same hierarchy** at all separations. Write $Z(u,v)$ for the two records, including shifts, and $\chi_j(v)=1_{\{0<v+h_j<1\}}$. With expectations under the ordinary augmented Wilson law including shifts, define
$$
 D(i,j)=\beta^2\int_0^1du\int_{-\delta}^1dv\
  E[\chi_j(v)\operatorname{Cov}(D_i,D'_j\mid Z(u,v))^2].
$$
Then with absolute constants
$$
 \boxed{\quad
 G_B\le I(A;C)\asymp\sum_{i,j}D(i,j),\qquad
 \frac1N\sum_{\operatorname{dist}_\infty(i,j)\ge r}D(i,j)
     \le C B\log(2+\beta)\frac{(1+b)^2}{\delta r}.\quad}           \tag{1}
$$
The comparability holds even for each fixed shift array in the total sum. Indeed at fixed $u$ the posterior of $D_i$ along $v$ now jumps only at active clocks, with intensity $\chi_j 2\beta E[D'_j\mid Z]$. The likelihood and martingale calculation of PC207 (3) is otherwise unchanged. The initial and terminal records are still empty and complete on the second cut. There is no randomization or perturbation of the transfer.

**Proof of the second bound.** Fix a box $D$ of side $r$ and condition on every shift except $h_D$. For $i$ inside and $j$ outside, change variables from $(v,h_D)$ to $(v,w=v+h_D)$. The integration density is $1/\ell_b$ on its strip. At fixed $w$ the inside display $J=C_D(w)$ now has times $[w+h_l-h_D]_0^1$ for $l$ inside. Those other shifts are fixed. No outside time or outside activity depends on $h_D$. Although observation times vary with the shift, the posterior only uses the actual records and exposure lengths: conditioning on the independent shifts does not select fields.

By nonnegativity extend $v$ to the full interval $[-\delta,1]$, keeping $J$ frozen, and $w$ to $[-\delta,1+\delta]$. This extends the integrand using the specified inside and outside records, which are defined also off the strip. For fixed $w,u$ denote by $M(\mathcal H)=E[D_i\mid\mathcal H]$ and by $A(u)$ the full first prefix. Applying the martingale identity along **outside clocks only** bounds the contribution of all outside $j$ after $v$ integration by
$$
 \frac{9\beta}{8}\,
 E\left[ M(J,A(u),C_{D^c})-M(J,A(u))\right]^2 .                    \tag{2}
$$
Here and below the square is taken inside expectation. This follows because each squared jump times its rate is at least $(8\beta/9)\chi_j\operatorname{Cov}(D_i,D'_j\mid Z)^2$. The expectation in (2) concerns the actual joint records, with the exterior $C$ fully revealed at the endpoint.

Set $E_D=(A_{D^c},C_{D^c})$. The two conditioning lists in (2) are nested between $(J,A_D(u))$ and $(J,A_D(u),E_D)$. Thus their mean square difference is at most that between the latter outer pair by orthogonality of successive projections. Sum over $i$ inside and integrate $u$. The likelihood formula along $A_D$ with baseline $J$, enlarged by $E_D$, bounds the result in (2) by
$$
  \frac{81}{32} I(A_D;E_D\mid J)
    \ \le\ \frac{81}{32} I((A_D,C_D);E_D)
    \ \le\ C B r^2\log(2+\beta).                                    \tag{3}
$$
Indeed the conditional information rate controls $4\beta/9$ times the squared difference in each $D_i$ prediction. The middle inequality uses that $J$ is a function of the full timed interior $C_D$ and the fixed schedule. For the last inequality use the one-box wall and rim entropy of WL207 §§1–2. Full mark times are ancillary given counts. This calculation avoids rearranging a squared conditional covariance before integrating it.

The $w$ interval has length at most three. Multiply by $3/\ell_b$, sum over the boxes and use that a pair at distance at least $r$ cannot have both starts in one such box. This proves (1). In particular, for $0<p<1$ the total per link weighted by distance to the power $p$ is at most $C_p B\log(2+\beta)/\delta$, by summing $(1+b)^2 2^{-(1-p)b}$. There is also a single deterministic array valid simultaneously for every $r$ with $(1+b)^4$ replacing $(1+b)^2$ after enlarging the absolute constant, by Markov and a union bound. The averaged bound does not hold for every array by this proof. Neither setting $\delta=0$ nor interchanging the two original parallel derivatives follows.

## 2. A rate test using one weighted pair

Let $t=B/m$, use $s=mL$, $B\sim C_*m\log L$ even at each fixed large $m$ through the dyadic sides, and take any $0<a<d<1/C_*$. Put $\delta=e^{-a t}$ and round $e^{d t}$ up to the next dyadic $r$. Then the second term in (1) is at most $\exp[-(d-a)t+o(t)]$ per link for $\beta=\beta(m)$, even though the clock spread tends to zero exponentially. There is no estimate of the cost **at** zero spread from continuity on fixed boxes.

An alternative to testing all nearby pairs individually is the nonnegative sum
$$
 J_p=\frac1N\sum_{i,j}(1+\operatorname{dist}_\infty(i,j))^{-p}D(i,j),
                         \qquad p>3 .
$$
Choose one type $i$ uniformly and then one $j$ with these distance weights normalized for that $i$. Their sum for a given $i$ is bounded above and below by constants depending only on $p$, by counting shells. Sample $u,v$ uniformly on their respective intervals and the shifts independently, then the original field with those lists. Four conditionally independent posterior fields on this same display give the product in PC207 §4. Multiply by the activity, $\beta^2$, the distance normalization for $i$, $8$ and the interval length $1+\delta$. This unbiased read is bounded by $C_p\beta^2$ independent of the side. Thus $C_p\beta^4/(\epsilon^2\zeta)$ independent batches suffice at absolute tolerance $\epsilon$ and failure probability $\zeta$ by Chebyshev. Each batch uses $O(N)$ shifts and the same expected count and rejection bounds as PC207. This is no claim of a practical posterior sampler.

If $J_p\le\exp[-\gamma t+o(t)]$ with $\gamma>pd$, then
$$
       G_B/N\le C(1+r)^p J_p+
                \exp[-(d-a)t+o(t)]                                \tag{4}
$$
gives exponent at least $\min(\gamma-pd,d-a)>0$. This follows by separating near and far pairs in (1). More generally, a uniform positive exponent for $J_p$ over sufficiently small $a>0$ permits a subsequent choice of $d$. Conversely OC207 (2) for the count transfer bounds $J_p$ by a constant times the nearby-period heat expression per link, uniformly in $a$. For a known rate one can use a narrower spread exponent. The [phase and exterior assumptions](force62.md) and totality on the chosen calibration are still required.

On the separate [massless Wilson diagonal](thermal200.md) of PC207, through dyadic spatial sides and under those hypotheses, take **any** fixed weight power $p>3$ and a fixed positive $a<1/C_*$. Apply (1) with $r$ dyadic comparable to $B^6\log(2+\beta)/\delta$ if this fits. It does eventually since $\log L\sim(\log m)^2$. The far bound is $O(B^{-5}(1+\log r)^2)=o(B^{-3})$. Consequently $J_p\ge c B^{-3}(1+r)^{-p}\ge\exp[-pa t-o(t)]$, ruling out the required $\gamma>pd$. With a fixed spread instead the same argument gives only power losses and excludes every positive exponent on that control. Independent massive sites have zero off-site contribution and pass the test with $pd$ below their heat rate. One decoupled slow bit is again invisible in the density.

**Decision.** For this approach retain a fixed spread as long as it is harmless. The dyadic shifts charge the exterior at all lengths, so the new target is $J_p$ with a fixed spread and any positive exponent. If such an exponent exists choose $0<d<\min(\gamma/p,1/C_*)$ and use (4) with $a=0$ (fixed spread at most one). The variable spread gives a different option if the interior proof requires near synchrony. A power-law lower on the fixed-spread $J_p$ on a specified logarithmic calibration would defeat the corresponding heat upper. The [finite checks](offset207.py) compare the shifted clocks, the wall cost after integration and a failed interchange. No physical upper for $J_p$ has been derived.
