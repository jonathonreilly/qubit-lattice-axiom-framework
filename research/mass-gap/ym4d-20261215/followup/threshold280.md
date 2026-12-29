# RT280. A sharp cost of the next row with the other pin moved away

29 December 2026 UTC. Working argument for ordinary four-dimensional isotropic Wilson SU(2). [Tests](threshold280.py), [method and sources](sources280.md). Compare the adjacent obstruction [LR279](likelihood279.md), the order estimate in a different range [CI198 (1)](critic198.md), the amplification for bounded marks in [SJ262 §3](signed262.md) and the tree comparison [EQ227 §2](equilibrium227.md). Here the probability tails cover the **full** likelihood and arbitrary positive ends of low cost. No empirical input or arithmetic theorem is used.

## 1. Statement

Use probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, the ordinary transfer $T$ integrating time links with both spatial half weights, $\rho=\|T\|$, $R=T/\rho$ and $G_k=\log\operatorname{Tr}R^k$. On a periodic cube of side $s$, put $V=s^3$. As $\beta\to\infty$, take integers
$$
 2\le t\le\beta^{1/240},\qquad H=\lfloor\beta^{1/160}\rfloor,\quad
 n=2\lfloor\beta^{3/160}/2\rfloor,\quad B=nH,\quad s\ge 2B.
$$
Read the full spatial rows $X,Y,Z$ at times $0,1,t$. Put $a=\lfloor(H-t)/2\rfloor$, $b=H-t-a$. Use either

* the ordinary circle of any integer length $L\ge B$, or
* the path on $[-a,t+b]$ with density proportional to its product of $T$ kernels times nonnegative $L^2$ unit ends $u,v$ there, with
$\log(1/\langle u,R^H v\rangle)=o(V/t^4)$.

Write $p$ for densities under the chosen experiment with its own normalizations. Define
$$
 W=V/t^4,\qquad
 J=\log\frac{p(X,Y,Z)p(X)}{p(X,Y)p(X,Z)}
   =\log\frac{p(Y\mid X,Z)}{p(Y\mid X)}.
$$
Let $\omega(k)=2\operatorname{arsinh}(\sqrt{\sum_{i=1}^3\sin^2(k_i/2)})$ and
$$
 f_t(w)=\tfrac12\log\frac{1-e^{-2tw}}{1-e^{-2(t-1)w}},\qquad
 d_t=6\int_{[-\pi,\pi]^3} f_t(\omega(k))\,\frac{d^3k}{(2\pi)^3},
$$
using continuity at zero. Then for every fixed $\eta>0$, eventually
$$
 \boxed{\quad
 P(|J-Vd_t|>\eta W)\le e^{-c_\eta W},\qquad
 I(Y;Z\mid X)=Vd_t+o(W),\qquad
 \lim_{t\to\infty}t^4 d_t=\pi^2/80 .
 \quad}                                                               \tag{1}
$$
Here $c_\eta>0$ is absolute for fixed $\eta$. The estimates extend to mixtures with uniform end cost, using the mixture's own densities.

For the circle this concerns exactly the single-neighbor likelihood in [LD279 (3)](longer279.md). At a true pair $(X,Y)$, average $p(Y\mid X,Z_i)$ over $N$ redraws from $p(dz\mid X)$, each independent of $Y$ given $X$. Divide by $p(Y\mid X)$, calling the result $D_N$. For fixed $\eta>0$,
$$
 \begin{array}{ll}
 \log N\le Vd_t-\eta W &\Longrightarrow\quad D_N\le e^{-c_\eta W},\\
 \log N\ge Vd_t+\eta W &\Longrightarrow\quad |D_N-1|\le e^{-c_\eta W}
                  \quad\text{for conditionally independent trials}
 \end{array}                                                         \tag{2}
$$
except with probability $\le e^{-c_\eta W}$, reducing constants. The lower-cost failure permits dependence between trials. These assertions also apply to the other laws in (1) with their own redraws. They assume exact samples and exact conditional densities. They do not price integration of the $t-2$ intervening rows.

## 2. One domination for all the row densities

We construct a probability $S$ on the triples, with
$$
                         P\le e^{o(W)} S .                             \tag{3}
$$
This holds for every event at once and passes to all four marginals defining $J$.

