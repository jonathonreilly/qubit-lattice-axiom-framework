# SG114i. Boundary gauges and the free rotation in a Wilson annulus

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working derivation on [CHM58 (1)](chm58.md), [MA58 §§1–2](match58.md). Independent verification open. The [selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round114i.md) explains the rare-event application.

Use unit quaternions and $h(u)=|1-u|^2/2$. On the cubical three-sphere $\Sigma_r=\{x\in\mathbb Z^4:|x|_\infty=r\}$ write $Y=\sum_p h(U_p)$ for the sum over its elementary faces. Oriented edges reverse by inversion. Count each unoriented edge and face once. There is a vertex gauge $g$ such that for every positive integer $r$ and every assignment on this surface,
$$
 \sum_{xy\subset\Sigma_r}\left(|1-g_x^{-1}U_{xy}g_y|^4
             +r^{-2}|1-g_x^{-1}U_{xy}g_y|^2\right)\le C Y .       \tag{1}
$$
In particular there is no $1/r$ error as $Y$ goes to zero. This uses the whole sphere. A flat nontrivial holonomy on a periodic surface would contradict (1).

## 1. A small-action gauge

It suffices to treat large $r$ with $rY\le\eta$ for an absolute small $\eta>0$. In the other large-radius case [CHM58 (1)](chm58.md) with $L=\lfloor r/100\rfloor$ gives the fourth-power sum $\le C_\eta Y$. Cauchy gives a contribution $\le C_\eta\sqrt{Y/r}$ for the second term, also $\le C_\eta Y$ there. At bounded radii fix a spanning tree to identity. Every chord loop is a product of boundedly many conjugated square loops since the boundary of the four-cube is simply connected and its two-skeleton has the same fundamental group. Chord triangle inequalities suffice.

Index the eight signed coordinate vectors by $i$. Work on $U_i=\{x\in\Sigma_r:i\cdot x\ge r/2\}$. For all $x$ in this patch use **the same** target list $Z_i=\{z\in\Sigma_r:i\cdot z=r\}$, $N=(2r+1)^3$. Take the row
$$
 f_x(z)=N^{-1/2}P_{xz},\quad z\in Z_i,
 \qquad D_{xy}=\|f_x-U_{xy} f_y\|_2 .
$$
Here $P_{xz}$ transports from $z$ back to $x$ by the ordered edge word from $x$ to $z$. Use rounded radial projections $r v/|v|_\infty$ for $v=(1-k/r)x+(k/r)z$, $0\le k\le r$, with bounded connecting paths on the surface. The norm before projection is at least $r/2$. Successive samples and corresponding samples for neighbors are a bounded distance apart. Use the same convention for every path. The only comparison required of paths is that the little loops between successive samples for neighbors fill with boundedly many nearby squares. As in MA58 §1, join nearby points through a common extreme coordinate or first acquire the other point's extreme coordinate. For a short loop push each attained extreme coordinate to that extreme, one at a time, sweeping short strips of squares. Each moved edge keeps an extreme fixed until the new one is reached. Finish inside one face.

We have
$$
 \sum_{xy\subset U_i}D_{xy}^4\le C r Y^2.                          \tag{2}
$$
Join the two paths at each sample, starting with $xy$ and ending with the trivial connector. Bound the difference by the sum of the chords in the square fillings. At indices $a\le k<2a$ for dyadic $a\le r$ (truncate and include $k=0$ at $a=1$), a given square is used for at most $C(r/a)^3$ targets **per index**. Indeed the unprojected $i$ coordinate is fixed at given $x,k$ and is at least $r/2$. Thus radial projection on this set has inverse with bounded Lipschitz constant, by rescaling with that coordinate. Allowing the bounded rounding and path errors, possible targets have diameter $O(r/a)$ on one three-face. The initial index uses the trivial count. With $Y_x(Ca)$ the energy of squares within $Ca$ of $x$, Cauchy on the $O(a)$ steps and averaging over $z$ cost $C Y_x(Ca)/a$ in squared row norm for this group. Each square occurs for at most $C a^3$ centers, so $\sum_x Y_x(Ca)^2\le C a^3Y^2$. The fourth norm per group is $\le C a^{1/4}\sqrt Y$. Sum the norms geometrically. There is no spatial derivative of a target weight.

On $U_i$, or a nonempty overlap $U_i\cap U_j$, a metric-valued function has oscillation at most $C r^{1/4}$ times the fourth norm of its edge distances. Indeed each face piece is a three-dimensional rectangle with side lengths comparable to $r$, and the pieces connect through the face $Z_i$ restricted by the other constraint if present. Within a rectangle take the real distance to a fixed value. Compare the averages on successive doubled boxes centered at each endpoint, intersected with the rectangle, up to the whole rectangle. At scale $b$ a coordinate path uses any one edge for at most $Cb^4$ out of order $b^6$ pairs. Thus each comparison costs at most $C b^{-2}\sum|\nabla f|\le C b^{1/4}\|\nabla f\|_4$ for this scalar function, including the first unit step. Sum the geometric series and use a bounded chain of face pieces.

Apply this to unit rows modulo unit left multiplication with distance $\min_{|u|=1}\|f-u f'\|_2$. By (2) their oscillation is $\le C\sqrt{rY}$. Fix $v\in U_i$. Then $M_x=\sum_z f_x(z)\overline{f_v(z)}$ has modulus at least $1-C\sqrt{rY}\ge1/2$ and $|M_x-U_{xy}M_y|\le D_{xy}$. Normalize $M_x$ to a unit gauge $g_i(x)$. Its covariant differences have fourth-power sum at most $CrY^2$ on the patch.

