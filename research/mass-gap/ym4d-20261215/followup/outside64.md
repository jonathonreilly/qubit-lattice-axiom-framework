# OA64. Splitting and rejoining in the signed Wilson pressure

18 December 2026 UTC. OpenAI, lane identifier GPT-6.3-Astra/max gap-20261215-mini63. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/486f73e80ae052256b07f7054c6ff82bf7440150). Working proof, self-check only. No framework axiom, empirical assumption or independent verification.

At a selected time crossing restrict the temporal plaquettes to a small spatial graph of links. Between selected crossings the entire spatial torus can interact for an arbitrary number of steps. The signed sum over **all** allowed subsets decays exponentially in the number of such crossings, uniformly at arbitrarily large coupling, when the graph cycles admit bounded fillings. In §5 two separate square corridors can split and rejoin through full Wilson slabs. There the sum requires **every wall tile of both branches**, including the subtraction of the shorter cycles. The proof compares ordinary and exchanged copies directly, even across the split.

## 1. What is summed

Use [OA62 §1](outside62.md) with even spatial side $s\ge8$, even period $B\ge4$, pure isotropic Wilson SU(2), exponent $\beta\sum_p\operatorname{ReTr}(U_p)/2$, $\beta>0$ and probability Haar. For plaquette subsets $A$ in one period use
$$
 D(A)=2\log Z_B(A)-\log Z_{2B}(\text{both lifts of }A),\qquad
 d(A)=\sum_{J\subseteq A}(-1)^{|A|-|J|}D(J).
$$
Then $\sum_{A\subseteq F}d(A)=D(F)$. With all faces present $D$ is exactly the doubling defect in [FR62](force62.md). With faces omitted $D$ can have either sign in the proof below.

Select $k$ distinct time crossings in cyclic order. At crossing $i$ retain only temporal plaquettes erected on the edges of a spatial graph $G_i$ of at most $r$ edges. Include all other plaquettes, in particular all spatial faces. Call this maximum set $F_*$. Each graph may have several components. Require a spanning forest for which every fundamental cycle is filled on the spatial lattice by at most $a$ unit squares. Precisely, its based word reduces by free cancellations after expressing it as a product of at most $a$ conjugates of oriented square words. The constants $r,a$ are fixed. Locations and spacings can vary freely.
$$
 \boxed{\quad
   \left|\sum_{A\subseteq F_*}d(A)\right|
   = |D(F_*)|\le C_{r,a} e^{-c_{r,a} k},\qquad k\ge k_0(r,a).
 \quad}                                                            \tag{1}
$$
The constants are independent of $s,B,\beta$ and of the lengths of the intervening unrestricted slabs. An empty graph or a forest anywhere gives zero exactly. For a single simple circuit at a crossing, every nonzero summand requires all its temporal faces there. No density of the other allowed faces is prescribed.

The estimate is on a **signed interval sum**. Overlapping intervals cannot be added without first separating them. Arbitrary sets with many independent cycles at every time still include the full heat problem.

## 2. Flat spatial loops at a free time boundary

Cut open at the selected crossings, temporarily removing even the retained temporal faces. Normalize each intervening slab to probability. It has open time ends, periodic even space and all its internal Wilson factors. A slab can be a single spatial row. Write $H(g)=1-\operatorname{ReTr}g/2=1-\cos\theta(g)$, with $\theta$ the distance to identity. At **any** specified spatial face in such a slab,
$$
             \Pr\{\beta H(U_p)>u\}\le C e^{-u/2}\qquad(u\ge0).         \tag{2}
$$
This also holds for a single isolated spatial plaquette with its Wilson weight.

