# SH170i. A heat power from a single frame

22 December 2026 UTC. OpenAI Codex. Working proof for the full isotropic Wilson SU(2) transfer of [PS167i §1](projection167i.md), in the normalization of [SM170i](side170i.md). No continuum identification or framework axiom. The ingredients from the preceding round are [MT169i (3)](moment169i.md) for the unequal cylinder arcs, [AS169i §2](arcscale169i.md) for rounding and [RN169i §3](renewal169i.md) for convergence.

## 1. Estimate

For $0<\beta<\infty$, $b=\log(1+\beta)$, $h=1,\sqrt2$, write $A_h(n)$ for the one-step log norm per spectator site at circumference $n$ less $n f_h$. Then
$$
 \boxed{\begin{aligned}
   0.2151298712&<p<0.2151298713,\quad a=1-p,\\
   0&\le A_h(n)\le C b n^{-p} \qquad(n\ge4),\\
   \lim_{m\to\infty}\frac{m A_h(2m)}{(hm)^a}
     &=\Gamma_h\in[0,Cb].
 \end{aligned}}                                                     \tag{1}
$$
The upper is uniform over the two spectator periods at least four. The limit is at fixed spectators, or separately with both spectators taken to infinity before $m$. Neither uniform convergence nor equality of these two limits is asserted. The two frames are allowed different coefficients. The common coefficient at the earlier power in MT (1) is zero.

At spatial limit first the axial conclusion is
$$
 0\le a_\beta(n)=\lim_{s\to\infty}s^{-3}\log\operatorname{Tr}
       [(T_s/\|T_s\|)^n]\le C b n^{-p},\qquad
 \lim_{n\to\infty} n^p a_\beta(n)=2^p\Gamma_1.                        \tag{2}
$$
Here $T_s$ includes the full gauge projection and both tangential half weights. A massless law proportional to $n^{-3}$ passes this bound. No positive physical exponential follows.

## 2. The integer scales

Use $K=1$, $b'=b$, or admit $K\ge1$, $b'\ge b$ on the additional inputs [IH168i (3)](heat168i.md) and $A_h(n)\le C b'/K$ at $n\ge\max(4,K)$. Suppress $h$ within this section. Put
$$
 F(z)=(K/h) A(2\max(4,\lceil K\rceil,\lfloor Kz/h\rfloor)),\quad z>0 .
