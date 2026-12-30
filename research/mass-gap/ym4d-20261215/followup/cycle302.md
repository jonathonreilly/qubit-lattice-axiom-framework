# CY302. Heat from short Wilson circles with a calibrated cycle

30 December 2026 UTC. [TH302 §§1–3](tensor302.md), [CG284 §§1–4](clip284.md) and [IP292 §§1–3](pins292.md). [Rational controls](cycle302.py). Same-lineage working argument. No independent verification.

## 1. Two reads on a single validation sample

Keep the ordinary four-dimensional isotropic pure SU(2) Wilson transfer of TH302 at finite periodic spatial side $s\ge4$ and $0<\beta<\infty$, probability Haar, both half actions and integrated temporal links. Let $R=T/\|T\|$, $Z_t=\operatorname{Tr} R^t$ and $\rho$ the largest centered eigenratio. Fix even $B\ge2$, integer $M\ge2B$, $q=M/B$, $H\ge z=Z_B$, $0<\delta\le1/4$ and $0<\eta<1$. All pins come independently from ordinary period-$B$ circles with single-row law
$$
       \mu(dx)=T^B(x,x)\,dx/\operatorname{Tr}T^B .
$$
The evaluation requires exact draws and pinned kernels. It requires neither a numerical value for $\operatorname{Tr}T^B$ nor a Perron input.

Choose any integer $2\le k\le\lfloor q\rfloor$ and split $M$ into $k$ integer lengths $h_j$ differing by at most one. Thus $h_j\ge B$. Set
$$
 d=\min\{\lceil\sqrt{q/\delta}\rceil,\ \max(0,\lfloor q/(2k)\rfloor-1)\},
 \qquad C=4\left(1+\frac q{\delta(2d+1)^2}\right).
$$
Use $r_0=\lceil8CH/(\eta\delta)\rceil$ training pins in [TH302 §1](tensor302.md), with this degree, possibly zero. Write $L$ for the top generalized value and $b_1$ for the second divided by it, padding by zero. Select one unit Ritz vector $w$ at the top in the original row Hilbert space, using training data only. Its coefficients on the columns $T^{B/2+lB}(\cdot,X_i)$ are a top generalized vector normalized in the Gram metric. Resolve ties measurably.

Take $r=kn$ fresh validation pins $x_i$ with $n=\lceil16kH/(\eta\delta^2)\rceil$. Compute
$$
 v_x=\frac{T^{B/2}(\cdot,x)}{\sqrt{T^B(x,x)}},\qquad
 \widehat c=\frac1r\sum_{i=1}^r|\langle w,v_{x_i}\rangle|^2,\qquad
 K_h(x,y)=\frac{L^{1-h/B} T^h(x,y)}
                       {\sqrt{T^B(x,x)T^B(y,y)}} .
$$
Each overlap uses pinned kernels at lengths $(1+l)B$ by gluing. For each of the following two rules average the cyclic product $\prod_{j=1}^k K_{h_j}(x_{i_j},x_{i_{j+1}})$ with $i_{k+1}=i_1$, and divide the average by $\widehat c^k$. Return zero on a zero denominator.

* $Y_D$ uses all ordered distinct validation indices with denominator $(r)_k=r(r-1)\cdots(r-k+1)$.
* $Y_G$ partitions the validation list into $k$ fixed groups of size $n$, and uses one index per group with denominator $n^k$. This is the trace of a product of $k$ matrices between successive groups with entries $K_{h_j}/n$, divided by $\widehat c^k$.

With probability at least $1-\eta$ simultaneously,
$$
 \boxed{\quad (1-\delta)^2 Z_M\le Y_D,Y_G\le
               \frac{1+\delta}{(1-\delta)^2}Z_M,\qquad
         |b_1^q-\rho^M|\le\delta .\quad}                              \tag{1}
$$
The largest slab width is at most $\max(2B,\lceil M/k\rceil)$. Total independent pins are $O(k^2H/(\eta\delta^2))$. Indeed if the cap on $d$ binds then $C\le5$, and otherwise $2d+1\ge q/(4k)$. The training and validation overlaps use $O((r_0^2+r_0r)(d+1)+r)$ distinct integrals. Add $O(r^2)$ for all distinct tuples or $O(kn^2)$ for the group product. The latter needs $O(kn^3)$ ordinary matrix arithmetic after evaluating the weights, apart from the training solve and calibration. Enumerating the distinct tuples directly can be much more costly. No numerical stability estimate is assumed.

## 2. All overlaps and the common divisor

