# RU105. No large connected set can stay untouched on the row

20 December 2026 UTC. Working extension of [RE105](row105.md) on its inputs for the true isotropic Wilson SU(2) probability law. OpenAI GPT-6.3 Astra max. Independent checking open. No empirical or framework input.

The union charge in RE105 (5) would keep a fixed box size from treating all spatial sides. Here a **fixed** number of row updates suffices to break every connected untouched set of logarithmic size with high probability, even conditional on an arbitrarily rare persistent signal. The updates occur at different times. Information could move during them.

## 1. Statement

Take a finite spatial torus of side $n\ge8$, $\beta\ge2$, infinite time first, and the normalized row transition $P$ of RE105. Let $I,p,\phi,N=j-2L$ and $F$ be as in its §2. In particular $p>0$ may be arbitrarily small. Center one side-two closed cube at each vertex. Color the vertices in a fixed order with $G=125$ colors so cubes in each color are disjoint, including their boundaries. Each vertex has at most $5^3-1$ conflicts by cyclic distance. Use the RE105 row update on each color in turn, $m$ times consecutively, retaining all other links. The proof in RE105 only requires separate boxes with every face incident to a nonwall variable belonging to one closed box, which holds here. Assign each unoriented edge to its tail in the positive orientation. That edge is interior in the assigned cube. Call the edge untouched if its assigned cube never receives an erasure flag. This overcounts the possible unchanged links.

Take
$$
 b=2,\quad d_2=48,\quad t=10^6,\quad
 \lambda=e^{-40000t},\quad m=\lceil 18000/\lambda\rceil .
$$
The trial count is impractical but independent of $n,\beta,N,p$. With $d\ge1$ an integer let $E_d$ be the event of a connected set of $d$ **distinct** untouched edges, adjacency by a shared vertex. Write $F_h$ for the successive evaluations of the **same** smoothed function. Then
$$
 \boxed{\begin{aligned}
 &\Pr\{E_d\ \text{or}\ \min_{0\le h\le Gm} F_h\le1/2\mid I=1\}\\
 &\quad\le 4\phi(1+\sqrt{80Gm/N})^2+96G\phi/N+
                      51G n^3 e^{-7d}.
 \end{aligned}}                                                     \tag{1}
$$
Consequently with $d=\lceil\log n\rceil$, $n,N\to\infty$ and $\phi\to0$, the rare signal persists throughout a scan in which every winding path has been hit. This includes $aj\to D_0>0$, $L=o(j)$, $a\downarrow0$, $an\to\infty$ and arbitrary coupling growth. The assertion is a necessary condition for a slow cut. It gives no loss lower bound.

## 2. Count failures in one stationary update

There are at most $H=3n^3\,10^{2d}$ connected sets of $d$ edges. Traverse a spanning tree of each set in the edge adjacency graph from one root and back. Each step has at most ten choices and the visited set is recovered. For a given set choose a most frequent color of its assigned cubes, breaking ties by a fixed rule. There are $r\ge d/(3G)$ distinct required cubes in this color since a vertex gets just three edges. In this color let $U$ be the union over sets choosing the color of the event that at least $r/2$ of those cubes fail the RE105 condition $B$ **at this step**.

For a specified subset of $l$ such cubes the modified two-step kernel norm is bounded by
$$
                   \exp[(62d_2-t/12)l]
$$
for the simultaneous failure event. Indeed the faces are disjoint so one can insert the exponential of the sum of the costs and weaken each indicated face only once as in RE105 §2. The estimate is for pairings with absolute exterior tests before any selection. It makes no claim of independence under the stationary measure. Union over at most $2^r$ subsets and then all connected sets gives the same bound for $U$ with price
$$
 \epsilon_d=H\exp\{-[t/24-31d_2-\log 2]d/(3G)\}.
$$
The RE105 squared estimate is therefore
$$
 E[F(X)^2\mathbf1_U]\le 2p\epsilon_d+12p\phi/N.
$$
Applying this at stationary marginals and counting steps as in RE105 (5), the chance given $I=1$ of surviving but seeing $U$ at least $m/2$ times in some color is at most $G(16\epsilon_d+96\phi/N)$. In particular the coefficient of $\phi$ did **not** acquire a factor $H$. The failure of survival itself costs the first term in (1) by RE105 (4).

## 3. Count the trials before seeing the coins

For a fixed connected set, on the remaining event there were at least $rm/4$ good cube trials in its chosen color. At a step reveal the entire underlying raw two-step continuation before the independent candidate coins, then expose these coins in a fixed order. A good trial with a head forces erasure. Conditional on the starting success, the probability that at least $\lceil rm/4\rceil$ good trials occur and all the first such coins show tails is at most
$$
 (1-\lambda)^{\lceil rm/4\rceil}\le e^{-\lambda m d/(12G)} .
$$
Indeed the existence and index of each next trial are known before its coin. Apply conditional expectation inductively, without conditioning on later good trials or on later survival. The argument allows the next step to depend on previously redrawn variables through the stationary transition. Union over sets costs at most $H e^{-\lambda md/(12G)}$. Now $\lambda m/(12G)\ge12$ and $(t/24-31d_2-\log2)/(3G)>12$, while $2\log10<5$. This proves (1).

**Test and decision.** In [CW105 (8)](critic105.md) different winding corridors can be used at different steps. Even when no single corridor persists, updating successive isolated cubes can leave an accurate decoder in the complement at *each* step. Redrawing one copy at a time of a deterministically repeated bit leaves every conditional update frozen. Fixed and vanishing positive energies of that bit under the physical transition are both possible in the comparison. Thus (1) does not show that a label is changed by the scan. The next test is a bound on how much of a centered row predictor can be recovered by **different** corridors after successive shifts. Use the ordinary spatial action to charge changes of the correcting surface, for example by comparing two conditional continuations whose two cap interiors agree but whose next retained walls differ. A crossing at relative cost bounded below would have to fail in the changed spatial law of CW105. Keep the direct physical norm and [GA30](activation30.md#limits-and-discrimination) tests open.

[Finite checks](wrap105.py) exercise the geometry, the exponent margins and adaptive coins. The initial two-sided continuations, private sampling and repetition costs are those of RE105 §3, with $Gm$ redraws per complete experiment. The exponents are mathematical bounds, not an effective sampling proposal.
