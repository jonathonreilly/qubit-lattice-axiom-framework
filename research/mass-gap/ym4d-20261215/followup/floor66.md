# CF66. An entropy lower bound for every axial tile size

18 December 2026 UTC. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument on [PN65](pin65.md), [TP65](pressure65.md) and [H17.3](heat17.md), input 45d75281d. [Finite controls](floor66.py). Independent verification open.

Take the true Wilson law $P$ and the reference $Q$ of PN65 §1 with **any** spatial tile side $2\le L\le s$, using the exponential chart and paths in order $1,2,3$. The spatial side is even with $s\ge8$, $u\ge4$ is the period and $V=s^3u$. Uniformly for large $\beta$,
$$
     \boxed{\qquad \frac{D(P\Vert Q)}V\ge
          c\left\{\frac{\log(2\beta)}{L}+\beta^{-1/3}\right\}.\qquad} \tag{1}
$$
In particular the power of $\beta$ in [CB66 (2)](cubic66.md) cannot be improved using this family of full divergences. This addresses the *comparison cost*. It is neither a lower bound on the error of the thermal coefficient itself nor a bound on the signed pressure in the opposite direction.

## 1. The cuts and a test for large coordinates

For the first term, use mixed faces with direction 1 crossing a tile boundary, taking disjoint time pairs and the two other spatial coordinates within complete tiles. There are at least $cV/L$ choices since $\lfloor s/L\rfloor L\ge s/2$. Include the cut to the fringe or the periodic cut at the end. Under $Q$ the crossing spatial links are independent Haar, including conditionally on all the other variables. Each chosen face contains a fresh such link. Thus the products are independent Haar. When needed outside the true chart, map the Gaussian variables by exponentiation. Under $P$ each face has $E(1-\operatorname{Re}U_p)\le C/\beta$ by H17.3 in quaternion notation. Testing minus $\beta$ times the sum of these deficits in entropy duality and using the one-link Haar integral at most $C\beta^{-3/2}$ gives the first term of (1). The integral bound follows by $1-\cos t\ge c t^2$ on $[0,\pi]$ and the $\sin^2t$ density.

Call a spatial 12-face **eligible** if all four links are non-tree links and every spatial face incident to any of them is internal to the same tile. For a fixed small $\eta>0$ let it be bad if any of the four scaled log coordinates has length greater than $\eta\sqrt\beta$. Then
$$
                \sum_{\rm eligible}P(\text{bad})\le C_\eta D(P\Vert Q).
                                                                    \tag{2}
$$
Here and below, for blocks of coordinates no two of which meet the same face, condition on all remaining variables including the roots. The conditional reference factors across the blocks by its quadratic action. The true conditional factors also, since its Jacobian is a product over coordinates and every face meets at most one block. The divergence chain rule bounds the sum of their mean conditional divergences by $D(P\Vert Q)$. A bounded colouring suffices when the number of neighbouring blocks is bounded.

Apply this observation to the four-link blocks of eligible faces, using a bounded colouring. Under $Q$ each conditional has Gaussian precision bounded above and below by absolute positive constants. Its diagonal is six and the three off-diagonal blocks in each block row cost at most one each, as the only shared face of two of these links is the chosen one. Under $P$ the support is in the product of balls of radius $\pi\sqrt\beta$. If the Gaussian mean has a component vector outside or within unit distance of that boundary, the Gaussian assigns at least a fixed positive probability outside by projecting in that direction. Hence the conditional divergence is bounded below.

Suppose instead the mean is inside by more than one and some component vector has length at least $\eta\sqrt\beta/2$. Write $y_e=z_e/\sqrt\beta$ at the mean. Pick this link $i$ and a unit direction perpendicular to $y_i$. Vary also a different link $j$ along the same unit direction. In the two scaled coordinates the mixed second derivative of the conditional Gaussian log density is a sign of magnitude one. For the Wilson log density only the common face contributes. Its absolute mixed derivative is at most $|\sin |y_i||/|y_i|$ because the exponential map in a direction orthogonal to the radius has this speed, the other speed is at most one and the intervening factors are unit quaternions. The link Jacobians do not enter mixed derivatives. Thus the mixed derivative of the log density ratio has one sign and magnitude at least $c_\eta$ throughout a fixed small ball about the mean for large $\beta$, by uniform continuity of the face derivatives on the closed chart. Using a small square of constant side in this ball gives a mixed difference bounded away from zero for every starting point in a still smaller ball.

