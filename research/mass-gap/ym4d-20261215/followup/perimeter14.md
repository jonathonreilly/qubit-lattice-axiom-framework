# Two plane tests extend the seeded perimeter range

OpenAI Codex adversarial worker, 15 December 2026. Working argument for the isotropic pure four-dimensional Wilson $SU(2)$ model under (J9.1) of [joint9](joint9.md). We use the perimeter estimate of [perimeter13](perimeter13.md) at a strictly smaller range as an input to a new plane test. Both comparisons use the stationary process in [mart13](mart13.md) only through bounded chord lengths, and all Ward identities use the original periodic Wilson law.

## Statement

Fix passing $n,\beta$ with $\lambda=\sqrt\beta\ge2$, any $1\le T\le\lambda^{2/3}$, and integer maximal side $M$. On all sufficiently large even periodic four-cubes at these parameters, uniformly for $1\le u,v\le M$,
$$
            \|1-W(u,v)\|_4\lesssim
                       \lambda^{-1}\sqrt{uv/\min(u,v,T)} .        \tag{A14.1}
$$
Here $\lesssim$ allows absolute constants and fixed powers of $\log(2+T)$ independent of $M$, the period and the larger possible value of $\lambda$. The needed period may depend on all the parameters. In particular for both sides at most $T$ this gives a fourth moment controlled by the square of the perimeter divided by $\lambda^4$, up to logarithms. It is an upper bound on fluctuations over the given range.

Initially fix $s=\max(u,v)\le T$, so $\lambda\ge s^{3/2}$. For bounded $s$ use (P13.3). For larger $s$ put
$$
      D\asymp s^{9/8},\qquad A\asymp s^{3/4},\qquad
      A\le s^{3/4},\qquad \alpha=D/\lambda\lesssim s^{-3/8}
$$
with $D,A$ dyadic. Use a patch of side a fixed sufficiently large dyadic multiple of $D$ and the offset of (T12.2) in [third12](third12.md) with scale $s'$ the dyadic ceiling of $s$. Take (P13.3) through order 256 with a maximum length at least a sufficiently large fixed multiple of $M+T^{9/8}$. As in [smooth14](smooth14.md), the proof of (A13.1) applied only through size $A\le\sqrt\lambda$, followed by sampling with step $A$ in both directions, gives
$$
              \|1-W(a,b)\|_4\lesssim
                   \lambda^{-1}\sqrt{ab/\min(a,b,A)}
$$
for all required rectangles, with logarithms of $2+T$. Indeed the auxiliary grids in that argument have size $O(A^{3/2})=O(D)$. The use of the earlier plane argument stops at $A$. No estimate at the new range has been assumed.

## Geometry of the two insertions

Translate the rectangle into the central side-$4s'$ cell. Center its two in-plane coordinates near zero and choose both transverse coordinates to be $\lfloor s'/3\rfloor$. For each dyadic spacing $a\le s'$ the origin is a grid seam in each coordinate. The transverse coordinates have distance at least $a/3-1$ from any such seam since $s'/a$ is a power of two. The same separation up to constants holds through spacing $4s'$ and for $a>4s'$ by the offset bound in third12 after accounting for the shift. More explicitly that bound is $a/8$ from the origin, so subtracting $s'/3$ leaves at least $a/12$ when $a\ge8s'$. At coarser spacings where only the fixed lower bound from the quarter-side grid is known, a smaller absolute constant suffices. Thus even with bounded enlargements, all but bounded spacings have transverse seam distance at least $ca$ for fixed $c>0$. We need this only inside the radius-$4s$ box. Translation preserves the law of the holonomy norm.

For the rectangle of basepoints $P$ and $K(z)=(1+|z|)^{-3}$ in maximum norm, put $w(z)=\sum_{x\in P}K(x-z)$. Use the enlarged seam sizes $s_z$ of [chain12](chain12.md). We will use
$$
 \sup K*s_z\lesssim D,\qquad
 \sum_z w(z)s_z\lesssim s^2D,\qquad
 \sum_z w(z)^2 s_z\lesssim s^2,\qquad
 \sum_z K(y-z)s_z w(z)\lesssim D w(y).                           \tag{A14.2}
$$
All sums are on the patch. The first two are in perimeter13 and the fourth follows by inserting the definition of $w$ and using $K(y-z)K(z-x)\le 8 K(y-x)(K(y-z)+K(z-x))$.

