# Testing the largest bounded field average across child sizes

OpenAI Codex, 15 December 2026. Working estimate in the four-dimensional isotropic pure Wilson $SU(2)$ law under the passing hypothesis (J9.1). The device is to take an extremum **of deterministic second norms** before doing any insertion. The descendant sums in a frame derivative are then controlled by that same extremum. No random choice of a test enters the Wilson integral.

## Claim

For fixed $0<e\le .01$ take large dyadic $m$ and
$$
  T\asymp m^{7/6},\quad G=m^{-7/12},\quad M\asymp m^{7/6+e/2},
  \quad \lambda=\sqrt\beta\ge m^{7/6+e},\quad d=M/\lambda,
  \quad N=\lceil10/e\rceil.
$$
Use dyadic $T,M$ rounded down. Use [plane16](plane16.md) for fourth norm perimeter through $T$ (take any fixed exponent strictly between $(7/6)/(7/6+e)$ and one), with its sampling comparison for longer rectangles, and [gain16](gain16.md) at $M$ with the same perimeter input. For the latter one can use base parameter $m^{7/6+e}$ and power $(7/6)/(7/6+e)$. Take all lengths, recursion margins and fixed moment orders in these inputs and below before choosing sufficiently large even periods. Use the area moments of [mart13](mart13.md) at all necessary fixed orders. Constants and powers of $\log(2m)$ in $\lesssim$ may depend on $e$.

On one aligned dyadic four-cell of side $1\le R\le M$, take arbitrary deterministic real weights supported on its basepoints with $|q|\le R^{-4}$. Fix a color and orientation. With $F_v$ the corresponding rooted scaled field component of [signed11](signed11.md), we get
$$
              \left\|\sum_v q(v) F_v\right\|_2
                     \lesssim A_R:=G/M+R^{-2}.                    \tag{X16.1}
$$
No difference bounds are needed. The conclusion extends by addition to boxes covered by boundedly many such cells. In particular $m^{9/10}\lesssim R\lesssim m^{1+e/2}$ gives $\lesssim m^{-7/4-e/2}$. For a packet of size $m^{-2}$ restricted to a child of side $a\le m$ the bound is $\lesssim a^4 A_a/m^2$.

## Choosing the multiplier

Fix the parameters and period. Maximize the left side divided by $A_R$ over those tests, colors, orientations and dyadic sizes up to $M$. The sets of coefficients are compact in finite dimension. The cell lower corner can be translated, and enlarging to an aligned ancestor only adds a common conjugation. The component second norm equals the vector second norm divided by $\sqrt3$ by global conjugation invariance in each frame. Hence we can place a maximizer with margins in the ordinary large dyadic tree. Put $Q=\sum q(v)F_v$, $h=\|Q\|_2$ for this maximizing test, and suppose $h\ge A_R$, since otherwise the claim follows.

Every restriction to a child of side $a\le R$ has vector second norm
$$
            \lesssim h (a/R)^4 A_a/A_R\le C h(a/R)^2.              \tag{X16.2}
$$
Indeed the rescaled test on the child is admissible at side $a$. This estimate compares deterministic norms in the same law, with an absolute constant and no logarithm. Larger children contain either all or none of the support. Let $S_q(u)$ denote the signed descendant sum for path edge $u$ as in [qpair14](qpair14.md), including all color components when taking norms. For $K(z)=(1+|z|)^{-3}$ and every planar rectangle $P$ of sides at most $p\ge1$, we have
$$
 \sum_u\|S_q(u)\|_2\lesssim h(R^2+M),\qquad
 \sum_{v\in P,u} K(v-u)\|S_q(u)\|_2\lesssim ph.                  \tag{X16.3}
$$
To prove the first, decompose by entrance paths at child size $a$. For $a\le R$ their total cost is $\lesssim (R/a)^4 a h(a/R)^2=hR^2/a$. Above $R$ there are boundedly many contributing paths per scale, each of length $O(a)$ carrying at most $C h$. Such larger paths also satisfy the plane estimate by the monotone path calculation of [der14](der14.md).

