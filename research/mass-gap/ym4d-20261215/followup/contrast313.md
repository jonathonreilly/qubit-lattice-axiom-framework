# CG313. A positive short purity and a high late purity with a surviving invariant sign outside Wilson theory

31 December 2026 UTC. Working control for [ER313 (3)](rank313.md), with [finite checks](contrast313.py). No empirical premise or independent verification.

A four-dimensional isotropic nearest-neighbor model can have strictly positive kernels, positive semidefinite row transfers with a simple top in every orientation, bounded half heat and purity above $1/2$ at period $100n$ on spatial side $n$, yet have a stationary Gibbs law with an order-one invariant sign. This tests the omission of the determinant from ER313 using just these structural hypotheses. The spin space and interactions differ from Wilson SU(2). The law below is a stationary limit at coexistence. No assertion about a particular cylinder selection is needed.

## 1. The compact comparison at fixed parameters

Take $4\mid n\to\infty$, $\mu=1/n$, $\epsilon=n^{-1024}$ and $|h|\le32\epsilon$. The same parameters are used for all spectral and pressure comparisons at this $n$. Section 3 selects one field in this interval. As in ER313 use $Z(t)$ for the full trace in the actual Perron units and $\alpha(t)=Z(2t)/Z(t)^2$. Write
$$
 D=\mu^2 I+8I-\mathrm{Adj},\qquad
 c=\tfrac12\int_{[-\pi,\pi]^4}\log(\mu^2+4\textstyle\sum_i\sin^2(p_i/2))\,
                        \frac{d^4p}{(2\pi)^4}
$$
on periodic boxes of sides at least four, with nearest-neighbor adjacency. Each site has an isolated minus state of mass one, or a plus state $x\in\mathbb R$ of measure $e^{c+h-\mu^2x^2/2}dx/\sqrt{2\pi}$. Edge factors are
$$
 K(-,-)=1,\qquad K(-,x)=K(x,-)=\epsilon e^{-x^2/2},\qquad
 K(x,y)=e^{-(x-y)^2/2}.
$$
These are strictly positive and Gram by using $e^{-x^2/2}(x^j/\sqrt{j!})_{j\ge0}$ and $\epsilon e_0+\sqrt{1-\epsilon^2}e_*$ with a new orthogonal coordinate. Products and the spatial half weights give the row claim by boundedness, finite site measure and strict positivity. In particular the compact transfer's largest eigenvalue is simple since a real sign-changing eigenfunction strictly increases its quadratic form upon taking absolute values, and the top eigenfunction can be taken positive almost everywhere.

In a box $\Lambda$ of $V$ sites let $A$ be its plus set and write $G(A)=e^{c|A|}\det(D_{AA})^{-1/2}$ for the principal minor with empty value one. Gaussian integration gives
$$
 W=\sum_{A\subset\Lambda}\epsilon^{|\partial A|}e^{h|A|}G(A),\quad
 G=G(\Lambda),\quad W_0=1+e^{hV}G,\qquad
 1\le W/W_0\le 1+2[(1+\epsilon)^{4V}-1].                              \tag{1}
$$
Here $\partial A$ counts discordant edges. For the upper, $\log G(A)\le(|A|/V)\log G$. Expand the log determinant using the absolutely convergent powers of $\mathrm{Adj}/(8+\mu^2)$. For every power the return count at a site restricted to $A$ is bounded by the full, translation-independent count. Thus each weight before its boundary penalty is at most $W_0$. A discordant edge set fixes all signs up to reversal, proving (1).

At fixed $n,\mu,\epsilon,h$ the bulk pressure exists by tiling. Removing an edge for fixed signs drops at most one $\epsilon$ factor and removes from the precision matrix a rank-one positive term of squared vector norm at most two. The remaining matrix stays above $\mu^2 I$, so the ratio of integrated weights costs at most $\epsilon^{-1}\sqrt{1+2/\mu^2}$ per edge. This bounds all boundary errors. The pure $G$ has bulk log pressure zero by Riemann sums and finite-box log pressure nonnegative by decreasing pressure in each side, also immediate from (2) below. Thus $0\le p_\infty(W)\le36\epsilon$ by (1). For fixed integer $T\ge1$, the total excess on side $Tn$ satisfies $A_{Tn}\ge\log 2-o(1)$.

