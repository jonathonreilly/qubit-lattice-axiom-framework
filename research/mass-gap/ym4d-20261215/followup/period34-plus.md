# P34+. A perimeter estimate and a longer collar

16 December 2026 UTC. Same-family exploratory extension by OpenAI GPT-6.3 Astra, max. Keep the ordinary circle, $\mathcal R,Z_u$, hypotheses and logarithmic convention of [P34](period34.md). Assume the [DA33.R](divergence33.md) rectangle fourth bound and the angular crossing representation of [AN34 §2](scalar34.md). Take even $n,u\ge4096\lambda^{5/8}$ and assume
$$
 e_u=\beta\mathbb E H_W/(n^3u)\le 9/2+C\log^C(2\lambda)/\lambda^2.
 \tag{1}
$$
P34 §5 then gives $\mathbb E\beta(1-\operatorname{Re}U_p)\le3/4+O_{\log}(\lambda^{-2})$ separately in each orientation. No use is made of the value of the second coefficient.

For any fixed $C_0$, any axis-aligned rectangle of positive integer sides at most $s\le C_0\sqrt\lambda$, with holonomy $W$, we obtain
$$
 \|\lambda(1-W)\|_2\lesssim\sqrt s,\qquad
 \|\lambda(1-W)\|_4^2\lesssim s+s^{7/2}/\lambda .                 \tag{2}
$$
In particular the fourth norm is at most square-root perimeter up to logarithms through side $O(\lambda^{2/5})$. For the normalized heat,
$$
 \log Z_u\lesssim n^3\beta^{-3/5}.
 \tag{3}
$$
Under the full expansion P34.12 of AN34 one further has
$$
 \log Z_u\lesssim n^3\beta^{-1203/1825}
 \qquad(n,u\ge8192\lambda^{401/584},\ n,u\ \text{even}).          \tag{4}
$$
The two estimates are upper bounds on the same genuine normalized trace, including on the flat-neutral space by domination. The larger-period restriction in (4) buys a uniform interval for the pressure integration.

## 1. Angular moments at logarithmic order

Here is the dependence on order needed beyond AN34. In its one-crossing temporal gauge let $X,Y$ be the slices, $Z_e=\lambda\operatorname{Im}(X_eY_e^{-1})$, $A=h(X)\cdot Z$, $B=h(Y)\cdot Z$ with $\ell^2$ norm of the array $h$ bounded by $M$ pointwise. For $p=2j$, $j$ odd, write $x=\|A\|_p=\|B\|_p$. In the mixed $j,j$ derivative of the exponential crossing kernel against the positive return kernel, the singleton term is $-A^jB^j$ and the integrated derivative is nonnegative as in AN34.5. A log derivative of order $k\ge2$ has magnitude at most $M^k$, since the additional factor is $\lambda^{2-k}$ and the two coefficient arrays are frozen on their own geodesics. If $d$ of the $p$ derivative slots are in nonsingleton parts, the number of partitions is at most $\binom pd d^d\le p^{2d}$. Hölder bounds their integrated cost. Hence
$$
 x^p\le j\|A-B\|_p x^{p-1}+\sum_{d=2}^p(p^2M)^d x^{p-d},
 \qquad x\le C(p^2 M+p\|A-B\|_p).
$$
The first term uses the telescoping difference of the $j$th powers. For the second assertion take $x\ge4p^2M$, when the sum is at most $x^p/2$, or use the complementary bound directly.

For a length-$m$ line use the unit color pulled back by the lower prefix along the line. Then $M=\sqrt m$ and $\|A-B\|_p\le C p m^2/\lambda$ by [H17.3](heat17.md) at $2p$ and telescoping the prefixes. The same $C p m^2/\lambda$ bounds the scaled strip linearization error by products of two crossing chords. Use the three colors and $m\le C_0\sqrt\lambda$, then sum up to $s$ strips. For $p$ the first admissible order above $\log(2\lambda)$ this gives
$$
 \|\lambda(1-W)\|_p\lesssim s^{3/2}.                              \tag{5}
$$
The crossing identities used a single normalized law, with the return kernel of the actual period for the chosen axis.

## 2. First comparison on each rectangle

For a common cutoff of radius $R$ the dyadic ceiling of $8s$, use $F_i,B_i,A_i=F_i-B_i$ as in P34 §3, now centering the cutoff on the rectangle. Choose the lower corner of the outer side-$64R$ dyadic cube by an integer shift uniform over $8R$ consecutive offsets in each coordinate around the centered position. These shifts are used only to choose a deterministic coordinate system. Each edge within the active patch has smallest common dyadic side $a$ with $\Pr(a\ge l)\le C/l$ at dyadic $l\le64R$. Thus $\mathbb E_{\rm grid}a^2\le C R$. The link in this frame has second chord norm $O(a/\lambda)$ by [W10.6](ward10.md) and sorting. From (1), [QW21.1 and .8–10](matching21.md), and the uniformly bounded sum of the squared potential weights,
$$
 \mathbb E_{\rm grid}\mathbb E |A_i|^2\lesssim R^{-4}+R/\lambda^2.
 \tag{6}
