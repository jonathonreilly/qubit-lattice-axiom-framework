# Repo search

Row 2111, working research text at `125abb9d5`. The search covers
`origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141` and the
pinned lane. The row-specific prior digest is absent. Search terms include
SF-IMM, SF-SHEET, strand sheet, immersed sheet, doubled cube, checkerboard and
the rooted polymer tree bound. Neon (agy), row 2105, gives (3.1) and (3.11).
Row 2109 checks (3.1) and the corrected low-excess decoder. Its period-three
counterexample leaves the period-six question open.

**CITED.** The literal sheet-name search in Markdown and TeX returned no
hits on the five refs or in this checkout outside the lane. The method
search used `Schur gluing`, `degree.4 checkerboard`, `same.plaquette pairing`,
`edge.nonbacktracking.*sheet` and `Kraft.*(sheet|surface)`. On all five
refs, `.claude/science/physics-loops/spatial-wilson-mixing-20260907/`
contains three hits. `LITERATURE_BRIDGES.md:3` records the five-face Schur
gluing. `ROUTES.md:5` and `ROUTE_PORTFOLIO.md:9` use the unique cap after
enumerating signed supports through order five in a two-slice mixing test.
A gravity gluing law in `archive/campaigns/physics-loops-rollups-202608/CAMPAIGN_20260824_GRAVITY_MAINLINE.md:3051`
concerns a different integral.
The search for Wilson character activities or polymers, and for Kotecký–Preiss
or a KP bound or condition within 90 characters of $11/20$ or $0.55$,
returned no hits on the five refs. The same holds for `six.cycle pairing`,
`Hamilton cycle on (the )?six`, `doubled (plaquette )?(two.skeleton|2.skeleton)`
and `plaquette slot switch`.

Within this lane the following sources supply inputs.

- Row 833, `library/gap-rtailsos-opus.md`, C5, bounds the degree-two
  prefix sum through a plaquette by one. Row 2109,
  `library/gap-sfsheet-check-astra62.md`, gives the five short-area counts
  on the infinite lattice by hand and counts 127 connected doubled-cube
  classes on one fixed cube. Both calculations are reused below.
- Row 704, `library/gap-seed-sc-check.md:29`, proves the transverse
  slab girth $\min(4,n)$ for nonzero fixed-colour terms on the isotropic
  torus. Row 1886, `library/gap-strong-cluster-astra62.md:142`, gives full
  bare-gas KP through $\beta=1/6$ for all periods at least ten, with
  $a_S=|S|/12$ and extra face weight $e^{|S|/1200}$. Its slab argument
  starts at line 175. Below the slice is taken in the abstract sheet,
  so it also counts repeated tiles on rectangular tori.
- Rows 2097/2101, `library/gap-ecut-rank-astra62.md:116` and
  `library/gap-ecut-rank-check-opus.md`, bound a connected multiset of
  electric walks by labelled rooted trees. The sheet application also
  needs an inequality for colours on a shared plaquette.
- In Ethan Sussman and Levent Alpoge's outline, written with Claude and
  Codex, `YM4_sketch_500.tex:1150–1174,1271–1326,1357–1373` at
  `31a47c543775`, the root-tree recursion is proved under the activity
  hypothesis. They say “The estimate on the activities remains a separate
  analytic task.” See `library/sa-index/chunk-01.md:129–145` and
  `library/sa-index/obligations.md:36–44`. The sheet names give no hits in
  the outline chunks, obligations or complete-account statement index.
  Outline lines 19747–19754 assume a uniform criterion for an exterior-field
  gas (OSF14, `library/sa-index/chunk-18.md:49–55`). The “doubled cubes” at
  `theorem_0_complete_account_raw_II.tex:26458–26468` carry a partition
  of unity for Balaban's cover. They are different from two copies of a
  Wilson surface. Balaban's RG papers are credited through `library/lit-balaban.md`.
  No Balaban estimate enters the counting argument.
