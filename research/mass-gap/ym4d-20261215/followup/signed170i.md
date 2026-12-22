# SC170i. Both signed differences on the actual square

22 December 2026 UTC. OpenAI Codex. Working argument at fixed $\beta>0$ on [SH170i (1)](heat170i.md). Use [DC167i](corner167i.md), [PS167i §1](projection167i.md), [OP169i (2)](opposite169i.md) and [SD167i](difference167i.md) for the ordinary Wilson quantities. In either frame put $x=hm$, $g=2^{a/2}$ and $\Gamma=\Gamma_h$. Take fixed spectator periods or take the spectator limit first, retaining a common pointwise cluster for any auxiliary costs. The latter exists by bounded incidence at each fixed size after matching all marks. Constants below use frame area for bulk subtraction and Euclidean side for the power.

## 1. Every rectangle of bounded aspect

Put $q=(1+2/a)/(2(2^a-1))$. Then
$$
 \boxed{\begin{aligned}
      Q_h(m)/x^a&\to q\Gamma,\qquad
      P_h(w,m)/x^a\to(\tau-1+2/a)\Gamma
                           &&(w/m\to\tau\ge1,\ \tau<\infty),\\
      \bar P_m/x^a&\to2\Gamma/a,\qquad
      3g\Gamma/4\le \Gamma_{\bar h}\le4\Gamma/(3g).
 \end{aligned}}                                                       \tag{1}
$$
Here $\bar P$ is the pin-averaged cost in OP, distinct from the change of frame $\bar h$.

For the upper on $P$ use PS (3) and SH, summing the asymptotic by an integral. This gives $Cb x^a$ at bounded aspects for $b=\log(1+\beta)$. For the upper on $Q$ use [SM170i (1)](side170i.md) with nearest halves $v,w$ of $m$. The two descendants have weights $1/2$ each. Their sides are at most $0.6m$ above a fixed initial range and the added charge is $O(bx^a)$. This first gives $Q\le Cb x^a$ by iteration. For its normalized limsup $M$ the same comparison now gives
$$
            M\le 2^{-a}M+2^{-a}(1+2/a)\Gamma/2.
$$
In particular $M\le q\Gamma$. For a finite lower one can use [MT169i (3)](moment169i.md) with equal widths and the established upper on $P$.

Now in MT (3) take **every** integer $w$ and $r=\lfloor uw\rfloor$ at the optimizer of SH (5). After division by $(hw)^a$ the left tends to $12[2/(1+u)]^p\Gamma$. The three right limsup bounds are $2q\Gamma$, $(1-u+2u/a)u^{-p}\Gamma$, and $5u^{-p}\Gamma$. They sum to that exact limit. Thus each bound is attained to little-oh on this scale, including $Q(w)$ and $P(w,r)$. Shortening the latter to any intermediate integer down to $r$ costs the length removed times $A_h(2r)$, by the argument of PS (3). This forces the stated linear profile throughout $1\le\tau\le1/u$ since the sequence $r$ visits every large integer. If a length exceeds the particular $w$ by $o(r)$ at the upper endpoint, use the extension below. At ratio one lengths below $m$ are covered by exchange.

For longer rectangles $l\mapsto P_h(l,r)$ is convex on integers $l\ge4$ at fixed $r$. Indeed use the cap measures in PS §1 at both ends of the circumference $2r$ cylinder. By Cauchy for its positive middle power the supremum over the two independently prescribed ends is the supremum over equal end data. Reflection reverses the longitudinal links, leaving the transverse data in common coordinates. Integrating a first layer gives the same vector at either end for each length, paired through $T_{2r}^{l-2}$. Log convexity follows by the positive spectral measure and survives bulk subtraction, supremum and fixed-size limits. Thus a secant from $r$ to any fixed intermediate ratio strictly between one and $1/u$ extends as a lower slope beyond it. In the limit this agrees with the PS upper slope, proving (1) for all remaining aspects.

Changing any of the four prescriptions in the positive squared integral costs at most $C\beta$ in log per spectator site, as in [RN169i §4](renewal169i.md), giving the pin average. Finally [AT168i (1)](angular168i.md) gives $Q_{\bar h}(jm)\le4Q_h(m)/3+Cb$ with $j=1,2$ in the two frames. Use the $Q$ limit in both directions and $\bar h j=\sqrt2 h$. In particular the two coefficients vanish together.

