# TW139a. One smaller aspect for the two-box test

21 December 2026 UTC. Working refinement of [TW139 §§1–3](two139.md) on the identical Wilson inputs. With even $n$, integer $4\le M\le n/768$ and the same two bounds in TW139 (1), G4 applies at $24M$. The length is $384M/5$, giving rate $5/(384 A_*)$ on TW139 §4's inputs. The two Wilson bounds remain unproved.

## 1. Keep the short-end excess and the second moment

Use the notation there with $w\le1/32$. We need $\theta\le h_0$ at $x=0$ and $\theta\le h$ at $x=2d$, $0<h_0\le h\le.00137$. At $x=d$ only $\theta\ge0$ is needed. The same top comparison gives $A<1.5$. In Cauchy use $\sum_{X_i<1}p_i X_i^2\le U_{2d}-p(1+q)^2$. Hence
$$
 p q^2+\frac{[p q(1+q)-Eh]_+^2}{E(1+h)-p(1+q)^2}
 \ \le\ \Delta\ \le\ E(h_0+h)+dSA.                                 \tag{1}
$$
The denominator is nonnegative by the leading term at $2d$. If zero, the positive part vanishes since every compensating term has zero weight. For testing at $a$ the numerator is strictly positive and the denominator positive. After division by $A$, the lower increases up to the first possible zero denominator, which is itself then excluded. The same argument as TW139 (3) gives
$$
 \theta(t;n(1+L))\le (1+k-L/d)Eh_0+kEh+[(k+1)d-L]Sa.                 \tag{2}
$$

## 2. Two tests at each spectator pair

Use $b=\lfloor n/20\rfloor/n$, so $.04967\le b\le.05$ by $n\ge3072$. SC138 (2) gives $\theta(M;y)\le1.25\exp(.161/(1-1/768))-1<.469$ through $x=2b$.

| $t/M$ | $d$ | $h_0$ | $h$ | $E$ | $S$ | $a$ | $(L,k)$ | Upper from (2) |
|---|---|---|---|---|---|---|---|---|
| 12 | $b$ | $6\cdot10^{-8}$ | .000114 | 1.025 | .0163 | .55 | $(6b,17),(12b,74)$ | .037 |
| 24 | $6b$ | $10^{-12}$ | .00137 | 1.049 | .03385 | .30 | $(3,60)$ | .242 |

At zero use $4^{-t/M}$. The other inputs use $.469^{12}<.000114$ and $.037^2<.00137$. In row one $p\ge.4333$, $q\ge.0276$ at $a$ put the lower in (1) above $.000591$ and the upper below $.000566$. The two required ratios are below $15.8,73.6$. In row two $p\ge.3374$, $q\ge.0935$ at $a$ give lower above $.00463$ and upper below $.00449$. The ratio is below $59.3$. Use the same numerator and denominator endpoint conventions as in TW139. Apply with both spectator pairs independently. Now $8\mid 24M$ and $24M\le n/32$. [Exact checks](two139extra.py) include the failure of the original short-end charge at these constants. This refinement has the same controls and scope limitations as TW139 and awaits separate verification.

## 3. Excluding short-time scores on the original crossing

In fact both tested inputs may rise to $.2501$. In the startup replace $\log 5$ by $\log(5.0004)<1.61$ and the multiplier $1.25$ by $1.2501$, still giving an excess below $.469$. Both $.2501^{12}$ and $.2501^{24}$ remain below the corresponding $h_0$. Thus **all four** G4 shapes have excess at most $.242$ at $24M$.

Take [AP138 §1](application138.md)'s first finite crossing and motion inputs, $M/m\to A_*>0$, $n/m\to D_*<\infty$ and $M\le n/768$. Use the edge upper $g_{\max}$ of AP138 (2), or [CC139 §4](crossing139.md)'s improved upper on its additional inputs. Apply [RT139 (2)](rate139.md) at $24M$ with $z_*=.242$. Since $\lfloor5n/8\rfloor\ge20\cdot24M$, a passing subsequence would give
$$
  g\ge\frac{\log(1/.242)-3\log(10.605)/20}{24A_*}
          >\frac{53}{1200 A_*}.
$$
Consequently for $A_*\le53/(1200g_{\max})$, eventually at least one of the **two** original boxes has $\theta(M)>.2501$.

Impose also $8\mid M$ and use the [FR138](finite138.md) finite records on their stated inputs applied to these two shapes as in RT139 §5. The two sign averages are independent on the two arcs. For each box form $C=B^*B$ from its own entrywise square root $B=\sqrt G$ of the joint law, $D_G=\det(I-5C/4)$, $S_2=\operatorname{Tr}C^2$, $A_3=6e_3(C)$ with $e_3$ the third elementary symmetric polynomial. On the failing box [FD138 (2)](lifts138.md) gives $\|C\|\le P+o(1)$, $P=10000/12501<4/5$. By RT139 §5's cap comparison,
$$
 \begin{split}
 \liminf_m\max_{\rm two}D_G
 &\ge(1-5P/4)(1-5(1-P)/4)>1/20000,\\
 \limsup_m\min_{\rm two}(S_2+5A_3/13)
 &\le P^2+(1-P)^2<.67993 .
 \end{split}
$$
The box may change with $m$. These claims exclude a short-time window on the stated crossing. They leave the physically longer interval and the actual upper there open.
