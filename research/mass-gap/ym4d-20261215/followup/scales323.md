# MS323. Reflections at intermediate lengths

2 January 2027 UTC. Working extension by OpenAI Codex of [ET323](electric323.md) at 5ba6f5da3. Independent verification open. Same pure four-dimensional SU(2) periodic Wilson law and normalizations. All references of the form ET (number) are to that note. The Pei comparison plays no role here.

## 1. Result and prices

For each fixed $0<\nu\le1/7$ and even spatial side in the indicated range I obtain, for all seven nontrivial spatial center characters,
$$
 \boxed{\quad \beta^{1.99}\le s\le\beta^{15/7-\nu}
     \quad\Longrightarrow\quad
 0<s E_\chi\le\beta^{-\nu+o(1)} .\quad}                                \tag{1}
$$
Thus $Z_{s/2}\ge8-o(1)$, and ET (1a) holds on this range. In particular the [ordinary first crossings](frontier142.md) satisfy
$$
                       \limsup_j\frac{\log b_j}{\log(2j)}\le7/15 .    \tag{2}
$$
Indeed use $\beta=(2j)^{1/(15/7-\nu)}$ and then send $\nu$ to zero. There is no assertion at the endpoint exponent in (1), no uniform threshold for varying $\nu$ and no claim that $b_j$ diverges.

The idea is to compare products over one scale at a time. For two unit quaternion transports $U,V$ on a length-$l$ slab, with identical base endpoints and each reversed to its adjoint by reflection, ET (2) applied to $q\mapsto UqV^*$ and constant one gives
$$
 \left\|\prod_{i=1}^n U_i-\prod_{i=1}^n V_i\right\|_2
                     \le\sqrt n\,\|U-V\|_2                            \tag{3}
$$
for successive translates, $n$ even or one, $nl$ below the period. This includes comparing a pair of consecutive copies of one rule to a single rule on their union. Tangential links on common cut planes are allowed, since they are exactly the integration rows in the operator product. No estimate uses this for a slab rule depending on links **beyond** either end. Use the straight fallback at zeros in each polar transport, and identity for a polar loop.

The following two choices will be used separately to bound the squared norm of a planar rectangle of the grid transports ET (12), with longest side $\le CW$. Keep the same grid $r\sim_2\beta^{.44}$ throughout. Use dyadic floors for $B,h$. Write $(w,b_*,a)$ for their exponents in the order $W,B,h$ and $\gamma$ for the desired saving.

| $w$ | $b_*$ | $a$ | $\gamma$ |
|---|---|---|---|
| $8/7$ | $5/7$ | $2/7$ | $1/7$ |
| $1$ | $2/3$ | $1/3$ | $1/3$ |

Both $h$ divide $r$ and $B$. All $\lesssim_*$ terms use ET §2 with arbitrary power slack. When using short strips below of size $\beta^{1-\theta}$, replace $.996$ throughout the definition of the regular sets by $1-\theta$ for $0<\theta<.01$. ET §9 proves exactly the same estimate since it only uses $C\beta$ lengths. Take $\eta$ sufficiently small compared with $\theta$ and the requested slack. Use a fixed integer $p\ge100/\theta$ in all fixed polar polynomials, making their regular radial errors $O(\beta^{-30})$. This choice is uniform over the two comparisons. The final strips use an additional polynomial of degree growing with $\log\beta$ as in ET (17).

## 2. Connectors and their first two hits

Work in a three-dimensional row. A connector to be averaged will have length $O(b)$ inside a coordinate box of comparable dimensions, with $O(\log\beta)$ runs, for dyadic $r\le b\le B$. Construct two arms from the two prescribed points to the same independent uniform point of the box. Each arm uses independent uniform intermediate points on scales $1,2,\ldots,b/2$ doubling, in cubes of radius the scale about its starting point clipped to the box. Join by coordinate runs, with the same order of axes for reflected copies. Reverse the terminal arm. A center constrained to a face or boundary causes no problem since each clipped interval still has at least a fixed fraction of the scale many sites.

When an arm starts on a prescribed line of $h$ sites, take all its random centers at scales $j\ge h$ about the **base of the line**, regardless of the starting member. This permits the same choices there across all members. In particular if the starts are first joined by the straight rails to their base, their paths to the scale-$h$ point differ by $\lesssim_*\delta_h$ on the regular set, $\delta_h=\sqrt{h/\beta}$. The rest can be identical. This observation applies at either or both ends. It does not require the entire connector to be inside an $h$ box.

