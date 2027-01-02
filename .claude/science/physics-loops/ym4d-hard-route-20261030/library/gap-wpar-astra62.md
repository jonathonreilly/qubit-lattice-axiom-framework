## Repo search

**Row 2189, pinned at `b66801d6f`.** The lead's search located a raw Wilson plaquette charge on PR 10114 and a comparison of flat fibre energies on PR 10141. I checked those passages and the bounded cumulative one-loop estimate on PR 10114. None gives an interacting one-step decrement. Row 1959 supplies the growing time-cut representation. Its first quantitative use here is (2189.1). The main finite-coupling result is (2189.10), followed by the exact signed estimate still needed in (2189.12). [Row 2189 search and criteria](#repo-search-for-row-2189) · [Finite run](#a-finite-run-starting-with-the-actual-row-1770-marginal) · [Unproved signed estimate](#the-first-missing-signed-estimate)

### Row 1953 (original note)

Row 1953, research at `001f37ae2`. The November 8 digest covers the soft-route large-field charge and the hard-route snapshots. In PR 10114, `LFPRICE.md` lines 202–237 charge each bare face once and leave a ratio of integrals to bound. PR 10141, `research/ym4d/library/fp1.md` lines 142–165, compares two linear fibre minima. The item has no separate prior note. I searched main at `8b11ae2bb` and PRs 10114, 10133, 10134, 10141 and 10144 outside this lane for the target and narrow-well coexistence. The registry has entries for other weak and seed estimates. I found no other owner for this weak return beyond the parallel work named in the brief. [Lead’s search record](prior/repo-search-2026-11-08.md)

**CITED.** Row 1192, equations (44)–(46), already sums two Wilson weights on each face, puts one label on each face and obtains a slow neutral mode. It takes the smaller stiffness to be the square of the logarithm of the larger one and adjusts the mixing weight on the finite box. Its mixed-tile bound (46) discards the broad weights. Rows 1915, 1917 and 1921 supply the pure-cell contour and the pressure-jump argument, following the nonlinear-weight method of A. C. D. van Enter and S. B. Shlosman. Row 1924 supplies the forest of faces at a corner. Row 1925 corrects the scope of its power-law test. The extension below fixes the stiffness ratio and the head coupling, with one action on all volumes. [Two-stiffness construction](gap-solve20-astra62.md) · [Check of that construction](gap-solve20-check-opus.md) · [Power-law test and its scope](gap-middle-arch-fable-check-astra62.md)

**CITED.** Row 1479 and its check 1483 distinguish a classical block action from the Wilson action using a particular quadratic symbol. Row 1906 studies complex poles of a nine-block inverse. The band ledger, the SU2 ladder and the Lean enclosure under `lean/floor/` concern specific steps or coefficients. I found no finite-stencil obstruction there for an arbitrary central head with an undifferentiated sup bound on the rest. [Classical block calculation](gap-k2-signed-readout-fable.md) · [Check of its axial symbol](gap-k2-signed-readout-check-astra62.md) · [Nine-block pole calculation](gap-weak-ladder-su2-astra62.md)

**CITED.** The method of the release is due to Tadeusz Bałaban. The outline and complete account at `31a47c543775` are by Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text. Outline lines 19435–19443 require the next weight to lie in the tube. Lines 19813–19841 assume the increments for the first-passage argument. CA-I lines 49495–49511 and 54986–54995 specify the gauge and stage inputs to the corresponding estimates. None of these passages supplies the return below the release floor. The site-reflection argument used below also uses their finite chessboard proof, outline lines 2898–2942. Rows 1464 and 1467 put the selected release floor above $2^{2800}$. [Release floor and its quantifiers](lean-step-side-read-check-astra62.md)

## Result for the weak step

**(W-par-LF) remains open.** Already on a coarse $4^4$ torus, the bare Wilson action under the exact side-three block below requires a nonplaquette remainder of sup norm at least $2^{-207}y$ for every $y\ge2^{250}$, whatever one-plaquette head is chosen. A linear lower bound also holds on sufficiently large fixed tori for the finite stencils and regular classical limits in (16). For the explicit block, (12) controls the whole action at all coarse fields with an additive error per site independent of $y$. Separately, (1) gives a coexisting weight at every $y\ge2^{512}$ that passes the requested power bound. The return threshold is still unknown.

Use the plaquette head coordinate of row 1924, $y=(\log w)'(1)$, where $x=\operatorname{Tr}(U_p)/2$. A Wilson head has $w(1-d)/w(1)=e^{-yd}$. In the convention $\beta=4g^{-2}$ of row 1751, this $y$ is $\beta$.

The test uses $w(x)=e^{-b(1-x)}+e^t e^{-Rb(1-x)}$. Keep $R$ fixed as $b$ increases. A corner tree can retain broad faces as well as stiff faces in a mixed cell. This removes the loss proportional to $\log b$ in the mixed-tile bound of row 1192. The proof below uses written inequalities throughout.

## A counterexample at every prescribed weak head

**PROVED, author only.** Fix $R\ge 2^{512}$. For every prescribed $y\ge R$ there is a real analytic one-plaquette weight $w$ for four-dimensional $SU(2)$ with these properties.

1. The action is isotropic and reflection positive. The head is strictly increasing in $x$, has $(\log w)'(1)=y$, and accounts for the entire action. The remainder is zero in both norms of rows 1751 and 1912.
2. Put $v(d)=w(1-d)/w(1)$ for $0\le d\le2$. Then

   $$
   e^{-yd}\le v(d)\le e^{-yd/R},\qquad
   0\le v(d)-e^{-yd}\le 2^{15}R^{-3/4}.
   \tag{1}
   $$

   In particular, taking $R=2^{512}$ gives a uniform error at most $2^{-369}$. At each fixed $d_0>0$ the upper bound implies $\rho_d\le (R/d_0)y^{-1}$ for all $d_0\le d\le2$. It beats any fixed power of $1/y$ as $y\to\infty$.
3. There are two translation-invariant Gibbs states of this **same** weight on the infinite lattice. They differ by at least $1/2$ in the expectation of a bounded, local, gauge-invariant plaquette reading, averaged over orientations. The pressure has a kink. The ordinary full strict thermal seed of row 1917 fails at every integer size $a\ge3$, using its seed-to-regularity implication.

Here $R$ is a ratio of plaquette stiffnesses. It is an explicit parameter of the counterexample. The assertion gives no value of $y_a$ for a Wilson block step.

### The joint integral and a mixed cell

Work on an even untwisted torus of side $L\ge4$. Write $V=L^4$, $u_p=1-x_p$ and $w_s=e^{-s u_p}$. Expand $\prod_p(w_b+e^t w_{Rb})$ as a sum over face labels $\sigma_p\in\{0,1\}$. A label 1 gives stiffness $Rb$ and a factor $e^t$. In this proof $b\ge1$. The ordinary link measure of the theorem is the marginal over these labels.

**CITED.** The site-reflection chessboard bound applies to this joint integral. In a mirror plane the face labels and tangential links in the plane are shared. After conditioning on them, the two integrals on the open sides are reflected copies. Split each nonnegative plane factor by its square root. This gives reflection Schwarz. Iterating across the even sides as in the outline's (AM6), or row 1917, bounds the probability of $j$ specified bad cells by $\delta_L^j$. Here $\delta_L$ is the chessboard norm of one bad cell. A good cell has all 24 face labels equal. A bad cell has both labels. The norm is at most the sum over the mixed patterns of the $V$-th roots of their fully copied probabilities. This last inequality follows by expanding the product of cell profiles and applying the same chessboard inequality term by term. Adjacent good cells have the same label because they share faces. [Joint-label reflection in row 1192](gap-solve20-astra62.md) · [Chessboard and the cell classes in row 1917](gap-middle-fable-check-astra62.md)

**PROVED.** If $k$ of the 24 classes in one mixed pattern have label 1, where $1\le k\le23$, then

$$
 \limsup_{L\to\infty}\|\mathbf1_{\rm pattern}\|_{\rm ch}
 \le 2^{41}R^{-3/16}.
 \tag{2}
$$

The finite-volume estimate below is uniform in $t\in\mathbb R$ and its boundary loss tends to one uniformly for $b$ in a compact interval. This order of limits will be used when the prescribed $y$ is fixed.

For $s\ge1$, one Haar face costs at most $2s^{-3/2}$. In fact its integral is

$$
 z_s=\frac2\pi\int_0^2 e^{-su}\sqrt{2u-u^2}\,du .
$$

Use $2\sqrt2/\pi<2$ and $\sqrt h\le(1+h)/2$ after $h=su$. For the lower bound on a pure integral, fix a spanning tree to the identity by Haar gauge invariance. The $3V+1$ other links still have product Haar measure. Restrict their angles to $r=1/(4\sqrt s)$. Haar probability is normalized surface measure on the unit three-sphere, since unit quaternions act on it by isometries and transitively. Polar coordinates at the identity give a factor $\sin^2\alpha$ and its integral on $[0,\pi]$ is $\pi/2$. The angle density is therefore $2\sin^2\alpha/\pi$. Concavity of sine gives $\sin\alpha\ge2\alpha/\pi\ge\alpha/2$ on $[0,1]$. With $\pi<4$, each link ball has mass at least $r^3/24\ge2^{-11}s^{-3/2}$. Each face has angle at most $4r$ by the triangle inequality on unit quaternions, so $su_p\le1/2$. With $h_L=3+1/V$ we obtain

$$
 Z_s^{1/V}\ge D_L\,s^{-3h_L/2},
 \qquad D_L=e^{-3}2^{-11h_L},\qquad
 \lim_{L\to\infty}D_L=e^{-3}2^{-33}\ge2^{-38}.
 \tag{3}
$$

Here $e=1+\sum_{j\ge1}1/j!<1+\sum_{j\ge1}2^{1-j}=3$, giving $e^3<32$. Gauge fixing and the face-angle estimate are the tree lower bound of row 1915.

At an interior top corner $z$ form the graph on the four coordinate directions. Its edge $ij$ stands for the $ij$ face with top corner $z$. Give this edge its disseminated face label. Take a maximal forest of the label-1 graph and **extend it to a spanning tree** of the complete graph using label-0 edges. All three tree faces will be integrated. The extension is the step that retains the broad stiffness.

Use corners with coordinates $1,\ldots,L-2$ in every direction, giving $N=(L-2)^4$ corners. A fold of a unit cell fixes each transverse parity of a face class. Thus each of the $k$ classes occupies $V/4$ distinct faces and occurs at four of the sixteen corner parities. If the label-1 graph has $e$ edges, its forest rank is at least $e/2$, with a surplus of at least $1/2$ for every nonempty proper graph. For a connected component on $v=2,3,4$ vertices its rank is $v-1$ and its edge count is at most $v(v-1)/2$. Equality for a nontrivial component in the bound by half its edges requires the complete graph on four vertices. Ranks add over components. At least four parity vectors have a nonempty proper graph. This last count is the parity-cube argument of row 1917. If there are no full graphs, one selected class gives four such vectors. If there are no empty graphs, use an omitted class. Otherwise a full vertex cannot neighbour an empty one, since the three edges through the changed direction keep their labels. Removing the partial vertices separates the four-cube. Removing at most three vertices leaves it connected. To see this in dimension $n$, split into two $(n-1)$-cubes. If both lose at most $n-2$ vertices, induction connects both and a matching edge survives since $2^{n-1}>n-1$. Otherwise all $n-1$ losses are on one side and its survivors touch the intact half. Dimension one starts the induction.

Summing over the parities gives rank at least $4k/2+4/2=2k+2$. Each parity occurs $N/16$ times. The $3N$ tree faces therefore include at least $m=(k+1)N/8$ stiff faces, with this real lower bound understood before rounding.

Order corners by increasing coordinate sum, breaking ties arbitrarily. Grow each completed tree from a root. An edge to a new direction $i$ marks the link from $z-e_i$ to $z$. Earlier faces at this corner omit that link. Its other incident faces have top corner $z+e_j$ for $j\ne i$. Within the chosen interior there is no wrapping ambiguity, so they cannot occur earlier. Drop all face weights outside the trees, each at most one **after** extracting the fugacity. Reverse integration in the marked links now gives exactly one $z_s$ per retained face. Each marked link occurs once in that face, with fixed multipliers on its two sides. Haar translation and inversion preserve its law. This uses the fresh-face method of rows 1917 and 1924. It permits either label to enter first in a tree.

Write $\lambda_L=N/V$. The $V$-th root of the fully copied numerator is at most

