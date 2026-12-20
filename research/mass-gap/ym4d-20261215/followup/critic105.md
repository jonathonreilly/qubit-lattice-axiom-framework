# CW105. Rare neutral cuts and recovery from disjoint winding records

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic105. Same-family working argument. No empirical or framework premises. Independent checks open. Section 1 concerns ordinary isotropic four-dimensional Wilson SU(2). Sections 2–5 change the spatial interaction. All time laws below take infinite time at each finite spatial size first.

## 1. A reduction on the actual Wilson table

Use [OS104](offset104.md), [OF104](flags104.md) and the Perron-normalized transfer $R$ of [OW104](tensor104.md), with $j>2L$. Choose cells in antipodal pairs, refining if needed. Let $r_0$ be the norm of $R$ on the centered subspace invariant under the eight flat spatial center flips $G$. A generator multiplies all links crossing one fixed coordinate seam in its direction by $-1$ at every time. Each face is unchanged. Positivity and simplicity fix the top vector. The transformation of the two lists is well defined, since in each box the change of integration variables preserves $C,c_1,c_2,c,w$ at transformed arguments in OF104, and hence the conditional flag probabilities. It leaves origins, flags and overflow unchanged. Apply the same seam at both ends.

Let $p\in(0,1/2]$ and $\phi$ be the mass and directed relative escape of a list event $C$. Write $f(A)=|\{g:gA\in C\}|/8$, $d=j-2L$, $\vartheta=8p-\lfloor8p\rfloor$. Then
$$
 p\phi\ \ge\ (1-r_0^d)\operatorname{Var}(f)\ \ge
 (1-r_0^d)\vartheta(1-\vartheta)/64.                              \tag{1}
$$
Indeed half the mean square difference of the indicators is $p\phi$. Averaging the simultaneous orbit can only lower this Dirichlet form. The reflected conditional function of $f-p$ at the inner row is neutral and has second norm at most $\sqrt{\operatorname{Var} f}$. The last inequality follows by averaging $(8f-k)(8f-k-1)\ge0$ for $k=\lfloor8p\rfloor$.

For $p\le1/16$ the **union** of all translates has mass in $[p,8p]$ and relative escape at most $8\phi$ by the union bound on directed crossings. Thus rare collapse forces collapse on the neutral table. For $p<1/8$ already $\phi\ge(1-r_0^d)(1/8-p)$. Under a uniform positive lower bound on $1-r_0^d$, vanishing escape can only approach masses $1/8,2/8,3/8,4/8$. In fact the subset $S(A)=\{g:gA\in C\}$ then has one predominant type up to translation. Its type changes between lists with probability at most $16p\phi$. For the neutral type indicators the same inner-row bound gives
$$
 (1-r_0^d)(1-\sum_i p_i^2)\le16p\phi,
$$
where $p_i$ are type masses. Use $\max p_i\ge\sum p_i^2$. These implications require no lower bound on a list atom. They leave the neutral rate itself open.

## 2. A finite-range comparison with the true temporal faces

Take $n$ coarse cells per spatial direction, fine side $8n$, all SU(2) links with probability Haar, and every original temporal face at fixed sufficiently large $\beta$. For each coarse site $u=(x,y,z)$ take the two unit spatial plaquettes in planes $13,23$ at respective fine lower corners $8u+(2,0,2)$ and $8u+(0,2,2)$. Their vertices are pairwise disjoint. Index the half traces $t_e$ by the directed positive coarse edges in directions 1 and 2 out of $u$. Use the whole spatial row weight
$$
 w=\exp\{M\sum_e t_e^2 + K\sum_{Q}\prod_{e\in\partial Q}t_e\},        \tag{2}
$$
where $Q$ ranges over coarse $12$ squares at each $z$. This is smooth, fixed range and gauge invariant. The constants $K,M$ are finite and fixed below. Translation by eight is preserved. The layered spatial action breaks isotropy.

