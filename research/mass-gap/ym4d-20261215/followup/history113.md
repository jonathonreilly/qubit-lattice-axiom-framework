# HP113. Rare ordinary histories control log heat

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working argument at 86505186a7, same family, independent review open. Use the true $B$-circle pair $(X,Z)$ of [RP113 §1](period113.md), with the same normalization, spatial side $s\ge4$, $V=s^3$, even $B\ge4$, $\beta\ge2$, $\log\beta\le BV$. The comparison below is with the ordinary row with all earlier values retained and only the anchor omitted. It needs neither a second anchor nor a doubled period.

## 1. The estimate

Reveal $Z$ in the [CP110 §2](period110.md) order. At $v=Z_{<i}$ write $q_i$ for the next density given $X,v$ and $p_i$ for the next density given $v$ alone. Both integrate all unread links. Define
$$
 \theta_i=(q_i-p_i)/(q_i+p_i),\quad
 d_i=\frac12\int\frac{(q_i-p_i)^2}{q_i+p_i},\quad
 D=\sum_i d_i .
$$
Use probability Haar. Each $0\le d_i\le1$ depends on the actual anchor and entire prefix. Tree terms vanish by independent row gauges. For any $h,k\ge0$, $A=1+h+k$,
$$
 \boxed{\quad P(D\le h)\ge e^{-k}
   \quad\Longrightarrow\quad
 G_B\le C\{A\log(e+V/A)+\log(2\beta)\} .\quad}                     \tag{1}
$$
At the [periodic calibration](sources112-slow.md) the last term is absorbed since $\beta\le m^{25/4}$ and $V=m^{36}$. Thus an event as in (1) with $A\le S^{\gamma+o(1)}$ gives the early log-heat test at that exponent, including [MC113 (1)](match113.md) when $\gamma<1$. At $\gamma=1$ it suffices that $A=o(S/\log^2 S)$. Even a lower on the probability of one low-cost region of actual histories can suffice. Conversely at the calibration every such pair has $A\log(e+V/A)\ge cG_B$. No upper on $D$ at the needed scale is assumed true.

**Proof.** Write $\Lambda=\sum_i\log(q_i(Z_i)/p_i(Z_i))=\log(g_X(Z)/p(Z))$ in RP113 notation. Since $H=T^{B/2}/\sqrt{\operatorname{Tr}T^B}$ is the pointwise square root of the joint density,
$$
 E e^{-\Lambda/2}=\langle\sqrt p,H\sqrt p\rangle
              \le e^{-G_B/2}.
$$
So $\Lambda\ge G_B-2w$ outside probability $e^{-w}$. This is a lower-tail estimate under the true pair.

For the other direction let $L\ge1$ and $b_*=C_0\beta^{3/2}$ bound $q_i,p_i$ by the six-face conditional densities in CP110 §3. At the observed link,
$$
 \log(q_i/p_i)\le 2\theta_i+4 L\theta_i^2+
                        (\log(b_*/p_i)-L)_+ .                      \tag{2}
$$
For negative contrast use $2\operatorname{arctanh}\theta_i\le2\theta_i$. Up to positive $1/2$ the series after its linear term is at most $4\theta_i^2$, and beyond $1/2$ the quadratic pays $L$. Under $q_i$,
$$
 E[\theta_i\mid X,v]=d_i,\qquad E[\theta_i^2\mid X,v]\le 2d_i .
