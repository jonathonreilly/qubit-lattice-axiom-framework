## Repo search

Row 1886, research at `b32bd7e26`. I searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, and `pr/10141` for strong-coupling cluster and character expansions, winding polymers, Wilson or plaquette activities, Kotecký–Preiss (KP), surface counts and the number 0.50212. I also searched the lane for closed surfaces, peeling, Kraft weights, Euler characteristic and Schur gluing.

- **CITED.** On main, `research/mass-gap/library/gap-sc-box.md`, Theorem SC, bounds the time-cover log difference by $|B|k(12800|\beta|)^{4k}/100$ for free spatial walls. `research/mass-gap/library/gap-seed-sc.md`, Theorems 1, 3 and 4, ports the count to periodic cubes and gives a seed and a transfer gap for $0<\beta<1/12800$. Its check is lane row 704. I reuse the periodic-cover argument.
- **CITED.** Main's `docs/PLAQUETTE_VALUE_DERIVATION_PROGRAM_SPECIFICATION_AND_BRACKET_REDUCTION_NARROW_THEOREM_NOTE_2026-06-10.md` §5 uses link-connected plaquettes with activities $\int\prod h_p$. Its SU(3) sufficient test is $\|h\|_\infty\le 1/[e^2\Delta(\Delta+2)]$, $\Delta=20$. On PRs 10114 and 10133, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/BFT_B.md`, lines 130–134, asks for tree decay of mixed differences of pinned cube densities. On PR 10134, `parts/hard-core--independent.md`, lines 419 and 893, studies the cost when a rough cube meets a block wall in the weak-coupling RG. Both use other activities. A narrower search for cube incompatibility, Hamilton paths in a Mayer sum, and forest overlaps found no matching result on the five refs, including PR 10141.
- **CITED.** In this lane, `library/gap-seed-sc-check.md` §1 gives the Schur gluing factor $d_j^{\chi}r_j^F$ on an orientable closed sheet. `library/gap-rtailsos-opus.md`, Corollary C5, gives a rooted Kraft sum with weight $5^{1-F}$ for degree-two surfaces. Its Theorem T6 pays for branched *odd* surfaces in a different expansion up to $6/25$. `library/gap-means-max-check.md`, check of NS, retains a negative projective-plane term. A positivity assumption on all surfaces would lose that example.
- **CITED.** The 8 November digest in `library/prior/repo-search-2026-11-08.md` covers thirteen port problems. Its soft-route plaquette witness is a lower bound at one time step. The row-specific prior file was absent. The item supplied no separate prior-work lines. The registry assigns the UV gas, the carry and other seed problems separately. I found no other owner for this bare activity estimate. The five-ref search also found no prior classification of all supports through eleven faces. A further search of all five refs and the lane for face-disjoint cumulants, plaquette-disjoint gases and face incompatibility found no matching estimate.

## Saved plan

1. Read the governing goal and finish rules. Check the band ledger, ladder, registry, and named finish rows for the exact target and any overlap.
2. Search all five refs and the outline index. Record the nearest statements and read the source ranges that define the required estimate.
3. Test a nonlocal character or polymer bound against the existing endpoint. Distinguish a sufficient convergence test from a limit of the theory. Track the purity readout separately.
4. Verify each constant and any tail estimate. Give the U(1), five-dimensional SU(2), and K7 readings. Record the change to the ladder.

## Inputs and scope

Paths beginning with `library/`, `parts/`, `lean/` and `ym4d-strong-cluster/` refer to the row's lane folder. The outline and account filenames are relative to the supplied source repository.

| Bare 4D SU(2) range | What the argument gives |
|---|---|
| $0<\beta\le1/6$ | **PROVED.** Full transfer gap at least $1/300$, uniform in the spatial volume. Neutral purity exceeds $457/625$ on cubes of side $512m$ for $m\ge2^{15}$. |
| $\beta\le4/7$ | **PROVED for part of the gas.** All regular sheets and all unions that split on forests fit the activity budget. A bound on the remaining branched supports would give the full gap here. |
| $\beta\le3/5$ | **PROVED for regular sheets.** The sum over their contacts fits the budget, including sheets of arbitrarily large area. |
| $\beta\le13/20$ | **PROVED for part of the regrouped gas.** Regular sheets fit the face-contact budget. Forest joins cancel exactly. A uniform estimate of $1/125$ per face on the specified remaining cumulants would suffice for the full gap and purity. |
| $\beta\ge4/3$ | **PROVED.** No choice of KP weights passes for the elementary link-connected gas. |
| $\beta\ge3/2$ | **PROVED.** The absolute connected log series of that gas diverges when all periods are at least 4096. |
| $\beta\ge20/13$ | **PROVED.** The same series diverges even with the shorter period bound of ten. |
| $\beta\ge2$ | **PROVED.** After exact regrouping by Haar cumulants, the new absolute series still diverges for periods at least 4096. Ordinary KP for this gas fails from $7/4$. |

In the character variable $t=I_2/I_1$, the large-torus obstructions need only $t\ge12/35$ for the link gas and $t\ge68/157$ for the face gas. Both fractions are below $5/11$. The Bessel bounds below give $t>5/11$ already at $b=2.14$, the lower end of the stated cell bracket.

**CITED.** The current strong edges are $b_*=0.50212460335\ldots$ on large untwisted tori (two planar periods at least $2^{72}+2$), and $219/500$ for clustering with all periods at least ten and either centre sign. The purity deductions use the untwisted transfer. The cell crossing in four dimensions lies in $2.14<\beta<2.15$. **GUESSED as a radius, UNVERIFIED.** Series approximants put a possible complex singularity near $|t|=0.47$. The lane reports a crossover near $b=2.23$ and a complex estimate near $2.2\pm0.32i$. The underlying series paper was not checked. See `library/gap-cell-thresholds-lit-grok.md` lines 18–29. See `library/gap-band-ledger-opus.md`, final two updates, `library/ladders/SU2.md`, and `FINISH.md`, rows 1837, 1838, 1844, 1840, 1854, 1858 and 1871.

**CITED.** Sussman and Alpoge, with Claude and Codex, `YM4_sketch_500.tex` at `31a47c543775`, lines 1150–1175, 1271–1326 and 1357–1373, prove the rooted logarithm bound given the incompatible-activity sum. They name the activity estimate as a separate input. Index locators are `library/sa-index/chunk-01.md` through `chunk-02.md` and `obligations.md` (5468–5494 and 19747–19772). CA-I, `theorem_0_complete_account_raw_I.tex` lines 20757–20782, 21849–21865 and 80178–80200, concerns the RG bracket, its core count and supplied parameter-free majorants. The estimates below concern elementary bare plaquettes.

## A necessary condition on the full absolute expansion

**PROVED by hand.** Write $h=w/\int w-1$, where $w(U)=\exp(\beta\operatorname{tr}U/2)$. A polymer $S$ is a nonempty link-connected set of distinct plaquettes. Its activity is $z_S=\int\prod_{p\in S}h(U_p)\,dU$. Polymers that share a link are incompatible, including a polymer with itself. Expanding $\prod_p(1+h_p)$ and taking connected components gives the partition function of this gas exactly. A used link of degree one forces $z_S=0$ by Haar integration. Take torus periods at least ten unless a larger period is specified.

A boundary of a unit cube has activity $c=\sum_{j\ge1}(j+1)^2 r_j^6\ge4t^6$, where $r_j=I_{j+1}(\beta)/I_1(\beta)$ and $t=r_1$. A $2\times1\times1$ cuboid has activity $s=\sum_{j\ge1}(j+1)^2 r_j^{10}\ge4t^{10}$. These are orientable spheres. Schur integration along a dual spanning tree forces a common label. The remaining index loops give the dimension to the Euler characteristic, two here. See `library/gap-seed-sc-check.md` §1 and Sussman–Alpoge `YM4_sketch_500.tex` (GL3–GL4), lines 2207–2239. Both inequalities discard only positive labels.

