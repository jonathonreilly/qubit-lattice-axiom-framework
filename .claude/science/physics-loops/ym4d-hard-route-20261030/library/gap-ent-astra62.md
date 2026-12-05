# Repo search

Row 2148, Codex, research draft at `438247cc2`. The first search of
`origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141`
found no Markdown or TeX match for signed site or vertex dilution, induced
plaquette complexes or spheres, induced cubical spheres or surfaces, sphere-type
supports, surface entropy, cube-chain counts or entropy, or enumeration of
cubical or plaquette surfaces. There is no row-specific prior digest at this pin.

**CITED.** The broader search for closed plaquette surfaces, cubical two-cycles,
degree-two sheets, quadrangulated spheres and vertex-link completions found
one file on all five refs. Theorem 2 in
`archive_unlanded/historic_intake_originals/branch05/1511_PLAQUETTE_OPEN_SURFACE_HIERARCHY_NOTE.md`
states that the least nonempty closed surface has six plaquettes and is the
boundary of an elementary cube. This fixes the first census entry. The refs,
in the order above, were `8b11ae2bb`, `f76f6c649`, `89faef229`,
`1e70c7211` and `c73ad7b17`. The November 8 digest
(`library/prior/repo-search-2026-11-08.md`, section 5) cites a degree-$D$
address-tree count $D^{2(N-1)}$ in `library/in1.md`. It has no surface
restriction. No competing owner turned up in `library/open-registry.md`.

**CITED.** Row 2109, `library/gap-sfsheet-check-astra62.md`, “Independent
embedded recount”, classifies closed face sets through area 14. Its 36
area-ten translation classes are boundaries of face-sharing cube pairs,
with their common square omitted. It also gives the mod-two facet-cut
description in the unit four-cube. Row 2146,
`library/gap-dilution-check-astra62.md`, identifies the rank-14 sphere
obtained by deleting antipodes. Row 2144, `library/gap-panel-astra62.md`,
passes a uniform signed dilution bound to the cubic seed. Row 2147,
`library/gap-vd-fable-2147.md` §§1.2, 2.3, gives the five chain counts and
the positive sphere contribution. Row 2118, `library/gap-walks-push-astra62.md`,
proves return rate five for unrestricted non-backtracking words at a fixed
directed edge on each of its finite tori. Its count allows repeated faces.
Credit to Carbon (agy) and Neon (agy) for the colouring and sheet constructions.

**CITED.** Row 833, `library/gap-rtailsos-opus.md`, Lemmas K1–K2, uses
terminal decoding and a sum of conditional weights at most one. Its
Proposition L proves that a code priced only by the two counts of known
and new plaquettes at a *lattice edge* cannot improve the base five.
The code below retains the complete cyclic order of faces at a vertex
and information at the next vertex.

**CITED.** The outline index, `library/sa-index/chunk-01.md` and
`library/sa-index/obligations.md`, locates the finite-polymer construction.
Ethan Sussman and Levent Alpoge, with Claude and Codex, define the compatible
family sum at `YM4_sketch_500.tex` lines 1161–1174 and assume
the rooted activity inequality at lines 1271–1279 (supplied revision
`31a47c543775`). These passages do not estimate the number of lattice
spheres. No estimate from Balaban's multiscale papers enters this counting
problem (`library/lit-balaban.md`).

The targeted names also returned no hits in the three raw Theorem 0
account files. For the sphere weight only, the outline's one-bond formula
GL3 and the positive series in GL4 are at `YM4_sketch_500.tex` lines
2195–2243, located by `library/sa-index/chunk-02.md`. The combinatorial
bound uses no physical normalisation.

## Falsifier criteria fixed before enumeration

Count translation classes in the fixed coordinate axes of the infinite
four-dimensional lattice. Include each unit plaquette with all four sites
present. Require every site to belong to the surface, each surface edge to
have two incident faces, each vertex link to be one cycle, and the connected
surface to have Euler characteristic two.

1. Enumerate small site ranks independently of the cube-chain construction.
   Check the first nonempty rank against the four choices of three coordinate
   axes of a unit cube. Independently test the five chain counts from row 2147
   with its own definition of a chain.
