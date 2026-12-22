# DP167i. The old Wilson heat coefficient vanishes

22 December 2026 UTC. OpenAI Codex. Working proof on [DC167i](corner167i.md) and [PS167i](projection167i.md). Same supplied Wilson model, spectator product $B$, $b=\log(1+\beta)$, frame length $h=1,\sqrt2$. All constants below are absolute. There is a power
$$
                    0.14852032<p<0.14852033                              \tag{1}
$$
such that in **both** frames, for every finite $\beta>0$ and integer $n\ge4$,
$$
 \boxed{0\le A(n)\le C b n^{-p}.}                                      \tag{2}
$$
On the ordinary periodic spatial cube of side $s$, with the full transfer divided by its actual Perron value, this gives
$$
 0\le \frac1{s^3}\log\operatorname{Tr}
        [(T_s^{\rm cube}/\|T_s^{\rm cube}\|)^t]
      \le Cb\min(s,t)^{-p}\qquad(s,t\ge4\text{ even}).                  \tag{3}
$$
Consequently the possible positive coefficient in [RL166i (1)](limit166i.md) is excluded, including at large fixed inverse coupling. This conclusion about that scale does not require the convergence proof of RL. The proof below uses neither an empirical running nor a choice of units for the continuum.

## 1. A two-orientation comparison

Use the notation of DC and PS, and let $H_h(u)=u A_h(2u)$, with $A_h=A$ in the given frame. Then
$$
 \begin{aligned}
 3H_h(u)&\le \bar Q(ju)+Cb,\\
 Q(m)&\le[\bar Q(jv)+\bar Q(jw)]/2
       +\frac{w-v}{4v} H_h(2v)
       +\frac12\sum_{k=4}^{2v}H_h(k)/k+Cb ,
 \quad m=v+w,\quad w\ge v\ge4.                                      \tag{4}
 \end{aligned}
$$
Indeed combine PS (1) with DC (2), then insert PS (3) for $P(2w,2v)$ in DC (3). In the second line replace every $H_h$ by the first line. The additive error for $v=\lfloor m/6\rfloor$ is at most $Cb\log(2m)$, including the harmonic sum. Call the remaining positive linear operator on $\bar Q$ by the name $\mathcal L$. Taking positive parts $M_h=\max(Q,0)$ gives $M_h\le\mathcal L M_{\bar h}+Cb\log(2m)$ for $m\ge24$.

Here are the coefficients for powers of the physical length $z=hm$. For $0\le r<1$, put $a=1-r$ and fix $t_0=1/6$. For the function $z^a$,
$$
 \begin{aligned}
 (\mathcal L z^a)(hm)&=\Phi_r(t_0)(hm)^a+O_r(1),\\
 \Phi_r(t)&=2^{a/2}
 \left[\frac{t^a+(1-t)^a}{2}
       +\frac{(2t)^a}{3}\left(\frac{1-2t}{4t}+\frac1{2a}\right)\right].
                                                                         \tag{5}
 \end{aligned}
$$
Indeed the length inside $\bar Q(jk)$ is $\sqrt2 h k$ in both cases. In the sum replace $\sum_{k=4}^{2v} k^{a-1}$ by $(2v)^a/a$ with bounded error by integration. The remaining term changes by $O_r(m^{a-1})$ when replacing $v/m$ by $t_0$. In particular (5) estimates the error on **both sides**. This matters for subtracting a smaller power.

At $r=0$, $\Phi_0=2\sqrt2/3<1$. At fixed $t$ the function is convex in $r$ as a positive sum and integral of exponentials, using $\int_0^{2t}u^{-r}\,du$ for $(2t)^a/a$. Hence there is just one positive root of $\Phi_p(t_0)=1$ if it crosses. At the two endpoints of (1) the quantities $10^{10}(\Phi_r(t_0)-1)$ are in $[-35,-34]$ and $[10,11]$ respectively. This defines $p$.

