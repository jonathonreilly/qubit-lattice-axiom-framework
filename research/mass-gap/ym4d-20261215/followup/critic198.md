# CI198. The order of the conditional information on a Wilson circle

26 December 2026 UTC. Working deduction for the ordinary isotropic four-dimensional SU(2) Wilson integral with probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. The lower uses [EX197 (1)](exterior197.md) and the fixed magnetic signal in [MW197 (3)](maxwell197.md), including the chart and transport inputs there. The upper uses [SQ160i §5](pressure160i.md). There is no identification with an interacting continuum construction.

## 1. Statement

Use even periods $s\ge H$ on $(H,s,s,s)$, full spatial rows $X_i$ and the normalized kernels $K_l$, $G_l=\log\operatorname{Tr}K_l$, $W_*$ of [RR197 (2)](ratio197.md). Thus both spatial half weights and temporal link integration enter the transfer, with its own Perron value removed and stationary row measure $\pi$ used in kernel composition. Write $B=H-r-t$, $r,t,B\ge1$. For fixed $\epsilon>0$, take any sequence with
$$
     t\to\infty,\qquad 2t\le H,\qquad
     t^{2+\epsilon}\le\beta,\qquad \beta^{1/5}=o(t).
$$
Then, in nats,
$$
 \boxed{\displaystyle
 Q_r(t)=I(X_r;X_{r+t}\mid X_0)\asymp
       \min\{1,r/t,B/t\}\,(s/t)^3 .}                              \tag{1}
$$
Here the ratio stays bounded above and away from zero. The lower is nonquantitative. In particular on the half-period geometry $r+t=H/2$,
$$
         Q_r(t)\asymp W_*\asymp G_{2t}-G_H
            \asymp \min\{1,r/t\}(s/t)^3 .                         \tag{2}
$$
The pin can be just one lattice step from $X_r$. For $r+t\le H/2$ with $r/t$ bounded below, $Q_r(t)$, $W_*$ and $G_{2t}+G_{2B}-2G_H$ all have order $(s/t)^3$. The upper for $W_*$ with $r/t\to0$ in (2) uses the exact half-period placement.

## 2. A finite reduction

Put $c(l)=E\log K_l(X_0,X_l)$ for $1\le l\le H$ on the same circle, including $X_H=X_0$. As in [PI147i §2](pin147i.md) and [IP191 §1](offset191.md), $c$ decreases. Indeed the prefix of length $u<H$ against the stationary path started from the actual row marginal has likelihood $K_{H-u}(X_u,X_0)/K_H(X_0,X_0)$. Its relative entropy $c(H-u)-c(H)$ increases with $u$ by projection. By the three-row likelihood,
$$
       Q_r(t)=c(t)-c(t+r)+c(H)-c(H-r).                              \tag{3}
$$
All log integrals are finite by strict positivity and continuity at finite cutoff. The function $c$ is discretely convex. Given $X_0$, the interior rows form a Markov bridge, hence $Q_1(t)$ decreases with $t$ by data processing, including the zero at $t=H-1$. Equation (3) now says $c(t)-c(t+1)$ decreases. For fixed $t$, (3) is therefore concave in $r$, symmetric under $r\leftrightarrow B$, and zero at both ends $0,H-t$. In particular it increases up to the midpoint. Set $a=\min(r,B)$ and $R=\lfloor t/2\rfloor$. Since $R\le (H-t)/2$,
$$
           Q_r(t)\ge \min\{1,a/R\}\,Q_R(t)                         \tag{4}
$$
for $t\ge2$. Neither a period change nor summation of unconditional informations is involved.

For $1\le l\le H/2$, the divergence of the row pair against the comparison density $K_l^2/e^{G_{2l}}$ relative to $\pi^2$ gives
$$
          c(l)-c(H-l)\le G_{2l}-G_H.
$$
Indeed the actual density is $K_l K_{H-l}/e^{G_H}$. If $a\le t$, convexity and monotonicity with $l=R$ give
$$
 Q_r(t)\le c(t)-c(t+a)\le\frac{a}{t-l}\,[c(l)-c(t)]
       \le\frac{a}{t-l}(G_{2l}-G_H).
$$
If $a\ge t$ then $a+t\le H-t$ and $Q_r(t)\le G_{2t}-G_H$.

For both $v=2R,2t$ we have $G_v-G_H=O((s/t)^3)$. Write $J=\log\beta$, $M_0=\lceil 2tJ^3\rceil$. For $s<M_0$, [WS158i (2)](spectrum158i.md) with SQ160i §5 applies to both lengths. Indeed $\beta\ge s^{2+\epsilon/2}$ eventually and the aspects are at most a fixed log power. The common $3J/2+\log J+\log C_*$ cancels. The remaining $\tfrac92\log(H/v)+6[F_s(v)-F_s(H)]+o(1)$ has the stated bound by $\omega_s(p)\ge c|p|/s$ and the exponential shell sum. For $s\ge M_0$, use [AX158i (6)](extend158i.md) as extended in SQ160i §5 at the eight and sixteen corners with $M_0,2M_0$. The same $\kappa/\beta$ correction cancels, $\beta\ge(2M_0)^{2+\epsilon/2}$ eventually, and $G_v\le C s^3(v^{-3}+J/M_0^3)$. Drop $G_H\ge0$ here only. This proves the upper of (1).

## 3. A shorter reflection gap with a squared return

