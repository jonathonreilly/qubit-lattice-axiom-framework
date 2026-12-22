# AS169i. Optimize the narrow arc and sum the angular costs

22 December 2026 UTC. OpenAI Codex. Working argument on [US169i (1)](unequal169i.md), [TC169i (1)](third169i.md), [PS167i §§1–3](projection167i.md) and the limit argument in [PA169i §§2–3](paired169i.md). This replaces the equal cut in PA. No axial short-period input is needed for the first result.

## 1. Bounds and choice of cut

In both Wilson frames, with probability Haar and fixed $0<\beta<\infty$, set $b=\log(1+\beta)$. There is an exponent with
$$
 \boxed{\begin{gathered}
 0.201807605<p<0.201807606,\qquad a=1-p,\\
 0\le A_h(n)\le Cb n^{-p}\quad(n\ge4),\qquad
 \lim_{m\to\infty}\frac{m A_h(2m)}{(hm)^a}=\Gamma\in[0,Cb] .
 \end{gathered}}                                                     \tag{1}
$$
The bound is uniform over spectator periods at least four. The coefficient is common to the two frames at fixed spectator periods, and separately after taking both spectators to infinity first. The two orders may give different coefficients. There is no assertion of a uniform convergence rate. In particular the coefficient in PA (1) is zero.

For the aspect $u=r/w$ in US write $c=2/(1+u)$, $d=2u/(1+u)$ and $g=2^{a/2}$. Choose $a$ and $u$ by
$$
 \begin{aligned}
 0=\min_{0<v\le1}D_a(v)=D_a(u),\qquad
 D_a(v)&=(9-v+2v/a)v^{a-1}+\frac{2}{a(g-1)}
                                       -18[2/(1+v)]^{1-a},\\
 0.5336887&<u<0.5336889 .
 \end{aligned}                                                       \tag{2}
$$
In fact $v^{1+p}D'_a(v)=(2-a)v-9p+18p\,2^p(v/(1+v))^{1+p}$ is strictly increasing. [The rational certificate](checks169i/arcscale.py) brackets its zero at both endpoints in $a$ using the displayed $u$ interval. At $a=0.798192394$ the minimum is positive, at $a=0.798192395$ it is negative. The certificate uses the value at the midpoint with a derivative allowance on that interval. The odd power series for the logarithm has a geometric remainder and the exponential is bounded by its degree 18 sum and $3/19!$ additional error for arguments in $[0,1]$.

For uniqueness restrict first to $1/2\le v\le1$. Adding one to $D_a(v)/(18[2/(1+v)]^{1-a})$ gives the mass in (4) below, strictly decreasing in $a$ at each $v$ because the averaging measure has positive mass strictly below one and none above one (at $v=1$ the atom is at one). Its minimum on this compact interval is continuous and strictly decreasing. Thus there is exactly one zero of the minimum excess there. Throughout the bracket in $a$ the signs of the scaled derivative at the two endpoints in $v$ near $0.5336888$ persist. For example its expression above is decreasing in $p$ there, since with $x=2v/(1+v)<1$ its derivative in $p$ is $v-9+9x^{1+p}(1+p\log x)<0$. Thus the minimizing $u$ is interior and the derivative test extends the minimum to all $0<v\le1$. This optimizes the displayed comparison for a square opposite a narrower rectangle. It gives no optimality assertion for Wilson heat.

## 2. All active lengths in the average are smaller

Take $K=1$, $b'=b$, or allow the delayed start of PA §2 on [IH168i (3)](heat168i.md) and its plateau. Use PA's decreasing functions $F_h(z)=(K/h)A_h(2\max(4,\lceil K\rceil,\lfloor Kz/h\rfloor))$. For large $z$ put
$$
 y=Kz/h,\quad R=\lfloor(\log_2 z)/2\rfloor,\quad
 w=2^R\lfloor(cy-2)/2^R\rfloor,\qquad r=\lfloor dy\rfloor .
$$
Then $w+r\le2\lfloor y\rfloor$, $w\ge r\ge4$ and $cy-w=O(\sqrt z)$. Use US (1) and $P_h(w,r)\le(w-r) A_h(2r)+2\sum_{k=4}^r A_h(2k)+Cb$. By monotonicity, $A_h(w+r)\ge(h/K)F_h(z)$ and $A_h(2r)=(h/K)F_h(dz)$. The plateau absorbs the rounding error of $w$ on the left and of $9w-r$ on the right.

