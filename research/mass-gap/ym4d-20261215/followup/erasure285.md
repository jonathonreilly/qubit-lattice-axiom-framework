# LE285. The cost of changing a Wilson closure after erasing every link label

30 December 2026 UTC. Working estimates on [FW284 §§1–3](winding284.md), with [finite checks](erasure285.py). By the winding contributor with review by the comparison contributor on §§1–6 before the final planted lower, and by the lead including that lower. Same model family, no external verification or empirical premise.

## 1. Two units of winding at a common stopping time

Use ordinary isotropic pure four-dimensional Wilson SU(2), probability Haar, $H_p=\beta(1-\operatorname{Tr}U_p/2)=\beta|1-U_p|^2/2$ in unit quaternions. Take even $s,M$ in either geometry of FW284, $V=s^3$, its $b,W,n$, and the ordinary transfer $R$ with both spatial half weights, all temporal links integrated and division by the actual top eigenvalue. Write $Z=\operatorname{Tr}R^M$, $Z_2'=\operatorname{Tr}R^{2M}$ and $P=Z_2'/Z^2$.

Stop an independent graph of FW284 at the raw first-cycle time of another such graph. Keep the experiment if all simple cycles present in the stopped graph are vertex-disjoint and their winding numbers sum to two. Thus all earlier closures count. Write $q$ for the conditional probability of one double winding instead of two singles. Then
$$
      \Pr(\text{keep})\ge 1/512-o(1),\qquad
      q=P/(1+P)+O(e^{-cW}).                                            \tag{1}
$$
The statement persists if the comparison time is the median of $2\lceil V^2\rceil+1$ independent first-cycle times, with a possibly different absolute positive lower for retention. Only the relative order of raw times is used.

Indeed at a fixed comparison clock $0<z<1$, the respective probabilities in the Poisson law of FW284 are
$$
                D_0(z) z^2 Z_2'/2,\qquad D_0(z) z^2 Z^2/2 .
$$
The common void probability excludes *all other cycles*. The first-clock density of the independent graph is at least $Z D_0(z)$. On $[1/(4Z),1/(2Z)]$ we have $D_0\ge1-Zz\ge1/2$, giving $1/8$ for the reference interval and at least $1/64$ for retention there. For the median take $[1/(4Z),.9/Z]$. Since $1-Zz\le D_0(z)\le e^{-Zz}$, the failure probability for the median is $e^{-\Omega(V^2)}$ by the independent Bernoulli tail bound. The first-clock comparison error of FW284 does not change this last rate because the endpoint margins from $1/2$ are fixed. On that interval retention in the Poisson law is at least $1/320$. For a single reference discard its exponentially small chance of exceeding the window of FW284. Its comparison of the entire marked process and the intersection bound give (1) by integrating. For the median the same comparison is needed only for the stopped graph.

Restore the full conditional Wilson bridges, including temporal links, on the retained cycles. Root each at a uniform visit to layer zero. For two singles order them at random. At total winding two these give two arrays of links at times $0,\ldots,M-1$. In type zero the two arrays close separately. In type one the temporal links out of time $M-1$ go to the *other* array at time zero. Let $P_i$ be the corresponding exact normalized Wilson laws. The graph conditional on each type differs in total variation from $P_i$ by $e^{-cW}$, reducing $c$ if necessary, since $P\ge Z^{-2}=e^{-o(W)}$. This follows from the independent marks in FW284 and restoration by common conditional kernels.

For the direct even-winding test of FW284 let $p_3$ refer to the original first cycle. The vacuum winning term alone gives
$$
 p_3\ge\int_0^1\frac{z}{1+z}\prod_{i>0}(1-zr_i)\,dz-e^{-cW}
 \ge 1-\log 2-(Z-1)(\log2-1/2)-e^{-cW},\qquad r_i=\lambda_i(R)^M.          \tag{2}
$$
Hence $\liminf q\ge97/200$ suffices for FW284 (12). Indeed $P\ge97/103-o(1)$, while $P\le\min(p,p^2+(1-p)^2)$ for $p=1/Z$. Thus $p\ge(1+\sqrt{91/103})/2-o(1)$ and $Z-1<.032$ eventually, sufficient by $\log2<.6932$. For [OR263 (1)](orbit263.md) alone $\liminf q>41/91$ suffices by purity. On the second geometry $q\ge\exp(-L^{\delta+o(1)})$, $0\le\delta<1$, is equivalent to [GA30.5](activation30.md) with changes to the little-oh by $Z^{-2}\le P\le Z^{-1}$, $\log Z=o(W)$ and $L^\delta=o(W)$. These are demands on frequencies. The next estimate concerns how a comparison can change the closure.

