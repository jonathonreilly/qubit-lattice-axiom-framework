# SH137. Adjacent plaquettes after a pinned long Wilson loop

21 December 2026 UTC. Working proof on [FP136](prefix136.md), [CP110 §3](period110.md), [PF115 §2](prefix115.md), [HW114i §§1–4](window114i.md) and [RR114i §§1–3](rare114i.md). Ordinary four-dimensional isotropic pure SU(2) Wilson action, probability Haar, half trace, all temporal links and both spatial halves, transfer divided by its true top. No phase uniqueness or gap input. Independent checks open.

## 1. A larger part of the signed test

Keep the period, aspect, coupling and local size assumptions of FP136 §1. In particular $8\mid M$, $s$ is even, $M/m\to A_*>0$, $s/m\to D_*\in(0,\infty)$ and $\beta\log s=o(s^3)$, with $\beta\to\infty$. Let
$$
 R=\left\lfloor\frac{\beta^{1/8}}{\log(2\beta)}\right\rfloor,
 \qquad l=\max\{b,\lceil\log(2\beta)\rceil\}.
$$
Choose odd $b\ge1$ with $b=o(R)$, $0<\alpha<4$ and $a>0$. There is an FP136 order with the same initial unit cubes, three windings and $k\asymp_a s^3/(\beta\log s)$ contractible long closings, in which **any** $1\le H\le k$ selected long closings are followed by the following additional group $J$. Complete **every link** in a side-$b$ open spatial cube on each selected loop. This takes $H b^2(2b+3)$ unit-plaquette closings. The loop enters the cube, traverses a unit cube at its top and exits through the other half. All its raw tree values and the long closing are already pinned. One can first close all five missing links of every such unit cube, then extend each of them through the adjacent layers to the stated size. Keep them, every other preceding link and all earlier cube readings, even if the $H$ completions are interleaved. All later links can still close by squares. The physical law and test are those of [CB136 §§1,4](blind136.md), including its updated posterior on the relative flat sign. Then
$$
 \sum_{i\in J} E_A v_i
 \le C_\alpha H(l/R)^{2\alpha}+O_a(s^{-a}).                     \tag{1}
$$
The same bound holds with the sign displayed, and for the projected law of [NP137 §1](project137.md) using its own two forecasts. The variant at the end of §4 includes the adjacent $q=b+1$ layers directly below each cube, increasing the count to $H(4q^3-5q^2+1)$ at the same upper. These bounds concern the signed conditional forecasts themselves. They do not require fast bridge updates.

For example retain the FP136 example of $\lfloor R^{4-\epsilon}\rfloor$ initial unit cubes on [MP112 (3a)](match112.md)'s inputs. Take $0\le\rho<1$, $0<\epsilon<\min(1,8(1-\rho))$, $b$ the largest odd integer $\le R^\rho$, $\alpha=4-\epsilon/4$, $H=\lfloor R^{8(1-\rho)-\epsilon}\rfloor$. There is room since $\beta=o(m^{3/2+\eta})$ for every $\eta>0$ gives $R^{8-\epsilon}=o(k)$ by choosing $\eta$ sufficiently small. Equation (1) costs $O(R^{-\epsilon/2+o(1)})+O_a(s^{-a})$. The new count has order $R^{8-5\rho-\epsilon}$, including $R^{11/2-\epsilon}$ at $\rho=1/2$. At $\rho=0$ this permits $R^{8-\epsilon}$ whole unit cubes. The exponent gain over applying the transported estimate of PF115 §3 separately comes from removing **one common color per cube**, even given the actual long closing.

## 2. A squared likelihood loss that charges the readings once

Here is a finite-law identity used below. Write $X$ for the displayed opposite row, $W$ for an earlier record, $D$ for additional variables from which the current readings can be recovered. Take the joint law $P$ and
$$
 Q=P_W P_{X\mid W}P_{D\mid W}.
$$
Assume finite $D_{\rm KL}(P\Vert Q)$, as will follow in §4. For a record $F$ including $(X,W)$ write $L_F=dP_F/dQ_F$. Use a single squared norm on functions of $t>0$ and the sample, with measure $(dP+t\,dQ)\,dt/t$. Put
$$
 b_F(t)=\frac{L_F}{t+L_F}-\frac1{1+t}.
