# Repo search

Codex repair, row 2182, based on `aae04c65d`. The lead's five-ref search recorded in row 2165 found no bare Wilson bound of this strength. The November 8 digest covers earlier RG work. I checked main at `8b11ae2bb`. The September 7 spatial-loop note, lines 64–73, assumes a small geometric activity, and `research/ym4d/library/out-pi.md`, lines 326–336, prices tile walks at one scale. On PR 10114, `MASS_GAP_LOCAL_BLOCK_ASTRA.md`, lines 106–149, uses the fundamental Bessel ratio for one transfer step. On PR 10133, `MASS_GAP_CW_CROSSOVER_ATTACK.md`, lines 209–229, leaves its counting input open. Its `RTARGET.md`, lines 716–725, and `CODEX_REVIEW_STEP.md`, lines 134–139, concern the soft Hessian. The lead also searched PRs 10134 and 10141. These results supply no full rooted price. The row-specific prior file is absent. The closest registry entries, PRINT-GAS and TWO-PER, concern different questions. Row 2181 checks row 2180's obstruction.

Row 2178, checked by row 2179, supplies the former endpoint and three tail sectors. Claude Fable 5.2's row 2180 gives an interpolation inequality and identifies the missing excess-visit range. Row 2177 checks the six-step obstruction of row 2176. The target is full rooted KP for the bare Wilson SU(2) measure, with row 2165's consequences, on every even rectangular four-torus of minimum period 26, every plaquette sign and every real coupling through $17/20$. A smaller endpoint must exceed $808825368/10^9$.

The source index (`library/sa-index/`, chunks 01, 02, 05, 07, 18, `obligations.md` and the CA-I 4.12–4.19 index) locates the following inputs at revision `31a47c543775`. Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the KP hypothesis and logarithm bounds in `YM4_sketch_500.tex`, lines 1271–1284 and 1302–1318, the Bessel normalization at 2210–2239, the logarithm comparison at 5468–5479 and tree Haar disintegration at 7660–7681. The gas estimate at 19747–19754 and `theorem_0_complete_account_raw_I.tex`, lines 22645–22664, assume activity bounds. The latter file writes the Wilson action at 43103–43107. The new constants below come from the lattice counting and the indicated predecessor certificates. No numerical constant from Balaban's papers enters this proof.

**Result.** The written proof gives full rooted KP through $|\beta|=812812054/10^9$. At $17/20$ the proof pays all blocks with $D\ge K/7$ and two further sectors at $x=21/100$. Here $K$ counts strands, $m$ counts walk occurrences, $D=K-N_s$ counts visits in excess of the number $N_s$ of occupied selected links, and $h_0$ counts the binary-cycle and double-face pieces. The last section specifies the remaining sum. This is research text awaiting independent review.

## Falsifier specified before running

1. At $x=209/1000$, test the many-visit estimate at the lower edge $D/K=1/13$ with one long walk. Even grant the raw walk sum its limiting free fugacity $1/5$. If $(5x)^{13}(2t_0/3)>1$, with $t_0=1+(17/20)^2/24$, the single factor per excess visit cannot buy this density at that price. Test separately whether a two-piece junction requires two independent rooted piece charges. If its incidences permit a connected encoding using one charge per join, derive its range with the true pairing and copy weights.
2. For full KP, test a root exploration that charges only links available for further attachment. At the existing rational witness first require the resulting upper price to decrease strictly on a family of known weight (start with fundamental cubes). Then test the tilted Bessel inequality and a strict rooted margin at a coupling above the old endpoint. A smaller upper price alone does not pass the endpoint test. At $17/20$ the older first-return and six-step poles are excluded by rows 2179 and 2177.
3. Prove any improved bound for the actual visit product on the full torus family, with the multiplicity conventions of row 2165. For a failed $17/20$ test record the first inequality still needed and its numerical threshold. Only closed computations accepted by the Lean 4.36.0 kernel enter the proof.

The kernel accepted the first test in `Falsifier.lean`. In particular a strand price of 0.209 cannot follow from the free rate and one uniform visit discount at density 1/13. The piece graph does have a stronger incidence bound. Give each double face its own pair and decompose the odd faces into disjoint minimal binary cycles as in row 2178. Join two pieces when they meet at a selected link. A component contains whole walks because their faces meet at selected links. Its total complementary mark vanishes because it consists of complete pieces. Minimality forces this graph to be connected. At a vertex with $s$ visits at most $s$ pieces are incident, since each has even incidence and uses at least two ends. Gluing the initially distinct pieces at that vertex reduces the number of components by at most $s-1$. Summing gives $h_0\le D+1$. In particular the two-piece junction requires one joining incidence. The selected-link connectivity also reduces the price of the rooted piece tree below.

### Test of a different parity count

A face whose two selected sides meet at a physical site belongs to the four-face square patch centred at that site. A consecutive run around that patch can cross to the opposite selected link along either of two routes. Switching between them changes the physical complementary mark by the boundary of the entire patch. The test is whether these boundaries have extensive independent rank on the periodic graph, and whether the resulting savings on antipodal crossings pay the bare fugacity. Test the generic two-site-cell incidence matrix in characteristic two before using any rank assumption. A rank deficiency must be charged explicitly. For any scalar bound derived from this decomposition, require its continuation radius to exceed the tested fugacity and its full planted price to fit the KP inequality. A numerical transfer test serves only as a guide.

