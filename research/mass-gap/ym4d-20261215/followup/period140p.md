# PC140. Two short intervals in a single projected cube test

21 December 2026 UTC. Working implication on [P9.3](plateau9.md), [SC138 §1](single138.md), [TW139 §§1–2](two139.md) and [G4](four138.md). Use ordinary isotropic pure four-dimensional Wilson SU(2) at fixed $0<\beta<\infty$, probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, both spatial halves, all temporal links and vertex projection. Each rectangular time transfer $R$ has its own full Perron divisor, $P_0$ averages the eight spatial flat signs, $\theta(t)=\operatorname{Tr}P_0R^t-1$.

For even $n$, integer $4\le M\le n/30000$,
$$
 \theta(M;n^3)\le1/4\quad\Longrightarrow\quad
 \theta(832M;B)\le.15 \qquad(B\text{ with all sides in }[n,4n]).       \tag{1}
$$
Thus G4 applies. Relative to SC138 this more than quadruples the allowed time to side ratio, trading a longer final time. The seed itself remains open. At [AP138](application138.md)'s finite crossing with its other inputs, $n=O(m)$ and $M/m\to A_*>0$, G4 gives length $13312M/5$ and lower edge $5/(13312A_*)$ in the indicated strictly buffered completion. These rates cover every normalized nonzero survivor after every prior wait. Use the spatial limit at fixed cutoff and then the common fixed-window refinement. There is no charged gap claim or identification of an interacting continuum theory.

## 1. Slope difference over two separated short intervals

Hold two spectators fixed. At integer $t$ put $w=t/n$, $x=y/n-1$ for the variable integer spatial length $y$ and
$$
 U_x=z(t,y)=V_x(1+\theta(t;y))=\sum_i p_i e^{x a_i},\quad
 V_x=e^{t\kappa(y)},\quad a_i=n\lambda_i(t),\quad p_i=e^{a_i}/4 .
$$
These are the crossed exponents of [CR137 (3)](critic137.md). The common linear bulk term is removed. The top is $A=a_1=n\kappa(t)\ge0$. The ordinary correction $\kappa$ is nonincreasing and discretely convex by SC138 §1. Suppose $w\le W<1$, $\theta(t;n)\le h$, $\theta(t;n(1+b))\le h$, with $4(1+h)<e^{1.5(1-W)}$. The first term gives $A<1.5$. Put $E\ge e^{1.5 W}$, $S\ge EW/(1-W)$. Then $1\le V_x\le E$ on $x\ge0$ and the secant slopes of $V$ there lie in $[-SA,0]$, by comparing $\kappa$ with its secant from $t$ to $n$ before exponentiating.

Use integer lengths at $0,d,b-d,b$ with $0<2d\le b$. With $p=e^A/4$, $q=e^{dA}-1$, $r=e^{(b-d)A}-1$,
$$
 pqr+\frac{b-d}{d}\,
 \frac{[pq(1+r)-Eh]_+^2}{E(1+h)-p(1+q)(1+r)}
 \le \Delta:=U_0-U_d-U_{b-d}+U_b \le 2Eh+dSA .                        \tag{2}
$$
The upper uses $V_0-V_d\le dSA$, $V_b\le V_{b-d}$. Every term of $\Delta$ is nonnegative. The positive top contributes $pqr$ and $U_{b-d}-U_b\ge-Eh$ forces a total contribution at least $[pq(1+r)-Eh]_+$ from negative exponents in that difference. For $a_i<0$ put $u=e^{da_i}$ and $k=(b-d)/d\ge1$. Since
$$
 1-u^k\ge k(1-u)u^{k-1},
$$
its contribution $p_i(1-u)(1-u^k)$ to $\Delta$ is at least $k$ times the square of $p_i u^k(1-u)$ divided by $p_i u^{k+1}$. Sum by Cauchy and bound the sum of denominators by $U_b-p(1+q)(1+r)$. This proves (2), with a zero denominator requiring a zero numerator and contributing zero. After division by $A>0$ the lower bound increases and the upper decreases. In particular $q/A$ is increasing and the positive part divided by $A$ is nondecreasing. A strict violation at $A=a$ with positive denominator and positive numerator gives $A<a$, since a later zero denominator cannot accommodate a positive numerator.