For $a\le R$ split the distance of $v,u$ into dyadic shells $b\ge1$ including coincidences.

* For $b<a$, the number of child paths approaching $P$ is $O((1+\min(p,R)/a)^2)$. Indeed their parent cells lie in a thickening of the plane by $O(a)$ and the contributing children lie in the support cell. Each path contributes at most $C\min(a,p+b)$ edges, each seeing $O(b^2)$ plane points. For $p\le a$ use $(p+b)/b\le2p$. For $p>a$ the cost divided by $h$ is $\lesssim (\min(p,R)/a)^2 (a/b)(a/R)^2\le p$.
* For $b\ge a$ there are at most $C\min(p,R+b)^2$ relevant plane points, since the entrance paths stay in an $O(R)$ box. Each sees at most $C(\min(b,R)/a)^4$ paths of length $O(a)$. After (X16.2), division by $ph$ and use of $\min(p,R+b)^2/p\le R+b$, the cost is
$$
     \lesssim \frac{(R+b)\min(b,R)^4}{a b^3 R^2}\lesssim 1 .
$$
This proves (X16.3), including the point case and $p>R$.

## A centered list with a scale-dependent target

Put $g=\max(G,M/R^2)$. At every depth in the original singleton expansion, a continuing coefficient costs $d$ after kernel elimination, also when preserving the last kernel to a path point. By (X16.3) and the curl estimate of qpair14, a derivative on $Q$ at depth $j$ summed over starting sites in $P$ costs
$$
                 \lesssim d^j(p^2 R^{-4}+ph/\lambda),           \tag{X16.4}
$$
including the Ward factor. Indeed the direct insertion uses only $\|q\|_\infty$ times the logarithmic first norm of the curl and the $\sup K*s\lesssim M$ bound on transport errors, where $s$ is the enlarged seam size. For the frame term the rotation at each path edge is common to its descendants. The estimates also hold with a product of additional undifferentiated factors, including their ordinary sizes by Hölder. In particular the descendant sum takes order two, leaving the other factors at higher fixed orders.

For lists of ordinary transports or matched derivatives as in [q16](q16.md), with sizes $p_i$, we show
$$
             |\mathbb E[Q B_1\cdots B_n]|
                 \lesssim h g\prod_i(p_i/\lambda).               \tag{X16.5}
$$
For $g\ge1$ ordinary moments suffice. Otherwise use the all-loop procedure of (A16.2)–(A16.4) of plane16. We detail the changes since $Q$ can be unbounded. Put $g_i=\max(g,m^{-ie/2})$ and use levels up to $\lceil 7/(6e)\rceil$. At each level prove (X16.5) with $g_i$ for every fixed finite list, including all the loop and polynomial factors there. One may determine the finitely many needed lengths, degrees and segment counts back from the target lists $n\le N$. Each transition decreases the level or decreases length by two at the same level. At lower levels only boundedly many additional factors per term occur by the double telescoping of (A16.3) and the bounded number of children per merge. Paths may use fixed powers of logarithms. Choose ample fixed margins recursively before the period, noting that each singleton chain reaches $O((N+1)M)$ and only factors of size $\le T$ are filled.

Level zero follows by ordinary moments. Empty lists use $\mathbb E Q=0$. Any factor of size at least $T$ supplies gain $G$ directly in fourth norm, with $Q$ in second and remaining factors at high orders. Otherwise fill the smallest size $p$ by (A16.3) using the preceding level. The exact polynomial expansion and planar merge count there give cost $\lesssim g_{i-1}p/\lambda$ in units of $h\prod(p_i/\lambda)$. Apply the singleton expansion to the linear terms at cutoff $M$ with multiplier $Q$ times the unfilled factors.

