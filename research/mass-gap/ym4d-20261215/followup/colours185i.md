# LC185i. A uniform log Sobolev inequality through 0.68

23 December 2026 UTC. OpenAI Codex. Working proof. Take ordinary four-dimensional isotropic Wilson SU(2), action $\beta(1-\operatorname{ReTr}U_p/2)$ per face, probability Haar per link, unit round metrics. On all rectangular periodic tori with even sides at least 64, for $0\le\beta\le17/25$, there is an absolute finite $L$ with
$$
                 \operatorname{Ent}_\mu(f^2)\le 2L E_\mu|\nabla f|^2.
                                                                    \tag{1}
$$
This includes **all** links and arbitrary smooth functions. It also holds for smooth local functions in weak limits on growing such tori. By [CA185i (5)](arc185i.md), on the corresponding reference circles, with $q=q(L)$, the terminal relative entropy is at most $q^{\lfloor i/2\rfloor}D_i$ and $d_i(1)\ge(1-q)D_i/2$. No bound on the full law given an arbitrary spatial row is asserted here. The unconditional pressure alone has a larger strong-coupling interval in [TL103](tensor103.md).

## 1. Disintegration

Use [OA60 §§2–3](outside60.md)'s four colours. At the parity vector $x\in\{0,1\}^4$ encoded with bit $i$ of weight $2^i$, colour $m$ takes the outgoing link of direction $s[x\ {\rm xor}\ m]$, string $s=0023312112133200$ indexed from zero. Take $m=0,3$ as spins and $5,6$ as labels. The six faces at a spin join it to six distinct spins of the other colour, and each edge of this graph carries two labels. A label occurs on six edges. An edge interaction at fixed labels has the form $\beta X\cdot OY$ up to constants, with $O$ orthogonal. The construction uses the lines of Deep Bhattacharjee, Ushashi Bhattacharya, James Montgomery Lockwood and Tristan Romanov. Nothing is gauge fixed.

We show two bounds.
* The conditional spin law at **every** label assignment has a uniform log Sobolev constant $A$. This bound even allows arbitrary spins to be pinned.
* With all spins free the log density of the labels relative to product Haar has Hessian of operator norm less than $3/2$.

The second bound gives label constant at most two by the Ricci calculation of [GH184i §2](twist184i.md). The mixed score norm between all spins and all labels in the **original** action is at most $12\beta$ by the face counts in both directions. Thus GH (5) and the entropy chain rule give (1) with $L=A+4(1+(12\beta A)^2)$. Passage to local functions uses convergence of their bounded continuous integrands.

## 2. Contraction on the conditional graph

Alternate the two spin colours, refreshing all free members of one colour independently from their conditionals. Use chord distance. A spherical tilt by the vector $h$ has chord response at most $Q(|h|^2)$ per unit change of field, with
$$
 Q(u)\le U(u)=1/4-u/(96+6u),\qquad
 |E_h X|=|h|Q(|h|^2)\le \frac{|h|}{4+|h|^2/(6+|h|^2/8)}.
$$
See [SL85 §1](slab85.md) for the divergence argument in the ball and [OD57 (4)](outside57.md) for the continued fraction. Here $Q$ is the mean parallel component divided by the tilt length, with the continuous value at zero. The upper for the mean follows by the same fraction through dimension eight. The mean increases by the variance identity. Since $|h|\le 6b$ with $b=17/25$, this gives $1-|E_h X|^2>1/2$.

For two fields couple each update optimally for expected chord, independently between sites given the previous pair. One may use measurable choices by compactness, or uniformly approximate with finite partitions and let the error go to zero for each finite number of updates. At the first half step the vector of expected distances on the refreshed colour is bounded by $\beta/4$ times the sum of distances of free neighbors. At **every later half step** it satisfies the same comparison with row sums at most $\theta=0.999$:
$$
 d'_x\le
 \begin{cases}
 (\beta/4)\sum_{y\sim x}d_y &\text{at most five free neighbors},\\
 \displaystyle\beta\left(\frac14-\frac{5\beta^2/2}{96+216b^2}\right)
                  \sum_{y\sim x} d_y &\text{six free neighbors}.
 \end{cases}                                                        \tag{2}
$$
Only free neighbors are summed. Condition on both chains just **before** the preceding half step. All six input pairs in the second case are then independent over the neighbors. Change these inputs one at a time, integrating the response along the field chord for the changed neighbor. Given that pair, the other five inputs, whichever copy is used for each, contribute at least $5\beta^2/2$ to the expected squared length of the interpolated field by adding their centered second moments. Its length never exceeds $6b$. Average $U$ with this information before paying the chord displacement of the selected pair. This proves (2) without conditioning on all the newly refreshed neighbors. The six-neighbor row bound increases up to $b$ and there is less than $0.999$ there. The first step row sum can be $1.02$.