GUIDE. The 32 complementary-link residue rows against the sixteen patch centres in a two-site cell had rank 16 at one specialization to the 256-element field. This tests generic rank only. In the run decomposition the transitions inside one patch are forced after a direction is chosen. A half turn changes the patch bit. At $x=0.209$, weighting antipodal runs by 0.6 and adjacent runs by 0.97 gives a scalar return between successive patch entries below one in the numerical test. The next requirements are independent patch columns on every physical torus, weighted parity bounds for repeated use of one patch, and rooting when there is more than one walk.


## A prescribed physical mark above the old pole

Use Carbon and Neon's link colours and row 2165's two-colour graph. By the verified symmetries of row 2174 it suffices to describe the pair of colours 0 and 1 on the lift. The same affine change carries rectangular periods to a permutation of those periods. Write $P_v$ for the four plaquettes whose selected sides meet at the site $v$. In the projected graph their four edges form a square on the four selected links at $v$. Its complementary mark $B_v$ is the physical eight-link perimeter of the two-by-two patch. The other projected edges join parallel selected links. At each selected link there are two incident squares, one at either endpoint, with two arcs each, and two parallel arcs. This follows directly by drawing the two pairs of opposite selected rays at a site. A continued run of parallel edges has one possible continuation after its first edge.

**Independent patch boundaries.** Choose an integer cut independently and uniformly on each coordinate circle. Keep a patch if its centre lies off both extreme coordinate levels in each of its two directions. Its entire perimeter then has a common lift to the cut box. Order link midpoints by a generic positive linear form with distinct coefficients. For a patch in plane $ij$ with coefficient of $i$ greater than that of $j$, the unique highest midpoint is $v+e_i+e_j/2$. These highest midpoints are distinct among kept patches. Indeed, in the colour formula, writing $h=\sum_k v_k\bmod2$ and $b=\bigoplus_{k:v_k\ {\rm odd}}J(k)$, the colour on an axis $i$ through $v$ is $i\oplus hJ(i)\oplus b$. The linear map $J$ has $J^2=I+J$ and $J^3=I$. For colour pair 0,1 the two selected axes thus differ by 1 at even sites and by $J(1)=2$ at odd sites. The direction $j$ and the parity of the lower endpoint $v+e_i$ of the highest link determine $i$, then $v$. The largest leading row in any putative relation cannot cancel. The kept columns $B_v$ are independent over $\mathbb F_2$. Each patch is kept with probability at least $\gamma=(12/13)^2$ for every allowed rectangle. This written pivot argument replaces the finite-field GUIDE and also applies to winding words.

**Run decomposition.** In an oriented word, fix the ordered maximal runs in squares, their centres, entrance and exit links, and the intervening oriented parallel steps. The choice of direction and number of laps in one run can now be summed without changing the endpoints or the nonbacktracking junctions with other runs. For one specified adjacent exit of a square, the sum is $(z+z^3)/(1-z^4)$. Relative to the one-edge route the two parity sums are $(z+z^7)/(1-z^8)$ and $(z^3+z^5)/(1-z^8)$. Switching parity adds $B_v$. The larger fraction is $p=(1+z^6)/[(1+z^2)(1+z^4)]$. For the opposite exit the sum is $2z^2/(1-z^4)$ and exactly half lies in either parity. A return to the entrance has sum $2z^4/(1-z^4)$. We may forget its parity after conditioning on its choice.

Fix the skeletons of any number of words, including their locations, before imposing a prescribed **total** physical mark. At a given patch write $a$ for the number of opposite exits and $b$ for the number of adjacent exits. Conditional on every discarded patch and on every same-entrance run, the total mark prescribes at most one vector of parities for the kept patches. A kept patch with $a>0$ thus costs an extra factor at most $1/2$. When $a=0$ its factor is at most $p_b=[1+(2p-1)^b]/2$, from multiplication of the parity biases of the independent run choices. The upper bound is valid for each set of cuts. Taking the geometric mean over cuts gives factors $(1/2)^\gamma$ or $p_b^\gamma$, respectively. This uses independence of the columns within a fixed cut. No independence between the random retention of different patches is needed.

For the visit cost at a patch, distinguish the three selected vertices of each opposite run (its two ends and one intermediate vertex), and the two ends of each adjacent run. A visit distinguished by a given patch is counted only once there because consecutive maximal runs in that same patch must be separated by a step outside it. At a given selected link the marked incidences of each of its two patches form a subset of the actual visits. If there are $s$ visits, the sum of the two within-patch excesses above the first appearance is at most $2(s-1)$ when $s\ge1$. A patch has just four vertices. Consequently the actual product is at most
\[
 \prod_v \rho^{(3a_v+2b_v-4)_+/2},\qquad
 \rho=687/1000 .
\]
This follows from row 2165's $g(s)\le\rho^{s-1}$. Unmarked junctions can be discarded. For a linear word count its initial and terminal vertices as separate visits when they occur at separate times. The conversion to cyclic and rooted words is given below.