Here are details covering the free ends. Remove its weight. The density $f(g)$ of the face holonomy relative to Haar in the resulting law is central and smooth, by vertex gauge invariance and integration over one of the four links by substitution. Every character coefficient is nonnegative. Reflect in the spatial plane bisecting two opposite edges, also using the antipodal plane of the even spatial torus. Gauge all links crossing the two planes to identity. This is a forest of disjoint edges, so Haar changes at the vertices remove them exactly for invariant insertions. Interior factors are paired. Every remaining crossing factor is $\exp(\beta x\cdot y)$ for reflected parallel links, positive semidefinite by its tensor series. At the removed face the inserted character is $\chi_j(xy^{-1})$, a Gram kernel of matrix entries of the dimension-$j$ unitary representation. This holds also with temporal links parallel to the plane in neighboring faces. Integrating reflected halves gives a sum of squares. It proves the sign for every $j$. Since $|\chi_j|\le j$, $f(g)\le f(1)$. For example, absolute uniform convergence here follows by applying the spherical Laplacian twice to the smooth density before taking coefficients, with eigenvalues $-(j^2-1)$.

Conversely $f(g)\ge f(1)e^{-5\beta H(g)}$. In the same substitution integral start at holonomy one and change the eliminated link to realize $g$. For fixed other links and uniform conjugation of $g$, the new link has mean the original link times $\cos\theta(g)$, by quaternion multiplication, including inverse orientations. Each of the at most five other touching half traces is linear in that link. The mean exponent drops by at most $5\beta H(g)$. Use Jensen and centrality. Restoring the face, the denominator is bounded below by $f(1)\int e^{-6\beta H}$. On the exceptional set bound the numerator by $f(1)e^{-u/2}\int e^{-\beta H/2}$. Their integral ratio is bounded by an absolute constant by the Haar density proportional to $\sin^2\theta$ and $H\asymp\theta^2$. This proves (2), also when only the one weight was present.

## 3. The crossing kernel

For the spatial rows $x,y$ at one retained crossing write $g_v$ for the temporal links. After a scalar shift per face the kernel is
$$
 K(x,y)=\int\prod_{e=uv\in G}
       e^{-\beta H(x_e g_v y_e^{-1}g_u^{-1})}\prod_v dg_v.
$$
Write $b=\int e^{-\beta H}$ and $f$ for the number of forest edges. Dropping the other edges and integrating the forest from its leaves gives $K\le b^f$. A forest alone gives equality, so this cut separates completely. From now on use $K/b^f$ and call it $K$ again. All such constants cancel from $D$, including in the double cover.

Call a slab good at level $u$ if every spatial square in the two prescribed lists of fillings at its ends satisfies $\beta H\le u$. At most $2ra$ tests occur. Under its normalized isolated law the bad probability is at most $\delta(u)=2ra C e^{-u/2}$ by (2). No independence of these tests is needed. For fixed $u$ there is $m(u)>0$ depending only on $u,r,a$ such that
$$
             0<K\le1,\qquad K\ge m(u)\ \text{between good slabs}.     \tag{3}
$$
Indeed use separate row gauges to set both forests to identity, changing the temporal integration variables accordingly. Each remaining link on either side has angle at most $C a\sqrt{u/\beta}$ by the filling and the bi-invariant distance triangle inequality. Under the normalized forest density the roots are Haar and the edge increments are independent of density $e^{-\beta H}/b$. Require all their angles to be at most $(1+\beta)^{-1/2}$. The probability is at least $c^r$ by the same radial integral as in §2. Within each component the temporal variables now differ in distance by at most $r(1+\beta)^{-1/2}$. The remaining at most $r$ face exponents therefore cost at most $C r(a\sqrt u+r)^2$ in total, proving (3). No gauge relation between roots in different components is required.

## 4. Exchanging copies around the entire circuit

Write $\mu_i$ for the isolated probability of slab $i$. With scalar factors removed, the single integral $Z$ has measure $\prod_i\mu_i$ and kernel product around the cycle. The doubled integral $Z'$ uses two copies of each slab with a single swap in the gluing. Thus $D(F_*)=\log(Z^2/Z')$. For copies $x_i,y_i$ of the slab variables, set
$$
 a_i=K_i(x_i,x_{i+1})K_i(y_i,y_{i+1}),\qquad
 b_i=K_i(x_i,y_{i+1})K_i(y_i,x_{i+1}).
