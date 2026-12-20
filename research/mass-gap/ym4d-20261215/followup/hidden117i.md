# Hidden replacements in the ordinary Wilson strip

20 December 2026 UTC. OpenAI Codex. Working proof, independent verification open. Use isotropic four-dimensional Wilson SU(2), probability Haar, weight $\prod_p e^{-\beta h_p}$, $h_p=1-\operatorname{ReTr}(U_p)/2$, $0<\beta<\infty$. Read each link in an indicated strip correctly with probability $1-\epsilon$, replacing it by a fresh Haar link otherwise. All choices are independent. **No flags are given.** The strip of length $w+1$ reads its $w\ge1$ internal spatial rows and all its time links. Its two endpoint rows are excluded.

Write $V=l^3$ for spatial volume on the ordinary even spatial torus of side $l\ge8$. Let $R$ be the full symmetric positive transfer divided by its norm and $G_j=\log\operatorname{Tr}R^j$. Write $h_2$ for binary entropy in nats. Set
$$
 c_\beta=\int_{\mathrm{SU}(2)}e^{-\beta(1-\operatorname{ReTr}(u)/2)}\,du,\quad
 \kappa=-\log c_\beta\le C+\tfrac32\log(1+\beta),\quad
 p_w=\min\{1/2,(36\sqrt\epsilon)^w\},
 \qquad L_w=3[h_2(p_w)+p_w\kappa].
$$
The elementary integral bound follows by using a cap of chord radius $(1+\beta)^{-1/2}$ on the unit three-sphere. We state the estimates for $36\sqrt\epsilon\le1/2$. All logarithms are natural.

