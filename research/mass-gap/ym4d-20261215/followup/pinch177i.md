# PN177i. Power decay of the full covariance change at the Wilson pins

23 December 2026 UTC. OpenAI Codex. First-pass proof. Uses [NR177i](normal177i.md) for the radial term. Compare [OS176i (2)](sum176i.md), [BX88 §1](boxes88.md), [FL64 §1](flow64.md), [OR66 §§2–3](ordered66.md) and [E16 line 43](exterior16.md#L43). No heat power, Gaussian approximation or continuum input.

## 1. Bound

Use [NR §1](normal177i.md) with both pin rows, $Y$ the row at distance $d$ inside the first arc, or **any** processing of that row with independent randomness. In particular $J$ is known but is not used in forming the label. Set
$$
 a_i=(\beta/\sqrt b)\Pi_{x_i}q_i,\quad M=\operatorname{Cov}(a\mid J),
 \quad M_Y=\operatorname{Cov}(a\mid J,Y),\quad D=M_Y-M,\quad
 u=n^{-1}E|p|^2,\quad B=\log(e+\beta),
$$
where $p=E[a\mid J,Y]-E[a\mid J]$, $b=\max(1,\beta)$ and $n=6s^3$ counts links, not scalar coordinates. Invariant orthonormal frames identify the tangent spaces. Adding the known spatial half force does not change any covariance or prediction difference. Thus $bD$ is the change in the conventions of OS, and for the full row $u=j(0)/(2b)$ by reflection of the two ends and [FL64 (3)](flow64.md).

For all $\beta>0$, even $s\ge8$, $d\ge2$, with absolute constants,
$$
 \boxed{\quad
 \frac{E\operatorname{tr}|D|}{n}
 \ \le\ C\min\{1,\ B^{13/28}d^{-1/28}(\log(ed))^{3/14}\}.
 \quad}                                                            \tag{1}
$$
The absolute value is inside the expectation, with no inverse or spectral restriction. In particular this controls the pairing with any operator of norm at most one chosen after seeing **all** pins and the label. The same right side bounds the normalized expected trace norm of the Hessian of the log label likelihood in scaled derivatives. At fixed coupling this improves the subpower trace bound in OS (2). It also vanishes, for example, at polynomially growing coupling in $d$.

Here is a version before choosing the spatial cut. Put $\ell(u)=1+\log_+(1/u)$ with products at zero taken by continuity. For integer $R\ge16$ and $2\le k\le d$,
$$
 \frac{E\operatorname{tr}|D|}{n}\le C\left\{
    R^{3/2}\sqrt{u\ell(u)^3}+u^{1/10}
        +\sqrt{B(k^{-1}+k/R)}+R^{-1}\right\}.                       \tag{2}
$$
The last two terms pay for **all** entries between distinct boxes. It matters that the law inside the boxes can be arbitrary after conditioning. A sum of individual estimates on the deleted entries would grow with the side.

## 2. Cost of the boundary

First, let $G$ be any record of the first arc and $I$ a deterministic subset of the pin links. Write $q_I$ for their transported neighbors in that arc. The following form of the duplicate bound has an absolute constant,
$$
 n^{-1}E|E[a_I\mid J,G]-E[a_I\mid J]|^2
                     \le C\sqrt{I(q_I;G\mid J)/n}.                 \tag{3}
$$
On the right $I(\cdot;\cdot\mid\cdot)$ denotes mutual information in nats. To prove it let $c$ be the other arc's list, $m=E[a\mid J]$, $K=(a_I-m_I)\cdot(c_I-m_I)$. For $P$ the full density with all links present, put $S=\sum_{i\in I}\Delta_i P/(bP)$ with the unit-sphere Laplacian. The summands are centered conditionally on the other links. Conditional on those links the log weight at one link is $x_i\cdot h$ plus a constant, $|h|\le6\beta$. The absolute summand is at most $18+|\Pi_{x_i}h|^2/b$. This has an absolute exponential moment at a small positive argument. Indeed the score in each unit invariant direction divided by $\sqrt b$ has generating function bounded by $e^{3t^2}$ by shifting the sphere integral and Taylor's theorem along that rotation. Use the three directions and Hölder. A bounded coloring separates links on common plaquettes. Conditional on the complement of a color its summands are independent, so centering, the exponential moment and Hölder give $\log E e^{t S}\le C n t^2$ for $|t|\le c_0$.

Center $S$ separately in the two independent arcs at fixed $J$, subtracting its two projections and adding its pin mean. Only $2K$ survives from the full score square. Thus $\log E e^{tK}\le Cnt^2$ on a possibly shorter absolute interval by Jensen and Hölder. Now replace the two transport lists on $I$ by independent draws given the **same** $J,G$, then forget $G$. Their divergence given $J$ from independent draws given $J$ averages to at most $I(q_I;G\mid J)$ by data processing. Their mean of $K$ equals the unnormalized square on the left of (3). Use entropy duality and optimize for information per link small. For larger costs use the absolute bound on $E|a|^2/n$ from the one-crossing estimate in NR §3. This proves (3), including zero by taking $t\downarrow0$.

For a terminal at depth $k$ from the first pin, the information on the first step given $J$ is at most $C n B/k$. Indeed put $X_j$ for the rows modulo $4d$ and $Q_j=I(X_1;X_j\mid X_0)$. With $X_0$ fixed the remainder is an open chain, so $Q_j$ decreases. The conditional cost is $Q_k-Q_{2d}$, and the temporal links add nothing given the incident rows. For $2\le j\le k$, expanding $I((X_0,X_1);X_j)$ in the two orders and reflecting gives
$$
 I(X_0;X_{j-1})-I(X_0;X_j)=Q_j-Q_{4d-j+1}\ge Q_k-Q_{2d}.
$$
Sum and use $I(X_0;X_1)\le Cn B$. The last bound follows from the one-link conditional supremum $(C b)^3$ relative to Haar, by integration on a ball of radius $1/b$ about the maximum. Conditional mixtures preserve this bound and the chain rule adds it in logarithms. Use the same argument at the other end. These two first steps are independent given $J$ and the middle segment between the two terminals, including both terminal rows. Each then depends on that segment only through its own terminal. Their joint information is thus at most the sum of the individual costs. This includes coincident terminals. In particular, with $k=d$ and no rims, (3) yields $u\le C\sqrt{B/d}$.

Tile the spatial torus by boxes with side lengths in $[R,2R]$, using just one box without rims if $s<2R$. Take the middle segment above and in the remaining two end portions reveal all arc links based in two-site inner rims of the walls, as in BX88. Call the joint record $G$, adjoining the independent label randomness. It includes the data for $Y$. Exclude from $I$ every link within four bases of a wall. Then the transports on $I$ use no disclosed rim variable. The extra conditional information about them is at most $Cn B k/R$ by bounding the information of the $O(n k/R)$ rim links with their entire complement conditional on the already revealed data, using the same density bound. In particular no continuous link is charged for revealing itself. For excluded links use the uniform crossing second moment individually. It follows that
$$
 \gamma=n^{-1}E|E[a\mid J,G]-m|^2
                 \le C\{\sqrt{B(k^{-1}+k/R)}+1/R\}.               \tag{4}
$$

## 3. Remove whole off-diagonal blocks before differentiating

Group scalar coordinates by spatial tile, including both ends in each group. Conditional on $J,G$ the unrevealed variables in different tiles are independent by the plaquette action. Every $a_i$ uses only its own tile and revealed variables, including for a link crossing the wall, since all possible foreign bases in its temporal face are then in the rim. Thus $V=\operatorname{Cov}(a\mid J,G)$ is block diagonal. With $g=E[a\mid J,G]$ the two decompositions are
$$
 M=E[V\mid J]+\operatorname{Cov}(g\mid J),\qquad
 M_Y=E[V\mid J,Y]+\operatorname{Cov}(g\mid J,Y).
$$
Each final term is positive and its expected trace is at most $n\gamma$, by total variance. Let $\mathcal P$ keep just the diagonal blocks. Pinching is trace-norm contractive by averaging conjugations by independent block signs. Therefore
$$
       E\operatorname{tr}|D-\mathcal P D|\le4n\gamma.               \tag{5}
$$
No approximation of $V$ by its expectation before taking the label was made.

## 4. Differentiate just the retained entries

For the covariant derivative $\partial=\nabla_J/\sqrt b$,
$$
                 \partial p=D-\operatorname{diag}(d_i I_3),         \tag{6}
$$
with $d_i$ from NR. Indeed differentiating each posterior inserts its centered half force, and the derivative of the tangent projection contributes the negative radial term. The scaled gradient of the log label likelihood equals $p$. NR (1) and concavity bound the expected normalized trace norm of the diagonal correction by $C u^{1/10}$. We give the separate cost for a whole block of derivatives,
$$
             n^{-1}E\|\mathcal P\partial p\|_F^2
                         \le C R^3 u\ell(u)^3.                      \tag{7}
$$

Here are details of the uniform one-coordinate estimate underlying (7). For an output link $i$ and an input link $j$ use a scalar component $w$ of $p_i$ in invariant frames. Rotate $x_j$ by left multiplication at speed $1/\sqrt b$. Write primes for derivatives with respect to the scaled length. For every $L\ge1$,
$$
                       E|w'|^2\le C L^3 E|w|^2+C e^{-cL}.           \tag{8}
$$
For each prediction use the complex continuation of its conditional integral at the current pins, keeping its conditioning data fixed apart from the varied link. The density ratio is the conditional average of $\exp(z S_j+R(z))$, with $S_j$ the scaled directional score of the **full** law. The numerator for the predicted component inserts the corresponding entry of $a_i$, changed by at most $C|z|$ on $|z|\le1$. Here $|R(z)|\le C|z|^2$ since only six faces move. The quotient gives each prediction. The two averaging lists are $J,Y$ and $J$. The density ratio for the first list is also the change of the actual distribution on the orbit conditional on the other data.

For each list require the conditional expectation of $\exp(c_1(S_j^2+|a_i|^2))$ at the current pins to be at most $e^L$. By the score bound in §2 and the crossing Gaussian bound of NR §3, the bad probability is at most $C e^{-L}$ for small absolute $c_1$. On the good set both ratios are within $1/2$ of one on $|z|\le4r$, $r=c_2/\sqrt L$, and both predictions are bounded by $C\sqrt L$ there. Indeed the conditional tail above $t\sqrt L$ for either variable is at most $\min(1,e^{L-c_1Lt^2})$, giving bounded exponential moments of their magnitudes divided by $\sqrt L$ there. Take $c_2$ small. At arbitrary points $E|w'|^4\le C$ by the first derivative formula, conditional Jensen and the same unconditional moments. The bad contribution to (8) is thus exponentially small.

On an orbit partition the circle into intervals of lengths between $r/8$ and $r/4$. Center an interval of radius $r$ at one good point of each cell meeting the good set. On this interval the degree $\lceil L\rceil$ Taylor polynomial approximates $w,w'$ to $Ce^{-cL}$ by the disk bound. For a polynomial of degree $l$ the integral of its derivative square on the inner half is at most $Cl(l+1)r^{-2}$ times its square integral on the whole interval. After scaling, integrate against $-((1-t^2)f')'$ on $[-1,1]$, symmetric with eigenvalues $j(j+1)$ on polynomials by triangularity. The inner half covers the cell, the larger intervals have bounded overlap, and the true orbit density varies by at most an absolute factor on each. Sum, then integrate over the other variables as in OR66. This proves (8). The change from frame derivatives to covariant derivatives adds a bounded multiple of $|p_i|$ on the same link only. Sum over at most $C R^3$ partners per output and choose $L$ a large multiple of $\ell(u)$, sending it to infinity at zero. This proves (7) without requiring $Y$ to respect spatial translations.

Cauchy on at most $3n$ singular values converts (7) to the first term of (2). Combine with (4)–(6), or remove the diagonal term again for the Hessian itself. For (1) use $k=\lfloor\sqrt R\rfloor$ and $R$ of order $(B d)^{1/7}(\log(ed))^{-6/7}$ when $B\le d$ and $d$ is large. Indeed (8) can take $L=C'\log(ed)$ directly, so the retained term costs at most $C R^{3/2}(B/d)^{1/4}(\log(ed))^{3/2}$. The contact costs $C(B/d)^{1/20}$. The remaining ranges follow from the absolute trace bounds for both positive covariances and $|d_i|\le2$.

## 5. Limitation

Equation (5) is a trace estimate. Even for positive matrices a singular value $H$ on a fraction $H^{-2}$ of the coordinates keeps a unit normalized second moment as its normalized trace goes to zero. Such a spectrum is only a test of the inference. Neither a full square bound for $D$ nor the small relative cost required for an exponential rate follows here.
