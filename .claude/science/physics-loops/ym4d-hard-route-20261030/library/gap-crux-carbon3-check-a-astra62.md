# Repo search

Row 2017. Codex (assigned gpt-6.2-astra, xhigh), cross-provider check of
Carbon's row 2016 at `7b696fafb`. Research text only. Line numbers for
Carbon refer to `library/gap-crux-carbon3.md` at this pin.

The lead's 8 November digest searched main and PRs 10114, 10133, 10134
and 10141. It predates these endpoint claims. I checked the closest
soft-route passages on PR 10114. `MASS_GAP_LOCAL_BLOCK_ASTRA.md`, 106–149,
gives a one-step correlation lower bound. `CODEX_REVIEW_SEAM.md`, 21–46,
and `LIMIT.md`, 365–380 and 520–538, retain the coarse covariance.
`LFPRICE.md`, 350–362, leaves the matched boundary logarithms open.
None gives Carbon's Wilson block upper bound or its electric-pair scalar.
The target-specific prior is absent. No registry row duplicates this
check. Row 2018 owns the other sections.

The direct prior is [row 1854](gap-strong-bigblock-astra62.md), 36–64 (pins and child returns), [row 1889](gap-strong-planar-astra62.md),
36–83, 116–131, 155–167 (star prices and row updates), and [check 1981](gap-agy1130-check-astra62.md),
79–91 (the separate kernel calculation for the older $0.4838$ pair update).
[Row 1912](gap-irx-dobrushin-astra62.md) and [check 1916](gap-irx-dobrushin-astra62-check-opus.md) supply the whole-block criterion and perturbation. [Row 1978](gap-crux-exercise-agy.md), Theorem 8.1, supplies the terminal comparisons. [Check 1910](gap-strong-planar-astra62-check-opus.md), F2–F6, gives the prior review of the alternating-star and height arguments.

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their
text, give the Bessel series and ratio at outline 2209–2239 and the Wilson
normalization at 6844–6850 (revision `31a47c543775`, index chunks 02 and 06).
Their one-dimensional seam at 7765–7771 (chunk 07) concerns a retained bond.
CA-I 49495–49511 separates a gauge-space admission condition from an
operator theorem. Neither supplies a signed-square or 64-pair estimate.

**Finding.** The separate finite certificates below verify both strong
endpoints, $123/250$ and $1/2$, on their specified torus families. The
height result at $52021/100000$ still uses the physical boundary split
in row 1889. The one-step 64-pair scalar estimate survives a repair to
its locality proof. These results concern fixed couplings.

## Lemma 6.1, lines 404–410

**(1) HOLDS.** Extend $M$ to zero by continuity. Put $u=r^2/4$ and
$S_h=\sum_{j\ge0}u^j/[j!(j+h)!]$. Then $S'_h=S_{h+1}$,
$a=S_2/(2S_1)$, and $M=(S_2^2-S_1S_3)/(4S_1^2)$. Vandermonde's
identity gives the coefficient of $u^j$ in $S_h S_k$ as
$(2j+h+k)!/[j!(j+h)!(j+k)!(j+h+k)!]$. Substitution gives exactly $d_j$
and $R_j d_j$ in line 405. To prove $(48+24u)M\le1$, compare the coefficient at each $j$ using $48R_0=1$ and
$R_{j-1}d_{j-1}/(2d_j)=j/[8(j+2)(j+3)]$.
After clearing the positive denominator the required coefficient difference
is $j(j-1)(j^2+7j+18)$. At zero $M(0)=1/48$. This proves the first
bound for every $r$. For the second, use
$I_1/I_2=4/r+I_3/I_2$ and
$I_3/I_2=r/(6+r I_4/I_3)\ge r/(6+r^2/8)$. Inverting gives
$a\le(48+r^2)/(192+12r^2)$. The polynomial tests at eight integers in
Lean are consistent with this algebra.

**(2) HOLDS.** Row 1889, 94 and 125–131, represents
$M(\sqrt t)=\tfrac12\int \lambda^2(1+\lambda^2t)^{-2}d\mu$, with
$\lambda^2<1/8$. It is decreasing and convex. For exterior field length
$h\le5s$, Taylor's integral remainder after the linear term has sign
minus. Its magnitude divided by $c^2$ is at most the integral of
$(hs)^2(1-v)M(\sqrt{h^2+s^2-2hsv})$ on $[0,1]$. For each spectral
value the derivative in $h$ has the sign of $1+\lambda^2(s^2-h^2)$. Then
interchange $h,s$ for the other derivative. Both are positive away from
zero since $25(53/100)^2<8$. The worst values are $5\beta,\beta$.
On the two half intervals convexity bounds the integrand's curvature factor
by its secants. Integration against $1-v$ gives the weights
$5/24,6/24,1/24$ at arguments $26\beta^2,21\beta^2,16\beta^2$.
The omitted ratios are smaller than all six retained ones. Indeed the
numerator of $R_j/R_{j+1}-1$, over $(2j+5)(j+2)(j+3)$, is
$6j^2+30j+30$. Thus the six-term mean $B$ bounds $M$ from above.

