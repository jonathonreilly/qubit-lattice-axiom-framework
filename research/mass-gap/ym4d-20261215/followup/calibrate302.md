# PC302. Calibrate on the whole training space or skip the residual

30 December 2026 UTC. Working proof on [RS302 §§1–4,6](residual302.md), [TH302 §§1–2](tensor302.md) and [CY302 §2](cycle302.md). [Exact checks](calibrate302.py). Same-family review only.

## 1. Removing an integral

On ordinary isotropic pure SU(2) Wilson in four dimensions at finite periodic side $s\ge4$, $0<\beta<\infty$, probability Haar, both spatial halves and integrated temporal links, keep $T,R,Z_t,\rho$ of RS302. For even $B\ge2$, $M=kB$, integer $k\ge3$, $H\ge Z_B$, $0<\delta\le1/10$ and $0<\eta<1$, return $Y,b_1$ such that with probability at least $1-\eta$
$$
      |Y/Z_M-1|\le\delta,\qquad |b_1^k-\rho^M|\le\delta .              \tag{1}
$$
Use $O_{\delta,\eta}(H)$ independent ordinary period-$B$ pins and pinned kernels through width $O_{\delta,\eta}(B\sqrt k)$. **Neither $I_B$ nor a Perron value is an input.** Exact independent sampling from the normalized short-circle law, exact integrations and exact arithmetic are still assumed.

Put $\alpha=\delta/10$. For $H<k$ use TH302 at tolerance $\alpha$ since $H^{1/(k-1)}\le2$. For bounded $k$ below the large-$k$ thresholds in this proof use CY302 with $k$ arcs and tolerance $\alpha$. Its upper factor $(1+\alpha)/(1-\alpha)^2\le1+\delta$ suffices and $k^2$ is then bounded in terms of $\delta,\eta$ only.

Otherwise train exactly as in RS302 §6 at tolerance $\alpha$, failure parameter $\eta$, with its binomial polynomial $f$, complement $F$, group count $g$ and sample sizes. Write $W$ for the training span, $P_W$ its orthogonal projection. Recall
$$
 A=R^B,\quad z=\operatorname{Tr}A,\quad c=1-\alpha/k,\quad
 D=T^B/\bar L=uA,\quad z'=\operatorname{Tr}D .
$$
We know $\bar L$, and $u\in[c,1]$ on training success. Compute $\ell=\operatorname{Tr} P_W D=\sum_i c b_i$ directly from the Ritz list. The first contribution to $Y$ is $\sum F(c b_i)$ in either case.

## 2. Calibrate only when $\ell\ge k^2$

On $r_1=\lceil16H g^2/(\eta\alpha^2 k^2)\rceil$ pins independent of training, for $v_x=T^{B/2}(\cdot,x)/\sqrt{T^B(x,x)}$ take
$$
 \widehat a=\frac1{r_1}\sum_x\|P_Wv_x\|^2,\qquad \widehat z=\ell/\widehat a .
$$
Use zero output on a zero denominator. For each column pair it with training columns and use the Gram inverse on support. The pairings $T^{(1+j)B}(X_i,x)/\sqrt{T^B(x,x)}$ need $O(r_0r_1(d+1))$ extra pinned integrals within the same width. Conditionally on training the summands lie in $[0,1]$ with mean $a=\ell/z'$ since $E[v_xv_x^*]=A/z$. On training success and $\ell\ge k^2$,
$$
 \Pr(|\widehat a/a-1|>\alpha/(2g)\mid\mathrm{training})
 \le4g^2/(r_1a\alpha^2)\le\eta/4 ,
$$
using $z'\le H$. Use grouped validation of RS302 §6 with each entry replaced by
$$
 \frac{\widehat z\,[f(D)^h](x,y)}{n\sqrt{D(x,x)D(y,y)}} .