$$
For each $t$ the first term is the posterior of the $P$ component of the mixture with weights $1,t$. Thus passing to a smaller record is orthogonal projection. Direct integration gives
$$
 \|b_F\|^2=D_{\rm KL}(P_F\Vert Q_F),\qquad
 \int_0^\infty \frac{t(x-1)^2}{(t+x)(1+t)^2}\,dt=x\log x-x+1 .
$$
The scalar identity follows by partial fractions, with limits at zero and one. The centered functions are square integrable even though the total measure in $t$ is infinite. Projections retain $t$ throughout.

Let $Z_i$ consist of $(X,W)$ and the actual readings through $i$, starting from $Z_0$ which can include previously given readings of $D$. Each reading is a function of $(W,D)$. Take decreasing records $F_i$ with $Z_i\subset F_i\subset(X,W,D)$, inclusions of sigma fields. Write $B_i=\|b_{F_i}-b_{Z_i}\|^2$. Then
$$
 B_{i-1}-B_i
 =\|b_{F_{i-1}}-b_{F_i}\|^2+\|b_{Z_i}-b_{Z_{i-1}}\|^2
 \ \ge\ E_P v_i.                                                    \tag{2}
$$
Indeed the last square is the mean conditional divergence of the forecast given the entire past and $X$ against that given just the past. This follows by the likelihood chain rule since under $Q$ all readings have exactly their true conditional law given $W$ and earlier readings without $X$. Pointwise in the past, $\int (f-h)^2/[2(f+h)]\le\int(\sqrt f-\sqrt h)^2\le D_{\rm KL}(f\Vert h)$ by Cauchy and $-\log u\ge1-u$. This proves (2). The additional records serve only to bound the loss. **They are integrated out before either forecast is squared.** The denominator at a previous pin can be arbitrarily small.

For our use, $F_0$ contains small four-dimensional cubes including their interiors, and two extra group elements per selected location. The exterior signal is the likelihood of the remote row given this record and $W$. The cube radii can decrease, for instance from $2l$ to $l$ as the readings proceed, keeping the additional elements. One can drop a completed cube and its elements while retaining its exact readings. Such a drop is a coarsening, so (2) still applies. There is no claim that the bare geometric surface alone screens the interiors after the two group elements are given. A fixed enclosing record until each cube is finished suffices too.

## 3. A loop with two long parts

Keep FP136 §2 outside the region $[5s/8,7s/8]^3$. In that region use a Cartesian grid of pitch $6h$ with margins $2h$, where
$$
 h=2\left\lceil(K\beta\log s)^{1/3}\right\rceil .
$$
Here $K$ is a large constant chosen for $a$. Thus $l=o(h)$ and $h=o(s)$. In each cell use local integer coordinates based at its minimum occupied point. Make two prisms on $0\le x<2h$, $0\le y,z<h$, split between $x=h-1,h$. In the left prism start at $(h-1,0,0)$, traverse the first row toward $x=0$, alternate row directions with a single join between consecutive rows, and alternate this plane path and its reverse as $z$ increases. The last vertex is $(h-1,0,h-1)$ since $h$ is even. Reflect in the interface for the right prism.

Set $q=b+1$. Above the prisms take the cube of $q$ vertices per side
$$
 h-q/2\le x<h+q/2,\qquad 0\le y<q,\qquad h\le z<h+q .
$$
Connect its adjacent bottom interface vertices to the two prism tops. For $q=2$, use the same two reflected paths with half-width one, depth and height two, connecting their top ends. For $q\ge4$ use the two reflected paths of half-width $q/2$, depth $q$ and height $q-2$, **without** the top join. The endpoints are again at the interface and $y=0$. Go vertically up from each into the unit cube on
$$
             x=h-1,h,\qquad y=0,1,\qquad z=h+q-2,h+q-1 .
$$
Join these two entries through that unit cube by the $q=2$ prescription. Every unused upper vertex gets its parent directly below. Thus the main path plus these vertical branches forms a tree on all occupied vertices. The **missing bottom join between the two prisms** is the long closing. Use this construction at all $k$ locations.

