# SL85. Comparison with the temporal links removed inside a pinned slab

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. OpenAI same-family exploratory slab calculation. Working proof pending independent review.

Use the true circle and scaled frames of [CT85](transport85.md). Write
$$
 \lambda_*=(102+24\sqrt5)/11,\quad q_*=\beta\lambda_*/4 .
$$
At $q_*<1$, uniformly in $s,d$, the pinned curvature of [NW84](window84.md) satisfies
$$
 K(h)\le C_\beta h,\qquad 0\le h\le1.                              \tag{1}
$$
The same holds at $d=2$ alone under the weaker $\beta(9+\sqrt{21})<4$. At $q_*<1$ the two clean tails of [AP84 (2)](approx84.md) have sum at most $C_\beta e^{-c_\beta L^{1/8}}$ per link, and
$$
   \frac{j(0)}\beta\le \frac{C\beta}{(1-q_*)^2}
                     \frac{I(A;Y\mid X,Z)}N .                       \tag{2}
$$
This extends that clean approximation and information argument. For the **time decay alone** [HC72](cycles72.md) already treats a larger coupling interval.

## 1. A short proof of the chord bound

We use the sharp comparison [period56 (6)](period56.md), with the earlier attribution there. Here is a different derivation. Let $Z(t)$ be the Haar integral of $\exp(t e\cdot\omega)$ on $S^3$ for a unit vector $e$, $R=Z'/Z$. Then $Z''+3Z'/t=Z$ by integrating the derivative of $e^{tz}(1-z^2)^{3/2}$ in $z$. In particular $R(t)/t\le1/4$ for $t\ge0$ by the folded second moment argument in [the direct estimate](../parts/strong.md), with the continuous value at zero.

On the four-ball use $x=r\omega$, weight $w=\exp(\kappa e\cdot x)$, $a(r)=Z(\kappa r)/Z(\kappa)$. For a unit $v=v_\perp+c e$ take
$$
             V=v_\perp+c\,a(r)(e-R(\kappa r)\omega).
$$
This is smooth at the origin by the even power series for $Z$. We have $\operatorname{div}(w V)=0$. Indeed $aR(\kappa r)=a'/\kappa$ and $a''+3a'/r=\kappa^2a$. On the boundary $V\cdot\omega=v\cdot(\omega-R(\kappa)e)$. At each radius the tilted angular expectation of $|V|^2$ is
$$
                |v_\perp|^2+c^2 a(r)^2(1-R(\kappa r)^2)\le1.
$$
The ratio of weighted ball to surface integrals is $R(\kappa)/\kappa$ by divergence with the constant field $e$. Extend a chord 1-Lipschitz scalar function by the infimum of cones, then mollify. Apply divergence to $wfV$ and Cauchy–Schwarz in the ball, passing to the limit. This gives
$$
 |\operatorname{Cov}_\kappa(v\cdot\omega,f)|\le R(\kappa)/\kappa .
$$
The transverse linear test attains equality. Integrating the derivative along a line of natural parameters bounds the change of the expectation of any chord Lipschitz function by one quarter its seminorm times the parameter displacement.

## 2. The slab graph

