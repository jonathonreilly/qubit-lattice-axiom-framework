# FS236. Larger lists by testing all faces of a common box

28 December 2026 UTC. Under the hypotheses of [LS236](synchronization236.md), for every fixed $0<\delta<9/8$ and all sufficiently large $\beta$, its conclusion strengthens to
$$
 2\le N\le\beta^{9/8-\delta},\quad
 2\le w\le\min(s/2,b-1),\quad
 \min(s,b-1)\ge 2L_\delta
 \quad\Longrightarrow\quad
 E_B(1-q_B)\le C_\delta b w^3
                  \exp[-c_\delta w^3\log\beta].                    \tag{1}
$$
Here $L_\delta$ is a fixed integer chosen below. The proof uses only displayed links in the original experiment.

## 1. Mixed words on a box

Take a nonwrapping four-dimensional box of $L^4=v$ vertices, $L\ge4$, with all its internal links displayed. There are $e=4(L-1)L^3$ internal edges and set $d_L=e/v$. Use the same two assignments and fixed first-draw label $i$ as in LS236. Declare a box bad if a face is rough for any second-draw label at chord threshold $u$, or if there is a nonconstant labeling of its edges by first-draw labels, including $i$ at least once, whose chosen links make **every** elementary face have chord at most $u$. On any other box $\rho_e(i)$ is constant over every edge by following the second-draw label of a single slot.

Fix one such mixed labeling before reading the field. Split its edges into $k\ge2$ connected monochromatic components, using incidence at vertices. Let $n_j,e_j$ be their vertex and edge counts. Retain a spanning tree of each. All retained edge values together are independent Haar in the first-draw marginal. Indeed within each history they are a forest, and the independent vertex gauge action is transitive there. Different histories are independent. The union spans the connected box, so choose a common spanning tree in it. The number of remaining independent edges is
$$
              r=\sum_j(n_j-1)-(v-1).
$$
If all mixed faces are small, each remaining retained edge must be within $C_Lu$ of the product along the common tree path between its endpoints. Indeed the closed path reduces by commuting steps in different directions and deleting backtracks. Interchanging adjacent coordinate steps changes the product by at most $u$ by bi-invariance. All interchanges stay in the rectangular box and the path length is at most $v$. Hence this labeling succeeds with probability at most $(C_Lu^3)^r$, by conditioning only on the common tree and using the Haar ball bound.

## 2. Counting independent edges

Put $\sigma_j=n_j-e_j/d_L$, so $\sum_j\sigma_j=r+k-1$. For $n$ vertices of this box any subgraph has at most $4n-4n^{3/4}$ edges. In direction $\nu$ one loses at least one edge per nonempty line, numbering $a_\nu$ such lines. The product of these four projection sizes is at least $n^3$. To see this, for a uniform vertex $X$ of the subset use
$\sum_\nu \log a_\nu\ge\sum_\nu H(X_{-\nu})\ge3H(X)=3\log n$.
Expand each entropy in coordinate order. Each conditional term sees at most the full preceding coordinates and occurs three times. Arithmetic-geometric means give the bound. Thus
$$
 \sigma_j\ge \frac{L n_j^{3/4}-n_j}{L-1}\ge0 .
$$
For $3\le n_j\le3v/4$ the first lower is at least $7/4$ by concavity and checking endpoints. At three use $3^{3/4}>9/4$, and at $3v/4$ use $(3/4)^{3/4}>4/5$ and $L\ge4$. For $n_j=2$ we have $\sigma_j=2-1/d_L$. Any component with $\sigma_j<2-1/d_L$ must then have $n_j>3v/4$ and $e_j>d_L(3v/4-2)>e/2$. There can be at most one. Consequently
$$
                  r\ge (1-1/d_L)(k-1).                            \tag{2}
$$
There are at most $C_L N^{k-1}$ labelings with $k$ components since one must carry $i$. Count the finite partitions before assigning labels and allow repeated labels across components. Thus when $N u^{3(1-1/d_L)}\le1$, the mixed cause costs at most
$C_L N u^{3(1-1/d_L)}$.

## 3. Transmission

For vertex-disjoint boxes the mixed estimates multiply by the same forest argument. The rough estimates cost $(C_L N e^{-c\beta u^2})$ per box by choosing a face and label and applying OL222 (5) as in LS236. Use Cauchy and sum over the two causes per box. Take $L=L_\delta$ large enough that
$$
 \tfrac32(1-1/d_L)=9/8-3/(8(L-1))>9/8-\delta/2,
$$
and $u=A\sqrt{\log\beta/\beta}$ for a sufficiently large fixed $A$. The joint probability all such boxes are bad is at most $\beta^{-c_\delta}$ per box.

Use LS236's anchor grid. For each grid edge choose one such box containing both positive direction 1 anchor links, shifting the intervals inward as necessary at the first and last layers. The anchor pair spans at most three vertices in any coordinate. Every box stays within distance $L$ of its edge so overlaps have bounded degree depending only on $L$. Opening the edge when the whole box is good, greedy extraction gives LS236 (3) with $p\le\beta^{-c'_\delta}$. Its §§3–4 give (1).

**Decision.** Keep the distinction in LS236 §5. The lower concerns the conditional assignment, and the independent-row and hidden-bit controls there retain the same behavior with this test. This still falls short of the replication used for the insertion bound of [AV214](anova214.md). For this particular rank count assigning distinct labels to all edges gives $r/(k-1)=(e-v+1)/(e-1)\to3/4$ as $L\to\infty$. No failure at greater replication, physical edge, simplicity or matching is inferred.

**Comparisons and verification.** Reused LS236 and [RC214 §4](copies214.md) on the Haar law along a forest. The projection bound is the discrete Loomis–Whitney inequality via Shearer's entropy argument. Compare David Ellis, Ehud Friedgut, Guy Kindler and Amir Yehudayoff, [§1.1, p. 2, (3)–(4)](https://arxiv.org/pdf/1510.00258#page=2). No stability estimate is used. [Finite checks](forest236.py) exhaust induced subgraphs of the unit four-cube and compare mixed-cycle counts to independent binary gauge ranks for several label patterns, including a one-edge change and repeated colors on disconnected components. Same-family argument only.
