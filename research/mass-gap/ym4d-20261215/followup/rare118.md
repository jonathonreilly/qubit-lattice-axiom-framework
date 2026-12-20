# RC118. A larger four-dimensional tile for the Wilson likelihood

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, rare118. Same-family exploratory argument. No independent or formal verification. This uses [LR114i](likelihood114i.md), [MF114i](minimum114i.md), [PX114i](pins114i.md) and their hypotheses. No empirical inputs. No Wilson gap assertion.

## 1. Result

Use the infinite stationary isotropic four-dimensional pure SU(2) Wilson laws and remote cube / exterior geometry of LR114i, with probability Haar, plaquette action $\beta(1-\operatorname{ReTr} U_p/2)$, and the axial tests there. Write $P$ for the joint law and $Q$ for the product of its true marginals. For every fixed $p>1$ with sufficiently large fixed separation ratio depending on $p$, uniformly for $\beta\ge2$ and large inner radius $m$,
$$
       \log\|dP/dQ\|_{L^p(Q)}\le C_p m^{16/5}\log^{6/5}(2m).         \tag{1}
$$
The proof below uses the bounded short-scale comparison of MF114i only for $\beta>m^{10}$. This part is unnecessary at the [RL111](refine111.md) crossing. As in MF114i (2), any raw unit supported on an event of mass $a$ in a fixed physical box with fixed positive time buffer has reflected squared norm at most
$$
           C\exp(C m^{16/5}\log^{6/5}(2m))a^\sigma,\quad\sigma>0 .  \tag{2}
$$
For (2) take $p=4$ on the entire pair at a large fixed delay, apply Hölder with the two $4/3$ norms at most $a^{1/4}$, then interpolate by the positive transfer down to the buffer. Under CR116 (5) the same comparison applies in stationary time, transferring the distant pair before interpolation.

The gain over $80/21$ in PX114i comes from a small-curvature Coulomb gauge with an interior gauge transformation *equal to identity on prescribed walls* after one common change of the pins. A bound on the maximum tree link is avoided. The comparison still has a cost per unit volume of the walls.

## 2. Linear estimates on a box

Use a cell box with four integer sides in $[b,2b]$. All norms are counting norms. Use one orientation per cell, $d$ for incidence from vertices to edges, $D$ for curl and $d^*$ for the adjoint. Use either the whole complex or the relative complex with prescribed zero tangential boundary cochains, including zero boundary values for vertex functions. Put $\nabla A$ for ordinary parallel differences of each component on its own rectangular array, including differences to its zero tangential boundary entries in the relative case. Uniformly in the box,
$$
 \|A\|_4+b^{-1}\|A\|_2+\|\nabla A\|_2
                \le C(\|DA\|_2+\|d^* A\|_2),\qquad
 \|f\|_4\le C\|df\|_2 .                                         \tag{3}
$$
In the free case $f$ has mean zero. Indeed on an interval let $L$ be incidence on all vertices or just on the interior vertices with zero endpoint extension. The cubical complex is the graded tensor product of the four interval complexes. Expanding $D^*D+dd^*$ on one-forms cancels all mixed terms. In component $j$ the result is the sum of $LL^*$ in direction $j$ and $L^*L$ in the other directions. These forms contain the stated differences. In the free case $LL^*$ includes the two squared end values. In the relative case the transverse $L^*L$ has Dirichlet ends. One-dimensional telescoping therefore gives the second-norm term. For vertices use the same Poincaré estimate, subtracting the mean in the free case. On any such array the scalar estimate $\|u\|_4\le C(\|\nabla u\|_2+b^{-1}\|u\|_2)$ follows by even extension, multilinear interpolation, cutoff over a distance $b$ and the ordinary $4$-dimensional Sobolev inequality. The integral norms on a unit cube are equivalent to the finite nodal norms by finite dimensionality. Bounded small boxes obey the same inequalities.

One consequence in the free complex is
$$
 \|A_{\rm tan}\|_{\ell^3(\partial)}\le C(\|DA\|_2+\|d^* A\|_2).
$$
Along normals to a side compare the boundary value of $|A|^3$ to the line average by telescoping. Summing gives at most $C b^{-1}\sum |A|^3+C\|A\|_4^2\|\nabla A\|_2$, bounded by (3) cubed.

## 3. Small gauges and the pinned slice

Write $U_e=\exp A_e$ with imaginary quaternion principal logs in a small chart, and $f(U)=(\sum_p|1-U_p|^2)^{1/2}$. Taylor expansion on each four-letter word and bounded incidence give
$$
       \|(U_p-1)_p-DA\|_2\le C\|A\|_4^2.                         \tag{4}