For any finite list of polymers, form its incompatibility graph on the *labelled occurrences*. Let $\phi$ be the usual alternating sum over its connected spanning subgraphs. For a distinguished root, $|\phi|$ is at least the number of spanning Hamilton paths starting at the root. To see this, partition connected edge sets by their breadth-first tree. Fix an order of the vertices and choose the least parent on the preceding level. Given a tree, the allowed extra edges are within a level or to an eligible, later parent on the preceding level. Every subset of these extra edges gives the same tree. Its alternating sum vanishes if there is any extra edge. Otherwise its sign is $(-1)^{n-1}$. For a tree that is a path starting at the root, every level is a singleton. It admits no extra edge. This proves the bound, including repeated polymer types.

Let $M_{ij}$ count incompatible translates and orientations of species $j$ at a polymer of species $i$, multiplied by the absolute activity of species $j$. For each ordering of the $n-1$ nonroot labels, consecutive incompatible choices give a path. Summing first over orderings cancels the factor $1/(n-1)!$ of a rooted term. Thus the rooted absolute sum at order $n$ dominates $(M^{n-1}{\bf1})_i$. For the unrooted log there is one additional factor $1/n$ and a sum over roots with their activities. In particular $Mv\ge v$ for some strictly positive vector $v$ implies divergence, even in finite volume. Indeed $M^{n-1}{\bf1}\ge v/\max v$, and the harmonic series diverges. This tests the actual absolute Mayer sum of this particular gas. Any test which proves its absolute convergence must pass it.

### Cubes and cuboids

**PROVED.** Every lattice link in a $1\times1\times l$ box, for $l=1,2$, lies on its surface. For two fixed box orientations let $a_i,b_i$ be their side lengths, with zero in a missing direction. In coordinate $i$ their closed intervals meet for $a_i+b_i+1$ integer offsets. Exactly two offsets give a point when both lengths are positive. If either is zero, every meeting gives a point. Subtract the product of the point counts from the product of the meeting counts. This counts each translate that shares at least one link exactly once. Periods at least ten keep all the counted offsets distinct.

Sum over the second orientation. Write $C$ for a cube and $R$ for a cuboid. For $C,C$, the same triple of axes gives $3^3-2^3=19$. Each of three other triples gives $4(3^2-2^2)=20$. For $C,R$, the same triple gives $3(4\cdot3^2-8)=84$. Each different triple gives $2\cdot4(4\cdot3-4)+6(9-4)=94$. There are three times as many cuboids as cubes, so reversing the count gives $366/3=122$. For $R,R$ the same triple gives $37+2\cdot40=117$. If the second triple omits the first long axis, the three long-axis choices give $48+48+45=141$. Each of the two other distinct triples gives $44+48+48=140$. Thus a lower matrix, in the order $C,R$, is

$$
 M=\begin{pmatrix}79c_1&366s_1\\122c_1&538s_1\end{pmatrix},\qquad c_1=4t^6,\quad s_1=4t^{10}.
$$

At $t=3/8$, $c_1>1/90$ since $2916\cdot90>262144$. Also $s_1>(1/90)(81/4096)>1/4560$. With $v=(15,23)$, the two lower row sums are $79\cdot15/90+366\cdot23/4560>15$ and $122\cdot15/90+538\cdot23/4560>23$. Thus the **absolute connected logarithm diverges for $t\ge3/8$**. The disconnected partition polynomial still exists.

For KP itself, allow a different nonnegative weight $a_X$ for every polymer. On any chosen species the inequality implies $a_X\ge\sum_{Y\not\sim X}|z_Y|e^{a_Y}\ge e\sum_{Y\not\sim X}|z_Y|a_Y$. Self-incompatibility makes these weights positive. If $Mv>v/e$, apply the inequality at an $X$ that minimizes $a_X/v_{\mathrm{species}(X)}$. This gives a contradiction, valid even when the weights vary with position. In the tests below $7/19>1/e$ since the exponential series gives $e>163/60>19/7$.

To return to bare coupling write $b=\beta$, $t=\langle x\rangle_b$ and $x=\operatorname{tr}U/2$. The derivative of $t$ is the positive variance of $x$. Put $R_n=I_{n+1}/I_n$. The Bessel recurrence gives $R_n=b/[2(n+1)+b R_{n+1}]$ and $R_n\le b/[2(n+1)]$. In particular $t\ge b/(4+b^2/6)$. These inequalities bound all the Bessel tails used below.

### A finite-box test with earlier neighbors

**PROVED.** Suppose the full absolute expansion converges on a torus. Restrict to any finite collection $D$ of objects and give each activity $-w_i$, with $0<w_i\le |z_i|$. The resulting independence polynomial $Q_D$ is positive. Its log series converges absolutely by domination. The exponential equals the polynomial by continuation from zero along the segment, including the endpoint by continuity. Every term of $\log Q_D$ has negative sign by the breadth-first identity. The same applies to every subset of $D$.

For $v\in D$ define $p_D(v)=1-Q_D/Q_{D-v}$. Deletion at $v$ gives $p_D(v)=w_v Q_{D-N[v]}/Q_{D-v}\in(0,1)$, where $N[v]$ includes $v$. Also $p_D(v)$ increases under addition of objects because $-\log(1-p_D(v))$ sums the positive absolute log terms that use $v$. Work in an embedded box and order the centres lexicographically, breaking ties in any fixed way. Retain just neighbors strictly earlier in their centre coordinate. Reflection through the centre of a root pairs its earlier and later neighbors. For a cube there is one cube at the same centre and no cuboid. For a cuboid there are at most two cuboids and no cube, since its two short axes are fixed by the two half-integer coordinates. Consequently the matrix of strict predecessor counts, times $w$, is bounded below by

$$
 L=\begin{pmatrix}39w_C&183w_R\\61w_C&268w_R\end{pmatrix}.
$$

For the finite-depth argument start with $G_0=(1,1)$ and set $G_{h+1}=\exp(LG_h)$ componentwise. At $v$ take the sites with earlier centres in the box together with $v$. If the box contains every predecessor path of length at most $h$ from $v$, then $p(v)/w_v\ge (G_h)_i$ for its species $i$. For the base case delete neighbors in the ratio $Q_{D-N[v]}/Q_{D-v}$. Each deletion multiplies by $1/(1-p)\ge1$. For the induction delete earlier neighbors in decreasing centre order. When $u$ is deleted, its entire strict past in the box is still present. Monotonicity and the induction at $u$ lower-bound this factor by $\exp(w_u(G_h)_{\mathrm{species}(u)})$. Multiplication gives the claimed next row. Tied centres can be dropped from the lower sum.

If $Lv_*\ge\rho v_*$ for $v_*>0$, use $\exp(x)\ge ex$ to obtain $G_h\ge(e\rho)^h v_*/\max_i (v_*)_i$. At $\rho=3/8$ we have $3e/8>1+1/64$ and $(1+1/64)^{64}\ge2$. Thus 512 steps amplify by at least $2^8$. For the shapes below, supports in contact have geometric box centres at most two apart in every coordinate. Paths of up to 768 steps fit inside a box of radius 1536 plus two links. Such a box embeds when all torus periods are at least 4096.