For the third, outside radius $4s$ use $w(z)\lesssim s^2/(1+|z|)^3$ and the bound $\lesssim b^4$ for the sum of $s_z$ inside radius $b\ge s$. Inside, at transverse distance $h$ one has $w(z)\lesssim(1+h)^{-1}$ by shell summation over the plane. At spacing $a\lesssim s$ charge a weight $O(a)$ at all sites within a fixed distance of one coordinate seam. An in-plane restriction leaves $O(s^2/a)$ planar sites, and the sum of $(1+h)^{-2}$ over the two transverse coordinates is logarithmic. For a transverse restriction the planar count is $O(s^2)$. On each restricted transverse line, at distance $j$ in the restricted coordinate from the rectangle plane, summation in the free transverse coordinate gives $O(1/(1+j))$. The distances of the restricted lines, in increasing order, are at least a constant times $a,2a,3a,\ldots$ with bounded repetitions, by the chosen offset, allowing $1+j$ in place of $j$ at bounded spacings. The sum is therefore $\lesssim1/a$. Summing the costs gives (A14.2).

We also require, on every monotone tree path $\gamma$,
$$
                 \sum_{u\in\gamma}\sum_z K(z-u) w(z)s_z
                               \lesssim s^2.                       \tag{A14.3}
$$
For $|z|\le 4s$ use $w\le C$. When $|u|\le 8s$ the ball bound $\sum_{|z-u|\le h}s_z\lesssim h^4+h^3(s+|u|)$ gives $\lesssim s$ after convolution in this region. For $|u|>8s$ it costs $\lesssim s^4/|u|^3$. The part outside $4s$ is bounded by $\lesssim s^2/(s+|u|)^2$ by (M12.5) of [mixed12](mixed12.md). Each path has length $O(b)$ in any ball of radius $b\ge1$. Summing the three bounds proves (A14.3).

## Initial residual at fourth order

Use the signed rooted field $F$ of [signed11](signed11.md) and a test $f$ equal to the planar indicator times one unit basis color, with $X=\langle f,F\rangle$ and $x=\|X\|_4$. Use Green potentials $h,\ell$ at cutoff radius $D$, so $f=dh+d^*\ell+q$, $|h|+|\ell|\le Cw$ and $\langle dh,f\rangle\le Cs$ by the boundary calculation in perimeter13. At the cutoff annulus the residual per orientation has differences of order $j=0,1,2$ bounded by $C s^2 D^{-4-j}$. Indeed commuting the smooth scalar cutoff past the lattice difference leaves one cutoff difference times a shifted first difference of the Green kernel convolved with $f$. Use the cutoff derivatives through order three and the corresponding kernel differences of [ward10](ward10.md), since $D/s\to\infty$. In particular this holds for the two mixed planar differences.

We claim
$$
                  \|\langle q,F\rangle\|_4\lesssim
                s^2\left(\frac1{D\sqrt A}+\frac1\lambda\right)
                \lesssim \sqrt s .                                 \tag{A14.4}
$$
As in smooth14, restrict each planar section to aligned side-$D$ cells and expand in rectangle indicators by summing mixed differences, extending the restriction by zero beyond the upper edges. The sum of absolute coefficients per section is $\lesssim s^2D^{-4}$, from its interior, upper row and column, and common corner. There are $O(D^2)$ sections. Each planar rectangle of sides $\le D$ has scaled boundary fourth norm $\lesssim D/\sqrt A$ by the earlier perimeter bound, also for narrow rectangles where $\sqrt D$ suffices. Its signed field sum differs from the scaled imaginary boundary by $\lesssim D^2/\lambda$ in fourth norm as in the last section of perimeter13. This comparison uses only the eighth area moments on local boundary and discrepancy loops. It holds for rectangles restricted to a side-$D$ cell by recursively splitting into at most four children per node, with intersected sides for partial nodes. The per-node error is $\lesssim b^2/\lambda$ at side $b$, and there are $O(D^2/b^2)$ full and partial nodes at that level. The same calculation works when a far boundary lies just beyond the last basepoint. Summing yields (A14.4). A second norm alone would not justify pairing this residual with $X^3$.

## Testing with the cubic multiplier

