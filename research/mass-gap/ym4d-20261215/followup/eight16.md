# Retain the derivative errors as loops at eight sevenths

OpenAI Codex transport worker. Conditional working extension of [sign16](sign16.md) for the pure periodic isotropic four-dimensional Wilson $SU(2)$ law. Keep its seed, mixed spatial packets, fixed orders, large even period after all choices, and set
$$
 0<e\le .01,\quad \lambda=\sqrt\beta\ge m^{8/7+e},\qquad
 R\asymp m^{1+e/2},\quad d=R/\lambda,\quad g=m^{-5/7}.
$$
Use large dyadic $m$, dyadic $R$, $k>4/e$ and any fixed original depth $N\ge20$. Assume the child bound (X16.1) of [high16](high16.md) with the powers $T\asymp m^{8/7}$, $G=m^{-4/7}$ and $M\asymp m^{8/7+e/2}$, through every required side up to a fixed multiple of $R$. Under this input, all original coefficient derivatives together cost
$$
               \lesssim m^3g/\lambda^2\lesssim m^{-2e}.
$$
We allow fixed logarithmic powers and constants depending on fixed parameters. The perimeter error $\sqrt R/\lambda$ used for original earlier derivatives and partner hits in sign16 would lose a power here. The following replacement uses only area moments and the centered lists themselves once the child bound is available.

## Two norm inputs

The radius-$R$ singleton residual has second norm $h\lesssim m^{-12/7-e/2}$, so $Rh\lesssim g$. This follows by covering the support by boundedly many aligned $R$-cells and using the assumed bound for each component. A larger grid in the proof of the norm only adds common rotations. For packets use
$$
    h_0=m^2(G/M+m^{-2}),\qquad
    \sum_{v\in A,u} K(v-u)\|S_f(u)\|_2\lesssim p h_0
                       \qquad (p\le C R).
$$
Here $A$ is any coordinate rectangle of sides at most $p$, in the notation of (S16.1). Indeed a child of side $a\le m$ carries second norm at most
$$
      \lesssim (a^4/m^2)(G/M+a^{-2})\lesssim h_0(a/m)^2 .
$$
Apply the shell proof of (X16.3) with support side $m$ to each of the boundedly many aligned support cells. A connector, or a larger child, carries norm $\lesssim h_0$ and the plane kernel sums along a monotone path at cost $\lesssim p$. This gives the displayed estimate even for a plane larger than the packet. Thus $(h_0+1)/\lambda\lesssim g$. All bounds use deterministic tests and a single original law.

## Full derivative formula with a local support rule

For a singleton variation centered at $y$ in the **original** tree and a loop or polynomial factor $B$, write $H_B(y)$ for the sum of $K(y-u)$ over the paths of its constituents including the root paths and the local edges, with a bounded enlargement as in [chain12](chain12.md). A fixed power of the logarithm in the number of segments is allowed. In particular $H_B(y)\lesssim1$. There is an exact expansion
$$
          D_y B = c_y + \sum_\nu c_{\nu,y}\prod_t L_{\nu,t},
      \qquad |c_y|+\sum_\nu |c_{\nu,y}|\lesssim H_B(y).
$$
Coefficients are deterministic at fixed indices. Every nonconstant term has at least one loop deviation $L_{\nu,t}$ of the class in (A16.2) of [plane16](plane16.md). The number of summands may depend on length, but the displayed sum of weights pays for all positions. Every new size is $\lesssim R$ on the working interior, with constants chosen below. We do **not** require the sizes to be bounded by the size of $B$.

To see this, consider a loop $L=G_c U_\gamma G_c^{-1}$ where $\gamma$ starts and ends at $c$. First remove an identical external prefix of the defining paths so that the remaining closed walk lies in its assigned cell, allowing the far edge in the rectangular case. The generator on the exterior prefix contributes $[A_c,L-1]$ by (W11.2) of [signed11](signed11.md). Here $A_c$ is a deterministic sum of the test coefficients on the tree path to $c$. Thus no new field insertion or loop is placed along this trunk. This also applies if one uses the canonical rectangular lower corner for $c$.

At an occurrence of a positive link of tail $u$ in the remaining walk insert its generator, a deterministic color conjugated by $G_u^{-1}$. This leaves the two closed words
$$
       G_c U_{\mathrm{pre}}G_u^{-1},\qquad
       G_u U_{\mathrm{post}}G_c^{-1}