Put $z=421/2000$, $A=617/1000$, $B=964/1000$. The combined parity and visit factors at a patch are at most $A^aB^b$. If $a=0$ check $b=1,2$ directly. For every $b\ge2$, $p_b\le p_2$, and each further adjacent run costs at most $\rho\le B$. If $a>0$ check $(a,b)=(1,0),(2,0),(1,1)$. In the range $3a+2b\ge4$ any further opposite run costs at most $\rho^{3/2}\le A$ and any further adjacent run at most $\rho\le B$. The comparisons use $2^{-\gamma}<554/1000$. All fractional-power comparisons have positive bases and are raised to integer powers in **Patches.lean**.

One square at a specified entrance has total discounted exit mass
\[
 Q=\frac{2B(z+z^3)+2Az^2+2z^4}{1-z^4}.
\]
Between square runs there is one other square if there is no parallel step. With a positive parallel stretch there are two choices of first parallel step, one continuation at each later parallel step and two choices of exit square. Thus the ratio is $Q(1+4z/(1-z))<999/1000$. Before the first square and after the last, a possibly empty parallel segment costs $J=1+2z/(1-z)$. From a specified starting link, for any prescribed physical mark, the mass of open paths is bounded by
\[
 C=J+2J^2 Q/[1-Q(1+4z/(1-z))]<2100 .
\]
The visit product here includes both endpoints of the open path. To use a cyclic word with specified first oriented face, remove that face. The remaining open path has exactly the original cyclic junctions, counted with multiplicity, including its two endpoints. Add the removed face mark to the prescribed mark and charge $z$ for that face. Dropping end and reversal constraints only enlarges this bound. This proves a uniform prescribed-mark estimate through the full interval of densities in the question for a singleton block. It applies also to a last walk at a fixed nonzero mark, and to any number of skeletons whose anchors are fixed in advance. No free-mark middle norm occurs in this estimate.

## A multiwalk sector at the target

For many walks the anchors must be counted. Here is a sum that includes their locations. Set $B_0=1/10000$, $\delta=1/250000000$ and $z_1=z(1-B_0)^8$. For every allowed root the sum over minimal zero-mark blocks at $z_1$, additionally weighted by $\delta^m$, is at most $B_0$. The walk weights in this statement are $4z_1^n/j$ and include the actual $g$ product and all copy factorials.

For a nonsingleton block form the graph of walk occurrences, joining two whenever their complementary supports meet. A split disconnecting this graph would give zero total mark on each component and violate minimality. Choose a spanning tree, oriented away from a walk through the root. Pin and orient one face on each walk, through the root or the complementary link of attachment to its parent. The at most twelve oriented faces through either kind of root cover both cases. Temporarily delete each pinned face as above. In a parent's fixed skeleton give its pinned face and each single parallel step two attachment slots, one for each complementary side. Give each square run eight slots, the complementary links of its whole patch. These slots cover every possible true parent contact, including choices of long runs. Order the child list at each slot. Every admissible block has at least one record, and from an expanded record the unoriented multiset is recovered. Dropping $1/j$ and the inverse multiplicity factorials enlarges the upper sum. The factor four per walk is retained.

At fixed skeleton tree all child positions are now independent of the unrevealed within-square choices. Apply the **joint** prescribed-mark estimate above, imposing a single mark for the entire tree, equal to the mark of the collection of pinned faces. The visit-factor bound also uses the total visits across the tree. It leaves the product of per-run discounted sums, with no further mark dependence. To see the price at $z_1$ without interchanging this estimate with attachments, let $L$ be the number of pinned faces, parallel steps and square runs in the tree. Every expansion has $K\ge L$. Passing from $z$ to $z_1$ gives a factor at most $(1-B_0)^{8L}$, while the tree has at most $8L$ slots. Assign these factors locally, one factor $(1-B_0)^8$ for each token. If the rooted child mass is at most $B_0$, the list at each slot costs at most $(1-B_0)^{-1}$. The normalized factors therefore pay for all children. The remaining per-walk bound is $12\cdot4\delta z C<B_0$, also at a selected root. This proves the claim by finite-depth induction on the factorized skeleton sum and monotone convergence. Pure square laps, pure parallel windings, identical walks and repeated contacts only increase the overcount.

In particular at $x=21/100$ the entire sector $16384m\le K$, **with arbitrary $D$**, has mass at most $B_0\eta^N$ for $K>N$, where $\eta=9999/10000$. At $x=209/1000$ the same statement holds for $4096m\le K$. Indeed $(\eta z_1/x)^K\ge\delta^{-m}$ in the indicated sectors by the exact comparisons in Patches.lean. At $N=15000$ this is less than $1/40000$. This includes positive excess densities at and above $1/13$ even when the row-2180 piece budget fails. The restriction concerns the number of walks, not the number of excess visits.


## Distinct cubes at a retained link

The second falsifier passes already on the boundary of a fundamental cube. All its faces retain at least three sides in the base forest. If the cube is offered at each retained side, every offer after the first is redundant in the exploration of row 2165. The same multiplicity can be removed in the incompatibility sum. These are two separate sums.

