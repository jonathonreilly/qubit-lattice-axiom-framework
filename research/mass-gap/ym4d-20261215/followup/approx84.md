# AP84. Clean polynomial tails and a linear information price on Wilson tori

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the unrestricted law of [TL84](tiles84.md). Independent check open. Use [DG83](degree83.md)'s polynomial space in the starting row with weight $\omega(k)=12k+k(k+2)/\beta$ on degree $k$ at one link. Let $\Pi_L$ denote orthogonal projection in the actual second norm onto weight at most $L$. For the estimates on $m,p,r$ allow coefficient data $Z$, $(Y,Z)$, $(Y,Z,W)$ respectively, where $r=m_Y-m_W$.

## 1. Statements

For every fixed $\beta>0$, uniformly over all the indicated sides and periods and $L\ge1$,
$$
 \boxed{\quad N^{-1}\|(1-\Pi_L)m\|_2^2
              \le C_\beta L^{-1/24}\log^{1/12}(2+L).\quad}          \tag{1}
$$
Here $m$ is the opposite-pin prediction. For the changes $p,r$, suppose
$$
 q=18\,\frac{\int_0^1\sinh(\beta u)\sqrt{1-u^2}\,du}
                 {\int_0^1\cosh(\beta u)\sqrt{1-u^2}\,du}<1 .
$$
Then, with $A$ the full first step towards $Y$ including its temporal links, and $\delta=I(A;Y\mid X,Z)/N$,
$$
 \boxed{\begin{split}
 N^{-1}\|(1-\Pi_L)p\|_2^2+N^{-1}\|(1-\Pi_L)r\|_2^2
         &\le C_\beta \exp[-c_\beta L^{1/8}],\\
         j(0)/\beta=N^{-1}E|r|^2 &\le C\beta(1-q)^{-2}\delta .
 \end{split}}                                                       \tag{2}
$$
The constants in the second line are absolute apart from the displayed factors. The first line covers the unweighted dyadic tail of DG83 (3) by taking the threshold one shell lower. Both lines of (2) use a **restricted** interval of couplings. Even [HC72](cycles72.md)'s larger interval for time decay does not cover continuum refinement.

## 2. Polynomial cost on a tile

We use a scalar approximation estimate also applicable to posterior means below. Use $n$ quaternion variables with real coordinates in $[-1,1]$, and set each coordinate equal to the cosine of a separate angle. Suppose the resulting function $F$ is bounded holomorphic on
$$
                  \sum_{i=1}^{4n}|\operatorname{Im}\theta_i|<a
$$
with bound $M$. There is a polynomial of degree at most $8k$ per quaternion, of weight at most $C_\beta n k^2$, with uniform error
$$
                         C_a M \exp(-c_a k/\sqrt n),\qquad k\ge1 . \tag{3}
$$
In the small $k/\sqrt n$ case one may use zero.

For the proof, convolve on one circle with the probability kernel proportional to $(\sin(ku/2)/\sin(u/2))^4$. It is even and has degree at most $2k$. Its second moment on $[-\pi,\pi]$ is at most $C/k^2$, by the lower mass $c k^3$ before normalization on $|u|\le1/k$ and the upper envelope $C\min(k,|u|^{-1})^4$. Call the coordinate operators $J_i$ and their product $J$. Use $F-(I-J)^b F$ for a positive integer $b$. It contains only positive powers of $J$, remains even separately, and hence gives a polynomial with the stated degree bounds. In the expansion of
$$
               I-J=\sum_i (I-J_i)\prod_{j<i}J_j
$$
all operators commute. Each $I-J_i$ costs $C/k^2$ times a second derivative by Taylor's formula and evenness. Thus the error is bounded by $(Cn/k^2)^b$ times the maximum of the order $2b$ derivatives. For a multi-index $\alpha$ of that order use Cauchy radii $a\alpha_i/(4b)$ on the active coordinates. Since $\alpha_i!\le\alpha_i^{\alpha_i}$ the derivatives are bounded by $M(4b/a)^{2b}$. Take $b$ the integer part of a sufficiently small multiple of $k/\sqrt n$ when this is at least one. This proves (3) without a product of Lebesgue constants.