For an arm segment at scale $j$ the load on one link is at most $C/j^2$ and the total load is $O(j)$. Indeed each run uses two independent transverse coordinates with probabilities at most $C/j$ each, allowing a constant at the first scale. The previous point at the scale-$h$ switch is still sampled at comparable width. When averaging a starting line the individual link bound at $j<h$ gains $\min(1,Cj/h)$ from localization. For a start uniform on a side-$b$ square it gains $\min(1,C(j/b)^2)$. Hence squared loads summed over an entire arm are $\lesssim_*1,1/h,1/b$ for a point, line, square respectively. These are upper bounds with absolute weights and need no cancellation. A uniform straight longitudinal run over a side-$b$ square of positions has squared loads $1/b$ as well.

We will use the following improvement to ET §3. For a fixed-degree product expanded into such paths, including a bounded number of those uniform straight runs of length $b$, take two independent draws of the whole list of occurrences. The second moment of their number $I$ of matching pairs of unoriented occurrences is $\lesssim_*1$. In fact for segments at scales $j\le l$, $E I_{jl}\le Cj/l^2$ by the load bound of the larger and the length of the smaller. Deterministically $I_{jl}\le Cj$ by bounded multiplicity within one segment. Treat a uniform straight run as scale $b$. Sum the second norms over $O(\log^2\beta)$ pairs. Correlations between segments within a draw do not enter. This calculation also works when a starting line member is held fixed.

Consequently the derivative cost of order at least two for any one such factor at $\tau=1/\beta$, or a fixed multiple, is $\lesssim_*\beta^{-2}$, even at irregular inputs. In the ordered occurrence count of ET §3 take **two** matches first at cost $O(E I^2)$ and bound each further match by $Cb\log^C\beta$. The exponential series sums since $b\le B$. Use the tangent extension there, $g\mapsto g(3-|g|^2)/2$, allowing up to three hits on an occurrence at bounded cost per hit. The fixed polynomials have bounded absolute coefficient sums depending on $p$. A repeated power of a mean is expanded with separate averaging indices. The bound uses just the marginal load of each segment in each copy.

## 3. Comparing narrow and wide rules

For $x$ transport let $Q_x$ be the product of the thin one-step rule of ET §4 using width $h$. Take wide longitudinal intervals of length $b$, transverse offsets either a line of $b$ points or a square of $b^2$, with coordinate end rails $D_u$. Use the polar mean $U$ there. We claim that
$$
        \left\|\prod_{i=1}^k U_i-Q_x(0,kb)\right\|_2^2
                      \lesssim_*\beta^{-\gamma},\qquad kb\le CW .     \tag{4}
$$
It suffices to prove this for dyadic $k$ by binary decomposition and triangle.

Form the groups of $h$ positions as in ET §4. Use the connectors of §2 in the transverse three-dimensional row between the two lines. At one step, the two rails have changes $\lesssim_*\delta_h$, and now the **variation** of the aligned words is $\lesssim_*\delta_h$ too, by coupling their two outer arms only up to the first common choices. Each separate connector has squared loads $\lesssim_*1$. Its squared change costs $\lesssim_*1/\beta$ by ET (3). The weighted mean with arbitrary frozen unit rails costs $\lesssim_*1/(\beta h)$ by the two line bounds. Thus ET (4), then ET (2) over $b$ steps, compare the two products of thin rotations in the moving frame of that group at squared cost
$$
                  \lesssim_* b/(\beta h)+ b h^2/\beta^2.             \tag{5}
$$

For the group side replace its thin product by the polar mean over the same $h$ positions for the whole $b$ interval. In merging two length-$j$ means, the old and new rules differ by $\lesssim_*\max(j,h)/\beta$ in second norm. Indeed the offset paths on both halves have deviation $\lesssim_*\delta_{\max(j,h)}$ from straight by ET (23) on the regular set. The same-label average differs from the product of averages by a covariance and the polar changes are quadratic. Apply (3) to repeat this merge over the $b/(2j)$ successive pairs. Sum the norms over dyadic $j$. The squared replacement cost is at most
$$
             \lesssim_* \max_{1\le j\le b}
                      \frac b j\frac{\max(j,h)^2}{\beta^2}
                \lesssim_* b(b+h^2)/\beta^2 .                        \tag{6}