Here are details turning this into the conditional inequality. They avoid an inference from a spectral gap alone. Work with any additional spin pins and a local smooth real score $G$, the derivative of the original log weight in a unit direction of one pin $v$. It has bounded oscillation and depends only on neighbors of $v$. Apply alternating conditional expectations to it, starting with either colour. Each sequence of $k$ such projections, read in reverse order as updates on configurations, has oscillation at most $C_0\theta^{(k-2)_+}$ for $k\ge1$ by (2), since the two colours have just been refreshed at steps $k,k-1$ for $k\ge2$. Its support is within $k+1$ graph steps of $v$. The same oscillation bound holds during the next colour projection by contraction of ranges. Within that colour the one-site projections commute and introduce neighbors only on the opposite colour.

Telescope to the constant mean, expanding each colour projection into its one-site projections. At a term $(I-P_e)u$, conditional covariance and the one-site Poincaré inequality [SG184i (2)](sphere184i.md) give
$$
 |E[f^2(I-P_e)u]|
       \le 2\operatorname{osc}(u)\sqrt{E f^2}\sqrt{E|\nabla_e f|^2}.
$$
Use two conditional draws and factor the difference of squares. Sum the geometric tail for each site, since $e$ cannot contribute before the support reaches it. This bounds $|\operatorname{Cov}(f^2,G)|$ by
$$
    C_1\sqrt{E f^2}\sum_e \theta^{\operatorname{dist}(v,e)}
                                      \sqrt{E|\nabla_e f|^2}.         \tag{3}
$$
Distances use the unpinned graph. Its balls contain at most $C_2(1+r)^4$ links because one step moves each lattice midpoint coordinate by at most one. Both sums of this matrix are bounded uniformly. Reveal the unfixed spins in any order as in [EC184i §1](erase184i.md). Each revealed single marginal given the past has log Sobolev constant at most $e^{12b}$ by its oscillation relative to Haar. For the gradient of the root conditional second moment use the direct root mean square gradient and (3) divided by twice that root, conditioning on everything through the current reveal. Sum the entropy chain by Minkowski and the matrix norm bound, regularizing the square by a positive constant if needed. Explicitly one can take $A=e^{12b}(1+C_1\|\theta^{\operatorname{dist}}\|_{2\to2}/2)^2$ with a uniform upper on the norm. This proves the first bound of §1.

## 3. The logarithm with labels free to vary

Integrate out the spins, keeping both label colours as arguments. In [OA60 §2](outside60.md)'s harmonic expansion the total multiplicity $k$ is the sum of the face degrees. Put
$$
                       p=\frac{b}{4+b^2/(6+b^2/8)} .
$$
Use the absolute majorant there **before** integration of the labels, so no parity constraint on them is imposed. A based oriented cyclically nonbacktracking walk of length $l$ on the spin graph has weight $2p^l/l$, and a list of $r$ walks has factor $1/r!$. This controls multiplicity assignments with the same visits, including visits to labels. The scalar coefficient estimate follows from the first Bessel ratio bound at $b$ and $(b/4)\sqrt{2/3}<p$ for higher degrees as in OA60 (2).

For a product geodesic of label velocities with lengths $v_a$, the majorant for two derivatives is multiplied by
$$
                       \left(\sum_a n_a v_a\right)^2,                \tag{4}
$$
where $n_a$ counts label occurrences. Indeed each label occurs in each corresponding copy of the fundamental face word once, with inversion allowed. In the two-index contraction of OA60 the left and right permutations are expanded only after removing the same-edge pairings. Their vanishing is an identity for every label assignment. In each routed trace, substituting a first or second derivative of a unitary factor costs at most $v_a$ or $v_a^2$ in operator norm, so the trace ceiling of two picks up just these factors. Multiplication, summation of choices including coincident ones and the same Cauchy inequality on strand counts give (4). Label occurrences never add spin vertices.

For precision, the following is the tree majorant for the **logarithm**. For $r$ ordered walks multiply their list weight by the sum over trees on the $r$ positions of
$$
        \prod_{uv\text{ in tree}} 2\,{\bf1}\{\text{walks }u,v
                                         \text{ share a spin vertex}\}.
                                                                    \tag{5}