**(3) HOLDS on the Wilson star of (2).** Each coupling has size $s$.
Each spectator staple has norm at most $s$. These hypotheses also hold
along the straight interpolation of a single staple. In the notation of
line 410, the derivative numerator has coefficient
$c_m=\sum_{j+k=m}(j+2-k)R_jd_jd_k$, $0\le j,k\le5$.
[LeafBounds.lean](../ym4d-carbon3-check-a/LeafBounds.lean) checks all eleven
strict signs directly from these factorials, and checks at $53/100$ both
domain tests in line 408 and $D_s+E_3\le1/16$. It ran with Lean 4.36.0,
`decide +kernel`. Reported axioms for these rational calculations are
`propext`, `Classical.choice`, `Quot.sound`. Since $Q(u)>0$, the factor
$u/Q^2$ proves strict increase for $u>0$. This proves the claimed
monotonicity of $D_*$ even beyond the range where it is used as a defect.

With $n=m-1$, each of the other $n$ integrated leaves adds at most $s$
to the linear field. Thus $|F|\le(6-m)s+ns=5s$. Row 1889, 59–83,
bounds the centre residual by $nD_*$ in oscillation and the extra leaf
log oscillation by $E_n$. If $|F|\le\beta+3/4$, the ordinary leaf
remainder costs at most $s^2|F|^2/96\le D_s$. Otherwise the leaf costs at
most $D_*$, and the conditional centre field has length at least
$|F|-s>3/4$. The improvement $99/100$ at the centre pays for the leaf
factor $A(1,D_*,E_n)\le100/99$. In either case sampling the marked leaf
first gives the product in (6.2). A direct kick uses $A(m,D_*,0)$.
The ordinary star update also bounds these two prices by the geometric
return factor $1/(1-mx^2)$ times $x,x^2$, respectively. Take each
minimum before coupling the retained marginal. For $m=0$ only the direct
kick remains. All denominators stay positive, and each upper price is
nondecreasing up to the endpoint. Check 1910, 94–108, covers the analytic
susceptibility estimates used here.

## Seam transport, lines 349–376

**Theorem 5.1(1)–(2) HOLD.** Integrate the exact fibre identity of row 1981,
103, over the bridges with normalized Haar measure. Factoring out the
constant in (5.1) gives (5.2) with the printed plus sign. Bridge differences
kill the constant, including in the bound through $21/100$. On a coarse
plaquette the four distinct bridge signs have mean product zero, so the
pierced fourth-order tile vanishes in the average of the logarithm.
The fine change $U\mapsto\eta U$ preserves Haar and pushes a pinned
two-link product to $\tilde\eta V$. Changing the summation variable to
$\tilde\eta\sigma$ proves both identities in (5.3). These are exact at
every coupling. A cochain move preserves the flux class. Equality of
scalars in distinct flux classes requires the comparison in (3).

**Theorem 5.1(3) HOLDS WITH CORRECTION to the locality proof.** The proposed ball
in line 370 can wrap around a spatial circle. For example $n=8$,
$u=48$ gives coarse spatial period 4 and proposed radius 5. An injective
box of side 11 from the infinite lattice does not fit. A marked plaquette
also need not be supported on just two adjacent cells after star
integration. For example take the $(0,1)$ face based at $(1,1,1,1)$.
The outgoing 0-link is a star. Its three companions are surviving links
based in coarse cells $0,e_0,e_1$ (row 1981's cell stencil, lines 11–23
of [CellIncidence.lean.in](../ym4d-agy1130-check/CellIncidence.lean.in)).
At positive coupling and all other data identity with positive signs,
flipping any one companion changes the marked staple from $I$ to $-I$
while the other five staples stay $I$. The conditional marked expectation
changes sign. What matters is its **temporal** range. The following argument
gives (5.4), including a volume-independent choice of its constant.

* Differentiate (5.1) before decimation, as in lines 368–369. Each summand
  is the pin average of the **signed** marked plaquette. That summand itself
  is invariant under moving the seam by a cochain because the plaquette
  and its sign transform together and the signed pins are permuted.
  This allows a different seam representative and a different pin coupling
  for each marked plaquette. On any time interval the cochain in line 367
  has coboundary on the two end slices only. On spatial faces its parallel
  factors cancel. Thus seams can be moved to any chosen time slab in each
  of the eight sectors. On the doubled torus the flux is the XOR.