The cuboids also give a test with all six-face cubes removed. Their strict past still contains 268 cuboids. At $t\ge5/11$ the one-species entry is at least $1072(5/11)^{10}>1072/52^2>3/8$, using $(11/5)^5<52$. Now $w_R>1/676$ and depth 640 gives $p>2^{10}/676>1$. Periods of 4096 again suffice. This obstruction already applies at the bottom of the reported cell bracket. Indeed at $b=107/50$, $bR_3\ge b^2/(8+b^2/10)>1/2$ and $4+2b^2/13<11b/5$, giving $t>5/11$. Thus a proposed regrouping that removes only the cube species and preserves the cuboid activities and their mutual link exclusions would still fail there.

### Sharper limits from pairs of cubes

**PROVED.** Three species suffice to rule out KP from $b=4/3$, absolute convergence in large volume from $b=3/2$, and absolute convergence on every torus of periods at least ten from $b=20/13$.

Use a single cube $C$ and two types of unordered pairs. Type $D$ is the exterior shell of two cubes that share a square, including bent pairs. Its ten faces form a sphere of activity at least $s=4t^{10}$. Type $E$ is the union of the boundaries of two cubes sharing only a link. Each cube integral at fixed common link is constant by gauge invariance at its endpoints. Thus the activity of $E$ is the product of the two isolated activities. Put $c=4t^6$, so $E$ costs at least $c^2$. Each pair retains the union of the links of its two cubes. No two different pairs define the same support. In mod-two chains such an equality would give a three-cycle with at most four cubes. Each face of one cube of a nonempty three-cycle needs a second cube, and a distinct cube can cover only one of its six faces.

A cube has 18 square neighbors and 60 link-only neighbors. Each of its six faces belongs to three other cubes. Subtract these 18 and the cube itself from the 79 link contacts. To count the single cubes touching a pair $A,B$, subtract the number touching both from $2\cdot79$. The four entries in each row below count the overlap by the missing axis of the test cube, in order $x,y,z,w$. Coordinate reflections and axis permutations cover all cases. Take $A=[0,1]^3\times\{0\}$.

| Second cube $B$ | Missing-axis overlap counts | Cubes touching the union |
|---|---|---:|
| Parallel, shifted by one in $x$ | $10,8,8,10$ | 122 |
| Axes $x,y,w$, at $z=0$, no shift | $12,12,10,10$ | 114 |
| Parallel, shifted by one in $x,y$ | $4,4,8,8$ | 134 |
| Axes $x,y,w$, at $z=0$, shifted by one in $x$ | $6,8,6,6$ | 132 |

To reproduce an overlap count, intersect in each coordinate the offsets that meet $A$ and those that meet $B$. Exclude offsets with no unit interval in common with $A$ or none with $B$. Equivalently, start with the product of the meeting counts, subtract the two products for point contact and add the product for point contact with both. For example in the last row with missing $x$, the fixed $x$ coordinate must be 1. The three moving interval starts lie in $\{-1,0,1\},\{-1,0\},\{-1,0\}$ in $y,z,w$. If $y=0$, all four $z,w$ pairs work. For either other $y$ only $(0,0)$ works. With missing $y$ there are two choices of fixed $y$, two choices of moving $x$, and two allowed $z,w$ pairs at each $x$. With missing $z$ or $w$, there are four choices of the other moving starts when $y=0$, and one for each other $y$.

Let $K_T$ be the number of single cubes touching a root of type $T$. Then $K_C=79$, $K_D\ge114$, $K_E\ge132$. Each root touches at least $9K_T$ objects of type $D$ and $30K_T$ of type $E$. This follows by choosing 18 or 60 partners at each of its $K_T$ cubes and dividing by two. For a cube root there is a stronger count. There are nine $D$ and thirty $E$ objects per single cube in the torus. Double-count their contacts with single cubes. All single cubes have the same local count, also on rectangular tori of periods at least ten where the finite offsets embed. Consequently a cube touches at least 1026 objects of type $D$ and 3960 of type $E$.

For KP retain just the row lower bounds

$$
 (79c,1026s,3960c^2),\quad(114c,0,0),\quad(132c,0,0).
$$

At $b=4/3$, $t\ge9/29$, so $c>71/20000$ and $s>9c/1000$. For $v=(1,27/25,6/5)$ each row applied to $v$ exceeds $7v_i/19$. The optimized-weight argument above rules out every KP choice. For the absolute path test retain the full cube row and the two rows $114(c,9s,30c^2)$ and $132(c,9s,30c^2)$. At $b=20/13$, $t\ge195/557>7/20$ ($3900>3899$). Thus $c>11/1500$ and $s>3c/200$. Applying these three rows to $(1,6/5,7/5)$ gives more than $(1,6/5,7/5)$. The Hamilton-path proof applies on every torus of the stated size.

For the large-volume test use each single cube's centre as its position in lexicographic order on the infinite lattice. Distinct cubes have distinct positions. Give each pair the coordinatewise midpoint of the two middle positions among the single cubes that touch it. This point is strictly between those two in lexicographic order. All four union counts in the table are even. Thus exactly half the touching single cubes precede a given pair and none ties it. Translating adds the same vector to all positions. Inversion in a single cube centre exchanges its earlier and later pair neighbors, since it reverses the two middle positions. Drop all pair-to-pair entries. The strict predecessor rows are at least

$$
 (39c,513s,1980c^2),\quad(57c,0,0),\quad(66c,0,0).
$$

At $b=3/2$, $t\ge12/35$. Since $(12/35)^3>1/25$ and $(12/35)^4>1/75$, use $w=4/625$, $w/75$, $w^2$ as the three negative-activity magnitudes in the subbox test. With $v=(1,24/25,11/10)$ the row ratios are at least $39w+513(w/75)(24/25)+1980w^2(11/10)$, $57w(25/24)$ and $66w(10/11)$. Each exceeds $3/8$. The same depth-512 iteration forces $p_C\ge w\,2^8(10/11)>1$. Every support fits a box of side two in each coordinate, and intersecting boxes have centres within two. Compute the heights in the infinite lattice before restricting to the finite box. The same embedding works for periods of at least 4096.

### Regrouping by shared plaquettes

**PROVED.** There is an exact gas in which two polymers exclude each other only if they share a face. Its KP criterion fails from $b=7/4$. Its absolute log series diverges from $b=2$ for periods at least 4096, and from $b=21/10$ for periods at least ten. Hence this grouping also stops short of the cell bracket.

For distinct plaquettes in $S$, form their joint Haar cumulant

$$
 k(S)=\sum_{\pi\text{ partition of }S}(-1)^{|\pi|-1}(|\pi|-1)!
                         \prod_{B\in\pi}\int\prod_{p\in B}h(U_p)\,dU .
$$

Expanding the formal exponential gives the inverse identity $z_S=\sum_\pi\prod_{B\in\pi}k(B)$. Summing this over face sets gives the exact partition function as a gas of face-disjoint sets with activities $k$. Equivalently $k(S)$ is the coefficient of $\prod_{p\in S}y_p$ in $\log\int\prod_p(1+y_p h_p)\,dU$. If two nonempty parts have only a forest of common links, their partition polynomials factor for arbitrary sources by conditioning on that forest. Their joint cumulant vanishes. In particular the old link-only cube pairs disappear. On a regular connected shell any nonempty proper subset of its faces has a singly incident link. Thus every nontrivial partition in the cumulant formula gives zero. For the cube $C$ and the two-cube exterior shells $D$, $k$ equals their full positive activity. The lower bounds $c=4t^6$ and $s=4t^{10}$ still apply.

Count face contacts. A cube touches itself and 18 other cubes. A shell $D$ has ten outer faces, five from each constituent. For each constituent there are 15 other cubes across those five faces. No one of these cubes shares two faces with that constituent. The two lists have zero duplicates for a straight pair and four for a bent pair. For a straight pair a perpendicular cube meets its three-plane in at most one square, and a parallel cube cannot be a distinct face neighbor of both constituents. For a bent pair take the constituent triples $xyz,xyw$ with common $xy$ face at $z=w=0$. A duplicate must have axes $yzw$ at one of the two $x$ ends, or $xzw$ at one of the two $y$ ends. Each choice fixes a single cube. The number of single cubes touching $D$ is therefore $2+30=32$ for a straight pair and 28 for a bent pair.