2. A repeatable family with a proved lower rate at least $41633/10000$
   refutes (ENT), K1. Finite counts alone cannot meet this test.
3. A rigorous upper rate strictly below $41633/10000$ proves (ENT).
   An upper-bound method whose certified rate is at least this large ends at
   K3 for that method. Record the missing restriction and its scope.

The deliverables are this note and replay sources in `ym4d-ent/`. The
threshold is the one registered in the brief. (THICK) belongs to a separate
obligation. The two band endpoints are the yardstick of rows 2116–2119.

## Exact small-rank falsifier

**PROVED.** The nonzero counts through rank 20 are $s_8=4$, $s_{14}=8$ and
$s_{20}=64$. To see the width cutoff, take any unit slab perpendicular to
an active axis from the minimum to the maximum coordinate. The sheet crosses
it by connectedness. Its vertical faces cut the midplane in a union of
simple lattice polygons. The two faces at a used vertical edge give degree
two at each section vertex. A length-four component would be a unit square.
Its eight lifted corners would induce a complete three-cube. The cube boundary
uses two faces at every edge and a full circular link at every vertex, so it
is the entire connected surface. For every other sphere, each crossed slab
uses at least six vertices on each of its two levels, by bipartiteness.
Span at least two thus needs at least 18 sites.

If all spans are at most one, translate the sphere into a unit four-cube. Use row 2109's facet
cut over the two-element field. Colour its eight facets red or blue. A
square belongs to the surface exactly when its incident facets differ.
A corner is absent exactly when its four facets have one colour. If an
opposite facet pair is monochromatic, an absent corner can only have that
colour. If some other axis is split, the facet of the other colour on that
axis has all eight corners present. If every axis is monochromatic, either
all corners are present or the surface is empty. Thus a nonempty induced
sphere other than a cube requires all four axes split. Its two missing
vertices are antipodes. Conversely, delete an antipodal pair. Relative to
one deleted corner, the surviving vertices have Hamming weights 1, 2, 3.
Every face runs from a singleton to a triple through the two intermediate
pairs. This is the boundary of a tetrahedron after putting a vertex on
each edge and in each triangular face and dividing each face into three
quadrilaterals. There are eight antipodal pairs in the unique bounding
four-cube. A unit three-cube has four orientations up to translation.

For span at least two, each extreme level needs a horizontal square. The
bottom edge of a vertical square there has only one possible vertical
square in the sheet, and it needs a second incident face. The same holds
at the top. If the extreme level had just six sites, all six would be in
the adjacent section, so any horizontal square on them would induce a
three-cube across the slab. Thus each end uses at least seven sites and
each interior level at least six. Through rank 20 the only possible layer
sizes for span two or more are $(7,6,7)$.

Both sections now use exactly the six middle sites. Their lattice edges
form an induced six-cycle, since a pair of adjacent section vertices forces
its vertical square. A planar six-cycle would bound a $1$ by $2$ rectangle
and have a chord. Indeed its two coordinate spans sum to at most three by
the perimeter, and six distinct vertices require that rectangle. In three
axes the polygon uses one edge each way on each axis and fits in a transverse
unit three-cube. Its two deleted corners are opposite. Adjacent deletions
leave seven edges and deletions at distance two leave a common neighbour
with degree one. Each end adds one corner to the hexagon. Any square there
needs this extra corner and three hexagon sites, so it lies in the same
three-cube. Adding either missing corner gives a disk of three squares on
the hexagon. The two independently chosen disks cap the two-slab cylinder.
The midpoint has no horizontal squares and the common sites across each
slab are exactly the hexagon, so this construction is induced. The unique
long axis, antipodal pair in the transverse cube, and ordered caps give
$4\cdot4\cdot2^2=64$ translation classes.

**ARGUED (integer enumeration).** `ym4d-ent/small_spheres.py` enumerated
all translation-normalised subsets of the unit four-cube. The extended run
also tested every $(7,6,7)$ choice in the three-level box. Both tests built
all squares from the sites and checked edge incidences, connected links,
coverage, global connectivity and Euler characteristic. They returned the
counts above. The geometric arguments give a hand verification.