- The November 8 digest concerns earlier RG, geometry and source
  obligations. The sheet-name search gives no competing owner in
  `library/open-registry.md`, `library/open-core.md` or `library/l17c.md`.
  `FINISH.md` assigns this question to row 2111.

## Test fixed before computation

Fix $\beta=11/20$, $x=29/200$ and $\eta_*=4/10000$. Count distinct
connected sheets up to isomorphism **over the fixed lattice**, through one
fixed edge. Use the positive summands of row 2105, (3.11). First bound the
contribution of the doubled elementary cube and of the smallest degree-four
three-dimensional checkerboard on the admitted tori. Keep multiplicity per
plaquette, sheet connectivity and automorphisms explicit. A lower bound at
least $\eta_*$ refutes the strict inequality. A smaller lower bound gives
no upper bound on the sum.

The target is the full edge-rooted Wilson activity bound with explicit
$a,b>0$ on $\prod_{i=1}^4\mathbb Z/L_i$, every $L_i$ even and at least six.

$$
\sup_{e_0}\sum_{\Gamma:\,e_0\in E(\Gamma)}
|\phi_\beta(\Gamma)|\exp\big((a+b)|E(\Gamma)|\big)\le a .
$$

Here $\Gamma$ ranges over edge-connected plaquette supports and
$\phi_\beta$ sums their fixed-colour Haar integrals with the normalized
Wilson character coefficients from row 2105, §3.1.
For one sheet $F$ counts tiles and $r=2F-|E(\Sigma)|$, with distinct
base edges counted in $E(\Sigma)$.
Use the untwisted periodic Wilson measure of (3.1). Row 2016, Theorem
6.2(1), checked in row 2017, assumes two planar periods at least ten
and the other two at least six, and allows all fixed plaquette signs.
Our size condition includes its even-period subfamily and also $6^4$.
Row 2016's bare geometric statement allows odd periods too. Its $1/2$
result raises the two planar minima to fourteen.
The remaining tests concern lifting and the embedded tail, the connected
multiset bound, and high excess. The consumer check requires all three.
The kill rule ends the line if high excess has neither a proof nor an
exactly computed finite test that suffices. This note grants no status.

## The two prescribed families

**PROVED.** Write $R_j=I_j(\beta)/I_{j-1}(\beta)$ and $r_k=I_{k+1}/I_1$.
The sheet weights use $q_0=1$ and
$q_k=2^{2k-1}r_k/((k+1)!\,r_1^k)$ for $k\ge1$.
The positive Bessel series and recurrence in rows 2105/2109 give
$R_j=\beta/(2j+\beta R_{j+1})$. Thus $R_j<\beta/(2j)$ and
$R_j>\beta/(2j+\beta^2/(2j+2))$. In particular

$$
1\ge q_2=\frac{4R_3}{3R_2}>
\frac{128}{144+3\beta^2}>\frac78
\qquad(\beta=11/20).
$$

Each fixed edge belongs to $\binom32 2^2=12$ elementary three-cubes.
Row 2109's 127 connected classes give the **exact** doubled-cube
contribution $W_D=6096x^{12}q_2^6$. There are twelve occupied lattice
edges, so $r=24-12=12$. In particular
$6096x^{12}(7/8)^6<W_D\le6096x^{12}<\eta_*$. For the last comparison
use $x<1/6$ and $6096\cdot2500<6^{10}$.

**PROVED.** Use the degree-four three-dimensional checkerboard specified
in row 2105, §3.4(1), with one tile per occupied plaquette. In its coordinate
three-plane each edge has just four available plaquettes. Starting with a
face forces all four at each boundary edge. Face adjacency propagates this
to the whole periodic coordinate slice. If the slice has $n$ sites, it has
$F=3n$ faces and $3n$ edges, each carrying two sheet edges. Thus $r=F$.
The smallest admitted slice has $n=6^3=216$ and $F=648$.