There are three straight shells and six bent shells per single cube after dividing partner counts by two. Hence every cube has $3\cdot32+6\cdot28=264$ shell neighbors. For any $D$, start at any of its at least 28 touching cubes $X$. Of the 18 partners for $X$, at least 15 give another shell touching $D$. Forming a shell erases only the interior square. At most three partners can erase a specified square of contact. Divide by two because a shell has two constituents. This proves the row lower bounds

$$
 M_{\rm face}=\begin{pmatrix}19c&264s\\28c&210s\end{pmatrix}.
$$

At $b=7/4$ the Bessel recurrence gives $bR_3>1/3$, and hence $t>b/(4+3b^2/19)>39/100$. Use $c>7/500$ and $s>23c/1000$. Applied to $(1,5/4)$ the two row ratios exceed $7/19>1/e$. This proves KP failure. If $t^2\ge1/5$, then $c\ge4/125$ and $s\ge4/3125$. The row ratios on $(1,6/5)$ both exceed one. At $b=21/10$ one has $bR_3>1/2$ and $t>b/(4+2b^2/13)=1365/3041$, whose square exceeds $1/5$. The Hamilton-path bound gives the stated finite-torus divergence.

For the large-volume test give each shell the median height of its single-cube face neighbors, with the same midpoint rule as above. Of the 264 shells touching a cube, 132 precede it by inversion. Each shell has at least 14 earlier cube neighbors. There are also at least 42 earlier shell neighbors. Indeed for each earlier touching cube $X$, inversion in its centre pairs the 18 shells having $X$ as a constituent. Exactly nine precede $X$. At most three of these erase a chosen contact with the root shell. Dividing $14(9-3)$ by two gives the count. Thus the strict predecessor rows are at least $(9c,132s)$ and $(14c,42s)$.

At $b=2$ the recurrence gives $bR_3\ge10/21$ and $t\ge68/157$. Direct integer comparisons give $(68/157)^3>13/160$ and $(68/157)^4>7/200$. Take negative magnitudes $w_C=33/1250$, $w_D=(7/200)w_C$. For $v=(1,11/10)$ both row ratios exceed $371/1000$. Since $e>163/60$, each iteration amplifies by more than $1+1/128$. After 768 iterations $p_C\ge w_C 2^6(10/11)>1$. A path of this length stays within 1536 of its root in every coordinate. The box embeds for periods of at least 4096. All counts used only the two regular species. The proof leaves open regroupings that change the activities or exclusions of these shells.

## A sufficient bound for the full Wilson gas

**PROVED by hand.** For $0\le\beta\le1/6$ give each activity the extra weight $\exp(\eta |S|)$ with $\eta=1/1200$. The KP inequality holds with $a_S=|S|/12$. It holds uniformly on four-dimensional tori with periods at least ten. Fixed centre signs on the plaquettes are allowed. The proof below includes every support size. The same constants apply on the infinite time cover of a spatial torus.

Write $F=|S|$, $c_0=\int e^{\beta x}$ and split $h=o+v$ with $o=\sinh(\beta x)/c_0$ and $v=\cosh(\beta x)/c_0-1$. Both have zero Haar mean. Put $s=\sinh\beta$ and $u=\cosh\beta-1$. Then $|o|\le s|x|$ and $|v|\le u$ since $1\le c_0\le\cosh\beta$. Each used link needs at least two faces. An even number of incident faces must carry $o$, by changing the sign of that link. A plaquette twist changes only the sign of $o$.

Use the discovery order of `library/gap-rtailsos-opus.md` §§2 and 9. Start at a fixed face, of either type. At the least unprocessed link of a known face, let $D$ count the known incident faces. Record the as yet unknown incident faces and their types. Mark the link processed. A new face cannot contain a previously processed link. A connected typed support gives one complete record. At a step discovering $j$ odd and $k$ even faces, bound the even factors by $u$ and integrate the odd factors in that link. Hölder and Haar invariance give $s^j M_j$, $M_j=\int|x|^j$. The other three links in each new plaquette can have arbitrary values. At the first link include the root as well. Integrating in discovery order therefore bounds the whole integral, with the root moment $M_{j+1}$ in place of $M_j$ for an odd root. For an even root use $u$. This extends the cited peeling argument to the centered even face.

Set $A=33/40$, $X=3/7$, $Y=3/80$ and $H=1+Y$. Give each allowed label weight $A^D X^jY^kM_j$. At each link the weights sum to at most one. If an odd number of known faces is odd, the largest row has $D=1$. If that number is even and $D\ge2$, the largest row has $D=2$. At $D=1$ with an even root face the empty choice is forbidden. The three respective upper bounds are

$$
 A(5M_1 XH^4+10M_3X^3H^2+M_5X^5),\quad
 A^2(H^4+6M_2 X^2H^2+M_4X^4),\quad
 A(H^5-1+10M_2X^2H^3+5M_4X^4H).
$$

Here $M_0=1$, $M_2=1/4$, $M_4=1/8$, $M_6=5/64$. The odd moments $M_1,M_3,M_5$ are $4/(3\pi),8/(15\pi),32/(105\pi)$. They follow by integrating the density $2\sqrt{1-x^2}/\pi$ on $[-1,1]$. For hand bounds insert $\pi>25/8$, $H^2<1077/1000$, $H^3<1117/1000$, $H^4<1159/1000$, $H^5<1203/1000$. The three rows are then less than $999/1000, 995/1000, 62/100$, respectively. For an odd root, replacing $M_j$ by $M_{j+1}$ gives a first row less than $61/100$ by the same bounds. The even-root first row is at most one.

If $F_o,F_e$ count the two types, the discovery labels omit the root once and $\sum D=3F+1$. Consequently the sum of absolute activities through a fixed face with $F\ge N$, multiplied by $e^{lF}$, is at most

$$
 B_N=C(q e^l)^N,\qquad
 C=\frac{(61/100)X+Y}{A}<\frac4{11},\qquad
 q=\max\left(\frac{s}{A^3X},\frac{u}{A^3Y}\right)<\frac{23}{33},
 \qquad l=1/12+1/1200.
$$

Indeed the weights of the finished records sum to at most one by induction over the remaining links. Divide their product out of the bound on the integral. A root of type $o$ gives the factor $X/A$ times the improved first row. A root of type $v$ gives $Y/A$. Each other factor is contained in $q^F$ with the root included in this power. For the numerical inequalities, the positive Taylor series give $s\le36/215$ and $u\le6/431$ from the ratio of successive terms at $1/6$. These are bounds on the infinite tails. The bound with $q=23/33$ has $q e^l<1$.

Each root polymer with nonzero activity uses at most $2F$ links. The sum at one link is at most three times the fixed-face bound. Indeed each support using that link has at least two of its six incident faces. Thus the part of KP per root face from $|S'|\ge12$ is at most $6B_{12}<336/4125$. Here $(23/33)^{12}<1/75$, by $(23/33)^3<339/1000$, and $e^{12l}=e^{101/100}<14/5$ (use $e<11/4$ and $e^{1/100}\le100/99$). Zero-activity polymers may be dropped from the gas.

### The small supports

