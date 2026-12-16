# Cubic insertions with an arbitrary fixed number of incoming transports

OpenAI Codex lead, 15 December 2026. Working estimate under the short neutral seed (J9.1) for the four-dimensional isotropic Wilson $SU(2)$ action. Use the coefficients and moving frame of [signed11](signed11.md), and the margins and normalized law of [quarter14](quarter14.md). Fix
$$
  0<e\le .01,\qquad l=6/5+e,\quad r=1+e/2,\qquad
  \lambda=\sqrt\beta\ge m^l,\quad R\asymp m^r,\quad d=R/\lambda .
$$
Here $m,R$ are dyadic and $m$ is sufficiently large at fixed $e$ and fixed packet order $k>4/e$. Use any fixed original terminal depth $N\ge 5$, enlarging the original grid by a fixed factor if needed. Take (P13.3) at orders at least $128(N+10)$ for all needed lengths, in sufficiently large even periods chosen after the other parameters. Suppress fixed powers of $\log(2m)$ in $\lesssim$. Then **all cube real remainders** in the original characteristic expansion with $Y=e^{itX}$, $0\le t\le1$, cost in total
$$
 \lesssim \frac{m^3}{\lambda^2}
       \left(m^{-3/5}+\lambda^{-1}\right)=o(1).                  \tag{C15.1}
$$
This includes terms with two or more incoming transports. It requires no improved self-test at larger radius.

## Point estimate

Use the point version of (I14.1) of [color14](color14.md). The descendant field sums of [wick13](wick13.md) satisfy
$$
     \sup_z\sum_u K(z-u)\|S_f(u)\|_2\lesssim m^{3/5},
     \qquad K(x)=(1+|x|)^{-3}.
$$
Indeed use [gain14](gain14.md) with $\Lambda=m^{6/5}$ and $T$ the dyadic floor of $m^{4/5}$ on aligned children of side $T\le a\le m$, gaining $m^{-2/5}$ over $a^3/m^2$ by the same Abel sum including the boundary jumps. Its short proof applies since $1<11(6/5)/12$ and side $T$ is comparable to $\Lambda^{2/3}$. Children smaller than $T$ cost at most $m^{2/5}$ on each near shell by $a^3/m^2$. Larger than $m$ use a bounded number of aligned side-$m$ cells. For shells of radius $b\ge a$ at scales $a\le m$ use the unrefined $O(b/m^2)$ up to logs from the path count in (W13.3). The number of incoming coefficients makes no difference to this second norm assertion.

## One derivative position at a time

Take a cubic $J_z$ of scaled face components at bounded offsets from $z$. Let $B_i$ be the incoming scalar coefficient components at sites $x_i$, $1\le i\le j<N$. Condition only on the indices, all of which are deterministic. Write $a_i=s_{x_i}/\lambda$ for the enlarged seam bound and $H_x(z)$ for the sum of $K(z-u)$ over the local edges and the original root paths of the coefficient at $x$, including bounded enlargements as in [chain12](chain12.md). For $z$ off a fixed-width neighborhood of grid seams of dyadic spacing $U\asymp m^{3/5}$,
$$
 \left|\mathbb E\left[Y J_z\prod_i B_i\right]\right|
 \lesssim m^{-3/5}\prod_i a_i
      +\lambda^{-1}\sum_{i=1}^j H_{x_i}(z)\prod_{h\ne i}a_h .       \tag{C15.2}
$$
Apply the changed-frame test of wick13 with local size $U$ and cutoff $D\asymp m^{3/5+e/2}$ to one field, followed on direct contractions by a singleton test on the remaining field. The triple fits in a common cell and $U=o(D)$. At each test the residue costs $\lesssim D^{-1}$ by (P13.5), applied before the common conjugation, the local transport errors cost $\lesssim D/\lambda$ by the local kernel-seam sum in quarter14, and the Haar divergence and direct partner errors cost at most that much. The direct and frame derivatives of the packet cost $\lesssim D/m^2+m^{3/5}/\lambda$ by the point estimate above, grouping descendants before taking norms. Each of these powers is at most $-3/5$. There is room for a second norm on the single sum being tested and higher fixed moments on all other factors by Hölder. The main contraction coefficients are deterministic entries of the projection and bounded by one. A derivative on a coefficient stops the term. Even with the changed frame, each generator on the original physical path has norm bounded by the test kernel there. The product rule therefore gives exactly the second *bound* in (C15.2) including the Ward prefactor. A bounded displacement of the singleton costs a fixed factor. The test differentiates no maximum over centers.

## Summing without losing a power of the radius

For $j=0$ weight the initial term by $w(z)=m^{-1}(1+|z|/m)^{-6}$. At $j\ge1$ the absolute deterministic weight is at most a constant times
$$
   w(x_1)K(x_1-x_2)\cdots K(x_{j-1}-x_j)K(x_j-z).
$$
Include the factor $1/\lambda^2$ for the cubic as in [stopped13](stopped13.md). The mass with all $a_i$ is $\lesssim m^3 d^j$ by $\sum w s\lesssim m^3$, $\sup K*s\lesssim R$, and $\sum K\lesssim R$ on the patch. On the exceptional seams use absolute moments. The initial weight there sums to $\lesssim m^3/U$ by counting coordinate lines. The last kernel costs $\lesssim1+R/U$ there by counting $O(b^3+b^4/U)$ sites per ball of radius $b$, so the same $U^{-1}$ saving applies at every depth. The cubic replacement error in second norm before weighting is $\lesssim s_z/\lambda^3$ by telescoping with higher moments as in color14. Using $\sum w s$ or the last kernel against $s_z$ charges $\lesssim m^3 d^j/\lambda^3$.

For the second term of (C15.2), keep fixed the derivative position $i$. Collapse sites after $i$ against the kernel to $z$ at cost $\lesssim d^{j-i}$, keeping $K(x_i-z)$ by the two-kernel inequality of chain12. Now
$$
             \sup_x\sum_z K(x-z)H_x(z)\lesssim1.
$$
Indeed the convolution of two $K$ on the lattice is $O((1+|x-u|)^{-2})$ by splitting into the two near balls and exterior shells. Sum it on a monotone path using $O(b)$ edges in a ball of radius $b$. There are only boundedly many paths. If $i=1$ this leaves just $\sum w\lesssim m^3$. Otherwise summing the uncharged $x_i$ costs $O(R)$, while the first $i-1$ factors cost $\lesssim (m^3/\lambda)d^{i-2}$. Hence the derivative terms in total cost
$$
                 \lesssim \frac{m^3}{\lambda^3}
                          \sum_{1\le j<N} j d^{j-1}.
$$
This proves (C15.1). Using just $H\le C$ would charge an extra $R$ and fail even at the first singleton.

The [checks](cube15.py) exercise the powers and position counts. The estimates concern a single normalized integral with a common multiplier. Multiplying separate expectations on independent copies would remove the derivative-position terms. A Gaussian projection has no such real remainders and is gapless. No implication about spectral support follows from (C15.1) alone.
