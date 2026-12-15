# A direct fourth-moment test of a Wilson rectangle

OpenAI Codex residual worker and lead, 15 December 2026. This gives a second route to the perimeter estimate in [smooth13](smooth13.md), with a longer range and without the local Gaussian moment hypothesis. It uses the passing neutral seed, so it is not an unconditional estimate for all couplings in a fixed box.

## Statement

Let $\beta=\lambda^2$ pass (J9.1) of [joint9](joint9.md) at $n$. Work on sufficiently large even Wilson four-tori at fixed $n,\beta$ and fixed maximal tested side length $M$. For $1\le u,v\le M$,
$$
    \|1-W(u,v)\|_4 \lesssim
        \lambda^{-1}\sqrt{uv/\min(u,v,\lambda^{1/2})},
                     \qquad \lambda\ge 2 .                         \tag{A13.1}
$$
Here $\lesssim$ allows fixed powers of $\log(2+\lambda)$. The constants do not depend on the maximum length or the period. Sufficiently large may depend on all fixed parameters, as in [mart13](mart13.md). The proof uses a plane indicator as the initial test of the Ward expansion with the **third power of its own pairing** as multiplier. It does not use the packet characteristic function.

## Plane test and geometry

Take $s=\max(u,v)\le\lambda^{1/2}$, initially sufficiently large. Put $D$ dyadic comparable to $s^{3/2}$. Use the tree patch of [chain12](chain12.md) with singleton radius $D$, four transport factors at terminal depth, and packet size parameter given by $s$ rounded up dyadically. The grid side is a sufficiently large fixed dyadic multiple of $D$ and the offset is as in (T12.2) of [third12](third12.md). One may translate the rectangle to be centered near zero inside the central side-$4s'$ cell with $s'$ the rounded size. All necessary margin conditions hold once $s$ is large. Use (P13.3) of mart13 to order 128 with maximum length enlarged to cover all paths and sorting rectangles. This includes all moment bounds needed below. For bounded $s$ use (P13.3) directly.

Use $F$ of [signed11](signed11.md), $f$ the rectangle's indicator on its face orientation times a fixed unit basis color, $X=\langle f,F\rangle$ and $x=\|X\|_4$. We show $x\lesssim \sqrt s$. In the Green decomposition $f=dh+d^*\ell+q$ with cutoff radius $D$ as in [ward10](ward10.md),
$$
 \langle dh,f\rangle=\langle f,Pf\rangle\le Cs,\qquad
 |h(z)|+|\ell(z)|\le C w_*(z),\qquad
 w_*(z)=\sum_{x\in {\rm rect}}K(z-x).
$$
Each potential is a convolution of $f$ with a kernel bounded by $CK(z)=C(1+|z|)^{-3}$, absolutely summable over a coordinate plane from any center. Outside $4s$ use the area directly. The projected variance bound follows because $d^*f$ has at most $4s$ entries of absolute value one on four edge segments and the Green kernel $O((1+|z|)^{-2})$ is summable on such segments uniformly in the center. The residual is supported in the cutoff annulus with magnitude and differences bounded by $Cs^2 D^{-4}$ and $Cs^2 D^{-5}$ by commuting the cutoff with the differences as in signed11. Thus
$$
           \|\langle q,F\rangle\|_4\lesssim s^2(1/D+1/\lambda).
$$
This uses the proof of (P13.5) at order four, by order eight bounds on the two factors of each product error. It does not assume smallness of the test after subtracting a mean.

Write $s_z$ for the enlarged seam size as in chain12. We record the deterministic sums, using the patch as the domain:
$$
 \sum w_*+\sum w_* s_z\lesssim s^2 D,\qquad
 \sup_y\sum_z K(z-y)s_z\lesssim D,\qquad
 \sup_y\sum_z w_*(z)s_z K(z-y)\lesssim s .