For a link set $E$ write $d_C=|E\cap E'(C)|$ for every elementary three-cube $C$ and $L(E)=\sum_C(d_C-1)_+$. Each link belongs to twelve cubes, so $0\le L(E)\le12|E|$, with increase at most twelve per added link. For a base-forest support $S$ of $F$ faces,
\[
 L(E'(S))\ge (16/3)F.
\]
Indeed let $n$ be the number of its faces on $C$. If $n=1,2,3$, at least $3n-\binom n2$ distinct retained sides are present, since two faces share at most one edge. For $n=4$ at most one cube edge fails to lie in their union, and for $n=5,6$ none does. At most three of the twelve cube edges have the fixed colour, since that colour occurs six times on the faces, twice per edge. Thus for $n=4,5,6$ at least $8,9,9$ retained sides are present, respectively. In all cases $d_C-1\ge4n/3$ when $n>0$. Each face belongs to four three-cubes. This proves the displayed inequality.

At a proposed endpoint $\beta_0$ put $R=(\beta_0/4)/(1+\beta_0^2/24)$, $h=4R^6$, $f=4x^6$ and write $c$ for the one-block budget including a positive reserve $b=x^{14}$. Use
\[
 a(X)=(c-b)|E'(X)|-h L(E'(X)).
\]
We require $c-b>12h$ so this price and its increment on adding a link are nonnegative. In the positive comparison gas use at least the fundamental cube atom $4r(\beta_0)^6$ on every elementary cube throughout the coupling interval by topping up just its fundamental term at lower couplings. This term is bounded by the corresponding walk of six strands at $r(\beta_0)$. All remaining positive terms are bounded by the ordinary row-2165 comparison at the same ceiling $r(\beta_0)$ and $t_0$. Gauge invariance makes the fully integrated coefficients equal in every forest gauge. A cube stays connected in any forest, by the mod-two boundary argument of row 2159. Thus each charged comparison cube weighs at least $h$.

In the block exploration the full ordinary list at a retained pop has weight at most $\rho_* c$ for a selected link or $c$ otherwise, using $\rho_*=687/1000$ per selected acquisition as permitted by the visit-product inequality. The quantitative estimate below uses the smaller $\rho_0$ throughout the same argument. At a pop exclude blocks touching earlier popped retained links. The first such pop already acquired all remaining copies of any such block. This rule applies to the remaining children, irrespective of the planted block. Every cube containing the present link and an earlier popped link now deletes a distinct singleton of weight exactly $f$ from the one-block list, with comparison factor $\rho_*$ at a selected pop or one at a complementary pop. Thus we can subtract at least $\rho_* f$ per such cube from the exponent of the list of children. The list uses its actual one-block weights as in rows 2159/2165; a bound on that list by a scalar does not turn the deleted atom into an assumption about an extremizer. Redundant offers through the same physical cube delete exactly $d_C-1$ candidates when $d_C>0$. The normalized exploration still has mass at most its planted mass $P$, by the exponential series at each pop, truncation and monotone convergence.