**ARGUED (integer enumeration).** `ym4d-ent/cube_chains.py` gave
1, 18, 210, 2190, 20718 oriented paths with their first cube fixed, at
one through five cubes. Each extension must add four fresh vertices. Its
five faces outside the seam must be all the new squares. An excess square
persists since every later cap contributes five faces with fresh vertices.
At a fresh vertex the only new faces then belong to its cap. The three
incident directions in any newly completed cube force that cube to be the
cap. Thus these tests enforce row 2147's exact square and cube totals.
The new cube can share a whole square with an older cube only at its seam.
Forbidding the incoming seam on the next attachment keeps the square-sharing
graph a path, inductively. It follows that there are exactly two orientations
per unrooted chain of length at least two. The first cube has four orientations
up to translation. The resulting counts are **4, 36, 420, 4380, 41436**.
The first attachment has six choices of seam times three neighbours.
For two or more cubes, each edge of a retained seam lies in at least three
induced faces, excluding the chain from the sphere census. The finite
counts give no asymptotic falsifier.

## Growth of induced spheres

**PROVED (written proof).** For every $k\ge1$,

$$
 k s_k \le 3(7/2)^{k-2}.
$$

In particular $\limsup_{k\to\infty}s_k^{1/k}\le 7/2<41633/10000$.

### Exploration

Root a sphere at one of its sites and translate that site to zero. A ray
is one of the eight signed unit vectors. A square at $v$ corresponds to
an unordered pair of perpendicular rays at $v$. The full link at $v$ is
a simple cycle in the graph on the eight rays joining perpendicular pairs.
The graph has 24 edges.

Connectedness of faces across shared edges, two faces per edge and Euler
characteristic two also suffice to ensure a single link cycle at each site.
Splitting vertices along disconnected link cycles increases the Euler
characteristic and preserves face connectivity. The split complex has
mod-two Betti numbers $b_0=b_2=1$ because every two-cycle has constant
coefficient across adjacent faces. Its Euler characteristic is at most two,
so no split occurs.

Choose the full link at the root. Reveal its squares and their corners.
After each revelation include **every** square on the known sites.
Inducedness makes these extra squares compulsory. Discard choices that
change a previously declared full link or disagree with the link just
chosen. At the start of each block, process the lexicographically first
unprocessed neighbour across a surface edge from a processed vertex.
In the two cases described below the block may process a second vertex.
At every processed vertex the choice is its full link. A target gives one history.
When the frontier is empty, completeness of the processed links and
connectedness imply that the whole surface has been recovered.

Let $K$ be the graph of known link edges at the next vertex $v$, with
vertices given by the rays incident to those edges.
A processed neighbour $u$ supplies two faces containing $uv$. They give
a two-edge path $p,b,q$ in $K$, where $b=u-v$. A possible full link $C$
contains $K$. Write $j=|E(C)\setminus E(K)|$. The choice reveals $j$
new faces at $v$ and possibly more faces elsewhere. Set $x=2/7$. A block
revealing $m$ distinct new faces receives weight $x^m$. These weights sum
to at most one at each branching, as follows.

### Counting the possible links

A cycle already in $K$ gives at most one continuation, of weight one.
For an incomplete link with any valid completion the nonempty components
of $K$ are paths. Write $c$ for their number and $f$ for the number
of unused rays. One path has at least two edges, so $2c+1\le8$. Fix its
traversal direction. If the completion uses $t$ unused rays, order the
other $c-1$ paths and those $t$ singleton rays after the fixed path.
Each other path has two orientations. This gives at most
$$
 \binom ft 2^{c-1}(c+t-1)!\qquad\text{choices with }j=c+t.          \tag{1}
$$

The table gives upper counts $n_j$ by number of new faces. The last
column is $7^6\sum_j n_jx^j=\sum_j n_j2^j7^{6-j}$.
“Forbidden” means that one specified ray outside $K$ cannot be used.