## 2. The size of the cancellation

Write $\Delta_m$ for the log excess per spectator site on the periodic square at periods $2m,2m$. Let $J_m=2\bar P_m-\Delta_m$ be the opposite-pair loss, and put
$$
   U_m=2\bar P_m-\bar P_{2m}/2,\quad L_m=J_m-J_{2m}/4,\quad
   S_m=\Delta_m-\Delta_{2m}/4=U_m-L_m.
$$
The last quantity is $4V_m$ in the tilted frame of SD. No absolute value has replaced the subtraction. With $r_0=2^a$ one has
$$
 \begin{aligned}
 U_m/x^a &\to [(4-r_0)/a]\Gamma ,\\
 \liminf L_m/x^a&\ge [(4/3-r_0)/a+r_0/2]\Gamma ,\\
 \liminf S_m/x^a&\ge [3/2-(r_0-1)/a]\Gamma .
 \end{aligned}                                                       \tag{2}
$$
Indeed RN (8) and (1) give lower and upper limiting bounds $2\Gamma$ and $8\Gamma/(3a)$ on $\Delta_m/x^a$. Thus $J_m/x^a$ has lower and upper bounds $4\Gamma/(3a)$ and $(4/a-2)\Gamma$, giving the second line. For the last line keep the two pressures in the **same frame**. Increasing a period by one at other length $l$ raises the bulk-subtracted log per spectator site by at most $A_h(l)$ by positivity of the transfer. Increase the sides alternately to obtain
$$
  \Delta_{2m}-\Delta_m\le
       \sum_{l=2m}^{4m-1}(A_h(l)+A_h(l+1)).
$$
The right side divided by $x^a$ tends to $4(r_0-1)\Gamma/a$ by SH. Substitute in $S_m=3\Delta_m/4-(\Delta_{2m}-\Delta_m)/4$.

If $\Gamma>0$, then eventually
$$
             \frac{19}{100}< S_m/U_m <\frac78 .                       \tag{3}
$$
For example $1.721<r_0<1.724$ by $1.721^{125}<2^{98}$ and $1.724^{200}>2^{157}$ with $0.784<a<0.785$. The two lower ratios for $S_m,L_m$ in (2) exceed $0.19,1/8$ respectively by substitution. Hence cancellation to a smaller order is impossible in this case. For $\Gamma=0$ all three are $o(x^a)$ and (3) is not inferred. The positive floor of OP for $J_m$ at each size supplies no such lower on $L_m$ in this case.

## 3. Original force comparison

After space first put $C_\beta=2^p\Gamma_1$. In the notation of [FR62 (7)](force62.md) and [CI62 (3)](circle62.md), at fixed $\alpha>0$ for the noise window $[0,\alpha n]$, the respective averages $J_{s,n}$ and $J^\circ_{s,n}$ satisfy
$$
 \lim_{n\to\infty}n^{1+p}\limsup_{s\to\infty} J_{s,n}
  =4\lim_{n\to\infty}n^{1+p}\limsup_{s\to\infty} J^\circ_{s,n}
  =\frac{(2-2^{-p}) C_\beta}{3\alpha}.                                \tag{4}
$$
Use even sizes. Both spatial liminfs give the same answers. This follows by the exact weighted full integrals $[2a_\beta(n)-a_\beta(2n)]/3$ and one quarter of that value, respectively, and the exponential noise tails there for $\beta\ge2$. For smaller positive coupling the FR tail is still available. In CI each observed link score is also the posterior average of the log derivative of that link's heat kernel, uniformly $O(e^{-3t})$ for large $t$ by the sphere expansion of FR §2. The resulting $O(e^{-6t})$ squared difference suffices. The two display laws differ. Formula (4) keeps each on its specified law. The force averages have no relation of equality to the loss denoted $J_m$ above.

In particular a positive coefficient after space first would refute a positive exponential rate in FR at that coupling. Whether it is positive remains open. Even vanishing of the coefficient allows $n^{-3}$ heat. No conclusion on the continuum spectrum or the vacuum. Checks of convexity, both orderings of pins and the signed constants are pending.