Let $A=R^B$, with eigenvalues $a_i$ starting at $a_0=1$. In the training span put $\theta_0=L/\|T\|^B$. By [TH302 §2](tensor302.md), on a band $a_i\ge t$ the dimension lost in reproducing level $t(1-\delta/q)$ is at most $C\sum e_i$, with $E e_i=(z/a_i-1)/r_0$. This proof includes $d=0$ by taking $F=1$. Use only $e_0+\delta\,1_{\{a_1^q>\delta\}}e_1$ of mean at most $2H/r_0$. Except with probability at most $\eta/4$ it is strictly below $\delta/C$. Testing the vacuum and, when needed, the first two directions gives $\theta_0^q\ge1-\delta$ and the last bound of (1). This step does not use a compressed trace.

Conditionally on this training list the fresh squared overlaps are in $[0,1]$ with mean
$$
 c=\langle w,Aw\rangle/z=\theta_0/z\ge(1-\delta)/H .
$$
This equality uses the actual thermal pin covariance $E[v_xv_x^*]=A/z$. Hence $\Pr(|\widehat c/c-1|>\delta/k)\le 2H k^2/(r\delta^2)\le\eta/8$ on such lists.

For the proof alone let $p(x)^2=R^B(x,x)/z$, $a_h(x,y)=R^h(x,y)/(p(x)p(y))$, and $U_D,U_G$ the two averages with $a_h$ in place of $K_h$ and no final division. Gluing over $\mu$ adds lengths. For $h\ge B$ the diagonal of $R^h$ is bounded by that of $R^B$ by the positive spectral expansion. Spectral Cauchy and pointwise positivity give $0\le a_h\le z$. Each average has expectation $Z_M$ since all positions in a tuple have independent inputs.

In the second moment choose two independent uniform index tuples. Let $J$ be their number of shared indices. With none the path weights are independent. With $J=l\ge1$, integrate the unshared rows in each path. Each leaves a cyclic product of $l$ kernels at the intervening summed lengths, possibly in **different cyclic orders**. For $l=1$ the product is $a_M(x,x)$. Bound one product by $z^l$ and integrate the other to $Z_M$. Thus for either rule
$$
 \frac{\operatorname{Var}U}{Z_M^2}
 \le E[1_{J>0}z^J]\le E[(1+z)^J]-1\le e^{zk^2/r}-1
 \le 2zk^2/r .                                                       \tag{2}
$$
Indeed the group overlap is binomial $(k,1/n)$. In the distinct rule it is hypergeometric with $E\binom Jl=\binom kl (k)_l/(r)_l\le\binom kl(k/r)^l$, by fixing the first tuple and testing each $l$-subset. This proves the exponential bound by binomial expansion.

Each relative error for $U$ exceeds $\delta$ with probability at most $\eta/8$. Crucially
$$
 K_h=\theta_0^{1-h/B}a_h/z,\qquad
 Y=U\,\theta_0^{-q}(c/\widehat c)^k .
$$
In the first identity the factors of $\|T\|$ cancel. The power on the calibration is $k$ even when $M/B$ is much larger. On the good event $(1+\delta/k)^{-k}\ge e^{-\delta}\ge1-\delta$ and $(1-\delta/k)^{-k}\le1/(1-\delta)$. A union bound gives (1) without declaring the two statistics or their common calibration independent.

## 3. Necessary order for these calibrated reads

Allow $k\to\infty$, $q\ge k$, $z\ge2$ possibly varying. Consider smaller budgets with $r_0/z\to\infty$, $r/z\to\infty$ and $r=o(k^2z)$, still $r=kn$. Both estimates can tend to zero in probability even though $Z_M\to1$.

Take the diagonal positive semidefinite control $A=\operatorname{diag}(1,a,\ldots,a)$ with $N$ copies of $a=(z-1)/N$, $T=A^{1/B}$. Choose $N$ so large that $(z^2+r^2)/N\to0$. Then $Z_M=1+Na^q\to1$. Each pin has mass $1/z$ at label zero, and conditional on another label is uniform on the remaining $N$. With probability tending to one training sees zero, so $w$ is its unit direction up to sign and $L=1$. With probability tending to one all nonzero validation labels are distinct. The only nonvanishing cyclic products then use exclusively zero labels. Write $S$ for their count in validation. It obeys $S/(r/z)\to1$ in probability and $\widehat c=S/r$ on successful training.

Conditional on $S>0$ and these events the distinct estimate is
$$
 \frac{(S)_k}{(r)_k}(r/S)^k
 \le \exp\left[-\frac{k(k-1)}2(1/S-1/r)\right] .
$$
It vanishes for $S<k$. Otherwise apply $\log(1-x)-\log(1-y)\le-(x-y)$ for $0\le y\le x<1$ at each factor. The exponent goes to minus infinity in probability. By exchangeability of the zero positions the conditional expectation of the group estimate equals the distinct one. Conditional Markov gives the same collapse in probability for $Y_G$.