In the tree root this path at $(0,0,0)$ in local coordinates. Its parent is the site $(0,-1,0)$ just outside, then use the old direction-one tree toward the global base plane. Replace only the parents of occupied vertices. Contraction of the local tree to its minimum decreases coordinates weakly, then the next step decreases their sum strictly. The other tree modifications have FP136's termination proof. Importantly, the path from each minimum toward the base plane uses the row **one below** its cell in $y$. By the grid pitch it misses all other prism pairs and stays farther than $2R$ from every other upper cube. The base plane and axis detours also stay away. The initial FP136 cube attachments are unchanged. Thus no other long product or earlier initial product uses these two prisms or the neighborhood of the upper cube. Using the unmodified incoming line along $x$ could have sent an attachment through a different loop.

First fill each selected unit cube. The one top join between its two halves propagates by squares once the two halves are filled. When $q\ge4$ its known bottom interface link and two vertical contacts close the missing join immediately below. Complete each lower half of the upper cube by filling planes row by row with squares, then propagating a known vertical join between planes along a spanning tree. Propagate the recovered interface join by squares. Recover the vertical contacts to the unit cube at $y=1$ using its bottom and the layer below. All vertical links to the top two planes are now known, including the four internal verticals of the unit cube. Propagate all remaining horizontal links up from below. This gives $3b(b+1)^2-(b+1)^3+1$ new links in total, including the first five. For the eventual suffix do the same in all remaining upper cubes and fill all prism halves, using the known bottom joins across the prism interfaces. Propagate the vertical contacts to the upper cubes over their bottom faces. Now each occupied vertex other than the minimum has an ordinary incoming link from smaller coordinate sum, and the minimum has its $y$ parent. FP136's sum induction and wrap propagation finish the row. These replacements preserve the initial FP136 bounds. In particular every long closing still has order $h^3$ private edges and all earlier products avoid them.

## 4. Bounding the initial norm on the Wilson law

At fixed tree values change each non-tree reading to its based product at the origin. This preserves Haar in each new coordinate, including for a reversal, and preserves the triangular discrimination. Root-fixed vertex averaging at time zero puts independent probability Haar on the entire tree conditional on all these products and the opposite row. This holds also if the latter is independently sign-randomized. Hence the forecasts in these coordinates can omit the tree. The geometric estimates below condition on raw local fields **only after this omission**.

Use $W$ consisting of the initial FP136 short cube products, the three windings and all unselected long products. Let $V_j$ be the full raw four-dimensional cube of radius $2l$ centered at the upper cube's left bottom interface vertex in location $j$, including its links at time zero. Write $C_j$ for its spatial upper cube's based chords rooted at that vertex and $D_j$ for the through-path product in that upper cube. Both are functions of $V_j$. Let $G_j$ be the tree transport from the global root to that vertex and $T_j$ the based long product with the new bottom edge oriented right to left. The observed chords in the global frame are $\operatorname{Ad}_{G_j} C_j$. In §2 take
$$
 D=(V_j,G_j,T_j)_{j=1}^H,\qquad
 Z_0=(X,W,(T_j)_{j=1}^H).
$$
All long pins are therefore present. Only the later group is estimated here, after every long product has been pinned. Selection of the $H$ locations and their interleaving are deterministic. Take $F_0=(X,W,D)$.

**The two transports.** In each prism keep path edges in the band $h/4<z<h/2$, selecting $\ge c h^3$ in each such that no two selected edges share a plaquette. This is possible by bounded degree, taking the selections away from the common interface. They avoid all $V_j$. Condition on all remaining field links and, for CB136, the random flat sign. For NP137 condition instead on the two seam labels placed outside the central half as in its §3. This fixes $X,W,(V_j)_j$. It leaves independent normalized six-face laws on the selected edges, each proportional to $\exp(A\cdot U)$ with $|A|\le6\beta$. Include fixed intervening factors and inversions in the oriented path products. By [CP110 after (3a)](period110.md) each long arm product has Haar density within
$$
                     d=C\exp(-c h^3/\beta)
$$
of one, uniformly at this conditioning. Indeed the character multiplier in dimension $n\ge2$ has norm $\le1-c\min(n^2/\beta,1)$ for each draw, and the two end factors bound the high-dimensional Fourier tail by Plancherel. Each arm has at least $\beta$ draws eventually.

