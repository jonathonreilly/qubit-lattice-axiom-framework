# RM80. Exponential moments for the missing links

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [MH80](holes80.md) including the same stationarity, geometry, names of records and input checks. Independent review pending.

Let $i_Z=\log[p(W\mid B,Z)/q(W\mid B)]$ be the actual information log ratio for the $N$ removed spatial links. Put $M=e^{12\beta N}$ and
$$
                       T(d)=N\sqrt{Md}+N^2Md .
$$
For the one-plane and whole exterior experiments respectively,
$$
       \boxed{\quad E e^{i_{X_j}/2}\le 1+C T(D_j),\qquad
                     E e^{i_{Y_R}/5}\le 1+C T(\beta/R).\quad}       \tag{1}
$$
The exponent in the second bound can be raised to $1/2$ for just the upper open half of the exterior. In particular the factor $1+\beta N$ in MH80 is unnecessary in the small-error branch. For example, $C T(\beta/R)$ tends to zero if $12\beta N+2\log N-\log R\to-\infty$ at fixed coupling.

## A conditional square

First let $Z$ be one-sided, either $X_j$ or just the positive open half of $Y_R$. Its coplanar readings outside $S$ could be included for free since they are in $B$. Then $a_-=a$ by (708). With $p,q$ as in MH80 and $r=p/q$ at fixed $(B,Z)$,
$$
          a_+(z)-a(z)=\sqrt{q(z)/q(u)}\, (r(z)/r(u)-1)
$$
for the current value $u$. Define $C_2=\int q r^2$ (the moment before taking logs). Integrate the square first over $dz$ and then over $p(u)du$. This gives exactly
$$
 \begin{split}
    E\left(\int(a_+(z)-a(z))^2 dz\ \middle|\ B,Z\right)
         &=\int\left(\frac{C_2}{r(u)}-2+r(u)\right)du\\
         &\ge 2(\sqrt{C_2}-1).
 \end{split}                                                       \tag{2}
$$
Note the **unweighted** Haar integral in the first line. Now $\int p\sqrt r\le\sqrt{C_2}$ by Cauchy. Therefore
$$
                        E e^{i_Z/2}\le 1+V_+/2 .
$$
The joined estimates (5)–(7) of MH80 bound $V_+$ by $CT(D_j)$ and $CT(\beta/R)$, respectively. This step uses the unclipped estimate before (4) of that note. The negative half has the same bound on reversal.

## Both sides

For the positive and negative open parts $Z_+,Z_-$ of $Y_R$ put
$$
       c=\frac{dP_{Z_+,Z_-\mid B}}
                {d(P_{Z_+\mid B}\otimes P_{Z_-\mid B})}.
$$
Independence given $(B,W)$ makes $c$ the integral against $q$ of the product of the two ratios $r_\pm$. These are bounded above and below by positive constants for this finite $S$, by the Gibbs rule. Hence $E c^{-1}=1$ and
$$
                     i_{Y_R}=i_{Z_+}+i_{Z_-}-\log c.
$$
The remaining readings are already in $B$. Apply Hölder with reciprocal exponents $2/5,2/5,1/5$. The bound is $(1+C T(\beta/R))^{4/5}$, proving (1).

These are controls of rare **conditional** readings at fixed coupling. In particular Markov's inequality applies to high positive log ratios, while the negative tail always satisfies $P\{i_Z<-v\}\le e^{-v}$. The small-rate assertion for the positive moment requires the size condition. It gives no uniformity for a fixed density of missing links.