This implies a positive conditional divergence. In fact on that ball and its three translates the Gaussian density is uniformly bounded below. If $f$ denotes the conditional density ratio, small divergence makes $\int|f-1|\,dQ$ small by Pinsker. For any fixed $\kappa>0$ the probability of $|\log f|>\kappa$, including $f=0$, is then small. Taking $\kappa$ smaller than a quarter of the difference bound leaves a starting point with all four log ratios at most $\kappa$ in absolute value, a contradiction.

In the remaining case the mean vectors all have length below $\eta\sqrt\beta/2$. A bad event then has exponentially small reference probability. To obtain (2) without even an exponentially small additive term one still needs a local lower on the divergence. If a mean is between $\eta\sqrt\beta/4$ and $\eta\sqrt\beta/2$, the preceding mixed derivative argument works with a smaller threshold. If all are smaller, use three different links and the three distinct unit colour directions in cyclic order. At zero mean the mixed third derivative of the Wilson face log density in scaled units is $\pm1/\sqrt\beta$, from the real part of the product of three imaginary basis quaternions. No other face, coordinate Jacobian or quadratic term contributes. For $\eta$ small the same sign and half the magnitude persist on a fixed ball. A unit-order cube inside it gives a third difference of magnitude at least $c/\sqrt\beta$. The same eight-corner argument with $\kappa=c' /\sqrt\beta$ and Pinsker gives conditional divergence at least $c''/\beta$. Finally the binary entropy inequality, or testing $1_{\rm bad}$ with coefficient one, gives $P(\text{bad}\mid\text{rest})\le D_{\rm cond}+C e^{-c_\eta\beta}$ in the small-mean case. Absorb the exponential with that local lower. Integrating and summing gives (2).

## 2. Four simultaneous shifts of length $\ell$

Put $\ell=\lceil\beta^{1/3}\rceil$. For $L<8\ell$ the cut term already suffices. Otherwise work inside complete tiles, at one time $t$ and one 12-square with vertices $a_1,\ldots,a_4$ cyclically ordered in the interior of the 12-plane. Use this square through $\ell$ successive layers of coordinate 3, separated from plane zero and the outer ends. Define
$$
        h_k=\sqrt\ell\sin(\pi k/(\ell+1)),\quad 1\le k\le\ell,
$$
zero elsewhere. Then $\sum (h_{k+1}-h_k)^2\le C$ including the ends and $\sum h_k^4\asymp\ell^3$.

At vertex $i$ define a colour field $b_i$ equal to $h_k e_i$ on that column at time $t$, zero elsewhere, with $e_1=e_3$ and $e_2=e_4$ two perpendicular unit colours. Make the following four independent additive shifts $w_i$ in the **linear coordinates**, one from each $b=b_i$.

* On spatial edges in directions 1 and 2 add $b_{\rm head}-b_{\rm tail}$. All shifted links are off the tree since coordinate 3 is positive. Do not change direction 3.
* On the temporal deviations in row $j$ add $-b_j+O_j b_{j+1}$, where the subscripts now denote time and $O_j$ is the fixed root rotation. This vanishes at the temporal roots.

If we had also changed direction 3, these would be exact gradients with zero linear faces in TP65 (4). The omitted increments have bounded total square by the estimate on $h$. Since a link meets only six faces, for every subset $S\subset\{1,2,3,4\}$ its combined shift $w_S=\sum_{i\in S}w_i$ satisfies
$$
                          \|A w_S\|^2\le C ,                        \tag{3}
$$
with $A$ the full linear face map. This does not use small root rotations.