**PROVED.** Slice a support at the midpoint of a unit slab perpendicular to axis $i$. If this slice is nonempty, its transverse edges form a graph of minimum nonzero degree two. Its vertices correspond to used $i$-links. Hence it contains at least four edges. Any four make a unit square. A five-edge section is impossible in the lifted grid because a four-cycle has no chord, and the fifth edge would have a free endpoint. On the tori in this note any support of size at most sixteen misses a slab in each direction and lifts into a box. Indeed meeting every slab in a direction costs at least four faces per slab. Cut at one empty slab in each direction. A link-connected support in the lift crosses each slab between its coordinate extremes. At each end, horizontal plaquettes must cover the end cross section. A span of $L$ steps therefore costs at least $4L+2$ faces.

**Complete list through eleven faces.** With all spans at most one and at most three active axes, the only support is a unit cube shell. Otherwise all four axes are active. Their four slice sizes count each face twice. Since $2F\le22$ and five is impossible, at least one slice consists of just a square rim. Each end is a subset of the six facets of a transverse unit three-cube. Across an edge away from the rim, either both adjoining end facets are present or neither is present. The five facets other than the cap form a connected face-adjacency graph even after removing the four rim edges. Thus all five have the same occupancy. Each rim edge needs an end face. The only possible ends are the cap alone, the other five facets, or all six. Four faces are vertical, so the two ends together have at most seven. Their sizes must be $(1,1)$, $(1,5)$, or $(1,6)$, in either order. These give a cube, a bent pair shell, or that shell with its middle face kept.

A span of two at $F\le11$ gives two square cross sections, since a larger section costs at least six and the ends need two faces. At most three horizontal faces remain. Both end caps must be present and stand alone. Without the cap at an end, four different squares would be needed to cover its four edges. An extra end face has at least three edges off the rim, each needing another end face. The middle layer must cover the symmetric difference of the two rims. Distinct rims differ on at least six edges. Thus they coincide and the only optional middle face is that square. These are a straight pair shell and that shell with its middle face kept.

Thus the nonzero sizes through eleven are six, ten and eleven. Every ten-face support is a two-cube exterior shell and every eleven-face support keeps its middle face. In each family there are 36 unordered pairs per site and twenty used links per pair. Exactly $36\cdot20/4=180$ supports of each size contain a given link. All counts above include the straight and bent orientations.

Write $H_b=e^b-1\le b/(1-b/2)\le2/11$ for $b\le1/6$. The positive maximum of $|h|$ dominates the negative one because $c_0\le\cosh b$. Also $\int |h|\le b M_1+b^2 e^b/4<b/2$. Expand $e^{bx}=1+bx+R$, where $0\le R\le b^2 x^2e^b/2$, and use $\int|R-\int R|\le2\int R$. Any five distinct faces have independent Haar holonomies for class-function integrals. Every nonempty subset has a singly incident link by the six-face minimum. Integrate at such a link and repeat. Thus a size-ten or eleven activity costs at most $H_b^5(b/2)^5\le66^{-5}$, also for centre signs. These terms together cost at most $2\cdot360(14/5)66^{-5}<1/100000$ per root face after weighting.

For the cube use (GL4). With $b\le1/6$, $r_1\le1/24$ and $r_j\le r_1(b/6)^{j-1}$ for $j\ge1$. For $F\ge6$ and $b\le3/5$, $\sum_{j\ge1}(j+1)^2r_j^F\le(401/100)t^F$ by the bound $((j+1)/2)^2\le4^{j-1}$ and the sum $4\sum_{k\ge0}(4\cdot10^{-6})^k$. A cube has twelve possible positions through a given link. Its weighted cost per root face is at most $24(14/5)5(1/24)^6<1/100000$. Adding the three size ranges gives less than $1/12$. This proves the stated KP bound.

### Transfer gap and neutral purity

**PROVED given the cited Wilson transfer identity.** Let $B$ be a periodic spatial box with $V$ sites, all periods at least ten, and $m\ge10$ the time period. Write $T_B$ for the untwisted positive transfer and $\lambda_0$ for its simple top eigenvalue. The marked log series, with factor $e^{\eta\sum |S|}$, has absolute sum at most $(4/11)6Vm$. Apply the rooted KP bound of the outline and sum over the root polymers. The preceding fixed-face bound with $N=1$ gives a sum less than $4/11$ per face.

For the trace identity, integration of time links inserts vertex gauge averaging between layers. On gauge-invariant functions the transfer is one-link convolution on each spatial bond, multiplied on both sides by the square root of the spatial weight. Nonnegative character coefficients make that convolution positive as an operator. Their sums at the identity are finite, so it is trace class. The full transfer also has a strictly positive continuous kernel on the compact finite box, giving a simple top eigenvalue. These arguments apply to the circle and to the mixed positive-coefficient weights below. See Sussman–Alpoge, `YM4_sketch_500.tex`, lines 2315–2335 (GL8), and `library/gap-transfer.md` §§2–4.

Compare periods $m$ and $km$. Connected clusters of total size less than $4m$ give equal contributions to $\log Z(m)$ and $k^{-1}\log Z(km)$. This is the time-cover argument of `library/gap-seed-sc.md` §2. There is an empty time slab modulo $m$ because each occupied slab costs at least four faces. Cutting there gives an injective lift, preserves every Haar integral and incompatibility, and gives $k$ lifts of a marked configuration. One can choose the first empty slab in the order of the $m$ residues to reverse the correspondence on the cover. The one-face normalization cancels as well. The two remaining absolute tails are bounded by the marked sum times $e^{-4\eta m}$. Let $k\to\infty$ using $Z(km)=\operatorname{Tr}T_B^{km}$. This proves

$$
 0\le g(m;B)=\log\frac{\operatorname{Tr}T_B^m}{\lambda_0^m}
 \le \frac{48}{11}V m e^{-m/300}.
$$

At fixed $B$ each excited eigenvalue obeys $(\lambda_i/\lambda_0)^m\le e^{g(m;B)}-1$. Taking $m$th roots gives a transfer gap of at least $1/300$ lattice units in every such box. At $b=0$ the transfer has rank one. Simplicity makes each normalized positive centre translate equal to the positive vacuum vector, so the vacuum is neutral. Hence $\operatorname{Tr}(P_0T^{2m})\ge\lambda_0^{2m}$ and $\operatorname{Tr}(P_0T^m)\le\lambda_0^m e^{g(m;B)}$. The card's purity is at least $e^{-2g(m;B)}$. On $B=(512m)^3$, $2g<2^{31}m^4e^{-m/300}$. This decreases for $m\ge2^{15}$. At $2^{15}$ it is below $2^{31+60-109}<1/4\le\log(4/3)<\log(625/457)$. Thus every such box has neutral purity **above $457/625$** at this fixed bare coupling. The transfer and card definitions are `library/gap-purity-crux-card.md` §1 and `lean/gapchain/GapChain/Purity.lean`, lines 25–29.

## Which activities can be paid above the existing edge?

Call a sheet regular here if every used link belongs to exactly two faces and the faces are link-connected. Vertices may touch. **PROVED.** At $b\le3/5$, for every root $T$ of nonzero activity, the sum over incompatible regular sheets satisfies

$$
 \sum_{S\not\sim T\,;\ S\ {\rm regular}} |z_S| e^{l_* |S|}<\frac{54}{1000}|T|,
 \qquad l_*=\frac1{18}+\frac1{1800}.
$$

This pays for every area, every topology and every label on these sheets. It leaves at least $|T|/800$ in the KP budget $|T|/18$. At $b\le4/7$ the same sum is less than $13|T|/500$.

Schur orthogonality forces one common label on the sheet. Split a point of contact into its vertex-link cycles. Link integration supplies $1/d_j$, each face supplies $d_j r_j$, and a closed index line at a split vertex has absolute trace at most $d_j$. For an orientation reversal use the unitary equivalence with the dual SU(2) representation. Its intertwiner and its inverse have norm one. Thus the absolute factor is at most $d_j^\chi r_j^F$. The split complex is a single closed surface by face connectivity, so $\chi\le2$. The bound $|z_S|\le(401/100)t^F$ follows from the previous geometric series. This includes nonorientable supports without assigning them a positive sign.