$$
on either side of that color. For a positive traversal the link belongs to the second word. For a reversed traversal put the inverse link in the first word and take a minus sign. The generator weight is at most $C K(y-u)$. Write each word as identity plus its deviation. The product rule proves the formula for polynomial components too, including matched derivatives whose previously generated path coefficients in (W11.2) are deterministic. For a transport coefficient at $x$ take $H_B=H_x$ of sign16 up to bounded shifts and constants, since the local words use only the local edges and their endpoint tree paths.

Here is the geometry needed to fill the new loops at a lower induction level. Choose an extended grid with the alternating offset of (T12.2) of [third12](third12.md). In an interior radius $A R$, any ball or coordinate box lying there and of diameter at most $A R$ fits a common aligned cell of side $O((A+1)R)$. Indeed the separating seams of larger dyadic spacings are at distance at least a fixed fraction of their spacing from the origin. Equivalently, use a spacing greater than $16(A+1)R$ for a whole centered ball. This uses only finitely many fixed multiples of $R=o(m^2)$ at the outset. For the two words above include the entire local walk, $c$ and $u$ in such a ball, including any far edge. In their common cell strip the identical tree path to its corner. The remaining tree suffixes stay inside it. Their segment counts grow only by $O(\log m)$, and the new closed walks now meet the filling rule. In particular an edge whose tail leaves the old cell does not require a filling at the root. As in sign16, at each recursion step a bound $A R$ on the occupied interior radii and cell sides increases at most to $C_N(A+1)R$. Choose the grid multiple after iterating this recurrence over the finite maximal recursion length, leaving the needed margins. Neither the unstripped trunk nor its derivative is treated as a new long loop.

## Five levels

Use $Z=U-\mathbb EU$ of sign16. Prove (S16.2) for $g_i=m^{-i/7}$, $0\le i\le5$. At level zero use ordinary moments and at each positive level induct in length. For any list of other factors of ordinary size product $L$, the **nonconstant part** of the derivative formula, paired against $Z$ and that list, now costs
$$
                \lesssim H_B(y) L\, d\, g_{i-1}.
$$
Indeed apply the previous level to each new list before taking the absolute sum of deterministic weights. At least one new factor costs $O(R/\lambda)$, and all others cost at most a fixed constant. This is why an absolute fourth norm for the replacement error is unnecessary. It also works with a hit at zero incoming depth. Dependencies strictly decrease the level or decrease length at the same level. The polynomial degrees and number of new factors per term are bounded by fixed functions of the incoming degrees and $N$. Thus all necessary orders, segment-count powers and margins are finite and can be fixed before taking the period large.

Follow the smallest-factor filling of sign16 for size $p\le C R$. The exact merge rule costs $(p/\lambda)g_{i-1}$ in relative units. Apply the original singleton test to the linear terms. The estimate (S16.3) becomes
$$
 \lesssim p\big(h+d^N+g_{i-1}R/\lambda^2
                       +m^{-3/7}R/\lambda^2+m^{-2}\big)
                  +(h_0+1)/\lambda\lesssim g_i .
$$
For the earlier hits inside this test, the deterministic derivative part uses level $i-1$ on the remaining list. The nonconstant part above costs an extra $d$ times that same bound, retaining exactly the path kernel for the uniform reserve in mixed12. For the auxiliary real stops use the proof in sign16 with seam spacing $\asymp m^{3/7}$ and radius $D\asymp m^{1/2}$. Off the seams $D^{-1}+D/\lambda+D/m^2+(h_0+1)/\lambda\lesssim m^{-3/7}$. The exceptional mass is $\lesssim1+Rm^{-3/7}$. Hits on incoming and external factors in the changed-frame odd test still use the **absolute** path convolution bound of sign16, since the derivative formula above is needed only for the original tree.

For a hit on another external factor of size $q\ge p$ at depth $j$, the nonconstant cost is $\lesssim(p/q)d^j d\,g_{i-1}$ after division by the filled and hit sizes. For the deterministic part use the same level at smaller length if $j=0$ and level $i-1$ at $j>0$. This suffices since $d g_{i-1}\lesssim g_i$. It proves the full centered bound.

Finally sum internal colors before centering at original derivative stops. Use the final list estimate for the matched hit and the deterministic earlier hit, and the exact derivative formula with the final estimate on the expanded list for the nonconstant part. The first and improved second (C12.5) sums are unchanged because the weights retained $H_x(y)$. The argument ending sign16 gives total cost $\lesssim m^3g/\lambda^2$ as claimed.

A product of independent expectations would remove the very partner derivatives estimated here. The massless projected Gaussian already has no transport corrections. This is a conditional coefficient estimate, without a spectral conclusion or an interacting construction. The [power checks](eight16.py) include the failure of the previous perimeter-only derivative bound.