Split each spatial direction into intervals of lengths in $[B,2B]$. First keep only internal spatial links of each resulting cell. The omitted seam links in the three rows cost at most $\exp(C(V/B)\log\beta)$ against independent Haar. Indeed each single-link conditional on the full field is proportional to a spherical exponential with parameter at most $6\beta$, hence its density is at most $C\beta^{3/2}$ by the cap integral. The three rows avoid the path ends. Integrate this conditional over all unobserved links and apply the chain rule. Put independent Haar on these seams in $S$.

For an event $E$ of the internal records, let $D$ be the length-$H$ kernel with $E$ inserted at positions $a,a+1,a+t$. It need not be symmetric. Set
$$
 F=\frac{\operatorname{Tr}(D^*D)^{n/2}}{\operatorname{Tr}T^B}.
$$
This is the probability of $n$ alternating time-reflected copies of the event on **one** ordinary circle of length $B$. By Schatten Hölder, on the long circle
$$
 P(E)\le F^{1/n}
 \exp\{G_B/n+(1-1/n)G_{(L-H)n/(n-1)}-G_L\}.
$$
For the open path use $\|D\|\le\|D\|_n$, giving the factor $F^{1/n}\exp(G_B/n)/\langle u,R^H v\rangle$. All raw Perron powers cancel. We use $G_2\le CV\log\beta$ from $\operatorname{Tr}T^2\le1$ and the constant trial with every link in an identity cap of radius $\beta^{-1/2}$. Decrease and convexity give $G_{L-H}-G_L\le C G_2 H/L=O(G_2/n)=o(W)$.

### The comparison on a cell

Open the repeated circle between $B-1$ and $0$ and drop spatial crossing faces too. Each spatial cell now carries a free four-box with side lengths comparable to $B$. Use its coordinate tree with time first and the three spatial directions next. In particular there is a full spatial tree within each time row, joined by one time column. Fix those tree links by gauge transformations, leaving product Haar on the rest. To read the internal row links apply fresh independent Haar vertex gauges to the fixed coordinates. Indeed the original repeated law is invariant under the product of vertex groups. Average the observation over these groups before gauge fixing or dropping any face. This works for arbitrary events, including those depending on raw gauge coordinates.

Write $A$ for the three-component exponential coordinates on non-tree links, zero on the tree, and use the comparison integral $\mathcal G$ with weight $\exp(-\beta\|dA\|^2/2)$ and Lebesgue factors times the Haar densities at zero. Here $d$ is oriented curl. Let $q=\beta^{-1/2+2/25}$. In a box where all internal plaquette chords are at most $q$, each link coordinate has size at most $CB^2q$ by commuting steps along the coordinate tree. The same filling gives $\|dA\|^2\ge cB^{-8}\|A\|^2$ for real coordinates. The log weight error including Haar is at most $CB^4\beta^{-0.11}$ by the per-face cubic error $C\beta(B^2q)^3$ and quadratic Jacobian error. Outside that region the entire group weight is at most $\exp(-\beta^{0.16}/2)$. Also $\mathcal G\ge\exp(-CB^4\log\beta)$ by the small coordinate cube. For this bad part use the unrestricted product Haar bound on observations in that box.

For a lower bound on the ordinary denominator keep every crossing link, including the open time cut, within $\beta^{-1/2}$ of identity in the tree gauges. Per box this costs $O(B^3\log\beta)$ in negative log volume. Bound the crossing action above by $CB^3+C\beta\sum|A_e|^2$ per box, summing over the $O(B^3)$ internal links bordering the cuts. The added quadratic has rank $O(B^3)$ and costs $O(B^3\log B)$ in log determinant by the curl lower bound. In each such Gaussian box keep all linear curls within $q/2$. This costs $o(1)$ per box by the variance bound $1/\beta$ per scalar curl (orthogonal projection before adding the positive quadratic). The nonlinear chords are then at most $q$ by the same filling and quadratic error. Thus
$$
 \operatorname{Tr}T^B\ge
 \left(\prod_{\rm cells}\mathcal G\right)
          \exp[-CV(\log\beta+B\beta^{-0.11})].                        \tag{4}
$$
No independence of the original boxes or typicality after the event was used.

### Comparison of all repeated readings, including low frequencies

