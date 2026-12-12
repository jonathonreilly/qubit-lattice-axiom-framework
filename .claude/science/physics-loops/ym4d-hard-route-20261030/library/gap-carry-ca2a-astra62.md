# Repo search

**CITED.** The lead's 8 November search covered main and PRs 10114, 10133, 10134 and 10141. There is no target-specific prior file at the assigned pin, `0d5ae455d`. I checked the following hits and searched those refs and PR 10144 outside this lane for the reconstructed fourth edge, the two CARRY notes and the kept-factor proposition. Only the registry on main and PR 10141 matched. I checked the refreshed heads, including main at `8b11ae2bb95e` and PR 10141 at `a2f6a430e251`. The three main source passages below are identical on that PR. [Lead's digest, §§9 and 12](prior/repo-search-2026-11-08.md)

| Source checked | What it gives here |
|---|---|
| Main, `research/ym4d/library/st1-r4.md` 1703–1707 and `layer-thm-part.md` 1333–1341 | Identifying two collars requires their constraints and pivots to match. Applying an inverse at a boundary also requires the boundary action to match. |
| Main, `research/ym4d/library/in1.md` 175–195 | A common envelope before taking external suprema is an input. This concerns an integral. |
| PR 10114, `GLOBAL_RETURN_HISTORY_ASTRA.md` 43–65 and `BARE_COUPLING_MATCH_ASTRA.md` 362–375 | The soft route keeps the exterior factors in a conditional identity and controls a saddle prefactor on a fixed domain. Neither result estimates a physical link returned by two hard histories. |
| This lane, rows 1569, 1578 and 1711 | The signed response, the fourth-edge interpretation, the terminal first-cut exclusion and the two force directions are prior work. Row 1711 gives a two-sided force bound for each stationary profile. [1569](gap-univk-strip-cut-astra62.md), [1578](gap-univk-strip-tau-astra62.md), [1711](gap-carry-a1-build-astra62.md) |

The CARRY ladder assigns CA2a to row 1718. Registry rows 58–60 cover a shell response, a scalar remainder and two kept factors. Each lists owner `none`. GEOH-O6 concerns lifting the whole carrier of a stored term. Here the only boxes we lift are the eligible class boxes of O 17583, as in the earlier geometry notes. [Ladder](ladders/CARRY.md), [registry](open-registry.md), [GEOH-O6](geoh-o6.md), [box geometry](geo-3.md)

## Result

**PROVED by hand on the full periodic planar class (8d).** At a common physical read the old displacement satisfies $\tau=0$. Both first variations in (10) vanish, for either bare mesh and either direction. One may take $C_{\rm cut}=1$. The old datum is constant along the face. At one place on it we join two old centres by a fine path and return along three coarse edges. The unselected links determine its transport at the common point. Its trace measures the displacement even when the coarse average on the old side must be recomputed. This proves a step left open in row 1711.

## Work plan

1. Check the pinned sources, the CARRY ladder, row 1711 and the open registry. Record which results already cover this family.
2. Use the outline and complete-account indices to locate the equations for the returned old datum, the two responses and the cutoff constants. Read the cited ranges.
3. Test estimate (10) on admitted planar data. Track the common seam frame, the order of constants and the factor of the face amplitude.
4. Record the proof or an admitted counterexample if one follows. Give the exact remaining step in the ladder update.

## The native comparison

**CITED.** Ethan Sussman, Levent Alpoge, Claude and Codex are the authors of the source text. Their construction uses Tadeusz Bałaban's multiscale method, including his ordinary integration (O 17516, CMP 119, §3) and his test for small quiet components (O 17575, CMP 122, p. 177). O is their short outline at `31a47c543775`. I and III are parts of their complete account at that revision. Y is their long outline, `YM4_1400.tex`, blob `72610b9f832e`. O 7957–7984 defines the one-step average. O 9607–9623 gives the determining bonds and seam test. O 17516–17532 gives the ordinary strip and retained constraint. I 54287–54300 credits Bałaban for reconstruction in a preparatory collar. [Published outline](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L17516), [complete account, part I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L54287), [part III, comparison chart](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L11866), [outline index](sa-index/README.md), [part I index](sa-index/ca-4.12-4.19/chunk-10.md)