$$
Subtracting the integral of $(q_i-p_i)/2$ proves the first equality. Since $\exp(2z/L+4z^2)\le1+2z/L+Cz^2$ for $|z|\le1$ by Taylor with uniformly bounded second derivative, iteration gives
$$
 E\exp\left(\sum_i(2\theta_i/L+4\theta_i^2)-C'D\right)\le1 .       \tag{3}
$$
This step is conditional on $X$ from the beginning. It does not replace the earlier list by an independent history.

For $Y=\sum_{\rm off\ tree}(\log(b_*/p_i)-L)_+$ use [RP111 (5)](period111.md) on the **ordinary marginal of $Z$**. For any subset of $j$ triangles and $r$ seeds, the expectation of the product of $\sqrt{b_*/p_i}$ over that subset is at most $C^j b_*^{r/2}$. Indeed Cauchy uses the replicated exponential moment of the distinct closing faces in [RP112 (3)](period112.md) and reverse integration of $b_* e^{-H_i/6}/p_i$ over the ordinary transitions. On seeds use $H_i=0$. Therefore
$$
 E e^{Y/2}
 \le E\prod_{\rm off\ tree}(1+e^{-L/2}\sqrt{b_*/p_i})
 \le \exp(CV e^{-L/2})(1+\sqrt{b_*}e^{-L/2})^3 .                 \tag{4}
$$
The subset estimate avoids a factor $\log\beta$ on each of the $A$ units. It need not hold with $X$ fixed.

Take $L=2\log(e+V/A)$ and $w=k+\log 4$. The lower bound on $\Lambda$, the exponent upper $w$ in (3) and $Y\le C(A+\log(2\beta))+2w$ from (4) hold simultaneously off a union of probability at most $3e^{-w}<e^{-k}$. Intersect with $D\le h$. Summing (2) over off-tree indices there proves (1). No independence of the three events is used.

## 2. A bounded contrast measurement

For a fixed true pair and each prefix draw a fresh $z$ from $(q_i+p_i)/2$ by a fair choice of restricted circle, with or without the $X$ pin. Independently obtain two averages of $l$ accepted signs at $z$ by the race of RP113 §3 using these two streams. Their product is in $[-1,1]$ and has conditional mean $\theta_i(z)^2$. Averaging over $z$ gives $d_i$. Its second moment is at most $d_i+l^{-2}$ for $l\ge2$ because $[t+(1-t)/l]^2\le t+l^{-2}$ for $t=\theta_i^2$. Sum over the $N=2V+1$ off-tree indices with independent randomness given the true pair. At $l=\lceil\sqrt N\rceil$ this reads $D$ without bias at conditional variance at most $D+1$, costing $O(b_* N^{3/2})$ expected restricted $B$ draws. Indeed the waiting mean $2b_* /(q_i+p_i)$ integrates to $b_*$ over that proposal. There is no cap or censoring bias on rare events. An event of probability $e^{-k}$ may still take order $e^k$ independent original pairs to encounter, and classifying it near its boundary would need separate accuracy. No efficient microscopic generator or asymptotic proof by sampling follows.

## 3. Is the logarithm necessary?

Yes for the bounded contrast and general positive-transfer argument, even with a constant one-letter density bound. Take $M$ independent groups of $n$ binary letters. In one group let $P$ be the diagonal projection onto the $n$ words with exactly one plus, on counting measure. Use the symmetric positive transfer
$$
 T_\epsilon=P+\epsilon\,2^{-n}{\bf1}{\bf1}^t,\qquad\epsilon>0 .
$$
It is entrywise strictly positive. Use its tensor power over groups, dividing by its own top. Changing to uniform binary probability only changes the reference normalization. All one-letter densities are at most two, and the subset bound in (4) holds with $b_*=2$ and $C=\sqrt 2$ by reverse integration.

At fixed sizes and period, as $\epsilon\downarrow0$, $G_B\to M\log n$, and the anchor and opposite row in each group coincide on a uniform one-plus word. Reveal the letters successively. On a limiting supported history the true next letter is deterministic given the anchor. Take a summand with both probabilities zero to be zero by continuity. If the ordinary predictive mass of the observed letter is $p$, the contrast cost is $(1-p)/(1+p)\le 1-p$. Before the position of the plus is known, with $r$ places left, the two probabilities are $1/r$ and $1-1/r$. The expected bound conditional on still waiting is $2(1-1/r)/r$ and the chance of still waiting is $r/n$. Sum over $r$ to get $ED\le2M$. All positive-mass prefixes have convergent conditional laws, and the bounded contributions on the other histories vanish in this finite limit. Choose $\epsilon$ small enough separately at each size to retain $G_B\ge M\log n/2$ and $ED\le3M$. Then $P(D\le6M)\ge1/2$. At $V$ comparable to $Mn$ the right side of (1) has order $M\log n$ for $h=6M,k=\log2$, while an upper $C(1+h+k)$ fails. This persists for polynomially growing $M$, and even at $M=1$. The obstruction concerns the stated probabilistic inputs. It does not impose a sparse alphabet on the Wilson theory.

**Decision.** Keep the logarithm unless one can use additional structure of the conditioned Wilson law. The new open target for MC113 is the ordinary-history lower probability in (1) at $A=o(S/\log^2 S)$. The proof uses the existing Wilson moment inputs, the square-root joint density in CR112 and RP113, and elementary estimates above. [Finite checks](history113.py) and [output](HISTORY113.txt) test the contrast and the sparse control. Independent verification and the physical estimate remain open.