Start with the boundaries of the $n/2$ black cubes. Every plaquette is used
once. Two black cubes meet at each edge. Their allowed displacements
$\pm e_i\pm e_j$ generate the even-sum lattice (including $2e_i$).
It projects onto the black sites for even periods, so the adjacency graph
is connected.
Choose a spanning tree. At its $n/2-1$ edges successively replace the two
within-cube pairs by either cross pairing. The face-dual graphs have even
degrees, so removing one edge in each component leaves both connected.
The new pairs join them. Tree order ensures that the two components
are distinct when joined. All choices give distinct sheets over the lattice
since each face occurs once. Splitting corner links into their cycles gives
the closed surface in the convention of (3.1).

There are three coordinate three-slices through a fixed edge of the
$6^4$ torus. Three pairings per lattice edge give an upper bound even if
disconnected assignments are included. Consequently the full rooted family
at its minimum size obeys

$$
12\,2^{107}x^{648}\ \le W_C\le 12(3x)^{648}<\eta_* .
$$

The upper bound also works on larger admitted tori, since $3x<1/2$.
Their combined upper bound fits since $6096/6^{12}<1/100000$
and $12/2^{16}<1/5000$. Neither small family triggers the stopping test.

## 1. Short sheets and the winding tail

**PROVED.** Cut a sheet by the middle of one slab in direction $i$.
The intersection in the abstract sheet is a union of circles, subdivided
into one segment per tile crossing the slab. After projection to the three
transverse directions each circle is a closed nonbacktracking nearest-neighbour
walk. Indeed, an immediate reversal would glue two tile edges on the same
base plaquette in that slab, forbidden in (3.1). This also treats repeated
tiles. The transverse torus graph is simple and bipartite, so each nonempty
slice uses at least four tiles, counted with multiplicity.

If all $L_i$ slabs in direction $i$ are occupied, then $F\ge4L_i\ge24$.
Thus for $F<24$ one can cut an empty slab in *each* direction. The carrier
lies in a product of four lattice paths, each with $L_i$ distinct vertices,
which lifts injectively to $\mathbb Z^4$. The lifted sheet keeps its
original self-intersections.
Conversely, a connected finite sheet on $\mathbb Z^4$ of span $D_i$ in
direction $i$ meets all $D_i$ intervening slabs. The same argument gives
$4D_i\le F$. For $F\le14$ the spans are at most three. Projection to the
torus preserves its incidences. Fixing one lift of the root face makes
this a bijection for embedded sheets of these areas.

Every closed sheet on an even torus has even area. Assign an edge in
direction $i$ based at $z$ the mod-two value $\sum_{j<i}z_j$. This
is well defined by even periodicity, and its coboundary evaluates to one
on every plaquette. Summing over the sheet counts all tile edges twice.
In particular there is no area-fifteen term.

**CITED and PROVED.** Row 2109's hand counts through a specified plaquette
at $F=6,8,10,12,14$ are $4,0,60,80,1092$, with none below six. The
bijection transfers these counts to every torus in this row. At every
root plaquette the prefix bound of row 833, C5, holds also for wrapping
sheets. Exploration pays $1/5$ at each of $F-1$ discoveries since an open
edge has at most five other plaquettes. Closing a degree-two edge is forced.
The resulting halting codes have total mass at most one. Consequently the
tail through **each** plaquette is at most $(5x)^{16}/5$ when $5x<1$.
Every embedded sheet through an edge meets exactly two of its six incident
plaquettes. Summing the six separate root bounds and dividing by two avoids
any interchange of unequal periods. With the factor four in (3.1),

$$
S_{\rm emb}\le
12\left(4x^6+60x^{10}+80x^{12}+1092x^{14}+(5x)^{16}/5\right).
$$

## 2. From a connected Wilson support to rooted sheet trees

**PROVED.** Write $Q(\Sigma)=\prod_{p\in\operatorname{supp}\Sigma}q_{k_p(\Sigma)}$,
one factor per **base** plaquette. A shared plaquette
can be assigned to separate sheet weights because