As in [CL101 §2](critic101-local.md), use $T=w^{1/2}CPw^{1/2}$ with temporal convolution $C$ from $c(x,y)=\exp[\beta(x\cdot y-1)]$ on unit quaternions per fine link and row vertex gauge averaging $P$. The kernel is strictly positive. The power expansion of $c$ gives positive semidefiniteness and $C$ commutes with $P$, so $T$ has nonnegative spectrum. It is compact with a simple positive Perron vector. In this comparison use $R=T/\|T\|$.

For functions of the $t_e$, the action of $T$ reduces **exactly** to the scalar transfer with spatial weight (2), one-site law the Haar half-trace distribution, temporal factors $k(t,t')$ of CL101 and a positive constant from the unused edges. Indeed $P$ acts trivially before convolution. The four links of each active square at fixed trace form a single vertex-gauge orbit, with conditional Haar the orbit law. Integrating the four convolutions against the target orbit thus gives $k$ independent of the starting representative. This holds simultaneously by disjointness. The scalar Perron vector lifts to a strictly positive eigenvector, hence to the actual vacuum. Multiplication by trace functions preserves the subspace. Every stationary trace cylinder therefore has precisely the scalar law. No replacement of a finite periodic twist by a free endpoint is used.

Write $t=\sigma v$ with fair sign and $v\in[0,1]$ in the reference. We need $k(v,v')\ge k(v,-v')$ for all amplitudes. For a fixed starting quadruple, the target holonomy under the four normalized convolutions has density $h$ of the starting inverse holonomy times the target holonomy. Here $h$ is the fourth group convolution power of the normalized central one-link density. To see this, commute the four independent central noises through the fixed factors, conjugating them and inverting noises on reversed edges. The function $h$ is nondecreasing in real part. For two nondecreasing radial profiles the convolution on the three-sphere integrates $f(a\cdot u)g(b\cdot u)$ over $u$. Compare $b,b'$ with $a\cdot b\ge a\cdot b'$. Reflect $u$ across the bisector interchanging $b,b'$ and pair the two halves. On $(b-b')\cdot u\ge0$ both profile differences are nonnegative. Iterate. In the target orbit average the argument of $h$ has real part
$$
 vv'+\sqrt{1-v^2}\sqrt{1-v'^2}\,U
$$
with $U$ the scalar product of a uniform unit three-vector and a fixed unit vector. Negating $v'$ only lowers this argument. The factors lost by normalizing $c$ are independent of trace.

## 3. Exponentially unlikely defect paths

In one layer use space-time signs on the coarse $1,2$ edges with temporal signs fixed to $+1$. The defect faces $F$ have sign product $-1$ around the face. Thus temporal faces test successive signs of one edge. Given any sufficiently small $q>0$, the fixed couplings may be chosen so that for **every** finite face set $D$
$$
                    \Pr(D\subset F)\le q^{|D|}.                     \tag{3}
$$
First use a finite free time interval with full spatial weights on each row, then send both ends to infinity at fixed $n$ by the positive scalar transfer. Conditional on amplitudes the signs have interaction $J_f$ times each face product, with $J_f=K\prod_{e\in\partial f}v_e$ spatially, and $J_f=\frac12\log[k(v,v')/k(v,-v')]$ temporally. All are nonnegative, and $k(-v,-v')=k(v,v')$ by the simultaneous central flip. After deleting factors in $D$, expand each remaining factor as $\cosh J_f\,[1+(\tanh J_f)\sigma_{\partial f}]$. Every product moment of signs is nonnegative by summing independent fair signs. Expanding the prescribed face indicators then shows all-minus has probability at most all-plus on $D$ under the deleted law. Restoring the weights gives upper $\exp(-2\sum_D J_f)$ under the full conditional law, also for dependent face constraints.

Fix $B$ large. Choose $K,\beta$ so both couplings at unit amplitudes exceed $B$. For the temporal ratio, opposite central holonomies require sum of four link chords at least two by telescoping, giving $k(1,-1)\le e^{-\beta/2}$. At equal central holonomies use four vertex gauges within $\beta^{-1/2}$ of identity, giving $k(1,1)\ge c\beta^{-6}$. By continuity $J_f\ge B$ when all involved amplitudes exceed some $v_*<1$. Given all signs and all other amplitudes, the chance $v\le v_*$ is at most $\delta$ for large enough $M$, uniformly by bounded incident factors and the tilt $e^{Mv^2}$. Hence $l$ prescribed bad amplitudes cost at most $\delta^l$ by iteration. Bound each $e^{-2J_f}$ by $e^{-2B}$ plus the sum of its bad-amplitude indicators. Each site variable occurs in at most four faces. Expansion gives (3) with $q=e^{-2B}+4\delta^{1/4}$ or any larger value.

