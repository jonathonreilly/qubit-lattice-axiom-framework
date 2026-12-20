# AD109. Joint deletion on a Wilson row with both time neighbors integrated

20 December 2026 UTC. Working argument on [RH108a](growing108.md), [BG107](bulk107.md) and [BG107a](bulk107extra.md). Same model family, independent verification open. No empirical running assumed.

## 1. Two bounds with different exceptional sets

Use the ordinary pure isotropic four-dimensional SU(2) Wilson action $\beta\sum h_p$, $h_p=|1-U_p|^2/2$, probability Haar. Take stationary infinite time first at finite spatial side $n$, periodic. Divide the transfer by its Perron eigenvalue and conjugate by its positive vacuum, so $P$ is the reversible row transition, $0\le P\le I$, and $d(f)=\langle f,(I-P)f\rangle$. Use squared norm in its invariant probability.

Delete all links contained in each of $K$ spatial cubes of side $m\ge1$ on row $X=X_0$. Require embedded disjoint one-step collars. Only $S$, the rest of that row, is observed. Write $Z$ for $S$ plus both adjacent rows and intervening rails. With $R,m,L,q,\gamma,\kappa,\sigma$ as in RH108a §1, $n>300L$ and centers separated by $>4R$, one has for **every** square-integrable reading
$$
 E\operatorname{Var}(f\mid S)
 \le C\exp(C K\beta m^2 R^{-\gamma})d(f)
       +C K e^{-c\beta R^{-q}}\|f\|^2.                              \tag{1}
$$
The next bound only needs the one-step collars. No growing separation is needed. Let $B$ sum the spatial face action without $\beta$ in the cubes and collars, plus every temporal face touching a deleted edge. Take $0<T\le c/m^2$. Define **one bit for the whole array**
$$
                 C_T(X)=1_{\{\Pr(B\le T\mid X)\ge1/2\}}.
$$
This integrates all time data and still uses the full row. Use a uniform common spatial translate of the array, denoting the mean over placements by a bar. For $\beta$ large, $n\ge C\beta^{1/4}$,
$$
 \begin{split}
 \overline{E\operatorname{Var}(f\mid S,C_T)}
 &\le C e^{C(\beta m^2T+Km^3)}d(f)
    +\frac{C Km^3}{T}\left(\frac{\|f\|^2}{\beta}
                         +\beta^{1/4}d(f)\right).                 \tag{2}
 \end{split}
$$
In fact a predictor can output **zero** on failure of the bit. For $|f|\le b$, one can omit the bit altogether in (2) with the parentheses replaced by $b^2/\beta$. For a translation character (including quasi-momentum eigenvectors of $P$) one may remove the bar in either assertion. The translated variance at each placement is then the same, since the phase has modulus one and the bit is covariant.

For $aj\to D>0$, $a\downarrow0$, $an\to\infty$, $\beta\to\infty$, on the entire band $P\ge e^{-H/j}$ at fixed $H$ one has $d(f)\le H\|f\|^2/j$. Under the respective size restrictions:

* (1) has vanishing relative error when $\liminf(\log j)/\beta>0$ and $K=o(R^{\gamma-2\kappa})$. This includes two growing holes and a diverging number with **no bit**.
* (2) does so for $Km^5=o(\min(\beta,\log j))$ and $\beta^{5/4}=o(j)$. Put $T=A Km^3/\beta$ for $A\to\infty$ so slowly that $A Km^5=o(\min(\beta,\log j))$. With no bit it covers families with uniformly integrable squared magnitudes of unit tests in this band by clipping to a fixed disk first, then increasing the radius. Indeed radial clipping is nonexpansive for $d$ by its pair formula, and the residual projection is contractive.

All band statements allow any normalized wait that starts in the band. Outside the band use the actual Dirichlet quotient of the normalized output. In particular on a finite torus the slowest nonconstant nonzero eigenvalue, when present, has an eigenvector in a translation character by commutation. Its arbitrary small initial weight does not weaken (1) or the bit version of (2). No implication that a physical gap exists follows.

## 2. A comparison with a common row law

Here is the comparison used for (2). For now $f$ is gauge invariant. Suppose that on an event $G$ of the path, for each successful path one can find a trial probability on the deleted edges whose mean of $f$ is the **same** $c_S$ for that $S$, and which is dominated by $M$ times the conditional law of those edges given $Z$. The trial probability itself may vary along a gauge orbit. Put $h_Z=E(f\mid Z)$. Then
$$
 E[1_G|f-c_S|^2]\le2(1+M)E\operatorname{Var}(f\mid Z)
                        \le4(1+M)d(f).                            \tag{3}
$$
Indeed $|h_Z-c_S|^2\le M\operatorname{Var}(f\mid Z)$ on every success by Jensen. Compare through $h_Z$ and use prediction by $f(X_1)$. This step pays for the variation of the pin-dependent means. It does not sum variances of single deletions or assume product structure after mixing.