$$
q_{i+j}\le q_i q_j\qquad (i,j\ge0).
$$

Indeed $R_{j+1}<\beta/(2j+2)<R_j$ for $j\ge1$ and $0<\beta\le1$,
by the two recurrence bounds above. For $k\ge1$ the successive ratios
$q_{k+1}/q_k=4R_{k+2}/((k+2)R_2)$ decrease in $k$. Row 2105 gives
$q_2<q_1=q_0=1$, so the ratios decrease from $k=0$ as well. Multiplying
$j$ successive ratios starting at $i$ proves the display. It supplies all
the factors $Q(\Sigma)$ simultaneously on every shared face.

Call two sheet copies adjacent when they share a lattice edge, including
copies that cover a common plaquette. A sheet's face-dual graph is
connected. Thus its support is edge-connected, and the union of sheet
supports is edge-connected exactly when the graph of copies is connected.
A shared lattice vertex alone gives no adjacency. For each multiset its
union fixes $\Gamma$ uniquely. The polymer incompatibility in the Wilson
gas is intersection of the sets $E(\Gamma)$ of occupied lattice edges.
Since $|E(\Gamma)|\le\sum_\Sigma 2F(\Sigma)$, counting copies in this sum,
the exponential in the requested norm costs at most $e^{2(a+b)F}$ per sheet.

Set $w_y(\Sigma)=4y^{F(\Sigma)}Q(\Sigma)$ and $u=R_2e^{2(a+b)}$.
For $m$ sheet copies, ordering and dividing by $m!$ gives precisely
$1/\prod h_\Sigma!$ in (3.1). Each connected multiset covering $e_0$
has a root through $e_0$ and a spanning tree of its intersection graph.
Sum over all such choices. Fixing index 1 as root then gives the denominator
$(m-1)!$. Row 2097's labelled-tree argument applies with adjacency along
edges and no extra factor per meeting. At height zero put $T_0=w_u$. At
height $d+1$ it gives

$$
T_{d+1}(\Sigma)=w_u(\Sigma)\exp\!\left(
\sum_{\Sigma': E(\Sigma')\cap E(\Sigma)\ne\varnothing}T_d(\Sigma')
\right).
$$

Here $E(\Sigma)$ is the **image** edge set. The exponential counts an
unordered collection of child trees with its label factorials. If
$S(x)=\sup_e\sum_{\Sigma\ni e}w_x(\Sigma)$, the inductive bound
$T_d\le w_x$ gives a child exponent at most $2F(\Sigma)S(x)$. Thus
$R_2 e^{2(a+b)+2S(x)}\le x$ and $S(x)\le a$ suffice for the named
KP bound. First truncate the allowed shapes and tree heights. Monotone
increase removes both truncations. The argument also works when only
multisets from the embedded and low-excess classes enter the positive
majorant. Such a restriction applies to expansion terms, since one support
can admit both low- and high-excess colourings.

**PROVED, arithmetic.** Put $a=3/200$ and $b=1/1000$. Measured in units
of $1/100000$, the five terms of the embedded bound are strictly below
$45,1,1,1,1400$. For instance $x^3<61/20000$ bounds the first term.
For the next three use $x<3/20$, $720(3/20)^{10}<1/100000$, and
$960x^{12},13104x^{14}<720x^{10}$. For the tail use
$(29/40)^4<2763/10000$, $(2763/10000)^2<1527/20000$ and
$(1527/20000)^2<7/1200$.
Row 2109's corrected decoder gives $S_{\rm low}<3\rho^{1000}$, with
$\rho=(29/40)(100/99)(1011/1000)<3/4$. Since $(3/4)^{10}<3/50$,
$3\rho^{1000}<3(3/50)^4<4/100000$. The combined bound is
$S_{\rm emb}+S_{\rm low}<1452/100000$. Adding the *proposed* high
budget would give $1492/100000<3/200$.