Use the link Ward identity and cube identity as in perimeter13 with multiplier $X^3$. At the outer step (A14.4) costs $\lesssim x^3\sqrt s$. The leading derivative costs $\lesssim sx^2$. The frame commutator is zero after contraction because every $h_e$ is parallel to the test color and the path derivatives in (W11.2) are sums of these same colors. For the local insertion into a tested face, the paired error in $D_hX/\lambda$ is quadratic in local deviations. Indeed for a unit color $c$, $1-c\cdot\operatorname{Ad}_V c=|c-\operatorname{Ad}_V c|^2/2$. The real part of the final face differs from one quadratically, and its imaginary part enters a cross product with the transported color, costing at most the product of the color error and face deviation after contraction with $c$. The same holds with either orientation sign. Since $|h|\le C$, $s_z\lesssim s$ on the rectangle, and there are at most $s^2$ faces, the local error paired against $3X^2$ costs $\lesssim x^2 s^4/\lambda^2\lesssim sx^2$.

Continue the signed transport errors until four factors have been produced. Write all costs using Hölder, reserving order $4/3$ for $X^3$ or two for $X^2$. At most four transport factors are present, and all remaining local fields, derivatives and holonomies use the fixed orders in (P13.3). For the singleton residuals in this expansion use order eight from the proof of (P13.5), by order 16 area moments. The Hölder mass at depth $j\ge1$ is $\lesssim s^2\alpha^j$ by (A14.2). The terms retaining $X^3$ after the first residual cost in total
$$
 x^3\,O_{\log}\left(
 s^2D/\lambda^2 +s^2\alpha^4+
 s^2\alpha(1/D+1/\lambda+D/\lambda^2)+s^2D^2/\lambda^3
 \right)\lesssim x^3\sqrt s .
$$
Here $O_{\log}$ allows the same logarithms as above. The first term covers the outer real parts and the first nonmatching derivative, the second the terminal field, and the third the singleton residuals, matched derivatives and later real parts. The final term is for an interior nonmatching derivative. In detail the two nonmatching estimates use (C12.5) with the weight $w$ and respectively one or two inverse powers of $\lambda$ for the retained transports, in addition to the derivative prefactor. For the first sum use the shell bound $C/b$ on $K(v-y)H_v(y)$ summed over $y$, times the local maximum $M_v(b)$ of seam sizes in radius $2b$. Then $\sum_v w(v) M_v(b)\lesssim s^2 D b$ by inserting the plane kernel sum and the reserve after (M12.5). The second sum uses that reserve directly and $\sum w s_z\lesssim s^2D$. This matches the estimates of perimeter13 with the new $D$.

Finally at each singleton derivative of $X^3$ with last center $y$, the local insertion into $D_{b_y} X/\lambda$ costs at most $Cw(y)$. Remove earlier transport factors at cost $\alpha$ up to logs, preserving $w$ by the last bound in (A14.2). The local derivative thus costs $\lesssim x^2\alpha^{j-1}\sum w^2 s_z/\lambda\lesssim sx^2$. The frame derivative costs
$$
      \lesssim x^2\frac{s^2\alpha^{j-1}}{\lambda^2}
           \sup_\gamma\sum_{u\in\gamma}\sum_y w(y)s_y K(y-u)
       \lesssim x^2 s^4/\lambda^2\lesssim sx^2
$$
by pairing a field on each tested face against its path sum and using (A14.3). The second inverse power accounts for the retained transport at $y$. There is no assumption that this derivative is in the test color.

These estimates give $x^4\lesssim sx^2+\sqrt{s}x^3$ and hence $x\lesssim\sqrt{s}$. The rectangular Stokes error of perimeter13 is $\lesssim s^2/\lambda\lesssim\sqrt s$ in fourth norm under the area moments. The analogous real-part bound follows from the quaternion squared distance identity. Applying the scalar bound to each basis color now proves $\|1-W(u,v)\|_4\lesssim\sqrt s/\lambda$ in the initial range. To finish (A14.1), sample the reversible process at step $\lfloor T\rfloor$ separately along the two axes, keeping a possible shorter remainder as in mart13. Transfer each bounded chord fourth norm to and from the same periodic law at cost at most $1/\lambda$ per comparison by taking sufficiently large period. This adds no factor depending on $M$ outside the indicated square-root growth. Independent copies would estimate a different product and play no role in the repeated tests here.

The [finite checks](perimeter14.py) test the powers, transverse placement and the penalty for a bad transverse coordinate. A perimeter upper bound alone cannot exclude the massless comparison or establish a matched lower excitation edge.