Use the dual three-dimensional lattice in each layer. Defects are dual edges, even at each vertex by the cube identity. Connect edges sharing a vertex. A fixed edge belongs to at most $10^{2m}$ connected sets of $m$ edges by tree walks. A component of size at least $m$ through that edge contains such a set. Choose $100q<1$. Thus in a specified region containing $N$ dual edges the chance of contact with such a component is at most $N(100q)^m$.

Here is a local correction of a winding sign. Set $m=\lfloor n/100\rfloor$. Each component of size less than $m$ lifts into a box of width at most $m+2$ in each axis, since a winding circuit needs $n$ edges. Fill its even dual edge chain by dual squares modulo two inside the box. Such a filling exists by contractibility. Choose it deterministically using only the component, for example with fixed coordinate orders in the lifted box. Identify these squares with primal edges. Multiply the original signs by $-1$ on the sum modulo two of all these corrections, leaving large components uncorrected. Each bounded region sees finitely many summands. The corrected face defects are exactly the large components by duality of boundary and coboundary.

The corrected product $H(y,t)$ along the whole first spatial circle at transverse coordinate $y$, time $t$, is determined within transverse and temporal distances $4m+10$ of that circle. A contributing component has an edge within $m+3$, and exploring at most $m$ edges suffices to accept it or discard it. Two such circles in the same layer with time difference at most $j+100m+100$ agree except with probability
$$
               \epsilon=C n^2(j+n+1)(100q)^m .                        \tag{4}
$$
Use a ribbon of spatial and temporal faces joining them and multiply the corrected face signs. This uses no independence of the defects.

## 4. Two private records

For integers $b\to\infty$ take $j=b\lceil e^{b^6}\rceil$, $n=j^2$, $a=D_0/j$ with fixed $D_0>0$ and $L=\lceil j^{1/3}\rceil$. Then $a\downarrow0$, $8an\to\infty$, and $b^5=o(\log j)$. Use $[0,L]$ and $[j-L,j]$, reflected at the second end. At each end independently draw two uniform residues $(u_1,u_2)$ modulo $b$. In **every** layer retain the active direction-1 traces with $y=u_2\pmod b$ and direction-2 traces with $x=u_1\pmod b$, at every strip row. Record the origin and angles $\arccos t_e$ quantized into equal intervals of length at most $e^{-j}$ with an even number of intervals. Antipodal signs permute the bins off null boundaries. These finite lists are functions of the corresponding raw wall links on grids aligned to the coarse lattice. They use no flags. Their input links have inclusion probability $1/b$ on active edges of the fine plaquettes, zero elsewhere, even conditional on the raw path. Thus for exterior unit tests $F,H$ one has $E[|FH|\mathbf1_{\rm included}]\le1/b$ by Cauchy. Two fresh placements on the **same** strip use disjoint raw links whenever both residues differ, probability $(1-1/b)^2$.

For one layer let $U=H(0,-10m-30)$ and $V$ its time reflection about $j/2$, so they are strictly exterior. Reflection preserves the corrected loop rule. Indeed any two fillings in the same lifted bounding box differ by the boundary of a dual three-chain there, whose primal gradient contributes nothing on a cycle. Use minimal coordinate boxes. By (4), $\Pr(U\ne V)\le\epsilon$.

Let $W$ be the exact retained angles in this layer at the first end with fixed origin. For the two exterior signs above,
$$
 \left|E[UV\mid W]-E[U\mid W]E[V\mid W]\right|\le
 \exp\{C n^2 e^{C b^2} \exp[-(L-1)e^{-C b^2}]\}-1=:\Delta .           \tag{5}