$$
 e^{tk/4}2^{3\lambda_L}
 b^{-9\lambda_L/2}R^{-3(k+1)\lambda_L/16}.
$$

The denominator includes both pure configurations. By (3) its $V$-th root is at least

$$
 D_L b^{-3h_L/2}\max\{1,e^{6t}R^{-3h_L/2}\}.
$$

Use $\max(1,z)\ge z^{k/24}$. The fugacity cancels. The remaining bound is

$$
 2^{3\lambda_L}D_L^{-1}
 b^{(3/2)(h_L-3\lambda_L)}
 R^{h_L k/16-3(k+1)\lambda_L/16}.
 \tag{4}
$$

Since $h_L\to3$ and $\lambda_L\to1$, (4) proves (2). Summing fewer than $2^{24}$ mixed patterns gives $\limsup\delta_L\le 2^{65}R^{-3/16}\le2^{-31}$. In particular $\delta_L\le2^{-30}$ eventually, uniformly in $t$ and in $1\le b\le y$ at each fixed $y,R$. No estimate in (2) conditions on an exterior.

### Fix the head before taking the volume limit

Let $m=(6V)^{-1}\sum_p\sigma_p$. Write $H,S,D$ for the fractions of all-stiff, all-broad and mixed cells. Counting four occurrences per face gives $H\le m\le H+D$ and $S\le1-m\le S+D$. Thus

$$
 m(1-m)\le(H+D)(S+D)=HS+D.
$$

**CITED.** Proposition PAIR of row 1915 with the integer contour-size correction of row 1917 uses only two inputs. Adjacent pure cells of opposite types cannot touch, and any $j$ specified mixed cells have probability at most $\delta_L^j$. Both were checked above for the labels. Hence $\mathbb E D\le\delta_L$ and

$$
 \mathbb E[HS]\le 4v_L+32v_L^2+8L v_L^{L/2},
 \qquad v_L=6400\delta_L .
$$

Eventually $v_L<2^{-17}$. It follows that $\mathbb E[m(1-m)]\le1/64$ for all sufficiently large even $L$. [Contour bound](gap-middle-fable.md) · [Integer-size correction](gap-middle-fable-check-astra62.md)

**PROVED.** At fixed $y\ge R$ vary $t$ along

$$
 b(t)=y\frac{1+e^t}{1+R e^t}\in[y/R,y].
 \tag{5}
$$

This choice gives head slope exactly $y$. Given the links, different labels are independent. The conditional probability of a stiff label on a face of deficit $u$ is

$$
 h_{b,t}(u)=\frac{e^{t-(R-1)bu}}{1+e^{t-(R-1)bu}} .
 \tag{6}
$$

At $t=-\log3$ this is at most $1/4$. At $t=2(R-1)y+\log3$ it is at least $3/4$, since $0\le u\le2$. The finite-volume mean of $m$ is continuous. Choose $t_L$ between these endpoints to give $\mathbb E m=1/2$. The parameters stay in a compact interval at each fixed $y,R$. Since $m\le4m(1-m)$ on $m<3/4$, and the same inequality holds with $m$ replaced by $1-m$ on $m>1/4$, both tails satisfy

$$
 \Pr(m\ge3/4)\ge7/16,\qquad \Pr(m\le1/4)\ge7/16.
 \tag{7}
$$

Pass to a subsequence with $t_L\to t_*$ and $b(t_L)\to b_*=b(t_*)$. Use $P_b(t)=\lim_L V^{-1}\log Z_{b,t}$ on the ordinary periodic cubes. This limit exists by the free-box boundary and tiling estimate of row 1921, equation (4). For clarity, deleting the faces between side-$n$ boxes changes the log integral by at most their number times $\|\log w\|_\infty$. After division by $V$ the cost is $O(1/n+n/L)$. The uncoupled box integrals factor. The same per-site bound compares free and periodic cubes up to $O(1/L)$. This proves the limit by first taking $L\to\infty$, then $n\to\infty$. Moving the parameters adds at most $6(|\Delta t|+2R|\Delta b|)$ to the per-site difference in absolute value.

Tilt the label fugacity by $s$, **holding $b(t_L)$ fixed**. The partition function ratio is $\mathbb E\exp(6Vsm)$. For $s>0$ use the first event in (7). For $s<0$ use the second. Pass to the limit, obtaining

$$
 P_{b_*}(t_*+s)-P_{b_*}(t_*)\ge
 \begin{cases}
 (9/2)s & s>0,\\
 (3/2)s & s<0 .
 \end{cases}
 \tag{8}
$$

The limiting pressure is convex in $t$ at fixed $b_*$. Its right slope is at least $9/2$ and its left slope is at most $3/2$. Along (5) we used only continuity, never a derivative in a moving background.

To obtain the two link states, approach $t_*$ at fixed $b_*$ through differentiability points from either side. At each such point the finite-volume expected stiff fraction tends to $P_{b_*}'(t)/6$. This follows by bounding the finite-volume derivative between its two secants and sending their widths to zero after the volume limit. By (6) the same expectation is the mean of the local link reading $h_{b_*,t}(1-x_p)$. Choose increasing periodic boxes on each side so these means approach the corresponding one-sided derivatives divided by six. Compactness gives local weak limit points. Translation and coordinate symmetry pass to each limit. The finite-link conditional integrals of continuous cylinder functions pass to the limit as well. They use finitely many continuous positive plaquette factors and their positive normalizers, uniformly continuous in the outside links and in $t$ near $t_*$. Thus both limits are Gibbs states for $w_{b_*,t_*}$. Equation (8) separates their readings by at least $1/2$.

The weight is positive and strictly increasing in $x$. Each $e^{cx}$ for $c>0$ has an absolutely convergent expansion in characters with positive coefficients. In fact $x$ is half the fundamental character, tensor powers have nonnegative multiplicities, and every spin occurs in some power. The sum of each coefficient times its dimension is the finite value at the identity. Positive sums preserve this property. Hence at a link cut the crossing factors are positive Gram kernels. The Haar gauge average over the crossing links acts as the orthogonal projection on the invariant features. Site cuts use the shared plane variables as above. This verifies reflection positivity in both senses for the link marginal, as in row 1917.

**CITED implication, with its hypotheses checked here.** Apply the full-transfer seed-to-regularity argument of row 1917, lines 131–156. At each fixed spatial box the positive character expansion gives its positive trace-class transfer kernel. Its pointwise strict positivity gives a simple top eigenvalue. The kernel and the finite partition integral vary continuously with $t$, so a strict seed at $t_*$ persists in a neighbourhood. Theorem S and the bounded-insertion covariance estimate there would then give a uniform variance bound per site on the corresponding doubling cubes for the sum of any plaquette readings bounded by one. Here

$$
 V^{-1}\partial_t^2\log Z
 =V^{-1}\operatorname{Var}\Big(\sum_p h_{b_*,t}(u_p)\Big)
   +V^{-1}\sum_p\mathbb E[h_{b_*,t}(u_p)(1-h_{b_*,t}(u_p))].
$$

The second term is at most $6/4$. Such a bound on the second derivative makes the limiting pressure differentiable in the neighbourhood, by the finite-volume quadratic Taylor inequalities. This contradicts (8). Thus $S(a;(2a)^3)\ge1/5041$ for every integer $a\ge3$. This use of S is for the full trace. The local reading in (6) itself is centre neutral.

### Locate the change of slope in the head

**PROVED.** Set $t_0=(3/4)\log R$. The free-box Hölder inequality of row 1921, equations (3)–(4), gives $P_b(t)\le6\log\|w_b+e^t w_{Rb}\|_2$, where Haar measure is used on one face. Its four Hölder factors are the four lists of faces containing a given direction. Faces in one such list have independent Haar holonomies on the free box. Now $\|w_s\|_2^2=z_{2s}\le2(2s)^{-3/2}\le s^{-3/2}$. Combining the triangle inequality with the two pure lower bounds (3) gives, for all $t$,

$$
 6(t-t_0)_+-38\log2
 \le P_b(t)+\tfrac92\log b
 \le 6\log(1+e^{t-t_0}).
 \tag{9}
$$

By (8), $3$ is a subgradient at $t_*$ for $b=b_*$. Subtract $3(t-t_0)$ in (9). The middle expression then attains its minimum at $t_*$. Bound that minimum above by its value at $t_0$ and below by $3|t_*-t_0|-38\log2$. Hence $|t_*-t_0|\le(44/3)\log2<15\log2$.

Put $p=(1+e^{t_*})^{-1}\le 2^{15}R^{-3/4}$. Then $v(d)=p e^{-b_*d}+(1-p)e^{-Rb_*d}$ and $y=p b_*+(1-p)Rb_*$. Convexity of the exponential gives the lower bound in (1). Both exponents have stiffness at least $y/R$. Since $Rb_*\ge y$, the excess above $e^{-yd}$ is at most $p e^{-b_*d}\le p$. Monotonicity of $w$ makes $\rho_d=v(d)$. For any fixed $C,\theta,d_0>0$ with $d_0\le2$, choose an integer $n>\theta$. All these weights pass the specified power bound whenever

$$
 y\ge\max\left\{R,\left(\frac{n!}{C}(R/d_0)^n\right)^{1/(n-\theta)}\right\},
$$

by $e^z\ge z^n/n!$. This includes every fixed $\theta>3/4$.

The two summands have equal posterior weight at $d_*=t_*/((R-1)b_*)$. This point lies in $(0,2)$. In fact $2\log R/3\le t_*\le4\log R/5$ by (9) and $R\ge2^{512}$. Also $y/((R-1)b_*)=1-p+1/(R-1)$ is between $3/4$ and $5/4$. Thus

$$
 \tfrac12\log R\le y d_*\le\log R .
 \tag{10}
$$

Since $y\ge R>\log R$, $d_*<1$. Differentiating the two-term sum gives $(\log w)''(1-d_*)=((R-1)b_*)^2/4\ge y^2/16$. An upper bound strictly below $y^2/16$ on this curvature throughout the window (10) rejects this family. The bare Wilson value is zero. Large-field control and accuracy at the origin do not give the window bound. For example the $j$-th derivatives of $v(s/y)$ at $s=0$, after multiplying by $(-1)^j$, lie in $[1,(1-p)^{1-j}]$ for every integer $j\ge1$. Apply Jensen to the $j$-th power of the random normalized stiffness with mean one, and use its maximum $Rb_*/y\le(1-p)^{-1}$ for the upper bound. For any fixed number of derivatives the errors can be made arbitrarily small by increasing the fixed $R$.

### What an exact block must do with the two phases

**PROVED.** This test integrates the whole exterior. Use the balanced ordinary tori in (5)–(7), at exactly the prescribed $y$. Let $F(U)=(6V)^{-1}\sum_p h_{b(t_L),t_L}(u_p)$, and let $Y$ be the output of **any** normalized block kernel. The joint distribution has the original Wilson-mixture link law as its fine marginal. Conditional independence of the face labels gives $F=\mathbb E[m\mid U]$ and $\mathbb E\operatorname{Var}(m\mid U)\le1/(24V)$. Since $\mathbb E m=1/2$ and $\mathbb E[m(1-m)]\le1/64$, we have $\operatorname{Var}(F)\ge 15/64-1/(24V)\ge3/16$. Therefore

$$
 \mathbb E\operatorname{Var}(F\mid Y)
 +\operatorname{Var}(\mathbb E[F\mid Y])\ge3/16 .
 \tag{11}
$$

For instance, suppose a step gives $\mathbb E\operatorname{Var}(F\mid Y)\le A\mathbb E\sum_\ell|\nabla_\ell F|^2$. Each link derivative of a half trace has norm at most one. Taking the real part is 1-Lipschitz, and left multiplication, right multiplication and inversion preserve the round metric. A link meets six faces. The absolute $u$-derivative in (6) is at most $(R-1)b/4$. With $4V$ links the squared gradient sum is at most $((R-1)b)^2/(4V)$. For $A$ independent of $L$ the coarse term in (11) is at least $3/16-A(Ry)^2/(4V)$. Such an exact block must carry a macroscopic variance into its output. The finite-volume actions in this test are balanced separately. The fixed action $w_{b_*,t_*}$ in (8) has the two infinite-volume states.

## One exact block of the actual Wilson action

**PROVED, author only.** Take the fine bare Wilson density $e^{-yS(U)}$, $S=\sum_p(1-x_p)$, $y\ge1$. There is a soft block of side three with the following bound on its exact coarse density $D_y$. Write $N$ for the number of coarse sites on an even periodic cube of side at least four, and $S_c$ for the same plaquette sum on that cube. For every prescribed coarse field $W$,

