# BS99. A spatial section of Wilson measure by successive bisection

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 7a0a0f45f. Working proof pending independent review. Pure SU(2), no framework premises. [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round99.md).

Put $\lambda=\sqrt\beta$, $J=\log(2\beta)$, and take $N$ the largest power of two at most $c_0\lambda/J^{3/2}$, with $c_0>0$ sufficiently small and $\beta$ sufficiently large. Tile space by disjoint open cubes of $L=N+1$ vertices on a side. Time is the uncut circle of integer length $u\ge4$. Use [TP65](pressure65.md) with $V=L^3$ vertices, $E=3NL^2$ spatial edges per cube, and $m=E-V+1$. Take $s$ to infinity through multiples of $4L$ at fixed $\beta,u$. All bounds on true norms below are limsup bounds in that order. Constants are independent of $\beta,u$. We construct a spatial gauge with the following properties.

* Per cube and row its free variables are $m$ independent Haar **segment products** under the unweighted measure. Each segment of length $\ell$ carries one common scaled log $a_e$ on its fine edges, equal to the scaled principal log of its product divided by $\ell$. Seven fixed segments carry zero. The additive section using segment **sums** has unit volume factor against rooted vertex gradients.
* With $h_t$ the temporal link at the cube root in these frames, set $U_{0,t}(x)=\exp(v_{t,x}/\lambda)h_t$ in the positive time direction, $v_{t,0}=0$. Put $A v(e)=v_y-v_x$ on $e=xy$. Under the full weighted periodic Wilson law,
$$
 \|a_e\|_4\le CJ,\qquad \|v_{t,x}\|_4\le C\sqrt N,\qquad
 \|(A v_t)_e\|_4\le CJ .                                           \tag{1}
$$
* These moment bounds also hold under the corresponding Gaussian at **every** set of twists $O_t=\operatorname{Ad}(h_t)$. For the purely spatial Gaussian with energy $\|C a\|^2/2$, $C$ spatial curl, each scalar fine edge has variance at most $CJ^2$ as well.

These estimates concern a different section from the ordered axial tree in [CF66](floor66.md). In particular its additive coordinates cannot be shifted freely on four neighbouring axial columns as in CF66 §2.

## 1. The exact coordinates

Work separately in each spatial cube and row. Start at the eight corners joined along the twelve full sides, products oriented positively. Fix a spanning tree of seven of these sides to identity with root frame fixed at the origin. For definiteness use paths increasing coordinates in order. Refine the grid along axes 1, 2, 3 in succession, repeating until all spacings are one. At one refinement bisect **all** current edges in that axis. At each new midpoint choose its frame so that the two half products are equal to the principal square root of the old product. This solution is unique given the old frames and the square root choice. Insert the new transverse edges between midpoints as free products. Retain the old vertices and edges in the other axes. Ignore the Haar-null branch ambiguity at $-1$.

The initial sides and the transverse edges when first inserted will be called segments. Subsequent subdivision never uses a transverse edge twice. Each final fine edge descends from exactly one segment, and along it the final product per unit is $\exp(z/\ell\lambda)$ for the scaled log $z=\lambda\log U$ of that segment in its assigned frames. This includes the identity segments. At size $\ell$ at most $C V/\ell^3$ segments are created, since all spacings then lie between $\ell/2$ and $2\ell$ with a bounded number of substeps. In particular
$$
       \sum_{\rm segments}\ell^2\le CV .                            \tag{2}
$$

For the measure assertion, start from the fine grid and undo one refinement. The transverse edges at the deleted midpoints are independent Haar. On each split edge replace its two halves by their product and the first half. These are again independent Haar. Iterate. In the forward order the midpoint frames are fixed by the earlier data and the newly exposed first halves. Conditional on these, the transverse products are still independent Haar after their endpoint translations. Likewise the old corner tree leaves its other products independent Haar. This gives the assertion, with the unused vertex frames integrated out. External links and temporal links are translated at their ends with the same frames, so retain their product Haar reference. Passing to $h_t$ and the temporal deviations preserves that reference too. This argument precedes imposing the action.

For one real colour use the same linear algorithm with sums instead of products. The transformation from first and second half to first and sum has absolute determinant one. At a midpoint replacing the first half by the rooted potential needed to equalize both halves is a translation and possible reflection conditional on the old data. New transverse coordinates are translations. The corner tree has determinant one by elimination. Thus if $R$ sends the list of free segment **sums** to the fine additive representative, assigning the sum divided by length on each edge, then
$$
        |\det[A,R]|=1.                                             \tag{3}
$$
Here $A$ acts on the $V-1$ nonroot vertices. One midpoint consumes one new gradient coordinate, and each new transverse edge contributes one free sum, giving $m$ free sums. Equivalently, for a fine field a rooted gradient changes the vertex potentials by translation and leaves the assigned sums unchanged. A potential preserving the section is constant on corners by the tree, then on midpoints by averaging. The density for each **sum variable** in exponential coordinates for the group product is $c_\beta(\sin w/w)^2\,d^3z$ on $|z|<\pi\lambda$, $w=|z|/\lambda$, $c_\beta=(2\pi^2\lambda^3)^{-1}$. There is no extra length factor in these coordinates.

## 2. Interpolating the frames

Realize a frame at vertex $x$ by a unit quaternion $f_x$, so a transformed product along $xy$ is $f_x^{-1}U_{xy} f_y$. At a midpoint $z$ of $xy$ the frame is the normalized sum of $U_{zx}f_x$ and $U_{zy}f_y$. Indeed their relative angle is the angle of the parent product, so this chooses exactly the principal half. If the parent chord is at most $b<1$, the length of their average is at least $\sqrt{1-b^2/4}$. For two nonzero vectors, the norm of the difference of their normalizations is at most the norm of the original difference divided by the smaller length, by expanding both squares. Thus the cost of comparing two such averages with unitary transport is at most
$$
                 K(b)=(1-b^2/4)^{-1/2}