| Known paths and restrictions | $j=1$ | $2$ | $3$ | $4$ | $5$ | $6$ | Numerator |
|---|---:|---:|---:|---:|---:|---:|---:|
| Two-edge path, perpendicular ends | 1 | 3 | 11 | 31 | 56 | 50 | 132658 |
| Two-edge path, opposite ends | 0 | 5 | 16 | 36 | 56 | 48 | 135764 |
| Three-edge path, opposite pair among four free rays | 1 | 4 | 10 | 16 | 12 | 0 | 114702 |
| Three-edge path, no opposite pair among four free rays | 1 | 3 | 9 | 18 | 18 | 0 | 105266 |
| One path with at most three usable free rays | 1 | 3 | 6 | 6 | 0 | 0 | 83594 |
| Two paths | 0 | 2 | 12 | 36 | 48 | 0 | 91112 |
| Three paths | 0 | 0 | 8 | 24 | 0 | 0 | 40768 |
| Two-edge path, perpendicular ends, forbidden, one opposite pair left | 1 | 3 | 7 | 12 | 10 | 0 | 93282 |
| Two-edge path, perpendicular ends, forbidden, no opposite pair left | 1 | 2 | 7 | 14 | 14 | 0 | 86142 |
| Two-edge path, opposite ends, forbidden | 0 | 4 | 10 | 16 | 12 | 0 | 81088 |

Here are the counts by hand. For a single path, traverse an ordered list
of $t$ unused rays between its endpoints. For the two-edge path these
are $q$ and $p$ in that order. Consecutive rays must be
perpendicular and $j=t+1$. Write $P(n,t)=n!/(n-t)!$ for $0\le t\le n$,
zero otherwise.

* For opposite ends of a two-edge path the five free rays contain two
  opposite pairs and $-b$. The empty list cannot close. For $t\ge1$ the
  count is $P(5,t)-4(t-1)P(3,t-2)+4(t-2)(t-3)P(1,t-4)$.
  Subtract each adjacent opposite pair as an oriented block and restore
  the lists containing both blocks.
* For perpendicular ends the five free rays are $-p,-q,-b$ and the pair
  on the fourth axis. The empty list can close. For $t\ge1$, excluding
  $-q$ at the start and $-p$ at the end gives
  $P(5,t)-2P(4,t-1)+P(3,t-2)$. Subtract the lists in which the opposite
  pair occurs as an oriented block and both endpoint tests pass. Their
  number is $2(t-1)P(3,t-2)-4(t-2)P(2,t-3)+2(t-3)P(1,t-4)$, by the
  same two endpoint exclusions after contracting the pair.
* With four free rays containing an opposite pair, the single-pair
  exclusion gives $P(4,t)-2(t-1)P(2,t-2)$ for $t\ge1$. If four free
  rays contain no opposite pair they use all four axes. After a
  three-edge path this makes the opposite of its terminal ray free.
  Forbidding that first choice leaves $3P(3,t-1)$ lists.
  With at most three free rays use (1). For two or three path components
  use (1) with $f\le3$ or $f\le1$, respectively.
* After forbidding one free ray at a two-edge path with perpendicular
  ends, a surviving opposite pair leaves at least one endpoint exclusion
  disjoint from the pair. With just that one endpoint exclusion, start
  with $P(4,t)-P(3,t-1)$. Subtract $2(t-1)P(2,t-2)$ for the block and
  restore $2(t-2)P(1,t-3)$ for its overlap with the excluded endpoint.
  If the opposite pair was broken, both distinct endpoint exclusions
  survive, giving $P(4,t)-2P(3,t-1)+P(2,t-2)$. For opposite ends at
  least one whole opposite pair survives, so use the single-pair exclusion.

Two consequences will be used. First, except for the first two rows,
an unrestricted incomplete $K$ has one-vertex weight sum at most one
(the denominator is $7^6=117649$). Second, **every incomplete $K$ with
one forbidden ray** has weight sum at most $4/5$. For a path of length
at least three there are now at most three usable free rays. The two-
and three-component bounds still apply. Over these cases and the final
three table rows the largest numerator is $93282$, and
$5\cdot93282=466410<470596=4\cdot117649$.

### Where inducedness saves a factor

Only a single known two-edge path can exceed the one-vertex budget. In
these two table rows call a choice *eligible* if the full link $C$ has at
least five rays, or if it has four rays and its one new ray has no opposite
in $C$. For a four-ray completion its new ray must connect both $p$ and $q$.
The only such ray with its opposite in $C$ is $-b$.