## 2. A sharp cost on unordered pairs

Erase the two labels *separately on every raw positive link*, including every temporal link. Call the resulting laws $Q_i$. Write $\mathcal O(Q_0,Q_1)=\int\min(dQ_0,dQ_1)$, the maximal probability of identical records in a coupling. Then
$$
              -\log \mathcal O(Q_0,Q_1)=\tfrac32 V\log\beta+O(V).          \tag{3}
$$
For the upper on overlap it suffices to observe just direction one (omit its wrap) and time. More generally, in **any coupling**, ask whether the unordered pairs can be matched on each observed link within chord $a/\sqrt\beta$, with at most $d\le V/10$ exceptional base links, for fixed $a\ge0$. Even choices depending jointly on both displays satisfy
$$
     \Pr(\text{match})\le e^{C_a V}\beta^{-3((s-1)s^2-2d)/2}.               \tag{4}
$$
The same upper, changing $C_a$, holds for the two conditional graph laws using the median. The matching lower of (3) holds both for the exact laws and for the median graph by §6. Total variation error $e^{-cW}$ alone would swamp (4).

These estimates concern random coordinates. Independent Haar rotations at every actual vertex of either cover before erasing give exactly the same laws. In contrast, fixing a spatial tree on just the two initial rows before erasing gives overlap at least $e^{-CV}$. Consequently (3) fails as a cost for optimized gauge representatives. No physical spectral suppression is inferred from it.

## 3. Two elementary Wilson bounds

Here is a proof of the required version of [ST227 (2)](tilt227.md) for all even periods at least four in use, via the triangular solve of [JC254 §2](join254.md). On a $D$-dimensional rectangular periodic grid with $N$ vertices retain a spanning tree and $D$ further edges. These can be chosen to reconstruct every other edge from a different face with its other three edges already known. In dimension one retain the whole line. Retain all nonwrapping first-direction edges, one first-direction wrap and the recursive set on the first-coordinate-zero plane. Solve first on that plane, then transport its transverse edges successively along each nonwrapping layer by the mixed squares. Recover the first-direction wraps out from the single seed along a spanning tree of the transverse grid, using its mixed squares. The nonwrapping axial edges and recursive tree make the required tree.

In four dimensions the integral of $e^{-\sum H_p}$ is at most $(C\beta^{-3/2})^{3N-3}$, dropping all other faces and integrating the solved edges in reverse. The one-link integral follows from Haar chord ball volume comparable to $r^3$ for $0<r\le1$ by spherical coordinates. Fix the tree to identity and keep all $3N+1$ remaining edges in the ball of radius $1/\sqrt\beta$. This gives lower $e^{-CN}\beta^{-3(3N+1)/2}$ since every face has chord at most $4/\sqrt\beta$. Tree fixing uses successive Haar changes at child vertices and preserves product Haar on remaining edges. The log ratio on halving the coupling is thus $O(N)$ since $\log\beta\le N$.

For arbitrary sets $A$ of distinct actual faces this gives
$$
                   E\exp(\tfrac12\sum_{p\in A}H_p)\le e^{C|A|}.             \tag{5}
$$
Indeed mark each incident unit four-cube with $\exp(\sum_{p\subset c}H_p/8)$. There are at most $4|A|$ such cubes, the product dominates the desired mark, and full occupation halves the coupling. Log expectation is at most the occupied fraction times the full log expectation. To see this, maximize the difference, breaking ties by the fewest unequal nearest-neighbor cube pairs. Cut at any disagreement and at the opposite parallel site plane. Conditional on the links in the planes the open halves are independent mirror laws, with each mark using only its closed half. Cauchy bounds the difference by the average for the two reflected doubles. Both would maximize, but the average disagreement count decreases since cut disagreements vanish. This proves (5). For separate circles use independence.

## 4. A transverse path of mixed faces

Lift any coupling of erasures to the two labelled laws by their regular conditional distributions. Extend matches arbitrarily at the exceptional links and let $u_e\in\mathbb F_2$ be the bit mapping the storage label on a link of type zero to that of type one. Temporal links use the label of their tail. On a base $1,t$ face with lower, right, upper, left edges $b,r,h,l$, define the list
$$
                   (u_b,u_r,u_h+\mathbf1_{t=M-1},u_l).                   \tag{6}
