# OR66. Conditional Wilson forces with spatially ordered observations

18 December 2026 UTC. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 8a534526f. Working argument on [PA66](pair66.md). [Finite controls](ordered66.py) and [output](ORDERED66.txt). Independent check requested.

Use the same ordinary Wilson circle, $\beta\ge1$. Let $\delta=\mathcal I/N$. Order the $N$ spatial links arbitrarily, and put
$$
 \mathcal H_i=\sigma(\mathcal D,X_1,\ldots,X_i),\qquad
 J_{\rm ord}=\frac1{\beta N}\sum_i E|E(u_{A,i}-u_{C,i}\mid\mathcal H_i)|^2 .
$$
Subscripts on $X$ here index **links of the starting row**. The final link in each prediction, including its actual value, is retained. In left frames the two forces use the same three tangent coordinates. Uniformly in all sizes and orders,
$$
 \boxed{\quad
 J_{\rm ord}\le C\delta(1+\log_+(1/\delta))^3,\qquad
 J_{\rm ord}\le C .
 \quad}                                                             \tag{1}
$$
The first expression is zero by continuity at zero. This controls predictors with extensive position-dependent data. For example, a positive fraction of the links can have the whole remaining region outside that fraction available in advance. One cannot place **each** link last for the same charge.

At fixed $\beta$, PA66 (3) already gives $O_\beta((1+\log B)^3/B)$. On [JT65 §2](joint65.md) and [LP65 (1)](long65.md) for $B\ge 4M$ and $s$ as in JT65 (1), it gives
$$
            J_{\rm ord}\le C\frac{(1+\log(B M^3))^3}{B M^3}.
                                                                    \tag{2}
$$
Use $k=\lfloor d/2\rfloor$ in PA66 (3). Then $G_{2k}/N\le C M^{-3}$. The small-$\delta$ bound is increasing near zero. This estimate has no fixed comparison floor. The force with all the starting links supplied at **every** site has mean square $j(0)/(2\beta)$ in these units by FL64 (3). That larger quantity still has the square-root estimate in terms of $\delta$. Equation (1) does not give (2) for it.

## 1. A variational estimate without cross derivatives

Fix a unit imaginary quaternion $e$ and write $D_i$ for differentiation by the left rotation $\exp(he/\sqrt\beta)$ on link $i$ at $h=0$. Write $\ell_A=\log k_A$, $a_i=D_i\ell_A$, $c_i=D_i\ell_C$ and $w_i=E(a_i-c_i\mid\mathcal H_i)$. These scalar symbols are local to this note.

For real bounded $\mathcal H_i$-measurable $b_i$ Lipschitz in this one rotation with $|t D_i b_i|\le1/2$ a.e., apply the triangular substitution $S$ rotating each link by parameter $tb_i$ evaluated on the original row. Its Haar Jacobian is $J=\prod_i(1+tD_i b_i)$. Indeed integrate out the last link first, using on each circle fibre the increasing degree-one change in angular coordinate, and proceed backwards. No regularity in the preceding links is needed. In [PA66 (1)](pair66.md) take $U=V$ the pullback by $S$ with multiplier $\sqrt J$. This yields
$$
 \begin{aligned}
 \mathcal I
   &\ge E[\log J+2\ell_A(SX)-2\ell_A(X)]\\
   &\ge t\sum_i E b_i w_i
            -C t^2\sum_i E (b_i^2+|D_i b_i|^2).                     \tag{3}
 \end{aligned}
$$
For the second line the second derivative of the action along the simultaneous fixed-speed paths is bounded by $9\sum b_i^2$, as in TW66 §3. Also $E D_i b_i=-E b_i(a_i+c_i)$ by integration in $X$ with both steps fixed. The original conditional log density has precisely these two contributions. This proves (3) with **only the diagonal derivatives**. The difficulty in using the unordered vector is the Jacobian.

## 2. Uniform regularity in one rotation

The following estimates are given in detail because a crude derivative bound grows with $\beta$. Drop the index $i$. The unconditional law satisfies
$$
            E \exp(\kappa(a^2+c^2))\le C                            \tag{4}
$$
for absolute $\kappa>0$. For $a-c$ use [TW66 (6)](twist66.md) on the two arcs to the opposite row, with no $Y$ retained. For $a+c$ shift the starting link in the **full** integral. Its log weight has this derivative and second derivative bounded by 18 in scaled units. Thus each sign of each combination has moment generating function at most $e^{9t^2}$, for all $t$. Integrate Gaussian tails and use Cauchy. In particular $E w^2\le C$, and summing in three directions gives the second bound of (1).

Let $L\ge1$ and call a point good if
$$
            E[e^{\kappa(a^2+c^2)}\mid\mathcal H_i]\le e^L.