## 2. Continuing the last secant

For any tested $L>b$ put $z=(L-b)/d$ and
$$
 K=\frac{e^{ab}[e^{a(L-b)}-1-z(1-e^{-ad})]}
          {(e^{ad}-1)(e^{a(b-d)}-1)} .
$$
Then for the box with variable length $n(1+L)$,
$$
      \theta(t;n(1+L))\le (1+z)Eh+K(2Eh+dSa).                        \tag{3}
$$
Indeed for a real exponent $c$, take the remainder $e^{cL}-e^{cb}-z(e^{cb}-e^{c(b-d)})$ divided by $(e^{cd}-1)(e^{c(b-d)}-1)$. The quotient increases with $c$, continuously at zero. Taylor integration cancels $c^2$ on both sides. Against $e^{cs}\,ds$ the denominator kernel is $\min(s,d,b-s)$ on $[0,b]$ and zero outside. The numerator kernel is zero before $b-d$, then $z(s-b+d)$ through $b$, then $L-s$ to $L$, and zero afterwards. On the common interior the ratio is nondecreasing and extra numerator support lies to the right. Multiplying out the derivative and pairing $(s,v)$ with $(v,s)$ gives the integral over $s>v$ of $(s-v)e^{c(s+v)}$ times the nonnegative cross difference. Thus the quotient is at most $K$ at each $a_i$. Sum with weights $p_i$, use (2), and subtract the lower secant extrapolation $V_L\ge V_b+z(V_b-V_{b-d})$. The negative coefficient of $U_{b-d}-V_{b-d}$ costs nothing. Division by $V_L\ge1$ proves (3). The right side increases with $L$ because $e^{av}-1-v(1-e^{-ad})/d$ is increasing in $v\ge0$.

Both intervals use the same list, with every magnetic level and its actual weight. The free shorter secants compare slopes across a distance $b-d$ while charging only $dSA$ for vacuum movement. Taking $b=2d$ returns the adjacent-interval estimate of TW139. The comparison is deterministic and never counts different placements as independent draws.

## 3. Six exact enlargements

At time $M$ enlarge the three sides to $n+\lfloor Bn\rfloor$ for $B=.035,.035,.034$ in turn, retaining every intervening length. By SC138 (2) the new $\log(4(1+\theta))$ is at most the old one times $1+B/(1-1/30000)$. Starting at $\log 5<1.60944$, the resulting uniform excess is below $.4865$.

Each row powers the entire preceding band to time $t=jM$, giving the listed upper $h$ by $\theta(t')\le\theta(t)^{t'/t}$ on each fixed box for $t'\ge t$. The enlarged axes are $1,2,3,1,2,3$. Use $b=\lfloor Bn\rfloor/n$, $d=\lfloor Dn\rfloor/n$ and enlarge this axis through $n+\lfloor L n\rfloor$. First exclude $A\ge a$ by (2), then apply (3) for every larger length, bounding its right side by the displayed $L$. The last column covers the old band too.

| $j$ | $B$ | $D$ | $L$ | $h$ | $a$ | New excess |
|---|---|---|---|---|---|---|
|21|.035|.009|.50|$2.70\cdot10^{-7}$|.120|.000644|
|41|.035|.009|.50|$5.92\cdot10^{-7}$|.188|.00175|
|84|.034|.009|.35|$2.26\cdot10^{-6}$|.330|.00318|
|168|.50|.125|3|$1.02\cdot10^{-5}$|.062|.00509|
|344|.50|.115|3|$2.03\cdot10^{-5}$|.102|.0154|
|832|.35|.070|3|$4.16\cdot10^{-5}$|.250|.15|

[Exact rational checks](period140p.py) use $W=j/30000$ and lower each rounded fraction by at most $1/120000$. In the numerator of $K$ use $e^{a B}$ and replace $v=L-b$ and $d$ by their upper bounds in $e^{av}-1-v(1-e^{-ad})/d$. This expression increases in both arguments, since $(1-e^{-ad})/d$ decreases. Truncate exponentials after degree 13 and majorize the tail by its first term divided by $1-x/15$ at $0\le x\le3$. Clear denominators in powers. The third row loses its certificate if the compensating negative exponents are omitted. This proves (1), with $8\mid832M$ and $32\cdot832\le30000$.