$$
Signs use the oriented plaquette products. A gauge variation $g_x U_{xy}g_y^{-1}$ at identity in log coordinates is $d\phi+E_A\phi$, using $(d\phi)_{xy}=\phi_x-\phi_y$ and $|(E_A\phi)_e|\le C|A_e|(|\phi_x|+|\phi_y|)$. Hence $\|E_A\phi\|_2\le C\|A\|_4\|d\phi\|_2$ by (3), for zero-mean or zero-boundary variations. In particular $d^*(d+E_A)$ is invertible on this vertex space when $\|A\|_4$ is small, by testing with $\phi$.

**Free gauge.** For $f(U)\le\eta$ with $\eta$ below a fixed small constant, there is a gauge with $d^*A=0$ and $\|A\|_4+\|DA\|_2\le C\eta$. To prove this, grow the box from one unit cube by adding one outer layer at a time, keeping aspect ratio at most two. On the initial cube a fixed tree gives $\|A\|_4\le C\eta$ by square fillings. On an enlargement use the preceding gauge and set new normal links to identity. Each new tangential link differs from its predecessor by a mixed face chord. Thus the preliminary logs $B$ have fourth norm at most a constant times $\eta$ if the preceding bound holds. Along $\exp(tB)$, $0\le t\le1$, the curvature norm is at most $\eta+C\|B\|_4^2$ by (4). A Coulomb representative in a fixed small fourth-norm ball satisfies
$$
                  \|A\|_4\le C_0(f(U_t)+C\|A\|_4^2).
$$
Take the radius small enough to absorb the quadratic term. Take the induction constant larger than $4C_0$, and then $\eta$ sufficiently small that the preliminary curvature bound is at most $2\eta$. Thus solutions in the closed ball lie strictly inside. They persist by the finite-dimensional implicit function theorem just proved and form a closed set of parameters by compactness of the gauge group. The zero solution starts the continuation. Equation (4) gives the curl bound. The constants do not accumulate over layers.

**Returning to common pins.** Suppose two fields with identical tangential links have $f\le\eta$ and $\eta\sqrt{\log(2b)}$ is bounded by a fixed constant, with $\eta$ sufficiently small depending on that bound. In §4 fix $K$ first. The resulting bound on $\eta\sqrt{\log(2b)}$ is finite, and the separate smallness of $\eta$ then follows at sufficiently large coupling. Choose free gauges on both. Write $A_0$ for the first. On the boundary the two gauges differ by a vertex map $u$ into unit quaternions with $\|du\|_3\le C\eta$, since the difference along an edge costs at most the sum of the two gauged chords. Use the boundary estimate after (3). The map taking the second boundary to the first extends to the box with
$$
                   \|d\tilde u\|_4\le C\eta\log^{1/4}(2b).        \tag{5}
$$
Here are details. At an interior vertex of distance $h$ from the boundary average the boundary map with weights $(2-|x-z|_\infty/h)_+$ at boundary vertices $z$, divide by the weight sum and normalize the quaternion. Use the original boundary map at depth zero. The averaging set has at least $c h^3$ vertices. For adjacent vertices of maximum depth $h\ge1$, the two sets lie in a connected union of boundary patches of diameter $O(h)$ and size $O(h^3)$ with an $L^1$ Poincaré inequality of constant $C h$. Indeed for $h<b/20$ take the portions of faces in the max-ball of radius $5h$ centered at the deeper vertex. Nonempty faces there are rectangles of side lengths comparable to $h$ and every two meet in a rectangle of area comparable to $h^2$. Compare each face mean to the common ridge mean by normal telescoping and use the rectangle inequality within each face. For larger $h$ use the entire boundary, joining opposite faces via another face. Thus the mean oscillation is at most $C h^{-2}\sum_{\rm patch}|du|\le C(\sum_{\rm patch}|du|^3)^{1/3}$. The normalized weight functions for these adjacent vertices differ pointwise by at most $C h^{-4}$, by the Lipschitz cutoff and weight sums comparable to $h^3$. Subtracting the patch mean therefore bounds the difference of their averages by $C/h$ times the mean oscillation. The endpoint of depth zero occurs only for $h=1$. In particular all averages have norm at least $1-C\eta$, so normalization preserves the bounds. At fixed $h$ each boundary edge occurs at most $C h^3$ times since the vertices are in a bounded number of depth planes. Consequently the sum of cubed differences at depth $h$ is at most $C\eta^3$ and the maximum difference at most $C\eta/h$ (use the difference of the weights). Summing fourth powers gives (5).