In one location let $F$ be the path product to the prism minimum, $A_1$ from there to the upper cube, $A_2$ from that cube's exit to the right bottom, and $E$ the bottom join followed by the short path from left bottom to the minimum. Then
$$
                  G=F A_1,\qquad T=G D_j A_2 E F^{-1}.
$$
The path in $E$ lies in the first row, so it contains no selected edge. All $F,E,D_j$ are fixed in this conditioning. The map $(A_1,A_2)\mapsto(G,T)$ preserves product Haar by successive translations. Thus, by conditional independence and $D_{\rm KL}\le\chi^2$, the divergence of **all** pairs $(G_j,T_j)$ against product Haar is at most $2H d^2$ at this conditioning. The same upper holds given just $X,W,(V_j)_j$ by convexity. This charges both the color and the observed long product once. Near-uniformity of the long product alone would say nothing about the conditional color.

**The untransported cubes.** For each $V_j$ the record $(X,W,V_1,\ldots,V_{j-1})$ is a channel of the raw exterior at radius $R$ about its center, with independent sign randomness allowed. In particular the selected long products are **absent** here and were charged jointly above. The raw exterior estimate we need is
$$
                 I(V_j;\mathcal E_R)\le C_\alpha(l/R)^{2\alpha}.
                                                                    \tag{3}
$$
Use RR114i (2) in HW114i (1)'s window with PF115 §2's finite-period changes. For clarity these inputs are the two patch event comparisons with exponents arbitrarily near one, error $e^{-c r^4}$ at a slowly enlarged patch radius $r$, the vanishing variation comparison there and [LR114i (1)](likelihood114i.md)'s small-event bound. The periods obey $R\log^2(2\beta)=o(\min(M,s))$ and $\log\beta=O(Ms^3)$. All enlargements fit for fixed dilation, and $\sqrt\beta/(R^4\log^2(2R))\to\infty$. In RR114i's argument the whitened Gaussian cross covariance has Hilbert–Schmidt norm $O(L^{-2})$ across fixed dilation $L$. Independent vertex rotations on the two **raw** lists annihilate the linear-by-linear term. The squared likelihood distance thus has limsup $\le C L^{-8}$. The two-range argument of RR114i §3 transfers this bound using the bounded third likelihood moment. No transported chord is included in this appeal.

Choose integer $L$ large for $\alpha<4$. Uniformly for the diverging radii $u$ used here, the centered conditional expectation from the closed radius-$u$ cube to the radius-$Lu$ surface has Hilbert–Schmidt norm $\le L^{-\alpha}$ eventually. Otherwise apply the preceding fixed-$L$ bound on a violating sequence. Compose through $p=\lfloor\log_L(R/(2l))\rfloor$ rings, eventually at least one. A surface is a subrecord of the next closed cube. The remaining exterior given its surface has a common conditional law by the Wilson plaquette separation, since no face meets both a strictly interior and a strictly exterior vertex. Thus one Hilbert–Schmidt bound and $p-1$ operator bounds give squared distance at most $L^{-2p}$. Marginalizing out to $R$ and using $D_{\rm KL}\le\chi^2$ gives (3).

Finally compare $P$ to the reference $P_{X,W}\otimes\prod_j(P_{V_j}\otimes dg_j\otimes dt_j)$, with Haar in the two group slots. After the chain rule the comparison costs at most
$$
 \sum_{j=1}^H I(V_j;X,W,V_{<j})+2H d^2
       \le C_\alpha H(l/R)^{2\alpha}+2H d^2 .                       \tag{4}
$$
Dropping the extra divergence of the conditional $D$ law given $W$ against the product reference leaves precisely $D_{\rm KL}(P\Vert Q)=I(X;D\mid W)$. This bounds $B_0$ without paying for the initial revealed long products a second time in (2). Choose $K$ large enough that $2H d^2=O_a(s^{-a})$ for all $H\le k\le s^3$. Telescoping (2) proves (1). No joint independence of the cubes, fixed-posterior lower bound, or interchange of the sign average with a square has entered.