**CITED.** Fix the torus in the admitted range, the block and chart constants, and $0<a<1$ as in row 1711. Take any cutoff pair in that comparison, with the same physical forming grids, aligned ordinary history and common point $\xi$. Keep the four passing evaluations at radii $a,1$ and crossing increments of either sign. The physical group fields at the old and outgoing determining bonds must have profile (8d) in the seam frame. In A every determining link is the identity. In B each old horizontal link is $\exp(-i\tau H/L)$, $H=\operatorname{diag}(1,-1)$. Every other determining link is 1. The actual group values at the individual bonds enter this hypothesis. The bare interval means in row 1569, equation (1), prescribe these link values. III 11866–11903 gives the common chart, and III 11927–11949 gives its aligned labels. Write $\ell_n=[\![\delta]\!]^{\natural+}_n$ for the full nonnegative load of III 12013–12055. I 156837–156857 labels the positivity proposition “Proof outstanding”. Here both runs admit the common point by hypothesis. [Profile (8d)](gap-univk-strip-cut-astra62.md), [statement (10)](gap-carry-a1-build-astra62.md)

## What wrapping prevents

**PROVED for the ordinary geometry.** In row 1569, lines 42–49 and 167–168, the old region is a whole periodic slab. Its tangential circles run all the way round the torus. Let $t=j+1$ be the forming step and $D=\Omega_t^c$ the old slab. Write $Z_q=\Lambda_q^c$ for the large-field region just before the level-$q$ box operation. By O 17319–17325, $Z_t$ contains $D$ and two surrounding layers of cells. Let $C_t$ be the component containing $D$. In particular $C_t$ contains a full tangential circle. No allowed box can contain this circle. O 17583 states that “no cell, no box and no neighbourhood of a box wraps around the torus”. The allowed box therefore lifts to the covering lattice. A closed path inside that lift has zero torus winding. The operation $\mathbf R_t$ can act only on a component contained in such a box. It leaves $C_t$ live.

At the next step the hull of the live region and its eight-cell enlargement are in $\Omega_{t+1}^c$. Thus one component of $Z_{t+1}$ contains that same circle and all of $C_t$. Induction gives this conclusion at each remaining step in torus range. Joining another component preserves the circle. This rules out a later healing, arrest or box restoration **of this component**. Earlier marks that it contains can still supply lower graphs. [Region rule and box condition](sa-index/chunk-16.md)

The same reasoning applies if the face is read from a later determining list. A preparation replaces an older complement inside its component by a subset of that complement (O 17415–17429). The surviving slab already lay in the original ordinary complement. Its two-cell neighbourhood belongs to the protected component. Thus the adjacent nodes there retain the original ordinary boundary.

**CITED.** An older graph can survive inside the wrapping component. Y 75967–75995 distinguishes its outputs from original Haar inputs. Y 76015–76045 also distinguishes a restored field from an old determining slot at the same bond. The following construction locates specific original inputs.

### A free patch on a face of the slab

**PROVED.** Use level-$j$ lattice units and the periodic $\ell^\infty$ distance here. A level-$t$ edge has length $L$. Write $s_j=M\check R_j$ for the side of a level-$j$ cell. The scale choices in O 5586–5596 and 17334 give $M\ge L^2 M_2$ and $M_2\ge1$. On the weak scaffold $\check R_j\ge1$. Thus $s_j\ge L^2$. Row 1711 fixes odd $L\ge25$ for its two force directions. Distinct components of $Z_j$ have at least one cell of separation (O 17449, Y 76819–76825). These inequalities leave more than $12L$ between distinct components, even allowing one lattice spacing at each boundary.