In the linear Gaussian law integrate the time edges at each step. Their gradients span the spatial gradients since the time edge at the root is fixed and all others are free. Completing the square therefore leaves the kinetic cost of the orthogonal projections of the spatial differences onto divergence-free edges. Projection of a spatial tree-fixed edge list onto that space is a linear isomorphism. The inverse subtracts a gradient obtained by sums on the tree. Both directions have at most polynomial norm in $B$. The potential is the spatial curl square.

On an open cell of lengths $B_i$ the transverse modes for one color have labels $0\le l_i<B_i$, $k_i=\pi l_i/B_i$, multiplicity $(\#\{i:l_i\ne0\}-1)_+$ and eigenvalue $\lambda=4\sum\sin^2(k_i/2)$. Indeed on a path of $B_i$ vertices use the orthonormal cosine modes proportional to $\cos((x+1/2)k_i)$ and on its edges the normalized differences for $l_i>0$. The gradient acts at fixed triple by the vector of lengths $2\sin(k_i/2)$ in the active coordinates, the curl by exterior multiplication by that vector, proving the claim. There are three colors. In particular all remaining frequencies $w=\omega(k)$ are at least $c/B$.

For one real mode the precision divided by $\beta$ on the open time interval is $\lambda I+\nabla^*\nabla$. Write $r=e^{-w}$, $v=(2\beta\sinh w)^{-1}$. Its covariance at indices $i,j\in[0,B-1]$ is
$$
 v\sum_{h\in\mathbb Z}
 \big(r^{|i-j+2Bh|}+r^{|i+j+1+2Bh|}\big).
$$
This follows by applying the difference operator to the geometric series with even reflection at the two half-integer boundaries. Let $C$ be the stationary covariance $vr^{|i-j|}$ restricted to the triple $0,1,t$ in its indicated order. Write $\mathcal C$ for the open covariance of all $n$ triples, reordering the reversed ones. Then
$$
 \mathcal C\le (1+\delta_w)(I_n\otimes C),\qquad
 \delta_w=C_0/(e^{c_0 H w}-1).                                     \tag{5}
$$
Indeed each image triple disjoint from the one considered contributes, after whitening the two triple coordinates by $C$, a rank-one matrix of norm $r^d$ for $d$ the distance of the closest endpoints. Before whitening it is $r^d/v$ times the outer product of the two endpoint columns of their stationary covariances. Distinct triples and reflected copies on the extended line are separated by at least $H/3$ for large $\beta$. Summing the norms on each block row proves (5) and bounds the whitened deviation from identity in both signs.

The density of the open list is thus dominated by the product Gaussian with covariance $(1+\delta_w)C$ per triple times the square root of the determinant ratio. For $\delta_w\le 1/2$ the log charge is $O(n\delta_w)$. Otherwise it is $O(n\log B)$ since $\mathcal C\ge cI/\beta$ by the full precision bound and $(1+\delta_w)\|C\|\le CB^2/\beta$. The number of modes with $w\le u$ is at most $CB^3 u^3$ by the grid including the omission of zero. Summing the low range and the exponential tail by shells costs
$O(n B^3 H^{-3}\log B)$ per cell.

For definiteness map each real three-vector back to a quaternion by the radial exponential with angle $z$ up to radius $z=1$ and angle $\pi-(\pi-1)^2/(\pi-1+z-1)$ thereafter. This is a rotation-equivariant bijection off a null set with Haar Jacobian bounded below by $c(1+z)^{-6}$. It agrees with the true chart wherever the good-box upper uses it. Use the inverse spatial tree projection on the Gaussian triple before this map and restore independent Haar gauges as above. Let the reference law in each cell be the resulting single triple with probability $1-e^{-D_0}$, and independent Haar on all its links with probability $e^{-D_0}$, where $D_0=\beta^{1/10}$. Use independent cells and the seam law of §2 for $S$.

The product of $n$ such references covers the all-Gaussian alternative at cost $(1-e^{-D_0})^{-n}$ and the all-Haar alternative at cost $e^{nD_0}$. The latter is absorbed by the bad-box penalty since $nD_0+B^4\log\beta=o(\beta^{0.16})$. Summing both density bounds adds at most a factor two per cell besides the costs already specified. Consequently after (4) and the $n$th root,
$$
 P(E)\le S(E)\exp\left\{
 CV\left[\frac{\log\beta}{n}+H\beta^{-0.11}
       +\frac{\log B}{H^3}+\frac{\log\beta}{B}\right]+o(W)\right\}.
$$
Here the extra $o(W)$ includes the open end cost when applicable. Both $n,H^3$ grow as $\beta^{3/160}$, faster than $t^4\le\beta^{1/60}$. This proves (3) also after adjoining all seams. No assertion that all cells lie in a good chart with high probability is needed.

## 3. The information in the reference

First generate a Gaussian triple for **every** cell in $S$, including the ones later replaced by Haar. Before gauge averaging, separate bijections on each row preserve the log ratio. In the transverse coordinates the ratio adds over the modes. For one standardized scalar Gaussian triple the conditional correlation of $Y,Z$ given $X$ has square
$$
 \gamma^2=\frac{r^{2(t-1)}(1-r^2)}{1-r^{2t}} .
$$
The scalar inflation in (5) cancels. Standardize the two conditional residuals separately to unit variance and diagonalize their correlation matrix. Under the true Gaussian joint law the log ratio equals in distribution
$$
  -\tfrac12\log(1-\gamma^2)+\tfrac12\gamma(N_1^2-N_2^2)
      = f_t(w)+\tfrac12\gamma(N_1^2-N_2^2)
$$
for independent standard normals. Its centered log moment at $|\theta|\le1/2$ is $-\tfrac12\log(1-\theta^2\gamma^2)\le C\theta^2 f_t(w)$.

The mean summed over the cells equals $Vd_t+O(V/B)$. In fact $f_t(w)=\int_{t-1}^t w/(e^{2uw}-1)\,du$ is bounded and decreases in each $k_i\in[0,\pi]$ after composition. The integral and endpoint sums differ by the face terms, including the changed multiplicities on coordinate planes. For $t\to\infty$ change variables $k=z/t$. The scaled integrand $t f_t(\omega(z/t))$ tends to $|z|/(e^{2|z|}-1)$ and is dominated by $C(1+|z|)e^{-c|z|}$. Radial integration gives
$6(2\pi^2)^{-1}\int_0^\infty r^3/(e^{2r}-1)\,dr=\pi^2/80$
by summing the exponential series. Hence the sum of the means is $O(W)$ and exponential Markov gives the tails in (1) for this latent Gaussian ratio.

### What the actual Haar gauges discard

Each cell's raw row can be read equivalently as tree links and tree-fixed non-tree links. Restoring the independent Haar gauges makes the former fresh product Haar independent of the latter, which undergo one common uniform conjugation per row. This follows by changing vertex gauges to the root gauge and successive relative gauges along the tree. The tree links cancel from the log ratio. In real chart coordinates the remaining action is by three independent rotations, one on each row, applied jointly to all colors there in the sense of a single rotation of the three color components. The Jacobian against Haar is unchanged.

For each of the four marginals compare the reference density with that **conditional on the replacement flags and rotations**, at the generated record. If the cell is Gaussian, restricting each rotation to a ball of radius $\beta^{-K}$ about the generating rotation costs $O_K(\log\beta)$ in negative log volume. On the ball the exponent changes by at most $\beta^{-1}\|A\|^2$ for fixed sufficiently large $K$, since the marginal precision has polynomial norm in $\beta$ by (5), the stationary covariance and the inverse tree transformation. More explicitly the stationary covariance restricted to any time subset is at least $cI/\beta$ by the infinite-line precision bound. The forward spatial projection has norm at most one, so in the non-tree chart the precision is at most $C\beta$. The chart covariance has norm at most $CB^{2} B^4/\beta$ since each inverse tree coordinate is a sum on a path of length $O(B)$ and there are $O(B^3)$ coordinates. Thus this cost summed over the Gaussian cells is $o(W)$ outside a set of probability at most $e^{-cV}$, by the ordinary chi-square exponential moment in dimension $O(V)$. Include the mixture weights. On the Haar cells the lower factor is $e^{-D_0}$ each. If $N_0$ is their count, then
$\log E e^{D_0N_0/2}\le C(V/B^3)e^{-D_0/2}=o(W)$.
In the other direction the ratio of unconditional to conditional density has expectation one under each conditional law. Markov's inequality therefore bounds its upper log tail at $\eta W$ by $e^{-\eta W}$.

The conditional log ratio itself omits the original Gaussian terms in the replaced cells. This does not affect the conclusion. Per cell there are $O(B^3)$ scalar terms, so the exponential moment at $1/4$ of the absolute cell sum is at most $2e^{CB^3}$ by the preceding scalar formula. The flags are independent of these sums and $B^3=o(D_0)$. Thus the log moment of the sum of absolute omitted terms is $o(W)$. Combining the four comparisons with arbitrarily small fixed error budgets proves concentration for the reference ratio under $S$.

Finally (3) transfers that tail to $P$. For each marginal $\log(p/p_S)\le o(W)$ everywhere up to null sets, and its lower tail at $-\eta W$ under $P$ costs at most $e^{-\eta W}$ by integration. This proves the probability bound in (1). Each conditional density of the row $Y$ in $J$ is between $e^{-C\beta V}$ and $e^{C\beta V}$ by the face range given all other links and then averaging. This also holds for mixtures. Since $W\ge c\beta^{3/40-1/60}$, the exceptional tails are negligible in mean. This proves (1).

## 4. Replication and the surviving space

For (2) let $Q$ retain the true pair and draw $Z$ given $X$ alone. Then $dP/dQ=e^J$. Below threshold truncate at $A=\exp(Vd_t-\eta W/2)$. The probability any trial exceeds $A$ is at most $N/A$, while the expected truncated average is $P(e^J\le A)$, exponentially small by (1). Apply Markov. Above threshold take $A=\exp(Vd_t+\eta W/2)$. The expected discarded part and the mean of its conditional expectation are $P(e^J>A)$. Bound both by Markov. Given $(X,Y)$ the truncated average has variance at most $A/N$ by independence conditional on that pair and conditional mean of the untruncated ratio one. Chebyshev finishes. This is the truncation in [Chatterjee and Diaconis, Theorem 1.1](https://arxiv.org/pdf/1511.01437#page=21) applied with one common random pair.

Let $h$ be a real unit eigenvector of $R$ of ratio $\lambda>0$. If a nodal part $h_\pm$ is nonzero, use its unit normalization at **both** ends. Positivity of the kernel gives $\langle h_\pm,R^H h_\pm\rangle\ge\lambda^H\|h_\pm\|^2$ regardless of the size of the part. The absolute value of any real unit in the band $[\lambda,1]$ likewise has return at least $\lambda^H$. Thus (1) applies on both nodal tilts of every possible arbitrarily slow level and on the absolute-value tilt of every normalized band survivor after any wait if $H\log(1/\lambda)=o(W)$. An arbitrary off-diagonal pair of ends still needs the end-cost hypothesis.

At $s=2j$, $L=4j$, $j/m\to A_0>0$, $\beta\sim11\log m/(3\pi^2)$ on [UV235](outside235.md), (2) changes the required log sample count from order $V$ to $(\pi^2/80+o(1))V/t^4$ as the second pin recedes within this window. Above threshold the error remains $o(1/j)$, even testing both directions. Below threshold the log read in LD279 (3) loses order at least $jW$ with high probability. The exact positive part has mean at most $4G_j/3\le CV\log\beta$ by LD279 and §2. Thus the erroneous quantile still passes with probability tending to one. For example tensor the transfer with a fair bit of ratio $e^{-1/m^2}$ and evaluate its contribution exactly. Its heat factor tends to two and its positive-part expectation is bounded, so the same false success occurs. A fixed physical energy $\mu>0$ gives instead $1+e^{-\mu A_0}$, arbitrarily close to one at large fixed aspect. Tensoring with the even zero-deleted massless field of [OR263 §5](orbit263.md) also invalidates the exact heat seed while leaving the Wilson redraw cost intact when evaluated separately. The shrinking-distance comparison does not discriminate these spectra.

**Decision.** Retire direct redraws at all these cuts as a cheap route to the physical upper. Common replication controls the absolute information density even on the nodal laws, yet allows both slow signs to have the same leading cost. Seek a signed comparison after cancellation at physical separation, preserving the partition in LD279 (3). No bound on that difference, interacting total match, unselected simplicity or physical edge has been obtained.