**The projected version.** Denote NP137's two-seam law by $P_*$ and the ordinary law by $Q_0$. In the abstract argument of §2 take $P$ to be the actual $P_*$ joint law and construct $Q$ there from that law. Tree averaging and the $2H d^2$ estimate hold verbatim since the seams are remote. To bound the raw terms in (4), use the ordinary likelihood $L_0$ of $(V_j,S)$ against $\mu\otimes (Q_0)_S$, with $\mu=(Q_0)_{V_j}$ and $S$ the final surface at radius $2l L^p$ in (3). Then
$$
                   \|L_0-1\|_4\le C_\alpha(l/R)^\alpha.           \tag{5}
$$
Indeed increase the fixed dilation $L$ to have RR114i (1) at fourth moment as well as the second-norm contraction above. Leave the first and last centered kernels as functions, using the intervening $p-2$ operator bounds as in [BR136 §5](methods136.md). At fixed endpoints the product is bounded by $L^{-\alpha(p-2)}$ times the second norms of the two endpoint sections. Their fourth moments under the independent endpoint marginals are bounded by Jensen and RR114i (1), proving (5). Here $p\ge2$ eventually. The independent rotations needed in RR114i (2) are available for these raw kernels.

Given the full exterior of $S$ including the seam labels, the law of $V_j$ is $(Q_0)_{V_j\mid S}$ by the common local Gibbs rule. The surface is inside the central half, so [NP137 (3)](project137.md) and conditional Jensen give $\|d(P_*)_S/d(Q_0)_S\|_2\le\sqrt8$. Dropping the divergence of the actual inner marginal against $\mu$, then applying conditional convexity, Cauchy and Jensen, gives
$$
 I_{P_*}(V_j;X,W,V_{<j})
 \le E_{(P_*)_S}\!\int(L_0-1)^2\,d\mu
 \le\sqrt8\,\|L_0-1\|_4^2 .
$$
This proves (4) up to constants under $P_*$. All selected $T_j$ still enter $Z_0$, outside the raw comparison. No projected parity-sweep estimate is used or inferred.

**Extension into both prisms.** A variant of the same tree also pays for a second full cube immediately below the first, including all contacts across their interface. Stop each wide prism path at height $h-q-1$ instead of $h-1$. The number of traversed planes is still even. In the next $q$ planes follow the same alternating path but restricted to the columns directly below the upper cube in that half. Enter vertically at the interface and $y=0$, ending at the top with the same transverse coordinates. All unused prism vertices in these planes get their parent directly below. This does not change the private edge bands for large sizes. The two adjacent cubes form a $q\times q\times 2q$ vertex block with an internal spanning tree.

After completing the upper cube as before, fill both lower halves by squares. The top join between them closes from the known upper bottom join and two vertical contacts. Propagate that join and the contacts. Now the block has all its $6q^3-5q^2$ links, giving $4q^3-5q^2+1$ closings beyond the tree. For the suffix, fill the wide lower prisms and their common interface from the known long join. Propagate the contacts to the narrow parts from the available entries and propagate horizontal edges over the rest of the planes using the vertical parents. More explicitly at the first narrow plane, every missing vertical into the central block follows along its connected bottom face from an entry, then every horizontal outside that block follows from the full plane below. Repeat at successive narrow planes. The incoming-edge induction then works unchanged.

Use the same $V_j$, keeping radius at least $\max(l,q)$ until the block is complete. It contains the entire double cube and its tree. Every global chord of this block is computed in the single frame $G_j$ by tree paths inside the block, including paths going back down the left side. The selected arms lie below the block and the formulas for $G,T$ still hold. Thus (2)–(5) apply unchanged with this larger $J$.

## 5. Remaining comparison and controls

Use the example in §1 and $\ell=12\log(2Nm)$, $N=3s^3$, in [LC135 (3)–(4)](local135.md). The mean absolute error on the whole triangular list is $O(N e^{-\ell/2})=o(1)$ also for NP137 by its one-row bound. Thus in both rows of [NP137 (6)](project137.md) replace $J_{\rm rest}$ by $J_{\rm rest}\setminus J$ with the same tolerances and the enlarged actual prefix. Namely use $1/1700$ at $10M\le\eta s$ for CB136, or $1/48$ at $M\le\eta s$ for the projected forecasts. On NP137 and [SP136](slope136.md), including their phase and pressure premises, success would yield physical rate $1/(8D_*)$ after arbitrary waits in the indicated completion. The remaining list still has order $s^3$ links. No such smallness, interacting identification or vacuum conclusion follows here.