Unwind $6L_w$ with TC for $2R$ backwards turns as in PA (2). The $P$ costs now start at turn **one**, the initial $L$ costs at most $Cb'\sqrt z$, and the accumulated errors are $O(b'(1+R))$. Thus with $h_j$ alternating from $h_0=h$,
$$
 \begin{aligned}
 18c F_h(z)\le{}&(9c-d)F_h(dz)+2\int_0^d F_h(vz)\,dv\\
 &+2\sum_{j\ge1}\int_0^{c2^{-j/2}} F_{h_j}(vz)\,dv+O(b'z^{-1/2}).
 \end{aligned}                                                       \tag{3}
$$
Both $d<1$ and $c/\sqrt2<1$. There is no evaluation at a future length, despite the larger square.

## 3. Endpoint and limits

Set $G_h(t)=e^{pt}F_h(e^t)$ and send $v$ to $-\log v$ in (3) with weight $v^{-p}/(18c)$. The first term becomes an atom in the same frame, the next and the sum are positive measures with densities. The total mass is
$$
   \frac{(9c-d)d^{-p}+2d^a/a+2c^a/[a(g-1)]}{18c}
              =1+\frac{D_a(u)}{18c^{1-a}}=1 .                         \tag{4}
$$
The lag law $\mu$ has positive finite mean by geometric summability. Its continuous part is a mixture of shifts of an exponential of rate $a$. The sum and difference proof of PA §3 applies with the following details.

* The positive part of each defect is integrable with integral at most $Cb'$ by $a>1/2$ and the initial bound. Integrating the summed defect as in [RN169i (5)](renewal169i.md) bounds both first norms and the sum of the $G_h$ by $Cb'$. For translation smoothing of $\mu^{*k}$, condition on the count of continuous draws. This binomial count tends to infinity in probability, and conditional on the count and shifts the smoothing summand is gamma with that shape and rate $a$. Use the trivial distance bound two for counts below two and the derivative bound in RN §3 otherwise. Thus local means of the sum converge as there.
* The signed measure acting on the difference still has total variation below one. For example the $j=1$ density overlaps the integral up to $d$ with opposite sign. The atom has positive sign. The local means of the difference therefore tend to zero by iteration. The monotone squeeze gives the common limit. Fixed-period spectator limits can be taken directly in (3) by geometric domination, as in PA.

This proves (1) and the delayed bound $Cb' K^{p-1} n^{-p}$ for $n\ge\max(4,K)$. Following [IH §5](heat168i.md), for the periodic spatial cube of even side $s\ge4$ at even $n\ge4$ the full Perron-normalized log trace per spatial site is at most $Cb\min(s,n)^{-p}$. With the additional short-period inputs there, after space first,
$$
    a_\beta(n)\le C_\eta[n^{-3}+(1+\beta)^{-3a/2+\eta} n^{-p}]
                                           \qquad(\eta>0).            \tag{5}
$$
Indeed the cube uses the rectangle sum with (1), and (5) uses $K=\lfloor\beta^{1/2-e}\rfloor^3$, $b'=b\log(2K)$ with $0<e<1/12$ and $3ea<\eta$. The integrated mean on $[0,\alpha n]$ in [FR62 (7)](force62.md) has spatial limsup at most $2a_\beta(n)/(3\alpha n)$ at even periods. All these uppers permit a massless $n^{-3}$ law for the density.

## 4. Saturation and the signed tests

At fixed coupling in either order in (1), with simultaneous fixed-size spectator clusters for the auxiliary costs as in PA, one has
$$
 \boxed{\quad
 \lim_{m\to\infty}\frac{P_h(m,m)}{(hm)^a}
 =\lim_{m\to\infty}\frac{\bar P_m}{(hm)^a}=\frac{2\Gamma}{a}.
 \quad}                                                              \tag{6}
$$
Indeed take $K=1$ and $z=hm$ in (3). After multiplication by $z^p$ both sides tend to the same limit by (1), (4) and dominated convergence. All upper replacements have nonnegative slack up to the stated vanishing allowances. In particular $P_h(w,r)$ must reach the upper $(w-r) A_h(2r)+2\sum_{k=4}^r A_h(2k)+Cb$ to within $o(z^a)$. The shortening step $P_h(w,r)\le(w-r) A_h(2r)+P_h(r,r)$ forces (6) at $r=\lfloor dm\rfloor$, which visits every large integer. Use the fixed-coupling pin comparison of PA §4 for the second equality. This argument includes $\Gamma=0$.

Consequently the two bounds in [PA (4)](paired169i.md) hold with this $a,g,\Gamma$ by the same two-tile argument and [OP169i (2)](opposite169i.md). In particular if $\Gamma>0$, the signed difference divided by $(hm)^a$ has liminf at least $(2-g^3/(2a))\Gamma>\Gamma/2$. At $\Gamma=0$ this reasoning gives no positive lower for the signed difference. The independent lower on the opposite-pair loss $J_m$ still holds. Neither result settles the late physical exponential, continuum matching or uniqueness.