For the large-area tail use Corollary C5 of `library/gap-rtailsos-opus.md` §2, checked in `library/gap-rtailsos-check-astra.md` §1. With one prescribed face the sum of $5^{1-F}$ is at most one. With a prescribed adjacent pair the sum of $5^{2-F}$ is at most one when their decoder starts with both faces known. Every step either closes a degree-two link for free or selects one new face from at most five. If the sheet shares a face with $T$, choose that face. Otherwise choose a shared link and two of the at most four incident faces outside $T$. There are at most $2|T|$ choices of link. For $F\ge18$ the contribution per root face is at most

$$
 \frac{401}{100}\left(\frac15+\frac{12}{25}\right)(5t)^{18}e^{18l_*}.
$$

A separate consequence of the one-face count is $\sum_{S\ni p,\,F\ge N}|z_S|\le(401/500)(39/40)^N$ for regular sheets alone, $N\ge6$ and $b\le4/5$. At this endpoint (GL4) gives $t\le39/200$, and the geometric representation bound still holds with $b/6\le2/15$. This estimates the tail by area. KP also charges every contact with a root.

For the small areas use a slice count. A finite regular sheet is a mod-two cycle, hence has even area. To see the parity, push the cycle one coordinate at a time into a coordinate plane by adding elementary cube boundaries. The projection remains a cycle. At a line it vanishes, and each cube added six faces modulo two. The earlier slab bound applies to its lifts. Let $L$ be its maximum coordinate span. Up to area sixteen, $1\le L\le3$. The following numbers bound the sheets of each area through one fixed link, including all orientations.

| $F$ | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---:|---:|---:|---:|---:|---:|
| Upper count $K_F$ | 12 | 0 | 180 | 2,000,000 | 70,000,000 | 2,200,000,000 |

If $L=1$ the support lies in a unit four-cube. Its mod-two two-cycles are generated by the boundaries of the eight three-dimensional facets, with their total sum zero. To see the generation, project the cycle into a facet along one axis, adding the side three-cubes over its horizontal faces. Any residual two-cycle in the facet is either empty or its boundary. There are at most $2^7$ choices per cube and eight cubes through the link. The count at ten is exact by the small-support classification.

For $L=2,3$ choose a maximal axis. Let $H_i$ be the horizontal face sets at levels $i=0,\ldots,L$. The vertical plaquettes in slab $i$ project to the mod-two boundary of $H_0+\cdots+H_i$. This follows from even link incidence, starting at the bottom. The $H_i$ therefore determine the sheet, their mod-two sum is closed, and there are at most $h=F-4L$ horizontal face occurrences. Enclose the projection in a transverse $L\times L\times L$ box. Its placement at a fixed projected endpoint costs at most $(L+1)^3$ choices. Including the choice of axis and the bottom time gives at most $4(L+1)^4$ placements.

For $L=2$ the box contains 36 square positions. If the mod-two sum is empty, each used position occurs at two of three levels. There are at most $\sum_{j=0}^{\lfloor h/2\rfloor}\binom{36}{j}3^j$ records per placement. If it is nonempty, $h\le8$ and the small-support proof forces a unit cube boundary. It has eight possible placements. Assign one of three levels to each of its six faces. At $h=6$ this costs at most $8\cdot3^6$. At $h=8$ multiply by at most $1+36\binom32$ to permit an extra pair. The same description overcounts a third occurrence of a boundary face. For $L=3$, $h\le4$ and the sum must be empty. There are 108 square positions and seven nonempty even subsets of four levels. The count is at most $\sum_{j=0}^{\lfloor h/2\rfloor}\binom{108}{j}7^j$ per placement. Inserting $h=F-4L$, adding $1024$ for the unit four-cube, and omitting $L$ with $4L+2>F$, gives the three large entries of the table. For example at sixteen the $L=2$ count is at most $324(4,969,864+635,688)$ and the $L=3$ count is at most $1024(1+756+5778\cdot49)$. These are overcounts. No catalogue of surfaces or unbounded numerical tail enters the proof.

The short-sheet cost per root face is at most $2(401/100)e^{16l_*}\sum_{F\le16}K_Ft^F$. At $b=3/5$, monotonicity and the Bessel recurrence give $t\le4/27$ through $R_2\ge b/(6+b^2/8)$ at this endpoint. Use $t\le3/20$ for the short powers. The five nonzero $10^6 K_F(3/20)^F$ are bounded above by $137,7,260,205,145$. Hence the short sum costs less than $17/1000$. The tail costs less than $37/1000$ since $(20/27)^3<41/100$ and $e^{18l_*}<14/5$. At $b=4/7$ the same Bessel bound gives $t\le17/120$. For the short powers $t\le1/7$ suffices since the five $10^6K_F/7^F$ are less than $103,4,145,104,67$. For the tail use $(17/24)^3<356/1000$. The two costs together are less than $13/500$. All inequalities are rational comparisons after the displayed exponential bound.

**PROVED, branched supports at $b\le4/7$.** Include every polymer that can be split into face-disjoint regular sheets, ordered so that each sheet meets the preceding union in a forest of common links. A forest may have several components. Integrate the private links of a sheet at fixed common links. The conditional integral is invariant under independent gauge changes at the vertices. Every assignment on a forest can be gauged to the identity by walking out from one vertex of each component. The conditional integral is therefore constant, equal to the isolated activity. Remove the sheets in reverse order. This proves exact factorization even when several shared links take part in the branching.

Use $a=1/36$, $\eta_*=1/1800$, so $l_*=2a+\eta_*$. At nonnegative weights $|z_S|e^{(a+\eta_*)|S|}$ for regular sheets, the preceding $13/500$ bound verifies the rooted-tree test with weight $a|S|$, since $13/500<1/36$. A union that touches a test polymer $T$ has a first sheet touching $T$ and a spanning tree of contacts between sheets. Summing over all such rooted trees overcounts every split union. Distinct labeled orderings of an unordered family cancel the tree series factorial. The root estimate bounds all the descendants of a sheet $S$ by $e^{a|S|}$. A last sum over its contacts with $T$ thus costs at most $13|T|/500$. This single budget includes individual regular sheets and arbitrary chains of forest gluings.

There are also branches with a cycle of common links. For example take two cubes with a common face and keep that face. Its activity is $\int h(g)(h^{*5}(g))^2\,dg$. Indeed the other five faces of each cube form a disc with boundary $g$. Its convolution series has coefficients $d_jr_j^5$. This is the three-disc gluing of `library/gap-kappa-order.md`, line 60. In the untwisted model the Clebsch–Gordan rule gives the positive term $12t^{10}r_2$ (two label-one caps and the label-two middle). The upper bound, also with centre signs, is $\|h\|_\infty(401/100)t^{10}$ by Cauchy–Schwarz on the caps. At $b\le3/5$, $e^b<2$ and $t\le3/20$. Each square lies in four cubes. There are $6\binom42=36$ unordered pairs per site and twenty used links per pair, hence 180 pairs per link. At most $360|T|$ meet $T$. With $e^{11l_*}<2$, their total costs less than $|T|/50000$.

**Open estimate.** At $b=4/7$, remove both families just paid for. For every root $T$ of nonzero activity it suffices to prove

$$
 \sum_{S\not\sim T\,;\ S\ {\rm remaining}} |z_S|e^{(1/36+1/1800)|S|}\le |T|/800.
$$