Also $R_3>1760/19321>9/100$, so $R_2<1100/8099<17/125$.
The latter is strictly below $x(1-4a-2b)=13601/100000$.
The geometric series bounds $e^t\le(1-t)^{-1}$ for $0\le t<1$.
This proves the tree induction for the restricted terms and verifies
the room allocated to (3.11).

## 3. A finite counterexample to SF-IMM

**PROVED.** Double every plaquette of the torus. Let $V=\prod_i L_i$,
$P=6V$ be the number of base plaquettes, and $E=4V$ the number of base
edges. The following construction gives at least

$$
60^E\,4^P
$$

distinct **single connected** edge-nonbacktracking sheets over this fixed
lattice. Each has $F=2P=12V$. Every base edge has twelve tile sides,
hence $s_e=6$ and $r=5E=20V$. They all contain every root edge and
satisfy $1000r>F$.

1. Label the two tiles over each plaquette 0 and 1. At each base edge
   choose an undirected simple cycle on its six distinct incident
   plaquettes. There are $5!/2=60$ choices. Each plaquette on this cycle
   assigns its two slots to its two cycle neighbours, with two choices.
   The two assigned slots on each cycle bond are paired. This constructs
   six pairs and never pairs tiles projecting to the same plaquette.
   Fix an order on the neighbours to encode each assignment by one bit.
   Conversely, the labelled pairing recovers the cycle and all six bits.
   There are four independent incidence bits per base plaquette.
2. Choose one distinguished boundary edge on each plaquette. Fix the
   cycles and all $3P$ bits away from distinguished incidences. **Every**
   such partial assignment has a connected completion. To see this, start
   with any completion. Its dual multigraph has the $2P$ tiles as vertices
   and the paired tile sides as edges. Each vertex has degree four.
   Identify the two vertices over each base plaquette for a moment. The
   cycle at each edge now joins all six incident plaquettes. Since the
   full torus has a connected plaquette edge-adjacency graph, this quotient
   is connected. In particular, if the tile graph is disconnected,
   some plaquette $p$ has its two tiles in different components.
3. Flip the distinguished bit of that $p$. This interchanges the partners
   of the two slots at its distinguished edge and preserves every fixed
   bit and cycle. Each removed dual edge was in a different component.
   A finite even-degree graph has no bridge, since the sum of degrees on
   one side of a bridge would be odd. The two old components therefore
   remain internally connected after the removals. Both new edges join
   them. Each switch reduces the number of components by one, so iteration
   gives the claimed connected completion.
4. This gives at least $60^E 2^{3P}$ labelled connected pairings.
   Pairings determine the square gluings over lattice edges by matching
   their endpoints. At each base vertex the tile corners have
   two neighbours from these gluings. Their cycles are the abstract
   vertices, each with a circular link. The resulting connected abstract
   square surface is a closed two-manifold as in (3.1), including when
   several abstract vertices map to one lattice vertex.
   Over the identity of the base, a sheet with assigned tile labels
   recovers all its pairing data. There are at most $2^P$ ways to label a
   given sheet. The quotient therefore gives the asserted lower bound,
   including any automorphisms. Translations of the base are not taken
   in this quotient, just as in row 2109's cube count.

Each of these sheets contributes $4 x^{2P}q_2^P$ to the literal (3.11).
The rooted contribution of this finite family alone satisfies

$$
S_{\rm imm}^{\rm high}(x)\ \ge\ 4\left[60^2(4x^2 q_2)^3\right]^{2V}.
$$

At $x=29/200$ and $\beta=11/20$ we have
$4x^2q_2>4(29/200)^2(7/8)=5887/80000>1/14$.
Since $60^2=3600>14^3=2744$, the contribution exceeds **four** already
on $(\mathbb Z/6)^4$. On increasing tori the same lower bound grows
exponentially in the volume. This refutes the budget $4/10000$ and
indeed every fixed finite replacement budget at these parameters.