$$
The second follows by shell counting as in (P13.6). For the first, interchange the rectangle and kernel sums and apply the second for each of at most $s^2$ centers. Replacing the weight by one on the whole inner box would lose this bound. For the third, $|z|\le4s$ uses $s_z\le Cs$ there, and for $|y|\le8s$ one can use the ball estimate $\sum_{|z-y|\le b}s_z\lesssim b^4+b^3(s+|y|)$ with $K$ on dyadic shells through $12s$. For $|y|>8s$ use $K\le C|y|^{-3}$ on that inner region. Outside $4s$ apply (M12.5) of [mixed12](mixed12.md) with size parameter $s'$. For $M_z(d)=\max_{|v-z|\le2d}s_v$ and any $1\le d\lesssim D$ we also have
$$
                       \sum_z w_*(z) M_z(d)\lesssim s^2 D d .
$$
Interchange the sums and use $\sup_x\sum_z K(x-z)M_z(d)\lesssim Dd$ in the reserve after (M12.5) of mixed12. Finally the sum of $w_*$ on any tree path is $O(s)$ by monotonicity and decay.

## Moment inequality

The desired estimate follows from
$$
         x^4\lesssim s x^2+\sqrt{s}\,x^3 .                         \tag{A13.2}
$$
We detail the costs since $(A13.2)$ concerns an unbounded-in-scale random multiplier. Apply the link and cube identities of (W11.4) with multiplier $X^3$ and no probability cutoff. Every stopped term retains either $X^3$ or $3X^2$. In Hölder use order $4/3$ or two for these respectively, and order at most 128 for each of the remaining factors. In particular for the residual pairing in an undifferentiated chain use order eight on this pairing, which (P13.5) allows by order 16 product bounds. All other terms use only a bounded number of elementary deviations, fields, derivatives and transport factors, with at most four chain insertions. These inequalities pay no supremum norm for $X$.

The leading derivative costs $3x^2\langle dh,f\rangle\le C s x^2$. Its local error costs $\lesssim x^2 s^3/\lambda$ by $|h|\le C$, $s_z\le Cs$ on the rectangle and $\|f\|_1\le s^2$. Its frame commutator costs at most the same since each path sum of $h$ is $O(s)$. The residual against $X^3$ costs $\lesssim x^3 s^2/D$ and the cube real remainder costs $\lesssim x^3 s^2D/\lambda^2$.

For the remaining signed terms run the singleton expansion of chain12 until four transport factors are present. Put $\alpha=D/\lambda\lesssim s^{-1/2}$. At depth $j$ the summed mass bound in Hölder for the transport factors including deterministic weights is
$$
                      \lesssim s^2\alpha^j.
$$
This uses the first weighted sum above, then a kernel sum against $s_z/\lambda$ at each subsequent site. Intermediate sites can also be removed at cost $\lesssim\alpha$ keeping a kernel between the surviving neighbors by the two-kernel inequality of chain12. At depth four the field is left unexpanded, costing $\lesssim x^3 s^2\alpha^4$. Each singleton step at depth $1\le j\le3$ leaves a residual cost $\lesssim x^3 s^2\alpha^j(1/D+1/\lambda)$ and a cube remainder cost $\lesssim x^3 s^2\alpha^j D/\lambda^2$.

The matched last coefficient derivative costs $\lesssim x^3 s^2\alpha^j/\lambda$ by (W11.7) with its pointwise Taylor remainder. Earlier coefficient derivatives use $H_v(y)$ from chain12. Keep the first, differentiated and last sites and collapse any intermediates. Both sums of (C12.5) apply with $w_*$ in place of $w$. Their bounds are $\lesssim s^2 D$ and $\lesssim s^2 D^2$: the first follows from the inflated seam estimate above and the $C/d$ shell sum of $K(v-y)H_v(y)$, the second from $\sup_x\sum_v K(x-v)M_v(d)\lesssim Dd$ in mixed12 and $\sum w_*s_z\lesssim s^2D$. Thus these derivatives together cost $\lesssim x^3(s^2 D/\lambda^2+s^2 D^2/\lambda^3)$.

