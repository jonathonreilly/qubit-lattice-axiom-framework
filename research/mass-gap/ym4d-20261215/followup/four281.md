# FP281. Four sign bits at every consecutive interior Wilson step

30 December 2026 UTC. Finite estimate with [CS281 §§1–3](character281.md), [M19.3](map19.md) and [SC280 §§1–2](signs280.md). [Diagnostics](four281.py). Compare the actual lower bound for three bits in [OB281](obstruction281.md). Same-family derivations, no physical gap or independent review.

## 1. A product of signed one-step kernels

Use precisely the ordinary isotropic Wilson SU(2) transfer, Haar and action of CS281. Take even spatial side $s\ge6$, $V=s^3$, $M=2a$, $r=a-2\ge2$ and $Z_M=\operatorname{Tr}R^M$. In the spatial sign group modulo vertex signs, write $\ell(z)$ for the parity of the number of links flipped. This is well defined since a vertex has six incident links. All flats have parity zero since a straight seam has $s^2$ links. Take any complement $H$ to the flats and put $J=H\cap\ker\ell$. A single edge reduced modulo flats has parity one, so $J$ leaves exactly **four** bits.

Independently at each of $r$ consecutive rows choose a uniform character $\chi_i$ of $J$, write $P_i$ for its orthogonal projector and $W_i=|J|P_i$. Form
$$
 Y=R^{3/2} W_1 R W_2 R\cdots R W_r R^{3/2},\qquad E Y=R^a .
$$
No fractional-power sampling is required. In fact with $S_i=(P_i T^3 P_i)^{1/2}$ define
$$
 L=S_1(P_1 T P_2)(P_2 T P_3)\cdots(P_{r-1} T P_r) S_r,\qquad
 Q=\frac{\|L\|^2}{\|L\|_2^2}                                           \tag{1}
$$
with value zero when $L=0$. Polar decomposition on $T^{3/2}P_1$ and $T^{3/2}P_r$ shows that $Y$ has the singular values of $L$ multiplied by $|J|^r/\|T\|^a$, ignoring zeros. The partial isometries act isometrically on the respective endpoint supports. All the middle kernels use **one** true unnormalized Wilson step between the stated character spaces. Each space has four sign bits beside the continuous adjoint row, as in CS281. The characters themselves are external coefficients. The two end factors require three-step kernels. We do not assert positivity of individual matrix elements.

For $D=C\beta^{3/4+9/(2\min(s,M))}$ with a sufficiently large absolute constant, put
$$
 x=D^{22}e^{-2\beta},\qquad u=3V x^4 e^{-2(1.19)\beta}.