$$
It gives the shifts in **face labels** in either direction of comparison. Indeed only the upper edge uses the other storage label at the twisted seam. If successive entries differ then the matched product of a genuine face in the other field uses two different vertices above that corner. Either direction of matching has the same mismatches, even at the seam.

For each fixed pair of transverse coordinates make a cylinder of $s-1$ columns, whose vertices are nonwrapping direction-one links $(x,t)$ for $0\le x\le s-2$. On each adjacency take the sum of its endpoint bits and add one on vertical adjacencies crossing the seam. Around each square the sum is zero, along each time column it is one. Take dual edges crossing the adjacencies with value one. Wire each open side of the dual cylinder to a separate vertex. Interior degrees are even and both side degrees odd. The sides therefore lie in the same component. Take a simple path between them. It crosses a vertical adjacency in every column. For the $s^2$ cylinders let $\ell$ be total path length. At fixed $\ell$ there are at most $M^{s^2}8^\ell$ path lists by choosing the starting boundary edges, lengths by compositions and successive directions.

* Each crossed vertical adjacency forces $u_b\ne u_h+\mathbf1_{t=M-1}$ on its face. One of the two **left** corners has a mismatch with $u_l$.
* Each crossed horizontal adjacency forces different bottom bits of two neighboring faces. At least one differs from the bit of their common temporal link, giving a mismatched corner there.

Assign one such face to every crossed adjacency. Each face is used at most three times. Each exceptional link spoils at most two distinct faces in these strips. Two choices of a list of distinct unspoiled faces are available. First, keep one crossed vertical adjacency per column per strip and drop the spoiled faces. This leaves at least $(s-1)s^2-2d$ faces. Second, out of at least $\ell/3-2d$ distinct unspoiled faces greedily choose vertex-disjoint ones, keeping at least $(\ell/3-2d)/9$ since each meets at most nine including itself. Use the larger list. Thus its size $r$ satisfies
$$
            r\ge \max\{(s-1)s^2-2d,\ \ell/27-2d/9\}.                     \tag{7}
$$
All choices, including the local shifts on retained faces, cost at most $C^\ell$ for a fixed path list, by choosing from bounded options per adjacency. No enumeration of unrelated links, or of the locations of exceptions off this list, is required.

## 5. Charge one Haar variable in either direction

Fix such a list and shifts. In each field sum the true actions of **both** lifts of the selected faces to obtain $A_i$. Split according to which $A_i$ is larger, and work only under that marginal $P_i$. For each selected face take the mixed product $U_p^*$ in field $i$ matched to the other field's genuine face based on label zero. By the chord triangle inequality and the match,
$$
    B_i:=\tfrac\beta2\sum_p |1-U_p^*|^2\le 2A_{1-i}+16a^2r
                                             \le 2A_i+16a^2r.           \tag{8}
$$
This necessity for the larger-action field avoids conditioning one Wilson law on a choice made by the other.

Average over independent vertex gauges on the actual cover of type $i$. The true $A_i$ is unchanged. At a mismatched corner one lifted vertex gauge appears exactly once in the corresponding mixed product, as a left or right factor or its inverse. No other corner of that face is at the same base vertex. For vertex-disjoint faces integrate one such gauge per face. For the column list integrate a left-corner gauge in increasing $x$ in each strip. Other remaining products then use only columns strictly to the right or different transverse coordinates. In either case integrating $\exp(-B_i/4)$ costs at most $(C\beta^{-3/2})^r$, uniformly in the original field. Since (8) implies $1\le e^{A_i/2+4a^2r-B_i/4}$, (5) bounds the probability by $(C_a\beta^{-3/2})^r$. This uses neither independence of plaquettes nor a gauge chosen after seeing which product was large.

Use (7) up to $\ell=60V$, paying $M^{s^2}=e^{O(V)}$ since $\log M=O(s)$. For greater $\ell$ the second bound in (7) exceeds $(s-1)s^2-2d+\ell/60$, so the remaining sum is geometric for large $\beta$. This proves (4). Also $s^2\log\beta=O(V)$ in both geometries.

