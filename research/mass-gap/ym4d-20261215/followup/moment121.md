# CM121. Two ways a gapped transfer defeats a stronger slab test

20 December 2026 UTC. Same-lineage working argument. Independent review open. Both controls are finite strictly positive binary products, outside the Wilson model. They distinguish proposed sufficient conditions. They give no estimate of the Wilson size.

## Conventions

Use dyadic $m$, $S=m^{11}$, $d=m$, $n=L/d$ divisible by four and $n\sim C\log S$ with fixed $C>10$. In each binary factor use the reversible one-step transfer
$$
 R=e^{-1/m}I+(1-e^{-1/m})\Pi,
$$
where every row of $\Pi$ is the same strictly positive probability. This is a positive self-adjoint contraction in its stationary second norm. The circle probabilities are cyclic products of transitions divided by the trace. At spacing $d$ replace $e^{-1/m}$ by $a=e^{-1}$. For $D$ independent factors the physical gap is exactly one and
$$
                 G_L=D\log(1+a^n).
$$
In both examples $D\le m S^3$, so $G_L\to0$.

Start with the genuine joint law of row $Y=X_0$ and the odd skeleton $Z_0=(X_{jd}:j\ {\rm odd})$. At each step redraw the opposite parity skeleton from its full conditional distribution given the current skeleton **alone**. Keep the original $Y$ as a label. Write $\mu,\pi_i$ for the row and current skeleton marginals,
$r_i=dP(Y,Z_i)/d(\mu\otimes\pi_i)$ and $P_i$ for expectation of an old-skeleton function given the new skeleton with $y$ held fixed. Thus $r_{i+1}=P_i r_i$. All kernels of this update are the ordinary circle disintegrations. In the following costs take $Y\sim\mu$ **independent** of the old and new skeletons. For two old draws $Z,Z'$ conditionally independent given the new one, use the same label in $r=r_i(Y,Z)$ and $r'=r_i(Y,Z')$. For $0<\alpha<1$, $\gamma=(1+\alpha)/2$,
$$
 E\min(r,r')^{1+\alpha}
 \le E(rr')^\gamma=E(P_i r_i^\gamma)^2=:B_i .                    \tag{1}
$$
The right side multiplies across independent factors. All three quantities use the product reference for the label. Conditioning the redraw on that label would give a different test.

## 1. A fair reveal can create slow memory

Use $S^3$ blocks of $m$ fair factors each with states $\pm1$. In each block reveal the $m-1$ relative signs $Y_1Y_j$ for $2\le j\le m$, then the last sign $\xi=Y_1$. The change of coordinates is bijective so all signs are fair conditional on every prior reveal. Let $F$ be any prefix just before this last sign, and $A_F,C_F,T_F=A_F C_F A_F$ the projections and update of [round 120 (1)](sources120-slow.md) in the path law conditioned on $F$.

Given the row, the $Y_j X_{d,j}$ are independent signs of mean
$$
               (a+a^{n-1})/(1+a^n)\ge a .
$$
This follows by multiplying the two arcs of lengths $d$ and $L-d$. Hence a majority of the known $(Y_1Y_j)X_{d,j}$, including the term $j=1$, guesses $\xi$ with error at most $\exp(-ma^2/2)$ by the bounded-sign exponential moment, including ties. Indeed for a sign of mean $b>0$ its mean exponential at parameter $-\operatorname{arctanh} b$ is $\sqrt{1-b^2}$. This gives
$$
 \begin{split}
 1-\langle\xi,T_F\xi\rangle_F
   &=\|(I-A_F)\xi\|_F^2+\|(I-C_F)A_F\xi\|_F^2\\
   &\le2\|(I-A_F)\xi\|_F^2\le8e^{-ma^2/2},                         \tag{2}
 \end{split}
$$
since $C_F\xi=\xi$. Each such bit has weight $1-o(1)$ on $(1-\varepsilon,1]$ for every fixed $0<\varepsilon<1$, by integrating $1-x$ against its spectral measure. The projection of $A_F\xi$ there equals that of $\xi$. Its autocorrelation at every polynomial number $2N$ of updates is also $1-o(1)$ by $1-x^{2N}\le2N(1-x)$. Thus both sums in the proposed early tests of round 120 cost at least $(1-o(1))S^3$ with this reveal.

For the natural sign order the prefix affects only independent factors. On the span of individual skeleton spins, a redraw replaces each by
$$
             \frac{a}{1+a^2}(x_{\rm left}+x_{\rm right})
$$
by direct multiplication of its two adjacent transitions. Consequently $P_i^*P_i$ there has coefficient matrix of column sums $\eta^2$, $\eta=2a/(1+a^2)<1$, with nonnegative entries. All spin configurations have positive probability so the coordinate functions are independent as vectors. This self-adjoint positive operator on the invariant span has norm at most $\eta^2$ by the matrix eigenvalue bound. The same calculation on odd spins applies to $T_F$ on the factor currently revealed. Now $A_F\xi$ is linear and its weight on $(1-\varepsilon,1]$ vanishes for $0<\varepsilon\le1-\eta^2$.

**The unpinned cost.** On one factor $r_i(y,z)=1+y h_i(z)$ with $\pi_i h_i=0$, $|h_i|\le1$. At $i=0$ the two-neighbor formula gives linear $h_0$, and $h_{i+1}=P_i h_i$ stays linear. For $0<\alpha\le(1-\eta^2)/8$,
$$
 B_i
 =E r^{1+\alpha}-E\operatorname{Var}(r^\gamma\mid Y,Z_{i+1})
 \le 1+\left(\alpha-\frac{1-\eta^2}{8}\right) E(r-1)^2\le1.      \tag{3}
$$
Indeed $r^\alpha\le1+\alpha(r-1)$ and $x\mapsto x^\gamma$ has derivative at least $1/(2\sqrt2)$ on $(0,2]$. Use the conditional variance as half a mean squared difference of independent conditional copies. The linear contraction gives $E\operatorname{Var}(r\mid Y,Z_{i+1})\ge(1-\eta^2)E(r-1)^2$. Multiply (3) over all factors to obtain $B_i\le1$ at every step.

## 2. Rare events can dominate a pointwise collision test

Use $D=S^3$ factors with $\Pi(1)=p=e^{-m}$. The actual probability of state one in a single row is
$$
 w=\frac{p+(1-p)a^n}{1+a^n}\sim a^n .
$$
For either skeleton in one factor the probability all its entries equal one is
$[p+(1-p)a^2]^{n/2}/(1+a^n)\ge w/2$ eventually. Given all ones, each omitted spin equals one with conditional probability
$$
              \frac{[p+(1-p)a]^2}{p+(1-p)a^2}=1-O(p),
$$
independently over omitted spins. Thus going backward through $i\le n$ redraws from all ones, then to the original label, retains all required ones with probability at least $1-O(n^2p)$. Backward kernels here are the ordinary circle disintegrations because skeleton marginals stay stationary. In particular $r_i(1,\text{all ones})\ge1/(2w)$ for one factor.

For the full product put $t=(3w)^{-D}$, $E_t=\{r_i>t\}$, $p_t=(\mu\otimes\pi_i)(E_t)$ and $c_t=E(P_i1_{E_t})^2$. A qualifying label $y$ must have $\mu(y)<1/t$ because $r_i(y,z)\le1/\mu(y)$. There are $2^D$ possible labels and the conditional product-reference probability given each is at most $1/t$ by unit mean. Conversely keep all ones in the label, in the new skeleton and in both old draws. Thus eventually
$$
            p_t\le(18w^2)^D,\qquad c_t\ge(w^2/8)^D.              \tag{4}
$$
A pointwise bound $c_t\le e^A p_t^{1+\alpha}$ at all $t\ge1$ therefore requires
$A\ge D(2\alpha\log(1/w)-\log 8-(1+\alpha)\log18)$ for every step $i\le n$. Yet, for fixed $0<\alpha\le1/2$, Jensen and $r_i(y,z)\le1/\mu(y)$ give
$$
             B_i\le E r^{1+\alpha}
             \le [w^{1-\alpha}+(1-w)^{1-\alpha}]^D=1+o(1) .    \tag{5}
$$
Here $D w^{1-\alpha}\to0$. This separates the averaged test from the pointwise one even on the actual superlevel sets.

[Finite enumerations](moment121.py) test disintegration, the linear contraction, the two-draw law, the reveal defect and the rare threshold. These examples concern hypotheses, not the size of either Wilson heat.