$$
For $\beta$ large and $u\le1$,
$$
 \boxed{\qquad
 \frac{E\|Y-R^a\|_2^2}{Z_M}
 \le \epsilon_M=\exp\!\big[C' r(u^2+Vx^6)\big]-1,\qquad
 E|Q-Z_M^{-1}|^2\le 16\epsilon_M .
 \qquad}                                                              \tag{2}
$$
The $u^2$ comes from comparing the full activation pattern at each time, even with no empty rows between projections.

## 2. Overlap at consecutive times

Expand each $W_i$ into its signed flips. By character orthogonality the squared error in (2) sums squared Hilbert–Schmidt norms of all nonzero words $\mathbf z\in J^r$, with one $U_{z_i}$ in place of each $W_i$. Each term divided by $Z_M$ is an ordinary partition ratio with that sequence of seams and the reversed sequence. There are three ordinary steps at each turn. Mark the changed spatial faces $(i,f)$ for $f\in\delta z_i$ in the first half. Let $b$ be the total number. The other half has exactly the reflected marks. As in CS281 §2 every mark costs $\beta$ and deletes that face. This identity is local to the two spatial halves and remains exact with neighboring seams. The outgoing temporal twist at time $i$ has parity $\delta z_i$ around each square.

Connect marks if their time indices differ by at most two and their spatial faces coincide, share a link, or their dual edges share a vertex. The degree bound is absolute. At each time the dual image is an even graph. Hence its intersection with each component is again even and decomposes into cycles. Since the spatial torus is bipartite and $s\ge6$, every component has either four marks, or at least six. Four means a single elementary dual square in one row, corresponding to the four plaquettes through one primal edge.

Consider such a four-mark component. All four prisms of CS281 §2 are available. Their spatial ends are undeleted. A possible preceding twist has zero parity around each of the four faces, or there would be a neighboring mark. Thus the product of twist signs on each prism is still $-1$. Another four-mark component cannot share any of these boundary faces, and the reflected half is out of reach since the turning distance is three. The four prisms share the two central temporal faces with multiplicity four, and their other 32 faces are distinct. The weighted sum of angles with these multiplicities is at least $4\pi$.

For a precise price put $G(c)=c\arcsin c-1+\sqrt{1-c^2}$. For $c=.72,.18$,
$$
 1-\cos\theta\ge c\theta-G(c),\qquad 0\le\theta\le\pi .
$$
The possible minima after subtracting the linear term occur at $\arcsin c$ and $\pi$ (also check zero). At both slopes $c\pi-G(c)<2$. Therefore the total cost in units of $\beta$ on the distinct boundary faces is at least
$$
        .72\pi-2G(.72)-32G(.18)>1.19 .                               \tag{3}
$$
Rational bounds are in the diagnostics. Even the weaker price one follows by Cauchy since the sum of squared multiplicities is 64, and $1-\cos\theta\ge4\theta^2/\pi^2$ up to $\pi/2$ by concavity of sine on the half-angle interval. A larger angle pays one by itself.

If there are $h$ four-mark components, delete just their boundaries in addition to all the changed faces. Use the time-first fold of CS281 with all twists still present on the remaining temporal faces. At most $22b$ faces were deleted on the full circle. Consequently the term for this word is bounded above by
$$
                           x^b e^{-2(1.19)\beta h}.                    \tag{4}
$$
This uses no lower on the distance between consecutive different sign insertions.

## 3. One parity and the depth cost

The complete marks determine the word because $\delta$ is injective on $J$. Fix the components of size at least six and call their total size $B$. At most $B$ times meet those components. At any other time the number of four-mark components is even. Indeed the sum of the corresponding primal edges has the prescribed coboundary and differs from $z_i$ only by a flat modulo vertex signs. The parity of $z_i$ is zero.

There are at most $3V$ possible four-mark components in a row. Dropping incompatibilities, the total for $k$ of them is bounded by $u^k/k!$, by (4). Times with the parity restriction therefore cost at most $\cosh(u)\le e^{u^2/2}$ each. The other times cost together at most $e^{Bu}$. Absorb this latter factor into the larger components. A connected set of size $l$ has at most $3Vr C_0^l$ choices by a rooted walk traversing a spanning tree twice. Summing over subsets of possible larger components now costs at most
$$
 \exp\left(3Vr\sum_{l\ge6}(C_0xe^u)^l\right)\le \exp(C_1 Vr x^6).
$$
Subtract the empty word and use CS281's normalization argument, valid also for singular values of nonsymmetric operators. This proves (2). No independence between consecutive Wilson rows enters. Characters are independently sampled and the **same list in reverse** must be used in the square. For exact evaluations of (1) a mean of $k$ independent lists has mean-square error at most $16\epsilon_M+1/(4k)$. Reusing one list gives no reduction in variance.

At $s=2M$, $M/m\to A_0\in(0,\infty)$ and $\beta\sim c_0\log m$, $c_0=11/(3\pi^2)$ on [UV235](outside235.md),
$$
 ru^2=m^{7-20.76 c_0+o(1)},\qquad rV x^6=m^{4-12c_0+o(1)} .
$$
Both exponents are below $-.45$. By contrast [OB281 (4)](obstruction281.md) gives divergence for three bits at linear depth. The same lower applies at our half-integral positions since the squared word uses only integer separations. In its packing use the consecutive interior positions at distances at least four from the endpoints. Reflected positions have doubled distances and fit the same boxes. Thus within this comparison of independent row characters the fourth bit changes the answer for the unnormalized mean square. The lower does not address individually normalized $Q$.

## 4. How often to impose that bit

Partition time into disjoint blocks of length at most $b_0$. In each block restrict $\bigoplus H$ by **one** parity, the sum of $\ell$ over the block. Use a uniform character on the resulting subspace, replacing the expansion of $Y$ by the corresponding sum over retained words. The same argument with blocks in place of rows costs at most
$$
 \exp\big(Cr(b_0u^2+Vx^6)\big)-1,\qquad b_0u\le1.                     \tag{5}
$$
Indeed a block of size $l$ without a larger component costs $\cosh(lu)$, and there are at most $B$ affected blocks. The even constraint is implemented exactly by averaging two products per block, with and without multiplying every character in that block by $(-1)^\ell$. At physical aspect $b_0=\lfloor m^{.70}\rfloor$ still gives vanishing error. These statements concern the resulting linear word sum and its own normalized largest squared singular value. They impose no parity on the positive Wilson dynamics.

One can also use linear checks across the entire history. The following calculation improves the bound for that case, at the price of nonlocal implementation.

Use the same contacts at separations at most two and the same marked-face bounds as in the one-check-per-time proof. For this paragraph strengthen (3) to $1.195$ by using $G(.72)\le.27288$, $G(.18)\le.01625$ and $\pi>3.14$. Let $G_0=\bigoplus_{i=1}^r H$, and let $B_w$ denote the product with the individual $U_{z_i}$ for the word $w$ as in §2. Summing *all* isolated squares, requiring no parity restriction, gives
$$
 \sum_{w\in G_0}\|B_w\|_2^2/Z_M
    \le \exp L_0,\quad
 L_0=C MV\beta^C(e^{-2(4+1.195)\beta}+e^{-12\beta}).
$$
Indeed each isolated square has $O(MV)$ possible roots. The remaining components have size $b\ge6$, $O(MV C^b)$ choices and weight at most $(\beta^C e^{-2\beta})^b$. These are the same component bounds in both cases. Ignore exclusions in the product over possible components.

Choose $d=\lceil L_0/\log2+3\log_2 M\rceil$ independent uniform binary linear functionals on $G_0$. Each nonzero word survives the common kernel with probability $2^{-d}$. Thus one subspace $K$ of codimension at most $d$ has
$$
   \mathbb E_\chi\Big\|\sum_{w\in K}\chi(w) B_w-R^a\Big\|_2^2/Z_M\le M^{-3}
$$
by character orthogonality on $K$. This keeps at most $m^{4-2(4+1.195)11/(3\pi^2)+o(1)}$ additional bits across the entire history, besides the three flats at each time. The global projection is the average of the original products over all extensions of $\chi$ to $G_0$, by exact cancellation off $K$. It is a correlated sum and need not be a single product or a positive channel. The inverse heat comparison by Hilbert–Schmidt normalization is unchanged. The converse for the same subspace class is OB281 §4.

### A stronger option using only two neighboring spatial plaquettes

Increase the contact radius in space to distance three in the face-contact graph, still at temporal separation at most two. The counting argument is unchanged, with different constants. For an isolated elementary square about a primal link in direction $x$, each of the four primal faces $p$ extends from this link to one of its four transverse neighbors $y$. Replace the angle inequality for that face's two-step time prism by a convex combination of angle inequalities. Keep the original with the residual weight, and use in turn the two-step time prism on $p$ joined to *one* neighboring spatial face as follows.

* Across each of its two transverse sides, add the coplanar face extending opposite the original link along the $x$ axis, with weight $1/8$ for each choice.
* Across its outer side parallel to $x$, add the coplanar face continuing outwards with weight $5/33$, or either face perpendicular to the original plane and extending from the outer side with weight $4/33$ each.

These weights sum to less than one. In each case the extended cap is a disk of two plaquettes and the boundary prism has odd corrected sign product, since the added face shares an edge with $p$ and is unmarked on the three rows. The same telescoping angle bound holds by first cancelling the common edge of each cap. Any temporal-face sign contributions from the other crossing have even total parity. Distinct isolated squares use disjoint marked neighborhoods by the enlarged contacts.

In the four inequalities summed, the two core angles still have weight four. Every other weight $w$ is at most one and their squared sum is
$$
 8+16[(7/8)^2+7(1/8)^2]
   +8[(20/33)^2+4(5/33)^2+10(4/33)^2]=22+160/33.
$$
Indeed eight original cap faces remain. At a transverse side, for each time half one temporal angle is replaced by four angles, the extra cap and three temporal sides. The new axial segment directly beyond the central link is common to all four choices of transverse neighbor, and the other three are private, giving $4+3=7$ in the squared sum. Across the outer axial side the straight extension has four private angles, while each bent extension shares its new axial segment at a corner with one other bent extension and has three private angles, giving $2+3=5$. No other replacements coincide.

For $0\le w\le1$, $h(t)\ge .18wt-.01625w^2$ on $[0,\pi]$. The possible interior minimum of $h(t)-.18wt$ is at $t=\arcsin(.18w)\le.181$, where $h(t)\ge(1/2-.181^2/24)t^2$ suffices by completing the square. The endpoints are immediate. Using the same core tangent proves a cost
$$
 .72\pi-2(.27288)-.01625(22+160/33)>1.278 .
$$
Thus one may replace $1.195$ by $1.278$ in the global argument with these enlarged contacts.

Here the number of faces deleted to cover all extended prisms is still bounded by a constant times $b$, so the polynomial exponent in $L_0$ must be increased accordingly. The improved number of checks is at most $m^{4-2(4+1.278)c_0+o(1)}$, in particular at most $m^{.079}$ for large $m$. This global sum may require $2^d$ products even where the four-bit construction above uses one.

## 5. Physical tests and reversal

For the consecutive chain (1), $Q\ge9/10+\xi$ for any fixed $\xi>0$ on a fixed positive fraction of lists at all sufficiently large cutoffs would imply [OR263 (1)](orbit263.md) at the stated aspect. The estimate is of the ordinary full inverse heat. The conditional all-waits loss and order of limits, including the totality requirement, are as in CS281 §4.

At the [GA30.5](activation30.md#limits-and-discrimination) aspect one can also take the physical side $L_{\rm phys}=s/m\sim\log m$ with $s$ even and $M/m\sim C_*\log L_{\rm phys}$. On the same running the two powers in §3 change only by $m^{o(1)}$. For $0\le\delta<1$, a positive fraction of lists with
$$
           Q\ge\exp[-L_{\rm phys}^{\delta+o(1)}]
$$
suffices for GA30.5 on that sequence. Indeed the additive error in probability is smaller than $m^{-.1}$ by (2) and Markov, whereas the threshold is $m^{-o(1)}$. The same argument in reverse transfers the test with an arbitrarily small loss in the exponent. This requires matching on these boxes for the GA30 conclusion, and cannot exclude a static sector. It is not a claim for arbitrary rates of volume growth.

Independent retained factors multiply every read in (1) by their own inverse heat since the list acts trivially there. Thus the fixed-aspect lower fails on the collapsing and even massless controls of CS281 §4. The logarithmic-period lower fails on the free massless Bose control of GA30 by the explicit shell count there. A static doublet passes the logarithmic growth test when the original heat passes. A retained two-level system at fixed positive physical energy permits the fixed-aspect test at sufficiently large $A_0$ if the original comparison has slack there.

**Decision.** Use the four-bit chain for local estimates. It removes the long half-period matrix element from the transfer factors at the price of signs. For a given list, estimate the loss of the second and lower singular directions relative to the largest one. Test whether cancellations in the signed one-step kernels survive division by the product's norm. The comparison alone holds for both massive and massless tensor factors. The decisive Wilson lower in §5, nontrivial total interacting match, unselected vacuum uniqueness and physical spectral edge remain open.
