# WP88. Measuring the clean prediction weakly on a fixed noise interval

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof after [JP88](joint88.md) ba06424444. Independent verification open.

Use its joint finite circle notation at fixed $0<\beta<\infty$. In particular $J=(X,Z)$, $O_t=(U,V)$, $n=6s^3$, $L=(Y,W)$, $F=a+c$ and $b=E[F\mid J]=2m$. The gain $f(t)$ of [OP86](opposite86.md) is the squared difference of the predictions of $F$ given $O_t,L$ and given $O_t$, divided by $n$ in expectation. This follows from symmetry of the two ends. All norms below include expectation and division by $n$.

Add one observation $H_r=\sqrt r\, b(J)+\xi$ with independent standard real Gaussian coordinates. Use the **same** channel with and without the two intermediate rows. Set
$$
              W_r(t)=\frac{2}{nr}I(H_r;L\mid O_t).
$$
Then for all $0<r\le1$ and all $T>0$,
$$
 \boxed{\displaystyle
       \frac1T\int_0^T\left|\sqrt{f(t)}-\sqrt{W_r(t)}\right|^2\,dt
                             \le C_\beta(r+f(0)).}                \tag{1}
$$
In fact with $g(t)$ defined by using $b$ instead of $F$ in $f$,
$$
 \boxed{\displaystyle
 \frac1T\int_0^T |g(t)-W_r(t)|\,dt\le C_\beta(r+f(0)),\qquad
                  |\sqrt{g(t)}-\sqrt{f(t)}|\le\sqrt{f(0)} .}      \tag{2}
$$
This allows the spatial and separation limits on an **arbitrary fixed time interval** before sending the precision to zero. By [CT88 (3)](tail88.md), $f(0)\to0$ uniformly in space as $d\to\infty$. One may even observe separate smooth functions of local tiles of each end for large $d$ as in §2. The information in $W_r$ is still conditional on both complete displays.

There is a definite cost to dropping the sign in this comparison. Write $D_0=O_t$, $D_1=(O_t,L)$ and
$$
        A_i(t,r)=\|E[b\mid D_i,H_r]-E[b\mid D_i]\|^2 .
$$
At **every** $t\ge a_0>0$ and $0<r\le1$, for both records, on the ordinary Wilson law itself,
$$
 \boxed{\displaystyle A_i(t,r)\ge c_{\beta,a_0} r,\qquad c_{\beta,a_0}>0.}       \tag{3}
$$
Thus even at unbounded separation the two errors whose signed integral appears below each cost at least order $r$ on a fixed positive interval away from zero. This refutes their separate vanishing at fixed precision. The signed integral could still vanish.

## 1. Interchange the two observations

Apply the Gaussian identity of [GP88 §1](gaussian88.md) to $b$ under the two initial records. Equivalently differentiate the two output entropies by subtracting the Gaussian divergences to a common standard normal. The difference of the two normalized squared prediction norms is the derivative of twice the conditional information divided by $n$. Thus
$$
        W_r(t)=g(t)+r^{-1}\int_0^r (A_1(t,q)-A_0(t,q))\,dq .       \tag{4}
$$
The remote prediction at precision zero uses $b'=E[F\mid J,L]$ for the labelled score, with $\|b'-b\|^2=f(0)$. Hence the triangle bound in (2) by conditional contraction. No cumulant expansion in the number of links has been used.

To pay for $A_i$ integrate first in heat time. Let $L_i$ be empty or $L$, and $b_i=b$ or $b'$ accordingly. Write $S_i$ for the difference of the **display scores** on adding $H_q$ to $D_i$. Heat differentiation and integration by parts at the two displays give
$$
       \int_0^T\|S_i\|^2\,dt
       =\frac1n[I(H_q;J\mid L_i)-I(H_q;O_T\mid L_i)]
       =\frac1n I(H_q;J\mid O_T,L_i)\le C_\beta q T.             \tag{5}
$$
For the last bound compare the channel at fixed $J$ to a Gaussian with mean $\sqrt q E[b\mid O_T,L_i]$ and identity covariance. Conditional projection and JP88 (1) give $\|b-E[b\mid O_T,L_i]\|^2\le C_\beta T$, using boundedness for $T>1$.

The likelihood of $H_q$ depends on the original pins. Its derivative cannot be omitted. Commuting frame derivatives with heat in the joint density gives exactly
$$
      S_i=E[b_i+\sqrt q(Db)^\top\xi\mid D_i,H_q]-E[b_i\mid D_i].
$$
All differentiations are at finite size, with positive smooth pin densities. The Gaussian factors and their derivatives have integrable tails since the shifts and all fixed derivatives are bounded at that size. Independence gives
$\|(Db)^\top\xi\|^2=\|Db\|^2\le C_\beta$
by JP88 §1. In passing to $b$ from $b_i$ the difference of nested projections has norm at most $\|b-b_i\|$. Consequently
$$
        \int_0^T A_i(t,q)\,dt\le C_\beta T(q+i f(0)).               \tag{6}
$$
Integrate (4) to prove (2). The scalar inequality $(\sqrt x-\sqrt y)^2\le |x-y|$ and the triangle inequality give (1). This also bounds the integral over $t\in[0,T],q\in[0,r]$ of $\|\operatorname{Cov}(b\mid D_i,H_q)\|^2$ by the right side of (6) at $q=r$, by GP88 (3).