Prescribe arbitrary rows $X,y$ at separation $d$. Starting at $X$, set the first $d-1$ temporal steps to identity by changing frames on the interior rows. Products integrated out are independent Haar by invariance. With $n=d-1$, the hidden variables are the $n$ spatial rows $a_1,\ldots,a_n$ and one last temporal vertex array $g$. Besides fixed terms the exponent divided by $\beta$ contains all spatial plaquettes on these rows and the sums over edges $e=(z,z')$ of
$$
  X_e\cdot a_{1,e}+\sum_{j<n} a_{j,e}\cdot a_{j+1,e}
       +a_{n,e}\cdot(g_z y_e g_{z'}^{-1}).
$$
The conditional law of each variable is a spherical tilt. A neighbour change moves its parameter by at most $\beta$ times the chord change per common term. With multiplicity, write $M$ for the symmetric interaction adjacency. On each spatial row there are 12 spatial neighbours per link, and one link in each adjacent interior row. The last row has also two $g$ neighbours. Each $g$ has six last links and six other $g$ neighbours.

Put $t=(3+2\sqrt5)/11$. A positive comparison vector has value $t^{n-j}$ on row $j$ and $1/(2t)$ on $g$. The row ratios of $M$ on this vector are at most $12+t+1/t=6+12t=\lambda_*$. For $n=1$ the exact positive eigenvalue is $9+\sqrt{21}$ by the two classes with counts $(12,2),(6,6)$. Thus $C=\beta M/4$ has Euclidean operator norm at most $q_*$ by symmetry and the weighted row test. For the single interior row use $q=\beta(9+\sqrt{21})/4$ instead. Write $q$ for either applicable bound below.

To see the comparison directly, let $b_i$ be the single-site chord seminorms of a scalar function. Replacing it by its conditional average at $i$ clears $b_i$ and adds at most $C_{ji}b_i$ to the others by §1. Averaging this operation over the $m$ free variables iterates the bound $I-(I-C)/m$. It contracts in Euclidean norm if $q<1$. To compare two pinned laws, telescope the successive expectations of this averaged operator for the first law under the second law. At each step the local kernel discrepancy contributes at most $m^{-1}\sum_i b_i \xi_i$, where $\xi_i$ bounds one quarter of the local parameter change at identical free variables. The remaining oscillation tends to zero for any finite graph. Summing yields the bound
$$
                  b^*(I-C)^{-1}\xi .                               \tag{3}
$$
One may freeze any subset of the graph, using the remaining principal submatrix.

## 3. Applying the comparison

For a tangent test $v$ the random part of the first scaled half score paired with $v$ has seminorms bounded by $\sqrt\beta|v_e|$ on the first row only. Varying $X$ has direct cost at most $C_0\sqrt\beta\, |v|\|X-X'\|$ including the known half spatial term by bounded incidence. Here $\|\cdot\|$ sums squared chords and takes a square root. In (3) use $\xi_{1,e}=(\beta/4)|X_e-X'_e|$ and zero elsewhere. By duality
$$
 \|m_y(X)-m_y(X')\|\le C_0\sqrt\beta(1+\beta/(1-q))\|X-X'\|.
$$
For $U=X(h)$ the expected squared chord per link is $2(1-e^{-3h/\beta})\le6h/\beta$. Predict $S$ by $m_Y(U)+m(U,Z)$ and use [RF84 (1)](refresh84.md) on the second term. NW84 (4) gives (1). In the special $d=2$ assertion the longer bridge never needs the improved graph constant.

At $q_*<1$ use (3) on both bridge lengths. To change all starting links outside spatial radius $R$ of one output, each contributing walk needs at least $R-O(1)$ steps. At length $k$ at most $C_0(k+1)^3$ first-row locations are reachable, including with periodic identifications. Thus the change is at most $C_\beta\sum_{k\ge R-O(1)}(k+1)^{3/2}q_*^k$ by the Euclidean bound on $C^k$. Freeze the distant links at identity and apply AP84 (4) on the $O(R^3)$ remaining links with $R$ of order $L^{1/8}$. The normalized squared error is bounded by $C_\beta e^{-c_\beta L^{1/8}}$ as asserted.

Finally fix $X,Z$ and reveal the hidden variables of the length $2d$ slab one at a time. For a test $v$ as above, each martingale increment has conditional range length at most $2[(I-C)^{-1}b]_i$. This includes direct change at $i$ and (3) on the remaining variables after varying $i$ by at most the diameter two. The sum of squared lengths is at most $4\beta|v|^2/(1-q_*)^2$. Iterating the centered bounded-interval moment bound as in AP84 §4 gives the same sub-Gaussian control on the first-step test under the original bridge, since the first gauged row is the original first row transported with its temporal links. Entropy duality for the law of $A$ given $X,Y,Z$ against that given $X,Z$, optimized in the direction $v=p$, proves (2). This last step needs contraction only for the reference bridge.