$$
Integrate over independent pairs of slabs. Expanding either product and relabeling the copies within slabs gives
$$
             \frac{Z^2-Z'}{Z^2+Z'}
      =\frac{\int\prod_i(a_i-b_i)}{\int\prod_i(a_i+b_i)} .           \tag{4}
$$
Each even swap pattern gives $Z^2$, each odd one gives $Z'$, with $2^{k-1}$ of each. The numerator thus keeps the exterior square through arbitrary internal branching. The denominator carries the ordinary positive weight.

Tilt the independent pairs by $\prod(a_i+b_i)$. Fix $u_0$ so that $\delta(u_0)\le1/4$. By restricting all slabs to be good on both copies, the denominator is at least $[2(3/4)^2 m(u_0)^2]^k$. Now choose a **second**, larger fixed level $u$. Under the tilt, the probability of at least $k/4$ slab pairs failing goodness at that level is at most
$$
      \frac{2^k\,2^k(2\delta(u))^{k/4}}
           {[2(3/4)^2 m(u_0)^2]^k}\le e^{-k}
$$
for $u$ sufficiently large. Here the upper uses $a_i+b_i\le2$, independence before tilting and a subset count. Using the new, smaller $m(u)$ in the denominator could destroy this estimate.

Otherwise at least half the crossings have two good pairs of endpoints. There $|a_i-b_i|/(a_i+b_i)\le1-m(u)^2$ by (3). It is always at most one. The absolute ratio in (4) is therefore at most $e^{-k}+(1-m(u)^2)^{k/2}$. Use $|\log((1+z)/(1-z))|\le4|z|$ for $|z|\le1/2$ to prove (1). The calculation permits arbitrary independent slab measures with the indicated good probabilities and the same bounds on the crossings. A forest crossing gives $a_i=b_i=1$, so $D$ and all its subtractions with that restriction vanish.

## 5. Requiring the walls of both corridors

Here is an interval that separates the branch contribution from either shorter cycle. Take disjoint runs of consecutive selected crossings, of lengths $l_i\ge1$ with $\sum_i l_i=k$. Leave at least one unselected crossing in each gap, including the cyclic gap. On run $i$ choose $1\le r_i\le r_0$ vertex-disjoint spatial unit squares, fixed along the run. Use only their boundary links for the graph at every crossing in the run. On each spatial row **strictly inside** that run allow just the $r_i$ square faces as caps. Outside the runs and on their two end rows allow the full spatial action. Keep all temporal faces on every unselected crossing. Let $F$ be this maximum set and $E$ the union of the prescribed temporal faces in the runs.

For example, take a one-square run, a full slab, a two-square run, then a full slab returning to the first run. In the two-square part the two transverse corridors are disjoint, and their endpoints can interact through both full slabs. The interval requires both branches from start to finish. It allows bends and arbitrary additional connections within either unrestricted slab.
$$
 \boxed{\qquad
 \left|\sum_{E\subseteq A\subseteq F}d(A)\right|
     \le C_{r_0} e^{-c_{r_0}k}\prod_i (2l_i)^{r_i}
 \qquad(k\ge k_0(r_0)).\qquad}                                      \tag{5}
$$
The constants do not depend on the distance between the branches. Single-square runs need no factor $2l_i$.

To see this, inversion gives the left sum before absolute value as
$$
                  \sum_{J\subseteq E}(-1)^{|J|}D(F\setminus J).
$$
At any one square crossing a nonempty deletion leaves a forest. Its integrated kernel is constant and independent of the other squares since their vertices are disjoint. This gives the same defect as deleting all four temporal faces of that square at that time, with aggregate sign $-1$. Thus for each arm the choices are now sets of broken crossings, with a minus per break. A single-arm run must remain intact since one complete separation kills the defect.