For the median graph version restrict to reference clocks $z\le .9/Z$. The discarded chance is $e^{-\Omega(V^2)}$ before conditioning. At fixed remaining $z$ drop the requirement of no other cycles **only for this upper**, count all eligible vertex-disjoint families of the specified type and upper bound every edge probability by its linear expression. The unnormalized marked measure is dominated by $z^2Z^2P_0/2$ or $z^2Z'_2P_1/2$ respectively. This follows by counting the two single cycles as an unordered pair or rooting the double in one of two visits, and dropping falling-factorial losses. The conditional normalizers before division are bounded below by $c$ and $cP$ respectively by (1) and the retention lower. Hence the remaining conditional sublaws are bounded by constants times the exact laws, and discarded masses are at most $e^{-\Omega(V^2)} Z^2/c$. The proof by marginal uppers still applies.

## 6. The opposite bound and what gauge fixing changes

Compare the two normalized densities on the **same labelled arrays** of positive links. Only the temporal squares crossing the join change. Write $C_i$ for the sum of the actions of those $6V$ squares in closing $i$, including both sheets. The density ratio is
$$
                       dP_1/dP_0=P^{-1}\exp(C_0-C_1).                    \tag{9}
$$
In particular the factor $P^{-1}$ is at least one. The same formula holds on fixing the spatial tree of §3 on each of the two time-zero rows. Indeed for either geometry these trees form a forest in the actual cover. Changing to fixed-tree coordinates uses the gauges on the correct endpoints of **all** incident temporal links, separately for that geometry. Haar measure on non-tree entries in the resulting chart is the same product reference in both cases, and neither partition integral changes.

On one separate circle take the event that its closing action and its initial spatial action are both at most $KV$. By (5) its probability is at least $1/2$ for absolute $K$ sufficiently large, also after tree fixing. Quantize the initial spatial links at chord resolution $\rho=\beta^{-1/2}$ by a maximal $\rho$-separated net including the identity, with deterministic ties. The number of codes on this event is at most
$$
        e^{CV}\beta^{3h/2},\qquad
        h=V+2\ \text{in raw coordinates},\quad h=3\ \text{with the tree fixed}.
                                                                            \tag{10}
$$
In fact apply the three-dimensional triangular solve of §3. Its free entries have at most $(C\rho^{-3})^h$ choices. For each other edge predict its value from the other three **quantized** entries of the corresponding face using the flat product. Its quantized value is within $4\rho+\sqrt{2H_p/\beta}$ of this prediction. The ceilings $j_p$ of the actual quantized distances in units of $\rho$ satisfy $\sum j_p^2\le C_K V$. Given $j_p$ there are at most $C(1+j_p)^3$ choices by packing. Sum over these integer lists at cost at most $e^{C_K V}(\sum_{j\ge0}C(1+j)^3 e^{-j^2})^{3V}$. This is the net argument of JC254 with the seam tree either kept or removed.