The hypothesis applies with $a,c,M$ depending just on $\beta$ to each component of the scaled scores of a Wilson bridge and of a cut Perron function in TL84, even keeping all but the selected starting links fixed. For the latter use the eigen-equation to expose one step. Each component is a ratio of two positive-weight integrals, with a bounded local insertion in the numerator. Extend the real quaternion expressions for multiplication, conjugation and scalar products polynomially, and use the infinitesimal left rotation for the derivative insertion. At real cosine arguments the variables need not be unit vectors but have norm at most two. At complex angles in this tube each log weight changes from its value at the real angles by at most $C_\beta a$, by bounded incidence in the starting links. Choose $a$ so the absolute change of the exponential is less than half its real value. Thus the denominator stays away from zero relative to its real integral, and the numerator is bounded by a constant times the same integral. This argument also allows integration over extra parameters independent of the complex angles and rotations of the free quaternion coordinates by real orthogonal matrices. It gives (3) for heat-smoothed marginal scores as well, since one may average over the independent group rotations. For a score of the smoothed marginal the insertion is the rotated derivative, with the same bound.

A tile of side at most $2R$ uses $n\le C R^3$ links. Choosing $k$ at weight $L$ in (3) gives error at most
$$
                        C_\beta\exp(-c_\beta\sqrt L/R^3) .          \tag{4}
$$
The constants cover integer rounding, including zero approximation when the exponent is bounded. Coefficients obtained by these integrations depend measurably on all frozen data. Apply (4) to the choice of approximant after TL84 (1), taking $R$ of order $(c_\beta'\sqrt L/\log(2+L))^{1/3}$ with a sufficiently small constant. The uniform squared error per link is bounded by the spatial error $C_\beta R^{-1/4}$ plus the square of (4), up to a constant. This proves (1), enlarging constants for bounded $L$.

## 3. Exact pins at strong coupling

Use the single-link comparison proved in [the direct estimate](../parts/strong.md), sections “The exact influence” and “Direct finite-volume comparison”. That note credits Alexander Ross Cohen for the threshold. The same comparison applies inside any pinned slab used here. The two boundary rows can be frozen on the ordinary circle, and the interior of the desired arc then has exactly the bridge law. Each unpinned link has at most 18 neighbors in the plaquette adjacency graph, and a change of one neighbor changes its conditional law in total variation by at most $q/18$. The matrix $C$ with these entries on the undirected graph has row and column sums at most $q$. With arbitrary other common frozen data the same bound holds. Coupling single-site conditional updates and averaging the disagreement probabilities gives the bound by all walks with factors $C$ ending at changed pins, by iteration of the disagreement inequalities.

At one starting link $i$ the score uses a known spatial term and the conditional mean of the first temporal force, involving just three unfrozen links and $x_i$. To approximate it as a function of $X$, replace starting links outside spatial max distance $R$ of its base by the identity. Keep the other pin exact. A walk from the three links to a changed pin needs at least $R-O(1)$ steps since each plaquette step changes any midpoint coordinate by at most one. The conditional mean therefore changes by at most $C_\beta q^R$, also when the entire row lies in the box. The same bound applies to either difference of scores. Apply (4) on the remaining starting variables with $R\asymp L^{1/8}$. This proves the first line of (2). Merely truncating a transfer amplitude in Haar norm would have left its denominator to control.

## 4. Charging the entire change of posterior

Fix $X,Z$ and any deterministic tangent test $v$ in these frames. On the forward bridge let $F$ be its scalar product with the scaled initial step score. The spatial term is fixed. A change of one link of the bridge affects only boundedly many of the first-step terms, each by at most $2\sqrt\beta\,|v_i|$. Each term uses three unfrozen links. Thus the vector $b$ of single-link oscillations of $F$ satisfies $\sum b_j^2\le C\beta|v|^2$.

Reveal the bridge links in any order. The range of the conditional-mean martingale increment at link $j$, given the preceding reveals, has length at most $[(I-C)^{-1}b]_j$. Indeed the direct change is bounded by $b_j$. Couple the rest with two values of this link and the same past by the preceding comparison. Summing paths from each affected variable to $j$, including all paths through the past as an upper bound, gives the rest by symmetry of $C$. The squared lengths sum to at most $C'\beta|v|^2/(1-q)^2$. An increment centered conditionally in an interval of length $l$ has conditional log moment at argument $t$ at most $t^2 l^2/8$, by integrating twice the tilted variance bound $l^2/4$. Iterate over the list.

For each $X,Y,Z$ use this moment bound under the reference distribution of $A$ given $X,Z$. The extra conditioning on $Y$ changes the mean of $F$ by $v\cdot p$. Entropy duality followed by optimization of $t$ bounds its square by $C\beta|v|^2/(1-q)^2$ times the divergence of the two step laws, more conditioned first. Take $v=p$ separately at each triple, cancel the common square when positive and integrate. The two conditionally independent arcs give $E|r|^2=2E|p|^2$. This proves the second line of (2). The argument uses comparison **after** prescribing arbitrary endpoints. When $q\ge1$ the walk series ceases to give the required uniform estimate.