$$
Compute by polynomial expansion. Since $D(x,x)=z'p(x)^2$, the resulting trace equals $(a/\widehat a)^g U$ for the ideal validation trace $U$. The multiplier lies in $[1-\alpha,1+\alpha]$ on calibration success by Bernoulli's inequality. Add this trace to the first contribution. The calibration can use the first $r_1$ validation pins since eventually $r_1\le H\le gn$ by $g/k\to0$. Both probability estimates condition only on training, never on the observed denominator. Use a union bound.

## 3. Why small training trace permits skipping validation

If $\ell<k^2$, add zero. On training success the omitted term satisfies
$$
    Z_f=\operatorname{Tr} f(D)^k\le 2^{2-k}\operatorname{Tr} A^2
$$
since $0\le f(x)\le\min(x,1/2)$. This is at most $\alpha$ whenever $\operatorname{Tr}A^2\le8k^2$ and $8k^2 2^{2-k}\le\alpha$.

Suppose $\operatorname{Tr}A^2>8k^2$. Expose just the original degree-zero columns of the training sample in order. Let $P_j$ project onto the first $j$ columns, $L_j=\operatorname{Tr}P_j A$, $L_0=0$. Each increment is in $[0,1]$. Writing $Q=I-P_j$, the next column $v$ gives
$$
 L_{j+1}-L_j\ge\langle Qv,AQv\rangle,\qquad
 E[L_{j+1}-L_j\mid P_j]\ge
 \frac{\operatorname{Tr}(QAQA)}z
 \ge\frac{\operatorname{Tr}A^2-2L_j}z .                               \tag{2}
$$
Indeed normalizing $Qv$ can only increase its quadratic form, with zero increment if it vanishes. Expand $Q$, discard $\operatorname{Tr}(P_j A P_j A)\ge0$ and use $A^2\le A$.

Stop at the first $L_j\ge2k^2$ or at $r_0$ columns, whichever comes first. The stopped value is at most $2k^2+1$, and every active step has conditional drift at least $4k^2/z$. Sum expectations over the at most $r_0$ steps. Thus
$$
 \Pr(L_{r_0}<2k^2)\le\frac{(2k^2+1)z}{4k^2r_0}\le H/r_0\le\eta/4 .
$$
On training success $\ell\ge cL_{r_0}$ because the full span contains these columns. This rules out skipping a large residual except on the allocated failure event.

## 4. Joint error and decision

Training costs $\eta/4$ in failure probability by RS302 §2 with §6's constants. It gives the level bound with $\alpha$, scale error at most $\alpha Z_M$, and first-contribution error at most $3\alpha Z_M$. The ideal validation has error at most $\alpha Z_M$ except with conditional probability $\eta/4$ once $e^{-k/4}\le\eta\alpha^2/4$ and the large-$k$ inequalities of RS302 §6 hold. Since $0\le Z_f\le Z_M$, its calibrated error is at most $(2+\alpha)\alpha Z_M$. On the skip branch the error is at most $\alpha Z_M$ outside the exceptional event of §3. Adding the calibration and stopping failure budgets proves (1).

The single-vector calibration of CY302 §3 can require order $g^2z$ draws. Here a large residual forces a large accessible sum of squared overlaps with high probability. The many equal weak levels of TH302 §3 carrying order-one heat have large second trace and cannot simply be discarded. Reusing (1) on $l$ copies costs at most $-l\log(1-\delta)$ in absolute log error. Independent lists multiply the pin cost by $l$ with failure at most $l\eta$.

**Decision.** Stop optimizing normalization at this width. The initial $H$ may still be enormous. At $M/m\to A_0>0$ as in RS302 §5, probability above $\eta$ for $Y\le(1-\delta)10/9$ at $s=2M$ suffices for the ordinary seed of [OR263](orbit263.md). For the direct all-sector test require $b_1^k\le1-c_*$ with $c_*>\delta$ on probability above $\eta$ uniformly on the required sides. The massless control there fails the latter test even with arbitrarily long previous waits. Neither Wilson upper, total interacting matching nor vacuum uniqueness is established. Default-branch and open-PR searches for Wilson heat subspace calibration returned no results.