Let $N\le C Km^3$ be the number of deleted edges. Given $Z$, keep just one temporal face per deleted edge in bounding the conditional normalizer from above, dropping all other incident nonnegative costs and discarding unchanged terms at the outset. Each retained face is a translated or inverted copy of one edge. Thus the normalizer in product Haar is at most $(C\beta^{-3/2})^N$ by the radial integral on the three-sphere. A product of chord balls of radius $\beta^{-1/2}$ has Haar volume at least $(c\beta^{-3/2})^N$. If the center has total incident action at most $W$ before multiplication by $\beta$, bounded incidence and the triangle inequality give $2W+C N/\beta$ on the balls. The normalized trial on them therefore works with
$$
                          M=\exp[C(\beta W+N)].                     \tag{4}
$$
This cancels a logarithmic volume cost. Rotating the center and balls by vertex gauges strictly inside the deleted regions fixes $S$ and leaves the trial mean unchanged. The actual pins $Z$ **are not rotated** in the comparison.

## 3. Unflagged arrays on the RH108a scales

Use the good retained gauges of RH108a §2 separately in the disjoint neighborhoods, with arbitrary extensions. For good $S$ in all neighborhoods, take $G$ requiring all the inner actions $H_{3m}\le C_1 R^{-\gamma}$ there. By RH108a (3), $P(G^c\mid S)\le K e^{-c\beta R^{-\gamma}}$. The bound is local, conditional on the exterior of each four-cube, including the other holes if desired. It needs no independence.

Require all **spatial** caps of RH108a §4 at good $S$, and call this row event $C'$. It includes every reading on $G$ by the interior strip estimate there. A comparison on $G$ alone would leave an exceptional cost involving the unknown temporal readings.

Use the axial nonforest coordinates $y$ and distributed gauge variables $T_i$ of RH108a §4 separately in the holes. Given $Z$ and these gauge variables, the conditional law has product Haar reference on $y$ by the forest disintegration there. At a successful $(Z,(T_i))$ all $y$ in $C'$ have incident cost $\le C K m^2R^{-\gamma}$ at those **same** gauges. Its density on $C'$ is therefore at least $e^{-C K\beta m^2 R^{-\gamma}}$ against probability Haar. The density given only $S$ is at most $e^{C N\log\beta}$ by the axial mode-ball bound of RH108a §4, before distribution. Averaging over successful $(Z,(T_i))$, of probability at least $1/2$, gives
$$
 E[1_{\{S\ {\rm good}\}}\Pr(C'\mid S)\operatorname{Var}(f\mid S,C'=1)]
 \le C e^{C K\beta m^2 R^{-\gamma}} d(f).
$$
Here success can be defined by positive conditional probability of $G$, and prediction by the next row works also with the gauge variables adjoined. The lower bound $1/2$ and cap mass $\ge1/2$ may be assumed, since otherwise the last term of (1) already gives the trivial bound after increasing constants.

For bad $S$ use zero, otherwise use the $C'$-conditional mean. Outside $C'$ the additional cost is at most twice the weighted bad mass plus $4K e^{-c\beta R^{-\gamma}}\|f\|^2$. Failure implies some spatial face among $O(KR^3)$ above $c_0R^{-q}$ by RH108a §4. The union bound at the row pinned $L$ steps away and comparison through $f(X_L)$ give at most $4L d(f)+C K R^3 e^{-c\beta R^{-q}}\|f\|^2$ for the weighted bad mass. This proves (1) after absorption. This use of a spatial cap allows the weighted bad mass estimate without a temporal assumption.

## 4. Relative strip estimate without a flat exterior

Two fillings $U,V$ equal off one cube, with summed spatial actions in it and its collar at most $E$, can be aligned by strictly interior gauges so that
$$
                   \sum_{\rm cube}|U^g_e-V_e|^2\le C m^2 E
                   \quad\text{if }m^2 E\le c.                      \tag{5}
$$
This is a relative version of RH108a (4). It does not assume a nearly trivial retained gauge. Tangential boundary links differ in squared sum by at most $C E$ by the three common exterior edges of an outward face. The case $m=1$ follows already. Use vertical axial gauges on the two fillings from the bottom through height $m-1$ as there. Undo the gauge of $V$ on both configurations at the end.

For each base column $j$, let $B_j^U,B_j^V$ be the last vertical links if interior. Write $C_j=B_j^U(B_j^V)^{-1}$ there and $C_j=1$ on side columns. Write $A^U_{jk,z}$ for the horizontal edge from column $j$ to $k$ at height $z$ and similarly for $V$. At each $0\le z<m$,
$$
 \sum_{j\sim k}|A^U_{jk,z}-A^V_{jk,z}|^2+
 \sum_{j\sim k}|A^U_{jk,z} C_k-C_j A^U_{jk,z}|^2\le C m E.         \tag{6}
$$
For the first sum compare each horizontal edge to height zero along the two width-one strips. Interior vertical links below the last bridge are identity. Differences of side vertical transports cost at most the sum of the corresponding side differences in chord norm. For the second sum let $D_j^U$ transport from $z$ to the top, and likewise for $V$. The upper strips compare $A^U_{jk,z}D_k^U$ with $D_j^U A^U_{jk,m}$ and similarly for $V$. Replace the top edge by its partner and use the first comparison at $z$. This gives the second bound first with $D_j^U(D_j^V)^{-1}$ in place of $C_j$. On a side, replacing it by one costs at most the sum of side differences. At each fixed $z$, the squared costs in these comparisons sum to $C m E$ by Cauchy on at most $C m$ terms per strip and bounded multiplicity of each face and boundary edge. This argument does not commute a bridge through a horizontal edge.