$$
Indeed the marked insertion and each Hessian term use the expected squared link deviations on a single face. Choose one shift controlling the sum over the at most $s^2$ rectangle faces. Minkowski and Cauchy give
$$
 \left\|\sum_i A_i\right\|_2\lesssim 1+s^{5/2}/\lambda\lesssim\sqrt s .
$$

Let $c$ be the signed boundary, $X_*=\lambda\operatorname{Im}W$ conjugated by the dyadic path to its lower corner, with orientation chosen consistently, and $L_*=X_*-cG\chi\omega$. As in P34, $cG\chi\omega=\sum_i B_i$. To compare $X_*$ to $\sum_i F_i$, intersect the rectangular array of **face bases** with the nested grid in its two axes. A nonempty intersection is a rectangle. At a parent of side $l$, split the intersection successively in the two axes. The parent holonomy is an ordered product of at most four child holonomies carried to the parent corner. For a counterclockwise word from the lower left, a vertical split with left and right loops $A,B$ gives $PBP^{-1}A$ with $P$ the lower side of the left piece, traversed rightwards. A horizontal split with lower and upper loops $A,B$ gives $APBP^{-1}$ with $P$ the left side of the lower piece, traversed upwards. The cut edges cancel exactly. After changing to the child dyadic frames the discrepancy loops have fourth chord norm $O_{\log}(l^{11/9}/\lambda)$ by DA33.R. Indeed the paths to the corners share the prefix to that parent, the remaining segments have length at most $O(l)$ and there are $O(\log(2l))$ segments. The far endpoints of boundary edges need not be in the parent cell. Only the lower corners of the pieces are used for these frame comparisons.

The same fourth bound holds for each child holonomy. The scaled error of adding imaginary parts, including changing the frame of a child, therefore has second norm $\lesssim l^{22/9}/\lambda$ by the quadratic product remainder and Hölder. There are $O((1+s/l)^2)$ occupied parents at scale $l$, and $l\le64R=O(s)$. Sum the errors down to individual faces, obtaining
$$
 \|L_*\|_2\lesssim 1+(s^{5/2}+s^{22/9})/\lambda\lesssim\sqrt s.
 \tag{7}
$$
All constants allow any fixed $C_0$, since the longer period margin fits these patches at sufficiently large $\lambda$.

In a scalar component put $\mathcal L=D_{cG\chi}/\lambda$ with the row taken in that color. The derivative $|\mathcal L X_*|\le Cs$ even for a larger outer grid. For each of $O(s)$ boundary edges in the row, its Green kernel sums to a constant on the monotone prefix and four straight sides forming the support of the differentiated word. Each insertion before multiplying by the scalar coefficients is bounded. The linear and cubic Ward tests, component by component, now give
$$
 \|X_*\|_2\lesssim \sqrt s,\qquad
 \|X_*\|_4^2\lesssim s+\|L_*\|_2\,s^{3/2}+O(\lambda^{-8})\lesssim s^2.
 \tag{8}
$$
For the cubic test, apply Cauchy to $L_*X_*$ against $X_*^2$ and Hölder to the first pair with $p$ from (5). Interpolating the second norm of $L_*$ with its deterministic polynomial bound to $2p/(p-2)$ preserves the asserted upper estimate up to constants. One can add $\lambda^{-10}$ to its second norm before interpolating. For the real deviation $\lambda(1-\operatorname{Re}W)$, its second norm is $\lesssim s^{22/9}/\lambda\lesssim\sqrt s$ by DA33.R and the chord identity. Interpolating with (5) bounds its squared fourth norm by $O_{\log}(s^2)$ as well. This proves the first half of (2) and a preliminary fourth norm $O_{\log}(s)$.

## 3. A second comparison on a larger grid

Repeat §2 with $R$ the dyadic ceiling of $8\max(s,\sqrt\lambda)$. All rectangles in sorting the dyadic links have sides $O(R)$, covered by the first comparison with an enlarged fixed $C_0$. Its second-moment estimate yields expected squared link deviation $\lesssim a/\lambda^2$ at common side $a$ by summing sorted segment costs. The grid mean of $a$ is logarithmic, so (6) improves to $O_{\log}(\lambda^{-2})$. We may also require all rectangle face bases to lie in a common cell of side $O(s)$. For a dyadic side between $16s$ and $32s$ the probability of separation in either varying coordinate is bounded by $2s/(16s)$ when the shift range is a multiple of that side, as here. Restrict the grid average to the good positions and choose one shift controlling the sum of squared residuals. The sum of the $A_i$ now costs $\lesssim s^2/\lambda$ in second norm.