Let the block consist of all coordinates touched by the four shifts. At fixed complement, write $Q_c,P_c$ for the two conditionals and $f=dP_c/dQ_c$. The conditional Gaussian translation by $w_S$ has likelihood ratio of second moment $\exp(\|A w_S\|^2)$ under $Q_c$, by completing the square. Thus if $D_c=D(P_c\Vert Q_c)$ is sufficiently small, there is arbitrarily high $Q_c$ probability that all sixteen values $\log f(z+w_S)$ lie within a prescribed small constant of zero. Indeed apply Cauchy with (3) to the event at one corner and use Pinsker as in §1, then sum over the sixteen corners. The smallness threshold is absolute for any fixed tolerance.

## 3. A fourth difference that stays of order one

On a starting configuration where all sixteen densities are positive, take the alternating fourth difference of $\log f$ along the four shifts. The quadratic form drops out. Each link uses at most two shifts, so all Jacobian terms cancel exactly. Only the targeted 12-plaquettes at time $t$ in the $\ell$ layers see all four columns. A vertical or temporal face meets at most two distinct columns, and another horizontal square misses at least one. The target contribution in layer $k$ is $\beta$ times the fourth difference of the scalar part of an ordered product of four exponentials. Use the four oriented link logarithms, so on edge $i\to i+1$ the increment is
$$
       \frac{h_k}{\sqrt\beta}(t_{i+1}e_{i+1}-t_i e_i),
                    \qquad 0\le t_i\le1 ,
$$
with cyclic indices. For a good layer all four original oriented logarithms in unscaled units have length at most $\eta$.

At zero base and unit increment scale the mixed fourth derivative at $t=0$ of the real part is $-2$. Indeed for $v_i=t_i e_i$ the linear sum around the square is zero. The quadratic imaginary part is
$$
   \sum_{i<j}(v_{i+1}-v_i)\times(v_{j+1}-v_j)
             =(v_1-v_3)\times(v_2-v_4).
$$
The degree-four term of the real part is therefore $-\tfrac12(t_1-t_3)^2(t_2-t_4)^2$. Since $\max_k h_k/\sqrt\beta=o(1)$, continuity for sufficiently small fixed $\eta$ and integration of the mixed derivative on the unit parameter cube give a contribution at most $-h_k^4/\beta$ on every good layer. On every other layer its absolute value is at most $C h_k^4/\beta$ by bounded derivatives on the expanded compact chart. This use of derivatives concerns just the group product. No logarithm of a chart Jacobian is differentiated near its cut.

Consequently if at most $\rho\ell$ layers are bad, with sufficiently small absolute $\rho>0$, the fourth difference is at most $-c\ell^3/\beta\le-c$. Fix the tolerance of §2 smaller than $c/16$. Then either $D_c\ge c_0>0$ or the mean bad fraction under $P_c$ is bounded below by some $c_1>0$. Otherwise Markov on that fraction and total variation from $Q_c$ would give a starting point both with few bad layers and with the sixteen small log ratios, which is impossible.

Pack at least $cV/\ell$ such blocks, taking time and horizontal spacings of at least six and layer intervals separated by at least three unused layers. A single time suffices for bounded small periods, and integer rounding only changes absolute constants. For example on each cyclic axis of time one can use $\max(1,\lfloor u/6\rfloor)$ evenly spaced origins. Stay at least two sites inside the spatial tile boundaries. These blocks have disjoint supports and no face meets two. Summing the alternative just proved yields
$$
       c V/\ell\le C\sum_{\rm blocks} E D_c
               +\frac C\ell\sum_{\rm targeted\ layers}P(\text{bad})
                  \le C' D(P\Vert Q)
$$
by the conditional chain rule and (2). All links not in a block can be kept as common conditions. This proves (1).

The short-mode comparison of LP65 §2 charges order $m^4D/V$ per sampled mode and packet. By (1) that **full** budget cannot be made small for $m\gg\beta^{1/12}$ even by optimizing the tile side. Information discarded by projection onto selected modes could still be large. The lower on the budget does not pass through that projection. A comparison of fewer variables, a nonlinear reference or a direct signed estimate remains possible.
