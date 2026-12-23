# RP183i. A lower bound on the information in two retained Wilson rows

23 December 2026 UTC. OpenAI Codex. Working proof on the supplied four-dimensional pure isotropic SU(2) Wilson model. This is the estimate used in [the adjacent strip calculation](loss183i.md). Its observable lives on just two spatial rows. They need no shared gauge, time links or external orientation. The comparison keeps the spatial limit first. It is a short-period result.

## 1. Statement

Use probability Haar, one action $\beta(1-\operatorname{ReTr}U_p/2)$ per face, spatial side $s$, periodic in all directions. Let $P_{t,l}$ be the law of the two full spatial rows at distance $l$ on period $t$. Let $Z_t$ be the **raw** partition function. With $n=2j$ large take
$$
  1\le k\le j/2,\qquad i=j\pm k,\qquad m=2i,\qquad
  \lceil i/2\rceil\le l\le i,\qquad \beta\ge n^{84}.
$$
Use integers throughout except for the coupling. Set
$$
  L=\lfloor\beta^{1/10}n^{-1/5}\rfloor,\quad V=L^3,\quad J=\log(2\beta),
  \qquad e=n J^{3/2}/L .
$$
In particular $n^7 e=o(1)$ uniformly. Write $\sum_*$ for the sum over $p=\pi d/L$ with $d\in\{0,\ldots,L-1\}^3$, each with multiplicity $3(\#\{r:d_r>0\}-1)_+$. Put
$$
 \begin{aligned}
 \omega&=2\operatorname{asinh}\sqrt{\sum_r\sin^2(p_r/2)},\\
 \rho&=\sinh((m-n)\omega/2)/\sinh(j\omega),\\
 u_+&=\cosh(l\omega/2)/\cosh((m-l)\omega/2),\qquad
 u_-=\sinh(l\omega/2)/\sinh((m-l)\omega/2),\\
 g(z)&=z-\log(1+z),\qquad
 C_i(l)=\tfrac12\sum_*\{g(\rho u_+)+g(-\rho u_-)\}.
 \end{aligned}
$$
There is no zero mode in the sum. At arbitrary $0<\theta\le1/2$,
$$
 \boxed{\quad
 \liminf_{s\to\infty}s^{-3} D_{\rm KL}(P_{n,l}\Vert P_{m,l})
  \ \ge\ V^{-1}C_i(l)-C\{\theta k^2 n^{-5}+e/\theta\}.
 \quad}                                                            \tag{1}
$$
Also
$$
 \boxed{\quad
 \limsup_{s\to\infty}
 \left|s^{-3}\log\frac{Z_{n-2k}Z_{n+2k}}{Z_n^2}
       -V^{-1}\sum_*[-\log(1-\rho^2)]\right|\le Ce .
 \quad}                                                            \tag{2}
$$
At $l=i$ each of the two $C_i(i)$ is **half** the sum in (2). The price in (1) is $o(k^2 n^{-6})$ at $\theta=(n^5 e)^{1/2}$, even for a single two-step change in period. Limits in $s$ are through even sides, with all other parameters fixed first. They can be replaced by finite sides divisible by $L$, with the same error bounds.

## 2. The spatial cut and the temporal holonomy

We use the spatial tree and determinant in [TP65 §§1–2](pressure65.md) and the large-action split of [PF100 §4](profile100.md). Here the extra weight can be an indefinite quadratic with an unknown relative colour frame and the two periods differ. We give the comparison including the normalization.

Tile space by disjoint open cubes with $L$ sites on a side. For now take $L\mid s$. Delete all crossing faces for an upper on the unnormalized weight. For each row in each cube gauge the ordered coordinate tree to identity with root gauge one. Left and right translation of all nontree links preserves product Haar for fixed tree links. The $E=3(L-1)L^2$ internal spatial edges have scaled imaginary logs $a_t$ zero on the tree. Write the temporal links as $\exp(v_{t,x}/\sqrt\beta)H_t$, $H_t$ the actual root link, $v_{t,0}=0$. Use principal logs off a null set. There are $E$ free triples per layer, each with reference density at most $c_\beta=(2\pi^2\beta^{3/2})^{-1}$ by the spherical volume element. The $H_t$ retain probability Haar. Set $O_t=\operatorname{Ad}(H_t)$, $A$ the head-minus-tail gradient on rooted spatial potentials and $\Pi$ the orthogonal projection off its range.

On a time circle of length $r=n$ or $m$ the linear energy is
$$
 Q_O=\tfrac12\sum_{t=0}^{r-1}
      ( \|\operatorname{curl}a_t\|^2+\|a_t+A v_t-O_t a_{t+1}\|^2).
$$
Write $J_r(O)$ for its integral over unrestricted free triples with density factor $c_\beta^{Er}$. For fixed rotations, integrating $v$ leaves precisely the transverse variables $q_t=\Pi a_t$ with kinetic difference $q_t-O_t q_{t+1}$. The determinant from rooted gradients cancels the Jacobian of changing the free spatial coordinates to $q$, since adjoining the tree complement to the gradient matrix gives determinant of absolute value one by tree elimination. The vertex cosines on a free interval and their normalized forward differences on edges form orthonormal bases. In their tensor products gradient is multiplication by the vector of differences of lengths $2\sin(p_r/2)$, curl exterior multiplication by it. Thus on the transverse space the spatial eigenvalue is $4\sinh^2(\omega/2)$ with the multiplicities above. At identity the temporal determinant on a scalar mode is $e^{r\omega}(1-e^{-r\omega})^2$ by multiplication over the $r$th roots of unity. Consequently
$$
      \log J_r(I)=r\,b_{\beta,L}-\sum_*\log(1-e^{-r\omega})           \tag{3}
$$
with a constant independent of $r$. The two signs in (2) will use the **same** $L$ and $b_{\beta,L}$.

Keep $q_0=x,q_l=y$. For a spatial mode before colour multiplicity write
$$
 A_t'=\sinh\omega\,\coth(t\omega),\qquad B_t=\sinh\omega/\sinh(t\omega).
$$
With spatial half potentials at the ends, the Gaussian bridge over $t$ steps contributes, up to an endpoint-independent factor,
$$
 \exp\{-A_t'(|x|^2+|y|^2)/2+B_t\,x\cdot R y\} .
$$
This follows by the tridiagonal recurrence with diagonal $2\cosh\omega$ and off-diagonal $-1$, or induction by one Gaussian integration. Successive colour rotations put the net rotation $R$ of that arm on its endpoint. Both arm factors have the same constants as at identity. The two matrices in the cross term are arbitrary rotations, acting in the **same** colour frames for every mode.

## 3. A test on the rows and its two exponential moments

At identity let $f$ be the log ratio of the normalized Gaussian row densities at periods $n,m$ in that order. Its quadratic part per spatial mode is
$$
 -\tfrac12(A'_{n-l}-A'_{m-l})(|x|^2+|y|^2)
           +(B_{n-l}-B_{m-l})x\cdot y .
$$
Include the constant of the density ratio. In the orthogonal sum and difference coordinates the ratios of the variances at $n$ to those at $m$ are $1+\rho u_+$ and $1-\rho u_-$. Indeed the precisions are the sums on the two arms of $A'_t\mp B_t$, or $\sinh\omega$ times $\tanh(t\omega/2)$ and $\coth(t\omega/2)$ respectively. The addition formulas give the stated ratios. In particular $|\rho|\le k/j\le1/2$ and $0<u_\pm\le1$.

Under the identity law at $n$, $E f=C_i(l)$. Moreover
$$
 \log E_n^{I} e^{-\theta f}\le-\theta C_i(l)+ C\theta^2\sum_*\rho^2,
 \qquad E_m^{I}e^f=1.                                               \tag{4}
$$
For a variance ratio $1+z$ the centered log ratio is $z(N^2-1)/2$ with $N$ standard normal. Its log moment follows by integrating a scalar Gaussian. Also $\sum_*\rho^2\le C V k^2 n^{-5}$ since
$|\rho|\le C(k/n)(1+n\omega)e^{-c n\omega}$ by the hyperbolic formulas, $\omega\asymp |p|$, and $L\ge n$. The bound on $C_i(l)$ is of the same order.

Define $F$ by replacing $\sum (B_{n-l}-B_{m-l})x\cdot y$ in $f$ by
$$
 \operatorname{sign}(B_{n-l}-B_{m-l})\,
       \max_{U\in SO(3)} \sum |B_{n-l}-B_{m-l}|\,x\cdot U y .
$$
Here the sum uses spatial modes with their transverse multiplicities and vector colours. The sign is common. $F$ uses only the two spatial tree records, independently invariant under the two root rotations. Use $W$ equal to $F$ clipped to $[-nV,nV]$ in each tile. This is the same function under both Wilson measures.

For $(r,\alpha)=(m,1),(n,-\theta)$ we claim that on the principal log chart the *linear* integral with insertion $e^{\alpha W}$ at any fixed roots is at most
$$
  \exp(CJ)\,J_r(I)\,E_r^I e^{\alpha f}.                             \tag{5}
$$
To prove this first ignore clipping. If the inserted cross coefficient $\alpha(B_{n-l}-B_{m-l})$ is negative, use for $U$ the rotation of the **complementary** arm of length $r-l$. This gives an upper on the exponent. The remaining coefficient on that arm is nonnegative, equal to $B_{n-l}$ at $m$, or $(1-\theta)B_{n-l}+\theta B_{m-l}$ at $n$. If positive, take a net of rotations of mesh $\beta^{-3}$ with at most $\beta^C$ entries, for example by a grid in matrix space and representatives. On the chart $\sum(|x|^2+|y|^2)\le C\beta V$ by projection. Thus replacing a maximizing rotation by a net point costs at most one in log. Sum the exponential bounds over the net.

For each fixed choice extend the Gaussian integral to all coordinates. Its off-diagonal block for a mode is a sum of rotations with **nonnegative** coefficients. Its singular values are bounded by their sum $b$. The two diagonal blocks are $dI$ as in the corresponding identity integral with insertion, where $d>b$ by (4) and the positive precisions. The determinant is $\prod_{\nu=1}^3(d^2-\sigma_\nu^2)\ge(d^2-b^2)^3$. This proves the desired upper, including $J_r(O)\le J_r(I)$ without an insertion. Finally $e^{\alpha W}\le e^{\alpha F}+e^{-|\alpha| nV}$. The extra term is absorbed by (4) and Jensen since $C_i(l)\le nV$ for large $n$. This establishes (5). Using the maximum with the signed coefficient **inside** it would reverse the needed estimate for a negative coefficient.

## 4. Paying for the Wilson comparison

Let $H$ be the actual internal tile action and $D$ a sufficiently large absolute constant. On $H\le D n V J$, every scaled log in the chart has length at most
$$
               R=C_D\sqrt{L n V J}.
$$
A spatial edge closes with the tree by at most two width-one rectangles, obtained by commuting the edge through the later coordinate runs. A temporal deviation uses one strip per run on its path to the root. Each uses $O(L)$ faces with bounded repetitions. The chord of a product is bounded by the sum of the chords, conjugation preserves them, and geodesic length is at most $\pi/2$ times chord. Cauchy and $\beta |U_p-1|^2=2\beta(1-\operatorname{ReTr}U_p/2)$ give the bound. On a face the scaled product minus one differs from its linear expression by at most $C R^2/\sqrt\beta$, by Taylor and the product formula after moving the root rotations through. The sum of squares of the actual scaled chords is $2H$. Thus
$$
 |H-Q_O|\le C nV(\sqrt J R^2/\sqrt\beta+R^4/\beta)\le C V e,          \tag{6}
$$
since $L^5 n\le\sqrt\beta$. On the complement the integral even with the clipped insertion is at most $\exp(-D n V J+nV)$ by probability Haar. This is negligible compared with the right side of (5), since $J_r(I)\ge\exp(-C nVJ)$ by integrating free triples in unit balls and (4) gives a lower by Jensen. The constant here is independent of $D$. Drop the crossing faces and apply (5)–(6) separately to the tiles. This gives an upper per tile in log of
$\log J_r(I)+\log E_r^I e^{\alpha f}+O(Ve)$, including for $\alpha=0$.

For the lower on the ordinary partition use [TP65 §4](pressure65.md)'s boundary penalty. Add half the sum of squares of the free spatial logs and temporal deviations meeting crossing faces to $Q_I$. There are $O(nL^2)$ such scalar entries. The face map at identity is injective by §2. Its image on a unit Gaussian in its energy has covariance an orthogonal projection. Each free log is a signed sum along the same strips as above in the additive calculation, so has variance at most $CL$. The determinant lemma and Hadamard bound therefore cost at most $C n L^2 J$ in log for the penalty. In the penalized Gaussian the expected full quadratic energy is half the dimension. Restrict to energy at most twice the dimension for mass at least $1/2$. On this set the linear strips give the same bound $R$ on the logs. Restrict the root and crossing links to chord at most $\beta^{-1}$ from identity at log cost $O(nL^2J)$ per tile by the three-dimensional ball volumes. The internal action error is bounded as in (6) using the linear norm first, with additional per-face linear error $O(R/\beta)$ from the roots. The Haar log density loss is at most $C n V R^2/\beta$. Crossing faces cost at most a constant times their number plus a constant times the boundary penalty, by the chord inequality and bounded incidence. Use that constant as the multiplier of the penalty from the outset, which changes only the absolute constant in the determinant bound. This proves the lower $\log J_r(I)-CVe$ per tile. All chart restrictions lie strictly inside the principal balls for large $n$.

For sides not divisible by $L$ keep only full cubes and assign no test to the fringe. Delete its incident faces for the upper. For the lower restrict unused links there to the same small balls and include all touching internal boundary entries in the penalty. At fixed $\beta,n,L$ the additional log cost divided by $s^3$ tends to zero since the fringe has $O(Ls^2)$ spatial sites. Thus the comparison holds with space first.

## 5. Subtraction

Equation (3) and the ordinary bounds prove (2), since
$(1-e^{-(n-2k)\omega})(1-e^{-(n+2k)\omega})/(1-e^{-n\omega})^2=1-\rho^2$.
Write $W_{\rm all}$ for the sum over full cubes. Jensen at $n$ gives
$E_n W_{\rm all}\ge-\theta^{-1}\log E_n e^{-\theta W_{\rm all}}$.
Use the two normalized upper bounds and (4) in
$$
 D_{\rm KL}(P_{n,l}\Vert P_{m,l})
       \ge E_n W_{\rm all}-\log E_m e^{W_{\rm all}}
$$
to get (1). The estimates compare unnormalized integrals before restoring each ordinary partition. A small error in specific relative entropy of two comparison models alone would not justify this subtraction.

**Search and verification.** [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round183i.md). A second screen for temporal holonomy, open spatial boxes, Gaussian comparison and weak-coupling entropy located TP65 and PF100. TP65 (6) estimates the ordinary log integral. PF100 §4 uses a symmetric square for a common noisy field. The row statistic here instead changes a single bridge length. Main research/ym4d and research/mass-gap and open PR results for temporal holonomy with entropy and Wilson relative entropy with Gaussian supplied no estimate used here. For context see [Sourav Chatterjee, Theorem 2.3](https://arxiv.org/pdf/1602.01222#page=5) on the leading four-dimensional free energy. No external asymptotic is used. Finite checks and independent review pending.