The merge calculation need only run inside that common cell. Apply the preliminary fourth norm in (8), including the real deviation, to every child and discrepancy loop. The cost per parent is now $\lesssim l^2/\lambda$. Summing gives $\|L_*\|_2\lesssim s^2/\lambda$. The real deviation has this second norm by the preliminary fourth norm and the chord identity. The cubic test and interpolation with (5) prove the remaining half of (2).

## 4. Cost of the new trees

Use the entire construction of [P34 §§1, 2, 4](period34.md) at $h=\lfloor\lambda^{2/5}\rfloor$. Inside each rectangular cell in its §2 use a dyadic tree instead of a coordinate-order tree. Embed the cell at the lower corner of a dyadic cube with side $O(h)$ and restrict the increasing paths. They stay inside the cell and have the prefix property of [W11.2](signed11.md). Keep the same priority on connectors. A tree path still has length $O(h)$ and now has $O(\log(2h))$ straight segments. This costs only logarithms in sorting and Green Cauchy. The cell connectivity and conditional Gaussian rank proof are unchanged.

For entropy use a single outer grid of radius $R$ the dyadic ceiling of $16h$, with the cutoff centered on $D$. By the improved estimate in §3 for framed links, grid averaging gives
$$
 \mathbb E_{\rm grid}\sum_{i\ {\rm in}\ D}\mathbb E|A_i|^2
 \lesssim h^4(R^{-4}+\lambda^{-2})\lesssim1 .
$$
Use a shift attaining this bound. For an internal edge of a cell put $a_e$ equal to its common dyadic side in that cell, and put $a_e=C h$ for links across cells. By counting seams there are $O(h^4/l)$ links with $a_e\ge l$ at every dyadic $l\le Ch$. Consequently
$$
 \sum_e a_e\lesssim h^4,\qquad \sum_e a_e^2\lesssim h^5,\qquad
 \|\lambda(1-V_e)\|_2+\|\lambda(1-V_e)\|_4\lesssim\sqrt{a_e}.
$$
For the last estimate discard the shared tree path in the chord and sort the remaining segments using (2). Within a cell the path between adjacent vertices is the unique internal tree path regardless of the point where the full tree enters. For a crossing edge use its full path instead. Changing a face frame from the observation tree to the outer dyadic tree costs $\lesssim\sqrt h/\lambda$ in second norm on the scaled face by (2), sorting and elementary-moment interpolation.

Use P34's $X',L,\Sigma,w_i$. The single-face quadratic Taylor remainder has squared second norm $\lesssim\lambda^{-2}\sum_{e\in\partial i}a_e^2$. Thus
$$
 \mathbb E|\Sigma^{-1/2}L|^2\le C\mathbb E\|dL\|^2
 \lesssim1+h^5/\lambda^2\lesssim1.
$$
For $w_i$, the differentiated Taylor error costs $\lesssim h\sum_{e\in\partial i}a_e/\lambda^2$ in squared coefficient norm since each chord uses $O(h)$ path occurrences, including its prefix. The plaquette frame commutator and four insertions cost $\lesssim h/\lambda^2$ by the elementary moment and (2). Therefore $\sum_i\mathbb E\|w_i\|^2\lesssim h^5/\lambda^2\lesssim1$. This is the second-index curl estimate of P33E.3 with the new path lengths. The entropy and exact-chart step of P34 §3 applies verbatim in powers. In particular the product-chart exception probability times $\lambda^6$ is at most $O(\lambda^6 h^4(h^2/\lambda)^{120})=o(1)$. This proves (3).

Finally replace $(\lambda')^{-1}$ in P34.13 by $(\lambda')^{-6/5}$. With $r=401/584$, $v$ the even ceiling of $4096\lambda^r$ and $\lambda'=\lambda^{8r/5}$ the two costs agree, since $48r/25=401/200-r=2406/1825$. This proves (4). For the independent-circle estimate in P34 §6 replace $H_*$ by either applicable log-heat bound. All comparisons inside a tile concern the original one-circle law. Changing a dyadic shift supplies no independent copy. The massless oscillators in P34 pass these bounds since their log heat is $O((n/u)^3)$. The estimate remains extensive in $n$ and supplies neither a matched physical edge nor vacuum uniqueness.

The source scope of P34 applies. Additional main and open-PR searches for Wilson rectangles, perimeter and angular estimates produced no matching result. The literature search included weak-coupling Wilson perimeter bounds. Neither a large-loop asymptotic at fixed coupling nor cyclic-group results were used. The second comparison uses two choices of coordinates at one coupling. Its new input is a moment estimate proved in the first comparison for arbitrary locations, so no conditional estimate at a chosen exterior is presumed. The powers $h^5/\lambda^2$ in the squared derivative and in the quadratic face error remain limiting for this proof.

The separate [high-order argument](period34-high.md) bypasses the mean hypothesis for the rectangle moments. This note retains the two low-moment comparisons and the conditional heat calculation. The lead read both and reran the [finite checks](period34-plus.py) with [this output](PERIOD34-PLUS.txt). No independent or formal verification.