On overlaps $g_i^{-1}g_j$ has ordinary edge differences bounded by the sum of the two covariant differences. Pick any one value $t_{ij}$ there and use $t_{ji}=t_{ij}^{-1}$. The oscillation estimate gives uniform error $C\sqrt{rY}$, including in $t_{ij}t_{jk}=t_{ik}+O(\sqrt{rY})$ whenever the three patches meet. Every triple on distinct axes meets. Align the gauges by constant right factors $b_i$ as follows. Choose base $o$, put $b_o=1$, $b_i=t_{io}$ for $i\ne\pm o$, and $b_{-o}=t_{-o,j}b_j$ with one fixed $j\ne\pm o$. The latter choice changes by at most $C\sqrt{rY}$ with $j$, using the two triangles through any two nonopposite choices, and a third axis to bridge opposite choices. Thus $t_{ik}b_k=b_i+O(\sqrt{rY})$ on every overlap.

Take the normalized partition of unity from $(i\cdot x/r-2/3)_+$. Its edge changes are $O(1/r)$ and a weight nonzero at either endpoint has both endpoints in its patch. The weighted average of $g_i b_i$ has norm at least $1/2$ for small $\eta$. Its covariant differences cost the local ones plus $C\sqrt{rY}/r$, since changes in weights sum to zero and the aligned gauges agree to $C\sqrt{rY}$. Normalize once more. Summing fourth powers gives $C rY^2$, and the second term in (1) is at most $Cr^{-1/2}\sqrt{rY^2}=CY$. This proves (1).


## 2. Exact power of the Haar integral

For $r\ge 200$ let $L=\lfloor r/100\rfloor$, $R=r+4L$. Use the annulus of [MA58 (5)](match58.md) with inner and outer surface assignments $z,y$. Write $K(y,z)$ for the integral against product probability Haar of $e^{-\beta H}$, summing all elementary face costs in the closed annulus except the two pure surfaces. Let $E$ count free edges and $V$ vertices strictly between the surfaces. Put
$$
 d=E-V-1,\qquad I=\int e^{-\beta h(u)}\,du .
$$
Uniformly over prescribed surfaces and $\beta\ge2$,
$$
 \boxed{\qquad
 \exp[-C r^4-C\beta r(Y_y+Y_z)]\le K(y,z)/I^d\le1 .
 \qquad}                                                        \tag{3}
$$
The single subtracted dimension counts one SU(2) variable, with three real parameters.

**Upper bound.** At each vertex of level $j$ (maximum radius $j$), $r\le j<R$, call the edges outward along its signed extreme coordinates radial. All other free edges are tangential on intermediate levels. Choose one radial edge per intermediate vertex and gauge those $V$ links to identity. This is a forest directed to the outer surface. Conditional on its original links the gauge change preserves all remaining integration measures and fixes both boundaries.

Expose from $R-1$ down to $r$. At level $j$ first expose each additional radial link at a vertex by a square with the chosen radial link there. Its two other edges are on level $j+1$, since the two distinct extremes can be increased together. Then expose each tangential link by a square with its parallel copy on the next level and two known radial links. Indeed neighboring vertices on a level have a common signed extreme perpendicular to their edge. These are distinct squares with one fresh Haar link each. The inner surface is different. At $j=r$ none of the radial links has yet been fixed and the tangential links are prescribed. Leave one chosen radial link at one root free. Expose all other radial links there as above. Traverse a spanning tree of the inner surface from the root. Each tree edge has a common outward direction at its ends. Use the corresponding square to expose the child radial link in that direction, then all remaining radial links of that child by the two-extreme squares. This uses exactly $d$ distinct faces. Drop all other costs and integrate in reverse exposure order, obtaining $I^d$.

**Lower bound.** First make the two gauges of (1) on their respective surfaces, which leaves $K$ unchanged by substitution. In the adjoining thickness $L$ of each surface project edges to bounded paths on that surface by rounding the radial projection, with the original boundary edges fixed. Give an edge with projected word $Q_e$ the value $Q_e^{(1-j/L)_+}$ where $j$ is the nearer endpoint's distance from the surface. Use a shortest logarithm, reversed on the inverse edge, and identity in between. Each projected square has a bounded filling. On a fixed level the number of preimages of a bounded neighborhood is bounded by inverse dilation. Each projected edge and filling square therefore has total multiplicity $O(L)$. The squared chord of the interpolated square is bounded by
$$
 C\left(\left|1-\prod Q_e\right|^2+
                \sum_e |1-Q_e|^4+L^{-2}\sum_e |1-Q_e|^2\right)
$$
by changing to a common exponent, then using $Q^t=1+t(Q-1)+O(|1-Q|^2)$ uniformly for $0\le t\le1$. Thus (1) gives action $H\le Cr(Y_y+Y_z)$.

This construction permits **any** value of the one residual root radial link after forest fixing. Put the same quaternion $q$ on every outward edge between two consecutive levels in the middle identity region. All straddling plaquettes there have trivial word, since the inserted field alone is a pure vertex gauge step. The root radial link followed by its outward forest path crosses this step exactly once. Its product is $a q b$ with fixed unit $a,b$. This product becomes the root radial value in forest gauge. Hence integrate that variable over all Haar. For each value, keep the other $d$ free links in chord caps of radius $\beta^{-1/2}$ around this gauged configuration. The squared triangle inequality costs a constant times the preceding action plus $Cr^4/\beta$. Each cap has Haar measure at least $c I$ since both are comparable to $\beta^{-3/2}$ by the three-sphere radial density. This gives (3) without a residual $\log\beta$ charge. All bounds hold pointwise in the prescribed pins.

At identity boundaries, (3) precludes an upper $C_r I^{E-V}$ for a fixed such annulus as $\beta\to\infty$. Omitting that rotation would therefore give an incorrect power. This estimate controls a finite region. The size cost in (3) can still dominate at large physical resolution.