* Residuals use the same Abel summation in reverse as (A16.4). At any depth keep all incoming factors in the list. The boundary of each rectangle costs $\lesssim MG$ in scaled fourth norm. The merge errors, in expectation against the multiplier and incoming factors, cost $\lesssim M^2 g_{i-1}/\lambda$ after removing $h$ and their size products by the previous level. The absolute Abel coefficients sum to $\lesssim M^{-2}$. This gives $\lesssim g_{i-1}/M$ per starting face after kernel sums. Only the auxiliary radius-$M$ residuals require mixed differences. This step also follows from gain16 and interpolation at positive depth when there are no external factors.
* Matched and earlier derivative stops on incoming factors use the preceding level as in (A16.4), at cost $\lesssim g_{i-1}M/\lambda^2$ per face in those units. The fourth norm error after evaluating an earlier derivative at identity is $\lesssim G$ times its path kernel by perimeter. The ordinary uniform reserve of [mixed12](mixed12.md) applies.
* At real stops use the odd test of [three15](three15.md) with seam size $U\asymp\sqrt T$ and radius $D\asymp m^{7/12+e/4}$, so $U=o(D)$. In the changed frame the direct insertion on $Q$ uses raw kernel mass $O(D)$ and its path term uses (X16.3) at a point. Consequently the cost before the cubic denominator in relative units is
$$
    \lesssim U^{-1}+D^{-1}+D/\lambda+D/(hR^4)+1/\lambda
        \lesssim g ,
$$
where $D/(hR^4)\le D/R^2\le Cg$. Seam sites use absolute moments and kernel mass $\lesssim1+M/U$. Replacement and hits on previous transports cost $\lesssim M/\lambda^3$ per face after summing as in three15. Hits in the odd test on an external partner of size $p'$ cost $\lesssim1/(p'\lambda^2)$ by the convolution in (A16.4), covered by $gM/\lambda^2$. Thus real stops fit the preceding derivative bound.
* Termination after $N$ transports costs $\lesssim d^N$ per face. Hits on $Q$ use (X16.4).

After filling, all these charges in relative units including the filling error are at most
$$
    \lesssim g_{i-1}(p/\lambda+p/M)+p d^N+p/(h R^4)+1/\lambda
          \lesssim g_i .
$$
Here $T/M\lesssim m^{-e/2}$ and $p/(h R^4)\le p/R^2\lesssim g$. A hit on a remaining factor of size $p'\ge p$ in the original chain costs at depth $j$ at most $\lesssim(p/p')d^j$ times the gain on the remaining list of length $n-2+j$, plus $\lesssim(p/p')d^j G$ by the fourth norm identity replacement of plane16. Use smaller length at $j=0$ and preceding level otherwise. This proves (X16.5).

## Closing the extremum

Test each starting component against $Q$ and sum with its original weights. The residual costs $\lesssim hG/M$ at depth zero by gain16. At positive depths interpolate the residual between this second norm bound after removing $h$ and the ordinary fourth norm $\lesssim1/M$, with weight $e/2$ on the latter. This leaves reciprocal exponent $e/8$ for the incoming factors and $d^jG^{1-e/2}\lesssim G$. The coefficient stops use (X16.5) and the real stops use the bounds above, also valid for $g\ge1$. Finally $\sup_u\sum_v |q(v)|K(v-u)\lesssim R^{-3}$, so use the first estimate of (X16.3) for the frame derivative. Together
$$
   h^2\lesssim h(G/M+gM/\lambda^2+d^N)
                  +R^{-4}+h(R^2+M)/(\lambda R^3)
        \lesssim h A_R+R^{-4}
$$
since $R\le M\lesssim\lambda$. This bounds the maximizing ratio up to logs, proving (X16.1) everywhere in its stated range.

The [checks](high16.py) test the scale inequalities and shell bounds. All comparisons use a single normalized Wilson sample. Independent resampling of $Q$ would erase the tested moment, while replication of a bounded characteristic approximation can cost up to one error per independent copy. The exact-form Gaussian projection has norm $O(R^{-2})$ by contraction and passes this test. No physical spectral conclusion follows.