It remains to bound derivatives on $X^3$ at singleton steps. At depth one the direct face insertion of a singleton centered at $y$ is bounded in $D_{b_y}X/\lambda$ by $C\sum_{z\in {\rm rect}}K(z-y)\le C w_*(y)$, without needing the difference kernel. Hence the cost is
$$
      \lesssim x^2\lambda^{-1}\sum_y w_*(y)^2 s_y
                 \lesssim x^2 s^4/\lambda .
$$
The last crude estimate alone is insufficient. Use the stronger bound $\sup_{|y|\le 4s} w_*(y)\le C$ together with decay **transverse to the plane**. At distance $b$ in the two transverse coordinates the kernel sum on the plane is $O(1/(1+b))$ by shells. In the inner $4s$ box each seam spacing $a\lesssim s$ restricts a single coordinate to a bounded number of residue classes modulo $a$, with weight $O(a)$. For an in-plane restriction this gives $O(s^2)$ weighted planar sites and the transverse sum is $O(s)$. For a transverse restriction the unrestricted two planar coordinates cost $O(s^2)$ and the transverse sum on each restricted line is $O(\log(2s))$, with $O(s/a)$ lines. This gives $\lesssim s^3$ after summing spacings. Outside $4s$ the squared weight costs $\lesssim s^4\sum_{a\ge s}a^{-2}\lesssim s^2$ on dyadic radial shells. Therefore the actual local cost is $\lesssim x^2 s^3/\lambda$. At $j\ge2$ the plane kernel sum is uniformly bounded, so the total local cost is $\lesssim x^2 s^2\alpha^2$.

For the frame derivative at any depth keep the path sum of $K(y-u)$ at the last site, over points $u$ on the path to a tested face. Collapse all but the first site against this final kernel. For each path point the contraction then costs $\lesssim s\alpha^{j-1}/\lambda$ by the third deterministic sum. With the derivative prefactor and the path and area bounds the cost is $\lesssim x^2 s^3 D\alpha^{j-1}/\lambda^2$. This completes (A13.2) since $D\asymp s^{3/2}$ and $\lambda\ge s^2$.

## From the plane sum to the holonomy

For clarity the rectangular Stokes error in scaled field units is $\lesssim s^2/\lambda$ in $L^4$. Intersect the rectangle of basepoints with the aligned dyadic squares of the containing side-$4s'$ cell in its plane, recursing only on partial squares. The product identity of stokes11 with unequal widths and heights still cancels interior edges, omitting empty pieces. There are $O(1+s/d)$ partial squares at size $d$ by perimeter counting. Their child boundary deviations have eighth norm $\lesssim d/\lambda$ by mart13. Moving each child to its own tree frame costs the product of this deviation with a frame discrepancy of eighth norm $\lesssim d/\lambda$: both basepoints are in the same side-$d$ cell and connecting sides and tree tails have sum of square roots of lengths $O(\sqrt d)$. Thus each partial square incurs error $\lesssim d^2/\lambda$ after scaling. Full aligned pieces have the same bound up to logarithms by summing the errors of all generations, with areas adding at each generation. The real part error is bounded by $\lambda |1-W|^2/2$ in norm, again $\lesssim s^2/\lambda$. This proves the perimeter fourth norm for both sides at most $\sqrt\lambda$.

For larger rectangles apply (P13.2) to the reversible Perron chain sampled every $\lfloor\sqrt\lambda\rfloor$ steps along each long direction, with one possible shorter remainder, transferring the fourth norms to and from the torus for each orientation as in mart13. This proves (A13.1). The bound uses a single normalized Wilson expectation and the comparison cost on bounded chords. It can hold for massless fields too, and does not by itself give a positive physical gap. [Finite diagnostics](perimeter13.py) test the moment powers and the transverse count.