* Pair the two copies with the first and second halves of the doubled torus
  by translation by 0 or $u$ fine steps. These are even shifts. Around
  each paired mark use the common *periodic spatial torus* times coarse
  times $[-q,q]$, relative to the mark's base cell, with
  $q=\lfloor u/8\rfloor$. Its time length is less than $u/2$. Put the seams
  at the opposite coarse time on each torus. The nearest short-torus seam
  is at distance at least $2q$. Match the product bridge signs exactly
  on the common cylinder and extend with independent signs outside.
* Use the 31-type positive vector $a$ of row 1979, (1.4),
  [original weights](../agy-ladder/CruxLadderAgy.lean#L361).
  Put $\kappa=\max a/\min a$. Row 1981, 103–105 and 119, checks the
  physical stencil, including its range of at most one coarse cell.
  For sign data the same range follows because a surviving-link conditional
  reads incident faces and faces incident to their eliminated star.
  Their bases differ from the link base by at most two fine time units.
  Thus the conditional functions agree for cells at $|t|\le q-1$.
  Condition outside the cylinder and couple the two heat baths inside.
  With stationary marginals, coordinate discrepancies satisfy the
  nonnegative Dobrushin inequalities at every agreeing site by taking Cesàro averages of
  random-scan updates. At other sites the chord is at
  most 2. Iteration for $q-2$ steps from $|t|\le1$ gives discrepancy at
  most $2\kappa\,q_{\rm fib}(\beta)^{q-2}$. Each step moves time by at
  most one and the weighted row norm at $\theta\beta$ is bounded by
  $q_{\rm fib}(\beta)$. This argument also works at $q=2$ with zero steps.
* A marked face contains at most one eliminated link. Without it the sum
  of its coordinate Lipschitz constants is at most 4. With it, condition
  on the surviving links. The three companion links cost at most 3 in
  total. Changing the six three-link staples costs at most
  $18\theta\beta/4$ more, by the single-spin chord bound. The resulting
  observable uses only coarse time cells $|t|\le1$ because each possible base lies between one fine time step before and two after the
  marked base. All its pins and signs there agree. The two cases have
  total slope at most 6. Sum over $12n^3u$ paired marks and integrate.
  One admissible $C_{\rm fib}$ is $144\kappa$. At $\beta=0$ the defect is
  zero directly. This proves the bound also for even $16\le u<24$.
  [Fibre.lean.in](../ym4d-carbon3-check-a/Fibre.lean.in) checks the exact
  maximum $133097090/135691641$ against the original 31 rows and weights
  and gives $\kappa\le10000/5931$. This kernel check reports no axioms.

The Python checks at Section 5 script lines 173–205 cover the XOR move at
$(n,u)=(4,4)$ and the signed local slab match at $n=2$,
$u=16,18,24$. They provide finite examples. The above proof gives the
uniformity. The scalar estimate is for one blocking step through $19/50$.
The coarse partition-function term in (5.2) is still present.

**Remark 5.2(1) HOLDS.** Each of the 16 positive base corners supplies
six faces. The variable $V_j$ occupies one fine link after tree gauge.
For each of its three transverse directions the forward face is based in
its cell and the backward one in the preceding cell in that direction.
This proves the local derivative count in line 373.

**Remark 5.2(2) HOLDS WITH CORRECTION to the derivative argument.**
On the open ball the transformation acts on every retained plaquette and
permutes the pins in its orbit average. Thus the open anchor at line 375 is seam
covariant, including its additive constant. The full-fibre upper bounds still apply after deleting plaquettes.
In the rotated-star comparison one can
omit the affected kicks and bound all remaining couplings and the return
denominator by their full strengths. The statement about decrease in line
376 applies to these majorants. For a bridge tangent of norm one the
direct score $\partial_j S_b$ is a sum of at most three differentiated
Wilson traces with coefficient $\beta$. A change of any other factor in
one trace costs at most its chord times $\beta$, by multilinearity and
unit norm. Thus this local score has bounded **fine-variable slopes**, as
required at row 1981, 195–199. Its absolute value bound alone would not
compare its expectations in two fibres. After integrating independent
stars the same comparison applies to the conditional score, using the
six-staple estimate above. The differentiated expectation also contains
a covariance with the local bridge score. Conditional covariance over a
common eliminated link has bounded range. The covariance of the lifted
means decays by the 31-link comparison. The direct term vanishes unless
the bridge meets the cell's faces. Summing the remaining exponential bound
over cell distances costs a finite sum of a cubic polynomial times a
geometric sequence. This gives the claimed uniform anchored slope.
For differences of full and cut expectations, apply the boundary
comparison to the local score as well as to the product in the covariance
when both supports are far from the cut, as in row 1978, 534. For separated
supports use the covariance decay in each law. The statement repairs
compatibility and the individual slope input. The numerical mixed budget
and a consumer's required small radius are separate hypotheses.

## The physical row and the adjoint, lines 402 and 425–431

**Row geometry HOLDS.** Lift the square vertices to $[0,N-1]^2$ at
normal coordinates zero. The bases of *all* links on incident faces lie
in $[-1,N]^2\times[-1,1]^2$. Reduction is injective on this window for
the stated lower periods and all larger ones. An exterior link on an
incident face needs one perpendicular step to bring an endpoint into the
square. The violated transverse interval and the sign of that step are
unique (row 1854, 38–46). Thus the face is unique. In the bridge case its
internal bond determines the axial direction. In the corner case either
planar axis is available. After fixing internal axial rails and pinning
one of the marked spokes, exactly one active link receives the first
field change. Pinning a joining rung in the section of a changed parent
spoke likewise leaves just its matching child spoke. The Haar lift in
row 1854, 46–58, couples the tree rotations identically. It charges the
original chord cost on free links and zero on common pins and rails.

Inside a row the four normals at $t$ form a 4-cycle in cyclic order
$+2,+3,-2,-3$. Matching normals meet at successive axial sections. At
each end one axial outward link meets the four end normals. A rung meets
all spokes at its section and the adjacent rungs of its own sequence.
Opposite rung sequences share no face. A face
with two active parallel links uses the other axis for their displacement.
For intersecting active spokes its two axes are fixed by their directions.
The other two sides of each such face are fixed when the row is sampled.
The exterior input on the marked face leaves one free link after its pin.
A child-to-parent return can change a field on the matching parent spoke
or on a spoke incident to the front rung, one field kick per incident
face (row 1854, 48–64, and row 1889, 157–167). In particular an incoming
perturbation is never allowed to vary an unpriced two-spin rotation.

Quaternion multiplication by a fixed unit and inversion are orthogonal
on the four real coordinates. A two-free-link trace is therefore one
bilinear term with signed orthogonal matrix. Each one-free-link face
contributes a vector of norm at most the coupling. The six incident faces
give $|F_u|+\beta\deg(u)\le6\beta$. This is the conditional action with
**all** other links fixed. Integrating a child generally changes that
action. Axial and cyclic neighbours of a normal reverse its parity, so
each eliminated set is independent. A retained normal sees at most four
eliminated neighbours. An end spoke or a rung sees at most two of its
four normals in either parity. Pin deletion can only remove incidences.
Signs change the orthogonal factors, so the same prices apply to every
fixed pattern, including patterns without translation symmetry.

**(6.5)–(6.6) HOLD WITH CORRECTION at line 431.** Write $R$ for the
nonnegative child-return matrix. For fixed parity let $M_{jk}$ bound the
change at retained $j$ due to $k$. A direct neighbour contributes $d_{m_j}$.
Each common eliminated neighbour contributes $c_{m_j}$ when $k\ne j$.
If the same $k$ changes several staples, change them one at a time and
add their costs. Each intermediate field still satisfies the six-face
bound. The star price already includes the return to $j$ itself. Given
the retained links, the independent leaf lift adds $x$ per neighbour and
$x$ for a source at the leaf itself. For a reward column $g$ this gives
$\tilde g_k=g_k+x\sum_{e\sim k}g_e$ (sum over eliminated $e$). The retained
source column is $d_{m_s}e_s$ for a retained input. For an eliminated input
it has entries $c_{m_j}$ at its retained neighbours. Contracting either
column against $(I-M^T)^{-1}\tilde g$ gives (6.6), including the extra
$xg_s$ for an eliminated input.

The strict radii belong to **$M$ and $G_0R$**. Line 431 assigns them to
their complements. At zero coupling the former matrices vanish and the
complements are identity matrices. For a positive witness and unit reward,
$M^T\hat v\le\hat v-\mathbf1$ gives contraction in the $\hat v$-weighted
sup norm. Next $G_0R\widehat W\le\widehat W-G_0\mathbf1$, with
$G_0\mathbf1>0$ at positive coupling. The analogous weighted norm gives
the second strict radius. At zero handle both matrices directly.
For any other reward $C\ge0$, (6.5) bounds the inverse applied to
$\tilde g$ because the inverse is a nonnegative Neumann series. Equation
(6.6) now gives $G_0 C+G_0R\widehat W\le\widehat W$. In the conditional
comparison of row 1854, 46–64, each excursion into a child either pays
its terminal reward or returns a source to the row. Thus the first $k$
returns cost at most $\sum_{j<k}(G_0R)^jG_0C$, componentwise. The possible
remaining response is bounded by $(G_0R)^k$ times a finite sensitivity
vector. Such a vector exists on each fixed finite block by differentiating
its bounded smooth Wilson density on the compact product of groups.
The strict radius sends this remainder to zero. The supersolution bounds
every partial sum, so $W_{\rm true}\le\widehat W$.
The parity policy is fixed for each input **before** selecting a reward.
All return columns then bound the same linear comparison. A separate
minimization over root axes and pins is valid for each exterior event,
where the entire terminal reward has already been specified.

## The square verifier and the consumer

Carbon's Section 6 Python script builds links and plaquettes at lines
55–68 and 328–351. Lines 370–435 implement the row graph, both parities
and the columns of $M$. The weights in (6.2) are rounded **up** on a
$10^{-10}$ grid at 317–326. The scaled integer eliminations at 184–206 and
437–503 only propose vectors. Lines 505–552 use exact fractions to verify
both adjoints against the *same* $g=C+R\widehat W$ and to test every source
against its chosen parity. Lines 209–314 test transposition on one
width-one, four-section example. The algebra above gives the general case.

At width one the outer rungs are free. At later widths the next child takes
them. Lines 560–610 add its terminal payment and each return to the
corresponding spoke. The return reward is one on each free front site
adjacent to that particular parent spoke. The rung at entry is pinned.
Lines 622–674 join the two child arms to a root by a translation and a
reflection. A missing arm leaves its outward rungs in the row. A return
to a pinned root coordinate has zero cost. Both transformations preserve
the signed-normal labels and the index of each axial end.

There are $N(N-1)$ child geometries. Each has a unit reward, a terminal
reward and $4N+2$ return rewards, one per parent spoke. There are
$N(4N+2)+2N$ root geometries, each with two rewards. Hence the counts
are $56(36)+288(2)=2592$ and $132(52)+624(2)=8112$. Each count is of
**right-hand sides**. Each system has two adjoint vectors and one outer
vector. It counts neither sign assignments nor individual scalar tests.
Lines 676–714 choose an allowed pin/axis for each exterior link and sum
the full terminal costs by **input** direction. For a fixed exterior $j$,
translating the square puts its possible incidences in bijection with
the events of that direction in one template. This combinatorial count
uses translation invariance of the upper prices only. The signed law
itself may vary with position. A hand count gives $4N+4$ exterior
link–face incidences from planar faces, $8N(N-1)+32N$ from mixed faces
and $8N^2$ from normal faces. In the mixed count there are four normal
directions per internal planar bond, and each face based at a planar end
with only one square vertex has two exterior links. Thus the unique-face
counts are $16N^2+28N+4$, or 1252 and 2644.

A test that is 1-Lipschitz for $d_v=\sum v_i|\Delta U_i|$ has coordinate
slopes at most $v_i$. Conversely these slopes imply the joint bound by
changing one link at a time. Kantorovich–Rubinstein duality on the compact
block thus turns the bound for **all** such tests into the whole-block
Wasserstein bound of row 1912, 92–99, (5). Divide the four event sums by
$n_\mu v_\mu$, with $n_P=N(N+1)$, $n_N=2N^2$ per direction, $v_N=1$.
This is the comparison queried at Carbon 418 and 421.

**Terminal implications.** Once this bound has margin $\Delta$ uniformly
from zero to the endpoint, row 1912, 318–323, applies to the joint block.
Here $1\le v_i\le3$, $n_N/n_P=2N/(N+1)<2$, $b=6N^2+2N$, $h=N+3$.
Take $r_*=\Delta/(64b)$, $s=1+\Delta/(8h)$, $q_*=1-\Delta/2$.
Route A pays for all polymers by tilting the whole block, including terms
that meet siblings or grandchildren (check 1916, 100–113). The small-square
parameters are as follows.

| $N$ | $\Delta$ | $r_*$ | $s$ | $q_*$ | $D=2\sum_{i\in B}v_i$ |
|---:|---:|---:|---:|---:|---:|
| 8 | $3/1000$ | $3/25600000$ | $1+3/88000$ | $1997/2000$ | $25256/25$ |
| 12 | $3/500$ | $1/9472000$ | $1+1/20000$ | $997/1000$ | $57036/25$ |

For the height clause, row 1889, 389–393 and 585–602, gives
$v_P=517948/258531$ and the two contributions to the *same* directional
test. The bulk contributes $176085443407/176087500000$, and the boundary
contributes $1021047/132808441856$. Subtract both from one. The margin is exactly the
fraction in line 423, greater than $399/10^8$. Use the smaller margin in
(21) and $D\le12n_P+4n_N$. Check 1910, 125–148 and 185–195, accepts the
finite open-square history split (7a) at reading level. The height
implication **HOLDS on that premise**, including all fixed signs for (5).
The unconditional height step remains a GAP at that split. This does not
use either of the small-square systems.

Row 1978, Theorem 8.1, 507–513, requires untwisted cubes $N'^4$,
$(256N')^4$, and matched slabs $(512u')^3\times t'$ for $t'=u',2u'$.
Use connected gauge-invariant polymers in row 1912 norm (1). Through
$k=\lfloor N'/16\rfloor$ or $\lfloor u'/16\rfloor$ the short terms come
from a common translation-covariant lift including constants. They must
also transform with the electric seam. A common bulk scalar cancels.
Independent choices of signs, potentials or arbitrary scalar offsets on
the volumes do not give a partition comparison. Equations (8.1)–(8.2)
then bound the full cubic defect by $85/27$ and each of the 64 log
defects by $13/1000$. Adding a matched fine-fibre defect at most $3/10$
and summing the exponentiated inequalities gives purity at least
$\exp(-313/1000)>457/625$ in the fine transfer identity. The bare
untwisted seed and purity from row 1854, 273–285, use the spatial square
and sufficiently large boxes of the specified aspects. The all-sign
clustering conclusion concerns covariance decay in lattice distance.

**All larger even sizes.** The literal terminal predicate tests one size
$T_0$, either $2^{30}$ or $2^{66}$. Here is the extension needed at
lines 419–423. In (8.1)–(8.2) the exponential terms are constant multiples
of $T^p s^{-T/4}$, $p\le8$. This decreases for $T\ge T_0$ since
$T_0\log s\ge T_0(s-1)/s>32$. For the height entry use
$h=2^{31}+3<2^{32}$ and $s<2$. For the floor term, with $t=T-T_0\ge0$,
$(T/T_0)^4\le\exp(4t/T_0)\le 2^{t/32}$ since $\log 2\ge1/2$.
Also $\lfloor T/16\rfloor\ge400+t/32$. Thus the floor term at $T$ is
bounded by the budget using $T_0^4/2^{400}$ in Lean, even between jumps
of the floor. The geometry condition follows from $T\ge8(h+3)$.
The size comparison is terminal. It supplies no calibrated sequence of
blocked actions in any one of the three balls.

## What the filed Lean theorem checks

At the pin the lead's Lean 4.36.0 receipt supersedes Carbon 380–392's
pending label. The single theorem at Lean 558–580 proves eight closed
Boolean equalities using kernel reduction, with no axioms reported.
For Section 0 the relevant prior receipt is row 1981, 79–91 and 221–239:
the old $0.4838$ square required an additional kernel calculation at
$v_P=43/25$. The previous strip front also omitted a scale factor. The
present receipt has the following scope.

| Field and Carbon line | Lean lines | Verdict on the stated formal coverage |
|---|---|---|
| 1, 383 | 55–72 | HOLDS for the two polynomial grids and the numerator/denominator arithmetic in the tangent identity. Identification with the angle and the Watson enclosure uses analysis. |
| 2, 384 | 79–125 | HOLDS for the supplied moment surplus and the signed Clifford matrix products. The source of the moment summands is external to the predicate. |
| 3, 385 | 131–150 | HOLDS WITH CORRECTION. It sums the given bridge counts and checks rational comparisons. It does not enumerate self-avoiding bridges or evaluate a Bessel function. |
| 4, 386 | 156–162 | HOLDS WITH CORRECTION. It tests integer inequalities used in the pi, exponential, variance and purity estimates. It has no real-valued constant $\pi$ or physical-slice variance. |
| 5, 387 | 243–344, 346–378 | HOLDS for eight even four-bit masks, one fixed numerator below one fixed denominator, and both three-type strip tests at 0.468 and 0.472. Those tests include the restored $10^4$ at 306–307, both directional branches and their budgets. The fibre fraction comes from the prior 31-type comparison. No cochain, arbitrary-period fibre or 64-pair decay theorem occurs here. |
| 6, 388 | 37–49, 169–206, 385–429 | HOLDS WITH CORRECTION. It checks eight evaluations of the degree-four identity, two comparisons of **supplied** maxima with their caps, and the height weight and margin arithmetic. The three size tests floor and cap repeated squaring downward and check four error budgets at one size each. The finite-square systems and their directional sums are absent. |
| 7, 389 | 435–442 | HOLDS for the printed rational comparisons. The geometrical response sums that supply their numerators are external inputs. |
| 8, 390 | 449–552 | HOLDS for the 16-site parity-cell colouring, the finite quaternion identities and the comparisons of supplied constants. Extension to other tori and the response inequalities need their accompanying proofs. |

In particular, Section 5's Python parser is a mirror. The lead's kernel
receipt is the formal check of the predicates it mirrors. The presence
of the three terminal tests in field 6 cannot establish their Wilson
premises. Carbon's JSON retains prices, counts and final maxima. The vectors exist only inside the Section 6 Python run.

## Independent finite certificates for this check

The unmodified verifier ran under the machine numeric lock with
`python3 -I`, one BLAS thread, in a new scratch directory. It printed PASS
and recreated Carbon's Section 6 JSON byte for byte. Its SHA-256 is
`480773911a6086c362dff4705f2d0a2ceb35d5063df5f03a57dcb8aba46b211f`.
This run establishes reproducibility. The separate kernel calculation
below checks the inequalities independently of the proposer.

At $N=8$, Lean accepted all 56 child geometries, 288 root geometries,
the 1252 exterior events and the four normalized totals. The 355 generated
test files contain 4876 kernel decisions. The maximum is bounded by
$398590533/400000000<997/1000$. Thus the earlier arithmetic gap in the
submitted evidence for (6.3) is closed by this check.

At $N=12$, Lean accepted 132 child geometries, 624 root geometries, the
2644 exterior events and all four directional bounds. The 771 generated
files contain 15152 kernel decisions. They give
$3575162633/3600000000<497/500$ in (6.4). Both maxima bound the Wilson
response from above. Equality refers to the largest computed payment.

The independent checker shares Carbon's **proposals**, from the pinned
Python code. Its checking equations and its enumeration are separate.
[Prices.lean](../ym4d-carbon3-check-a/Prices.lean) compares both tables
of outward-rounded prices directly with (6.1)–(6.2). For each square,
[Square.lean](../ym4d-carbon3-check-a/Square.lean) uses the spoke/end/rung
description above. Lines 24–47 define the graph and free sites, 65–111 check each source and reward, and 117–180 construct physical faces and price exterior events. For each active site it checks the neighbour list,
leaf counts, fixed input parity, $g=C+R\widehat W$, both columns of (6.5)
where retained, and the chosen direct inequality in (6.6). All chosen
normal inputs are retained, so no eliminated-input estimate is needed in
this policy. Width one uses no child table. For each larger width the
checker reads the preceding certified payments. At entry it equates the
entire output of the matching spoke to the exported terminal and return
payments. At the root it uses both appropriate widths, omits returns to the
pin, and checks the terminal price on every free link.

The witness scale is $F=10^8$ and the price scale is $P=10^{10}$. One
base-$2^{192}$ digit holds one right-hand side. The checker tests that
each witness digit fits in 40 bits. There are at most 74 active slots and
two children. The sum of child coefficients is below $2^{41}$ per
entry, each $g$ digit in units $F^2$ is below $2^{89}$, and each side of
the scaled adjoint inequality is below $2^{130}$. These follow by bounding
the sums by 74 terms, $F<2^{27}$, $P<2^{34}$ and at most 36 one- or
two-step contributions per column. Thus no digit carries into the next.
Adding $2^{191}$ in each upper digit before subtraction tests all scalar
inequalities by their high bits. A packed integer is only a representation
of the independent calculations.

For the final sum the checker generates candidate links throughout the
bounding window in each direction and constructs their six physical
faces. It skips internal and irrelevant links, checks that a responding
link has one block face, locates the two active links in the root row, and
takes the smaller of the certified costs of the two legal pins. Where
both axes work it takes the smaller cost over axes too. Every group of
nine candidate bases is checked against the common payments table. The
four final inequalities read those same sums with their own multiplicities
and weights. This last step would detect a swapped denominator or a missed
event. [Witness exporter](../ym4d-carbon3-check-a/export_square.py) ·
[Replay driver](../ym4d-carbon3-check-a/replay.py) ·
[Run receipt](../ym4d-carbon3-check-a/receipt.txt)

[Geometry.lean.in](../ym4d-carbon3-check-a/Geometry.lean.in) checks each
link of the maximal row against its six physical plaquettes, and every
parent spoke against its child row. Its 54 kernel decisions cover both
sizes. All other rows follow by translation, reflection and deletion of
fixed sites. [DirectionSums.lean](../ym4d-carbon3-check-a/DirectionSums.lean)
checks the following totals directly against the payments used in (6.3)
and (6.4). Each entry is the sum multiplied by $10^8$.

| Side | Planar 0 | Planar 1 | Normal 2 | Normal 3 |
|---:|---:|---:|---:|---:|
| 8 | 12359418628 | 12359418628 | 12754897056 | 12754897056 |
| 12 | 27953561750 | 27953561750 | 28601301060 | 28601301064 |

The standard Lean 4.36.0 kernel checked the finite propositions over
natural and rational numbers. No native solver or floating-point result
enters these proofs. Across the two full square runs and the geometry
tests the only reported axiom is `propext`. The eight directional equalities
and the 31-row fibre cap report no axioms. The rational price and lemma
tests also report `Classical.choice` and `Quot.sound`. The interpretation
of the checked predicates as bounds on Wilson conditionals, the coupling
proofs and the limit in the Neumann series are written arguments.
The following commands replay the two stages from the lane directory on
the Mac mini. Detailed logs and generated Lean inputs stay in the
private scratch directory.

```sh
work=$(mktemp -d /tmp/sa-gap-crux-carbon3-check-a-replay.XXXXXX)
python3 -I ym4d-carbon3-check-a/replay.py "$work" original
python3 -I ym4d-carbon3-check-a/replay.py "$work" kernel
```

## Meaning of the band

The coordinate in the [band ledger](gap-band-ledger-opus.md) is
$y=\beta$ for the bare Wilson plaquette weight. Its lines 136, 149–150 and
223–227 describe an existential weak release floor $y_F$, the earlier
finite-square strong endpoint, and the extra input for a blocked action.
At Carbon 396–400, 419, 575 and 581, square brackets can label the two edges
on that chart. The strong estimate includes $123/250$. The remaining
open interval between the edges on the wide family is $(123/250,y_F)$.
The $1/2$ calculation needs two planar periods at least 14. The
$52021/100000$ height implication has a different period condition and
the premise (7a).

Carbon 420 gives 14 as a sufficient planar period for this choice of **square**. The calculation does not establish a global minimum. Check
1910, F6, 132–145, already uses slabs or a whole-torus block for the bare
test on smaller tori, with much poorer constants. It does not supply the
new 12-square margins or terminal radii there. The release and these
fixed-coupling exits are different inputs. To admit a calibrated
trajectory one must still exhibit compatible blocked actions at the
required fine cutoffs, with the common short terms and the scalar
comparison needed by the consumer. No step here produces them.

## Verdicts

Line numbers refer to [Carbon's row 2016](gap-crux-carbon3.md). The verdict
on each theorem includes its physical hypotheses.

| Claim | Verdict | Reason or correction |
|---|---|---|
| §0.2 baseline used here, 33–45 | HOLDS | Row 1981 supplies the earlier $0.4838$ margin at $v_P=43/25$ and the failure of identity-pinned seam transport. Its prior Lean and analytic qualifications carry forward. |
| Theorem 5.1(1), 354–357 | HOLDS | The orbit anchor is constant in the coarse links. Its fourth-order signed coarse tile averages to zero. |
| Theorem 5.1(2), 358–359 | HOLDS | The Haar change of variables permutes the entire centre-pin orbit. |
| Theorem 5.1(3), 360–362, 367–370 | HOLDS WITH CORRECTION | Compare each signed mark on a common spatial torus times a time interval. This gives (5.4) for all 64 pairs through $19/50$. The two-cell support assertion at 370 FAILS. |
| Remark 5.2(1), 372–373 | HOLDS | Six incidences per bridge, at most three in one cell. |
| Remark 5.2(2), 374–376 | HOLDS WITH CORRECTION | Use fine-variable slopes of the differentiated score and the open-boundary comparison. A bound on its value alone omits a term. |
| §5.2, fields 1–8, 380–392 | HOLDS WITH CORRECTION | The filed Nat/Bool theorem compiles. The field-by-field table above spells out each predicate. Claiming formal coverage of the finite-square systems or the uniform seam estimate from that theorem alone is a GAP. |
| Lemma 6.1(1), 404–405 | HOLDS | Series convolution and the Bessel recurrence give both bounds, including the limit at zero. |
| Lemma 6.1(2), 406–407 | HOLDS | A decreasing coefficient ratio controls the discarded tail. Convexity gives the three secant weights. |
| Lemma 6.1(3), 408–410 | HOLDS | On the stated Wilson star, all eleven coefficients are positive and both cases for the centre field give (6.2). |
| Theorem 6.2 proof step 1, 402, 427 | HOLDS | Each physical conditional row is pairwise before marginalization. Each signed face pays once in the degree or field bound. |
| Theorem 6.2 proof step 2, 428–431 | HOLDS WITH CORRECTION | No two eliminated normals share a face. The literal spectral-radius assertion at 431 FAILS at zero. Apply the unit-reward argument to $M$ and $G_0R$ to obtain $W_{\rm true}\le\widehat W$. |
| Theorem 6.2(1), 416–419, (6.3) | HOLDS WITH CORRECTION | The separate kernel certificates supply the missing finite proof through $123/250$ on the stated $8$-square family. Use the matched consumer hypotheses and the extension from $2^{30}$ to every larger even size. |
| Theorem 6.2(2), 420–422, (6.4) | HOLDS WITH CORRECTION | The separate certificates give the bound through $1/2$ with planar periods at least 14. This is a sufficient size for this square. The same terminal compatibility and fine-fibre premises apply. |
| Theorem 6.2(3), 416, 423 | HOLDS on the stated premise | The terminal height implication at $52021/100000$ uses row 1889 (7a), planar periods at least $2^{31}+2$, other periods at least 6, and matched terminal sizes at least $2^{66}$. Removing the physical boundary-split premise leaves a GAP. |
| Wide-scope band, 396–400, 419, 575, 581 | HOLDS WITH CORRECTION | The endpoints describe a fixed-coupling chart in bare Wilson units. The open interval is $(123/250,y_F)$. Calibrated admission remains a GAP. |

RESULT: The wide-family fixed-coupling strong endpoint reaches 123/250. The 12-square family reaches 1/2. The height exit at 52021/100000 remains conditional on row 1889 (7a). The one-step scalar comparison holds through 19/50 for all 64 electric pairs after the locality repair. No calibrated trajectory entry follows.