It follows that on an eligible support the sum of the external charge $a+b|E'|$ and the pop charges is at most
\[
 \kappa c F-(h+\rho_*f)L(E')\le
 [\kappa c-(16/3)(h+\rho_*f)]F,\qquad
 \kappa=2+7(1+\rho_*)/10 .
\]
Here $E'_s\le7F/10$ and $E'_u\le F$ are row 2159's bounds on nonzero supports. Once this nonnegative bracket is absorbed into the $K\ge F$ strands, the sum through any retained link of the charged comparison activities is at most $P<c-b$. To pass to all incompatible polymers of a test support $X$, sum its link-root inequalities. Each comparison cube was counted $d_C$ times if $d_C>0$, with weight at least $h$. Subtracting its repeated counts gives a bound by $a(X)$, including the exponential margin $b|E'|$ on the child activity. For an extension of the base forest, fewer supports remain connected, the coefficient on a surviving support is unchanged and $a+b|E'|$ is increasing in the footprint. Hence the single-root bound passes to the extension. Apply the cube subtraction there with its own retained links to obtain its full KP inequality as well.


For the smaller endpoint the free-mark first walk still needs a bound. A further test uses the ten-step first-return event of row 2178. Its pending events must have their birth sites on one *past walk*. I will use a backward maximum over actual predecessor paths to replace the sum of separate spatial maxima. A folded board is enough for an upper bound. The test is a strictly smaller upper value than 137/100, together with the same martingale endpoint argument. A change here only enters the smaller-coupling calculation.

## Pairings and the winding loss in the piece estimate

There are two gains even in the piece representation. For face multiplicities $k_p$, temporarily label their copies. Compatible nonbacktracking pairings of these copies at the selected vertices give all walk multisets with those multiplicities. The action of $\prod_p\mathfrak S_{k_p}$ permutes the labels. The stabilizer of a multiset consists of rotations through periods of each walk and permutations of equal walks. A reflection of a projected cyclic word that preserves the projection would either exchange the ends of a fixed edge, impossible for a projected edge between distinct vertices, or fix a vertex and reverse over the same face there, contradicting nonbacktracking. Thus the orbit with primitive power indices $j$ and multiplicities $n_\ell$ has size $\prod_p k_p!/\prod_\ell j_\ell^{n_\ell}n_\ell!$. Keeping the power and copy divisors in the walk sum divides the labelled pairing count by $\prod_p k_p!$.

Give half of each face factorial to each selected end. For $s$ visits there are $2s$ slots on at most six faces. Ignoring the restriction on same-face partners bounds the local factor by
\[
 t_0^{s-1}\,{\rm Cat}_s
     \big/\sqrt{\prod_{p\ni v}k_p!}
 \ \le\ (\sqrt5\,t_0)^{s-1}.
\]
For fixed sum, the factorial product is smallest when the six counts differ by at most one, by moving a unit from a larger count to a smaller one. The Catalan numbers for $s=1,2,3$ are $1,2,5$. Starting at $s=3$, adding two slots to the balanced counts multiplies their factorial product by at least four. The successive Catalan ratio is strictly below four. The resulting ratio after division by the square root is at most two. This proves the bound at all valences, including large spins. At fixed profile use the largest permitted $4^m$ when bounding a restricted sector. This makes the loss per excess visit $\sqrt5\,t_0$ in place of row 2180's $4t_0$.

Row 2178 gives the grid corner update at $z_g=6/25$. There is a cheaper winding update on the torus. At a highest-coordinate-sum vertex of the partial odd boundary, a positive odd edge must wrap a cut since a nonwrapping edge would end at a higher boundary vertex. If one exists, use **that edge** for the one-face update, with at most five missing incident faces at weight $1/5$. Otherwise all odd rays point down along distinct axes and the grid rule works, even on a top coordinate level. Every face inserted by the exceptional update therefore crosses an actual cut in one of its two directions. For independent uniform cuts this has probability at most $2/26$. If $C$ is a minimal target containing the prescribed first face, choose its admissible record deterministically. Every nonroot face's log-weight averaged over cuts is at least $\log(6/25)+(1/13)\log(5/6)$. The target determines a record, different targets have different records, and the terminal record weights at each fixed cut sum to at most one. Jensen and summation prove the torus estimate at every $z_c\le(6/25)(5/6)^{1/13}$:
\[
    \sum_{C\ni p} z_c^{|C|-1}\le1 .
\]


For a concrete bound on the remaining profiles choose $z_c=2366/10000$, $v=2363/10000$, $\delta_p=1/2000$, $B_p=1/1000$ and $\eta_p=999/1000$. In the tree of pieces, attach the children **only at selected vertices**. The selected-contact connectivity proved above permits this. A piece of $k$ strands has at most $k$ selected vertices by even incidence, including a pair of identical faces. As in row 2178, use ordered child lists at those vertices. With $v/(1-B_p)\le z_c$ and $\delta_p(6z_c+6z_c^2)<B_p$, induction gives total $\delta_p^{h_0} v^K$ price at most $B_p$ for connected piece multisets through any physical root. The first factor of six covers all initial face choices even at a complementary root. The deterministic decomposition of the face multiplicities determines a piece multiset and that multiset gives the multiplicities back.

There is also an ordinary-walk bound at $u=19965/10^5$ with multiplier $\lambda=15/8$ per walk. Let $S$ be twice row 2178's ordinary finite coefficients up to half-length 28 at $u$, plus $2d_{29}u^{58}/(1-25u^2)$. This is the same collision comparison with every visit discount dropped. With the root and multiplicity conventions of row 2165 the enlarged minimal block series costs at most $\lambda S/(1-2\lambda S)<60$. Each intermediate choice may be any walk through the prescribed residual link. For $H(x)=x/(u\eta_p)$, the sector
\[
 \lambda^m\rho^{-D}\ge H(x)^K
 \tag{1}
\]
therefore costs at most $60\eta_p^N$ beyond $K>N$. In particular this pays **all** $D\ge K/8$ at $x=209/1000$, and all $D\ge K/7$ at $x=21/100$.

For a block failing (1) the factor $4^m(\sqrt5\,t_0)^D$ is at most $H(x)^{89K/40}$. This follows from $\lambda^{89}\ge4^{40}$ and $(\sqrt5\,t_0)^{40}\rho^{89}\le1$ at $t_0=1+(17/20)^2/24$. At $x=209/1000$ this factor times $x^K$ is at most $\eta_p^K\delta_p^{h_0} v^K$ whenever $512h_0\le K$. At $x=21/100$ the sufficient condition is $4096h_0\le K$. The kernel bounds $2000^{1/512}$ and $2000^{1/4096}$ by $1015/1000$ and $10019/10000$ respectively. Within a fixed profile all admissible pairings in this sector satisfy the same bound on $4^m$, so summing them costs only the local Catalan factors proved above. Consequently the union of (1) and this few-piece sector costs less than $1/45000$ for $K>15000$. At $x=21/100$ the union with the separate few-walk sector costs at most $1/45000+1/40000$. These are upper bounds, with intersections counted at most once if combining with the previously priced sectors.

## Quantitative rooted price

The distinct-cube charge can be sharpened while retaining its individual selected and complementary weights. Put $w_s=h+\rho_0 f$, $w_u=h+f$, with $h=4R^6$ as in the rooted price and $\rho_0=68502/100000$ for this interval. A cube meeting at least one face of $S$ saves at least the sum of $w_e$ on its retained links in $E'(S)$, less $w_u$. This removes the first possible offer and counts all the remaining ones in the two sums just proved. Other cubes give a nonnegative saving.

Write $n_C=|S\cap C|$ and let $p_C$ count its retained edges shared by two of those faces. Then $p_C\le2(n_C-1)$ when $n_C>0$. For $n_C\le4$ use $p_C\le\binom{n_C}{2}$. At $n_C=5$ the missing face removes four shared edges. At $n_C=6$ the three fixed-colour cube edges are on different axes because the two distinct transverse changes in the colour formula give different colours to all four parallel edges. Row 2159 separates different hole axes by more than three, so at least two of these three links are fixed. This bounds $p_C$ by ten. Hence the number of cubes containing at least one support face is at most $4F-\sum_C p_C/2$.

At a retained link $e$, let $d$ be its face degree and $p_e$ the number of unordered perpendicular pairs of support faces there. Each pair determines just one cube. Of the six incident faces, three pairs are opposite. For $d\ge2$ the maximum of $p_e$ is $\binom d2-(d-3)_+$, since one first takes a face from each new pair. This gives $p_e\le1+11(d-2)/4$ for $2\le d\le6$. `Price.cubeCases` checks these scalar cases and the preceding six bounds by $n_C$. Summing the known face incidences within every cube, subtracting a repeated shared edge and subtracting the first offer gives a total saving at least
\[
 \sum_{e\in E'}[\,4d w_e-(w_e-w_u/2)p_e\,]-4Fw_u
 \ \ge\ \sum_{e\in E'}(7w_e+w_u/2)-4Fw_u.
\]
Here $w_u/2\le w_e\le w_u$. The last comparison at $d=2$ is equality after inserting the upper bound on $p_e$. The coefficient of $d-2$ is positive. After this subtraction the coefficients of $E'_s,E'_u$ are still positive. Inserting $E'_s\le7F/10$ and $E'_u\le F$ gives the improved per-face exponent
\[
 Y=\kappa c-\frac{49}{10} w_s-\frac{77}{20}w_u,
 \qquad \kappa=2+\frac7{10}(1+\rho_0).
\]
Monotonicity of the resulting base-forest price gives the same conclusion on each extension.

### Pending first returns on a common past path

Use the 192 directed arcs of row 2174 and the two incoming-arc classes of row 2178. At each conditioning time choose translated and permuted coordinates carrying the current vertex to the origin and the outgoing reverse arc $f$ to representative 0 or 4. The spatial fold is taken in this frame, so its coefficients need no symmetry under a change of frame at a different time. Let $H^f_s(v,j)$ count nonbacktracking continuations of $s$ steps to type $v$ and cell $j$ on row 2178's 257-cell fold, excluding $f$ on the first step. For $1\le a\le9$ put
\[
 G_a^f(v,j)=\sum_{\ell\in\{4,6,8,10\},\ \ell>a}
       5^{9-(\ell-a)} H^f_{\ell-a}(v,j).
\]
An outstanding event born $a$ steps earlier can succeed only by reaching that earlier vertex in $\ell-a$ further steps for one of these $\ell$. Thus $G_a^f/5^9$ evaluated at its earlier vertex bounds its conditional chance. This drops the first-return restriction in the upper bound. The history and future together use at most ten steps, so equality on the physical torus implies equality on the fold based at the current vertex. The previously checked short lift in `ShortMarks.lean` is also faithful for counting actual returns through length ten.

In order of increasing age these earlier vertices lie on one reverse nonbacktracking path starting with $f$. Maximize their **sum along that path**. With terminal value zero past age nine, for an arc $k$ with head $(v,j')$ first take $G_a^f(v,j')$, then add the maximum of the age-$a+1$ values at $(v,j')$ over its five allowable outgoing arcs. This gives `Pending.nextValue` with the spatial rotation from the tail of $k$. Nonnegative scores allow extension of a shorter available history. The two maxima, including all nine ages and in units of $5^{-9}$, are respectively $1997205$ and $1682411$. Hence the sum $B_i$ of outstanding conditional success probabilities before release is at most $Q_0=1023/1000$.

For the probability of a new success, start from the expected number of returns through time ten. Each extra return follows a first return at time four or six. Given a first return at four, the expected number of extras is at most $4/5^4+154/5^6$ from the current arc. Given a first return at six it is at most $4/5^4$. An initial first return at either time is bounded above by the count at that time divided by $5^\ell$. The time-four counts for $f=0,4$ are $3,4$, and the time-six counts are $154,152$. Subtracting these upper bounds for the extras gives $p=22417/10^6$ as a uniform lower bound on the chance of at least one return. The exact comparison uses `Pending.birth` and the original short-history recurrence.

The compensator argument of row 2178 now uses $F_i=Q_0+(1-\rho_0)^{-1}-B_i$. At most one outstanding event can have its first return at the next junction, since the last earlier visit there is unique. For the number $I_{i+1}\in\{0,1\}$ of these successes and the current release probability $p_i$ (zero if no event is released),
\[
 \mathbb E_i(B_{i+1}+I_{i+1})=B_i+p_i,\qquad
 \mathbb E_i[\rho_0^{I_{i+1}}F_{i+1}]\le F_i-p_i .
\]
Release events at the first $(k-10)_+$ of the $k$ middle junctions. There are no outstanding events at either end. On a release $p_i\ge p$ and $F_i\le Q_0+(1-\rho_0)^{-1}$. Each success charges one distinct repeat visit. Iterating gives the row bound $5^k t^{(k-10)_+}$ for the actual visit-weighted middle, with
\[
 t=1-\frac{22417/10^6}{1023/1000+1/(1-\rho_0)}.
\]
The visit-weighted kernel has the same bound on its columns by reversal. The two-ended collision estimate of rows 2173 and 2178 therefore uses this bound without a prefactor.

### Block price and full KP

Use the following rational witness, with the constants in the order used by the kernel.
\[
 \beta_0=\frac{812812054}{10^9},\quad
 x=\frac{200071898}{10^9},\quad
 c=\frac{4783242978}{10^{12}},\quad b=x^{14},\quad
 \rho_0=\frac{68502}{10^5}.
\]
Use the ordinary, marked and coarse-residue coefficients of row 2178, including its winding upper bounds on unequal periods. Keep the same half-depths $29,24,24$. For a middle of even length $2j$ put $w=25x^2$, $q=wt^2$. Its sum is bounded by $T=\sum_{j=0}^4w^j+w^5/(1-q)$. Before $j=n$ use the truncated sum $T_{<n}=\sum_{j=0}^4w^j+w^5(1-q^{n-5})/(1-q)$ for $n\ge5$.

Improve the *physical prescribed-mark* tail at lengths at least $390$. At $z_f=2101/10000$, the same patch argument and its bias inequalities give open-path mass $C_f<489$ at a specified vertex. Removing one prescribed first face, summing over six oriented arcs per selected vertex, and comparing fugacities on lengths at least $390$ gives $6z_f C_f (x/z_f)^{390}$. A complementary root has twelve arcs. Applied to the selected-root singleton and the prescribed final walk, this is precisely the following replacement inside the braces defining $Z$ and $H$ in row 2178, lines 83–108:
\[
 d_{24}^{\rm mark}x^{48} T\quad\longmapsto\quad
 d_{24}^{\rm mark}x^{48}T_{<171}
       +6z_f\,489\,(x/z_f)^{390}.
\]
The last term has the indicated exponent because $2(24+171)=390$. The outer factors two for $Z$ and four for $H$ account for $4/j$ and the corresponding roots. For the normalized complementary plant the extra factor of two for the arcs is cancelled by its even incidence in the completed block. The root on the final walk is prescribed by a residual odd link. Ordinary and coarse-residue tails ($U,C,J$) keep $T$ with the new $t$. Thus the inequalities for the penultimate mark from row 2178 give
\[
 P=Z+\frac{U(H+32x^6)}{1-2U}
       +(4x^4-32x^6)\left(C+\frac{2UJ}{1-2U}\right).
\]
The rational definitions including every finite range are in `Price.lean`. The kernel checks $q<1$, $0<2U<313/1000$, $P+b<c$, $12h+b<c$, $0<Y<1$, and positivity of both coefficients used to insert the footprint bounds. It also checks
\[
 r_{\rm hi}(\beta_0)<x(1-Y+Y^2/2-Y^3/6)\le x e^{-Y}.
\]
Here $r_{\rm hi}$ applies the four decreasing Bessel continued-fraction steps of row 2178 to $q_5\le\beta_0/12$, bounding $r=I_2/I_1$ from above. One step using $q_2\le\beta_0/6$ gives $r(\beta_0)\ge R$ as used in the cube price. The derivative of this tilted Haar mean is a variance, so the same strand ceiling works throughout $|\beta|\le\beta_0$. More explicitly, each walk term of row 2165 is bounded by its $r(\beta_0)^K$ weight with $t_0=1+\beta_0^2/24$, including at lower couplings. The fundamental cube term can thus be topped up to $4r(\beta_0)^6$ without changing that upper comparison. At $\beta=0$ all actual nonempty activities vanish.

Combining $F\le K$, the exponent $YF$, the planted bound $P<c-b$, and the two distinct-cube subtractions proves, with unit face-marker radii,
\[
 \sum_{S:\,S\not\sim X} M_\beta(S)
        \exp\!\bigl(a(S)+b|E'(S)|\bigr)\ \le\ a(X),\qquad
 a(X)=(c-b)|E'(X)|-hL(E'(X)).
\]
This holds for every specified torus, every assignment of plaquette signs and every row-2159 forest, translated forest or maximal tree extension. The absolute majorant bounds the marked bare Wilson activities by the retained Haar identity. KP gives a nonzero marked normalization, an absolutely convergent connected logarithm and the usual rooted cluster bounds with root factor $e^{a(X)}$ and the retained-link exponential margin $b$. The gain in the full coupling interval over row 2178 is exactly $3986686/10^9$.

## First unproved step at $17/20$

For the sufficient E-85 test of row 2178 take $x=21/100$, $N=15000$, and $t_0=1+(17/20)^2/24$. For a rooted minimal zero-mark block $B$ let
\[
 W_x(B)=\prod_\ell
 \frac{(4x^{|\ell|}/j_\ell)^{n_\ell}}{n_\ell!}
 \ \prod_{v:\,s_v>0}\frac{2^{s_v}t_0^{s_v-1}}{(s_v+1)!}.
\]
Here $\ell$ is an unoriented cyclic word, $j_\ell$ its power index, $n_\ell$ its multiplicity, and $s_v$ the total selected visits at the physical link $v$. In the notation of (1), the remaining long blocks satisfy **all** of
\[
 \begin{gathered}
 K>15000,\qquad 16384m>K,\qquad 4096h_0>K,\qquad
 \lambda^m\rho^{-D}<H(x)^K,\\
 4096D>K,\qquad 18m+25D/4<K,\qquad
 4^m(4t_0/\delta_p^2)^D>(\eta_p u_0/x)^K,\quad u_0=228/1000 .
 \end{gathered}
\]
The second line removes the three sectors already treated by row 2178. In particular $D<K/7$ here. At the alternative fugacity $209/1000>2087/10^4$ the new bounds pay every $D\ge K/8$, every $4096m\le K$ and every $512h_0\le K$. Thus part of the range $[1/13,4/25)$ and parts of the less dense range have a uniform price with the original visit and copy weights. The many-walk, many-piece intersection still has no such bound in this proof.

For the displayed allocation the first open estimate is
\[
 \sup_{e}\ \sum_{\substack{B\ {\rm through}\ e\\B\ {\rm in\ the\ displayed\ remainder}}}
 W_{21/100}(B)
 \ \le\ \frac1{5000}
 -\frac{3+6(23/100)+1/1000}{2^{15}}-\frac1{40000}-\frac1{45000}.
\]
The supremum includes all the permitted tori and selected and complementary root conventions. The right side exceeds $19/10^6$ by `Pieces.remainingAllowance`. A bound on the finite prices through $K=15000$ sufficient for the full KP test would still be necessary. The smaller-endpoint witness meets its pole below the target. With its improved $t$, `Endpoint.poleAtTarget` gives $5t(2040/9889)>1+1/100$, while $r(17/20)\ge2040/9889$. The six-step pole of row 2177 is also avoided. Neither pole enters the displayed tail sectors at $17/20$.

## Kernel replay and scope

The [replay driver](../ym4d-walk85b-repair/replay.py) takes one new empty scratch directory as its argument. It sets the toolchain and numerical threads, prepares the pinned predecessor modules with the `base`, `coarse` and `price` phases of row 2178, then checks the new files with `~/.elan/bin/lean -j1 -M 5000`. The predecessor's full marked and residue character histories already have kernel receipts in row 2178 and the check in row 2179. This run rebuilt their inputs and scalar modules and relied on those receipts for the individual inherited histories. The lattice-to-transfer arguments, patch pivots and inequalities on tori, cube charging, and the KP implication are written proofs.

The new computation has 165 distinct theorem receipts. `PendingData` supplies proposed integer numerals for both forbidden arcs at each age. Eight disjoint checks of 24 arcs cover all 192 arcs at each of nine ages for each forbidden arc. Each checks the specified recurrence against the next-age data, terminating at zero, and a separate equality checks the two seed values. The board stores 257 cell counts in radix $2^{32}$. Each age score is at most $4\cdot5^9$ per cell, so every accumulated digit is below $9\cdot4\cdot5^9<2^{31}$. In `Pending.maximum` adding the high guard bit of every digit before subtracting $v$ prevents any interdigit borrow. Its surviving high bits indicate $u\ge v$ cell by cell. Shifting and multiplying by $2^{32}-1$ selects all the bits of each winning digit. The spatial rotations are row 2178's `shiftSmall`. This explains why the packed integer equalities certify the maximization. The Python proposed values, finite-field probe and floating-point search supply no proof inputs.

The computational trusted base is the Lean 4.36.0 kernel (commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), its ordinary numeral reduction and the printed logical axioms `propext`, `Classical.choice` and `Quot.sound` where used. The [receipts](../ym4d-walk85b-repair/receipts.txt) give the axiom report for each theorem and measured peak RSS for each new process. No accepted theorem uses `sorryAx`, a compiled evaluator or `native_decide`. Raw logs are under `/tmp/sa-gap-walk85b-repair-astra62.jwThXf/replay/logs/`. The successful new checks peaked at 1,760,526,336 bytes. The inherited preparation peaked at 1,970,667,520 bytes sampled. An earlier unsplit pending check reached 5,165,793,280 bytes before termination, exceeding the requested decimal 5 GB cap. Its failure log is `/tmp/sa-gap-walk85b-repair-astra62.jwThXf/pending.log`. It supplied no certificate. The replacements ran sequentially with a 1.8 GB guard on the new checks. During setup a file locator listed script paths in sibling checkouts. No sibling file was opened or used.

RESULT: Full rooted KP for row 2165's bare Wilson SU(2) majorant is proved in the written argument for every real |beta| <= 812812054/10^9 on the specified tori, in every specified gauge and for every plaquette sign. At 17/20 the first unproved step is the displayed uniform price for the remaining many-walk, many-piece blocks at x = 21/100 and K > 15000. The finite short-block price is also open.