Under $P_0$ the two independent circles satisfy both events and have identical codes with probability at least one quarter of the reciprocal of (10), by Cauchy applied to the subprobabilities of the codes. On this event swapping the upper spatial link in each closing square moves the holonomy by at most $2\rho$. Thus $C_1\le 2C_0+24V$. Integrate $\min(1,dP_1/dP_0)$ on that event. This gives the lower $e^{-CV}\beta^{-3(V+2)/2}$ for labelled raw overlap and at least $e^{-C'V}$ for the two tree charts, absorbing the three residual net entries since $\log\beta\le V$. Applying any **common** observation to both charts can only increase overlap. The raw lower proves (3) with (4).

More precisely, take the quotient of each cover by its own full vertex gauge group. There exists a coupling of the quotient laws giving probability at least $e^{-C'V}$ that the two orbits have representatives agreeing on *every labelled link* in the storage arrays. Couple the fixed-tree charts maximally and project each to its own quotient. This is a relation between two different quotient spaces. It also proves
$$
      \mathcal O(\mathcal L_0(f),\mathcal L_1(f))\ge e^{-C' V}             \tag{11}
$$
for every single measurable map $f$ on the labelled arrays invariant under both gauge actions. In particular $f$ can use all spatial rows modulo their respective spatial site gauges, with or without further forgetting, including unordered spatial plaquette patches. A rule that reads the gluing itself in defining $f$ need not be a common map. Independent re-randomization of all vertex frames before raw erasure restores the original laws by gauge invariance. The difference between (3) and (11) excludes carrying the raw $V\log\beta$ cost over to that invariant comparison.


### The same lower bounds on the graph

One cannot simply subtract the total variation error from these overlaps. We prove a lower for the two conditional graph laws in §1, including the median experiment. Keep the notation $D=VD_b$, $k=M/b$, $p,\mu,K$ of FW284 §1. Powers of $K$ are kernel compositions against $\mu$. Choose $0<10\eta<\epsilon$ and set
$$
                     A=e^{D+6\eta W},\qquad H=e^{\eta W}.
$$
On the two arrays of $k$ observed rows each, require
$$
        K^j(x,y)\le A\qquad
        \text{for all endpoints with layer difference }j\pmod k,
        \quad j\ge1.                                                    \tag{12}
$$
For $jb\ge B$ this is automatic since the diagonal of $R^{jb}$ is at most that of $R^B$ by spectral monotonicity, so $K^j\le Z_B=e^{o(W)}$ by Cauchy. The shorter lengths are $<k$ and $jb<M/2$. All these conditions are invariant under separate spatial site gauges of every row.

**A good separate circle.** On an ordinary $M$-circle of observed rows impose the following restrictions.

* Every observed row $x$ has $K^k(x,x)\ge1/H$ and $K^h1(x)\le H$ for $0\le h\le k$.
* On every one-step edge $K(x,y)\le e^{D+\eta W}$.

These lose probability $e^{-cW}$. The row law is $K^k(x,x)d\mu/Z$ with $K^k(x,x)\le Z_B$. Use the density on the lower tail and $L^2(\mu)$ contraction on the upper tails. For the edge use the single-cut upper of [EX283 §4](exterior283.md) as in FW284 (3), and $\log k=o(W)$ throughout.

Given any specified observed row $x$, the subprobability density against $\mu$ of any other observed row $y$ **with the restrictions**, conditional only on $x$, is at most $e^{D+4\eta W}$ eventually. If $x$ fails its restrictions this is zero. Otherwise orient toward $y$ by the shorter arc of $h\ge1$ steps. Keep the cutoff on just its first edge, bound the remaining $h-1$ step integral by $K^{h-1}1(y)\le H$ and the long return kernel by $Z_B$. Divide by $K^k(x,x)\ge1/H$. The bound is $e^{D+\eta W}H^2 Z_B$ also for $h=1$. Reversal is valid by symmetry. For $x$ satisfying the row bounds,
$$
           \mu\{y:K^j(x,y)>A\}\le H/A\qquad(jb<B).
$$
Thus requiring also (12) within that single circle costs at most $k^2 e^{-\eta W}$ in additional probability. The same bound per ordered pair works **between** two circles conditional on both initial rows, given their independence before imposing the restrictions. At least one endpoint of a short comparison is away from the initial rows, as their layer difference would otherwise be zero. Hold the other endpoint fixed, use symmetry if necessary and integrate the restricted subdensity of the noninitial endpoint. This argument bounds lost *mass*, without dividing by the probability of the restrictions.

On each separate circle require in addition the two action bounds before (10), increasing $K$ there (the action constant, distinct from this kernel) to obtain probability at least $.9$ for all the single-circle conditions together. Use only initial rows on which their conditional probability is at least $1/2$, a set of row mass at least $.8$. This applies unchanged in the tree charts because the conditions are gauge invariant. Select two such rows colliding in (10). Conditional on any such pair, the two circles satisfy all the conditions and (12) together with probability at least $1/4-4k^2 e^{-\eta W}$. Thus the collision argument for (9)–(11) loses only an absolute factor on further restricting the integration to (12).

**Competing cycles at fixed marks.** At $z\in[1/(4Z),.9/Z]$ plant one vertex-disjoint family of the desired type on the stopped graph. Conditional on its rows satisfying (12) and its edges being present, the probability of no further cycles is bounded below by an absolute constant. In fact cycles disjoint from the plant see untouched variables, and the chance none occur is at least the full void probability $D_0(z)-o(1)\ge.1-o(1)$ by FW284. A distinct simple cycle meeting the plant must have at least one fresh path as in FW284 (5), since following planted edges alone would give a planted cycle. For each fresh path of length $j$ with prescribed endpoints, summing fresh vertex choices costs at most $t^jK^j(x,y)/n$ for $t=z^{1/k}$, by the linear edge upper. Interior vertices avoid the plant and each other in the allowed index lists. Independence therefore applies before relaxing counts. Between such paths, runs on either planted cycle are forced by their ordered endpoints and simplicity, allowing zero edges. For each path choose two planted ends in at most $(2k)^2$ ways and sum all lengths. The probability of any such competitor is bounded by
$$
        \sum_{h\ge1}\left((2k)^2\frac{A}{n}\frac{t}{1-t}\right)^h
               \le e^{-cW}
$$
since $t/(1-t)\le k/\log(10/9)$. Subtract this probability from the disjoint void lower.

All planted edges are unsaturated by (12). Counting the families in either type, including uniform rooting or ordering, gives the lower on the unnormalized marked law on (12) of an absolute constant times
$$
  \left(\frac{(n)_2}{n^2}\right)^k\frac{z^2}{2}
            \begin{cases} Z^2\, dP_0,&\text{two singles},\\
                            Z_2'\, dP_1,&\text{one double}.\end{cases}
$$
No overcount arises when there are no other cycles. Conditional bridges restore the full mark laws. The comparison interval has positive probability for either reference scheme by §1. After integration and type conditioning the two laws therefore dominate constant multiples of $P_i$ restricted to (12), since the double probability before conditioning is at most $C P$ by (1). This proves the lower bounds of §6 also for the stopped graphs. Combined with §5 it gives (3) for the median graph and (11) even for a single reference.

## 7. Scope, controls and decision

A stationary sequence of the exact two-type mixture (type-one weight $P/(1+P)$) whose successive erased records satisfy the motion bound in (4) almost surely has probability at most
$$
                 2J e^{C_a V}\beta^{-3((s-1)s^2-2d)/2}
$$
of a change of latent type in $J$ steps. If only the records are sampled, attach types by their true conditional probabilities. The sublaw of each direction of change has marginals dominated by the two type laws and can be extended to a coupling by pairing the residual measures. Apply (4) and a union bound. In particular a method retaining no complete row can still have exponentially small flux. If the type weight stays bounded below, independent endpoints have a fixed positive probability of disagreeing on type. This concerns sampling the comparison and gives no dynamical bound for $R$.

* For a finite list of positive physical energies, $Z\to1$ as the fixed physical aspect is taken large, and $q$ approaches $1/2$. A second weight tending to one forces $P\le1/Z\le1/2+o(1)$ and $q\le1/3+o(1)$ even at arbitrarily small stationary visibility. In a product with an independent positive transfer the exact conditional **Wilson** fields at a given type are unchanged, while purity multiplies. Thus (3)–(4) and (11) persist unchanged, both when the auxiliary spectrum is gapped and when it collapses.
* In the even massless comparison of OR263 §5, $Z>1+23/200$ forces $P<41/50$ by the two bounds below (2). The zero-deleted massless shell of FW284 §4 has $\log Z\gtrsim(L/\log L)^3$, failing the second-geometry demand on $q$. In tensor controls with that shell the FW284 process input still applies. One extra collapsing bit alone need only multiply $q$ by a bounded factor there.
* A strict first-geometry lower $\liminf q>41/91$ would give $\|R_l^j v\|\le e^{-cj/M}\|v\|$ on the entire Perron complement for $l\ge2M$ by OR263. In particular substitute $v=R_l^w u$ with any centered $u$ and arbitrary previous wait $w$. At $j=\lfloor mT\rfloor$ and fixed physical $T>0$ this is a uniform relative loss. Passing to a simple vacuum and a positive edge still requires the stated stationary, spatial and total interacting match. GA30.5 separately needs its local totality and relativistic reconstruction and leaves the zero space.

For the transverse comparison see Paul Duncan, Benjamin Schweinhart and David Sivakoff, [Disks, Surfaces, and Entanglement Percolation, proof of Lemma 32, pp. 26–27](https://arxiv.org/pdf/2512.16015#page=26). They bound loss of a long strip crossing through a short-direction dual path. Here the twisted bits force that path deterministically. The probability estimate comes from the mixed corners with fresh SU(2) gauges. No independent percolation premise enters. The [AS283 §6](assign283.md) obstruction assumes surviving rows. [JC254](join254.md) compares fixed unprojected seams. Neither assumption is used in (4).

**Decision.** A proof by pairing the two closure types needs to change rough link coordinates on an extensive set, or first remove the relative gauge cost. The residual volume cost on invariant spatial readings must be separated from the signed frequency ratio. No Wilson lower on $q$ or $p_3$, interacting total construction, simple vacuum, four-dimensional physical gap or general-group solution has been established.
