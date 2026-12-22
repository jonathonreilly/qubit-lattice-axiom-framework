# AV174i. A signed estimate for an average in a single plane

22 December 2026 UTC. OpenAI Codex. Working proof on [PA174i](path174i.md), independent review open. Use any $\mu_\beta$ there. Write $\epsilon=\beta^{-1/2}$, $J$ large dyadic and $\epsilon\le J^{-999/1000}$. In particular this covers $J\le\beta^{1/2+1/3000}$. Keep the **original** planar vector $C_z$ of [LM152i §3](motion152i.md). We obtain
$$
                           \boxed{\ \|C_z\|_2\le C\epsilon J^{7/20}.\ }       \tag{1}
$$
In particular a path error of size $\epsilon J^{51/100}$ in second norm can multiply this vector at cost $o(\epsilon)$ in first norm. Bounding each square separately by PA would instead give $O(\epsilon^2 J^{102/100})$.

At $z=0$ take $u,v$ independently uniform on the integer interval $[J,9J/8)$. Start the side-$J$ square at $(u,v)$ in coordinates $(1,3)$, going along 1 then 3. Transport the imaginary part to zero by the dyadic path in LM (6), then average. This is $C_0$. Use $W q\bar W$ for transport, also for nonunit averages $W$ where it is only a linear map. All paths below have length $O(J)$. Use (1) of PA with $\rho=1/100$. Two bounded-run coordinate paths with the same endpoints differ in fourth norm by at most
$$
                         C\epsilon J^{51/100}=:\Lambda
$$
by swapping runs on rectangles. This includes a dyadic LM path compared with a coordinate path. Sort from the smallest scale, with boundedly many swaps at the size of each successive stage, and sum the geometric series. Convex averages inherit the bound. The constant can increase by absolute factors below.

## 1. An odd function of two rows

Use any coordinate as time in temporal gauge. On a row take a finite family indexed by $i$, with probability weights $\alpha_i$. Let $P_i$ be convex averages of paths with fixed endpoints for each $i$, and $W_i$ such averages from a common root to the corresponding start. Each word has bounded edge multiplicity. Put $H=\lceil J^{2/3}\rceil$. Suppose each $P_i,W_i$ has sum of squared edge loads at most $C H$. Suppose also that their changes over $1\le h\le J$ in temporal gauge have fourth norms at most $C\Lambda$. For the **aggregate** loads of the $P_i$ alone write
$$
                         S=\sum_e\left(\sum_i\alpha_i p_{ie}\right)^2.
$$
For rows $x,y$ define
$$
 \begin{split}
 g(x,y)&=\sum_i\alpha_i W_i(x)
       \operatorname{Im}[(P_i(y)-P_i(x))\overline{P_i(x)}]\overline{W_i(x)},\\
 d(x,y)&=(g(x,y)-g(y,x))/2 .
 \end{split}
$$
Then
$$
                    \|g(X_0,X_J)\|_2
                    \le C\epsilon\sqrt{JS}+C\epsilon^2 J^{51/100}\sqrt{JH}.
                                                                            \tag{2}
$$
The amplitudes of the separate $P_i$ need not be small. The point is to charge the aggregate load on the linear term and only individual loads on the quadratic error.

For a single step, freeze all coefficients of each real component of $g(x,\cdot)$ at $x$ in the two-sided Gram calculation of [LM (3)](motion152i.md). The constant term is $g(x,y)g(y,x)$ and the derivative terms of order $k\ge1$ have absolute sum in expectation bounded by
$$
                      \sum_{k\ge1}\frac{\epsilon^{2k}}{k!} C^k J^{k-1} S
                        \le C\epsilon^2 S .
$$
Indeed the first matched edge costs $S$ and each further match costs $O(J)$ by bounded multiplicity. The factors outside $P_i(y)$ have norm at most one and are never differentiated. More explicitly apply the polynomial with argument $\partial_x/\beta$ to the feature of $\exp(\beta x\cdot y)$, and the reversed frozen polynomial with argument $\partial_y/\beta$ to the other feature. Leibniz gives the indicated products of derivatives at $y$ and $x$ with no derivatives on the coefficients. The feature pairing integrated against the positive closing kernel with the spatial half weights is nonnegative. Apply this at finite periodic volume, then take the local limit. Summing the components proves $-E[g(X_0,X_1)\cdot g(X_1,X_0)]\le C\epsilon^2 S$.

Put $b_h=C\min(\epsilon\sqrt{hH},\Lambda)$ using PA (5). The fourth norm of each change in $P_i,W_i$ over at most $h$ steps is at most $b_h$. Write the summand as $L_i(x)(P_i(y)-P_i(x))$ for a linear map $L_i$ Lipschitz in $P_i,W_i$ on the unit balls. Its change has fourth norm at most $Cb_h$. Thus
$$
 \begin{aligned}
 \|g(X_0,X_h)-d(X_0,X_h)\|_2&\le C b_h^2,\\
 \|d(X_0,X_{2h})-d(X_0,X_h)-d(X_h,X_{2h})\|_2&\le C b_{2h}^2
                                                   \quad(2h\le J).
 \end{aligned}                                                             \tag{3}