Use the first $R$ steps and signs $S_i$ from any finite ordered list of invariant marks $|F_i|\le1$ there, with fresh independent coins given the field. Let
$$
 p_i=E[S_i\mid X_0,S_{<i}],\qquad
 P_i=E[p_i\mid\text{field}],\qquad D_i=F_i-P_i,
 \qquad q_i=E[S_i\mid X_0,S_{<i},X_{R+t}].
$$
Denote the reflected return by $B_{D_i}(l)$ as in IP191 (4), anchored at $R$. Here $2R+t\le H$, even when $R+t>H/2$. Reflect the residual into $[R+t,2R+t]$, writing $D_i'$ for this field function. Given $X_0,X_{R+t}$ the two arcs are independent, so
$$
 \begin{aligned}
 B_{D_i}(t)&=E[(S_i-p_i)D_i']\\
 &\le \|E[S_i-p_i\mid X_0,X_{R+t}]\|_2\,\|D_i'\|_2
 \le \|q_i-p_i\|_2 .
 \end{aligned}
$$
The reflected norm is at most one by conditional Jensen and binary prediction. The coincident endpoint $2R+t=H$ is allowed since $X_0$ is conditioned on. Thus binary Pinsker on the actual prefix, the chain rule and screening by $X_0,X_R$ give
$$
                 \sum_i B_{D_i}(t)^2\le 2Q_R(t).                  \tag{5}
$$
This uses gap $t$, paying a square. The opposite-cut argument for gap $2t$ in RR197 (3) would require $R+t\le H/2$.

## 4. A change of resolution on the same Wilson law

Suppose along a subsequence $w=Q_R(t)/(s/t)^3\to0$. Choose $d\to\infty$ slowly enough that
$$
     d\le\sqrt{t/\beta^{1/5}},\qquad w\exp(Cd)\to0
                         \quad\text{for every fixed }C>0 .
$$
For instance cap the first bound by $\sqrt{\log(1/(w+1/t))}$. Use auxiliary inverse spacing $M=t/d$, so $M\to\infty$, $M^{2+\epsilon}\le\beta\le M^5$ and $H/M\ge2d\to\infty$. The action, all periods and $Q_R(t)$ are unchanged. Only the probes depend on this resolution.

At the final face $R$ place $n=\lfloor s/t\rfloor^3$ copies of the bounded time difference of MW197 §2 at resolution $M$, on a spatial grid of pitch $t$. They fit in the first $R$ steps eventually since each temporal width is $O(M)$. Every earlier mark and the row $X_0$ are outside a box of any fixed physical radius about each current copy eventually, in units of $M$. The last cyclic pitch is at least $t$. EX197 (1), [IP191 (2)](offset191.md) and boundedness yield
$$
              e^2=n^{-1}\sum_i E P_i^2=o(1).
$$
The comparison first holds for each fixed exterior radius and then that radius tends to infinity. Earlier private randomness is independent given the links. No error is summed over the volume.

At $l=\lfloor Mv\rfloor$ for some sufficiently large **fixed** $v$, the unpredicted return $B_F(l)$ has strictly positive limit by EX197 and MW197 (3). The unmarked padding at the initial face cancels by kernel composition. By the direct sum triangle inequality of IP191 (4),
$$
    \left(n^{-1}\sum_i B_{D_i}(l)\right)^{1/2}
             \ge\sqrt{B_F(l)}-e .
$$
Thus the average return at $l$ exceeds a fixed $0<b<1$ eventually. Its value at zero is at most one. The average is log convex on $[0,H-2R]$ by the positive spectral sum in IP191 (4). Interpolating at $l$ between zero and $t$ gives
$$
           2Q_R(t)\ge n\left(n^{-1}\sum_i B_{D_i}(t)\right)^2
                    \ge n b^{2t/l}.
$$
Since $n\ge(s/t)^3/8$ and $t/l=O(d)$, this contradicts the choice of $d$. This proves the lower of (1) by (4). A single fixed positive short return suffices. The long-time tail is never fitted or matched at a moving time.

## 5. The unsplit integral

The Jensen and conditional Hölder steps of RR197 give $Q_r(t)\le W_*\le G_{2t}+G_{2B}-2G_H$. If $r+t\le H/2$ this last expression is at most $G_{2t}-G_H$. When $r+t=H/2$ it equals that difference. For $r\le t$ on this half-period placement, convexity of log heat gives
$$
       G_{2t}-G_H\le\frac{2r}{2t-2R}(G_{2R}-G_{2t})
                 \le\frac{2r}{t}(G_{2R}-G_H).
$$
The upper from §2 and (1) prove (2), including bounded $r$. At $H\sim 2C_* m\log L$, $s=mL$, $m^{2+\eta}\le\beta\le m^5$, $\log L\to\infty$ at most a fixed power of $\log m$, one can take any smaller fixed $0<\epsilon<\eta$ for $t\asymp H$. If $m\le r=o(H)$ and $r+t=H/2$, (2) gives order $(r/H) L^3/(\log L)^3$. This excludes every fixed subcubic exponent on that family, including the smoothed integral before the trace split. It is a statement about the rows under this calibration. It supplies no upper or lower at logarithmic running of $\beta$ in inverse spacing, no total match and no vacuum conclusion.

[Finite controls](critic198.py) use asymmetric reversible rows, the case of a shared endpoint and a perturbed prefix. These are algebraic tests only. No independent or formal verification.