**PROVED, extent of the obstruction.** Keeping the row's $x=29/200$,
there is **no** positive $\beta\le1$ at which a finite uniform high-sheet
budget closes. In fact $q_2>128/147>6/7$ throughout that interval, and
$4(29/200)^2(6/7)>1/14$. Allowing $x$ to decrease does not rescue the
proposed tree proof at $11/20$. Any $x$ satisfying its induction obeys
$x\ge R_2$. Consequently

$$
4x^2q_2\ge4R_2^2 q_2=\tfrac{16}{3}r_2>
\tfrac{16}{3}\,\tfrac{19}{140}\,\tfrac1{11}
=\tfrac{76}{1155}>\tfrac4{61}.
$$

Here $R_2>1320/9721>19/140$ and $R_3>1760/19321>1/11$ by
the recurrence. The final comparison uses $76\cdot61=4636>4620$.
Since $3600\cdot4^3=230400>61^3=226981$, the growth factor
$60^2(4x^2q_2)^3$ exceeds one even at the uninflated face weight.
For variable $x$ and $\beta$, $3600((16/3)r_2(\beta))^3<1$ is necessary
for the proposed strict small budget. Passing this necessary test below
the obstruction would give no closing coupling. The small-family stop
condition did not occur.

**PROVED, scope.** There is only one physical all-colour-two assignment
on this full support. Its absolute contribution before the edge
exponential is at most $(9r_2)^P$ because each factor $d_2r_2$ is $3r_2$ and
each character has modulus at most three. In fact
$9r_2<9\beta^2/24<1/8$ at $11/20$. The exponentially many sheets lower
bound the positive expression (3.11). They give no lower bound on the
absolute Wilson polymer activity after Haar integration. Replacing that
expression by an upper bound which keeps the vertex contractions would
change step 3. The parenthetical “Equivalently” after (3.11) includes
this other sufficient route. A contraction estimate could hold even
though the displayed sheet sum violates its budget.

## 4. Consumer and verification disposition

Step 3 has a counterexample on the requested family. The premise for
checking the consumer feed is false. The wrapping-cluster cancellation,
the observable insertions for fixed-coupling `ExpClusters`, and the
periodic seed in row 2083, (1.5), and `lean/gapchain/GapChain/TheoremS.lean:531–600`
were therefore skipped. No full Wilson KP constants are certified here.

**Verification.** The mathematical bounds above have written counting,
switching and rational-comparison proofs. `ym4d-sfsheet2/check.py`
reproduced all budgets with integers and rational numbers. Direct
enumeration at one edge found 3,840 six-cycle pairings among 6,040
admissible pairings. On the actual $6^4$ torus the script started with
219 components on 15,552 tiles, made 218 switches, and rebuilt the final
dual graph from the pairs. It found one component and four sides at every
tile. This instance tests the implementation. The lower bound on the
number of distinct sheets uses the switching proof for every partial
assignment in §3.

From the lane directory, the two replay commands are

```sh
python3 -I ym4d-sfsheet2/check.py
lean -j1 -M1024 ym4d-sfsheet2/SheetBudget.lean
```

The Python run completed in under one second with single-thread numerical
settings. The second command needs Lean 4.36.0. The compiler was
unavailable in this session, so local kernel replay was skipped. The five
statements in `SheetBudget.lean` cover only the displayed integer
comparisons, including both strict growth tests. The trusted base on
replay is Lean 4.36.0's kernel with Init and ordinary `decide`. The file
adds no axioms. Surface enumeration, Bessel analysis and Wilson KP are
outside those five statements. A cross-provider check of the obstruction
remains outstanding under FINISH rule 12(g).

The Clay yardstick is $123/250=0.492$ on the wide family of rows
2016/2017, and $1/2$ with the two planar periods at least fourteen. The
weak endpoint is existential. This row supplies no gap lemma inside the band.

RESULT: The second-round kill rule ends this attempt at the named full Wilson KP inequality, which remains open. SF-IMM (3.11) is refuted at beta = 11/20 already on the even 6-by-6-by-6-by-6 torus. No beta or torus family is newly certified for full KP.