$$
 \frac{y}{238} S_c(W)-2^{14}N
 \le -\log\frac{D_y(W)}{D_y(I)}
 \le 18 y S_c(W)+2^{14}N .
 \tag{12}
$$

The error per site is independent of $y$ and of the periods. The density in (12) integrates all fine links. A probability for one observed coarse plaquette would be a different quantity.

**The kernel.** Put coarse sites at $3j$, at the centres of the disjoint fine cells $3j+\{-1,0,1\}^4$. For each coarse link $e$ take the three-bond straight path $P_0$ and the six detours $P_i$. Each detour takes one signed transverse step at the starting centre, goes three steps parallel to $e$, and returns to the final centre. Use their $SU(2)$ products as unit quaternions. Put

$$
 A_e=\tfrac34 P_0+\tfrac1{24}\sum_{i=1}^6 P_i,\qquad M_e=A_e/|A_e|.
$$

The norm of $A_e$ is at least $1/2$. All terms transform in the same endpoint frames. Draw $W_e$ independently given $U$, with density $z_y^{-1}\exp[-y|W_e-M_e|^2/2]$ against Haar probability. Its integral is one for every $U$. Write $E(U,W)=\sum_e |W_e-M_e(U)|^2/2$. Then $D_y(W)=z_y^{-4N}\int e^{-y(S+E)}dU$. Thus the entire partition integral is carried exactly.

This map preserves link-reflection positivity. For a cut between two layers of coarse cells, a link inside one half uses only fine links in that half. Reflection permutes the detours, taking inverses when it reverses the coarse link. A coarse half-test and its reflected partner can be integrated conditionally on $U$ in their own halves. The resulting pair is a fine half-test and its reflection. The fine Wilson link-reflection inequality applies. This argument concerns link cuts with crossing links omitted from the test algebra.

The map is outside the families in rows 1793 and 1796. On an abelian circle in $SU(2)$, vary just the middle crossing bond of $P_0$ to $e^{i\alpha}$. The other fine bonds are the identity. The conditional mean is a positive scalar times $(1+3e^{i\alpha})/|1+3e^{i\alpha}|$. The scalar is positive since $\int x e^{yx}d\nu(x)>0$ by pairing $x$ with $-x$. A fixed linear combination of the simple paths in row 1796, equation (3), restricts on this test to a Laurent polynomial of degrees $-1,0,1$. Constant absolute value on the circle forces such a nonzero polynomial to be a monomial. Indeed, the outermost Fourier coefficient of its squared modulus is the product of the two extreme nonzero coefficients, with one conjugated. The values at $1,-1,i$ rule out every such monomial. The straight-path kernel is included in this test. For the endpoint-bond family (8) in that row, the first end bond factors on the left, also after a central pin. Varying the first bond of $P_0$ with the rest fixed gives the same non-monomial response here.

**Two geometric estimates.** In the quaternion chord distance, replacing a path segment by the other two sides around a plaquette costs $|1-U_p|=\sqrt{2u_p}$. Multiplying by other transporters or reversing the path preserves the chord. Each of the six strips between a detour and $P_0$ has three faces. Cauchy–Schwarz and $|M_e-P_0|\le2|A_e-P_0|$ give

$$
 |M_e-P_0|^2\le\sum_{i=1}^6\sum_{p\text{ in strip }i}u_p .
$$

Indeed the weighted sum of the squared differences $|P_i-P_0|^2$ bounds $|A_e-P_0|^2$ by convexity, with weight $1/24$ per detour. For a coarse face compare its four links to $M_e$, then to $P_0$, then fill the straight square by its nine fine faces. To see the nine-face bound, build the square one row at a time. Each added unit face shares a connected arc with the old boundary. Replacing that arc by the rest of the unit boundary changes the old path product by a conjugate of the new plaquette or its inverse. The triangle inequality adds the nine costs. There are $4+4+9=17$ chord terms. Square their sum using Cauchy–Schwarz. Summing over faces counts each coarse link six times. A fine $ij$ face is in at most one coarse $i$-link strip and one coarse $j$-link strip. The longitudinal three-step interval is fixed by its position. In the transverse direction only one of the two adjacent coordinates can be a multiple of three. A fine face is in at most one straight tile. Therefore

$$
 2S_c(W)\le17(12E+14S),\qquad S_c(W)\le119(S+E).
 \tag{13}
$$

Fix one tree in each fine cell to the identity, by successive Haar changes of gauge with the cell centre kept fixed. $S+E$ is invariant under these changes. A tree path from the centre to a site takes its nonzero coordinate steps in increasing axis order. It has length at most four. Exactly $4\cdot81N-80N=244N$ links remain with product Haar measure. For the reference field $U^0(W)$ put every internal bond to the identity and every bond between two cells to the prescribed coarse link between them. Thus $M_e(U^0)=W_e$. Let $D_{\rm link}$ be the sum over the $244N$ remaining bonds of $|U_\ell-U^0_\ell|^2/2$.

We claim $D_{\rm link}\le 2^{22}(S+E)$. For each bond, follow the tree from its first centre to its starting site, traverse the bond and follow the other tree backwards to its centre. In tree gauge this path has value $U_\ell$. Its length is at most nine. Sort its steps by coordinate axis using at most $\binom92=36$ interchanges of perpendicular neighbours, then cancel opposite collinear steps. The resulting path is empty for an internal bond and straight between centres for a crossing bond. Every swap uses a face in the original cell or the rectangular union of the two endpoint cells. The new intermediate vertex takes its coordinates from the original three vertices, so the rectangle contains it at every swap. The squared chord divided by two to the sorted path is at most $36^2$ times the sum of $u_p$ in that rectangle, allowing repeated faces. For a crossing bond compare further to $M_e$ and then $W_e$. The squared distance divided by two to $U^0_\ell$ is at most $3(36^2+3)\sum u_p+3|M_e-W_e|^2/2$ by the strip bound. The internal-bond case uses just the first comparison.

A fixed fine face can lie in these rectangles for at most $8\cdot81$ bonds. The cell of any one of its vertices must contain an endpoint of the bond in question. At most $27$ fine bonds cross any one coarse interface between a specified pair of adjacent cells. Now $3(36^2+3)<2^{12}$, $8\cdot81<2^{10}$ and $3\cdot27<2^{22}$. This proves the claim, also across a periodic seam by lifting the pair of cells to a rectangle.

**Integrate the bounds.** Split $S+E$ into halves. Use (13) on one half and the estimate for $D_{\rm link}$ on the other. Each of the $244N$ integrals then contributes $z_{y/2^{23}}\le2(2^{23}/y)^{3/2}$ by the Haar integral bound above, which holds for every positive argument.

For the lower bound restrict each unfixed link to the ball of radius $r=1/(4\sqrt y)$ about $U^0_\ell(W)$. Its Haar mass is at least $2^{-11}y^{-3/2}$. A fine plaquette changes by chord at most $4r$. Thus $u_p(U)\le2u_p(U^0)+16r^2$. In $U^0$ only the faces crossing two coarse interfaces can have a deficit, and each coarse face occurs $3^2=9$ times. The other faces either stay inside a cell or cross one interface and return by its inverse. The seven paths change by at most their length times $r$, so $|M_e(U)-W_e|\le2(3\cdot3/4+5\cdot1/4)r=7r$. There are $486N$ fine faces and $4N$ coarse links. These estimates give

$$
 y(S+E)\le18y S_c(W)+493 N
$$

on these balls. Comparing the upper integral at $W$ with the lower at $I$, and then the lower at $W$ with the upper at $I$, cancels $z_y^{-4N}$ and **all** powers of $y$ from the $244N$ Haar factors. Their ratio per bond is at most $2^{47}$. Since $493+244\cdot47\log 2<2^{14}$, this proves (12).

**A conditional head estimate.** Suppose $\log D_y$ has a homogeneous central one-plaquette head $w'_y$ and remainder $\sum_X R_X$. Use only $r_y=\sup_\ell\sum_{X\ni\ell}\|R_X\|_\infty$, a part of each of the norms in the brief. Let $T$ be a unit imaginary quaternion. For each $d=1-\cos\alpha$ use the periodic abelian field

$$
 W^d_\nu(j)=\exp\left(\tfrac{\alpha}{2}T\sum_{\mu<\nu}(-1)^{j_\mu}\right).
 \tag{14}
$$

Every $\mu\nu$ face with $\mu<\nu$ has angle $\pm\alpha$ in the signed abelian coordinate. Each of the $6N$ faces thus has deficit $d$. Only links in directions 2, 3 and 4 can have changed from $I$, so the change in the remainder is at most $6Nr_y$. From (12),