Indeed $13/500+1/50000+1/800<1/36$. This would give a transfer gap of at least $4/1800$ and large-box neutral purity by the same time-cover proof. For that implication one also needs a uniform fixed-face sum. Every support containing a face touches a unit cube containing that face. KP at this root gives the fixed-face bound uniformly in the torus. **ARGUED.** This is a more restrictive test than existence of a gap. It controls absolute weights at every area and every root. A change that groups cancellations before taking absolute values changes the test. I have no summable bound on the remaining branch cycles. Localizing a common link by a gauge rotation works on a forest. On a cycle the holonomy is still integrated, as the explicit three-disc term illustrates.

### A smaller remainder after exact regrouping

**PROVED.** In the gas with activities $k(S)$ take $b\le13/20$ and $l_*=1/18+1/1800$ as above. At any fixed plaquette the whole sum of $|k(S)|e^{l_* F}$ on regular sheets is less than $47/1000$. A regular sheet has $k(S)=z_S$. A forest join of two nonempty parts has $k(S)=0$.

For the regular sum use $t<4/25$ from $t\le b/[4+b^2/(6+b^2/8)]$ at the endpoint. The bound $(401/100)t^F$ on each sheet still holds since $b/6<2/15$. Through one fixed plaquette the short counts are at most $K_F/3$. To see the factor, count translated sheet incidences. A regular sheet with $F$ faces has $2F$ links. There are six faces and four links per site. All short sheets lift, so the counts for any orientation agree even on a rectangular torus. In units of $10^{-6}$ the five nonzero $K_F(4/25)^F$ are less than $202,13,564,505,406$. Use $e^{16l_*}<14/5$. The weighted short sum per plaquette is less than $64/10000$. At $F\ge18$ the one-face Kraft count gives at most $(401/500)(4/5)^{18}(14/5)<406/10000$. This proves the assertion.

The two cubes with their common middle face kept also have $k(S)=z_S$. Their eleven faces cannot contain two disjoint nonzero moment blocks, each of which needs at least six faces. Each plaquette belongs to 66 such supports by the count $36\cdot11/6$ per orientation. Their weighted sum at one plaquette is less than $66\cdot2(401/100)(4/25)^{10}<1/100000$, using the three-disc bound above and $e^{13/20}<2$.

Thus a second explicit open estimate for the **full** Wilson theory, now at $b=13/20$, is

$$
 \sup_p \sum_{\substack{S\ni p\\S\ {\rm remaining}}}|k(S)|e^{l_*|S|}
 \ \le\ 1/125 .
$$

Here the sum omits regular sheets and the eleven-face family just paid for. By the complete small-support list it starts at twelve faces. Forest joins vanish identically. The three charges $47/1000+1/100000+1/125$ total less than $1/18$. Multiplication by $|T|$ bounds every root's incompatible-activity sum since only shared faces count. Every nonzero $k(S)$ is link-connected and has no singly incident link, by independence and the defining partition formula. The same time-cover proof would then give a uniform gap of $1/450$ and the neutral purity bound on large boxes. The displayed $1/125$ bound is open.

### A direct attempt at the branched remainder

**PROVED, for one proposed majorant.** Keep only the fundamental label on each face. On a nonzero support the used link degrees are $2m_e=2,4,6$. Resolve the Haar integral at each link into pairings of its matrix entries. The resulting bound is

$$
 |z_{\rm fund}(S)|\le (2^{1/3}t)^F\prod_e {\rm Cat}_{m_e},
 \qquad {\rm Cat}_1=1,\quad {\rm Cat}_2=2,\quad {\rm Cat}_3=5 .
$$

For the normalization, the fundamental matrix entries are linear forms in a uniform real unit quaternion. Their even moment is the sum of all pairings of their bilinear inner products, divided by $4\cdot6\cdots(2m+2)$. This follows by taking an isotropic real Gaussian, applying one-dimensional Gaussian integration by parts repeatedly, and dividing by its radial moment. Schur integration of two entries gives half a product of the two invariant antisymmetric tensors. Thus each paired inner product supplies twice that tensor product and each full pairing has coefficient $1/(m+1)!$. Inverse link matrices use the same unitary tensor to identify the dual. Contracting around each resulting vertex cycle gives absolute trace at most two. With $V'$ cycles, the bound for this pairing is $t^F2^{V'-F}\prod_e 2^{m_e}/(m_e+1)!$, since $\sum m_e=2F$. At a site the pair of lattice rays at a face corner determines its plaquette. A vertex cycle therefore has at least three corners. Length one would reuse a ray in a corner, and length two would repeat the same face. Hence $V'\le4F/3$. Multiplying the factors by the $(2m_e-1)!!$ pairings gives the three Catalan numbers.

Try to sum this bound by a discovery weight $A^D X^j{\rm Cat}_{(D+j)/2}$ for each legal label, allowing all local even completions. This is the same two-parameter counting rule as in the positive proof, now with a price for each resolved link. The $D=6$ closing row forces $5A^6\le1$. The five single discoveries at $D=1$ force $5AX\le1$. The per-face capacity $A^3X$ is therefore at most $5^{-4/3}$. The majorant needs $2^{1/3}t\le A^3X$, so it requires $t^3\le1/1250$. At $b=1/2$ one already has $t\ge12/97>1/10$. This rules out that particular upper-bound certificate even in the fundamental sector. It identifies the cost of charging a six-fold link at its worst local value. The estimate does not rule out counting a whole connected set of branch links at once.

One cancellation can be checked without a majorant. If two cubes share just one link, the conditional Haar integral on that link is constant on each side, for arbitrary face source parameters. The partition function on their union factors. The log has zero mixed coefficient even though its ungrouped expansion charged both the pair and the union. Regrouping before taking absolute values can therefore change the obstruction.

## Other weights and dimensions

- **PROVED, four-dimensional compact U(1).** The full positive proof works for $b\le1/9$. For $x=\cos\theta$ under uniform angle the moments satisfy $M_j^{\rm circle}=(j+2)M_j^{\rm SU(2)}/2$, by integration of the circle density. For $j\ge1$ the factor is at most $(3/2)^j$. Replace $s$ by $(3/2)\sinh b\le\sinh(1/6)$ in the discovery proof, including the odd root. For a short support $\int|h|\le b(2/\pi+b e^b/2)<1/12$. The cube activity is $2\sum_{k\ge1}(I_k/I_0)^6<3(1/18)^6$, by the same positive Bessel series. Its budget is still below $1/100000$. The time-cover gap and purity follow with the same constants on the zero electric-flux sector. In the converse direction a cube costs at least $2t_U^6$ with $t_U=I_1/I_0$. Since $t_U\ge b/(2+b^2/4)$ and increases with $b$, at $b=1$ the path row $158(4/9)^6$ already exceeds one. Absolute Mayer convergence fails for $b\ge1$ in this gas.
- **PROVED, five-dimensional SU(2).** There are eight faces per link. The full positive test holds at $b\le1/16$ with $A=3/4,X=3/10,Y=1/40$. For the three discovery rows use the sum $A^D\sum_j\binom{8-D}{j}M_j X^j(1+Y)^{8-D-j}$ with the required parity, subtracting $A$ at the even singleton. The largest odd row is at $D=1$, the largest even rows at $D=1,2$. They are below one by $M_1<43/100$, $M_2=1/4$, $M_3<18/100$, $M_4=1/8$, $M_5<1/10$, $M_j\le1/8$ for $j\ge6$. Here $q\le1/2$ and $C\le(X+Y)/A=13/30$ with the root bounded by its supremum. The six-face minimum follows from the slab and two end faces in any dimension. Put $a=1/6$, $\eta=1/1200$. The whole KP load per root face is at most $8(13/30)2^{-6}(14/5)<a$. This gives the gap $1/300$. The same trace estimate holds with ten plaquettes per site and $C=13/30$, so purity exceeds $457/625$ on $(512m)^4$ for $m\ge2^{16}$ by the same decreasing exponential. For the converse, a unit cube has 187 incompatible cubes. According as their axis triples have three, two or one axis in common, the counts are $19$, $6\cdot20$ and $3\cdot16$. The path row at $b=3/2$ is at least $748(12/35)^6>1$. The absolute expansion fails from this coupling up.
- **PROVED, four-dimensional K7.** Put $w=\exp(bx+\alpha x^2)$, $\alpha=4\beta_A/3\ge0$. Use $r_j=\int w\chi_j/[(j+1)\int w]$ in both sphere activities and both obstruction tests. Nonnegative character coefficients follow by expanding the exponential with nonnegative coefficients in the fundamental character and using the tensor-product rule. At $\beta_A=0$ this gives the Wilson row. At each fixed $b>0$, $r_1$ increases strictly with $\alpha$. Conditioning on $y=|x|$ gives the mean of $y\tanh(by)$ in the tilt $e^{\alpha y^2}$. Its derivative is a strictly positive covariance of increasing functions. Thus both walls occur no later than on the pure slice. The absolute expansion already fails for $b\ge3/2$ at $\beta_A=1/2$, and for $b\ge7/5$ at $\beta_A=9/10$.