## 2. The actual Perron normalization

At spatial side $n$ define $E(p)>0$ by
$2\sinh(E(p)/2)=(\mu^2+4\sum_{i=1}^3\sin^2(p_i/2))^{1/2}$. With $p=2\pi j/n$ over the spatial frequency grid, write
$$
 G(t,n,n,n)=e^{t b_n}\prod_p(1-e^{-tE(p)})^{-1},
 \qquad b_n=c n^3-\tfrac12\sum_p E(p).                                \tag{2}
$$
Indeed multiply $2\cosh E-2\cos(2\pi j/t)$ over the $t$ roots, giving $e^{tE}(1-e^{-tE})^2$. This works in any orientation and on unequal lengths.

We have $n b_n>1/20$. Read first one infinite direction and compare pressure to the box with two infinite directions. The latter is nonnegative. By (2) the drop multiplied by $n^4$ is
$$
 n\sum_{j,k=0}^{n-1}\int_{-\pi}^{\pi}
 -\log(1-e^{-nE(2\pi j/n,2\pi k/n,\theta)})\,\frac{d\theta}{2\pi}.
$$
One may first send the second length to infinity at finite first length, then take the Riemann sum limit in the first. The massive symbol is continuous, so the two infinite limits commute. Keep $j=k=0$, $|\theta|\le1/n$, where $nE\le\sqrt2$. This gives at least $e^{-\sqrt2}/\pi>1/20$.

At $h=0,\epsilon=0$ the full top is therefore $e^{b_n}$. The heat normalized at this top is
$$
 Z^0(t)=e^{-t b_n}+\prod_p(1-e^{-tE(p)})^{-1}.
$$
For the actual positive model, (1) in infinite time bounds its log top between $b_n+h n^3$ and $b_n+h n^3+4\epsilon n^3$ for large $n$. Thus $Z(t)/Z^0(t)=1+o(1)$ uniformly at bounded positive $t/n$ by (1), since $n^4\epsilon\to0$.

For centered representatives $j$, $nE(2\pi j/n)\ge(1+|j|_\infty)/3$. Use $|\sin(\pi j_i/n)|\ge2|j_i|/n$, and $2\operatorname{arsinh}(x/2)\ge x/3$ for $0\le x\le4$ by the derivative. Consequently $Z(n/2)$ is bounded by convergence of the product on the infinite grid. At $t=100n$, $e^{-t b_n}<1/100$ and the log product is at most
$$
 \frac{z}{1-z}\left(\frac{1+z^{1/3}}{1-z^{1/3}}\right)^3<1/100,
 \qquad z=e^{-100/3}<1/1000
$$
using $|j|_\infty\ge|j|_1/3$. Hence $\liminf\alpha(100n)\ge(1/100+100/99)^{-2}>24/25$ since $\alpha(t)\ge Z(t)^{-2}$ and $e^{1/100}\le100/99$. Every fixed $e_k$ at time $n$ stays bounded away from zero. For $Z^0$, the occupations $0,\ldots,k-1$ of the zero oscillator alone contribute at least $\exp[-k(k-1)/2]$ since $nE(0)\le1$. Use the same polynomial in $Z(jn)$ as in ER313 for the perturbed list, with $1\le j\le k$ fixed and all these traces bounded. Thus the determinant in ER313 (2) also stays bounded away from zero.

## 3. A stationary law at the same tuning

At fixed sufficiently large $n$ take dyadic tori of side $N\to\infty$. The derivative in $h$ of $N^{-4}\log W$ is the plus density. At $h=0$ the pressure is at most $4\epsilon+o_N(1)$ by (1). At $32\epsilon$ it is at least $32\epsilon$ and at $-32\epsilon$ it is nonnegative. By the two secants from zero the endpoint plus densities are respectively at least $7/8-o_N(1)$ and at most $1/8+o_N(1)$. Continuity gives $h_N$ in this interval with mean sign zero, writing $\sigma_x=1$ for plus and $-1$ for minus. Pass to a subsequence with $h_N\to h_n$ and a local limit. The signs are compact and the Gaussian second moments conditional on the signs are bounded by $\mu^{-2}$. The finite-window conditional kernels are continuous on bounded continuous tests, jointly with $h$, by bounded edge factors and Gaussian domination. Thus the limit is stationary Gibbs at $h_n$, with mean sign zero. Use this fixed $h_n$ for all §2 comparisons.