$$
 \log\rho_d(w'_y)\le -yd/238+2^{14}/6+r_y .
 \tag{15}
$$

The bound at every larger deficit gives the supremum in this formula. If $y\ge2^{23}$ and $r_y\le y/2^{12}$, (15) gives $\rho_d\le y^{-1}$ for $1/2\le d\le2$. Indeed $1/476-1/2^{12}>1/2^{10}$, while both $2^{14}/6$ and $\log y$ are at most $y/2^{11}$ on this interval in $y$. The logarithm bound follows at the left endpoint using $\log2<1$, and then by differentiation. This is an exterior-integrated estimate for one bare step, conditional only in its conversion to a head estimate. It gives no bound on $r_y$ or the output coupling.

## Why a bounded nonplaquette remainder fails for local blocks

**PROVED, author only.** For the exact block above, on every fixed even coarse cube of side at least four there is $c>0$ such that **every** decomposition into a positive homogeneous central one-plaquette head and a remainder satisfies $r_y\ge c y$ for all sufficiently large bare $y$. The head can depend arbitrarily on $y$. The claim holds for the sup norm used in (15), without derivative control on the remainder. A general obstruction on larger cubes applies to the following family.

* Fix block side $l\ge2$. On an even coarse $n^4$ torus assume the exact bare block has a classical rate $I(W)=\lim_{y\to\infty}-y^{-1}\log[D_y(W)/D_y(I)]$ near the identity. For commuting tangent fields $B$, assume $2I(e^{\epsilon T B})/\epsilon^2\to q(B)$ where

  $$
  q(B)=\inf_a\big(\|da\|^2+s\|B-Qa\|^2\big),\qquad 0<s<\infty .
  \tag{16}
  $$

  All lattice forms have counting norm, with one positive orientation per cell. The hard-pin version uses $\inf_{Qa=B}\|da\|^2$ if it has this tangent limit.
* $Q$ is a real finite stencil followed by sampling at the coarse sites. Its coefficients depend on the two link directions and on their relative position. It maps fine gradients to coarse gradients. Write $w$ for an upper bound on the **width in direction four** of the offsets occurring in any one input-direction column of output row 2. Thus the corresponding products of a Fourier polynomial with its reversed polynomial have degree between $-w$ and $w$ in the fourth fine frequency variable.

On every even $n>2(l^4+l+w)$ these hypotheses rule out $r_y=o(y)$, even along a subsequence of bare couplings. They concern the actual classical limit of the block. Reflection positivity or the value of a one-loop coefficient alone does not imply (16).

**Why the hypotheses hold for our map.** At fixed box the elementary Laplace limit gives $I(W)=\min_U(S+E)(U,W)$, since the minimum at $I$ is zero. Bound the integral from above by its maximum integrand and from below by integrating on any open neighbourhood within $\eta$ of the minimum. Its Haar mass is positive and $\eta$ can be arbitrarily small. Constants $z_y$ cancel. For $W=e^{\epsilon T B}$ the trial $U=I$ costs $O_B(\epsilon^2)$. By the bound on $D_{\rm link}$ in the proof of (12), every tree-gauged minimizer is within $O_B(|\epsilon|)$ in each link of its reference lift, hence of the identity. Here and below the box is fixed before taking $\epsilon\to0$.

Divide the link logarithms of these minimizers by $\epsilon$. They stay in a bounded set, and the Taylor expansion of $2(S+E)/\epsilon^2$ there converges uniformly to the quadratic expression in (16), with $s=1$. The linear part of $M_e$ is precisely the weighted sum of the path integrals of $a$. Normalization leaves this imaginary tangent unchanged. Conversely, exponentiating any trial $a$ gives its quadratic value in the limit. Thus upper and lower limits agree with the infimum. Fine gradients that fix the coarse sites set the tree links to zero without changing either term. The three colour components separate and the two unforced components can be set to zero. Telescoping a fine gradient on every path gives the coarse endpoint difference. Here $l=3$, and for output direction 2 all time offsets lie between $-1$ and $1$, so $w\le2$.

**What a small remainder would force.** Suppose on this fixed torus there is a sequence $y\to\infty$ and head decompositions with $r_y/y\to0$. Differences of the remainder divided by $y$ then tend uniformly to zero, since at most $4n^4$ links can change. By testing (14) at every sufficiently small fixed $d$, the functions $-y^{-1}\log[w'_y(1-d)/w'_y(1)]$ have a limit $f(d)=I(W^d)/(6n^4)$. No derivative of the heads was taken. The tangent limit for (14) now gives $f(1-\cos\alpha)=c_n\alpha^2/2+o(\alpha^2)$ for some $c_n\ge0$. For **any** scalar coarse field $B$, the face deficits of $e^{\epsilon T B}$ are $1-\cos(\epsilon(d_cB)_p)$. First take $y\to\infty$ at fixed small $\epsilon$ and sum the finitely many head values. Then let $\epsilon\to0$. This forces

$$
                         q(B)=c_n\|d_cB\|^2\quad\text{for all }B .
 \tag{17}
$$

In particular an arbitrarily thin feature in the proposed head near $x=1$ cannot avoid this test.

**A Fourier test on a fixed cube.** Use the coarse momentum $p=(\pi,0,0,\tau)$ and a unit plane wave $J$ on direction-2 links. Here $\tau=2\pi j/n$. The wave is perpendicular to every gradient. For unit-spaced fine links write $t_i(k)=e^{ik_i}-1$ and $D(k)=\sum_i|t_i(k)|^2$. The Fourier curl is $a\mapsto(t_i a_j-t_j a_i)_{i<j}$. Expanding its squared norm gives $D(k)|a|^2-|t(k)^*a|^2$. This is also the symbol in the Sussman–Alpoge outline, lines 1733–1760. On the coarse wave the scalar is $D_c(p)=6-2\cos\tau$.

Compute $\sup_B[2\operatorname{Re}\langle J,B\rangle-q(B)]$ in two ways. Complex notation combines the real and imaginary tests, since these quadratic forms have real coefficients. From (17) the supremum is $1/(c_nD_c(p))$ if $c_n>0$. From (16), first maximizing over $B-Qa$ gives $s^{-1}$. The remaining source is $Q^*J$, perpendicular to fine gradients because $Q$ takes gradients to gradients. In unit Fourier bases it is supported at $k_m=(p+2\pi m)/l$, $m\in\{0,\ldots,l-1\}^4$. Its direction-$i$ coefficient there is $l^{-2}$ times the conjugate of the row symbol $q_{2i}(e^{ik_m})$. This follows by summing a fine wave at the sites $lj$ against the coarse wave. The geometric sum vanishes off these momenta, and the ratio of the two unit-wave normalizers is $l^{-2}$. All these $k_m$ have a nonzero first component modulo $2\pi$. Maximizing each transverse quadratic separately gives the finite number

$$
 C(\tau)=s^{-1}+l^{-4}\sum_m
 \frac{\sum_i q_{2i}(e^{ik_m})q_{2i}(e^{-ik_m})}{D(k_m)} .
 \tag{18}
$$

For a hard constraint the same maximization sets $B=Qa$ and omits $s^{-1}$. If $c_n=0$ the supremum from (17) is infinite, contradicting (18). Thus (17) requires $c_nD_c C=1$ at every one of the $n$ frequencies tested.

Set $z=e^{i\tau/l}$. For complex $z\ne0$ use the Laurent expressions in (18). In particular the denominator continues as $\sum_i(2-e^{ik_i}-e^{-ik_i})$ and the numerator uses the reversed polynomial already displayed, with real coefficients. Multiply $c_n(6-z^l-z^{-l})C-1$ by the product of the $l^4$ denominators. Each denominator has degree between $-1$ and $1$ in $z$. The resulting Laurent polynomial has exponents of absolute value at most $A=l^4+l+w$. The $n$ grid values give distinct nonzero $z$ and no denominator vanishes there. Since an ordinary polynomial of degree at most $2A$ has at most $2A$ distinct roots unless it is zero, (17) forces a polynomial identity when $n>2A$.

There is an explicit point where the identity fails. Choose $\eta>0$ by $\sinh(\eta/2)=1$, and let $z=e^{-\eta/l}$, so $\tau=i\eta$. Now $\cosh\eta=3$ and the **coarse** factor vanishes. All **fine** denominators have strictly positive real part. Indeed the closest that $(\pi+2\pi m_1)/l$ comes to a multiple of $2\pi$ is $\pi/l$. The real parts from coordinates 2 and 3 are nonnegative. Coordinate 4 contributes at least $2-2\cosh(\eta/l)$. Thus the real part is at least

$$
 4\left[\sin^2\!\left(\frac{\pi}{2l}\right)
         -\sinh^2\!\left(\frac{\eta}{2l}\right)\right]>0 .
$$

The strict inequality follows from $\sin(\pi/(2l))>1/l>\sinh(\eta/(2l))$, by strict concavity of sine on $[0,\pi/2]$ and strict convexity of hyperbolic sine on $[0,\eta/2]$. At this point the polynomial equals minus the nonzero product of the fine denominators. This contradiction proves the claim. In our example $2(3^4+3+2)=172<256$. If the asserted eventual positive lower bound on $r_y/y$ failed on that box, nearly minimizing decompositions would supply the sequence just excluded.

This extends the classical-image and axial-momentum test of row 1479 and its check. That row identifies the classical action as the natural centre, following Hasenfratz and Niedermayer. Its test uses a specified block and stiffness. Here the position of a pole rules out **every** finite stencil in (16) at every fixed positive soft stiffness, even with a free choice of the central head and its coefficient. The test also works if the constant noise term in (18) is replaced by a fixed Laurent polynomial in the coarse frequency. One increases the degree bound by its degree times $l$. [Earlier classical-image test](gap-k2-signed-readout-fable.md) · [Axial-symbol check](gap-k2-signed-readout-check-astra62.md)

**Two fields suffice for the side-three map. PROVED.** On any even coarse cube of side at least four, let $B_A$ have direction-2 component $(-1)^{j_1}$, and let $B_D$ have direction-2 component $(-1)^{j_1+j_3+j_4}$. Set the other components to zero. With $W_A=e^{\alpha T B_A}$ and $W_D=e^{\alpha T B_D}$, there are respectively $N$ and $3N$ faces with deficit $1-\cos(2\alpha)$. Every other face has deficit zero. Thus in three copies of the action difference at $W_A$ minus one at $W_D$, relative to $I$, **every** one-plaquette head cancels at every $\alpha$.

Use (18) just at the real momentum $(\pi,0,0,0)$ of $B_A$. Its aliases have $e^{3ik_2}=1$. In each detour the contribution from the transverse outgoing bond cancels its return, since their bases differ by three steps in direction 2. The three longitudinal bonds give the factor $1+e^{ik_2}+e^{2ik_2}$. Thus only the 27 aliases with $k_2=0$ contribute, only column 2 survives, and its symbol has modulus at most three. In the three aliases with $k_3=k_4=0$, $D(k)\ge1$ since the first momentum is $\pi/3$, $\pi$ or $5\pi/3$. In the other 24, $D(k)\ge4$ since a nonzero third or fourth momentum contributes three more. Hence the dual supremum for $J=B_A/\sqrt N$ is at most

$$
 1+3^{-4}(3\cdot9+24\cdot9/4)=2 .
$$

Testing all scalar multiples of $J$ in the dual inequality yields $q(B_A)\ge|\langle J,B_A\rangle|^2/2=N/2$. For $B_D$ the fine trial $a=0$ gives $q(B_D)\le N$. By the tangent limit, at fixed box there is a sufficiently small fixed $\alpha>0$ with

$$
             3I(W_A)-I(W_D)\ge N\alpha^2/8 .
 \tag{19}
$$

Before taking $y\to\infty$, the absolute value of the corresponding combination of negative log density ratios is at most $8Nr_y$. Indeed the head cancels, and each field differs from $I$ only on the $N$ direction-2 links, at a cost at most $2Nr_y$ per action difference. The Laplace limit gives $\liminf r_y/y\ge\alpha^2/64$. This proves the claim on the $4^4$ cube itself, without continuation to a complex momentum. The choice of $\alpha$ in (19) may depend on the fixed box.

**An explicit lower bound on the $4^4$ cube. PROVED.** Set $N=256$ and $\alpha=2^{-100}$. The identity trial gives $I(W_D),I(W_A)\le N\alpha^2/2$. At a tree-gauged minimizer for $W_A$, the bound on $D_{\rm link}$ gives $|U_\ell-U^0_\ell|\le2^{11}\sqrt N\,\alpha$ on each bond. The reference is within chord $\alpha$ of the identity. An angle on the unit sphere is at most twice its chord, by concavity of sine on $[0,\pi/2]$. Thus every fine link logarithm $a_\ell$ has length at most $d_1=2^{17}\alpha$.

For a path of $m\le5$ bonds put $P(v)=\prod_j\exp(\pm v a_j)$ in path order, and let $h$ be their signed sum. The product rule and unit norms give $|P'|\le m d_1$ and $|P''|\le(m d_1)^2$ for $0\le v\le1$. Taylor's integral remainder gives $|P(1)-1-h|\le(m d_1)^2/2$. Both $|P(1)-1|$ and $|h|$ are at most $m d_1$. Thus the error between their squares on a fine face is at most $64d_1^3$. On a coarse bond write $A_e=1+(Qa)_e+v_e$. The same path estimate gives $|v_e|\le25d_1^2/2$. Since $Qa$ is imaginary and $|A_e|\le1$, $1-|A_e|\le1-\operatorname{Re} A_e\le |v_e|$. It follows that $|M_e-1-(Qa)_e|\le25d_1^2$. Expanding $W_A$ costs at most another $d_1^2/2$. The lengths of $W_A-M_e$ and $\alpha T B_A-Qa$ are at most $11d_1$ and $6d_1$, respectively. For the first use $|M_e-1|\le2|A_e-1|\le10d_1$. The error between these squared lengths is at most $17\cdot26d_1^3<512d_1^3$.

There are $486N$ fine faces and $4N$ coarse links. The error in twice the total action against the quadratic form is at most $2^{16}N d_1^3=2^{67}N\alpha^3<N\alpha^2/32$. The quadratic cost is at least $\alpha^2 q(B_A)$ by projecting onto the forced colour. Thus $2I(W_A)\ge (15/32)N\alpha^2$, which gives (19) for this explicit $\alpha$.

To pass back to finite $y$, write $Z(W)=z_y^{4N}D_y(W)$. On the $244N$ unfixed bonds restrict to balls of angle $1/y$ around any minimizer. The Haar mass per bond is at least $2^{-5}y^{-3}$ for $y\ge1$. Each fine plaquette term changes by at most $4/y$. Each coarse pin term changes by at most $14/y$, since its unnormalized mean changes by at most $(7/2)/y$, and radial normalization on $|A|\ge1/2$ costs at most a factor four by the triangle inequality. Summing gives an action increase at most $2000N/y$. The trivial upper integral bound and these balls yield

$$
 0\le -\log Z(W)-yI(W)\le 2^{12}N(1+\log y).
$$

The combination at $W_A,W_D,I$ has coefficients $3,-1,-2$. Its lower bound loses at most $3\cdot2^{12}N(1+\log y)$. For $y\ge2^{250}$ this loss is at most $Ny\alpha^2/16$. It holds at the left endpoint by $1+250\log2<256$, and $y/(1+\log y)$ increases for $y>1$. Combining (19) with the $8Nr_y$ upper bound proves

$$
             r_y\ge 2^{-207}y\qquad (y\ge2^{250},\ n=4).
 \tag{20}
$$

**PROVED consequence for a fixed finite number of steps.** Suppose the joint tangent rate is the infimum of $\|da_0\|^2+\sum_{j=1}^k s_j\|a_j-Q_j a_{j-1}\|^2$ with $a_k=B$, each $s_j>0$, and finite stencils as above. In the dual maximization put $e_j=a_j-Q_j a_{j-1}$. Then $B=Q_k\cdots Q_1a_0+\sum_j Q_k\cdots Q_{j+1}e_j$, with the empty product equal to the identity. Maximizing separately in $e_j$ adds $s_j^{-1}\|(Q_k\cdots Q_{j+1})^*J\|^2$. Each is a finite Fourier polynomial in the final frequency for a unit coarse wave. Indeed its convolution kernel between two final sites vanishes when their two finite sets of inputs are disjoint. The contribution from $a_0$ has exactly the fine denominators in (18), now with the product block side. The same complex point excludes a return to an $o(y)$ remainder on all sufficiently large even tori. This consequence assumes the stated joint tangent rate at fixed depth.

## Summary

**PROVED.** For the bare $SU(2)$ Wilson action, the side-three kernel carries the exact partition integral and gives the full density estimate (12). For $y\ge2^{23}$ it gives $[D_y(W^d)/D_y(I)]^{1/(6N)}\le y^{-1}$ for $d\ge1/2$ on (14). Formula (15) gives the same bound for the head if $r_y\le y/2^{12}$. On the $4^4$ coarse torus, (20) forces $r_y\ge2^{-207}y$ for $y\ge2^{250}$ for every head. Whether any head achieves the upper budget $y/2^{12}$ remains open. The pole test rules out a sublinear remainder for the larger family (16).

**PROVED.** At every prescribed $y\ge2^{512}$, a reflection-positive one-plaquette action with zero remainder can have two phases, exponential suppression (1), and uniform error at most $2^{-369}$ in its normalized weight compared with Wilson. This strengthens the fixed-field power test of row 1924. At balanced finite volume, (11) tests any exact marginal with the exterior integrated. The full-trace seed failure uses the cited transfer implication. The result for the balanced finite-volume actions is distinct from the infinite-volume statement at the single limiting action.

**ARGUED.** These tests limit two proposed choices for $B(y)$. A class specified only by head slope, tail, reflection positivity and a small remainder can contain the coexisting actions. An exact block could carry their phase into its output. Coexistence alone therefore tests a claim of a strong exit, without refuting (iii) in isolation. Conversely a class that allows only $o(y)$ nonplaquette terms cannot contain even the bare Wilson image under the blocks of (16) when $y'=y+O(1)$. The brief permits a $y$-dependent sup bound. An order-$y$ leading interaction or a different quadratic block law lies outside this obstruction.

**CITED scope.** The TWIN of row 1915 fails the stipulated tail eventually by row 1925. The new weights pass it. The Wilson block in (12) is outside the named straight-path, whole-face and endpoint-mean families. Neither (11) nor (12) assumes a gap at a frozen exterior, the premise defeated by WELL and CHIMNEY-WELL. The Fourier obstruction already acts in a commuting colour direction. It supplies no Wilson-specific sign that would distinguish $SU(2)$ from compact $U(1)$. The spin twins of row 1947 have different link-gauge structure. No periodic neutral-seed inference for $U(1)$ is used. [SU2 ladder](ladders/SU2.md) · [Twin comparison](gap-select-fable.md)

**GUESSED.** The full classical block action of row 1479 could serve as the leading interaction, with a separate estimate on its shape between scales.

The open steps are inclusion of the release's last-scale actions, an exterior-integrated fluctuation estimate on that class, control of the entire remainder under iteration, and a two-sided signed decrement down to a stated $y_a$. No band endpoint moved. The new proofs are hand arguments by Codex. They have no cross-provider check or Lean run. No numerical computation enters them.

RESULT: (W-par-LF) remains open. One exact bare Wilson block satisfies (12). Every one-plaquette head leaves $r_y\ge2^{-207}y$ on the $4^4$ torus for $y\ge2^{250}$. The finite-stencil obstruction extends to (16). At every prescribed $y\ge2^{512}$, two Gibbs states can coexist despite an exponentially suppressed head and zero remainder. No Wilson repeat threshold was established.

## Repo search for row 2189

Research at `b66801d6f`. The material above is row 1953. The November 8 search on main and PRs 10114, 10133, 10134 and 10141 located a raw plaquette charge (PR 10114, `LFPRICE.md` 202–237) and bounds on flat fibre minima (PR 10141, `fp1.md` 142–165). I checked both passages. The paired-mean one-loop estimate on PR 10114 bounds cumulative finite parts (`REVIEW_UNIFORM_ONE_LOOP_COUPLING_ASTRA.md` 278–295). These results give neither a return for the compact boundary measures below nor the sign of each step. The target-specific prior file is absent. The open registry has no separate W-par owner. Rows 2190–2192 have different assignments. [November 8 search](prior/repo-search-2026-11-08.md) · [Row 1959, including its exact time-cut representation](gap-wpar-class-astra62.md)

### Proposed test, recorded before computation

Test row 1959's growing auxiliary representation on actual Wilson cell boundaries. The target is a head read from the action, a positive lower decrement and a finite upper decrement, both uniform in depth and torus. Use the bare Wilson plaquette coefficient as the coupling and test at the explicit value $Y=2^{2^{41}}$. The first comparison is between an exact cell and the union of such cells. Preserve the full mass in each sector. Price the dependence on the retained boundary variables before projecting them out.

The cheap falsifier is the normalized transfer across one retained elementary interface. Give its two sides independent boundary data and divide out their individual weights by a four-value ratio. If one can force its logarithm to grow proportionally to the number of independent patches at fixed $Y$, reject a depth-independent order-$Y$ bound on the entire auxiliary interface. This tests only that norm. A bound per auxiliary variable and a bound after integrating the seam remain candidates. Test the same operation on compact U(1) with Wilson cost $Y(1-\cos\theta)$. A gain present there cannot supply the required signed physical drift. Passing a finite example would establish no upper bound on all backgrounds. After the test, attempt the exact local class and the coupling estimate separately. Only a uniform signed return with the exact carry would give an endpoint.

### The interface test at finite coupling

On a spatial periodic cube of even side $m=4\cdot3^k$, retain the two spatial link fields $A,B$ on consecutive fine time slices. Integrating the temporal links of the Wilson layer gives its kinetic factor
$$
 K_y(A,B)=\int\exp\!\left[-y\sum_{e=uv}q(A_e^{-1}g_u B_e g_v^{-1})\right]\prod_u dg_u,
 \qquad q(h)=1-\operatorname{Re}h .
$$
Here $\operatorname{Re}=\tfrac12\operatorname{tr}$ on unit quaternions. There are three positive spatial bonds per site. The actual one-step transfer also has a spatial weight on each side. Those two weights cancel from the ratio below. This is the elementary interface of the bare Wilson torus, with its temporal gauge integration included.

Set $A=I$, $B_2(x)=(-I)^{x_1}$ and $B_1=B_3=I$. Each $12$ plaquette of $B$ has product $-I$. Its four gauged bonds $h_e=g_uB_e g_v^{-1}$ have the same central plaquette. The triangle inequality and $|1-h|^2=2q(h)$ give $4\le 8\sum_{e\in p}q(h_e)$. Each spatial link occurs in at most two of the $m^3$ tested plaquettes. Hence $K_y(I,B)\le e^{-ym^3/4}$. Centrality gives $K_y(B,B)=K_y(I,I)$ and $K_y(B,I)=K_y(I,B)$. In the diagonal integral restrict every $g_u$ to angular radius $1/16$. The SU(2) Haar mass is at least $(1/16)^3/24>2^{-17}$ by the sine density above. Each link then has $q\le(1/8)^2/2=1/128$. It follows that for $y\ge256$,
$$
 \log\frac{K_y(I,I)K_y(B,B)}{K_y(I,B)K_y(B,I)}
 \ \ge\ 2m^3\big[(1/4-3/128)y-17\log 2\big]\ \ge\ ym^3/4 . \tag{2189.1}
$$
The estimate uses $\log 2<1$ and $(1/4-3/128-1/8)256=26$. It applies at $Y$. Even arbitrary separate normalizations depending on $A$ or $B$ cancel. In a representation retaining this entire elementary interface, a uniform order-$y$ oscillation per *coarse face* fails as the cut area grows. This does not estimate the mixed difference after integrating the cuts of a thick block. For compact U(1), use the same signs, $q(e^{i\theta})=1-\cos\theta$, and the same radius. The Haar mass is $1/(16\pi)>2^{-17}$ and the proof gives the identical bound. The interface contrast therefore gives no physical decrement. The remaining attempt prices individual boundary links and tests a signed observable of the visible, integrated law.

### A visible coupling test

Take two elementary plaquette holonomies $P,Q$ based at the same site in the complementary planes $12,34$. Their edges are disjoint. Measure the normalized half-trace difference between the two orders of traversal,
$$
 d(P,Q)=1-\operatorname{Re}(PQP^{-1}Q^{-1}),\qquad D(\mu)=\mathbb E_\mu d(P,Q).
$$
Row 1953's block has one conditionally independent Wilson pin per output edge. The proposed head first matches $D$ to a bare Wilson value on the coarse torus. The test is whether that match can have bounded additive drift even at the first step, independent of the complexity of the rest of the action. Before any numerical or Lean run, reject this readout if a lower bound on the actual blocked $D$ exceeds the upper bound on $D$ of every bare law with coupling at least half the input. An overlap would be inconclusive. If the pin causes the failure, remove its effect on the second moments exactly and test the conditional means. The two-plaquette quantity is measured after integrating all the boundary variables. It also has a same-word compact U(1) comparison.

**Bare comparison.** Use row 1963, (5), checked in row 1966. On every untwisted even Wilson torus of periods at least four it gives
$\mathbb E\exp[(y/2)(q(P)+q(Q))]\le 8$ by setting the two profile entries to $1/2$ and all others to zero. For $p=\operatorname{Im}P$, $v=\operatorname{Im}Q$, quaternion multiplication gives $d=|PQ-QP|^2/2=2|p\times v|^2$. Also $|p|^2\le2q(P)$. Thus $d\le 2(q(P)+q(Q))^2$. For $x\ge0$, $x^2e^{-x}\le4/e^2<9/16$ by differentiation and $e>8/3$. Consequently
$$
                      D(\mu_y)\le 36/y^2. \tag{2189.2}
$$
Row 1963's input concerns the interacting Wilson law at finite coupling. [Profile estimate](gap-return-astra62.md#a-bound-for-the-bare-wilson-law-with-room-to-spare) · [Check of (5)](gap-return-astra62-check-opus.md) · [Earlier qualitative use of the two-plaquette Gram determinant](gap-solve14-astra62.md)

**The pin calculation.** Write $H\in S^3$ for a central Wilson pin with density proportional to $e^{s x}$, $x=\operatorname{Re}H$, and normalized Haar measure. Put $m_s=\mathbb E x$, $b=m_s/s$, $r=1-4b$. In the three directions perpendicular to the real axis the common second moment is $b$. Indeed infinitesimal rotation in an $(x,h_i)$ plane, integrated against Haar on $S^3$, gives $s\mathbb E h_i^2=\mathbb E x$. Off-diagonal moments vanish by reflection. A pin centred at a unit quaternion $u$, on either side, therefore has raw second-moment matrix $bI_4+r uu^{\mathsf T}$. Also $m_s\le1$ and $m_s\ge1-3/(2s)$: in the density proportional to $e^{-sq}\sqrt{q(2-q)}$, integrate the derivative of $e^{-sq}q^{3/2}\sqrt{2-q}$ to obtain $s\mathbb E q=3/2-\tfrac12\mathbb E[q/(2-q)]$. All terms are integrable.

Conditional on the fine field, the four independent pins around one plaquette compose, including reversed edges. Centrality moves the noise factors through the deterministic edge centres, and inversion preserves their law. Equivalently, average the second-moment matrix four times using the preceding affine formula. The loop then has moment $b_4 I_4+\lambda u u^{\mathsf T}$, where $u$ is the loop of centres, $\lambda=r^4$, $b_4=(1-\lambda)/4=b(1+r+r^2+r^3)$. The two plaquettes are conditionally independent. If $u,v$ are their centre holonomies and $h(u)=|\operatorname{Im}u|^2$, taking the trace of the products of their imaginary $3\times3$ moment matrices gives the exact identity
$$
 \mathbb E[d(P,Q)\mid\text{fine field}]
 =12 b_4^2+4b_4\lambda[h(u)+h(v)]+\lambda^2 d(u,v). \tag{2189.3}
$$
The identity uses $\mathbb E|p\times v|^2=\operatorname{tr}M_p\operatorname{tr}M_v-\operatorname{tr}(M_pM_v)$ for independent vectors. It applies to arbitrary centre fields and any earlier law. At $s\ge256$, $m_s,r\ge63/64$ and $r^3\ge 1-3/64$. This gives $b_4\ge 7/(2s)$. At $s=y$ the actual blocked law hence has $D\ge147/y^2$ at every such coupling, including $Y$. Any bare Wilson match to this observable has $y'\le 6y/\sqrt{147}<y/2$, by (2189.2). Such a match cannot have bounded additive loss from arbitrarily large inputs. The conclusion also applies if a match fails to exist. It tests a two-loop measurement, with no bound on the rest of the action.

### Repair tests

First remove the last pin exactly. The measured one-loop moment satisfies $\mathbb E h(P)=3b_4+\lambda\mathbb E h(u)$. With the corresponding equation for $Q$, (2189.3) recovers $\mathbb E d(u,v)$ by division by $\lambda^2$ at $s\ge256$. Test whether the *previous* layer's angular fluctuations still force this recovered moment outside the bounded-decrement Wilson range. As a positive alternative, change the seven-path weights in the leading action if its transverse quadratic response amplifies independent pin noise. Require a uniformly nonsingular polar mean and a uniform bound on the regular part of the transverse covariance at every depth. This last test is necessary for this choice of a weak-field class. Passing it would leave the compact interacting return to prove.

**Removing the final pin still fails for the original seven-path weights.** Suppose the preceding step independently pins its links at strength $s\ge4096$ given *any* centre field. Apply row 1953's side-three mean with weights $3/4,1/24,\ldots,1/24$ to that output. Use the two plaquettes of (2189.2) on the new grid. Conditional on the preceding centres and all input links except the middle straight bond of each of their eight edges, those eight bonds are independent tilted Haar variables. Each selected bond occurs only on its own straight path among these means. Its longitudinal coordinate runs from $1$ to $2$ modulo three, so it cannot be an end connector. Its transverse coordinates are all multiples of three, so it cannot be on a displaced parallel segment. Distinct coarse edges give distinct selected bonds on the specified tori.

Up to fixed left and right isometries, each output link consequently has law $F_c(H)=(H+c)/|H+c|$, $|c|\le1/3$, where $H$ is a Wilson pin centred at some unit $u$. For every real unit four-vector $v$, putting $t=v\cdot u$ gives
$$
 \mathbb E(v\cdot F_c(H))^2
 \ge \tfrac9{16}\left[b(1-t^2)+(m_s t+v\cdot c)^2\right]
 \ge \frac{15}{32s}. \tag{2189.4}
$$
The variance perpendicular to $u$ is $b=m_s/s$, the parallel variance is nonnegative, and axial symmetry kills the cross terms. When $|t|\le3/8$, use $m_s\ge127/128$ and $1-t^2\ge55/64$. Otherwise $|m_s t+v\cdot c|\ge (127/128)(3/8)-1/3>1/32$. Then $9/(16\cdot32^2)>15/(32s)$ for $s\ge4096$. This handles arbitrary background orientations and detour values.

Write $a=15/(32s)$. A unit quaternion law whose raw second-moment matrix $M$ satisfies $M\succeq a I_4$ has, **for all quadratic tests**, the same moments as a mixture with Haar weight $4a$. Indeed $(M-aI_4)/(1-4a)$ is positive of trace one. Its spectral decomposition realizes it by point masses on unit eigenvectors. Quaternion multiplication is bilinear and inversion linear, so moments of products of independent factors can be calculated using these replacement laws. A four-fold product with at least one Haar factor is Haar. Each plaquette therefore has a common second-moment floor $a_4 I_4$, with $a_4=[1-(1-4a)^4]/4\ge4a(1-12a)\ge11/(6s)$. The latter inequality holds already at $s=4096$ and improves after multiplying by $s$ as $s$ increases. Apply the same mixture to the two independent plaquette products. On the Haar–Haar contribution $\mathbb E d=3/4$ and $d$ is nonnegative on every other contribution. This proves
$$
                    D(M_\#\mu_{\rm pinned})\ge12a_4^2\ge\frac{121}{3s^2}. \tag{2189.5}
$$
The conditioning can now be removed. This is an estimate on the *unpinned centres of the second step* under the actual law. The exact inversion of (2189.3) gives this same quantity for any final pin of strength at least 256.

In particular, use row 1770 at $a=y_{1770}$ for the first step. Its Wilson plaquette coefficient and first pin strength both equal $s=4y_{1770}$. Thus $s=4Y$ uses the original row at precisely its named coupling. Use compatible rectangular tori with all final periods even and at least four. Any bare Wilson coupling $z$ matched after exact last-pin removal satisfies $z\le(6\sqrt3/11)s<(19/20)s$. A two-step additive lower return $z\ge s-2\delta_2$ fails whenever $s\ge40\delta_2$ and $s\ge4096$. Even if the first step uses row 1770's Hessian head, a change of at most a fixed amount there cannot absorb this loss. Only the *exact kernel* of row 1770 is needed. Its checker qualified the bulk limit and its charged arithmetic. Row 1792 checked both arithmetic endpoints, all scalar nodes and the zero-momentum charged witnesses, leaving the full charged check and analytic reduction conditional. [Row 1770, Wilson units](gap-floor-fl2b-astra62.md) · [Check 1791](gap-floor-fl2b-astra62-check-opus.md) · [Lean scope in row 1792](gap-fl2b-lean-astra62.md)

**Twins and scope.** Use the same two group words and the representation $z\mapsto\operatorname{diag}(z,z^{-1})$ on the compact circle, with normalized half trace and cosine pins. Both routed words $PQ$ and $QP$ can have nonconstant trace. They agree for every field, also after sign reversal of either input charge, so their squared difference $d$ is identically zero. The nonzero lower bound in (2189.5) distinguishes these groups. It is generated by angular noise even with all earlier centres flat. It cannot identify the sign of the physical running coupling. The bare-Wilson two-loop fit and its final-pin repair fail for the stated maps. An action readout or a different classical reference at each depth escapes both tests.

### A class of depth-dependent quadratic actions that does return

Change the straight-path weight to $u=13/25$ and each of the six detour weights to $w=2/25$. Use the same side-three paths as row 1953. For each edge let $A=uP_0+w\sum_iP_i$ and $M=A/|A|$. The lower bound $|A|\ge u-6w=1/25$ makes this gauge-covariant map smooth on the entire compact configuration space. At each step use an independent normalized Wilson pin of strength equal to the bare parameter for the calculation of the quadratic reference. Integration of the pin gives one pointwise, so each twisted or untwisted finite-volume partition integral is exact when all fields and constants are carried. In any use of row 1751's carry one must retain those masses at the required time extents.

Let $Q$ be the linearization of $M$ at identity, in integrated link coordinates and counting norms. In each colour it averages the seven signed path integrals. For a closed coarse current $J$, let $F$ copy its value to the three successive fine links on each straight string and vanish elsewhere. Let $\Delta$ be the nonnegative componentwise nearest-neighbour lattice Laplacian. The following identity is on the whole divergence-free current space:
$$
 Q^*J=(I-w\Delta)FJ,\qquad \|Q^*J\|_2^2\le c\|J\|_2^2,\qquad c=3u^2+18w^2=579/625. \tag{2189.6}
$$
For direction $\nu$, denote $J_{x,\nu}$ by $j_x$. With zero transverse offset, the first, middle and last child bonds carry $(u-w)j_x+w j_{x-e_\nu},\ u j_x,\ (u-w)j_x+w j_{x+e_\nu}$. Indeed the first end connectors from the other directions give $w\sum_{\mu\ne\nu}(J_{x,\mu}-J_{x-e_\mu,\mu})=-w(j_x-j_{x-e_\nu})$. At the last bond use the opposite sign at $x+e_\nu$. At each of the six transverse offsets the three bonds carry $w j_x$. All other values vanish. The transverse offset cells are disjoint modulo three. These are precisely the coefficients of the Laplacian formula. The two endpoint averages each have norm at most $u\|j\|_2$ by translation invariance and $u\ge w$. Summation gives (2189.6). Equality holds when the current has just one component and is constant in that component's direction, including nonzero transverse Fourier waves. The image again has zero divergence since $Q$ telescopes fine gradients to coarse gradients. For the weights of row 1953 the squared norm on this invariant family is instead $55/32$. Thus repeated independent unit Gaussian pins there contribute at least $\sum_{i=0}^{k-1}(55/32)^i$ times the squared source norm at depth $k$. Row 1959's pole count at fixed depth does not estimate this growth.

**Uniform return on all nonzero momenta.** Divide the quadratic energy by the common bare Wilson coefficient $y$, so the free Wilson covariance on transverse sources is $C_0(p)=1/D(p)$, $D(p)=\sum_i(2-2\cos p_i)$, and a unit relative pin adds $I$. Exclude the zero momentum harmonic sector. Use representatives $p\in(-\pi,\pi]^4$. On each compatible torus and at every depth,
$$
 C_k(p)=|p|^{-2}I+R_k(p),\qquad 0\preceq R_k(p)\preceq27 I. \tag{2189.7}
$$
All matrix orders are quadratic forms restricted to currents orthogonal to fine or coarse gradients at the specified momentum. This holds for the entire indicated interval of input remainders at one step. The linear part of the return contracts differences of bounded remainder forms by $579/625$ in the supremum operator norm.

Here are the details. For a unit-normalized coarse Fourier source the coefficient on fine alias $\theta=(p+2\pi a)/3$ in direction $\nu$ is
$$
 3^{-2}(1+e^{-i\theta_\nu}+e^{-2i\theta_\nu})(1-wD(\theta))j_\nu .
$$
This follows from (2189.6), the three translated bonds of $F$, and the ratio of the unit Fourier normalizations in four dimensions. Denote this vector map by $K_\theta$. For a form $C$ put $\mathcal T C(p)=\sum_\theta K_\theta^* C(\theta)K_\theta$. Independent Gaussian noise gives $C_{k+1}=I+\mathcal T C_k$. The norm in (2189.6) gives $\sum K_\theta^*K_\theta\preceq cI$. For $E(p)=|p|^{-2}I$ each nonprincipal alias has $|\theta|\ge\pi/3>1$, so their total in $\mathcal T E$ is between $0$ and $cI$. The principal alias is $\theta=p/3$. On component $\nu$ it contributes $E(p)$ times
$$
 B_\nu^2,\qquad B_\nu=(1-wD(\theta))(1-D_\nu(\theta)/3),\qquad D_\nu=2-2\cos\theta_\nu .
$$
Here $0\le B_\nu\le1$ since every $D_i\le1$. Also $1-B_\nu^2\le(2w+2/3)|p|^2/9$. Therefore $0\preceq I+\mathcal T E-E\preceq(1+c)I$. For the base, $4|p|^2/\pi^2\le D(p)\le |p|^2$ and $0\le |p|^2-D(p)\le |p|^4/12$ by the sine bounds and Taylor's theorem. Thus $0\le 1/D-1/|p|^2\le\pi^2/48<1$. Positivity and $1+c+27c\le27$ give the induction. Inverse precision at small momentum has coefficient one, with error at most $27|p|^4$ in this normalization. The bounds allow a new matrix-valued shape at every depth. Boundedness of this Fourier remainder alone gives no rooted polymer estimate.

The class contains all three free colours at $y=Y$ and the identical one-colour quadratic tangent of compact U(1). The Gaussian theory in the invariant class has infrared stiffness exactly $y$ at *every* depth. Thus this proved return is strictly insufficient for the signed decrement. The test concerns a quadratic model. Applying it directly to the compact Hessian at finite coupling would omit the score covariance.

### One interacting estimate for the changed weights

Let $p$ now denote one chosen coarse plaquette and put $f(V)=q(V_p)$. Give every link its unit-sphere metric and use the sum of squared link gradients. With $M$ the $13/25$ mean above, the following estimate holds on the **compact interacting** untwisted bare Wilson torus, all final periods even and at least four:
$$
 \left(\mathbb E_{\mu_y}\|\nabla(f\circ M)\|_2^2\right)^{1/2}
 \le \frac{99}{100}
 \left(\mathbb E_{\mu_y}\|(\nabla f)(M(U))\|_2^2\right)^{1/2},
 \qquad y\ge 2^{40}. \tag{2189.8}
$$
In particular this holds at $Y$ and $4Y$. If one applies a final Wilson pin of strength $s$, the conditional expectation of $f$ given the fine field is $1-m_s^4\operatorname{Re}M(U)_p$. Substituting the corresponding averaged observable of the centres multiplies both sides of (2189.8) by $m_s^4$. This is a pullback bound on a specified observable under the actual law.

**Proof.** Left-trivialize tangent and cotangent vectors by $\dot V_e= X_e V_e$. A current $J$ evaluated at $M$ is horizontal here if its outgoing sum minus its incoming sum is zero at each coarse site, with an incoming current transported to that site by $\operatorname{Ad}_{M_e^{-1}}$. The gradient of any gauge-invariant function has this property by differentiating vertex gauge changes.

Call a coarse edge good if all six detours differ from its straight path by chord at most $\eta=2^{-13}$. For path $P_i$ the input current induced at the start of that path, after taking out its weight, is
$$
 J_i=\operatorname{Im}(J_e M_e P_i^{-1})/|A_e|.
$$
Indeed $J_e M_e$ is tangent to the sphere at $M_e$, and differentiation of radial projection pairs it with $\dot A_e/|A_e|$. Transport this current along the path when differentiating a bond. On a good edge $|A_e|\ge1-\eta$, $|M_e-P_0|\le2\eta$ and $|M_e-P_i|\le3\eta$. Hence $|J_i-J_e|\le8\eta |J_e|$. The error at the terminal vertex when replacing $\operatorname{Ad}_{P_i^{-1}}J_i$ by $\operatorname{Ad}_{M_e^{-1}}J_e$ is at most $14\eta |J_e|$, using $\|\operatorname{Ad}_a-\operatorname{Ad}_b\|\le2|a-b|$. On every edge both replacements have error at most $26|J_e|$, since $|A_e|\ge1/25$.

For precision about summing this error, construct the comparison fine current bond by bond. On the isolated longitudinal pieces of a detour and the middle straight bond use $J_e$ transported in the actual path frame up to the bond. On the first central bond sum the outgoing start currents and incoming end currents of all the paths using it, replacing them by $J_e$ and $\operatorname{Ad}_{M_e^{-1}}J_e$ in the coarse vertex frame. On the last central bond use its terminal vertex frame, with the opposite sign for a connector leaving in the negative direction. Transporting the entire sum back to the fine bond frame is an isometry. Horizontality now gives precisely the two endpoint averages in (2189.6), with unitary transports on the incoming terms. Each average has $\ell^2$ norm at most $u\|j\|_2$. The isolated pieces have the same norms as in (2189.6). Thus the comparison current has norm at most $\sqrt c\,\|J\|_2$ even when the adjoint frames differ.

For the difference use the nonnegative matrix $B_{he}$ whose entry is the sum of the path weights for occurrences of fine bond $h$ in coarse edge $e$. Its column sums are at most five by path length. A fine bond can be longitudinal for at most one coarse edge: the ternary transverse offsets and longitudinal intervals identify it. A connector also uses it only when it is an end bond on a central string. There it has longitudinal weight $u$ and at most six connector occurrences of weight $w$. Thus the row sums are at most one. Weighted Cauchy–Schwarz gives $\|B\|_{2\to2}\le\sqrt5$. Pointwise on the entire group one obtains
$$
 \|(DM_U)^*J\|_2\le (\sqrt c+14\sqrt5\,\eta)\|J\|_2
       +26\sqrt5\left(\sum_{e\ {\rm bad}}|J_e|^2\right)^{1/2}. \tag{2189.9}
$$
This estimate accepts field-dependent horizontal currents. A global worst-field contraction would be false. Set the middle longitudinal fine bond on each of the six detours of one edge to $-I$, and all other fine bonds to $I$. All straight paths are $I$, all coarse means are $I$, and the chosen edge has $A_e=I/25$. Varying its private straight middle bond differentiates $M_e$ by $13$ times that variation. For a unit-colour oriented coarse plaquette boundary containing $e$, the coarse current norm is two and the induced fine norm is at least 13. This tests the all-background strengthening only.

Each strip has three fine faces. By replacing a path one face at a time, a bad edge has some $q(U_f)>\eta^2/18$ on its eighteen strip faces. From the single-entry case of row 1963 (5), $\mathbb E e^{yq(U_f)/2}\le2^{3/2}<3$. Consequently $\Pr(e\ {\rm bad})\le54e^{-y\eta^2/36}$. If $|J_e|\le h_e$ with deterministic $h$, the $L^2(\mu_y)$ norm of the second term of (2189.9) is bounded by $26\sqrt{270}\,e^{-y\eta^2/72}\|h\|_2$.

For $J=(\nabla f)(M(U))$ the four nonzero slots have common norm $|\operatorname{Im}M(U)_p|$, so take $h=1$ there and zero elsewhere. To compare this envelope with the signal, condition on all fine links except one private middle straight bond of this plaquette. The bare Wilson conditional is a translated pin of strength $t\le6y$ from the six staples, with Haar at $t=0$. All other centres in this plaquette and the selected edge's detours are fixed. The plaquette quaternion, up to left and right isometries and possibly inversion, is $(H+c_*)/|H+c_*|$ with $|c_*|\le 12/13$ and $H$ a pin of direction $u_*$. In the three-dimensional subspace projecting to its imaginary part one can choose two orthonormal directions perpendicular to $u_*$. Both have variance $b_t$ for $H$. For $t\ge3$, $b_t=m_t/t\ge 1/(2t)\ge1/(12y)$. For $0\le t\le3$ the conditional density dominates $e^{-6}$ times Haar, so the second moments in the perpendicular directions (whose means vanish) are at least $e^{-6}/4\ge1/(12y)$ for $y\ge256$. The denominator is at most two. Shifting the numerator by $c_*$ can only add a square in these two directions. Hence $\mathbb E|\operatorname{Im}M(U)_p|^2\ge1/(24y)$ and $\|h\|_2\le\sqrt{24y}\,\|J\|_{L^2(\mu_y;\ell^2)}$.

Finally $\sqrt c+14\sqrt5\,\eta<49/50$. The remaining relative cost is at most $26\sqrt{6480y}\exp[-y/(72\cdot2^{26})]$. It decreases for $y\ge2^{40}$ by differentiation. At the left endpoint the exponential exponent in absolute value exceeds 200, and the prefactor is below $2^{32}$. Since $e>2$, the cost is below $1/100$. Minkowski's inequality applied to (2189.9) proves (2189.8).

### A finite run starting with the actual row 1770 marginal

The error in (2189.9) can be propagated for more than one step. Let $y\ge2^{100}$ be the *bare plaquette coefficient*. First take row 1770's normalized straight dyadic block with pin strength $y$ and call its output $\nu_0$. Apply $k$ of the changed side-three blocks, with fixed strengths in $[y/2,y]$, and denote their actual marginals by $\nu_i$. Equivalently the strength at a scale can be selected from its law before sampling. All periods of the last torus are even and at least four, and earlier periods have the indicated divisibilities. Let $K_{1:k}f$ be conditional expectation of a final observable given the field with law $\nu_0$. For any gauge-invariant $C^1$ observable with a deterministic link envelope $|\nabla_e f|\le h_e$, one has
$$
 \|\nabla K_{1:k}f\|_{L^2(\nu_0;\ell^2)}
 \le (49/50)^k\|\nabla f\|_{L^2(\nu_k;\ell^2)}
                       + y^{-2}\|h\|_2,
 \qquad 2^{20k}\le y. \tag{2189.10}
$$
At $y=4Y$ this starts with row 1770 at its named $y_{1770}=Y$ and permits $k=2^{36}$ further exact blockings. The inequality concerns the gradients of conditional expectations. It does not multiply (2189.8) for functions outside its one-plaquette scope.

**Proof.** Write $c(g)=|1-g|$. In one changed block a coarse plaquette chord is at most the sum of the four pin chords, the nine fine chords in the straight tile, and $2w$ times the fine chords in the four sets of six strips of length three. Indeed $|M-P_0|\le2|A-P_0|$, whose bound is the weighted sum of strip chords times two. The tile comparison follows by peeling fine plaquettes, irrespective of their conjugating paths. There are at most 85 occurrences with total weight $13+144w<25$. For the initial straight dyadic block the corresponding bounds are eight occurrences and weight eight. Thus after $r$ total blocks each plaquette chord is at most $25^r$ times the maximum of at most $85^r$ original plaquette or pin chords. A pin chord is the distance of a link from its centre. Conditional on the centre its tail is bounded uniformly. The Haar integral estimate used in (2189.3) gives $z_{s/2}/z_s\le 2^{3/2}$ for $z_s=\int e^{-sq}$ by monotonicity of $s^{3/2}z_s$. The bare face has the same exponential-moment bound by row 1963. Therefore every primitive chord has $\Pr(c>b)\le3e^{-yb^2/8}$ for strengths at least $y/2$. A union bound on the eighteen strip faces gives
$$
 \Pr_r(e\ {\rm bad})\le 54\,85^r\exp[-y/(72\cdot2^{26}\,625^r)]. \tag{2189.11}
$$
No independence between these faces is used.

For one step $Kf(U)=R_s f(M(U))$ where $R_s$ averages independent right noises. This average preserves gauge invariance by centrality. A left derivative passes through it on the same edge. Jensen's inequality consequently gives $\|\nabla R_s f(M)\|_{L^2(\mu)}\le\|\nabla f\|_{L^2(K_\#\mu)}$, and the envelope remains $h$. For its pullback use (2189.9). The field-independent envelope for $\nabla K f$ is $25Bh$, since radial projection costs at most 25 per path and all path transports are isometries. Its norm costs at most $25\sqrt5<64$. Apply this estimate backwards. At the $i$th changed block the input has passed through $r=i$ blocks counting the initial dyadic one. In the accumulated error use $r\le k$, $\sqrt c+14\sqrt5\eta<49/50<1$ and the envelope increase at most $64^k$. The total coefficient of $\|h\|_2$ is at most
$$
 26\sqrt{270}\, k\,85^{k/2}64^k
       \exp[-y/(144\cdot2^{26}\,625^k)] .
$$
Since $2^{20k}\le y$, one has $625^k\le\sqrt y$, $85^{k/2}\le\sqrt y$, $64^k\le\sqrt y$, and $k\le y$. Put $A_*=144\cdot2^{26}$. Then $26\sqrt{270}\,y^4 e^{-\sqrt y/A_*}\le1$ on $y\ge2^{100}$. The left side decreases when $\sqrt y>8 A_*$. At the left endpoint its prefactor is below $2^{409}$ and $\sqrt y/A_*>1024$. This bounds the accumulated error by $y^{-2}$ and proves (2189.10).

The counting does not certify a run of order $y$ with bounded additive decrements. For example at $y=Y$, $r=2^{41}$ gives $625^r>Y$ so the upper bound (2189.11) already exceeds one. This is a limitation of that explicit upper bound. It gives no counterexample to actual weak-field concentration.

**Compact-circle check of the finite run.** The same (2189.10), with the same normalization, holds on the ordinary 4D compact U(1) Wilson torus at the stated parameters. Use complex unit links, the cosine action and exactly the same seven paths, division by $|A|$, normalized soft pins and link metric. The proof of (2189.6) and the comparison in (2189.9) still apply with commuting transports. Here is the replacement for the SU(2) moment input. Write $I_n(t)$ for the $n$th Fourier coefficient of $e^{t\cos\theta}$. Its series from multiplying the two exponential series is $\sum_{k\ge0}(t/2)^{n+2k}/[k!(k+n)!]$ for $n\ge0$. For each $n$, $t^{-n}I_n(t)$ is proportional to $\int_{-1}^1 e^{tx}(1-x^2)^{n-1/2}dx$: the ratios of the successive even moments are $(2k+1)/(2k+2n+2)$ by integration by parts, which gives the same series up to its constant. Logarithmically differentiating the series identifies $I_{n+1}/I_n$ with the tilted mean of $x$. Its derivative is a variance. Hence each $I_{|n|}/I_0$ is nonnegative and increasing. Integration of the normalized face-character expansion keeps exactly the integer plaquette currents of zero boundary with nonnegative weights. Its integral increases in each coupling. Reducing one coupling to $y/2$ therefore bounds the bare one-face exponential moment by $z_{y/2}/z_y$, as also holds for independent pins.

For $s\ge1$, $z_s\ge e^{-1/2}/(\pi\sqrt s)$ by restricting $|\theta|\le1/\sqrt s$, and $z_{s/2}\le\sqrt\pi/(2\sqrt s)$ using $1-\cos\theta\ge2\theta^2/\pi^2$. Thus $z_{s/2}/z_s<8$. Replacing 54 by 144 in (2189.11) leaves the final $y^{-2}$ bound, since $26\sqrt{720}<2^{10}$ and $410<1024$. As a nonconstant charged probe, $\cos(2\theta_P)$ is attenuated conditionally by $(I_2(s)/I_0(s))^4$ across the four pins. The two orderings of the fundamental words still give exactly zero commutator difference. The actual gradient gain of (2189.10) is shared by the two groups. The observable that distinguished them in (2189.5) has the wrong scale dependence for the Wilson fit.

### What remains local with growing boundary data

There is an exact version of row 1959's cut construction with bounded range in *all four directions*. For $k$ successive ternary blocks write $L=3^k$. At each earlier level with $m=3^{k-j}$ native sites per final cell side, retain every positive link whose base is within three native sites, in any coordinate, of a final grid hyperplane. Retain all final links. Use periodic half-open cells to assign a link by its base, and every primitive factor by its starting site (the lower plaquette corner or the start of the coarse link of the pin). A fine link of a pin is displaced from this anchor by at most three in every native coordinate. A plaquette uses displacements at most one. A variable omitted from the boundaries thus occurs only in factors anchored in its own final cell. Conditional on the retained variables all interiors can be integrated separately. Each resulting positive factor reads only retained variables in the $3^4$ neighbouring final cells including its own. The construction also works for a first dyadic step by using its actual subdivision and path lengths. The count given next is for the ternary hierarchy.

Per final cell at level $j$ there are at most $4\cdot4\cdot7m^3$ auxiliary links, by counting the directions, the possible wall normals, and the seven residues. Summing gives fewer than $117L^3$ earlier links per final cell. This extends the adjacent-time factorization (14) of row 1959, which allows unrestricted spatial range. Summing all cell log factors, the total of their individual Lipschitz charges for changing *one* retained link in chord distance is at most $32\bar y$, where $\bar y$ is the maximum of the bare and pin strengths. To see it before integration, a bare link touches six plaquettes. A link at a later level is output of one pin. As input to pins the sum of its path weights is at most one by the row-sum bound for $B$. Radial normalization costs at most 25 in chord distance because $|a-b|^2=(|a|-|b|)^2+|a||b|\,|a/|a|-b/|b||^2$. Thus the charges are bounded by $(6+25)\bar y$ or $(1+25)\bar y$. Each pointwise multiplicative bound survives integration of its cell's interior, and the charges sum with the same bound. These are estimates per retained coordinate. Integrating all the boundary coordinates may restore long-range interactions among the visible links.

A fine link in direction three with base $(1,1,0,0)$ at a final time cut shows why $\bar y$ cannot simply be replaced by the decremented coupling in such a joint norm. Its two displaced transverse coordinates exclude it from every first-level straight or detour segment and every end connector. All six of its bare plaquettes have all their links retained in the time collar. Fix the other retained links to identity. Its conditional density is exactly proportional to $e^{-6y_0 q(U)}$ at *every depth*, with $y_0$ the starting plaquette coefficient. The $I$ to $-I$ log ratio is $12y_0$. This evaluates a continuous positive conditional density at the specified exterior and persists in neighbourhoods by continuity. A uniform oscillation bound $C y_k$ on **each** retained coordinate fails whenever $C y_k<12 y_0$ on a proposed long run. The link may instead be summed out: its integral is the one-link Haar integral at the norm of the six-staple sum times $y_0$. Removing it generates an interaction of its neighbours. No conclusion about the marginal physical head follows from this auxiliary-coordinate test.

### The first missing signed estimate

Use the long-wavelength subtracted Hessian as a candidate head for the changed map, now in Wilson plaquette units. For the one-parameter bare action this head equals $y$. To compute it on an exact image, condition the final links to be identity. The preceding field then has law
$$
 d\pi_I=\frac{\exp[-s\sum_e q(M_e)]}{\mathbb E_\nu\exp[-s\sum_e q(M_e)]}\,d\nu .
$$
For a unit colour $T$, let $Z_p=N^{-1/2}\sum_x e^{ipx_1}\langle T,\operatorname{Im} M_{x,2}\rangle$, where $N$ counts the coarse sites. For complex $Z$, variance means $\mathbb E|Z-\mathbb E Z|^2$. Twice differentiating the finite-volume negative log density gives the exact subtracted Hessian divided by $w(p)=4\sin^2(p/2)$:
$$
 \frac{H(p)-H(0)}{w(p)}
 = \frac{s^2}{w(p)}\left(\operatorname{Var}_{\pi_I}Z_0-
                                  \operatorname{Var}_{\pi_I}Z_p\right). \tag{2189.12}
$$
In fact the direct second derivative gives $s\sum_x|N^{-1/2}e^{ipx_1}|^2\,\mathbb E_{\pi_I}\operatorname{Re}M_{x,2}$ at either momentum. The Hessian of the negative log contributes the negative score covariance. The common diagonal cancels. This is the differentiation used in row 1770 with the new centre in the score.

Even for $s=y=Y$ and the bare parent, the thermodynamic limit at fixed nonzero grid-compatible $p$, followed by $p\to0$, and a **strict positive lower bound on $Y$ minus that limit** have not been proved here. They precede two-sided uniform bounds on the whole proposed class. The estimates in (2189.8)–(2189.11) integrate the output. The variance in (2189.12) fixes that output. A volume-uniform bound on the raw change of measure would already fail. Average independent centre signs on one sublattice of the even coarse graph, realized by fine vertex gauges. For the eight bonds at a chosen vertex this replaces their product by $e^{-8s}\cosh(s\sum\operatorname{Re}M_e)\le(1+e^{-16s})/2$. The chosen stars partition the bonds. Thus the denominator of $d\pi_I/d\nu$ is at most $[(1+e^{-16s})/2]^{N/2}$. At the all-identity field its numerator is one, attained in the essential supremum for a full-support parent. This rules out that raw bound. A comparison restricted to gauge-invariant insertions or a direct estimate of the covariance difference remains possible.

**A bound in the conditioning law itself.** For the bare parent and $s=y\ge1$ of the changed block, the momentum average of the variance in (2189.12) obeys
$$
             \frac1N\sum_p\operatorname{Var}_{\pi_I} Z_p\le 2^{16}/y . \tag{2189.13}
$$
Here the sum runs over the full four-dimensional momentum grid, using $e^{ip\cdot x}$ in $Z_p$. This estimate is uniform on rectangular tori. The mass comparison uses the tree argument of row 1953, (12), for the new weights.

Write $E=\sum_f q(U_f)+\sum_e q(M_e)$ and $Z(t)=\int e^{-tE}dU$ with no pin normalizers. Fix a tree inside each $3^4$ cell, using the coordinate-ordered paths from its centre and gauge transformations that are identity at the centres. There are $244N$ remaining product Haar bonds. For these bonds $D=\sum_\ell q(U_\ell)\le2^{22} E$. To check the weight change in this estimate, row 1953 sorts a centre-to-centre path through each bond with at most 36 swaps inside the rectangle of its endpoint cells. Each swap costs one plaquette chord. The squared distance divided by two from the bond in tree gauge to the sorted path is bounded by $36^2\sum_{f\in\mathrm{rect}}q(U_f)$. The sorted path is trivial for an internal bond and equals $P_0$ for a crossing. For the crossing, Jensen and the three faces of each detour strip give $|M-P_0|^2/2\le12w\sum_{i,f\in\mathrm{strip}_i}q(U_f)$. These strips have distinct faces and $12w=24/25<1$. Add the pin chord and square the three contributions. Each face belongs to at most $8\cdot81$ bond rectangles (the cell of any one of its vertices contains a bond endpoint) and at most 27 bonds cross the same interface. The bounds $3(36^2+1)\cdot8\cdot81<2^{22}$ and $3\cdot27<2^{22}$ give the claim.

The one-link Haar bound $z_t\le2t^{-3/2}$ for $t>0$ from row 1953 now gives $Z(y/2)\le[z_{y/2^{23}}]^{244N}$. For $Z(y)$ restrict the free bonds to angular radius $r=1/(4\sqrt y)$. Each ball has Haar mass at least $2^{-11}y^{-3/2}$. Each fine face chord is at most $4r$ and each $|M-I|\le2|A-I|\le10r$. Thus $yE\le(486\cdot8+4\cdot50)N/16<256N$ on the restricted set. It follows that $\log[Z(y/2)/Z(y)]\le(256+244\cdot47\log2)N<2^{14}N$, with the powers of $y$ cancelling. Jensen applied to $\mathbb E_{\pi_I}e^{yE/2}$ gives $y\mathbb E_{\pi_I} E\le2^{15}N$. Each translate class of a given coarse edge or fine face contains $N$ terms of equal mean. In particular $\mathbb E_{\pi_I}|\operatorname{Im}M_e|^2\le2\mathbb E q(M_e)\le2^{16}/y$. The finite Fourier isometry gives (2189.13). The missing information is the *difference* of the zero and small-momentum variances to order $w(p)/y^2$, after the leading $y$ in the coupling has been accounted for.

The new estimates give different outcomes on the same Wilson tower. The finite gradient estimate holds there, while the two-loop Wilson fit and the fit with just the final pin removed violate bounded loss. The indexed quadratic class admits a zero-drift Gaussian flow. These examples preclude inferring a physical decrement from either established estimate alone.

### Sources and verification

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, develop the Bałaban background-field method. The one-link convolution and exact layer conditional occur in GL3 and GL14 (outline 2197–2231 and 2475–2498). Their logarithmic map QC3 (7972–7987) differs from the weighted polar mean used here. RF10 (20348–20363) states the lattice coefficient and finite-part obligation. RF23 (20760–20779) uses a formed weak prefix and separate analytic closure. CA-I 49495–49511 leaves the real-background domain as an application requirement. CA-I 54986–54998 takes Bałaban's stage theorem and profile hypothesis as inputs. The repo's record of J. Dimock's flat multiscale covariance work gives the related gauge and background context. The closed-current path identity and the estimates above are derived here for their displayed weights. [Pinned outline](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20348-L20363) · [Pinned complete account](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L54986-L54998) · [Dimock and Bałaban in the repository literature record](lit-large-field.md)

The straight-path Hessian fails at depth (FL3). Fixed-law linear-face and endpoint means and the two QC3 plaquette fits have their separate checked exclusions (FL3b/c). Rows 1953/1958 and 1959/1960 exclude specified sublinear remainders, fixed temporal ranges and finite lists of classical shapes under their stated hypotheses. The present representation allows order-$y$ charges and a growing boundary. It uses neither the release-admission repair of row 2124 nor the one-window, uniform-loss CURV-L or exactly carried readout estimates. The release's selected weak floor remains existential with $y_F>2^{2800}$. [FLOOR ladder](ladders/FLOOR.md) · [Weak-step consumer](gap-band-ledger-opus.md) · [Row 2124](gap-weakstep-repair-astra62.md)

**Kernel scope.** Lean 4.36.0 checked 27 theorems. On a single generating edge it compared the seven oriented path chains with the diffused straight chain plus the two endpoint divergence terms. Translation, rotation and linearity give the closed-current stencil used in (2189.6). It also summed absolute path incidences on the ternary residue cell and checked that each middle bond has a single occurrence on the pair of plaquettes. The other 24 theorems check the rational margins, the scalar budget induction for every natural depth, the named horizon and the constants in the moment and pinned-energy bounds. Both final runs used one thread, `-M 4000` and kernel reduction of ordinary `decide` or equality (including `decide +kernel`). Every theorem has an axiom print. The axiom union is `propext`, `Classical.choice`, `Quot.sound`. Neither the native decision procedure nor a compiled evaluator supplies a proof. The peak RSS was 1,242,251,264 bytes. The compact integrations, differential inequalities, Fourier estimates and their implications are hand proofs by Codex, awaiting cross-provider review. [Path check](../ym4d-wpar/PathStencil.lean) · [Bounds and induction](../ym4d-wpar/ReturnBounds.lean) · [Kernel receipt](../ym4d-wpar/kernel-receipt.txt)

**Disposition.** K1 for the bare-Wilson commutator fit with the prescribed soft pins and bounded additive loss: at input $4Y$ the first fit is below $2Y$, and even the repaired two-step fit is below $(19/20)4Y$. For a proposed uniform upper decrement $\delta_2$, the contradiction to the latter holds at every $s\ge\max(4096,40\delta_2)$ on compatible tori. K3 for using the auxiliary-interface norm or the common gradient contraction as a proof of (W-par). The weak endpoint remains existential, $y_F>2^{2800}$. The strong endpoint in the pinned yardstick is $812812054/10^9$. This research entry grants no status.

RESULT: At $y_{1770}=2^{2^{41}}$ (bare Wilson coefficient $4y_{1770}$), (2189.10) proves a finite-volume gradient bound for $2^{36}$ subsequent exact seven-path blockings. The corresponding quadratic class returns at every depth with squared-current factor $579/625$. An explicit weak endpoint remains open. The first unproved step is a positive, volume-independent decrement of the interacting long-wavelength Hessian in (2189.12), already for a single changed block on a bare parent at $s=y=2^{2^{41}}$.