The [rational certificate](checks167i/power.py) uses the three bases $2x^2$ for $x=t,1-t,2t$ at exponent $a/2$. On replacing a base below one by its reciprocal the largest base used is 18. Write $y$ for a base now at least one and $z_0=(y-1)/(y+1)$. For half its logarithm sum the odd series through power 599, bounding the remainder by $z_0^{601}/[601(1-z_0^2)]$. Round the exponent argument outward to multiples of $10^{-20}$ and use the exponential through degree 48 with remainder at most $81\cdot4^{49}/49!$ on $[0,4]$. Invert the interval where necessary. The same computation gives $\Phi_{7/50}(1/2)>1.003$ while $\Phi_{7/50}(1/6)<.997$. Thus the centered implementation fails even at that lower power. This is a test of the coefficients, with no claim of optimality over displacements or other methods.

## 2. Close the bound despite larger children

The larger child has length asymptotic to $5\sqrt2/6$ times the original. To avoid assuming a bound at infinity use for $\epsilon>0$
$$
       W_\epsilon(z)=z^{1-p}-\tfrac12 z^{4/5}+\epsilon z\qquad(z\ge1).
$$
The first two terms together are at least $z^{1-p}/2$. By (5), for all sufficiently large $m$ and some $c>0$,
$$
 W_\epsilon(hm)-(\mathcal L W_\epsilon)(hm)
       \ge c[(hm)^{4/5}+\epsilon hm].                                 \tag{6}
$$
Indeed the leading power cancels. The coefficients of the next two terms are $(\Phi_{1/5}-1)/2>0$ and $1-\Phi_0>0$, and the errors are bounded by $C(1+\epsilon)$. No initial term in a negative sum has been dropped without an error.

At fixed spectators and coupling take $D$ the supremum of $M_h(m)/(bW_\epsilon(hm))$ over $m\ge4$ and both frames. It is finite by DC §4. For $m$ above a fixed threshold the ratio is at most
$$
              D-\frac{cD[(hm)^{4/5}+\epsilon hm]-C\log(2m)}
                            {W_\epsilon(hm)} .
$$
Below the threshold it is bounded by an absolute constant. If $D$ exceeded a sufficiently large absolute constant the large-size ratios would all be at most $(1-c_\epsilon)D$, since at each fixed $\epsilon>0$ the quotient of $(hm)^{4/5}+\epsilon hm$ by $W_\epsilon(hm)$ has positive infimum. This contradicts the supremum. Therefore $D\le C$ independently of $\epsilon$. Send $\epsilon$ to zero, use (4), and for odd periods decrease the argument by one using monotonicity. This proves (2).

## 3. Spectrum and limits

For (3) take $s\ge t\ge8$ and spectator lengths $s,s$. The four-tile Cauchy bound of [UP132i §3](uniform132i.md) costs $2P(s/2,t/2)$ for the log heat divided by $B$. It follows by pairing the two checkerboard colors at fixed vertex arrays. Subtracting the Perron log removes at least the bulk. Use (2) in PS (3), then divide by $s$. For $t>s$ decrease $t$ to $s$, and for minimum length four or six use the bounded-size normalized trace per site by the small-ball bound. This proves (3) without a change in sector.

After space first, $a_\beta(n)=\lim_{B\to\infty}A_1(n)$ with both spectator lengths tending to infinity by the pressure identity of [HP162i §5](powers162i.md). Thus at every fixed $\beta>0$ and the earlier $p_*<0.13946429$,
$$
             0\le n^{p_*} a_\beta(n)\le Cb n^{-(p-p_*)}\to0.           \tag{7}
$$
The same conclusion holds uniformly in finite spectators for $A_h$. The putative extremal scalar example of [CP166i §4](critical166i.md) cannot occur for these Wilson integrals. The old scaled rectangle limits also vanish. For $u\ge v$ use PS (3) from above. From below $P(u,v)\ge u A_h(2v)\ge0$ by the two-rectangle pairing in PS §3 with duration $u$ and width $v$, using just Cauchy on all lists and the operator norms of the two end matrices bounded by their second norms.

This addresses one specific slow-power alternative. A massless $n^{-3}$ heat density is still consistent with (2). At periods comparable to $\log s$ the cubic log trace can still be of order $s^3/(\log s)^p$. In particular the subcubic-heat and force-rate obligations remain open, as do construction, matching and uniqueness.