## 2. Local signals and the entropy budget

Replace $b$ in the channel by $\tilde b=2v$ of JP88 §1 at one scale $\epsilon\le1/2$, so $\|b-\tilde b\|^2\le C_\beta\epsilon$. At $d\ge4\epsilon^{-2}$ each signal reads only its own end within $C\epsilon^{-4}$ spatial bases. Then uniformly in $t,r$ the change of $W_r$ is at most $C_\beta\sqrt\epsilon$. For the proof interpolate the signals linearly as $b_\theta$. The derivative in $\theta$ of the conditional output entropy given $D_i$ is
$$
     r E[(b_\theta-E[b_\theta\mid D_i,H_{r,\theta}])
                                       \cdot(\tilde b-b)] .
$$
Indeed differentiating the output density gives minus the divergence of that density times the conditional velocity $\sqrt r E[\tilde b-b\mid D_i,H_{r,\theta}]$. Integrate by parts against minus its log. The output score is minus the output plus the conditional shifted mean. The independent Gaussian has zero product expectation with the velocity before projection. Use Cauchy and subtract the two entropies. Thus taking $\epsilon\le r^2$ preserves (1) up to constants.

For either signal, conditional data processing at $J$ gives
$$
        W_r(t)\le \frac{2}{nr} I(J;L\mid O_t)
                      =\frac2r\int_0^t f(w)\,dw .                 \tag{7}
$$
Both equalities of information differences, here and in (5), use the independence of the observations given the clean pins. The right side measures the cumulative information loss. There is no first-step information charge for this signal. Combining (1) and (7) bounds $R(T)=\int_0^T f$ by
$C_\beta T(r+f(0))+(4/r)\int_0^T R(t)\,dt$.
The resulting exponential factor in $T/r$ defeats sending $r$ to zero on a fixed interval. Even a scalar function proportional to $t$ near zero can satisfy this last integral inequality for every $r$ with a sufficiently large constant. Section 3 checks that the separate costs which produced the $r$ term are present at positive time.

## 3. A lower bound from elementary Wilson fluctuations

First $\|b\|^2\ge c_\beta>0$ uniformly in $s,d$. Let $V$ be the sum of the spatial plaquette half traces on one row and $V_*$ its sum over the circle. Interpolate the spatial coefficient $\alpha$ from zero to $\beta$ keeping the temporal coefficient fixed. At zero the expectation of each spatial face vanishes by reversing the sign of one of its links throughout its entire time column. Each temporal plaquette contains either none or two of the reversed links. At all these coefficients
$$
                \partial_\alpha E_\alpha V_*=
                 \operatorname{Var}_\alpha V_*\ge c_\beta (4d)N .
$$
In fact take a fixed positive fraction of the spatial links, with no face containing two chosen links, by bounded incidence. Given their complement they are independent. The varying part of $V_*$ is a sum of single quaternion dot products with vectors equal to the sums of the four spatial staples. The one-link density relative to Haar is bounded below by $e^{-12\beta}$, so its dot product variance is bounded below by $e^{-12\beta}$ times the staple sum square divided by four, by minimizing the squared deviation over constants. The expected staple sum square has a positive lower bound. Require the bounded list of links in these four staples to lie in a fixed small identity neighborhood, using the same conditional density lower bound successively. On this event all four point close to identity. This proves the variance bound. Integrate in $\alpha$ and use time translation to obtain $E V\ge c'_\beta N$. Now $\Delta_X V=-12V$ and each component of $D_X V$ is bounded. Integration by parts against the pin density gives $E[b_X\cdot D_X V]=12 E V$, proving the assertion.

For a spatial vertex in either pin row, add an independent Haar gauge rotation there to a fresh copy of the whole original field, then generate the observations. The result has exactly the original law. The three outgoing score vectors at that vertex are rotated by the common adjoint rotation since the joint pin density is gauge invariant and the derivative is by left multiplication. Their Haar means under that rotation vanish. The other pin and intermediate rows are unchanged. Condition on the entire original copy before rotation and on $D_i$. Only six incident spatial heat kernels depend on the rotation. At any fixed $a_0>0$ the unit sphere heat density is continuous and strictly positive by the heat equation and strong maximum principle on the connected sphere. Its minimum and maximum there bound the kernel at all later times by convolution. Thus the posterior density of the rotation is bounded below by the sixth power of their ratio. Conditional variance of those three vectors is at least this fraction of their original squared length. Removing the extra conditioning and summing over vertices (using the construction separately at each vertex) proves
$$
                v_i:=\|b-E[b\mid D_i]\|^2\ge c_{\beta,a_0}>0.
$$
Finally test the prediction increment against $H_r-E[H_r\mid D_i]$. Their inner product is $\sqrt r\,v_i$ and the latter vector has squared norm $3+r v_i$. Hence $A_i(t,r)\ge r v_i^2/(3+r v_i)$, proving (3).

This obstruction persists with the exact force prediction in the channel and with the true middle labels in the second experiment. It does not give a lower bound on the remote gain, which involves the **difference** in (4).
