## Repo search

Row 2118, research text by Codex at `a69538c3c`. The five refs were `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141`. Searches for `selected-link graph`, `two-colour walk`, `SF-SHEET`, non-backtracking walks with Wilson/plaquette/Haar, and Ihara with Wilson/plaquette returned no hits. The broader character-polymer, Wilson character expansion, Bessel ratio, O-KP and Ihara queries gave the following relevant hits.

- **CITED.** `pr/10133`, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CW_CROSSOVER_ATTACK.md`, lines 209–233 and 320, gives the SU(2) eigenvalue $I_{2j+1}/I_1$ and tests a link-connected gas with activity bounded by $(\sum d_j^2 I_{2j+1}/I_1)^{|X|}$. It reports numerical thresholds 0.00776 and 0.01088 with the counting hypothesis open. `MASS_GAP_CROSSOVER_REDUCTION.md` and `checks/cw/README.md` there describe this same test. The spatial-Wilson-mixing note `.claude/science/physics-loops/spatial-wilson-mixing-20260907/native-originals/DERIVATION.md` line 13 uses Wilson character positivity for a transfer. The SU(3) coefficient-transfer theorem in `docs/NATIVE_GAUGE_TRANSFER_STRONG_COUPLING_GAP_NARROW_THEOREM_NOTE_2026-06-12.md` gives a ratio at most $2\beta/3$ for its own diagonal packet. The Ihara hit in `.claude/science/exercises/koide-counting-bit-20260724/ex3_literature_templates.md` concerns dimension weighting. A focused five-ref query for parity walk blocks, minimal neutral multisets and prescribed marks found only `archive_unlanded/historic_intake_originals/branch02/472_FIRST_NONDISK_CHARACTER_FOAM_THEOREM_NOTE.md` line 58, which identifies the SU(3) adjoint as its smallest centre-neutral plaquette character.
- **CITED.** In this lane, Carbon (agy), row 2016, and Neon (agy), row 2105, give the four-colouring constructions. Row 1892, `library/gap-strong-branch-astra62.md` lines 218–226 and 635, removes minimal cycles of centre-odd faces and grows one at an odd boundary link. Here the elements of each minimal collection are whole projected walks with multiplicities. Rows 2097/2101 supply the two-sided Haar projector and closed-strand pairing count. Row 2116 gives the two-colour walk multiset bound, four- and six-step return counts, squared four-step row bound 7110 and exploration charging distinct physical links. Claude Opus checked these in row 2117. Their full KP endpoint is $11/20$ on the requested family. Their exact cube check gives $4r_1^6$. [Row 2116](gap-sfsheet-repair-astra62.md), [check 2117](gap-sfsheet-repair-check-opus.md). The row-specific prior file is absent. The general digest `library/prior/repo-search-2026-11-08.md` covers RG suppliers. No competing two-colour walk row appeared in `library/open-registry.md`. Local prescribed-mark and minimal-neutral-walk searches returned no earlier block construction.
- **CITED.** `library/sa-index/chunk-01.md`, lines 129–145, `library/sa-index/chunk-02.md`, lines 89–92, and `library/sa-index/obligations.md`, lines 36–44, locate the actual source. Ethan Sussman and Levent Alpoge, with Claude and Codex, assume the activity test and prove rooted convergence under it in `YM4_sketch_500.tex`, lines 1150–1157, 1271–1280, 1302–1318 and 1357–1373. They write “The estimate on the activities remains a separate analytic task.” GL3 and GL4, lines 2195–2239, give the Bessel coefficients and positive series. `theorem_0_complete_account_raw_I.tex`, lines 22645–22659, assumes the island, interaction and localisation bounds for its RG logarithm. Lines 2706–2710 explicitly exclude a mass-gap assertion. The index query for minimal binary or neutral walk collections, prescribed centre parity and two-sided singlet walk bounds returned no hits. The supplied source snapshot is `31a47c543775`. Balaban's RG results are credited through the quotations indexed in `library/lit-balaban.md` §3. The argument below concerns a fixed bare coupling.

### Decision fixed before computation

First bound the exponential growth of closed returns on the allowed finite tori and the limiting per-strand Bessel cost. Determine what ceiling these impose on the present positive walk test, including a certified comparison to 3/5. An upper bound below 3/5 ends the push after recording the binding loss and the achievable coupling. Otherwise test 7/10 and certify the strongest coupling obtained with explicit positive KP weights. Only an endpoint above 11/20 counts. A failure of this proof style would be K3. The target is the bare Wilson SU(2) character gas on every even rectangular four-torus of periods at least six.

**PROVED in the written argument.** At $\beta=7/10$ the full edge-rooted sum is below $73/10000$, with $a=3/400$ and $b=1/1000$. The proof retains the centre parity of the links left unintegrated by the two-colour contraction.

**CITED setup.** For a connected plaquette set $\Gamma$, $E(\Gamma)$ is its set of physical links. Its normalized character activity sums $I(k)\prod_p b_{k_p}$ over integer labels $k_p\ge1$ on $\Gamma$. Here $I(k)=\int\prod_p\chi_{k_p}(U_p)\prod_e dg_e$, $b_k=(k+1)r_k$ and $r_k=I_{k+1}(\beta)/I_1(\beta)$ uses modified Bessel functions. Rows 2116/2117 select the pair of link colours containing the root. Every plaquette joins its two selected links by an edge of a simple bipartite 6-regular graph $G$. The matrix $B$ on oriented edges allows all transitions except immediate reversal. Walk types below are cyclically non-backtracking, up to rotation and reversal. Their plaquette traversal counts recover $k$.

## Falsifier on finite tori

**PROVED.** For every directed edge $f$ of either selected graph on every torus in the question,

$$\limsup_{m\to\infty}((B^m)_{ff})^{1/m}=5.$$

Indeed the row and column sums of $B$ are both five. Every communicating class is closed. To see this, take a source class in the finite acyclic graph of classes. Its total indegree equals its total outdegree. All incoming arcs are internal, so all outgoing arcs are internal as well. Remove it and repeat. On the class of $f$, of size $N$, some $g$ receives at least $5^m/N$ words from $f$. One such $g$ recurs on an infinite subsequence, and a fixed path of length $d$ returns from $g$ to $f$. Hence $(B^{m+d})_{ff}\ge5^m/N$ on that subsequence. The row sum gives the reverse exponential bound. Bipartiteness removes the odd terms. Passing to walks up to reversal and cyclic shift costs at most $2m$ and preserves the radius.

**PROVED.** Write $t=\beta^2/4$ and $A_n=\sum_{j\ge0}t^j n!/[j!(n+j)!]$. The exact coefficient after the relaxed node price is

$$d_k=b_k k!/2^k=(\beta/4)^k A_{k+1}/A_1.$$

Here $1\le A_{k+1}\le A_2<A_1$ for $k\ge1$, by the positive Bessel series in GL3. For $u=\frac12\operatorname{tr}g$ the Haar moment recurrence $M_{2j}/M_{2j-2}=(2j-1)/(2j+2)$ follows by integration by parts with $(2/\pi)\sin^2\theta\,d\theta$. Thus $M_2=1/4$, $M_{10}=21/512$, $\chi_1=2u$ and the linear coefficient of $b_1$ is $2M_2=1/2$. At the identity $\chi_k(1)=k+1$ by the sine formula. On the elementary fundamental cube the exact Schur integral is $1/16$ (rows 2109, 2117). Multiplying by $b_1^6=(2r_1)^6$ gives $4r_1^6$, the value of the two half-traces with six degree-two projectors.

On any fixed torus, a walk uses at most its finite number $P$ of plaquettes. For all lengths the correction to $(\beta/4)^m$ is between $A_1^{-P}$ and one. With the node factors relaxed as in row 2116, the raw positive single-walk sum with exact Bessel coefficients converges for $0<\beta<4/5$ and diverges for $\beta>4/5$. The boundary itself diverges. Take a return path of length at most $N-1$ from each $g$. Every interval $[m,m+N-1]$ then contains an $n$ with $5^{-n}(B^n)_{ff}\ge1/(N5^{N-1})$. Dividing by $2n$ to pass to cyclic walk types still leaves a divergent harmonic sum on disjoint intervals. The charged test below also includes the cost of exploring links.

## Charged falsifier for the original exploration

**PROVED.** The scalar test of row 2116, with its original plant subtraction, exact Bessel face discount and improved return counts, admits $601/1000$. Even with exact directed-word counts, that scalar test fails at $7/10$. Together these give certified bounds on the charged ceiling and settle the $3/5$ decision. The subsequent change to the exploration is needed at the higher coupling.

Here is a short multiplication for the unmarked eight-step count. In the notation of row 2116 write $U_j=u^j+u^{-j}$ and analogously $V_j,W_j,T_j$. Apply its six-neighbour operator $T$ once to its displayed $H_3$ and subtract $5H_2$. For verification, a term with axis $i$, doubled midpoint displacement $D$ and $s=(-1)^{\sum D_j/2}$ sends two terms to axis $i$ by adding $\pm2e_{i\oplus3}$, two to axis $i\oplus1$ by adding $-se_i\pm e_{i\oplus1}$ and two to axis $i\oplus2$ by adding $se_i\pm e_{i\oplus2}$. Collecting gives

$$\begin{aligned}
(H_4)_0={}&4U_4+4U_2+4+T_8+6U_2T_4+(2U_2+4)(V_4+W_4)+(3U_2+6)V_2W_2T_2,\\
(H_4)_1={}&u^{-3}(5V_1+V_3)T_2+u^{-1}[(8V_1+5V_3)W_2+2V_1W_2T_4+V_1W_6]\\
&+u[(8V_1+5V_3)T_2+V_1T_6+2V_1W_4T_2]+u^3(5V_1+V_3)W_2,\\
(H_4)_3={}&(u^{-5}V_2+u^5W_2)T_1+(u^{-3}W_2+u^3V_2)(6T_1+T_3)\\
&+(u^{-1}V_2+uW_2)(7T_1+6T_3+T_5)+(u^{-1}V_2W_4+uV_4W_2)T_1 .
\end{aligned}$$

Axis 2 is obtained from axis 1 by $u\leftrightarrow u^{-1}$ and $v\leftrightarrow w$. For paths of length at most eight, admit as closing translations on the cover the set $D=\{0,\pm6e_j,\pm8e_j\}$. It contains every possible period vector of that length on this family. For two four-step paths, compare their endpoints using this set. The squared coefficient norms and their positive-shift inner products, in ordinary lattice units, are

| Axis | Norm squared | Sum at $+6e_j$ | Sum at $+8e_j$ |
|---|---:|---:|---:|
| 0 | 754 | 0 | 1 |
| 1 and 2, each | 992 | 4 | 0 |
| 3 | 1008 | 0 | 0 |

The norm follows by orthogonality of distinct monomials, with $\|V_j\|^2=2$. For example the axis 1 groups by $u$-power give $104+392+392+104=992$. Its two $V_1W_6,V_1T_6$ terms each contribute two to the positive shift sum. Axis 0 contributes its single $T_8$ collision. The four squared norms plus twice the positive-shift inner products give 3764 ordered pairs. The 750 identical pairs give $6\cdot5^3$. In a distinct pair remove its maximal common prefix and suffix, comparing the suffix after the closing translation. The remainder is a cyclic word of length $2i$. Its start and finish are taken modulo its particular translation. There are four choices for the first common edge extended back from a split or forward from a join, and five per further step. For length six there are two possible ends to extend. For length four the two added steps give $2\cdot4\cdot5+4^2=56$. The symmetry on the cover in row 2116 and invariance of $D$ permit counting per vertex by re-rooting. Thus the cyclic word count at length eight in this enlarged sum is $3764-750-8\cdot170-56\cdot4=1430$. On $6^4$ it is 1428, omitting the two signed $8e_j$ collisions. The (D)-sum at lengths four and six is exactly 4 and 170 by row 2116.

For $D_r(f)=\sum_g (B^r)_{fg}^2$, two paths sharing their end arcs have $r-1$ middle edges. After stripping a prefix of length $p$ and a suffix of length $q$ the two different core paths give a cyclic $2i$-word, $p+q=r-1-i$. Including the common incoming and outgoing arcs gives $4\cdot5^p$ and $4\cdot5^q$ choices at the two ends. Equal paths contribute $6\cdot5^r$ per vertex. For $r=5$ all endpoint differences have norm at most eight. Summing the enlarged collision count over six incoming arcs therefore costs at most

$$6\cdot5^5+16(3\cdot25\cdot4+2\cdot5\cdot170+1430)=73630.$$

In these re-rootings one may count all starting nodes in a translation cell of the union of the two selected graphs, then divide by its node count. Equivalently use a 24-period cube, where two four-step endpoints cannot differ by a hidden period in any of these comparisons. The signed axis permutations, reflections and parity-exchanging symmetries in row 2116 preserve the displacement set and act transitively on nodes, and on the four adjacent and two parallel oriented arcs of their respective types, including reversals. This enlarged calculation bounds each type before summing, so the same bounds hold at the six plaquettes of an unselected link on a rectangular torus. Splitting $B^m$ five steps from both ends and using $\|B\|_2\le5$ gives the remaining tail.

At $x=1/6$ the original selected-link word price is at most

$$S=2[4x^4+170x^6+1430x^8+73630x^{10}/(1-25x^2)]=26713/1154736<29/1250.$$

Use $a=1/50$, $b=1/10000$. The two impossible singleton plants of row 2116 give $S-8x^4e^{-20S}\le(29/1250)-8x^4(1-20\cdot29/1250)<1/50$. For $F$ occupied faces, the product of the exact Bessel correction factors is at most $(A_2/A_1)^F$. Since $E_s,E_u\le F\le K$, it suffices that $\beta/4\le x$ and $r_1 e^{2(a+b)+3S}\le x$, where $r_1=(\beta/4)A_2/A_1$. At $\beta=601/1000$, $t=\beta^2/4$, the positive series gives $A_2/A_1\le [1+(t/3)/(1-t/8)]/(1+t/2)$. Using $9/100<t<91/1000$ in this bound gives $r_1<2939491/19835772<1482/10000$. The latter is below $x[1-2(a+b)-3\cdot29/1250]=4451/30000$. Use $e^{-z}\ge1-z$. This already exceeds $3/5$ with the old exploration.

For an upper comparison take the $6^4$ member. Within the original scalar test the plant budget requires $a\ge S-8x^4e^{-20S}$ and the exact word price has $S\ge2(4x^4+170x^6+1428x^8)$. Consequently $2(a+b)+3S\ge T(x)=24x^4+1700x^6+14280x^8$. For $0\le x\le1/5$, $T'(x)\le T'(1/5)<11/2<100/17$ and $1+T(1/5)>20/17$. Thus $xe^{-T(x)}\le x/(1+T(x))<17/100$. The scalar price would require $r_1<17/100$. Even if each Bessel ratio is kept separately, a single fundamental cube has $E_s=E_u=F=K=6$, one projected walk and the exact factor $r_1^6$ after the six node factors. Comparing its term with its one-walk record under the original uniform charges requires precisely $r_1 e^{2(a+b)+3S}\le x$. At $7/10$ the series gives $r_1\ge(\beta/4)(1+t/3)/[1+(t/2)/(1-t/6)]>17/100$. It increases with $\beta$ since it is the mean of $u$ under $e^{\beta u}dg$, with derivative its positive variance. This upper comparison applies to the stated word-price and plant test only.

## Minimal blocks with zero centre parity

**PROVED.** Mark each projected walk by the set of unselected physical links at which its incident plaquette traversals have odd total multiplicity. Addition of marks is symmetric difference. Substitution $g_e\mapsto -g_e$ in the original Haar integral shows that every contributing multiset has total mark zero. Every such finite multiset partitions into inclusion-minimal nonempty submultisets of mark zero, by removing one minimal submultiset at a time. Call these minimal submultisets blocks. A block with two or more walks can be read starting from any one of its walks. At each step choose a fixed link in the current nonzero mark and add a remaining walk marked at that link. One exists because the full block has mark zero. Minimality prevents early termination. Each block is physically connected. This permits the link exploration of row 2116 to charge the mass of blocks through a link, while intermediate walks within one block attach at a single prescribed defect. For a non-singleton block, the final walk must realize the entire remaining mark.

## Returns with a prescribed centre parity

**PROVED.** Let $U$ be the unselected physical links. Lift $G$ to the graph on $(v,h)$, $h\in\mathbb F_2^U$, in which traversing a plaquette edge adds the indicator of its two unselected sides. An oriented arc in the lift is specified by its base arc $f$ and the parity $h$ at its tail. Write $B_*$ for the non-backtracking matrix of this finite cover. The entry from $(f,0)$ to $(f,h)$ in $B_*^m$ counts cyclically non-backtracking $m$-words with prescribed first arc and total mark $h$. The $m$ steps used to measure the mark include the initial arc once and end just before the translated copy of it.

Let $C_m^0(v)$ count cyclic words at a selected node with zero mark. The odd-multiplicity plaquettes of such a word form a cubical two-cycle over $\mathbb F_2$. Every selected link has even traversal incidence for any closed projected word, and the mark imposes even incidence at the others. We use the following uniform bounds.

| $m$ | 4 | 6 | 8 | 10 |
|---|---:|---:|---:|---:|
| $C_m^0(v)$ | 0 | 24 | 4 | $\le 1000$ |

Rows 1886 and 2109, `library/gap-strong-cluster-astra62.md` under “The small supports” and `library/gap-sfsheet-check-astra62.md` under “Independent embedded recount”, classify the nonempty cubical two-cycles through area ten. A nonempty transverse slab section has an even graph of at least four edges. Thus at area at most ten there is an empty slab in every direction even at period six. Cutting there lifts the cycle to the lattice. Each edge-connected component is itself a cycle and costs at least six faces, so there is only one. A tight width $L$ costs at least $4L+2$, including the two horizontal extremes. In a unit four-cube the facet formula $6n-2\binom n2+2o$ for $n\le4$ facets with $o$ opposite pairs gives only a single facet at area six or two adjacent facets at area ten. Width two at area ten forces two identical square caps and their straight length-two tube. These are the twelve placements of a cube boundary through a physical link, or the 180 ten-face shells through it ($24+12$ translation classes, twenty edges per shell, four link axes). All these shells have physical link degree two. The argument applies to the odd set even when the word also traverses other faces.

The support of a cyclically non-backtracking word in the simple bipartite $G$ has minimum degree two. If all face multiplicities are even through length ten, the support has at most five graph edges. A connected simple bipartite graph of minimum degree two with at most five edges is a four-cycle. Indeed a cycle uses at least four vertices, a fifth edge on four vertices is impossible, and five vertices and five edges would form an odd cycle. The only resulting word at these lengths is a square traversed twice. Its two directions give two words at a node on it, also for this proper power. There are two such squares at each selected node, and at most four meeting an unselected link by the row-2116 four-step oriented-face count.

If the odd set is a cube boundary, its selected graph is an induced six-cycle. The six faces give a 2-regular simple bipartite graph with six edges. Any two selected cube links in a common plaquette determine a face of that same cube, proving inducedness. With no further edge, the word runs around this cycle and all multiplicities agree. This gives the twelve singleton walks, or 24 directed words, at length six. A single new edge would be a chord or have a leaf. At length ten the only other possibility is two distinct new edges each traversed twice, forming a two-edge path between distinct cube nodes through a new node. The endpoints are in the same part of the six-cycle, joined by a unique two-step route on the cube. The two routes form a graph square. Its middle cube node determines at most one such square for the prescribed two cube edges, since an adjacent transition belongs to just one graph square and a parallel transition to none (row 2116). There are at most six detours per cube. Contract the interiors of the three routes between the endpoints. The new route must alternate with the two old ones in the four-route cyclic word, so its unoriented ordering is unique. Each node has at most two visits, hence at most four rooted oriented words. If the root is in the cube there are at most $12\cdot6$ choices. Otherwise it is the interior of the detour. Its opposite node in one of its two graph squares belongs to the cube, giving at most $2\cdot12$ choices.

Finally, if all ten faces are odd, the shell has selected degree two, so at most one unoriented walk uses it and at most two words start at a given node. Altogether the length-ten bound is $2\cdot180+4(12\cdot6+2\cdot12)=744<1000$. There is no eight-face odd cycle. This proves the table and fixes the distinction between rooted words and unrooted powers.

For a fixed lifted initial arc $f'$ define $D^*_r(f')=\sum_g (B_*^r)_{f'g}^2$. Identical paths contribute $5^r$. In a distinct pair strip its common prefix and suffix in the $r-1$ middle arcs. A prefix of length $p$ following the fixed arc has at most $5^p$ choices. The remaining core is a cyclic $2i$-word that closes in the lift. After its two distinct final core arcs, extending the common suffix of length $q$ and the common terminal arc has at most $4\cdot5^q$ choices. Here $p+q=r-1-i$. Therefore

$$D^*_6(f')\le5^6+4[3\cdot25\cdot24+2\cdot5\cdot4+1000]=26985<27000.$$

Splitting after six steps at both ends and applying Cauchy–Schwarz gives, **for every mark** $h$ and $m\ge12$,

$$(B_*^m)_{(f,0),(f,h)}\le27000\,5^{m-12}.$$

Each row and each column has five successors or predecessors. Cauchy–Schwarz in every row gives $\|B_* z\|_2^2\le25\|z\|_2^2$, bounding the middle power by $5^{m-12}$. The terminal column has the row norm of the reversed terminal arc, for which the same bound holds. This uniform-in-$h$ estimate will also price the last walk in a block.

## Full KP at $7/10$

**PROVED.** Set $x=9/50$, $w(\ell)=4x^{|\ell|}$ and $d=1-25x^2=19/100$. Use the unmarked word bounds from the falsifier. The mass of all walks through a selected link is at most $S$, and through an unselected link at most $2S$, where

$$S=2(4x^4+170x^6+1430x^8+73630x^{10}/d)<51/1000.$$

A selected node supplies two distinct directed rootings of every unoriented walk through it. One prescribed orientation on each of the six incident plaquette edges suffices at an unselected link. Both bounds hold for powers, as in row 2116.

Write $Z_s,Z_u$ for the rooted masses of single zero-mark walks at selected and unselected links. For nonzero $h$, write $H$ for a common upper bound on the mass of all walks of mark exactly $h$. Fix any unselected link in $h$ to count them. For $H$, forget the mark up to length ten, where $73630$ bounds the length-ten sum by the five-step split. For the zero-mark length-ten sum at an unselected link one can bound each of its six prescribed arcs by the whole directed word count at its tail. The marked-cover tail applies at all three roots. The resulting bounds are

$$\begin{aligned}
 Z_s&\le48x^6+8x^8+2000x^{10}+12\cdot27000x^{12}/d <37/10000,\\
 Z_u&\le48x^6+16x^8+24000x^{10}+24\cdot27000x^{12}/d <65/10000,\\
 H&\le4(4x^4+170x^6+1430x^8+73630x^{10})+24\cdot27000x^{12}/d <1/16 .
\end{aligned}$$

For a hand check, upper bounds for successive terms in units of $10^{-6}$ are $(8399,11565,3152,27674)$ for $S$, $(1633,9,72,1973)$ for $Z_s$, $(1633,18,857,3946)$ for $Z_u$, and $(16797,23129,6304,10516,3946)$ for $H$. They follow by multiplying $x^4=6561/6250000$ by $81/2500$ at each two-step increment.

Give a block the product of its constituent $w(\ell)$, including multiplicities. For a rooted block of size $n\ge2$ pick a first walk through the root and, in the order described above, $n-2$ walks through prescribed unselected links. The last walk must have the exact remaining nonzero mark. Choosing one order deterministically for each block gives an injection into these ordered choices, since the sequence recovers the block. This bounds the total block weight through the two sorts of links by

$$Z_s+D<s=3/400,\qquad Z_u+2D<u_*=7/500,\qquad D=\frac{SH}{1-2S}<\frac{51}{16\cdot898}.$$

The strict inequalities follow directly from the displayed rational bounds. In particular these estimates include repeated copies of a walk.

To compare factorials, let $h_\ell$ be the walk multiplicities of a contributing multiset and $j_Q$ the multiplicity of each block type in one fixed partition of it. Choose one constituent walk type from each block type. For a given chosen type $\ell$, the sum of the assigned $j_Q$ is at most $h_\ell$. The multinomial inequality then gives $\prod_Q j_Q!\le\prod_\ell h_\ell!$. The collection of blocks recovers the original walks with multiplicity. Its union of physical plaquettes and sides is the original support.

Now take $a=3/400$, $b=1/1000$, $c=a+b$. Fix the root physical link and select its colour pair. At a node with two strand ends the antisymmetric tensor $\epsilon$ has squared norm two, so $|\epsilon\rangle\langle\epsilon|/2$ is exactly the singlet projector. With this normalization rows 2097/2101 and 2116/2117 give the fixed-colouring multiset bound before GL4, with factor $4$ per walk, the factorial just compared and $\prod_{p\in\Gamma}d_{k_p}$. Keep the face discount $A_2/A_1$ once per distinct occupied face. A nonzero fixed-colouring integral has at least two distinct occupied plaquettes at every used physical link by one-link Haar orthogonality. Hence $E_s,E_u\le F\le K$, with $F$ distinct faces and $K=\sum k_p$ traversals. The deterministic exploration now plants a **block** through the root. When it processes a physical link, reveal any multiset of further blocks meeting that link and avoiding earlier processed links. Multiply its exponential-series choice weights by $e^{-s}$ or $e^{-u_*}$ according to the link. Their total is at most one. Each block is physically connected, and the full collection is connected, so revealing each further copy at its first processed link finds them all. As in row 2116, the plant saves a factorial factor $j_{Q_0}\ge1$. The whole record has weight at least the block product divided by $\prod_Q j_Q!$, times $e^{-s E_s-u_* E_u}$. Distinct original multisets give distinct records. Finite walk-length and total-multiplicity cutoffs may be used before passing to the positive limit. The planted mass is uniformly below $37/10000+51/(16\cdot898)<73/10000<a$.

To compare a record with its physical weight, put $y=\beta/4$. The needed inequality is

$$y^K(A_2/A_1)^F e^{(c+s)E_s+(c+u_*)E_u}\le x^K.$$

It follows from $y\le x$ and $r_1 e^{2c+s+u_*}\le x$, since $F\le K$. At $\beta=7/10$, $y=7/40<x$, $3/25<t=49/400<1/8$ and $2c+s+u_*=77/2000$. The same positive-series comparison gives $A_2\le1+(1/24)/(1-1/64)=197/189$ and $A_1\ge1+t/2>53/50$. Therefore

$$r_1<\frac{7}{40}\frac{197\cdot50}{189\cdot53}<\frac{69}{400}<\frac9{50}\left(1-\frac{77}{2000}\right)\le x e^{-(2c+s+u_*)}.$$

For the normalized Wilson polymer activity $\phi_\beta(\Gamma)$ this proves the named edge-rooted inequality

$$\sup_{e_0}\sum_{\substack{\Gamma\ \mathrm{edge\text{-}connected}\\e_0\in E(\Gamma)}} |\phi_{7/10}(\Gamma)|\,e^{(a+b)|E(\Gamma)|}<73/10000<a.$$

For a root polymer $X$, sum this inequality over its physical links. Every incompatible polymer shares at least one of them, giving full KP with $a(X)=a|E(X)|$ and the extra exponential weight $b|E(\Gamma)|$. The comparison bounds absolute values at each fixed colouring. A fixed plaquette sign multiplies its coefficient by the sign to the $k_p$th power, so every sign assignment is covered on every rectangular four-torus with all periods even and at least six. The same constants apply throughout $0<\beta\le7/10$, since both $y$ and $r_1$ increase and these are the only coupling-dependent quantities in the final comparison. At zero every nonempty activity vanishes.

## Verification and scope

**PROVED** denotes the written derivations in this row. **CITED** identifies the inherited results. The four-step polynomials, the short zero-mark classification and the displayed rational comparisons give paper checks of the finite inputs.

[Exact diagnostic](../ym4d-walks-push/check.py) ran locally using integers and rational numbers. As a separate counting method it joined pairs of half-paths with matching endpoint and parity, rejecting pairs with equal first or final edge. On the six-torus it found 360 rooted ten-step words of zero mark, within the uniform bound of 1000. Direct propagation on oriented arcs gave 73598 for the unmarked five-step squared-norm sum and 21513 for the largest marked six-step squared norm among the six initial arcs, within 73630 and 27000 respectively. Only aggregate counts are recorded.

[Lean replay source](../ym4d-walks-push/Push.lean) targets Lean 4.36.0. Its eight finite theorems specify the mass, squared norm and two shift overlaps of the four axis histograms, the short-word integer identities, the original charged-test arithmetic, the return-price comparisons and the final physical prices. The trusted base for a replay is the Lean kernel with `Init` and ordinary `decide`. Running `lean ym4d-walks-push/Push.lean` from the lane folder prints each theorem's axioms after checking it. Each histogram theorem uses 750 four-step paths and accumulates a single axis. Local kernel replay and its peak-memory measurement are pending because the Lean executable is absent from the command path. The graph, Haar and block exploration arguments are written proofs. A cross-provider check of row 2118 is pending. The recorded strong endpoint is $11/20$ on this family and $123/250$ on the wide family with an odd period. The weak endpoint is existential. The calibrated band and the Clay continuum mass gap remain open.

RESULT: PROVED in the written argument for bare Wilson SU(2) at $\beta=7/10$ on every rectangular four-torus with all periods even and at least six, for every fixed plaquette-sign assignment. The full KP edge-rooted sum is below $73/10000< a=3/400$ with $b=1/1000$. No kill kind applies.