We claim that, for each eligible choice costing $j$ new faces at $v$, the
total weight to the end of this block is at most $(4/5)x^j$. If the
induced closure already adds a face beyond those $j$, end the block here.
Its weight is at most $x^{j+1}\le(4/5)x^j$. Otherwise we exhibit a neighbour
$w$ with an **incomplete** known link and a **forbidden** ray and process
$w$ as the second vertex.

Choose a new link ray $r\in V(C)\setminus V(K)$ at $v$. Prefer a ray
whose site $w=v+r$ was unknown before this step, breaking ties in a fixed
order. A previously processed neighbour would already have exposed the
edge $wv$ and both its faces, putting $r$ in $K$. Hence $w$ is unprocessed. Write $a,d$ for the two neighbours
of $r$ in the cycle $C$.

1. If $w$ is fresh, only the two new squares on $vw$ have been revealed
   at $w$. They give a path and its link is incomplete. If no new ray site
   is fresh, all sites $v+h$ for $h\in V(C)$ were known. For each new
   square at $v$ its diagonal corner was then absent before the step,
   since the three other corners were known and the old set was closed
   under induced squares. In particular $w+a$ is fresh. The ray $a$ at
   $w$ belongs to precisely one revealed face. Its endpoint $w+a$ was
   absent, and only one new face at $v$ contains that diagonal.
   We are in the case of no additional forced faces. A degree-one ray
   in the known link proves incompleteness here too.
2. There is a ray $h$ of $C$ outside $\{r,a,d\}$ perpendicular to $r$.
   With at least five rays there are at least two rays left and only one
   can be $-r$. With four, eligibility excludes $-r$. The site $w+h$
   must be absent from the target. Indeed, $v,w,v+h$ are already sites,
   so $w+h$ would force a square joining $r$ to $h$ at $v$. This would
   change the declared full link $C$, where $r$ already has neighbours
   $a,d$. Thus $h$ is forbidden at $w$.

The complete processed link at $v$ supplies a known two-edge path at $w$.
The forbidden-ray estimate therefore pays at most $4/5$ for this second
choice. There is no requirement on the next block. All other choices
take one vertex only.

For perpendicular ends the total one-vertex sum is
$M=132658/117649$. The ineligible choices have weight at most $L=x+x^2$
(the triangle and the $-b$ completion). For opposite ends the corresponding
numbers are $M=135764/117649$ and $L=x^2$. Even if some choices are rejected,
the block sum is bounded by $(4M+L)/5$, using the table of all candidate
cycles. Its two upper bounds are respectively
$$
 \frac{573850}{588245}<1,\qquad \frac{552660}{588245}<1.
$$
All other known links already satisfy the one-vertex bound, including
a complete link which costs zero faces. This proves the block estimate.

### Counting the terminal histories

Give a history with $A'$ distinct revealed faces weight $x^{A'}$.
At block boundaries the sum of child weights is at most the parent weight.
The first two table rows also bound the root weights. Fix a middle ray
there. Of its six perpendicular rays, three unordered pairs are opposite
and twelve are perpendicular. Each cycle of length $d$ contains exactly
$d$ two-edge paths counted by their middle rays. Hence the number of
$d$-cycles is $8(12n_{d-2}^{\perp}+3n_{d-2}^{\rm opp})/d$, using the
exact first two rows. For $d=3,\ldots,8$ the counts are respectively
$32,102,288,640,960,744$. The sum of these counts times $x^d$ is
$14439776/5764801<3$. Any further forced root faces only reduce it.

Induct on block depth, carrying a terminal leaf's weight forward unchanged.
The terminal weight up to any depth is at most three. A $k$-site target terminates
within $k$ blocks since each block processes at least one new vertex.
Each edge belongs to two of the $A$ squares, so $2E=4A$. Euler's formula
$k-E+A=2$ gives $A=k-2$ and therefore terminal weight $x^{k-2}$.
Each finite translation class has $k$ distinct translates rooted at zero,
since a nonzero translation cannot preserve a nonempty finite set.
This proves the claimed bound including its prefactor.