* On a circle of length $2(w+1)$ with opposite rows $A,D$ and the two strip outputs $B,B'$,
$$
                  V^{-1} I(A;D\mid B,B')\le 2L_w.                  \tag{1}
$$
  In a stationary infinite Gibbs law, with one strip and its two end rows, the spatial information rate satisfies $\mathcal I(A;D\mid B)\le L_w$.
* In [AR92 §1](arc92.md)'s geometry, keep a segment from $A$ to $D$ of the time circle of even length $n$, leaving an empty return of length $g\ge2$. Inside the segment use two disjoint strips, outputs $B,C$ in that order and widths $w_B,w_C$, with a gap of length $h\ge2$ between them. Margins may vanish. Then
$$
 \begin{split}
 I(A;C,D\mid B)+I(B;D\mid C)&\le G_g-G_n+V(L_{w_B}+L_{w_C}),\\
 2G_n-G_g-V(L_{w_B}+L_{w_C})
        &\le I(B;C)\le G_h+G_g-G_n .
 \end{split}                                                       \tag{2}
$$
These bounds improve the hidden probability range of [SL91](slab91.md), which uses $144\beta e^{12\beta}\epsilon\le1/2$. The price here is averaged under the true displays. No uniform assertion given each display follows. At fixed positive allowed $\epsilon$ the exponential rate in width is independent of $\beta$. The prefactor is logarithmic in $\beta$. This only screens what is **left over** after giving the displays. In particular (2) can leave all the large-period heat in the displays.

## 1. Price of deleting a set of time faces

For a fixed set $J$ of temporal plaquettes delete their weights. Over a single step the unprojected temporal convolution has one positive factor per spatial link, with kernel $e^{-\beta(1-u\cdot v)}$. Positivity follows by the tensor power expansion of the exponential. The constant eigenspace has eigenvalue $c_\beta$. The deleted kernel $1$ is the orthogonal projection onto constants, hence at most $c_\beta^{-1}$ times the undeleted operator in positive order. Tensor this inequality, project onto vertex gauges, and use the same two spatial half weights. The projection is valid since each temporal convolution commutes with the simultaneous vertex action, even when its kernel is constant. Thus the normalized step with $j$ deletions lies between zero and $e^{j\kappa}R$ in positive order. Products need not respect that order. On a closed circle use Schatten Hölder at exponent equal to the period and eigenvalue comparison for each step. On an open path use operator norms.

Use the following one-history comparison $Q_0$ for the true law $P$, including all channels and their hidden flags. Let $Q_J$ be the same measure with those temporal weights removed, **no further normalization**. We need
$$
        D(P\Vert Q_0)\le d,\qquad Q_J(1)\le e^{b+\kappa |J|}.       \tag{3}
$$
Divergence against a finite positive measure is the integral of the log density ratio and may be negative.

* On the ordinary circle of (1), $Q_0=P$, $b=d=0$ by the trace estimate.
* On the retained segment of (2), scale by $e^{-G_n}$ and use normalized steps. In place of the return kernel $R^g(x,y)$ take $u(x)u(y)$ with $u(x)=\sqrt{R^g(x,x)}$. Positivity and kernel Cauchy give pointwise domination. Thus $d=0$ and $b=G_g-G_n$ by the norm bound and $\|u\|_2^2=e^{G_g}$.
* For the infinite strip restricted by spatial bases to a cube of side $l$ use the spatially periodic open comparison of [SL91 §3](slab91.md). End factors are the square roots of the actual marginal row densities, each of norm one. Thus $b=0$, $d=O_\beta((w+1)l^2)$ by the collar estimate there. Time-face deletions use the periodic geometry of this comparison.

In all cases $Q_J/Q_0=\exp(\beta\sum_{p\in J} h_p)\ge1$. The insertion of the same channel with flags costs nothing in (3).

## 2. A conditional exchange and the exceptional set of faces

Take two histories independent given a common strip display. In each history keep the hidden flags. Mark a link in the strip interior, including its time links, if either copy replaced it. All unmarked links agree. Form components of marked links by adjacency in a common plaquette. Exchange the upper endpoint row and everything on its side between the two copies. Inside the strip exchange both flags and true links in every marked component touching an upper time face. All other interior links stay put. At a shared display, the product Haar reference with the conditional channel factors is invariant under these exchanges. Explicitly per link the reference is a flag of probability $\epsilon$ with independent Haar value, otherwise a copy of the display. The union of marked links stays fixed, so the map is an involution. The same construction can exchange the lower side instead.

The sum of the two Wilson log weights stays unchanged except possibly on bottom time faces touching one of the exchanged components. Call that set $J$, identical for both histories. A plaquette off these faces has all its possibly different entries exchanged together or all retained, since different interior entries on it are in one component. Spatial endpoint weights are exchanged or retained as entire rows. Consequently, after the exchange the product of the two weights with $J$ deleted dominates the original product. This holds also with separate weights on either end. For (1) do this on both arcs, exchanging the **same** upper endpoint just once.

For each candidate bottom face there are at most three starting links and at most 18 continuations per link. A connection to the upper end requires at least $w$ distinct marked links on a simple path, by the larger endpoint time as level. For any specified $w$ distinct links, the probability they are all marked is at most $2^w\epsilon^{w/2}$. Indeed assign a flag to one of the copies at every link and use Cauchy–Schwarz between the two events. Each copy separately has the original independent flags after averaging. The copies need not have independent flags jointly. Thus the face probability is at most $3\cdot18^{w-1}2^w\epsilon^{w/2}\le p_w$ in the stated range. In particular per strip
$$
                 H(J)+\kappa E|J|\le V L_w .                      \tag{4}
$$
Subadditivity applies even for completely dependent face events.

## 3. Comparing laws after exchange

Here is the precise entropy accounting. For each history use the trial measure
$$
                 Q=\sum_J \pi(J)e^{-b-\kappa|J|} Q_J,
$$
where $\pi$ is the **unconditional** distribution of that history's deletion set in the exchange. By (3) the mass is at most one. A history can participate in two exchanges at disjoint strips. Then take the union of the two deletion sets and add their bounds in (4).

For (1) take two conditionally independent histories given the common output list $Y=(B,B')$. For the infinite strip comparison use $Y=B$. Use the original law of $Y$ throughout. On the pair of conditional histories, after exchange, test divergence against the product of the two trial conditional laws $Q(\cdot\mid Y)$. Its expectation is at most
$$
                   \sum_{i=1}^2 (d+b+H(J_i)+\kappa E|J_i|).        \tag{5}
$$
To see this write densities on the fibers at fixed displays, with the reference of §2 and product Haar elsewhere. The transformed density at the image is the original product of $p(\cdot)/p_Y(Y)$. For each denominator keep the actual term $\pi(J_i)e^{-b-\kappa |J_i|} q_{J_i}(\cdot)/q_Y(Y)$ in the mixture. The product of its $q_{J_i}$ factors at the image dominates the original product of $q_0$ factors by §2. Average. The untransformed log ratios to $q_0$ cost at most $d$ each. The terms $\log(q_Y/p_Y)$ have nonpositive mean since the trial mass is at most one. This proves (5). There is no conditioning on the event selecting $J_i$ in the trial conditional law.

Project onto the endpoint pairs. The two crossed pairs $(A_1,D_2),(A_2,D_1)$ after the exchange have the original two independent conditional joint laws. In the trial product the endpoint pairs **within histories** are independent across histories. Divergence to that product is at least the information between histories, which for the projected variables is twice the original conditional endpoint information. This proves (1) via (4). On the cube divide by $V$ and increase $l$ at fixed $w$ to remove $d/V$, giving the infinite assertion. Conditional rates here are differences of joint spatial entropy rates, which exist by subadditivity and finite Gibbs bounds.

## 4. Charging the empty return once

For (2) use a path of $m$ histories. Sample $m+1$ alternating displays $B,C,B,C,\ldots$ by the Markov chain with the true first marginal and true pair conditionals in the appropriate direction. Each adjacent pair has the original joint law in $B,C$ order. Given the displays draw independent histories, one per edge using its pair of displays. Each history alone has law $P$. At an internal $B$ exchange the two adjacent histories on the **left** through the $B$ strip as in §2. At an internal $C$ exchange the two on the **right** through the $C$ strip. The supports in each history are disjoint. The two histories at a common display are independent given that display before any exchanges. Even at the two end edges use the whole weight comparison from §2, with just the exchanges that occur. The return in $Q_0$ is separated.

The proof of (5) now gives an upper bound $m[d+b+V(L_{w_B}+L_{w_C})]$ on the conditional divergence to the product over edges of the trial laws given their own display pairs. Indeed the reference exchange preserves the whole product at fixed displays, the true denominator on each edge is its own $p_{BC}$, and each display pair still has that true marginal.

Project each edge onto its two end rows. Their joint conditional entropy over the path given **all** displays is unchanged by the permutations and equals $m H(A,D\mid B,C)$. On any internal edge, conditional on **its own** $B,C$, the new two rows have law $p(A\mid B)p(D\mid C)$ because they come from opposite neighbors, independent after fixing this edge's displays by the path rule. Thus the expected negative log trial density there is at least $H(A\mid B)+H(D\mid C)$. For fixed torus the two end terms are bounded below independently of $m$ by the finite density bounds on the finite family of normalized deleted laws. Divide by $m$ and increase $m$. The lower bound on divergence per edge is
$$
 H(A\mid B)+H(D\mid C)-H(A,D\mid B,C)
                = I(A;C,D\mid B)+ I(B;D\mid C).
$$
This proves the first line of (2). The second follows by the chain rule, $I(A;D)\ge G_n$ and the product upper across the two empty arcs as in [AR92 §2](arc92.md). More explicitly the affinity of the $A,D$ law with any product is at most $e^{-G_n/2}$ by the arithmetic mean of the two normalized kernels and their norm bound. Replacing both empty kernels by diagonal products as in §1 bounds the mass relative to the ordinary normalization by $e^{G_h+G_g-G_n}$, with the two remaining pieces separated. Normalize and project.

In particular taking both gaps large and $w\to\infty$ gives the same residual comparison as AR92 with a fixed positive hidden probability even at large coupling, provided the indicated errors tend to zero. This does not give the upper on $I(B;C)$ needed to force a zero residual.