$$
For the second, freeze all maps at the initial point and telescope the changes. Every error is a product of two changes. Since $|d|^2=-g(x,y)\cdot g(y,x)+|g(x,y)+g(y,x)|^2/4$, the one-step second norm of $d$ is at most $C(\epsilon\sqrt S+b_1^2)$.

The second difference in (3) is **odd** under reversal of the whole $2h$ block. Split the full $d$ down to individual steps dyadically. At each level apply PA (4) to these consecutive equal blocks, and apply it once to the individual steps. The norm to pay besides $C\epsilon\sqrt{JS}$ is at most
$$
 C\sum_{h=1,2,4,\ldots,J}\sqrt{J/h}\,
        \epsilon^2\min(hH,J^{102/100})\le C\epsilon^2 J^{51/100}\sqrt{JH}.
$$
This includes the final replacement of $d$ by $g$. Sum the two geometric tails on either side of $J^{102/100}/H$. This proves (2).

## 2. The long sides

At fixed $u$ take axis 1 as time on $[u,u+J]$. At position $v$ on axis 3 let $P^0_v$ denote the straight length-$J$ path in direction 3. For $P_v$ use the average obtained by first going $i$ steps along 2, then $k$ along 4, going straight along 3 for $J$, then reversing the detour at the far end. Here $0\le i,k<H$ independently and uniformly. For $W_v$ from the position zero on axis 3 to $v$ use the identical averaging prescription for a length $v$ path. Every individual average has squared loads $O(H+J/H^2)=O(H)$ from the ends and long runs. Under changes of row by at most $J$ the fourth norm costs $O(\Lambda)$ by comparison to the straight sides and rectangles with the time rails. For $P_v$ averaged also in $v$,
$$
                              S\le C(J/H^2+H/J).                           \tag{4}
$$
The long runs have individual edge probabilities at most $H^{-2}$ and total length $J$. Each end is in its own transverse section at position $v$ or $v+J$, and the load within one such section has squared sum $O(H)$ before averaging in $v$.

In this gauge the square equals $P^0_v(y)\overline{P^0_v(x)}$, with $x,y$ the two end rows. The initial connector can be replaced by the path along 1 to the common root in this row followed by $W_v(x)$ for $O(\Lambda^2)$ error in second norm, retaining the small imaginary part by Hölder. Write
$$
 B_t=P_v^0(t),\quad A_t=P_v(t),\quad E_t=(B_t-A_t)\bar B_t,\quad t=x,y.
$$
Thus $A_t=(1-E_t)B_t$ and $\|E_t\|_4\le C\Lambda$. Expansion gives
$$
 \operatorname{Im}(B_y\bar B_x)
     =\operatorname{Im}(A_y\bar A_x)+\operatorname{Im}E_y-
                      \operatorname{Im}E_x+O_2(\Lambda^2),                 \tag{5}
$$
where $O_2$ bounds second norm. Indeed $B_y\bar B_x$ differs from one by $O(\Lambda)$ in fourth norm. The first term after transport and averaging over $v$ is exactly (2) up to the common root rotation. The subtraction inside $g$ has zero imaginary part.

## 3. The two end corrections

It is essential to handle both extra terms in (5). At either time $t$,
$\operatorname{Im}E_t=\operatorname{Im}(B_t\bar A_t)$. For a fixed detour $(i,k)$ take **axis 3** as time on $[v,v+J]$. In this temporal gauge $B_t=1$, and the corresponding word in $A_t$ equals $P(X_0)\overline{P(X_J)}$, where $P$ just goes $i$ along 2 then $k$ along 4 at the given first coordinate. Thus the desired imaginary part is that of $P(X_J)\overline{P(X_0)}$. It transforms at the near end. For $t=y$ the old rule transports from that end back down the original time rail to row $x$ before using the common connector. This rail must be included when changing frames.

Hold $v,i,k$ fixed and average over **$u$**. On the near 3-cut the first coordinate varies over $u$ or $u+J$. Use the common root at first coordinate zero on this cut, with the path to each start in direction 1 averaged by the same two-direction detour prescription as in §2. Prepend the straight 3-line from the original root. This changes each old connector by $O(\Lambda)$ in fourth norm by sorting, including the old time rail. The small factor in (5) makes the replacement error $O_2(\Lambda^2)$. The comparison can be done before gauge fixing, since each expression transports the same based loop and norms are gauge invariant. The new $W$ satisfies the individual hypotheses of (2) as before. The new $P$ has squared loads $O(H)$ individually and $S\le C H/J$ in aggregate by disjoint first coordinates. Its fourth-norm motion is $O(\Lambda)$ by two coordinate rectangles. Thus (2) applies again. Average the bound over $v,i,k$. No cancellation between the two corrections is presumed.

Combining (2), (4) and (5) gives
$$
       \|C_0\|_2\le C\big[\epsilon J^{1/3}
              +\epsilon^2 J^{51/100+5/6}+\epsilon^2 J^{102/100}\big].
$$
Since $51/100+5/6-999/1000<7/20$, this proves (1). All averages here are finite word averages on the original measure. Neither the crossings nor the reversal sums use independence of nearby loops. The argument has not bounded an individual unsmeared square at the power in (1).