On the even rectangular four-tori of the dilution family, all periods are
at least 26. At a fixed vertex every signed ray, incident square and
diagonal corner used in the two-vertex argument retains its lattice
incidences. The same proof bounds the number of $k$-site spheres through
that vertex by $3(7/2)^{k-2}$, including spheres crossing a periodic
seam. Summing over the root counts each support exactly $k$ times.

## Consequence for the sphere terms at Wilson coupling one

**PROVED using the CITED sphere formula.** Fix the normalisation first.
For $u=\tfrac12\operatorname{tr}g=\cos\theta$, the Haar eigenangle on
$[0,\pi]$ has density
$(2/\pi)\sin^2\theta\,d\theta$. Integration by parts gives
$M_{2j}/M_{2j-2}=(2j-1)/(2j+2)$ for $M_m=\mathbb E u^m$. Thus
$M_2=1/4$ and $M_{10}=21/512$. The character
$\sin((n+1)\theta)/\sin\theta$ has dimension $n+1$ at the identity.
For the fundamental character $2u$, the derivative at zero of its
normalised convolution eigenvalue is $\mathbb E[(2u)u]/2=1/4$,
in agreement with the leading term of $I_2(\beta)/I_1(\beta)$.

Row 2147, Proposition B, and the disk gluing in row 2140,
`library/gap-ineq-search-astra62.md`, give the sphere contribution
$D(X)=\log(1+\sum_{n\ge1}(n+1)^2 r_n^A)$, with
$r_n=I_{n+1}(\beta)/I_1(\beta)$. In the positive series for $I_j$,
the ratio of corresponding terms for $I_{j+1}$ and $I_j$ is
$\beta/[2(j+\ell+1)]$ at series index $\ell$. For $0<\beta\le1$, each
ratio $I_{j+1}/I_j$ with $j\ge1$ is at most $1/4$. Their product from
$j=1$ through $n$ gives $r_n\le4^{-n}$. Using
$\log(1+t)\le t$ gives $D(X)\le c\,4^{-A}$, where
$c=\sum_{n\ge1}(n+1)^2\,4^{1-n}<\infty$. Consequently the absolute
sum over $k$-site spheres through a fixed site is at most
$3c(7/8)^{k-2}$ on every torus in the dilution family.
This certifies a sphere-only rate at $\beta=1$. The contribution from
thick supports in row 2147 remains open.

## Verification and scope

**ARGUED (independent finite calculation by the author).** In
`ym4d-ent/`, run `python3 -IB small_spheres.py`,
`python3 -IB cube_chains.py` and `python3 -IB link_polynomials.py`.
The aggregate outputs are in `ym4d-ent/checks.out`. The last script
enumerates all simple closing arcs of both two-edge
path types, then every partial subgraph containing that path. Its
largest forbidden-ray weight was $13326/16807<4/5$. The two block
bounds were $114770/117649$ and $110532/117649$. The arithmetic in the
proof follows from the displayed counts and does not rely on Python.
All three runs took less than a minute with BLAS threads set to one.
The sandbox declined the initial priority adjustment and the checks
inherited the runner's priority. Row 2147's program deduplicates whole site
sets modulo translation and recounts all complete cubes. The recount here
uses new faces and oriented paths. It reproduces the two large chain numbers
by integer code. These diagnostic counts have no kernel certificate.

`ym4d-ent/VertexLinks.lean` is the Lean 4.36.0 replay source for the two
closing-arc counts, the ten integer numerators, the root weight and the
budget comparisons.
The replay command is `lean -M 2048 VertexLinks.lean` in `ym4d-ent/`.
The intended trusted base is the Lean kernel with `Init` and ordinary
`decide`. The exploration and its geometric cases have written proofs.
No Lean executable was available in this checkout's environment, so no
kernel theorem is reported as replayed. No cross-provider check has run.
This is research text and grants no audit or ledger status.

**GUESSED in row 2147.** The uniform signed dilution rate for all supports
at $\beta=1$ remains open. The strong endpoint stays $7/10$ and the weak
endpoint stays existential. This row establishes the specified combinatorial
input and the sphere subtotal.

RESULT: PROVED (ENT), growth at most 7/2 in Z^4. At beta = 1 the sphere subtotal has uniform rate at most 7/8 on every even rectangular four-torus with all periods at least 26. No new coupling for full (VD) or the cubic seed. No kill kind.
