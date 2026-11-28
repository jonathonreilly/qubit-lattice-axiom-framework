# Check of row 1718, CA2a (gap-carry-ca2a-astra62.md)

lead: anthropic/claude-opus-5-5 laptop subagent

Started Sat Nov 28 19:09:44 UTC 2026. Checked by Claude Opus 5.5; author of the checked file gpt-6.2-astra max.

FINISH row 1737. Cross-provider check of row 1718.

## Plan

1. Read the ladder CARRY.md, row 1711 (gap-carry-a1-build-astra62.md) and row 1718 in full.
2. Locate the account lines that row 1711 and row 1718 cite, through library/sa-index/, and read them.
3. Check the setting and class (8d) against row 1711 and the account.
4. Check each step of the path-transport argument for tau = 0.
5. Check coverage: every admitted pair, full class (8d) or a narrower one.
6. Check the order of constants (C_cut = 1).
7. Check the ARGUED scope remarks (whole slab; U(1) subgroup).
8. Verdict per item; RESULT line.

## Progress

- Read in full: CARRY.md, row 1711, row 1718. Read row 1569 setup (lines 40-60) and its (8d) passage (lines 150-180).
- Read III 11800-11960 (pair normalisation, chart, labels), O 9600-9625 (determining set), O 17514-17535 (T on a label, what is stored), O 17315-17336 (region rules), O 17405-17452 (fates, marks), O 17570-17590 (class conditions, no wrapping box).
- Next: the Y passages that row 1718 cites for the chart rule and the inverse rows. Y is at /Users/jonreilly/ym4d-lead/sa1400/YM4_1400.tex.
- Read Y 130220-130240 (chart rule "Elsewhere keep the raw variables"), Y 75965-76046 (original Haar data versus raw outputs), III 41255-41275 and 45935-45960 (inner variables are common integration variables held at one value).
- Next: spot checks of O 8167-8176, Y 75645-75666, Y 75298-75338, Y 75789-75817, III 12013-12055, I 156837-156857.
- Read O 8165-8178 (pivot position), Y 75645-75666, Y 75789-75817, Y 75298-75338, Y 75397-75404, Y 75847-75854, Y 77512-77523.

## Ranges not read by this check

I did not read these cited ranges: O 5586-5596, O 17415-17429, O 18139-18151, Y 72245-72260, Y 75424-75431, Y 75476-75482, Y 76129-76136, Y 76326-76346, Y 102998-103018, III 11927-11949, III 12013-12055, I 54287-54300, I 156837-156857, CMP 119 and CMP 122 (no web access). The verdicts below do not depend on these ranges, except where I say so.

## Item 1. The setting and the class (8d)

**CITED.** Row 1711 fixes the old slab as "one nonempty interval of cells on the transverse circle". The slab is therefore a whole periodic slab in directions 1, 3, 4. Row 1711 puts the profile $f_B=-\tau\mathbf 1_{\rm old}$ on every old interval and $f_A=0$. Its estimate (10) requires $f_B$ to be "the actual old datum returned at $\xi$ in the seam frame". Row 1569, line 172 area, defines (8d): $f_B=0$ on coarse intervals, $f_B=-\tau$ on every fine interval, horizontal links only, the other links identity.

**PROVED (restatement).** On Cartan data the block average is the commuting specialization of QC3 (O 7957-7984, as row 1711 uses it). An old horizontal level-$j$ link then has angle $h_m f_m=-\tau/L$. So row 1718's statement "each old horizontal link is $\exp(-i\tau H/L)$, every other determining link is 1" is the same hypothesis as row 1711's, put on the group values at the determining bonds. The profile is invariant under translation in directions 1, 3, 4. So the offset row at third coordinate plus one has the same values.

