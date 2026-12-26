# PL214. Hiding an entire Wilson passage among independent link lists

26 December 2026 UTC. Working argument. The cost of obscuring one planted history is governed by cycles, with a fourth-root threshold in the number of links at fixed coupling. A loss on a **subset** of the displays would imply loss on every state, without a factor equal to the probability of the subset. This deals with the selection cost. The conditional loss itself is open. The distinction from [UR136](period136.md) is deliberate. Here there is one planted path and independent Haar alternatives, without a fixed raw prefix. In UR136 the alternatives are full conditional Wilson histories. The orthogonal expansion below uses the centered likelihood idea in [Yanjun Han and Jonathan Niles-Weed, §4.2, (23)–(25)](https://arxiv.org/pdf/2408.09341), with independent choices by link in place of their one common permutation. Their permanent estimate is not an input.

## 1. The experiment

Use pure isotropic four-dimensional SU(2), probability Haar, action $\beta\sum_p(1-\operatorname{Tr} U_p/2)$, $\beta>0$, spatial torus of side $s\ge4$, open passage of $b\ge1$ time bonds from the infinite stationary cylinder. Write $\pi$ for the stationary row marginal, $P$ for the transfer after both spatial half weights, temporal integration, division by the Perron value and ground-state conjugation. Work on gauge orbits. The joint density of the end orbits $x,y$ relative to $\pi\otimes\pi$ is the kernel $K$ of $P^b$. It is positive with both integrals one. Include all invariant sectors, removing only the constant.

First choose any set of $M\ge1$ temporal and strictly interior spatial links of the passage. In §4 alone we also use the unconditioned list law with every link, $M=(4b+3)s^3$. On each selected link put its actual value in a uniform random slot among $N$ entries, filling the others by independent Haar samples. The slots are chosen **independently by link**. Let $B$ be the lists without the planted indices, with reference law $Q$ of independent Haar entries. List ordering carries no information. Put
$$
 D_B(x,y)=\frac{d\mathcal L(B\mid x,y)}{dQ}(B),\qquad
 J_B=K D_B,\quad a_B=\int J_B\,d\pi(y),\quad c_B=\int J_B\,d\pi(x),
 \quad z_B=\int a_B\,d\pi .
$$
For lists excluding the two spatial end rows, the joint law given the lists is $J_B/z_B$ against $\pi^2$. The density of the actual lists against $Q$ is $z_B$. All these functions are positive at fixed parameters. Equivalently, give the $N$ choices at each listed link equal prior weights and use the original Wilson density, including the stationary endpoint factors. Integrate every unlisted link as before. With all links listed this is a finite model on slot indices. Even if the endpoint orbit identifies the whole endpoint assignment afterwards, the slot posterior before seeing the endpoint has **not** been fixed.

For the revealed links strictly between the rows, including the temporal links but excluding the two spatial endpoint rows, there are absolute $C,C_1$ such that with $A=C(1+\beta)^{3/2}$ and $N\ge C_1 A$,
$$
 \sup_{x,y} E_Q |D_B(x,y)-1|^2
 \le \sigma^2:=\exp\{C_1 M(A/N)^4\}-1 .                           \tag{1}
$$
**Endpoint qualification.** For (1) leave the spatial links in both end rows unlisted. In particular one may take all $(4b-3)s^3$ interior and temporal links. The construction listing every link is used below only **without** fixed end orbits. One cannot apply (1) to the atomic endpoint experiment. Fixing raw endpoint frames instead of orbits can also destroy the cancellation.

### Proof

At fixed end orbits integrate their representatives over independent vertex gauge rotations. Conditional on fixed representatives the remaining path is the ordinary Wilson bridge. Endpoint weights are constant there. For a free link, conditioning on all other links gives
$q(u)\propto e^{v\cdot u}$ on the unit three-sphere with $|v|\le6\beta$. Its upper density is at most $A$. Indeed a spherical ball of radius $(1+|v|)^{-1/2}$ about a maximizer has measure at least $c(1+|v|)^{-3/2}$ and log loss at most $1/2$. Integrating this one-coordinate conditional bound successively gives density at most $A^k$ for any $k$ selected values, including after frame averaging. For the unconditioned stationary path the identical estimate holds also at the ends by extending one bond each way before conditioning. One may likewise use an ordinary periodic cylinder with all periods at least four.

Let $w$ be the resulting density on the listed links against product Haar. It is invariant under **all** vertex gauge rotations, including those acting on the endpoints. Decompose
$$
 w=1+\sum_{\varnothing\ne S}w_S,\qquad
 w_S=\prod_{e\in S}(I-H_e)\prod_{e\notin S}H_e\,w
$$
with $H_e$ integration in a single link. Its squared Haar norm in component $S$ is at most $A^{|S|}$ by contraction on the marginal and the density bound. If the graph of $S$ has a leaf, the gauge group there makes that marginal constant in the incident link. Hence $w_S=0$. Every connected component of a surviving $S$ has at least four edges.

The likelihood is the uniform average of $w$ over the $N^M$ ways of selecting one entry per list. In its square, distinct supports are orthogonal. Equal supports need identical slots on **every** edge of the support, since each factor is centered separately. Thus
$$
 E_Q |D_B-1|^2=\sum_{\varnothing\ne S} N^{-|S|}\|w_S\|_2^2 .         \tag{2}
$$
This uses two slot choices in the **same** lists. Independent lists in the two factors would give zero for the centered expectation. For each $k$ the number of connected edge sets of size $k$ is at most $M C_0^k$ by a traversal of a spanning tree in the bounded-degree edge adjacency graph. Sum over unordered families of components by dropping disjointness and dividing by the factorial of their number. The result including the empty set is bounded by
$\exp\{M\sum_{k\ge4}(C_0 A/N)^k\}$. This proves (1), and its unconditioned version with $D_B$ replaced by $z_B$ for **any** listed subset.

## 2. A selected posterior bounds all waits

Return to interior and temporal lists. For the conditional joint law write $q_B$ for the norm of its conditional expectation between the centered endpoint spaces with their **own** marginals. Write $q=\|P^b\|_{\mathbf1^\perp}$. Fix any measurable subset $E$ of the displays with $Q(E)=\theta>0$. Let $\epsilon=\sigma/\sqrt{\theta}<1/4$. Remove displays where $z_B<1/2$, leaving $E'$ of relative mass at least $1-4\epsilon^2$ by (1) and Jensen. Let $\mathbb A$ denote averaging under $Q$ given $E'$ and put $u=\epsilon/\sqrt{1-4\epsilon^2}$. Pointwise in their arguments, all of $D_B,a_B,c_B,z_B$ have $\mathbb A$-root mean square difference from one at most $u$.

If $q_B\le q_*$ on $E$, then
$$
 \boxed{\quad 1-q\ \ge\ \frac{1-u-2u^2}{1+u}(1-q_*) .\quad}          \tag{3}
$$
For centered row tests $f,g$ average $\int |f(x)-g(y)|^2 J_B\,d\pi^2$. The upper is $1+u$ times the same expression with $K$. For each $B$ the lower is $(1-q_*)z_B$ times the sum of conditional variances, by subtracting the two conditional means and dropping the nonnegative square of their difference. In the first variance the averaged uncentered second moment with the $z_B$ factor is at least $(1-u)\|f\|^2$. The subtraction costs at most
$$
 \mathbb A\frac{|\int f(a_B-1)\,d\pi|^2}{z_B}
 \le 2u^2\|f\|^2.
$$
The other variance is identical in form. Take the infimum of the original quadratic form divided by $\|f\|^2+\|g\|^2$. This proves (3). There is no lower bound on the overlap with any probe. The result applies to tests normalized **after** any number of prior time steps. For $b/m\to T>0$ with inverse spacing $m$, a fixed $q_*<1$ at bounded $\epsilon<1/4$ gives a fixed physical loss, provided the hypotheses hold first for large $s/m$ at every sufficiently large $m$ on the chosen calibration.

## 3. The physical heat

Write $h^2=\operatorname{Tr}_c P^{2b}=\int(K-1)^2\,d\pi^2$ and define the conditional centered heat
$$
 h_B^2=\int\frac{(J_B-a_B c_B/z_B)^2}{a_B c_B}\,d\pi^2 .
$$
This is the sum of the squared centered singular values for the posterior. Without any bound on the largest marginal density,
$$
 \boxed{\quad (1-u)h\le(1+u)(\mathbb A h_B^2)^{1/2}+7u+2u^2 .\quad} \tag{4}
$$
Indeed write $K-1$ as the average of the three terms $K-J_B$, $J_B-a_B c_B/z_B$ and $a_B c_B/z_B-1$. The first norm is at most $u\sqrt{1+h^2}$. For the middle term, apply Cauchy pointwise in $B$ with weight $a_B c_B$, whose average is at most $(1+u)^2$. For the last, use $z_B\ge1/2$ and expand $a_B c_B-z_B$ about one. Its averaged absolute value before division is at most $3u+u^2$ pointwise. This proves (4).

In particular, for $L=s/m$ and $2b\sim C_*m\log L$, it suffices for absolute excess $L^{-\gamma+o(1)}$ to have $\mathbb A h_B^2\le L^{-\gamma+o(1)}$ and
$$
 N\ \ge\ C_2 A\, (M L^\gamma/\theta)^{1/4}                          \tag{5}
$$
with a sufficiently large absolute constant. Take $L\to\infty$ first at each large cutoff and then refine. The uniform energy edge in physical units is then at least $\gamma/C_*$ in the limiting norm test, by retaining just the largest eigenvalue in the heat. For [GA30.5](activation30.md#limits-and-discrimination), fixed small $\epsilon$ is enough and the weaker log test keeps the matching, locality and vacuum qualifications. A proof on a rare set pays its probability only through the fourth root in (5). No estimate of $h_B$ at the required scales is assumed to be available.

### What the replication pays for

At fixed displays the unlisted spatial end rows can be integrated with their true stationary factors. All $N^M$ assignments have equal prior probabilities and their original conditional weights. This is a tensor contraction, **not** $N^M$ independent samples. With all internal links listed the posterior on complete assignment rows is Markov in time, after summing the temporal labels within each crossing. A bound on maximal correlation of the first and last internal rows also suffices in (3) by conditional independence through these separators when $b\ge3$. Using orbit averages at the physical endpoints is essential. Extra hidden choices must be integrated before computing the conditional square.

For a $[0,1]$ statistic of a display, estimating its mean on $E'$ by rejection with independent $Q$ lists uses at most $\lceil1/(4\eta^2\xi)\rceil$ **accepted** lists for additive tolerance $\eta$, failure probability $\xi$, by Chebyshev. Expected trials equal this count divided by $Q(E')$, assuming membership and the statistic are exactly evaluable. No polynomial algorithm for membership, rare marginals, the full tensor sum or unbounded heat follows. To estimate a squared bounded conditional mean one needs conditionally independent samples for its two factors with the very same $B$.

## 4. Sharp scale for the unconditioned lists and limits of the inference

List every link and let $s,b$ vary with $M\to\infty$. At fixed sufficiently large $\beta$, or with $\beta\to\infty$, $N=o(M^{1/4})$ permits a test distinguishing the planted lists from independent Haar with probability tending to one. This tests **list indistinguishability**, not (3) for specific displays.

Here are the details for the stationary cylinder. Write $F_p=\operatorname{Tr}U_p/2$. On one spatial row use $F=\exp\{\beta\sum_{p\ {\rm spatial}}(1-F_p)\}$. If $T$ is the transfer before Perron division and $\psi$ the unit Perron vector of eigenvalue $\lambda$, then $D=F^{1/2}TF^{1/2}$ has kernel bounded by one, since only the temporal costs remain. Positivity of $T$ gives $D\succeq \lambda|F^{1/2}\psi\rangle\langle F^{1/2}\psi|$. Thus
$$
 E \prod_{i=0}^b F(X_i)
   =\lambda^{-b}\langle F^{1/2}\psi,D^b F^{1/2}\psi\rangle
   \le \lambda^{-(b+1)},\qquad
 -\log\lambda\le C s^3\log(2+\beta).
$$
For the last bound use the normalized indicator of all spatial links in a ball of radius $(1+\beta)^{-1/2}$ about one as a trial vector, restricting the temporal links to that ball too. If working on the physical space, take the Rayleigh quotient on the full row space first. The kernel integrates the time links and kills the noninvariant complement. Each plaquette costs at most a constant and each Haar ball loses at most $C\log(2+\beta)$ in the logarithm. Hence with error at most $\exp[-c\beta(b+1)s^3]$ at sufficiently large $\beta$, the $3(b+1)s^3$ indicated spatial faces have mean $F_p>1/2$.

Partition the indicated faces into a bounded number of classes of edge-disjoint faces. For each face take the half trace of the product of the four **entry means** (or adjoint means) around it, using the quaternion representation. This is the uniform average over all $N^4$ slots. Conditional on the planted path its expectation is $N^{-4} F_p$ and its variance at most $C N^{-4}$, since each mean has second moment $1/N$ even at a fixed planted value. Under the null the expectation is zero with the same bound. Within each class the terms are conditionally independent. Their total over all classes has conditional variance at most $C M/N^4$ by Cauchy. Thresholding the total at one quarter of the number of faces times $N^{-4}$ makes both errors vanish when $N=o(M^{1/4})$ and $M\to\infty$. No empirical information enters.

With $N$ above (5) this calculation instead gives almost independent displays even for an arbitrarily soft mode compatible with the one-link bounds and gauge symmetry. If $q\to1$, (3) forbids a fixed conditional loss on any of the indicated sets, however small the overlap with a chosen packet. A hidden sign of energy $L^{-2}$ in physical units, unaltered by the displays, is a concrete control. It passes through both sides of (3) and violates the absolute target in (4). Independent soft oscillators as in GA30 violate the log target too. Conversely a separate stationary sign of fixed physical energy $\mu>0$ contributes only $e^{-2\mu b/m}$ to the excess for that factor. Tensor products multiply **full** heats. These controls are not SU(2) constructions.

Keep the selected posterior test and try to prove a loss in the finite internal label model at (5), starting with the interaction remaining after summing temporal labels. Retire the idea that the mere obscuring of the path forces this loss. No nontrivial physical calibration, continuum identification or vacuum theorem is obtained here. See [finite diagnostics](lists214.py). Independent and formal verification remain open.