* For two independent uniform group variables $U,V$, an independent binary exterior $X$ and a fixed noncentral $c$, a masked pin $T=U V F(X)^{-1}$ leaves $\operatorname{Ad}_U c$ independent of $X$ given $T$. If $V=1$, $T$ alone is still uniform, but $\operatorname{Ad}_{T^{-1}}\operatorname{Ad}_U c=\operatorname{Ad}_{F(X)} c$ can identify $X$ exactly. Thus retaining just one mixed arm would fail for these channels. This control tests the inference for the stated channels only.
* Tensor an independent symmetric neutral binary transfer with nonconstant eigenvalue $r=e^{-\Delta_m/m}$, $\Delta_m\downarrow0$. The loop comparisons stay unchanged. Its antipodal correlation is $c=2r^{M/2}/(1+r^M)$, so its own signed forecast costs $c^2/(4-c^2)\to1/3$. It survives every prior finite wait with norm ratio $e^{-v\Delta_m}$ over the next physical time $v$, up to lattice rounding. An arbitrarily small initial overlap cannot remove this normalized obstruction.
* For a neutral free scalar oscillator of lattice energy $E$, the two antipodal real coordinates are Gaussian of correlation $r_*=\operatorname{sech}(ME/2)$, by adding the two geometric images of the decaying covariance on the circle. Their information is $-\log\tanh(ME/2)$. For the zero-deleted massless mode $E=2\operatorname{asinh}(\sin(\pi/s))$, $ME\to2\pi A_*/D_*$. The sign test has correlation $2\arcsin(r_*)/\pi$ by uniform polar angle of two independent standard normals. Cauchy on the joint and product laws bounds its single-mode mean triangular cost below by $(\arcsin(r_*)/\pi)^2$, large at the small aspect. The first excitation's norm ratio after any wait is $e^{-2\pi v/D_*}$ in the refinement, tending to one as physical space grows.
* With fixed mass $\Delta>0$, lattice energies $E_k=2\operatorname{asinh}\sqrt{\sinh^2(\Delta/(2m))+\sum_i\sin^2(\pi k_i/s)}$ satisfy $ME_k\ge c A_*(\Delta+|k|/D_*)$ eventually on centered momenta. At large $A_*$ the sum of the scalar informations is $O(e^{-c A_*\Delta}(1+D_*/A_*)^3)$ by summing exponentials. It can pass at fixed aspect. Every centered oscillator direction then contracts by at least the loss $1-e^{-v\Delta}$ after any wait.

**Next test.** Extend from these narrow top layers to the wide prism sections. Their own internal chord closures can eliminate the private parts that supplied the relative rotations. The charge (4) also ceases to be small at radii comparable to $R$. Controlling the signed costs past either boundary requires a further estimate. Merely bounding the current loop's marginal density cannot pay for this step.

**Sources and diagnostics.** Compared the handoff, FP136, BR136 §5, PF115 §§2–4, RR114i §§1–3, HW114i §1 and CP110 §3. Searches of default-branch code and open PRs for Wilson annulus likelihood, private tree holonomy and likelihood loss found no additional input. Compare Sourav Chatterjee, [*A probabilistic mechanism for quark confinement*, Lemma 12.3](https://arxiv.org/pdf/2006.16229#page=32), conditioning a side of a rectangular loop to estimate its trace for infinite-lattice Gibbs laws. Here two path products need whole density bounds at growing coupling. Compare Mark D. Reid and Robert C. Williamson, [*Information, Divergence and Risk for Binary Experiments*, Theorem 9 and Appendix A.3](https://www.jmlr.org/papers/volume12/reid11a/reid11a.pdf#page=48), on divergence and binary posterior risk. The weighted projection identity in §2 was derived directly. Neither comparison is an input. [Finite diagnostic](shell137.py) tests the joint law of the two mixed products, the squared posterior loss, the tilted surface estimate, both adjacent graph completions and the mode controls. It gives no asymptotic Wilson measurement.