**CITED.** The common chart keeps raw variables except on live second-class components ($V=V'V^{\mathsf c}_{\Lambda_i}$) and ejected components ($V''=V'M_{\mathfrak B''}(U_0^{\mathsf c})$). III 11866-11886 and Y 130224-130238 state this ("Elsewhere keep the raw variables."). III 41264-41269 says the inner variables are "integration variables common to both runs" and "always taken at one value". III 45935-45953 explains why. So a raw stored variable has one value at a common point in both runs.

**Verdict: HOLDS.** Row 1718's class is the class of row 1711, not a narrower one.

## Item 2. Wrapping keeps $C_t$ live

**CITED.** O 17319-17325 give $Z^{[0]}=\mathsf{bx}((\Omega_t^c)^{\sim2}\cup R_t'^{\sim})$, so $Z_t$ contains $D$ and two layers. They give $\Omega_{t+1}^c\supset\widehat Y^{\sim8}$ with $Y$ the live region. O 17577 (class conditions) requires $X\cap Z_i$ to lie in a cube of $O(1)$ level-$i$ cells. O 17583 states "no cell, no box and no neighbourhood of a box wraps around the torus". O 17407-17418 give the three fates; only class components are healed, become islands, or drop out. Islands are second class (O 17410, III 15692).

**PROVED.** $C_t$ contains a tangential circle of the torus. It is not contained in any cube of $O(1)$ cells. So it is never a class component. It is never healed, ejected or second class. Its stored variables carry no right multiplier in the chart. The induction step uses $\Omega_{t+1}^c\supset\widehat Y^{\sim8}$, so the next component of $Z_{t+1}$ again contains the circle.

**Verdict: HOLDS.**

## Item 3. The free patch (cup-product lemma)

**PROVED (rederived).** I checked the identity for one square with corners $(0,0),(1,0),(1,1),(0,1)$. The summand $a_{\rm bottom}b_{\rm right}-a_{\rm left}b_{\rm top}$ is the cubical cup product. Adding $du$ to $a$ changes the summand by the boundary sum of $u_{\rm start}b$ minus $u(0,0)$ times the boundary sum of $b$. The second term is zero. Adding $dv$ to $b$ changes it by minus the boundary sum of $a\,v_{\rm end}$, plus $v(1,1)$ times the boundary sum of $a$, which is zero. Boundary sums cancel over the torus. With $a=L/P_1$ on direction-1 edges and $b=L/P_4$ on direction-4 edges, $I(a,b)=N_{\rm squares}L^2/(P_1P_4)=1$.

**PROVED.** The assignment step needs $12L<s_j$. With $s_j\ge L^2$ and $L\ge25$, $s_j\ge25L$. A square is within $6L$ of its component in the sup distance. Two same-run squares at one vertex then have components at most $12L$ apart, so they coincide. The padded box of a removed (class, hence small) component does not wrap (O 17583), so $u$ and $v$ are single valued. Every summand of $I(a-du,b-dv)$ vanishes. This contradicts $I=1$.

**CITED.** Live components of $Z_j$ are at distance more than $5L$ from every centre, since $\Omega_t^c\supset\widehat Z_j^{\sim8}$ and $y_0+Le_2\in\Omega_t$. Separation of distinct components by one cell is in O 17449 ("two regions made of level-$t$ cells that do not touch are separated by at least one cell").

**Verdict: HOLDS.** The lemma uses the face sheet as a closed two-torus in directions 1 and 4. That is a use of the whole slab (see item 12).

## Item 4. The closed path and its value on (8d)

**CITED.** O 8167-8176: the pivot of $c=(y,y+Le_\mu)$ is $b_0(c)=(y+he_\mu,y+(h+1)e_\mu)$, $h=(L-1)/2$, on the straight line through the centres. It is the only coarse pivot on the face between the two blocks.

**PROVED.** The fine path $y_0\to y_0+e_3\to y_1+e_3\to y_1$ has direction-3 coordinate one off the centre residue on its horizontal part. So no horizontal step is a pivot of a level-$t$ row. The two short steps lie inside one block, so no row has them as pivot. The third coordinate of $y_0$ is off the centre residue of level-$(t+1)$ blocks. So the three coarse links are not pivots of level-$(t+1)$ rows. On (8d) the product along the loop is $\exp(-i\tau H)$ in B and $1$ in A. The one-crossing increments $\pm xH$ sit on direction-2 fine bonds, which the loop does not use.

**Verdict: HOLDS.**

## Item 5. Fine links at the forming step

**CITED.** Y 75980-75995: "a level-$(h-1)$ bond with an endpoint in $\Omega_{h-1}$ is an original Haar datum" in the unmarked part; a bond wholly in $\Omega_{h-1}^c$ is a raw output. Y 75789-75796: on $\Gamma_j$ the field has its stored values. O 9607: $\Gamma_j$ is the set of level-$j$ bonds with an endpoint in $\Omega_j$ and no endpoint in $\Omega_{j+1}$. O 17528: step $j+1$ "stores $V_j$ together with its constraint" on $\Omega_{j+1}^c$. The strip substitution of O 17520-17526 acts on bonds next to $\Lambda_{t}$ inside $\Omega_t$. The fine path has no endpoint in $\Omega_t$.

**PROVED.** The fine path lies in $\Lambda_j\subset\Omega_j$ by item 3 and inside $\Omega_t^c$. Each of its links is in $\Gamma_j$ and is an original level-$j$ datum. The rows into level $t$ that read it have their middle bonds inside the clear $5L$ ball; none is on the path.

**Verdict: HOLDS.**

## Item 6. The three coarse links

**PROVED from cited rules.** Each coarse link has an endpoint in $\Omega_t$ and none in $\Omega_{t+1}$, by $\Omega_{t+1}^c\supset C_t^{\sim8}$. So each is in $\Gamma_t$ and is an original level-$t$ datum by the same rule (Y 75980-75995 at the next level). Each lies in $C_t$, which is live. $\Omega_t$ is a union of complete level-$(t+1)$ blocks, since the cell side is a multiple of $L$ (O 17334). A level-$(t+1)$ row that reads a coarse link has its middle bond with an endpoint in $\Omega_t$, within $3L$ level-$t$ spacings of the face, inside the padding of thickness $2s_t\ge2L^2$. So the middle is an original datum and is the pivot. The three links stay unselected.

**Verdict: HOLDS.**

## Item 7. The links survive the later return

**CITED.** Y 75298-75338: on each branch the map (nonpivots, pivot) to (nonpivots, target) is a Borel injection; the fallback version adds $\mathbf 1_{D_c(a)}(W)\delta_W(dq)$ and still keeps nonpivots. Y 75809-75817: compression of graph kernels "preserves the original integration variables and their measure". Y 77512-77514: "A later operation outside the component does not change its stored variables." Y 75397-75398: the ordinary gauge draw fixes all coarse centres.

**PROVED.** On every branch the unselected coordinate $z$ is kept. The loop links are unselected at both levels. So at a common point $\xi$ both runs read the same raw values on the loop. Different site gauges or seam frames act on the closed loop by conjugation at $y_0$. Y 75336-75338 warns that the version and the gauge order must be identified on a later gauge slice. The closed loop makes the trace independent of both.

**Verdict: HOLDS.**

## Item 8. The conclusion $\tau=0$

**PROVED.** $P_A$ and $P_B$ are conjugate, so $\tfrac12\operatorname{Re}\operatorname{tr}P_B=\cos\tau=1$. Thus $\tau\in2\pi\mathbb Z$. Row 1711 restricts to $|\tau|\le1/48$ (and $1/96$ for (8)), so $\tau=0$. Then $f_B=0$. Row 1711 (2) gives $I_m=0$ for all $m$ on either mesh, and (4) gives $D_v\mathcal A=0$ for both $v_\pm$. The left side of (10) is zero.

**Verdict: HOLDS.** It holds for every pair that row 1711 admits: any cutoff pair, any aligned history pair (the centre $y_0$ may depend on both histories), either sign of $x$, both radii, $t$ last or not.

## Item 9. What the result covers

**ARGUED.** The proof shows that the class (8d) has no admitted pair with $\tau\ne0$ at a common read. So (10) holds on (8d) because the class reduces to $\tau=0$, not because of an estimate. Row 1569 (line 176) already noted that "a literally shared retained field excludes the respective imposed change on that slot". Row 1718 supplies the missing proof that, on this wrapping geometry, the retained field is literally shared on one closed loop. That is real progress: it removes (8d) as a candidate source of an unbounded $|x\tau|/\ell_n$. It gives no rate and says nothing about data that follow (8d) only near the filed cell, or only approximately. Row 1718 says this for a profile on one double block (row 1578's local face problem).

**Verdict: HOLDS AFTER CORRECTION.** Correction to the result line and the ladder entry. Replace "proves (10) ... with $C_{\rm cut}=1$" by: "On the whole periodic planar class (8d), no admitted pair has $\tau\ne0$ at a common read. So (10) holds there with no constant; the class contains only the flat pair." The ladder status "PROVED on (8d)" should say "(8d) not realized for $\tau\ne0$".

## Item 10. The order of constants

**PROVED.** The bound is $0\le C_{\rm cut}\ell_n$ with $\ell_n\ge0$. Any $C_{\rm cut}\ge0$ works. The constants used in the argument ($L\ge25$, $s_j\ge L^2$, the $5L$ ball, the small branch $|\tau|<\pi$) are fixed before either cutoff, the history, the cell, $x$ and $\xi$. The centre $y_0$ depends on the histories, but no constant does.

**Verdict: HOLDS.** The value $C_{\rm cut}=1$ has no content (item 9).

## Item 11. ARGUED scope: whole-slab use

**ARGUED.** Row 1718 says "the step that uses the whole slab is the choice of $y_0$ away from every earlier component". The proof uses the whole slab in three places. First, item 2: $C_t$ wraps, so it is never a class component and its variables are raw in the chart. This is the step that excludes the right multipliers $V^{\mathsf c}_{\Lambda_i}$ and $M_{\mathfrak B''}(U_0^{\mathsf c})$, which row 1569 named as the possible source of (8d). Second, item 3: the face sheet must be a closed two-torus for $I(a,b)=1$. Third: translation invariance carries $\tau$ from $y_0$ to the filed address (row 1718 states this one).

**Verdict: HOLDS AFTER CORRECTION.** Add the first use. Without wrapping, a small old region can be second class or ejected, and the chart multiplier can change the old datum between runs.

## Item 12. ARGUED scope: the U(1) subgroup

**ARGUED.** On Cartan-valued data the loop holonomy is itself gauge invariant. Equality gives $e^{-i\tau}=1$ and $\tau=0$ on the small branch. The raw-coordinate argument does not use the group. The account's chart and inverse rows are stated for $G=\mathrm{SU}(N)$. The remark carries no load in the SU(2) proof.

**Verdict: HOLDS** as a remark.

## Summary

Items 1-8, 10 and 12 hold. Items 9 and 11 hold after correction. No step fails. This is a hand check by Claude Opus 5.5, reading the cited source ranges listed above. It used no computation and no Lean. The cup-product identity was rederived by hand, not by an independent method.

RESULT: HOLDS AFTER CORRECTION. Row 1718 shows correctly, by a gauge-invariant loop of raw unselected links and a cup-product choice of centre, that no admitted pair in the whole periodic planar class (8d) has tau not 0 at a common read. So (10) holds on row 1711's class only because the class reduces to the flat pair; C_cut = 1 has no content and gives no rate. Corrections: ladder wording "(8d) not realized for tau not 0"; the scope remark must also name wrapping, which keeps C_t outside every class. Local and near-(8d) data stay open.