Take the first level-$t$ centres on the old side of either face. Fix their third coordinate. When level $t+1$ is present, choose it off the central residue of its blocks, in level-$t$ units. Vary the first and fourth coordinates. The centres and their squares make a periodic two-dimensional sheet. Every centre is one level-$t$ edge from $\Omega_t$. If a live level-$j$ component came within $5L$ of a centre, the adjacent site in $\Omega_t$ would lie within $6L$ of that component. The eight level-$t$ cell layers of $\Omega_t^c$ contain this whole neighbourhood. Thus live components miss all centres by more than $5L$, in each run.

There is a centre $y_0$ whose closed $5L$ neighbourhood misses the pre-removal $Z_j$ of **both** runs. We prove this even if their lists of healed components differ. O 17407–17418 and 17451 distinguish a full history from its standing label. At the bare bottom there is no preceding component list.

Suppose each centre lies within $5L$ of a component in one of the two runs. Only removed components can supply these distances. Assign each square to one such component at its lower left corner. A square lies within $6L$ of its component in the periodic sup distance. Two squares of the same run meeting at a vertex must have the same component, since their components would be at most $12L$ apart. For each component, its assigned squares lie in its enclosing box padded by $6L<s_j$. This box lifts to the covering lattice by O 17575–17583. On those squares we can therefore use single-valued lifted first and fourth coordinates, including across a periodic seam.

Orient horizontal edges in direction 1 and vertical edges in direction 4. For two real edge functions $a,b$ with zero oriented sum round each square, set
$$
 I(a,b)=\sum_Q(a_{\rm bottom}b_{\rm right}-a_{\rm left}b_{\rm top}).
$$
Adding a vertex difference $du$ to $a$ leaves $I$ fixed. Indeed, the added summand on a square is the boundary sum of the edge function $u_{\rm start} b$. This follows on expanding and using that the boundary sum of $b$ is zero. The boundary sums cancel on the torus. Adding $dv$ to $b$ also leaves $I$ fixed. Its change is the negative boundary sum of $a\,v_{\rm end}$, using the zero boundary sum of $a$.

Take $a,b$ to be the first and fourth coordinate increments divided by their respective periods. Their boundary sums are zero and $I(a,b)=1$, by summing the normalized areas of the squares. On vertices of squares assigned to run A, let $u$ be their lifted first coordinate divided by its period. This is well defined because incident A squares have the same component. Extend $u$ to the other vertices by zero. In run B make $v$ in the same way from the lifted fourth coordinate. Then $a-du$ vanishes on every edge of an A square and $b-dv$ on every edge of a B square. Every summand in $I(a-du,b-dv)$ is zero. This contradicts $I(a,b)=1$ and proves the claim. The centre can depend on both histories. The parameter $\tau$ is the same on the whole face.

### A closed path through original coordinates

**PROVED as a test of the physical inputs.** Put $y_1=y_0+L e_1$ on the same old row, where $e_\mu$ are level-$j$ unit steps. Join $y_0$ to $y_1$ by the old fine path
$$
y_0\longrightarrow y_0+e_3\longrightarrow y_1+e_3\longrightarrow y_1.
$$
Its two short steps stay within the respective blocks. Its horizontal crossing is offset by one fine step in direction 3. No step is a middle pivot at scale $j$. Close the path from $y_1$ to $y_0$ using the two outward normal determining links and the horizontal determining link immediately across the cut, all of level $t$. The products use inverse matrices when the path reverses a link. The three coarse links also miss every level-$t$ middle pivot by the choice of the third coordinate. The fine path runs in $\Omega_t^c$. The coarse links have an end in $\Omega_t$ and lie in $C_t$.

On profile (8d), the two short steps and the three coarse links have value 1. The $L$ horizontal fine steps have product $\exp(-i\tau H)$ in B and 1 in A. Thus the group angle of this closed path is $|\tau|$ in B and zero in A. All site-frame factors cancel up to conjugation at $y_0$, including different site gauges in the two runs. This test avoids both the recomputed face pivot and the use of a single open edge in two possibly different gauges. The varied fine crossing in (8d) is normal to the face. The fine path uses directions 1 and 3. The angle thus has this value at every tangential position and at both signs of the test. The constant $\tau$ measured here is the one in (10) at the filed address.