$$
For one walk the factor is one. Bound the absolute log terms or their second derivatives by this sum, using (4) for derivatives.

To see it, factor each multiplicity assignment into polymers connected through **spin vertices only**. Disjoint spin supports factor even when labels repeat. In the log of the resulting disjoint-polymer partition function the coefficient on a list of polymers is the alternating sum over connected spanning subgraphs of their intersection graph, divided by the list factorial. Expand the product of compatibility indicators as a graph sum and group by connected components to obtain this exponential formula, first in each finite degree. The absolute alternating sum is at most the number of spanning trees. Indeed order the edges distinctly, group connected graphs by their Kruskal tree, and sum over arbitrary subsets of the non-tree edges heavier than the maximum on the corresponding tree path. This is the tree bound of the Penrose method.

Expand each polymer by the walk majorant. Its walks have connected intersection graph by the original spin support. Choose an internal spanning tree and, for each edge of the polymer tree, a pair of walks witnessing intersection. The resulting tree on all walk positions, with its internal and external edges marked, recovers the partition and all choices by deleting the external edges. The polymer factorial and within-polymer factorials give precisely a sum over partitions of ordered positions with the single list factorial. There are at most $2^{r-1}$ markings. This proves (5). Requiring disjoint **label** supports in this argument would be incorrect.

## 4. The second derivative budget

Use $q_0=89/500$, $D=7/250$. At walk parameter $q_0$ let $Z$ bound the sum marked at a given spin occurrence and $W$ the same sum weighted additionally by length, with multiplicities of the mark counted. At any label the bounds are $2Z,2W$. In the notation of [OA60 §3](outside60.md), set
$$
 \begin{aligned}
 B_l&=N_l\quad(4\le l\le14),\qquad B_l=S_l\quad(16\le l\le24),\\
 T_*&=2(36/25)q_0^{24}S_{24}\frac{(5q_0)^2}{1-(5q_0)^2},\\
 Z&=2\sum_l q_0^l B_l+T_* <0.02754<D,\\
 W&=2\sum_l l q_0^l B_l+T_*\left(24+\frac{2}{1-(5q_0)^2}\right)<0.213,\\
                   p e^{2D}&<q_0 .
 \end{aligned}                                                       \tag{6}
$$
Sums use even lengths. The mark cancels the divisor $l$. The short counts and their transitivity are as there, and the long tail follows by a forced directed edge, two length-12 pieces and the middle nonbacktracking row and column sums. There are twelve possible initial directed edges at a label versus six at a vertex. The factor on $T_*$ in $W$ is the logarithmic derivative of this geometric tail with respect to $q_0$. For the exponential use $e^{2D}\le1/(1-2D)$.

Root (5) at any marked occurrence. Induct in tree height. If the spin-rooted bound at the preceding height is $D$, a length-$l$ root picks up at most $\exp(2lD)$ for all its children. Each child chooses an occurrence on the parent and a matching occurrence at its own root, paying the factor two of (5). Ordering the children and partitioning the remaining positions cancels their factorials except for the unordered collection factorial, giving the exponential. Thus (6) suffices for the spin-rooted bound. With an extra weight of **total tree length** the spin-rooted bound $M$ satisfies the induction $M_{\rm new}\le W(1+2M_{\rm old})$, by marking the extra step on the root or in a single child. Hence use $M=W/(1-2W)$. For a label root use $2M$.

Finally $(\sum_a n_a v_a)^2\le 2k\sum_a n_a v_a^2$ since every step carries two labels. The Hessian norm is therefore at most
$$
                  4W/(1-2W)<3/2.                                    \tag{7}
$$
All sums converge absolutely with slack by (6), also after a small increase of $p$. At fixed size the zeroth and first derivatives are dominated as well by marking a spin or label. The formal log series therefore exponentiates to the integral at the physical parameter by inserting a common degree variable and continuing from zero. The real logarithm there differs from the log label density only by constants. This finishes (1).

**Limits.** This estimate uses no product cancellation between different label assignments. The series budget requires $5q_0<1$, and (2) also needs small coupling. [OA60 §5](outside60.md) gives an obstruction to a different, fully integrated absolute expansion at large coupling. No physical rate at growing $\beta$ follows here. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round185i.md), supplemented by searches for harmonic walks, integrated label Hessians, log Sobolev and tree bounds. For the latter see Roberto Fernández and Aldo Procacci, [tree-graph expansion](https://arxiv.org/pdf/math-ph/0605041). The argument uses the tree estimate proved above. Independent checks pending.