After this gauge change the second logs $B$ have the first boundary and fourth norm at most $C\eta\log^{1/4}(2b)$. Hence $\exp(tB)$ has $f\le C\eta$ by (4) and the assumed product bound. Continue in $t$ with boundary gauge fixed to identity and impose $d^*A=0$ at interior vertices. Indeed $A-tA_0$ has zero tangential boundary and is co-closed in the relative complex. Apply (3) to this difference and (4) to $A$ to obtain $\|A\|_4\le C(\eta+\|A\|_4^2)$. The same open and closed argument gives $\|A\|_4\le C\eta$ at the end. Relative to the common change of pins this used only interior gauge transformations.

**Uniqueness and volume.** Two representatives $A,A'$ in a sufficiently small fourth-norm ball on this pinned slice, related by $g=1$ on the boundary, coincide. In fact $e^{A'_e}g_y=g_x e^{A_e}$ gives
$$
 \|dg-(A'-A)\|_2\le C(\|A\|_4+\|A'\|_4)
                           (\|dg\|_2+\|A'-A\|_2).
$$
Expand the exponential difference to first order with remainder Lipschitz constant $C(|A|+|A'|)$ and use (3) on $g-1$. The two terms on the left are orthogonal in real quaternion coordinates, proving the claim.

Let $L,I$ be the counts of free links and interior vertices, $n=3(L-I)$ and $\mathcal H=\ker d^*$ on relative edges. Parametrize the free links by the affine Coulomb slice with direction $\mathcal H$ and the interior vertex gauges. With Euclidean volume on the slice and normalized gauge Haar, the Jacobian is
$$
 j_0\exp(O(b^3)),\qquad j_0=(2\pi^2)^{I-L}\det(d^*d)^{3/2},          \tag{6}
$$
where the determinant is scalar Dirichlet. At zero the columns are the orthonormal slice basis and $d$ on three colors. At $A$ the product log-coordinate Haar factors cost $O(\|A\|_2^2)$ in log. Normalize gauge columns by $(d^*d)^{-1/2}$ to obtain an orthogonal matrix at zero. The perturbation has operator norm $O(\|A\|_4)$ and Hilbert-Schmidt norm $O(\|A\|_2)$, since each vertex evaluation after normalization has bounded norm by (3). The log determinant error is at most $C b^2\|A\|_2\le C b^3$ by Cauchy on singular values. Haar invariance gives the same factor at every gauge. Invertibility and uniqueness justify change of variables onto the image. No claim is made about large representatives elsewhere on an orbit.

## 4. Integrate the fluctuation before pricing the chart error

Let $J=\log(2\beta)$, $2\le b\le\beta^{1/4}J^{-1/2}$, $s=\beta,\beta/2$ at sufficiently large coupling. Use the tile cell weights $1/4\le w_p\le1$ of MF114i, including pure boundary faces. For $H=\sum w_p|U_p-1|^2/2$, prescribed tangential links $\omega$, minimum $M$ and integral $Z_s(\omega)$ over all free links, put
$$
 G_s=j_0 s^{-n/2}\int_{\mathcal H} e^{-\|W^{1/2}Dx\|_2^2/2}\,dx .
$$
Then $G_{\beta/2}/G_\beta=2^{n/2}$ and
$$
       -\tfrac54 sM-Cb^3\le\log(Z_s(\omega)/G_s)
                       \le-\tfrac34 sM+Cb^3 .                      \tag{7}
$$
By (3), singular values of $W^{1/2}D$ on $\mathcal H$ and of Dirichlet $d$ are in $[c/b,C]$, so $|\log G_s|\le C b^4J$. Set $B=K b^4 J$ for a sufficiently large fixed $K$. If $sM>B$, the upper follows from probability Haar. For the lower restrict free links to caps of radius $s^{-1/2}$ about a minimizer, with log volume at least $-C b^4 J$. The scaled cost is at most $9sM/8+C b^4$ by the squared triangle inequality, so slack pays both errors.

Suppose $sM\le B$. For $sH\le 4B$ use §3 with $\eta=C\sqrt{B/s}=O_K(J^{-1/2})$ and the minimizer as first field, once and for all. This common boundary rotation changes no integral. The pinned representative of the minimizer is $A_0$. On the scaled slice $z=\sqrt{s}A$ write
$$
 Q(z)=\tfrac12\|W^{1/2}Dz\|_2^2=q+\tfrac12\|W^{1/2}Dx\|_2^2,
 \quad z=z_*+x,\quad x\in\mathcal H.
$$
Here $z_*$ is the linear minimizer. In the free gauge $\|DA_0\|_2+\|A_0\|_4\le C\sqrt M$, by applying (3)–(4) and absorbing the quadratic term at its own curvature. Hence $q\le C sM$, and (3) applied to $z_*-\sqrt s A_0$ gives $\|z_*\|_4\le C\sqrt{sM}$. By (4) applied to $z_*/\sqrt s$ and $A_0$, testing each minimum against the other,
$$
                        |q-sM|\le C\sqrt{B/s}\ sM .
$$
Both are in the small chart for large coupling. On the actual representatives with $sH\le4B$, or on the linear set $Q\le4B$, we have $\|z\|_4+\|Dz\|_2\le C\sqrt B$ by §3 or (3) respectively. Thus all of the linear set belongs to the injective chart. Using (4) again gives
$$
              |sH-Q|\le C\sqrt{B/s}\,(sM+\|x\|_4^2).               \tag{8}
$$

Under the centered Gaussian on $\mathcal H$ in $G_s$, $\|x\|_4$ is a Lipschitz function of standard normal coordinates with constant $C$ by (3). In particular all coordinate variances are bounded, so its fourth moment is $O(b^4)$. For small fixed $c>0$,
$$
                       E\exp(c\|x\|_4^2)\le e^{C b^2}.
$$
For example take independent standard normals $X,Y$ and any Lipschitz function $l$ of constant $C_1$. By Jensen, the exponential moment at $t$ of $l(X)-El(X)$ is bounded by that of $l(X)-l(Y)$. Integrate its derivative on the quarter-circle from $Y$ to $X$ and use Jensen in angle. The velocity is an independent standard normal at each angle, so the latter moment is bounded by $\exp(\pi^2 C_1^2 t^2/8)$. Smooth first or use the almost everywhere derivative. Integrating this tail and using $E\|x\|_4=O(b)$ gives the assertion.

For the upper integrate (8) with (6) over actual representatives and then enlarge the Gaussian integral to the entire slice. The excluded part costs at most $e^{-4B}$ by probability Haar. For the lower integrate only $Q\le4B$ with $\|x\|_4\le C'b$ for large fixed $C'$. This Gaussian fraction is at least $1/2$ by the fourth moment and $E(Q-q)=n/2$, since $q\le(1+o(1))B$. Errors $O(b^2+b^3)$ and $o(sM)$ suffice for (7). No estimate on moments of the original pinned link law has been assumed.

## 5. Annuli and the two optimizations

For $b$ as in §4 let $\epsilon=J/b$. Tiling a periodic box by translates of any one such rectangle and taking the thermodynamic limit as in MF114i §3 gives
$$
    \left|\log G_s-|\mathrm{tile}|p(s)\right|\le C b^3J ,
$$
where $p(s)$ is the pressure per cell. In the lower bound identity caps of radius $s^{-1/2}$ on the walls cost $O(b^3J)$ per tile and identity interiors give trial scaled minimum $O(b^3)$. For *any disjoint cell rectangles* of these shapes, with their sampled tangential walls, (7) gives
$$
              \log E\exp\big((\beta/8)\textstyle\sum_i M_i\big)
                     \le C\epsilon\sum_i |\mathrm{tile}_i| .       \tag{9}
$$
Indeed condition outside all tile interiors and take the product of $Z_{\beta/2}/Z_\beta$. The lower contains $\sum_i(n_i/2)\log2$ and $(3/4-5/8)\beta\sum_i M_i$. The uncentered cell chessboard of [TL114i (3)](tilt114i.md) bounds the log expectation above by total cell count times $p(\beta/2)-p(\beta)$. The preceding pressure estimate cancels each shape factor separately.

In an annulus of radii $r,R$ with $r\ge b$, $R-r\ge b+2$, leave just **one cell layer** at either end. Subdivide each coordinate interval of the remaining annulus at the two inner cube faces. Each of the three lengths is at least $b$, so divide it into integer lengths in $[b,2b]$. Use all the resulting rectangles outside the central cube. Free link counts on all walls and in both omitted layers total $O(R^3(R-r)/b)$. Thus MF114i (6)–(7) hold with error $C\epsilon R^3(R-r)$ even at widths of order $b$. For the exponential estimate use (9) and cell chessboard on the omitted layers, by Cauchy at half the smaller tilt. For the partition estimate drop the nonnegative remainder for the upper. For the lower restrict residual free links to caps about an annular minimizer, using its interiors as trial fills for the new walls at scaled cost at most twice the old cost plus $O(R^3(R-r)/b)$. All complete tiles stay away from the pure pinned faces. Geometry and all factors $G_s$ are identical before and after exchange.

For large fixed separation choose $b=\lfloor\min(m/4,\beta^{1/4}J^{-1/2})\rfloor$ at large coupling. Apply MF114i §4 unchanged with the preceding annuli, i.e. exchange over $k$ disjoint radius doublings separated by a factor three, average the log bounds and pay the surprise once via (9) and the remainder. The log ratio of a pair event's joint to product probability is bounded by
$$
         C_k\epsilon m^4+(C/k)\log(1/P(\mathrm{event})).
$$
The crossed minimum comparison uses [SG114i §2](surface114i.md) at the intermediate surfaces, as in MF114i. Taking $k/C>p-1$ and integrating level sets yields log cost $C_p\epsilon m^4$.

Independently take $b=\lfloor\beta^{1/4}J^{-1/2}\rfloor$ without an $m$ cap. Then [PX114i (4)–(6)](pins114i.md) hold with this $\epsilon$. In its strips of width $16L$, $L\ge b$, use the rectangular estimate above. For $L<b$ the crude cap cost $LJ$ fits $C\beta/L^3$ since $b^4 J\le\beta$. The minimum exchange, priced common middle record, and induction with $L=\lfloor\min(d/K_0,(\beta/\epsilon)^{1/4})\rfloor$ there give the full pointwise cross-ratio estimate
$$
 \Gamma(r,R)\le C R^3\left[\beta/(R-r)^3+
                            \beta^{1/16}J^{9/8}\right].             \tag{10}
$$
For bounded couplings increase constants by the ordinary boundary price. Use (10) at fixed geometry until $\beta_*=m^{16/5}\log^{6/5}(2m)$, giving log cost $O(\beta_*)$ by averaging the exterior pin. From there to $m^{10}$ use $C_p\epsilon m^4\le C_p(m^3 J+m^4\beta^{-1/4}J^{3/2})=O_p(\beta_*)$. Beyond that use the separate short-scale premise in §1. This proves (1).

## 6. Residual obstruction and sources

For the one-delay reflected shells of [RS117](surfaces117.md) choose the delay large enough for (1) with $p=4$. With $r=dP/dQ$ this gives $zP(r>z)\le\exp(C m^{16/5}\log^{6/5}(2m))/z^2$, also for shell restrictions by Jensen. For the stationary cylinder at the crossing use CR116 (5) for the joint and both marginals on a fixed enclosing box, hence also for their densities up to relative $1+o(1)$ almost everywhere. The estimate tends to zero above $z=\exp(K m^{16/5}\log^{6/5}(2m))$ for large fixed $K$. It leaves the interval from $S^a$ to that threshold open. In [AP118](packing118.md) it permits the amplitude exponent $16/5$ with any positive power slack, giving $\delta<(21/2-16/5)/11=73/110$ on that note's stronger heat premise. Even a rare stationary bit of probability $e^{-m}$ and one-delay conditional survival bounded below by a constant passes this exponential allowance and violates the polynomial-threshold weak tail. Indeed its rare joint atom alone has mass comparable to $e^{-m}$ and density comparable to $e^m$. This tests the numerical bound alone, outside Wilson. No lower-probability exclusion yields a gap without further inputs.

Indexed main search for rare shell reflection positive gave no matches. Open mass-gap PR search included #10134, #10133 and #10114. For the method compare Yakov Berchenko-Kogan, [Yang–Mills Replacement, Theorem 4.15 and Corollary 4.19 through Lemma 4.21](https://arxiv.org/pdf/1608.06933#page=32), pp. 32, 37–39. The proof uses small fourth norm and gauge continuation, compactness for closedness and the Uhlenbeck dilation on the standard ball for connectedness. Those continuum boundary conditions do not make a lattice gauge transformation identity on arbitrary pins. Here box growth and (5) supply different paths. No continuum gauge theorem or regularity assumption is imported. All analytic claims require independent verification.

Run `python3 rare118.py` here with the standard library. Output was “RC118 Hodge arrays, volume factor, strips, powers and rare bit pass”. [The script](rare118.py) compares incidence products to the scalar difference arrays on two unequal boxes with both boundary conventions, checks a Dirichlet determinant including its off-diagonal, tests the annular subdivision, balances the powers in (1), (10) rationally, and tests the rare bit at $p=2^{-m}$. These controls do not verify the gauge continuation, integral estimates or limits.