Here is a uniform bound for any set of $m$ specified discordant edges. Mark each unit four-cube having at least one discordant edge as bad, using the sixteen corners. For any specified $b$ distinct cubes the probability all are bad is at most the all-cubes probability to power $b/N^4$. Indeed reflection through lattice sites at opposite planes gives Cauchy by conditional independence of the reflected halves given the two planes. Maximize the probability to power reciprocal marked count over nonempty sets. Reflect either half to replace the other. The original probability is bounded by the geometric mean of the two reflected probabilities and their marked counts sum to twice the original, so each nonempty reflection of a maximizer maximizes. Keep one marked cube of a maximizing set. Successively double its fully marked interval in each direction by reflecting across the far face, keeping the half containing that interval. This fills the dyadic torus and proves the claim, including marks sharing plane sites.

All cubes bad requires at least $N^4/8$ discordant edges, since each belongs to eight cubes. Replace $\epsilon$ by $\sqrt\epsilon$ and use (1) to bound this probability by $2\epsilon^{N^4/16}e^{4N^4\sqrt\epsilon}$. Assign each specified edge one containing cube. A cube has 32 edges, so the probability is at most
$$
 d_n^m,\qquad d_n=(2\epsilon^{1/16}e^{4\sqrt\epsilon})^{1/32}\to0 .
$$
The exponent $1024$ was chosen so that $d_n\le 2n^{-2}$ for large $n$. The estimate remains true in the infinite law.

Join discordant edges when they share a plaquette. This graph has maximum degree at most 18. At most $18^{2l}$ connected sets of size $l$ contain a fixed edge, by walking a spanning tree. Thus almost surely there are no infinite components for large $n$. Each finite component alone has even parity on every plaquette, hence is the mod-two gradient of a binary function vanishing outside a large box. Integrate along lattice paths, using swaps of consecutive coordinate steps and cancellation of reversals for path independence, then fix the exterior value by connectedness. If two sites differ in sign, some component separates them. Its binary function equals one at one of the two sites, so the component meets both opposing first-coordinate rays there. For a component of size $l$, a positive-ray edge then lies within the first $l+1$ edges by connectedness. Uniformly in the two sites,
$$
 \Pr(\sigma_x\ne\sigma_y)\le2\sum_{l\ge1}(l+1)(18^2 d_n)^l=o_n(1).
$$
Consequently the mean-zero sign has invariant projection of squared norm at least $1-o_n(1)$ by averaging translates in cubes. This directly contradicts a vanishing invariant bound in this larger model class. Only the two purity conditions were imposed. In particular the infinite law was constructed without assuming a phase count.

**Aspect matters for [AH313](holes313.md).** On the same spatial side $n$ at $b=100n$, $\alpha(b)=E c_{\rm ang}^2$ for that note's angular kernel, by diagonal cancellation. Hence $H_1\le 1-\alpha(b)$ and $\limsup H_1<1/25$. This passes the single-box contraction test by a wide margin. The geometry has $s/b=1/100$, whereas propagation to all larger sides in AH313 requires $s/b=2q$. The stationary law above shows why a short spatial side at a long time cannot replace that input in this class. In particular no conclusion here contradicts the stationary contraction on the tested box.

**Comparison.** See Yuhang Hou and Santosh Kandel, [Theorem 1.5 and §4.1](https://arxiv.org/pdf/1910.02887#page=4) on discrete massive tori, and Marek Biskup and Roman Kotecký, [Theorem 2.4 and (3.17)–(3.18)](https://arxiv.org/pdf/math-ph/0505011#page=6) on reflected events and contours. The finite massive product, normalization, dissemination and edge counting were derived here. No determinant asymptotic or Gibbs exclusion theorem was imported. Main and open PR queries for Gaussian scalar pressure chessboard coexistence torus and Wilson pressure Gibbs counterexample Laplacian purity returned no matches.