Strictly positive controls suffice. At each finite size perturb $T$ by $\epsilon\Pi$ for the uniform projection $\Pi$ and normalize by the true top. For any fixed successful list the normalized column at zero tends to the zero-label unit vector. Its Rayleigh quotient tends to one, forcing the top Ritz value to tend to one and every top unit vector to approach that line by the fixed positive limiting separation. This avoids assuming continuity of Gram rank. All pin probabilities and kernel values converge, and on $S>0$ the calibrated denominator stays positive. There are only finitely many lists at each size. Taking the perturbation sufficiently small at each size preserves the conclusion with the actual new $Z_B$ asymptotic to $z$. This lower is for the specified reads on controls, with no minimax or Wilson lower claimed.

## 4. What changes at a physical interval

[CG284 §§2,4](clip284.md) already integrates unshared rows, uses separate groups for a matrix implementation and removes the Perron scale with many repetitions. Its threshold applies to microscopic arcs, using the pinned shell inputs there. Our arcs are at least as long as the pin period. This buys a common diagonal ceiling after **every** deletion. A short training solve and fresh calibration replace the growing list of repeated periods. In [IP292 §1](pins292.md) the operator approximation also tests individual inputs and all powers on one event. Here we ask only for the heat and the slowest interval loss at one period. Unlike [TH302 §3](tensor302.md), these cycle sums can recover the heat of many nearly invisible equal levels.

For $\beta\asymp\log m$, $M/m\to A_0>0$, even $s\ge2M$, take even $B\sim M/\log M$. At fixed confidence and tolerance take $k=\lceil\sqrt q\rceil$. Width is then $O(\sqrt{MB})$ and the cost in independent rows $O(qH)$ improves on TH302's $O(H^{q/(q-1)})$ when $H^{1/(q-1)}\gg q$. Using $k=\lfloor q\rfloor$ instead gives width at most $2B$ for $q\ge2$ and $O(q^2 H)$ rows. For just $o(M)$ width, $k$ can grow arbitrarily slowly. At a prescribed integer maximum width $W\ge 2B$ an integer $k=\max(2,\lceil M/W\rceil)$ suffices and is minimal for the cycle subject to $k\ge2$. Under [SH170i §4](heat170i.md), $\log H=C' s^3\log(1+\beta)B^{-p}$ with $p>0.215$ is available, so counts can still be enormous. None of these estimates gives the cost of evaluating the needed integrals to adequate precision.

On the even $M$, $s=2M$ geometry seek $Y_G\le (1-\delta)^2\,10/9$ for some $\delta<1-\sqrt{9/10}$ on probability **greater** than $\eta$. Intersection with (1) would give the ordinary [OR263](orbit263.md) seed for every larger cube at this coupling. Alternatively $1-b_1^q\ge c_*>\delta$ with that probability for each side forces $\rho^M\le1-c_*+\delta$ there. This bounds the norm ratio for every centered survivor after any wait, however small the original overlap. With stationary time first, then spatial limit and then a total interacting continuum match of means and translated time Grams including constants, the latter condition would give a simple vacuum and edge at least $-\log(1-c_*+\delta)/A_0$ by density and the spectral theorem. A fixed rate $\mu_0/m$ loses $1-e^{-\mu_0 A_0}$ in the limit, while $1/m^2$ or $2\pi/s$ with $s/m\to\infty$ loses zero. Neither a Wilson margin nor that match is proved.

Separately at $M/m\sim C_*\log(s/m)$ with $s/m\to\infty$ the same intersection transfers an upper on $\log Y_G$ to [GA30.5](activation30.md#limits-and-discrimination) with $-2\log(1-\delta)$ added. The many-mode massless heat fails that bound and a static sign changes log heat by only $\log 2$. For $l$ independent physical replicas the product heat is $Z_M^l$. Reusing one successful list in $Y_G^l$ multiplies the log error bound by $l$ at unchanged failure probability. Requiring $l$ independent lists to pass costs $l(r_0+r)$ samples and failure at most $l\eta$. No Wilson upper follows from replication.

**Decision.** For the compact upper test use the grouped product with a separate trained direction. The next issue is whether its many cyclic weights stay small after the random normalization. Merely increasing polynomial depth leaves the rank obstruction of TH302. The [separate primary readings](tensor302.md#5-method-checks-and-limits) motivated counting only shared labels and carrying one scale across different terms. Here the calibration power is exactly $k$, as distinct from the $q$ on the Ritz error. No arithmetic result is used. Default-branch and open-PR searches for Wilson thermal cycle pins returned no code matches and PR 9868 on prediction calibration and historical confinement scope.