## Why this path survives the return

**PROVED for the actual ordinary rows of (8d).** Use A's level numbers for both runs. The extra bare level in B is below the common forming grids. The label fixes the standing regions, partitions and frame choices on those grids (III 11811–11829, 11927–11949). The patch construction also allows different lists of earlier healed components. In the common chart only the indicated live and ejected variables take a right multiplier. Y 130224–130238 gives the rule for the rest of the chart, “Elsewhere keep the raw variables.” We use that rule only after tracing the actual links (III 11866–11886).

### Fine links at the forming step

The fine path lies in two old level-$t$ blocks, clear of $Z_j$. Hence its links lie in $\Lambda_j\subset\Omega_j$. An unresolved average into level $j$ has **both** ends outside $\Omega_j$. A level-$j$ link here is an original Haar input. Earlier fields may enter its weight. At the bare bottom the input is the bare link itself. This is the endpoint rule of Y 75980–75995 and 76326–76343.

Each fine link has both ends outside $\Omega_t$. O 17528 says the step “stores $V_j$ together with its constraint” on $\Omega_t^c$. It shifts strip fluctuations only on the bonds incident to $\Omega_t$ (O 17526–17532, Y 102998–103018). Its gauge draw fixes the level-$t$ centres $y_0,y_1$, so it preserves the product along the fine path (Y 75397–75404).

Consider any row into level $t$ that reads a link of the path. Its two blocks extend at most $2L$ from the link. The path reaches at most $L+1$ from $y_0$. The row's middle bond is therefore inside the clear $5L$ neighbourhood. If the row is raw, its middle is an original Haar input. Y 75645–75666 and 76129–76136 prescribe that bond for the inverse. A row released on the ordinary strip also solves its own middle bond. This pivot is private to the row (O 8167–8176). The fine path misses all these pivots.

At fixed target the inverse changes only the selected bond. The Borel formula keeps every nonpivot on each branch, including the version that keeps the fallback (Y 75298–75338). If the target is free, direct substitution of its average also preserves every path link.

### The three coarse links at the next step

Each of the three has an endpoint in $\Omega_t$. The ordinary strip solves the fine pivot at its prescribed outgoing value (Y 75847–75854). The unresolved targets instead have both ends outside $\Omega_t$ (Y 75980–75987, 72245–72260). Thus each of the three is an original level-$t$ group coordinate. All three are in $C_t$, clear of any box operation at $t$. If $t$ is the last level, they are raw outgoing coordinates at the read.

If there is a next step, its eight layers put the full double blocks of the three links in $\Omega_{t+1}^c$. Consider any row into level $t+1$ that reads one of them. One endpoint block meets $\Omega_t$. In fact the entire block lies in $\Omega_t$. This region is a union of complete next blocks on the nested centred grids, since its cell side is divisible by $L$ (O 5591–5596, 17334, Y 75476–75482). The middle bond of the row has an endpoint in that block. Both blocks are within $3L$ level-$t$ spacings of the face. The two-cell padding in $C_t$ has thickness $2s_t\ge 2L^2$. Thus the middle itself is an original Haar input, available to solve this raw row.

The three path links run in directions 1 or 2. Their third coordinate is off centre, so each remains unselected, even at a next-block face. The next ordinary gauge draw excludes the old large region (Y 75424–75431). It fixes the nodes shared with the fine path.

### Reading both levels later

Write $z$ for the unselected links, $W$ for the target and $p$ for the pivot. On each inverse branch the row is
$$
             (z,W)\longmapsto (z,p(z,W),W).
$$
The projection to $z$ is the identity for every admitted $W$. Substituting a later returned $W$ keeps that projection. A Dirac factor left in the joint graph restricts the allowed points. At any passing point its unselected group coordinate still has value $z$.