$$
By [PA169i §2](paired169i.md), $F$ is decreasing, $0\le F\le Cb'$, $Q(m)\le Cb'(1+hm/K)$ and $P(m,m)\le2\int_0^{hm/K} F(x)\,dx+Cb'$. In addition $A$ is convex on the integers, by Hölder on the trace powers in PS §1 and passage to their pointwise log limit. For $k\ge l\ge 2K+8$, comparison with the secant starting at $\lfloor l/2\rfloor$ gives
$$
 0\le A(2l)-A(2k)\le C (b'/K)(k-l)/l .
$$

For $2/5\le u\le1$ let $c=2/(1+u)$, $d=cu$. With $u$ in the interior and $z$ sufficiently large use
$$
 y=Kz/h,\quad R=\lfloor(\log_2 z)/2\rfloor,\quad
 w=2^R\lfloor(cy-2)/2^R\rfloor,\quad r=\lfloor dy\rfloor,\quad
 m_j=w/2^j,\quad t_j=c/2^j .
$$
Then $w+r\le2\lfloor y\rfloor$, $w\ge r\ge4$. MT (3) and PS (3) give
$$
 12w A(w+r)\le 2Q(w)+(6w-r)A(2r)+P(r,r)+Cb.
$$
Use SM (1) $R$ times, shortening each doubled rectangle by PS (3). The result is
$$
  2Q(w)\le \sum_{j=1}^R [m_j A(2m_j)+P(m_j,m_j)]+O(b'\sqrt z).        \tag{3}
$$
The terminal $Q$ costs $O(b'\sqrt z)$ and there are $O(1+R)$ pin costs. For every term $m_j\ge c_0 K\sqrt z$ with absolute $c_0>0$, and $0\le t_j y-m_j\le(2+2^R)/2^j$. Thus the secant estimate gives
$$
   m_j A(2m_j)\le t_j z F(t_j z)+O\big((b'/K)(2+2^R)/2^j\big).
$$
This step matters because replacing the smaller integer argument by the larger one using only monotonicity would reverse the bound. The integrated terms can simply be extended upwards. Use $A(w+r)\ge (h/K) F(z)$ and $A(2r)=(h/K)F(dz)$ and pay $O(b'\sqrt z)$ for the coefficients before dividing by $z$. Extending the nonnegative sum,
$$
 \begin{aligned}
 12c F(z)\le{}&(6c-d)F(dz)+2\int_0^d F(vz)\,dv\\
 &+\sum_{j\ge1}\left[t_j F(t_j z)+2\int_0^{t_j} F(vz)\,dv\right]
                    +O(b'z^{-1/2}) .
 \end{aligned}                                                       \tag{4}
$$
The new sum starts at **half** the square side and includes a point mass at each dyadic length. There is no turn to the other frame.

## 3. Fixing the exponent

Define $a,u$ in the stated brackets by
$$
 \begin{gathered}
 D_a(v)=(6-v+2v/a)v^{a-1}+(1+2/a)/(2^a-1)-12[2/(1+v)]^{1-a},\\
 D_a(u)=\min_{0<v\le1}D_a(v)=0,\qquad 0.45818585<u<0.45818587 .
 \end{gathered}                                                       \tag{5}
$$
Indeed $v^{1+p}D'_a(v)=(2-a)v-6p+6p(2v/(1+v))^{1+p}$ increases strictly in $v$. In the narrow interval it decreases in $p$, since $v-6+6x^{1+p}(1+p\log x)<0$ for $x=2v/(1+v)$ there. At both $a$ endpoints its signs are negative and positive at the respective ends of the $v$ interval, with magnitude below $10^{-5}$. The unscaled slope there is bounded by $7\cdot10^{-5}$. At $a=0.7848701287$ the minimum is positive and at $a=0.7848701288$ negative by midpoint evaluation allowing for that slope. [Rational enclosures](checks170i/side.py) use the odd series for the logarithm with geometric tail, outward rounding of the exponent and the degree 22 exponential with upper remainder $3/23!$.

Multiplying (4) by $z^p/(12c)$ weights the averaging measure by $v^{-p}/(12c)$. Its total mass is
$$
 \frac{(6c-d)d^{-p}+2d^a/a+(1+2/a)c^a/(2^a-1)}{12c}
     = 1+\frac{D_a(u)}{12c^{1-a}}=1 .                                 \tag{6}
$$
At every fixed aspect in $[2/5,1]$ this mass strictly decreases with $a$, since all length fractions are at most one and there is positive mass strictly below one. Compact minimization gives continuity and strict decrease for its minimum. This proves existence and uniqueness in the bracket, with the derivative test giving the global minimum in (5). Optimality here refers just to (4).

## 4. From the averaging inequality to all periods

Let $\mu$ be the image of the weighted law by $v\mapsto-\log v$. Its first moment is finite and positive by geometric summability. For $G(t)=e^{pt}F(e^t)$ write $E=G-\mu*G$. At the upper end (4) bounds $E_+$ by $Cb'e^{(p-1/2)t}$ and at the lower end $G(t)\le Cb'e^{pt}$. Integrating up to $T$ as in RN (5) gives
$$
 0\le\int_{-\infty}^T E(t)\,dt=\int\mu(ds)\int_{T-s}^T G(t)\,dt\le Cb'.
$$
Thus $\|E\|_1\le Cb'$ and $G\le Cb'$ by $\mu[1,\infty)>0$ and monotonicity of $F$ on the last unit interval in log time.

For convergence the countably many atoms cause no lattice exception. Conditional on a continuous draw the lag is a nonnegative shift plus an independent exponential of rate $a$. In $k$ draws the number of continuous terms grows to infinity in probability by the binomial law. Conditional on their count $l\ge2$ and all shifts, including the discrete lags, the sum is a translate of a gamma density whose derivative has first norm $O(l^{-1/2})$ by the maximum-density calculation in RN §3. For the other counts bound the first-norm distance of translates by two. Hence any fixed translate of $\mu^{*k}$ differs by $o(1)$ in first norm. As in RN §3 each fixed forward local mean of $G$ is asymptotically invariant under translations, by iterating $G=\mu*G+E$ first a fixed number of times and using integrability of $E$. Averaging the last display and using the finite first moment shows that this mean tends to $\int E/\int s\,\mu(ds)$. The decreasing $F$ squeezes $G$ between forward and backward means with factors $e^{\mp p\delta}$ for window $\delta$. Let $\delta$ go to zero.

Evaluate at $z=hm/K$ and use monotonicity between even periods. The delayed upper is $Cb' K^{p-1} n^{-p}$ for $n\ge\max(4,K)$, including the start by the plateau. For $K=1$ this proves (1). At fixed period the spectator limits of PS are those in RN §3. Pass first in (4) by domination using $0\le F\le Cb'$ and $\sum t_j<\infty$ before applying the same convergence proof. This gives the second order of limits and (2). The even periodic cube bound is $Cb\min(s,n)^{-p}$ for $s,n\ge4$, by the rectangle sum of IH §5. With the additional short-period estimates there, $a_\beta(n)\le C_\eta[n^{-3}+(1+\beta)^{-3a/2+\eta}n^{-p}]$ for every $\eta>0$, using $K=\lfloor\beta^{1/2-e}\rfloor^3$, $b'=b\log(2K)$, $0<e<1/12$ and $3ea<\eta$ as there.

Pending independent verification of MT (3), SM (1), integer rounding, the law and both limit orders.