$$
The bad probability is at most $Ce^{-L}$. Fix the preceding links, $\mathcal D$, and the rotation orbit of the present link. Use the conditional density $\rho$ along the orbit relative to uniform angle. It is smooth and positive, as is the denominator defining $w$. Write $x_h$ for the link shifted from $x$ at scaled parameter $h$.

At each good point $x$, on the complex disk $|h|\le 4r$, $r=c_*/\sqrt L$ with sufficiently small absolute $c_*$,
$$
    |\rho(x_h)/\rho(x)-1|\le 1/2,\qquad
    |w(x_h)|\le C\sqrt L .                                          \tag{5}
$$
To see this, in the conditional integral leaving the later links and steps unobserved, shift just this link. The density ratio is the conditional mean at $x$ of
$$
       \exp\{h(a+c)+R(h)\},\qquad |R(h)|\le C |h|^2,\quad |h|\le1 .
$$
All touching faces are linear in the rotating quaternion, so the complex sine and cosine expansions at frequency $1/\sqrt\beta$ give the bound, also $|R'(h)|\le C|h|$. In the numerator of the continued conditional mean insert $a-c+O(|h|)$ by the same expansions. At a good point the conditional tail of $Q=(|a|+|c|)/\sqrt L$ is at most $\min(1,\exp(L-\kappa L Q_0^2/2))$ at threshold $Q_0$. Thus $E[(1+Q)e^Q\mid\mathcal H_i]\le C$ uniformly there. Apply $|e^v-1|\le |v|e^{|v|}$ with $c_*$ small. This proves (5), including a nonvanishing denominator. All assertions use the smooth conditional versions from the finite integrals.

## 3. Recover the prediction, including its derivative cost

On each orbit extend $w$ from the good set to $b$ with $|b|\le C\sqrt L$ and $|D_i b|\le C L$. Indeed (5) and Cauchy's derivative bound give this Lipschitz bound for good points within $r$, and the value bound handles more distant pairs. Take the infimum of the good values plus the Lipschitz constant times scaled orbit distance, clip to the value bound, and set zero for an empty good set. This is measurable by compactness and continuity of the finite integrals in the fixed data (the orbit can be scanned by its angle relative to the given point). The derivative agrees a.e. on the good set by differentiation at its density points. Equation (4), conditional Jensen and Cauchy give
$$
       E bw\ge E w^2-Ce^{-cL},\qquad E b^2\le E w^2+Ce^{-cL}.
$$

We claim $E|D_i b|^2\le C L^3 E w^2+Ce^{-cL}$. The bad set already has this bound. For the good part, use a real interval of radius $r$ about each good point. The Taylor polynomial $p$ of degree $\lceil L\rceil$ from (5) approximates $w$ on this interval, in value and first derivative, to $Ce^{-cL}$ (absorb polynomial factors by decreasing $c$). For degree $n$, on the inner half,
$$
   \int_{-r/2}^{r/2}|p'|^2\le C n(n+1)r^{-2}\int_{-r}^{r}|p|^2 .
$$
After scaling to unit radius the symmetric operator $-((1-h^2)p')'$ on polynomials has eigenvalues $j(j+1)$ for $0\le j\le n$ by its triangular action on monomials and integration by parts. Use $1-h^2\ge3/4$ on the inner half.

For clarity on the averaging, partition a scaled orbit of length $2\pi\sqrt\beta$ into equal cells of lengths between $r/8$ and $r/4$. In each cell meeting the good set center this estimate on a good point. The inner half covers the cell, the enlarged intervals have bounded overlap and (5) makes the real weights comparable on each enlarged interval. Multiply the unweighted estimate by the center density, sum, and integrate the conditioning data. Since $n^2/r^2\le C L^3$, this proves the claim. No uniform lower bound on a row density was paid.

Use these $b_i$ in (3) with $t=c_1/L^3$. For sufficiently small absolute $c_1$, the derivative constraint holds and the quadratic cost absorbs at most half the positive main term. Therefore
$$
        N^{-1}\sum_i E w_i^2 \le C L^3\delta+Ce^{-cL}.
$$
Take $L$ a large constant times $1+\log_+(1/\delta)$, or send it to infinity at $\delta=0$, and sum over three directions. This proves (1).

## 4. Test the missing links

The full prediction with $X,Y,Z$ is $m_Y-m$ in FL64. Orthogonal projection reduces it to each of the predictions above. For an arbitrary field there is no inverse bound uniform in the row size even if the field is a gradient. On $N$ independent Haar circles take the gradient of $\cos(x_1+\cdots+x_N)$. Each component has squared norm $1/2$, but integrating any later angle kills it. All orderings retain just $1/N$ of the energy. This is a control on the projection step alone. The Wilson predictor is the derivative of a log ratio of positive mixtures with the same microscopic factors, a further constraint. Neither restoring all later links nor an exponential estimate on the ordered force follows from this control.