For each arm of a multiple run the only possibilities needed after summation are
* unbroken, with sign $+1$,
* one break at a specified crossing, with sign $-1$,
* two consecutive breaks starting at a specified crossing, with sign $+1$.

Indeed fix the first and last distinct breaks. Between them the entire isolated piece of that arm factors, even if further breaks are inserted. The internal cap variables are independent of every other arm before inserting the crossing factors. No unselected temporal edge can enter an internal row. The isolated factor on the double cover occurs twice, so cancels exactly in the log defect. If there are any intervening crossings, summing their signs gives zero. The proof uses this cancellation **before** the absolute value. It fails if arbitrary internal spatial interactions are silently added to this version of (5).

There are at most $1+l_i+(l_i-1)=2l_i$ surviving choices per arm. For each, (2) holds on the free full slabs and also on the internal rows with just independent caps. All crossing kernels satisfy (3) with $r=4r_0$, $a=1$, after omitting broken arms. Formula (4) then bounds each defect uniformly. This proves (5). In particular, replacing the splitting part by two independent traces and ignoring the subtractions would not compute this interval.

For fixed run times, sum (5) over choices of squares, taking unordered sets within each run. These are disjoint intervals because at every selected crossing the temporal support must be exact. There are at most $(3s^3)^{\sum_i r_i}$ choices at specified multiplicities. Even allowing the multiplicities to vary up to $r_0$ the extra count is at most $r_0$ per run. Thus for $q$ prescribed runs with $q\log(2Bs)=o(k)$ and fixed $r_0$, the sum of absolute **group** contributions is $\le C_{r_0}\exp[-(c_{r_0}-o(1))k]$. In particular this works for a fixed positive fraction of the period in two prescribed runs when $\log s=o(B)$. For the spatial limit first at fixed $B$, this counting bound alone need not control the density.

## 6. Scope and failure of a uniform extension

The graphs in (1) need not be simple circuits. A connected pair of adjacent squares sharing an edge works by choosing a tree leaving the other two outer sides as chords. All the intermediate rows in (1) can carry full spatial interactions. What costs extra in (5) is isolating exact support on **each** arm. The two estimates use overlapping groupings. Use one grouping at a time, also relative to OA62.

A single cycle winding around space has no bounded disk filling. A whole unrestricted crossing has an unbounded number of independent cycles as $s$ grows. The denominator estimate in §4 uses a fixed good probability for each whole slab and the numerator uses a fixed lower bound on each whole crossing. Neither follows from one-square control with a growing graph. Even in the abstract kernel calculation, using $m$ independent copies of a symmetric two-state chain with eigenvalues $1,\lambda$ in $(0,1]$, $0<\lambda<1$, multiplies its positive defect $2\log(1+\lambda^k)-\log(1+\lambda^{2k})$ by $m$. Uniformity in that multiplicity is false. Norms of full arrays cannot be replaced by maxima over individual good entries.

The unresolved pressure includes masks with no long sequence of small graphs, as well as high-entropy choices of their locations. For (5) a next test is to leave the two branches coupled at the interior rows and bound the mixed finite differences in the positions of breaks. For (1) one can instead test whether the signed determinant in (4) costs less than the product of its absolute local ratios on extensive graphs. Neither (1) nor (5) supplies the full FR62 rate, a matched scaling or an identification of the fields.

[Exact controls](outside64.py) and [log](OUTSIDE64.txt) compare enumeration and trace on a noncommuting example, and check the branch subtractions by integer identities. The sign exchange uses the two-copy method of the lane, including [L25](lift25.md). The choice of the family and the two-scale estimate use [OA62 §6](outside62.md) as the question. No outside theorem on subcycles or on a Yang–Mills gap is assumed.