$$
Indeed each free edge belongs to one square box of side $b$ swept in time. Every spatial interaction containing a free edge uses free edges of only that box. For fixed walls the transfer across each box is a product of positive kernels with one-row weights and temporal factors in $[e^{-8\beta},1]$ per edge. Here is a direct cross-ratio proof. Omit final target weights which cancel. Stop one step before the target with the intermediate weights included. Given a starting state, after normalization this stopped path has transitions obtained by multiplying each temporal kernel by a positive function of its target and normalizing. Each dominates $h=e^{-C b^2}$ times a common probability, since there are at most $2b^2$ free edges. Thus the terminal distributions from two starts differ in total variation at most $(1-h)^{L-1}$ by coupling the common part. The final temporal factor also lies in $[h,1]$. Its means at the two starts differ in log by at most $(1-h)^{L-1}/h$. Comparing two targets doubles this bound. Multiply over at most $n^2$ boxes. The resulting cross ratio also holds for the joint density of past and future given $W$, since the remaining weights are one-sided. Integrate the cross-product comparison over an independent primed pair to bound the ratio to the product of marginals. This gives (5) even with the stationary vacuum factors at the exteriors.

For the finite record $A$ in this layer replace $\Delta$ in (5) by
$$
          \Delta'=\Delta+3(\exp[C n^2(L+1)e^{-j}]-1).
$$
At two exact realizations of the same bins the conditional densities of unretained coordinates differ by at most the exponential factor displayed, in either direction. Indeed the spatial log factors have bounded coordinate derivatives and $\log k$ has bounded angle derivatives by changing a single edge in an orbit representative. The product reference on the retained angles cancels. Use a finite segment extending past the support of the tests, with Perron weights on its end rows. The same bound controls each of the three conditional means and passes to their bin mixtures.

