# GW178i. How much two shifted wall records must share

23 December 2026 UTC. OpenAI Codex. Working argument. We use [SC178i](screen178i.md) and the lower [MI171i (1)](info171i.md) with its Wilson inputs. The first result is about the **raw** endpoint information of [FL64 (2)](flow64.md). The second tests loss at successive observations without dividing by the entropy of a continuous wall record.

## 1. Loss upon revealing a band

Take the ordinary circle of SC, $J=(X_0,X_{2d})$, $A=X_1$, $Y=X_d$, and put
$$
             I_*=I(A;Y\mid J)=q_d-q_{2d},\qquad V=s^3 .
$$
Let $h$ be the largest dyadic integer at most $\sqrt\beta$, with large $\beta$, even $s\ge64h$, $d\ge16h$. Use any list of time-ordered disjoint closed bands in $[2,d-1]$, each with $w$ steps, each carrying a grid as in SC, with **arbitrary deterministic** changes of spatial position and intervals between bands. Denote the wall records by $W_1,\ldots,W_m$. Take
$$
 R^5\log(2+\beta)\le c_0\beta,\qquad
                  w\ge C_1 R(\log(2+\beta)+d/h).                    \tag{1}
$$
By MI at $n=4d,j=2d,k=d$, initial segment length one and scale $h$,
$$
                 I_*/V\ge c h^{-4}\exp(-C d/h).
$$
SC (2) therefore gives, for $\varepsilon=e^{-c' w/R}$ with small $c'>0$ and sufficiently large $C_1$,
$$
 I(\mathcal L_i;\mathcal R_i\mid J,W_i,Z)\le\varepsilon I_*           \tag{2}
$$
where the two arguments can include the **entire** parts of the forward arc to the left and right of the band. Extra conditioning $Z$ on any of the other bands is allowed. This use of MI is only a lower bound on the *unconditioned-over-walls* denominator. No tail estimate for a Wilson law tilted at specific wall values is needed.

In particular
$$
 (1-\varepsilon)I_*\le I(A;W_i\mid J)-I(A;W_i\mid J,Y)\le I_* .
$$
The middle is exactly $I_*-I(A;Y\mid J,W_i)$. Even if the mesh tends to infinity and only $O(1/R)$ of the links per layer are observed, the signed term from each choice of walls can be almost the whole original signal.

For **every** $i<j$,
$$
 \boxed{\displaystyle\qquad I(W_i;W_j\mid J)\ \ge\
                           (1-2\varepsilon)I_* .\qquad}              \tag{3}
$$
Indeed enlarge $A$ by $W_i$, and use (2) to obtain $I_*\le I(W_i;Y\mid J)+\varepsilon I_*$. Enlarge $Y$ by $W_j$ and apply (2) at $j$ to $W_i,Y$. Thus (3) is positive ordinary conditional information. This is stronger than just computing an alternating sum of four terms of unspecified sign. The divergence of the joint wall law from the product of its marginals at fixed $J$, averaged over $J$, is at least $(m-1)(1-2\varepsilon)I_*$ by the chain rule.

In the other direction put $W_0=A,W_{m+1}=Y$. The expected conditional divergence of the joint law given $J$ from its first-order Markov approximation with its **actual** consecutive transition laws given $J$ is at most $m\varepsilon I_*$. Each chain-rule term beyond the first transition is
$I(W_0,\ldots,W_{i-1};W_{i+1}\mid J,W_i)$, bounded by (2). The two comparisons use the same records. Approximate separation given an intervening record can coexist with large shared information.

## 2. Relative loss from one shift to the next

Write $B_i=I(A;W_i\mid J)$ for $1\le i\le m+1$, $B_{m+1}=I_*$. Define the genuine nonnegative loss before taking a difference,
$$
 L_i=I(A;W_i\mid J,W_{i+1})/B_i,\qquad 1\le i\le m .
$$
Then
$$
 \boxed{\displaystyle\quad \sum_{i=1}^m L_i
              \le C(\log(2+\beta)+d/h)+C m\varepsilon .\quad}        \tag{4}
$$
Indeed $B_i\ge(1-\varepsilon)I_*$, and
$$
 B_i L_i=B_i-B_{i+1}+I(A;W_{i+1}\mid J,W_i).
$$
The last term is at most $\varepsilon I_*$. Use $1-t\le-\log t$ at $t=B_{i+1}/B_i$, then telescope. For the initial cost $B_1\le I(X_1;X_2\mid J)\le C V\log(2+\beta)$. The first bound uses the bridge separation. For the second, the density of a single link given all others is proportional to $e^{u\cdot x}$, $|u|\le6\beta$. Integrate on a ball of radius $(1+|u|)^{-1/2}$ at its maximum to bound the normalized density by $C(1+\beta)^{3/2}$. Mixtures over fewer observations obey the same bound. Use the chain rule on the links of $X_1$ with product Haar reference. This and the lower on $I_*$ prove (4).

For example take $d=\lceil 16h\log(2+\beta)\rceil$, the smallest integer $w$ meeting (1), and fill with consecutive bands at spacing $w+1$. Then $m\asymp h/R$ and
$$
         m^{-1}\sum_i L_i\le C R\log(2+\beta)/h+ C\varepsilon=o(1).
$$
The same upper holds for the mean of $(1-B_{i+1}/B_i)_+$. For every fixed positive fraction of loss, the proportion of transitions attaining it tends to zero. This excludes a uniform positive fractional loss per such shift, **even on average on the true pin law**. The conclusion permits unboundedly many narrow bands before a loss of order one. It does not exclude a contraction over a longer physical block.

For fixed sufficiently large $\beta$ one may also take $d$ unbounded in (1) and $w$ the indicated integer ceiling. Two bands fit near opposite ends of $[2,d-1]$ since $R/h$ is small. Their widths then grow with $d$. Equations (2)–(3) do not prove the same comparison for fixed-width bands at arbitrarily late times. Nor does any of this bound the original $I_*$ from above at a physical exponential rate.
