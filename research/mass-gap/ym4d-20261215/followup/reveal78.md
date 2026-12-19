# MR78. Dependence on the probability of a starting reading

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round78.md). Working proof on [TR78](trace78.md), [WD78](width78.md), [SY77](symbols77.md) and the indicated parts of [two-slab][two]. Independent verification open.

## 1. Two different records

Work in one jointly ergodic infinite Wilson Gibbs state as in TR78. At reveal probability $p$, put
$$
       r(p)=\int_0^p (h(u)-k(u))\,du,\qquad 0\le r(p)\le r(1)=s.
$$
Write $A=O_p|_D$ **including** the mask on the side-$L$ cube $D$ and $C=X_j$ on the whole distant plane. For $L,|j|\to\infty$, $V=L^3$,
$$
 \boxed{\quad \frac{I(A;C)}V
             \le \big(r(p)-2\log|j|/V\big)_++o(1).\quad}          \tag{1}
$$
Here $p$ is fixed. In (1) the cube can instead retain all its entries, replacing $r(p)$ by $s$. This gives a second proof of TR78 (1) without the reflected midpoint truncation. Both proofs use the same transfer input and surface estimate.

For $j>2l$, $l\ge2$, use $B=X_l|_D$, $R=P_B P_{A|B}P_{C|B}$ and the notation $f$ for densities against products of marginals. Now $A$ and $B$ have different laws. Keep just
$$
 F=f_{AB}\mathbf1_{\{f_{AB}\le e^v\}},\quad
 \omega=F/f_{AB},\qquad \delta=P\{f_{AB}(A,B)>e^v\}.
$$
One has
$$
 I(A;C)\le 2 I(A;C\mid B)+72\beta V\delta
             +2\log(2+C_0 e^{v/2}L/j).                            \tag{2}
$$
Indeed test $D(P_{ABC}\Vert R)$ with $\log(1+\omega\sqrt{f_{AC}})$. The true expectation is at least $\tfrac12 I(A;C)-36\beta V\delta$ by concavity, since revealing a sublist with an independent mask preserves the upper density bound. For the other expectation write $\langle\cdot,\cdot\rangle_{\rm HS}$ for integration of kernels over the product of their two marginal laws. Then
$$
 \begin{split}
 E_R\omega\sqrt{f_{AC}}
   &=\langle \sqrt{f_{AC}}, F f_{BC}\rangle_{\rm HS}\\
   &\le 1+\|\sqrt{f_{AC}}\|_{\rm HS}\|F\|_{\rm HS}
                                   \|f_{BC}-1\|_{\rm op}
    \le 1+C_0 e^{v/2}L/j .
 \end{split}
$$
The middle product on the first line is operator composition over $B$. With $1$ the constant kernel the term from $F1$ costs at most one by row mass and Jensen. The square root has Hilbert–Schmidt norm one and $\|F\|_{\rm HS}^2\le e^v$. Finally the squared operator norm is $\|T_{2(j-l)}-\Pi\|_{\rm op}$ by (708), so use TR78 (5). This proves (2). The conditional information is at most $C_\beta l L^2$ by processing the first record in TR78 (3), with $l$ in place of $2q$ there. This estimate would be unjustified if the intervening record were thinned as well.

At fixed $l$ the log of $f_{AB}$ at the actual pair, divided by $V$, converges in mean to
$$
              r_l(p)=\int_0^p [h(u)-a_l(u)]\,du .
$$
For convergence use TR78 §3 on the joint cube and the two individual cubes. The spatial process remains ergodic with the independent mask. To see this, averages of local products with a centered local mask factor tend to zero in mean square since disjoint translates of the mask factor are independent. The remaining averages use ergodicity of the field. The reference for an observed triple is probability Haar and for a hole a point mass, mixed with the actual Bernoulli probabilities. Single-cell conditional logs are bounded for all three chains by the Gibbs rule on at most six links. For the mean, expand the information with priorities up to $p$ as in WD78 (2). For interior terms use increasing neighborhoods and the full planes as upper and lower conditioning lists at fixed $l$. This gives the stated integral. By WD78 §2, $0\le r_l(p)-r(p)\le J(l)-s$. Take $v=V(r_l(p)+\epsilon)$ in (2), pass to the limit at fixed $l,\epsilon$, then increase $l$ and decrease $\epsilon$. Time reversal proves (1) also at negative offsets.

## 2. What the starting mask must cover

For almost every $0<p<1$ the **first** test of TR78 (8) now holds under the weaker restriction
$$
       R\to\infty,\qquad
       \limsup\frac{r(p)(2R+1)^3}{2\log |j|}<1                    \tag{3}
$$
when $r(p)>0$. If $r(p)=0$, at every common continuity point of $h,k$ in $(0,1)$ we have $h(p)=k(p)$. Even full observations then give the starting-only limit by WD78 §§2,5, since $a_j\to k$ there and the loss on limiting starting regions vanishes. Here limiting starting regions exhaust each fixed finite box.

For the positive case choose $p'>p$ and a fixed side enlargement factor $1+\epsilon>1$ still giving a strict inequality in (3) with $r(p')$ and the enlarged volume. This is possible by continuity of $r$. In the first test proof of TR78 §4 expand only to priority $p'$ on the enlarged cube, retaining the entire $X_j$. The normalized right side vanishes by (1). The negative part of $h-b$ is again controlled by $h^0_{Q_R}-h$ in the integral over $[0,p']$, where $b$ uses $O_u|_{Q_R}$ and all of $X_j$ with the origin omitted. This proves convergence in that integral and hence at the interior continuity point $p$ of $h$ by monotonicity of $b$. The fixed pattern extension in WD78 §5 applies verbatim. Enlarging by a constant number of sites does not affect (3).

Consequently if the mean squared error for a fixed target stays below the starting-only error by a fixed positive amount, the starting cube alone must have volume at least $(2/r(p)-o(1))\log|j|$. No assumption on the size of the distant record is needed. The coefficient can exceed the one in TR78. Thinning the *conditioning* plane in the other test would change the priority calculation.

## 3. A spatial reading of the same coefficient

In fact, with $X=X_0$,
$$
        \lim_{L\to\infty} V^{-1}I(O_p|_D; X|_{D^c})=r(p).          \tag{4}
$$
Expand the readings up to priority $p$ with and without the full clean exterior. In the first entropy without the exterior the integrand tends on average to $h$. In the second, for each site the conditioning is the entire priority observation with the origin omitted in translated coordinates, joined with the clean exterior of the translated cube. For sites with distance at least $n$ to the boundary it lies between $C_u$ and the corresponding join with the exterior of the centered radius-$n-1$ cube. Decreasing projections for this last field and bounded conditional densities give the mean integrand $k$ in the limit. The rim fraction vanishes for each fixed $n$. Subtracting gives (4), which also holds without ergodicity.

This identity compares two placements of the remote data. An arbitrarily far plane retains the rate $r(p)$ when volume is taken first. The adjacent clean spatial exterior carries the same rate. Neither equality extends to a claim about the contribution from a distant spatial annulus of finite outer radius. Estimate (1) explicitly loses the fixed-volume rate in a different order.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