$$
The old direct sum would have paid $b^2 h^2/\beta^2$.

Restore the coordinate rails to the group bases and take the polar mean of the group frames as in ET §4. This costs $\lesssim_* b/\beta$ in norm by covariance and radial error, since the frames and the wide transports vary by $\lesssim_*\delta_b$. Use ET (2) for the $k$ length-$b$ slabs with this common moving frame. Its two final endpoint changes to identity cost $\lesssim_*\delta_b$. The resulting squared upper is
$$
                 \lesssim_* B/\beta+W/(\beta h)+W(B+h^2)/\beta^2 .
$$
This proves (4) for either row of the table. The thin offset direction is free. In particular (4) applies with $b=r$ to the straight runs of the planar grid, including the endpoint corrections of ET (12) at cost $\lesssim_*\delta_r$ in norm.

## 4. Fitting a long transport to the row of the other transfer

Take the wide square in $z,t$, longitudinal direction $x$, and use the three-dimensional $x,z,t$ row of the $y$ transfer. Consider $k$ consecutive intervals of length $b$ with $k$ dyadic and $k b\le CW$. Use $b=B$ or, for remainders, $r\le b<B$ with $k=1$. At a joint replace $D_u$ by the §2 averaged connector $C_u$ from the base point to square position $u$. Use the same box for all $u$ at that joint with $x$ extent at most $b/4$ to each side and all dimensions comparable to $b$, symmetric in $x$ for an internal joint. At an external end use the corresponding inward half only. Use exactly the same $C_u$ in the two adjacent blocks at a shared joint. A single block initially carries the polar unit of
$$
                  \operatorname{avg}_u C_u L_u (C'_u)^*               \tag{7}
$$
where $L_u$ is the straight longitudinal transport and primes denote the far end.

**Comparing slabs without leaking through a cut.** For any such list of connectors at an end put $M=\operatorname{unit}\operatorname{avg}_u C_uD_u^*$. For the comparison only, replace $C_u$ by $M^* C_u$ in (7). At shared ends these corrections cancel exactly in products of polar units on the regular set. The adjusted block differs from the original wide rule $U$ in norm by $\lesssim_* b/\beta$ there. Indeed the relative factors $M^* C_uD_u^*$ differ from identity by $\lesssim_*\delta_b$ and their mean differs by $\lesssim_*\delta_b^2$ since their individual radial losses are of that order and the mean is real positive. Their covariance with the $\lesssim_*\delta_b$ variation of $D_uL_u(D'_u)^*$ has the claimed price. All the means to be normalized have norm at least $1/2$.

For a slab of $m$ blocks let $V_m$ be the product of these adjusted units with inward end boxes and symmetric internal boxes. It uses only that slab, and under reflection gives the adjoint. The opposite orientation uses exactly the reflected box prescription, including the coordinate orders in §2. Take polar units of the **adjusted** means, with straight fallback at a zero, so reversal holds on every field. Compare $V_1$ with $U$, then $V_{2m}$ with the two adjacent copies of $V_m$. Only the two blocks at the middle cut can change in a merge. In each of them either adjusted rule is within $\lesssim_* b/\beta$ of the same wide rule. Outside the regular set all rules are bounded. Applying (3) at each doubling and summing the second norms gives
$$
                  \|V_k-\prod U_i\|_2^2\lesssim_* k b^2/\beta^2 .      \tag{8}
$$
In particular this does not apply (3) to a single block with a two-sided box at its outside ends.

For motion in $y$, return to **unadjusted** (7), using $N_p$ instead of polar unit, except on the first and last blocks where the means remain linear. At the two external ends use a width-$h$ line in $x$ with **positive** offsets and straight rails from the base. Replace the corresponding $C_u$ by the §2 connectors from member $i$ or $j$ of that line to $u$. For these two ends only, the box can extend freely in both $x$ directions, since this observable is used on a $y$ row. The connectors, including the common choices starting at scale $h$, fit as $h=o(r)$. Write $f_{ij}$ for the product between the line members and $F$ for its mean closed with the rails as in ET (4). At internal joints the $M$ factors in $V_k$ cancel. Comparing only the two exterior blocks and ignoring negligible radial errors gives
$$
                      \|F-V_k\|_2\lesssim_*\delta_b .
$$
This also works for $k=1$, with both ends in one block. Keeping the interior fixed and coupling the external choices as in §2 shows that the variation of the closed words over $i,j$ on regular rows is $\lesssim_*\delta_h$.

## 5. The cost of differentiating the row

Use unit frozen coefficients $c_i,e_j$ in $G=\operatorname{avg}_{ij} c_i f_{ij} e_j^*$. Set $A=h^{-1}+k/b+k/\beta$. With the tangent extension the claimed regular bound is
$$
 S_{1/\beta}(G)\lesssim_* A/\beta+
               k/\beta^2+(A/\beta)^2+(k/\beta)^3 .                   \tag{9}
$$
For $f_{ij}$ without averaging replace $h^{-1}$ by one. For all rows the crude cost is $\lesssim_* k/\beta$ by §2 and ET (5), since $k\le CW/B+1=o(\beta)$, each block costs $\lesssim_*1/\beta$, and each link occurs in the supports of a bounded number of blocks. The two exterior averages factor if $k>1$ and the joint average has the same load bounds if $k=1$. The crude bound alone in place of (9) would fail.

**First derivatives at shared ends.** Terms differentiating a straight run, a terminal arm from the square, or the exterior line arms cost $\lesssim_* k/b+1/h$ in squared norm before division by $\beta$, by §2 and bounded overlap. It remains to treat the arm from the point base at each internal joint. It has squared load only $O_*(1)$ before cancellation.

Fix one of its segments at scale $j$ and one differentiated coordinate of a link $e$. For the final segment to the common point use the direct $\lesssim_*1/b$ squared-load bound, since its scale is comparable to $b$. For any earlier segment extend the prefix through **one more** segment, ending at an independent point at the next scale. Call the prefix $P$ and the remaining transport $T$. Here the derivative is taken only on the selected segment. The imaginary quaternion $\xi_P=(\partial P)P^*$ depends only on choices through the selected segment since the next segment cancels in it. Its magnitude is bounded by the occurrence count on $e$ in that segment. In particular it is independent of the **next point** and of all later averaging choices, at fixed field.

Replace $P$ in $\xi_P P T$ by a prescribed coordinate path to that next point. The error is $\lesssim_*\delta_j$ times the occurrence count by regularity within a box of side $Cj$. The remaining path times $T$ now depends only on the next point and later choices, including the other arm. Its mean is within $\lesssim_*\delta_j$ of $C_u$ by the same comparison without derivatives. Thus for this part of the derivative
$$
           \partial C_u=\xi C_u+O_*(\delta_j p_{e,j}),\qquad
           \xi=\operatorname{avg}\xi_P,\qquad
           \sum_e p_{e,j}^2\le C/j ,
$$
where $p_{e,j}$ is the segment load. The same $\xi$ works for all $u$. The first term cancels **exactly** between the adjacent blocks by left and right equivariance of their maps and the common unit rotation generated by $\xi$. This cancellation is valid on a linear end block too. The remaining squared norm per scale is $\lesssim_* \delta_j^2/j=1/\beta$ up to power slack. Sum in norm over scales and in square over the bounded overlap of joints. This proves the first-order part of (9).

**Two derivatives.** The entire sum for lists of length two confined to nearby blocks costs $\lesssim_* k/\beta^2$. To specify the split, group ambient coordinates into longitudinal bins of width $b$, extending the end bins to include all exterior supports. Each bin touches a bounded neighborhood of factors. Two bins are near if their neighborhoods, each enlarged to include both neighbors of every touched block, intersect. For any near pair only a bounded number of factors need be differentiated. ET (5) on this fixed cluster with §2 for same-factor double hits gives $\lesssim_*\beta^{-2}$, using the crude single-factor first bounds for hits on distinct factors. There are $O(k)$ such pairs.

For separated bins, at a fixed input the two differentiations act on disjoint consecutive subproducts with an undifferentiated gap or shared boundary. Split the product around these neighborhoods, keeping the two factors of every touched internal joint together. No occurrence of either coordinate is lost. Thus the mixed derivative is the product of the two local first derivatives with contractions on either side and between them. The first-order argument bounds the sum over bins of the squared norms of those **local** derivatives by $\lesssim_* A$ before division by $\beta$, since it never used a contraction outside the enlarged neighborhood. Summing over all separated pairs gives $\lesssim_* (A/\beta)^2$. Splitting into separate differentiated factors before using the two joint cancellations could instead cost $k^2/\beta^2$.

For orders at least three use the assignment bound of ET (5). Terms with two or more hits in any one factor cost in total $\lesssim_* (k/\beta^2)\exp(O_*(k/\beta))$ by §2. The remaining terms have at least three single hits and cost $\lesssim_* (k/\beta)^3$ by the exponential series. This proves (9).

## 6. Planar rectangle estimate

Apply ET (4) on one $y$ step with both rail changes and closed-word variation bounded by $\lesssim_*\delta_h$. Individual $f_{ij}$ have mean squared change $\lesssim_*1/\beta$ by ET (3) and (9), since $k/b\le CW/B^2+1/r=O(1)$ and $k^3\lesssim\beta^2$. The crude all-row estimate handles irregular pairs. Propagate by ET (2) with the two thin $y$ rotations through at most $CW$ steps. Use (8) and the endpoint comparison to return to the wide rule on bottom and top, then (4) to return to $Q_x$. The resulting squared price including all steps is
$$
 \lesssim_* B/\beta+ W/(\beta h)+ W(B+h^2)/\beta^2
 +W\left\{(k/b)/\beta+k/\beta^2+(A/\beta)^2+(k/\beta)^3\right\}.      \tag{10}
$$
For $b=B$ use $k\le CW/B$. For dyadic remainders $b<B$, $k=1$, so $1/b\le1/h$. All powers in (10) are at most $-\gamma$ by the table. In its first row the three limiting powers come from $W/(\beta h),WB/\beta^2,W^2/(\beta B^2)$. They are all $-1/7$. In the second row those powers and $Wh^2/\beta^2$ are $-1/3$.

Split any horizontal length divisible by $r$ into dyadic multiples of $B$ and dyadic remainder pieces down to $r$. Use identical $Q_y$ on every shared vertical side so those factors telescope. Thus ET (8) holds with squared cost $\lesssim_*\beta^{-\gamma}$ on these rectangles. By (4) replace all four sides by the planar $P$ products of ET (12) on the grid for lengths divisible by $r$, with the same price. The straight grid run comparisons also hold against the **bare** length-$r$ wide units, omitting the two endpoint fans. Their cost is $\lesssim_*\delta_r$ in norm by ET §6.

## 7. Closing the winding

We detail how to preserve the better power when the fallback is needed. Put $\alpha=1/7$, choose arbitrarily small $0<\theta<\min(.01,\nu/4)$ and let $\Lambda$ be a multiple of $r$ comparable to $\beta^{1-\theta}$. In each positive half of the winding use long strips made of $m$ consecutive short strips of equal length $\Lambda$, where $m$ is the dyadic floor of $\beta^{1+\alpha}/\Lambda$. Thus $m\lesssim\beta^{\alpha+\theta}$. Use (15)–(19) of ET with the changes below.

On a strip of either length take the ET §7 planar path average with the ET (12) polynomial edges. At the edges of a strip keep the planar fans inside its own longitudinal extent. This is possible with boxes of dimensions comparable to $r$ and leaves the straight-run comparison valid. Use one rule per vertex and orientation within that strip. The vertical jumps are internal so their positive transverse offsets fit. Average the prescription with its reflected reverse across the longitudinal midpoint of the strip. This ensures that the polar unit of the average is a reversible slab rule for the $x$ transfer. Denote the symmetrized long mean by $Y$ and the short means by $Y_j$.

As common comparison $S$ take the product of the **bare** polar wide rules of length $r$ on the base. It exactly concatenates and reverses under this reflection, since its rails are in $y$. Dropping the horizontal runs to the base, with vertical joins telescoping as in ET §7, and removing the two endpoint fans gives
$$
 \|Y-S\|_2^2\lesssim_*\beta^{-\alpha},\qquad
 \|Y_j-S_j\|_2^2\lesssim_*\beta^{-1/3} ,
$$
where $S_j$ is the corresponding part of $S$. Use the two rows of the table respectively. For the reflected averages these estimates follow by reflection of the whole law, so no negative offset has to be compared to a positive one on the same vertical side. The costs $S_{\tau'}(Y),S_{\tau'}(Y_j)\lesssim_*\beta^{-1}$ on the regular set follow from ET (6), (13), (15), also for $\tau'=\beta^{-1}\log^C\beta$. There are at most $O(\beta^{8/7-.44})=o(\beta)$ grid edges per path. The short-strip radial defect $1-|Y_j|^2\lesssim_*\beta^{-\theta}$ follows as in ET (14), (16), including both reflected recipes compared to the same microscopic run.

Take $U=\prod_j N_p(Y_j)$. In comparing to $S$ use (3) on the **polar units** of the short means. Each differs from $S_j$ in norm by at most twice the distance of $Y_j$ to $S_j$, even with straight fallback. Replacing polar by polynomial costs $O(\beta^{-30})$ per strip on regular rows. Hence
$$
 \begin{split}
  \|U-S\|_2^2&\lesssim_* m\beta^{-1/3}+\beta^{-20}
                         \lesssim_*\beta^{-\alpha},\\
  1-|U|&\le\beta^{-20},\qquad
  S_{\tau'}(U)\lesssim_*\beta^{-1+\alpha+\theta}
       \qquad\text{on regular rows}.                                \tag{11}
 \end{split}
$$
Indeed $2\alpha+\theta<1/3$. Summing the individual second norms directly would not suffice. The derivative estimate uses bounded overlap at the cuts and ET (5).

Write $w_0=|Y-U|^2/4$ and form $Z$ by ET (17) with this $w_0$. Then $Ew_0\lesssim_*\beta^{-\alpha}$. The Taylor estimate of ET (18) now gives
$$
 S_{\tau'}(Z)\lesssim_* \beta^{-1}+
             {\bf1}_{w_0>1/128}\beta^{-1+\alpha+\theta} .
$$
In detail, from second degree up the bound in square root is $O_*(\beta^{-1+\alpha+\theta})$, smaller than $\beta^{-1/2}$. In degree one the coefficient of the more expensive $U$ is negligible below the threshold. Attenuate by
$$
             Z'=(1-\beta^{-1+\alpha+2\theta} w_0)Z .
$$
This scalar change costs $o(\beta^{-1})$ in squared derivative norm by ET (5) and the bounds just given. At fixed multiples of $\tau$ one has
$$
 |Z'|^2+S_{\tau'}(Z')\le1+O_*(\beta^{-1})\quad\text{on regular rows},
 \qquad E(1-|Z'|^2)\lesssim_*\beta^{-1+2\theta}.
$$
The extra $\theta$ absorbs the power slack at large $w_0$.

Use complete long strips first. In the residual length use at most $m$ more short strips with just $N_p(Y_j)$, including a final shorter grid strip, then a straight microscopic remainder below $r$. For a grid strip of one or two cells one can take normalized grid edges directly. The residual cost on each half is $\lesssim_*m/\beta+r/\beta$, with negligible radial loss. Reflect the half as in ET §8. The augmented squared-norm product estimate there now gives the regular derivative cost in expectation
$$
 \lesssim_*(s/\beta^{1+\alpha})\beta^{-1+2\theta}
                       +m/\beta+r/\beta
               \lesssim_*\beta^{-\nu+2\theta}.                       \tag{12}
$$
The actual product stays within $o(1)$ in second norm of the unit-half replacement. All strips are confined to the original plane and their longitudinal cuts. Apply the collective plane cutoff, square averaging, three reflections and Perron limit of ET §8. The seven trials retain a constant norm floor. Their Dirichlet costs are $\lesssim_*\beta^{-\nu+2\theta}/s$. The spectral infimum is independent of $\theta$, so choosing it for each desired power slack proves (1).

## 8. Boundary of the argument

In (10) the two prices $WB/\beta^2$ and $W^2/(\beta B^2)$ compete. Their larger exponent, minimized over the width, is $(4w-5)/3$ at $b_*=(w+1)/3$. Paying for the possible fallback in (12) also uses $Ew_0$. With a final side exponent $2+c$, the present powers require $c<w-1$ and $c<(5-4w)/3$ for a strict gain. Equalizing gives $w=8/7$. This restriction comes from using one backup length. Several lengths can separate the derivative costs of the different failures. Even an arbitrarily large fixed power would still miss a logarithmic continuum tuning. Neither (1) nor (2) establishes the survival of a local state or the energy lower bound in the contract.