The scalar $|1-C_j|$ varies across an edge by at most its second defect in (6). Paths to the side give maximum square $\le C m^2 E$. Summing along parallel paths gives $\sum_j|1-C_j|^2\le C m^3 E$, since each base edge occurs at most $m$ times. Make $m^2 E$ small enough to use principal powers. Apply $g_{j,z}=C_j^{z/m}$ at strictly interior vertices to $U$ in the convention $g_x^{-1}U_{xy}g_y$. Each interior vertical mismatch is now $|1-C_j^{1/m}|$, including the last bridge. The vertical squared sum is at most $C m^2 E$. For the horizontal sum use (6) and uniform Lipschitz continuity of the powers near identity **after conjugating by $A^U_{jk,z}$**, then sum over the $m$ heights and include the top boundary comparison. This proves (5).

## 5. A common predictor and its exceptional price

For each $S$ admitting a filling of spatial cost at most $T$, choose a reference filling of spatial cost at most $2T$ using a countable dense search with strict tolerance. Choose arbitrarily otherwise. On $G=\{B\le T\}$, (5) summed over the cubes brings the reference within $C m^2 T$ in squared distance by gauges fixing $S$. The incident action at the rotated reference is $\le C m^2T$ by bounded incidence, including the temporal faces at the unchanged pins. Equations (3)–(4) prove
$$
           E[C_T|f-c_S|^2]\le C e^{C(\beta m^2T+K m^3)}d(f).       \tag{7}
$$
Here the bit pays a factor two by conditioning on the full row. It requires no lower bound on $\Pr(C_T=1\mid S)$.

To estimate its failure, let $r=\lceil\beta^{1/4}\rceil$. For one translated face of either type in $B$,
$$
       \overline{E[|f(X)|^2 h_p]}
           \le C\big(\|f\|^2/\beta + r d(f)\big).                 \tag{8}
$$
Indeed further average over shifts of the face by $t=0,\ldots,r-1$ in time, translating $f$ with it by stationarity. Compare $f(X_t)$ to $f(X_{-30r})$ at cost $C r d(f)$ by $h_p\le2$ and $1-x^k\le k(1-x)$ on the spectrum. The spatial and temporal average of the face cost given that distant row is $\le C(1+r^4/\beta)/r^4$ by BG107 (1) at $m=R=r$, covering the averaged spacetime region by $O((n/r)^3)$ cubes with the required pin-free enlargement. This gives (8).

On bit failure $\Pr(B>T\mid X)>1/2$. Thus the squared error of output zero there is bounded after averaging by $2\overline{E[|f|^2 B]}/T$, giving (2). For bounded $f$, $|c_S|\le b$, and the error on failure using the same predictor regardless of the bit is at most $4b^2$ times the failure probability. Apply (8) to one. In both sections arbitrary $f$ are handled by first averaging over row gauges. The discarded part has squared norm at most $d(f)$ as $P$ kills it. The projection does not increase the norm, sup bound or $d$, and the original residual is bounded by the squared triangle inequality.

## 6. What remains

The bit can matter. In a separate finite positive transfer take two distinct full-support Bernoulli laws $p_\pm$ of means $\pm b$, $0<b<1$, on signs. Put $u_\pm=\sqrt{p_\pm^{\otimes K}}$, $s=(1-b^2)^{K/2}$ and $T_0=\sum_\pm |u_\pm\rangle\langle u_\pm|$. Its normalized second eigenvalue is $(1-s)/(1+s)$ with eigenvector proportional before vacuum conjugation to $u_+-u_-$. The unit reading corresponding to $u_+$ is in this two-mode band. Its squared tilt gives the negative-majority event exponentially small mass by the binomial bound. But when $S$ is empty the ordinary law gives this event asymptotic mass $1/2$ and the reading has variance $(1-s)/2$. Given the two term labels on the adjacent time steps the sites are independent. Weighted rarity and that conditional product structure alone cannot remove a flag. This comparison is outside Wilson theory.

The first test remains necessary for a slow state. A delocalized normalized sum can survive these sparse deletions even at collapsing physical rate, as in [RH108 §4](hole108.md). Neither result reaches positive density on the intended growing volume. Next control the mixed pin covariance on many cores at once and the false-positive cost $E[(1-C_T)|c_S|^2]$ of the trial on rare exteriors for arbitrary readings. Do not replace the latter by a tail under $|f|^2$. The heat upper, calibrated nontrivial total match and simple vacuum remain open.

[Finite checks](array109.py) and [output](ARRAY109.txt) test the relative transport, normalization and omitted cost. Searches of main and open PRs for Wilson spatial holes deletion and integrated temporal pins returned no matches. A literature screen on weak coupling conditional variance and discrete boundary gauges supplied no theorem used here. No priority claim.