Define the list sign $Y$ to be the sign of $E[U\mid A]$, breaking zeros by the sign product along the first retained direction-1 circle at row zero. For the second list use the reflected rule $Y'$. From $E UV\ge1-2\epsilon$ and (5),
$$
 \Pr(Y\ne U)\le\epsilon+\Delta'/2,\qquad
 \Pr(Y\ne Y')\le 3\epsilon+\Delta'=:\eta .                         \tag{6}
$$
The first assertion uses $\Pr(Y\ne U)=(1-E|E[U\mid A]|)/2$. All estimates are uniform in the two origins, and $n^k\eta\to0$ for every fixed $k$.

## 5. Relative loss, whole regions and controls

In a chosen layer and at any fixed coarse $x_0$, multiply one distinguished fine link on each active direction-1 square at $x=x_0$ by $-1$ at every time. This preserves all temporal faces and (2), since a coarse square sees zero or two changes. The stationary law is invariant by Perron simplicity. It flips every winding sign in that layer and no defects. Both $Y,Y'$ change sign there, including ties. There is one independent choice in every layer. Hence for the event $C$ that **all** $n$ signs $Y$ are positive, and the corresponding $C'$,
$$
                p=2^{-n},\qquad \Pr(C'{}^c\mid C)\le n\eta.          \tag{7}
$$
Indeed the vector of discrepancies is unchanged by every simultaneous flip, so its law conditional on a particular first sign vector equals its unconditional law. This avoids dividing an absolute error by $p$. The same proof applies to a second private placement on the very same history and strip, using (6) through $U$. The disjointness probability is unchanged conditional on $C$. All cuts are **neutral under the ordinary fine spatial center** because each measured plaquette is contractible. The additional layer symmetries are particular to (2).

For any prescribed set of raw coordinates avoiding one such distinguished seam per layer, the entire set, jointly with the origins, is independent of the first sign vector by using those seams for the flips. In particular every fixed local window is exactly blind, even with all its times retained. Conversely let a stationary redraw preserve, in each layer, all active traces on a prescribed direction-1 winding corridor of transverse radius $4m+10$ about a fixed $y_z$, for times within $4m+10$ of $-10m-30$. Locations may vary by layer. This permits whole spatial blocks through all times, or even every coordinate outside the specified corridors. The initial and redrawn occurrences of $C$ differ with probability at most
$$
                      4p n(2\epsilon+\Delta'/2).                    \tag{8}
$$
In fact replace $Y$ in each layer by $H(y_z,-10m-30)$. These signs are unchanged by the redraw, and (4),(6) bound each error by $2\epsilon+\Delta'/2$. By the same flip argument, the two all-positive events differ with probability at most twice $p$ times the summed sign errors. Apply this at both marginals. A sequence of stationary updates may overlap and use different prescribed corridors at every step. Add (8) per step, then divide by $p$ to condition on the initial success. No conditional independence or bound on a pointwise pinned kernel is used. The argument needs a surviving wrap at each step and does not treat arbitrary geometry chosen after seeing the field.

For the full normalized transfer of (2), the first and second exterior signs $U,V$ give an even stronger spectral diagnostic. Every nonempty layer subset gives centered products of these signs with correlation at least $1-2n\epsilon$, by (4). Condition the first product on row zero and reflect at $j$. The resulting row function has norm at most one, belongs to the ordinary neutral sector, and has quadratic form under $R^j$ at least $1-2n\epsilon$ in the vacuum representation. The flips at **all** seam positions commute with each other and with $R$. Each product belongs to their simultaneous character space, odd at every position of each selected layer. Different subsets give distinct characters. Consequently there are at least $2^n-1$ orthogonal nonvacuum eigenstates of physical energy at most
$$
                  -\log(1-2n\epsilon)/(aj)\longrightarrow0 .
$$
Any previous finite wait at each cutoff leaves their normalized returns unchanged. Choose the eigenstates in these character spaces. A fixed local test on the vacuum misses a seam of every selected layer and is orthogonal to the eigenstate, even after time propagation. This gives collapse of the full cutoff edge without identifying these states in a local continuum space.

For a gapped control set $M=K=0$ at the same $\beta$. The normalized one-link convolution dominates $e^{-2\beta}$ times projection on constants, so its centered norm is at most $1-e^{-2\beta}$. Products and the commuting gauge projection preserve this upper bound. The same cut rule frozen from (2) still has mass $2^{-n}$ by the same seam transformations. Ordinary conditional independence across the inner rows gives
$$
       \phi\ge(1-2^{-n})[1-(1-e^{-2\beta})^{j-2L}]\longrightarrow1 .
$$
Both controls preserve temporal Wilson normalization and the fixed physical lag. The ordered gapless scalar test [WC104](wick104.md) concerns a different scaling and completion.

## 6. Search, scope and next test

At 99401bc4b read the slow-sector handoff, OS104, OF104, OW104, [RS104](critic104.md), [CL101](critic101-local.md) and the center comparison [TH44](theta44.md). Default-branch code search for “gauge holonomy Z2” returned no files. Open PR search for “mass gap sparse holonomy” returned an unrelated chirality consolidation. Sourav Chatterjee, [Wilson loops in Ising lattice gauge theory](https://arxiv.org/pdf/1811.09770), Theorem 6.1 and Corollaries 6.2–6.3, bounds fixed vortex events via a finite box, counting and a union bound with size-dependent constants. Here (3) needs explicit control for growing sets and uses the deleted-face sign expansion instead. Eric Dennis, Alexei Kitaev, Andrew Landahl and John Preskill, [Topological quantum memory](https://arxiv.org/pdf/quant-ph/0110143), around (11) and (55), separate homology from recovery paths and count long nontrivial walks in their noise model. Here the corrected event uses only small components of the actual space-time defects. Neither external theorem supplies (3) or (5).

[Finite tests](critic105.py) with [output](CRITIC105.txt) enumerate every marked subset in a two-row sign example, check orbit occupancy and the aligned walls, and compare two fillings. They check finite identities only.

This example rules out a relative lower based only on local blindness, disjoint readings, fixed range, gauge symmetry, temporal Wilson faces and such overlapping redraws, even among ordinary neutral cuts. To use the unchanged spatial Wilson weight, first test whether a neutral label can be recovered with small relative error after deleting **transverse cuts through every wrap**. The comparison exploits exact symmetry under the layer flips. A single such flip changes ordinary spatial plaquette terms, so the example gives no obstruction specific to ordinary Wilson dynamics. No continuum construction, nonzero matching, vacuum conclusion or positive physical gap follows.