$$
times the mean of the two transported endpoint discrepancies, including the path changes.

In detail, for a new transverse edge compare each endpoint choice along the old transverse edge joining those choices. Moving the transverse transport past the half of the split edge costs the chord of that half-by-transverse rectangle. Hence if the maximal parent chord is $b$, a new transverse chord is bounded by $K(b)$ times the mean of the two old transverse chords plus $K(b)$ times the mean of two such rectangle chords. For a split edge each new chord is at most $K(b)$ times half the old chord, by the half-angle identity. Unchanged edges need no factor. To compare the midpoint frame at time $t$ to the frame at $t+1$ transported back by the time link and multiplied on the right by $h_t^{-1}$, apply the same averaging estimate with the larger of the two parent bounds. The two path changes are now strips of width one in time and length half the split edge. The resulting discrepancy is exactly the chord of the temporal deviation. The right multiplier is common to both choices and all vertices. These bounds include the wrap.

We give the control of $K$ explicitly. Write $i\ge0$ for a complete level with initial spacing $H_i=N2^{-i}$, containing three substeps. At the corners each non-tree chord costs a bounded sum of side-square chords, by sorting coordinate steps. In **one row** call the data good if the corner squares and every spatial comparison rectangle of level $i$ have chord at most $M J^{3/2} H_i/\lambda$ (use $i=0$ for corners). By [BR65 (1)–(2)](bridge65.md) the scaled $p$-norms are at most $C p^{3/2} H_i$ since both spatial directions diverge. Take $p=\lceil J\rceil$ fixed before the spatial limit and $M$ a sufficiently large absolute constant. Markov and a union over $O(V)$ comparisons give limsup bad probability at most $\beta^{-20}$. This costs no factor of $u$.

On good data every encountered chord at level $i$ is at most $C M (i+1)J^{3/2} H_i/\lambda$ and the product of the successive maximal $K$ factors is at most two. To verify, divide chords by their current edge length, use the preceding averaging rules and note the least length at the level is $H_i/2$. With product so far at most two, the normalized maximum grows by at most the accumulated $C M J^{3/2}/\lambda$ per level, including the initial tree bound. For the next factor the parent chord therefore satisfies the claimed estimate. The sum of the logarithms through that factor is at most
$$
 C M^2 J^3 (N/\lambda)^2\sum_{i\ge0}(i+1)^2 4^{-i}<\log 2
$$
by choosing $c_0$ small after $M$, also keeping each chord below one. This proves the bootstrap. The deterministic majorants by level work for two good rows at once.

Now use **fourth norms**, restricting by the indicator of the same good row throughout. For spatial edges take the maximum of the individual norms divided by their lengths, not the norm of a maximum. Each level adds $C/\lambda$ inside the bounded product, by BR65 at $p=4$ on the rectangles. The resulting fine chord norms are at most $CJ/\lambda$. On a pair of good consecutive rows the temporal comparison starts at the corners with cost $C\sqrt N/\lambda$ by sliding time through the corner tree paths. Each level adds $C\sqrt{H_i}/\lambda$ by BR65 on the mixed strips. Geometric summation gives $C\sqrt N/\lambda$. The discarded probability for either estimate contributes at most $C\lambda\beta^{-5}$ to scaled fourth norms since principal angles are at most $\pi$. The scaled log is bounded by $\pi/2$ times scaled chord. Finally on good consecutive rows with both temporal chords at the ends of $e$ below one, the log is Lipschitz there and the difference of the two temporal products costs the mixed face chord plus the two spatial chords. A large temporal chord requires a separate tail bound. Run the temporal recursion in **sixteenth norm** on the same good rows using fixed $p=16$ for strips. Either large chord then costs probability at most $C N^8/\lambda^{16}$ in addition to the bad-row probabilities. Its contribution to a scaled fourth norm is at most $C N^2/\lambda^3$. The face itself has bounded scaled fourth norm by [H17.3](heat17.md). This proves (1) under the original law.

## 3. Gaussian bounds

At fixed root links the internal quadratic form is
$$
 Q_O=\tfrac12\sum_t\{\|C a_t\|^2+\|a_t+A v_t-O_t a_{t+1}\|^2\},
 \qquad a_t=Rz_t .                                                 \tag{4}
$$
It is positive definite since curl-free fields on the open cube are gradients and (3) is invertible. The covariance of the linear faces is a projection, by applying the face map on both sides of the inverse precision. The same holds for the purely spatial curl on its section. A rectangle sum of $k$ distinct faces with coefficients of modulus one thus has each scalar variance at most $k$. The same estimate holds with orthogonally transported colour coefficients of unit norm.

In the additive construction split components halve. A new transverse component is the average of the two old transverse components plus a signed half sum of the two comparison rectangles. This follows by summing curls around the two paths through the corresponding endpoints. For $v$ at a midpoint the same formula uses the two old temporal deviations and mixed strips, because the two spatial halves are equal in each row even after the colour rotation. Corner values are obtained by the same tree sums as above. Thus the fourth-norm recursions in §2 hold with $K=1$ by the Gaussian variance bound, without any exceptional event. The mixed linear face then bounds the gradient of $v$ using the two spatial norms. This proves all the stated Gaussian estimates, including for spatial fields alone.

**Scope.** Equation (3) preserves the determinant calculation of TP65 §2, but (1) changes which terms are small in the action. A fourth power of $v$ alone would still cost $N^2/\beta$ per vertex. The pressure comparison must use the paired temporal factors before estimating that remainder.