Every immediate averaging row that reads a path link has the private pivot identified above. Having resolved those rows at their targets, the next equations use their outputs and the other current-level entries. This is the assembly rule of Y 75789–75817. Its displayed composition of Dirac kernels preserves the original variables. Later targets can change the pivots and weights. Higher averaging equations have no direct input at either of the two earlier link levels.

Each fine link meets $\Omega_j$ and has both ends outside $\Omega_t$, so it belongs to the stored determining set $\Gamma_j$. Likewise the three coarse links belong to $\Gamma_t$, using $\Omega_{t+1}=\varnothing$ if $t$ is last (O 9607). The growing component keeps later ordinary releases away. A box operation elsewhere leaves its stored variables in place (Y 77512–77523). If a healed history was summed into a weight, the operation uses the current datum on its region (Y 76339–76346). On a physical return the background reproduces the retained determining values. This is the fibre equation in O 9607–9613, also used on stored carriers at O 18139–18151.

At the common $\xi$ the loop now has the same transport in raw coordinates. Under a site gauge, the coarse average transforms at its two endpoints by O 7957–7984. The fine path and the coarse path meet at the same sites $y_0,y_1$. Their endpoint factors cancel in the product, leaving conjugation at $y_0$. The two transports therefore have the same trace in the seam frames.

## The force estimate

**PROVED.** Let $P_s$ be the transport just constructed in run $s$, with a common orientation. The raw-coordinate calculation gives $P_A$ and $P_B$ conjugate. The planar datum gives
$$
\tfrac12\operatorname{Re}\operatorname{tr}P_A=1,\qquad
\tfrac12\operatorname{Re}\operatorname{tr}P_B=\cos\tau .
$$
Thus $\tau\in2\pi\mathbb Z$. On the small branch of (8d), $|\tau|<\pi$, so $\tau=0$. This also checks the sign-independent angle against row 1578, equation (1), which used the actual fourth coarse average. The present path never needs to select that average as a common coordinate.

It follows that $f_B=0$. At $\tau=0$, row 1711 (2) gives zero Wilson force $I_m$ on every interval, on either mesh. Its equation (4) gives $D_v\mathcal A_\eta=-\sum_m I_m v_m$. The two fixed directions $v_-,v_+$ of its equation (6) therefore satisfy
$$
 |x|\max_{v\in\{v_-,v_+\}}
 \left|D_v\mathcal A_{\eta_B}(f_B)-D_v\mathcal A_{\eta_A}(0)\right|
 =0\le C_{\rm cut}\,\ell_n,\qquad C_{\rm cut}=1 .
$$
Fix the chart, $L$, the scale constants and then this $C_{\rm cut}$ before choosing either cutoff, the history, the cell, $x$ or $\xi$. All eligible box and cell bounds used above are in their own lattice units. There is no volume or history factor in the estimate.

**ARGUED scope.** The step that uses the whole slab is the choice of $y_0$ away from every earlier component. The equality of its angle with the angle at the filed address uses the same $\tau$ at every horizontal old link. A profile prescribed only on the tested double block does not supply that information. The underlying path identity also holds on the commuting $\mathrm U(1)$ subgroup. The comparison of the blocked Wilson laws still requires the remaining strip factors and their sums over levels.

## Ladder update

- **CA2a, PROVED by hand on (8d), awaiting cross-provider check.** Row 1711 recorded (10) as GUESSED. On any admitted pair with its complete periodic planar datum, the old displacement vanishes. This resolves (10) for every passing $x$ on that family.
- **CA2 remains reduced. CA3 remains open.** Row 1711's rate (9) concerns matched stationary actions. For CA2 the remaining terms include the other factors of the strip density at the physical reads. CA3 requires a summable bound over cutoffs. A return prescribed on only one double block still has the local face problem of row 1578.

Hand proof by Codex at `0d5ae455d`. A cross-provider line-by-line check is pending. This research note uses no Lean computation and grants no scientific status.