For the last two numbers, replace $e^{\alpha y^2}$ by $1+\alpha y^2$. Their ratio is increasing in $y$, so this lowers $r_1$. If $Z=\int e^{bx}$, the lower bound is $(Z'+\alpha Z''')/(Z+\alpha Z'')$. Integration by parts against the SU(2) density gives $Z''=Z-3Z'/b$ and hence $Z'''=(1+12/b^2)Z'-3Z/b$. The bound exceeds $3/8$ if

$$
 t\left[1+\alpha(1+12/b^2)+9\alpha/(8b)\right]>3(1+\alpha)/8+3\alpha/b.
$$

At $(b,\alpha)=(3/2,2/3)$, $t\ge12/35>141/412$, the required ratio. At $(7/5,6/5)$ insert $t\ge210/649$ in the same inequality. At fixed $\alpha$ the derivative in $b$ is again a positive variance. At $b=0$ all odd labels vanish, but the cube still costs at least $9r_2^6$. A budget using the fundamental label alone misses this sector.

A small explicit positive K7 region is $2b+4\beta_A/3\le2/109$. Indeed $\|h\|_\infty\le e^{2b+\alpha}-1\le1/54$ by the range of the exponent. In the untyped discovery proof choose $A=2/3,X=1/8$ and bound all discovered factors by their supremum $\epsilon$. Even with eight incident faces the two maximal rows are $A[(1+X)^7-1]<1$ and $A^2(1+X)^6<1$. Then $q=\epsilon/(A^3 X)\le1/2$, $C=X/A=3/16$. With $a=1/6$, $\eta=1/24$ the whole load per root face is bounded by $8C\,2^{-6}e^{5/4}<1/6$. The positive transfer follows from the nonnegative character coefficients and the strictly positive continuous Wilson-type kernel on the compact finite box. The cover argument gives a gap of $1/6$ and large-box neutral purity in this neighborhood. All the positive regions here are at fixed bare couplings. None supplies a step on the calibrated trajectory.

**PROVED for the face-cumulant gas.** For U(1) the same two regular species have lower activities $2t_U^6,2t_U^{10}$. At $b=6/5$, $t_U\ge30/59>1/2$. Both rows of $M_{\rm face}$ on $(1,1)$ exceed one already at $t_U=1/2$. In five dimensions a square belongs to six cubes, giving 30 face neighbors per cube besides itself. A straight shell has $2+50=52$ single-cube contacts and a bent shell has 48. The same four bent duplicates are the cubes containing one distinct outer face of each constituent. Such a cube must lie in the four-plane of the pair, since the two faces use three axes there or are opposite parallel faces there. There are three straight and twelve bent shells per cube. A touching constituent has at least 25 partners preserving one specified contact. The row lower bounds are therefore $(31c,732s)$ and $(48c,600s)$. When $t^2\ge1/6$, use $c\ge1/54$, $s\ge1/1944$ and apply the rows to $(1,6/5)$. Both row ratios exceed one. At $b=15/8$, the elementary Bessel bound gives $t\ge240/587$ and $6\cdot240^2>587^2$. Hence the regrouped absolute series fails for $b\ge6/5$ in four-dimensional U(1), and for $b\ge15/8$ in five-dimensional SU(2), on tori of periods at least ten. In K7 replace $t$ by $r_1$ in the four-dimensional rows. Monotonicity in the adjoint coupling carries over every pure-slice obstruction.

**PROVED control on interpretation.** Set the temporal plaquette coupling to zero and leave a common spatial coupling $b$ in four-dimensional Wilson theory. The transfer is the outer product of the square root of the spatial weight with itself. It has rank one and neutral purity one. For large enough spatial $b$ a single spatial cube already has activity $c\ge4t(b)^6>1$, since the density proportional to $e^{bx}$ concentrates at $x=1$. Its repeated occurrences make the absolute log diverge in both gases. This anisotropic example separates the physical readout from either absolute-series condition. For a neutral spectator with transfer $S$ and projector $P_0\otimes I$, the purity acquires the exact factor $\operatorname{Tr}(S^{2m})/(\operatorname{Tr}S^m)^2$. A spectator $S=I_2$ divides it by two. The Wilson proof uses the trace of the specified Wilson model throughout.

## Proof and replay

The results labeled **PROVED** are hand arguments in this research note. Their inputs are normalized Haar integration, Schur orthogonality, the Bessel recurrence, the rooted cluster bound and the cited finite-box transfer identity. The contact counts come from interval intersections or face incidence. The series tails come from a convergent geometric bound or a labelled discovery tree. Every threshold comparison uses the rational bounds printed above. No computer calculation discharges a proof step. The cited older endpoint has its own kernel receipt in the band ledger.

`ym4d-strong-cluster/check.py` is a secondary replay. It constructs individual lattice links and faces for the contact counts and uses Python integers and fractions for the inequalities. On this laptop its syntax was checked. Row 1883 held the numeric lock, so the replay was skipped. There was no Lean kernel run for this note. To reproduce the supplemental check, acquire the numeric lock specified in `FINISH.md`, then run the following command in the lane folder and release the lock. It uses one process and checks its peak resident memory against 1.5 GB.

```sh
env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 nice -n 10 python3 -I -B ym4d-strong-cluster/check.py
```

## Ladder update

**CITED strong endpoint.** The large untwisted-torus edge stays at $0.502124603354\ldots$. The edge for clustering on all tori with periods at least ten stays at $0.438$. The gain in each endpoint is **zero**.

**PROVED here.** The full bare polymer estimate gives a gap of $1/300$ through $b=1/6$ and the required neutral purity on large boxes. In the face-cumulant gas the explicit budget reaches $13/20$ for regular sheets and the eleven-face branches. All forest joins cancel. A bound of $1/125$ per plaquette on the remaining branched cumulants, starting at twelve faces, would extend the physical endpoint to $0.65$ on this route. That estimate stays open. The two absolute series already diverge on large tori at $b=3/2$ and $b=2$, respectively, before the cell bracket. A further regrouping or a signed estimate would have to supply its own convergence proof. This row adds zero calibrated cutoffs and grants no scientific status.

RESULT: Strong endpoint gain 0. Full gap and purity through β = 1/6 by this expansion. Regular sheets and specified branches reach β = 0.65 after regrouping. On large tori the two absolute expansions fail from β = 1.5 and β = 2, below the cell threshold.
