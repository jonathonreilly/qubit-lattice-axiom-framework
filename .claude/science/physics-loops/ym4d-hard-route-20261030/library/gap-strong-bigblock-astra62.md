# Repo search

FINISH row 1854, pinned checkout `5c958acac`. I searched `origin/main` (`8b11ae2bb`), `pr/10114` (`f76f6c649`), `pr/10133` (`89faef229`), `pr/10134` (`1e70c7211`) and `pr/10141` (`c73ad7b17`). The searches covered Markdown and TeX outside this lane too. The five-ref search for the new construction completed with no hit. One supplementary blob read (`b4ffbdab`) was unavailable from the partial clone.

| Terms and relevant hit | Statement and overlap |
|---|---|
| Dobrushin–Shlosman, block contraction, boundary influence. Main, `research/mass-gap/library/gap-ds-gauge.md`, Theorem W, lines 83–99 and 212 | **CITED.** A bound below one on the sum of directional boundary Hamming couplings gives uniqueness and exponential decay. The Wilson input past the one-link range is open there. |
| Shell test, finite-size criterion. Main, `su2-gauge-aligned-response-20261108/sources/connected-response-literature-scan-20261109.md`, lines 169–204 | **CITED.** The finite-state criterion in that scan needs uniform tests on the boundary shells. It supplies no numerical Wilson test here. |
| Block influences. Main, `1129_MASSIVE_WILSON_STAGGERED_DOBRUSHIN_SPATIAL_UNIQUENESS_WEDGE_BOUNDED_THEOREM_NOTE_2026-07-12.md`, line 354 | **CITED.** Suggests a block estimate for the staggered law. It gives no optimized block constant. |
| Continuous spins, crossover. PR 10133, `ym4d-proof/MASS_GAP_CW_CROSSOVER_ATTACK.md`, lines 101–111 | **CITED.** OL-DS leaves the continuous-spin torus comparison open. Its conditional one-site criterion gives no vertex-square certificate. |
| Axial tree, comb. PRs 10114 and 10133, `ym4d-existence/EXISTENCE.md`, lines 4687–4694 | **CITED.** A complete axial tree contains the corner needed in a Gaussian comparison. It gives no response to a changed Wilson boundary link. |
| `BigBlockEdge`, `Square3x3Edge`, `23563772`, `88/201`, gauge-fixed walk sums, two-row Wilson strip, spoke pin, pinned middle rung | No matching statement on the five refs. Searches for nested Dobrushin/gauge fixing, conditional star updates, an event-dependent inner pin, and the Rayleigh fractions `754/89` and `178/377` also found no match. |

**CITED.** The task-specific prior file was absent. The open registry and open-core list have no owner for this construction. The November 8 digest points to axial Dirichlet walks for a soft Hessian (RTARGET, lines 716–725) and a positive one-step centered transfer correlation (MASS_GAP_LOCAL_BLOCK_ASTRA, lines 106–149). Neither gives the block kernel used below. [Prior search](prior/repo-search-2026-11-08.md) · [Registry](open-registry.md)

## Result and plan

The hand proof in §5.1 certifies every $0\le\beta\le11733200000/23458086661=0.5001771955897371\ldots$, including the endpoint. This raises the previous hand edge by $0.0623662503\ldots$. The larger integer tables in §6 extend the included endpoint to

```math
 b_*=\frac{29090793258785186118200000000000000000000}
 {57935406997525775571031979165207758882207}
 =0.5021246033540000000035271\ldots .
```

The upper and lower tests place the limit of the specified nested comparison on large squares within $2\times10^{-12}$ of $b_*$. I checked the integer data by two arithmetic paths. The larger result is **ARGUED pending the lead's Lean kernel run** under the November 20 rule. The hand bound uses eleven local integer inequalities and three counts of first-hit paths. The same small table proves by hand that this rule fails by 0.52. This is research text and grants no status.

The plan saved at the start was to check prior work, test larger blocks, prove a ceiling, then encode and cross-check the best rational witness. **GUESSED, search only.** At $\beta=0.44$ static axial strips of widths 2, 3 and 4 gave directional ratios near 1.01839, 1.02865 and 1.04927. A $4\times4$ guide gave 1.09385. Local changes of forest on a 48-section, two-row strip gave 0.99740 at 0.438. Changing the pin *inside each conditional strip update* gave 0.98986 on an open $12\times2$ rectangle at 0.45. This selected the construction below. These guide values discharge no inequality.

### Inputs from the lane and the outline

**CITED.** In this checkout, Opus row 836 supplies the one-link chord estimate, Lemma GF, Theorem R, and Proposition CEIL. It already gives a $4\times4$ guide near $0.42143$. Check 841 corrects the gauge inequality, the left weights, and the untwisted free-energy argument. Carbon's Step 5 supplies static integer supersolutions. Check 1848 confirms the $0.400$ test and the $0.404$ arithmetic. Carbon's $4\times4$ script already tests $421/1000$. Row 1852 has a kernel receipt for its $3\times3$ endpoint $23563772/56507365=0.41700\ldots$ (1.21 GB). Row 1843 reaches $88/201=0.437810945\ldots$ by hand. It uses an axial forest, event-dependent pins, and orientation weights on a two-row strip. Row 1853 is its assigned check. I use these results with their stated scopes. [Theorem R and CEIL](gap-blockcrit-opus.md) · [Step 5](gap-crux-carbon.md) · [Check 1848](gap-crux-carbon-check-opus.md) · [3×3 Lean](../lean/strongedge/Square3x3Edge.lean) · [3×3 receipt](../lean/strongedge/RECEIPT-Square3x3Edge.md) · [Row 1843](gap-strong-edge-astra62.md)

**CITED.** I used the outline index, neighbouring rows in chunks 02 and 06, the obligations list, and the account index. Sussman and Alpoge, with Claude and Codex, give the Wilson normalization at outline lines 6844–6850. GL10 at 2313–2348 and 2371–2381 assumes an insertion of norm at most one. CA-II lines 104098–104110 concern conditional island removal. The new estimate below uses the bare Wilson conditional law. No additional Balaban estimate enters. The supplied source revision is `31a47c543775`. [Outline index](sa-index/README.md) · [Obligations](sa-index/obligations.md)

## 1. The block and its conditional updates

**PROVED, using the chord and gauge lemmas of row 836.** Use the 4D periodic $SU(2)$ Wilson law with density proportional to $\exp(\beta\sum_p\epsilon_p\,\mathrm{Re}\,U_p)$ against product Haar measure. Here $\mathrm{Re}$ is half the trace and $\epsilon_p=\pm1$ is fixed. Set $x=\beta/4$. In the chord metric a one-link heat bath costs at most $x$ for each plaquette it shares with a changed link. Use all translates of an open square $Q$ of $N\times N$ vertices in two spatial directions. The block consists of all links incident to $Q$. The two planar periods must be at least $N+2$. Take the other periods at least six. Per orientation the link multiplicities of this cover are
```math
 n_P=N(N+1),\qquad n_N=2N^2
```
for planar and normal links, respectively. A signed normal spoke is a link from a vertex of $Q$ in one of the four directions normal to the plane.

An exterior link that affects the block belongs to precisely one face meeting $Q$. To reach $Q$, shift an endpoint by one step perpendicular to the exterior link. Its perpendicular coordinates must violate precisely one of the defining intervals, by one step. This fixes the shift, including its sign, for both endpoints. If two vertices of the face are in $Q$, they are the ends of a planar bond. Call this a bridge. If one vertex is in $Q$, the face meets two outward spokes. Call this a corner.

For a bridge take the axial direction parallel to that bond. For a corner choose a planar axial direction. Fix the internal axial links in every row to the identity. This leaves one independent gauge rotation per row. Start at the row meeting the changed face. Pin one outward spoke of the face there. In a bridge the internal axial bond is already fixed. In either case just one link can receive the first change, at cost $x$. In an interior normal corner the surviving normal is perpendicular to the pinned normal in the same section. In an interior bridge it is the matching normal one axial step away. Axes and pin choices depend on the input event. Use translation-covariant choices, with either reflected choice where the costs agree.

Here is the split at any active row. Write $t$ for its axial section. Keep its four normal spokes in a set $S$, together with one outward axial spoke at each open end of the row. Thus $k_t=4$ at an interior section and $k_t=5$ at an end. On each side that has further rows, place *all* their links and the joining rungs in one child block. Any outward rung on a missing side stays in the active row. In a child its parent-facing rung sequence $P_t$ also lies in the active row. Update each free active-row link by its one-link heat bath. Update each child by its full conditional heat bath. The two children share no plaquette and have no direct return to each other.

The following incidences specify the comparison, including the open ends.

- Within $S$ a normal meets its two perpendicular normals and its two matching axial neighbours. At an end the outward axial spoke replaces the missing neighbour. That spoke meets four normals. Thus $S$ has degree four.
- A free rung at $t$ meets all $k_t$ spokes there and at most the two neighbouring rungs of its own sequence. Opposite rung sequences have no direct contact.
- A changed parent spoke $a\in S$ affects the joining rung and the matching child spoke on one face. The child can pin that rung at the section of $a$. The only surviving child source is its matching spoke, with coefficient $x$. A front child spoke can feed its matching parent spoke. A front joining rung at $t$ can feed each of the $k_t$ parent spokes there. Each such return has a final factor $x$. All other child links have zero direct return.

One can make each new pin while the parent variables are held fixed. Rotate the vertices of its active child row together. The axial identities in that row survive, and all moved free links belong to the child. Haar disintegration with the chosen pin writes the same conditional expectation as an integral of the gauge-fixed expectation followed by a Haar average. In the lift, a free coordinate acts on just the corresponding original link by left/right isometries. Its separate Lipschitz bound can only decrease under the average. Thus each input to the *same* child heat bath can use its own pin. Fixing a single forest for the whole calculation would lose this step.

For clarity, let $L_{ij}$ bound the response to input link $i$ from the update containing output $j$, with zero for an input in that same update. The interior links are partitioned among $m$ updates. On the column of separate Lipschitz constants their uniform mixture has matrix $I-(I-L)/m$. An exterior input $j$ gives a direct row $b_j/m$. If $V\ge{\bf1}+LV$, the mixture contracts in the $V$-weighted sup norm. Telescope its iterates for two outside conditions that differ at $j$ and use invariance of the conditional law. The row bound on its expectation is $b_j(I-L)^{-1}$. This also follows by summing the nonnegative walks. In particular it does not assume that successive updates are independent.

If input $a$ launches a child, let $h_a$ be its response on the child front, including the entry factor $x$. Return to parent spoke $s$ has coefficient $xM_{as}$ where
```math
 M_{as}=h_a(s_{\rm matching})+h_a(P_{\operatorname{sec}(s)}).
```
There is also the terminal cost in the child, whether the walk returns or ends there. This elimination follows by substituting the child rows in $V=v+LV$. A child-only input has just its terminal weight and its direct $x$-returns to parent singletons. Induction from a leaf gives the finite rule. Every factor $x$ represents one physical plaquette step.

## 2. An absolute bound on long walks

**PROVED.** These coarser numbers hold on every size used below. Evaluate them at $x'=51/400$, or $\beta'=51/100$. For the sum of returns $\sum_s M_{as}$, give terminal cost 1 to each front spoke, $k_t\le5$ to a front parent rung, and 0 deeper in the strip. Suppose a deeper child has return sum at most $0.92$. Bounds for a spoke, a parent rung and an outer rung are respectively $A=7.2,\ P=13,\ O=6.2$. The four checks are
```math
\begin{split}
 1+x'(4A+P+O)&\le A,\qquad 1+x'((4+0.92)A+P)\le A,\\
 5+x'(5A+2P)&\le P,\qquad x'(5A+2O)\le O .
\end{split}
```
The first spoke bound covers a leaf and the second covers a child with a deeper child. The pinned entry costs at most $x'A=0.918\le0.92$.

For unit terminal cost on all links use 10 on spokes and rungs, and $1.30$ on a child launch. At a leaf $1+6x'10\le10$ on a spoke and $1+7x'10\le10$ on a rung. With a deeper child use $1+1.30+x'(4+1+0.92)10\le10$. The entry costs $x'10\le1.30$. At the whole root take the value 16. With $c=0,1,2$ children its checks are
```math
 1+1.30c+x'[4+(2-c)+0.92c]16\le16,\qquad 1+7x'16\le16.
```
These inequalities justify the convergent elimination in §1, first on finite-depth strips. Equivalently they bound every truncation of the nonnegative walk expansion. They also apply to ideal axial cycles and rows of unlimited depth by passage to the increasing sum.

For terminal weights $v_N=1$ and $1\le v_P\le3$, the entire response to one exterior event is at most $3x'16<7$. At smaller $\beta$, histories with at least $l$ physical steps therefore cost at most $7(\beta/\beta')^l$. This is an internal bound used to pass between boxes.

## 3. The interior equations

**PROVED.** Take infinite rows in both planar directions for the moment. Use an axial cycle of period $p$ when storing walks. Label the four signed normals in cyclic order by $i\in\mathbb Z/4$. On $G=(\mathbb Z/p)\times(\mathbb Z/4)$ let $D$ add the four neighbours $(t\pm1,i),(t,i\pm1)$, and let $*$ be group convolution. In a child let $h(t,i)$ be the front normal response to a parent input at $(0,0)$, and $b(t)$ the front parent-rung response. Its pin imposes $b(0)=0$. Set $\bar b(t,i)=b(t)$ and $m=h+\bar b$. The coefficient from the child back to the parent, before the last $x$, is $m$. Reflection gives even tables in $t$ and in $i$.

The following upper inequalities include every finite history. For the exact sum of histories they are equalities.
```math
 \begin{split}
 h&\ge x(\delta_{00}+Dh+\bar b+h*m),\\
 b(t)&\ge x[b(t-1)+b(t+1)+\textstyle\sum_i h(t,i)]\quad(t\ne0).
 \end{split}                                                    \tag{1}
```
The incoming normal receives $x$. A front normal can move within $S$, receive from a rung, or receive a return from deeper in the strip. Launching the deeper child from each visited normal, translating its own pin to the launch, and taking its return gives $x\,h*m$. A front rung only sees its axial neighbours and its four normals. These rules give a unique decomposition by the next update and each child's entry and return. Iterating finite words with increasing length or depth gives the least nonnegative solution. Section 2 bounds its mass.

Write $H=\sum_{t,i}h(t,i)$ and $B=\sum_t b(t)$. For terminal weights 1 on normals and $v$ on planar links, a child has total cost
```math
 T=\frac{H+Bv}{1-H}\quad(H<1).
```
Indeed its front costs $H+Bv$, and the next child launches from front normals with total coefficient $H$. Upper tables give an upper bound by this formula. At the root there are two children. Pin $(0,0)$ and give every other normal unit source. Its table satisfies
```math
 z(0,0)=0,\qquad z\ \ge\ {\bf1}+x(Dz+2m*z)\quad\text{off the pin}.             \tag{2}
```
Each root normal can also pay $T$ in each child. Thus its weighted cost is bounded by $(1+2T)z$. Put $u=z(0,1)$ for a corner and $a=z(1,0)$ for a bridge. An exterior event costs $x(1+2T)u$ or $x(1+2T)a$, respectively.

Per normal orientation there are four normal–normal corner events per interior vertex, and two covered links. Per planar orientation there are four bridges per interior bond, and one covered link per vertex in the bulk limit. The two normalized row ratios are $2xu(1+2T)$ and $4xa(1+2T)/v$. Choose $v=2a/u$. Both ratios then equal
```math
 q_\circ=\frac{x[2u(1+H)+8aB]}{1-H}.                                      \tag{3}
```
For exact tables these two rows of the orientation map are multiples of the same positive linear functional of the weights. The chosen weight equalizes them. For upper or lower tables the same choice gives upper or lower inequalities in *both* directions.

## 4. Passing to a finite open square

**PROVED.** This step is needed even for a kernel-checked periodic table. Take $L=2048$, $d=L+2=2050$ and $N\ge2^{72}$. Each elementary step uses one shared face and changes any lattice coordinate by at most one. In a deep event the starting vertex or bond is at least $d$ vertices from the planar boundary. A word of length less than $L-2$ stays in the interior. When it tests a stored pin, the displacement from the point where it was installed is bounded by the number of physical steps plus one for the initial bridge offset. It cannot encounter a new image of a pin on the upper cycle of period $L$. Such open-square words are included, with their weights, in the upper cyclic sums.

For a lower test one may use a shorter cycle. Every allowed cyclic word lifts from its origin to the infinite axial line by following its signed steps. An extra periodic pin can only remove a word. Keep the step and nesting labels in this lift, so distinct cyclic words have distinct lifted histories. For deep events the lifted words of length less than $L-2$ occur in the actual square. Upper and lower tails each cost at most $7/2^{44}$ per event for $\beta\le2511/5000$. Indeed $\beta/\beta'\le2511/2550$, $2\cdot2511^{46}<2550^{46}$, and $46\cdot44+2\le2048$.

For the upper bound there are at most $4dN$ vertices in the omitted boundary strips. Charge a boundary face to one such vertex (include the endpoints of a bridge in this test). A vertex has eight incident links. Each link lies in six faces, and each face supplies at most three other candidate links. Thus 144 charges per vertex suffice. An event costs at most 7. The normalization divides by at least $N^2$ and by a terminal weight at least 1. The boundary costs at most $4032d/N$. The interior multiplicity divided by the exact cover multiplicity is at most its bulk value in §3.

For the lower bound retain four deep events per direction at each of at least $(N-2d-2)^2$ base sites. For a planar direction divide by $N(N+1)$ and for a normal direction by $2N^2$, with its factor of four events. In units of the corresponding bulk multiplicity, the retained fraction is at least $1-(4d+5)/N$. When $q_\circ<2$ this loses less than $4096d/N$. The normalized tail in either test costs at most four times the one-event tail. Hence the common error budget is
```math
 \varepsilon=\frac{28}{2^{44}}+\frac{4096\cdot2050}{2^{72}}
 =\frac{918529}{576460752303423488}.
                                                                    \tag{4}
```
Use $q_\circ+\varepsilon$ for the upper test and $q_\circ-\varepsilon$ for the lower. These inequalities hold for every larger square too.

## 5. A certificate that can be checked by hand

**PROVED.** Take $x=39/323$, so $\beta=156/323$, and $v=2$. The interior has four normals per axial section. To bound the sum of returns to the parent, give a front normal terminal cost 1 and a front parent rung terminal cost 4. Use normal value $A=21/5$, rung value $P=8$ and return sum $r=2/5$. For total terminal cost use normal value $U=23/5$, rung value $V=28/5$ and launch bound $T=12/25$. Use $W=19/4$ at the root. The child starts beside its pinned rung, so the rung term drops on that first step. At the root each of the two surviving sources is adjacent to the pinned normal, so it has at most three free normal neighbours on that step. Deeper returns may use their full bound. This gives the following checks. Each slack is the left side minus the right side.

| Inequality | Slack at $x=39/323$ |
|---|---:|
| $A\ge1+x[(4+r)A+P]$ | $22/8075$ |
| $P\ge4+x(4A+2P)$ | $64/1615$ |
| $r\ge x[1+x(4+r)A]$ | $25663/2608225$ |
| $U\ge1+T+x[(4+r)U+V]$ | $0$ |
| $V\ge2+x(4U+2V)$ | $42/1615$ |
| $T\ge x[1+T+x(4+r)U]$ | $16233/2608225$ |
| $W\ge1+2T+x(4+2r)W$ | $63/1700$ |
| $1>2x[1+2T+x(3+2r)W]$ | $107/274550$ |

Apply the first three rows by induction on allowed child depth. The next three pay for terminal weights and all deeper launches. The last two pay for the two root children, the source, and the normalized event multiplicity. Equivalently this bounds every finite word in the ideal plane. The fourth inequality is tight and its slope is positive. Thus $156/323$ is the largest coupling for this fixed hand table.

Use the boundary argument of §4 with $L=384,\ d=386,\ N\ge2^{34}$. Here $(\beta'/\beta)^{16}>2$ already by the first three terms of the binomial expansion. Since $16\cdot23+2\le384$, the finite loss is at most
```math
 \frac{28}{2^{23}}+\frac{4096\cdot386}{2^{34}} < \frac{107}{274550}.
```
For example the two terms on the left are less than $1/250000$ and $1/10000$, respectively, while the right exceeds $1/3000$. The resulting contraction is strict, including at the rational endpoint. All positive walk sums decrease at smaller $\beta$. This hand result increases the edge $88/201$ by more than $0.0451$.


### 5.1. A hand edge above one half

**PROVED.** We can do better by summing the front equations and counting a few short paths to the root pin. The following argument works directly on the ideal axial line. All eleven local inequalities are small enough to check in the table. Use
```math
 \beta_h=\frac{11733200000}{23458086661}=0.5001771955897371\ldots,\qquad
 x=\beta_h/4,\qquad v_P=2.
```
In particular $x\ge1/8$. In the exact child equation, $m$ dominates $1/8$ at the origin and $1/64$ at each of the four nearest neighbours, by the source and one further step. Drop the rest of $m$, replace $x$ by $1/8$, and restrict to $|t|\le2$. The following lower values for the front normal $\ell$ and rung $g$ have scale $s_0=50000$. Reflect them in $t$ and in the normal label. Use zero outside the table.

| $\lvert t\rvert$ | same $\ell$ | perpendicular $\ell$ | opposite $\ell$ | $g$ | three normal slacks | rung slack |
|---:|---:|---:|---:|---:|---|---:|
| 0 | 6871 | 1007 | 300 | 0 | 396, 317, 120 | pinned |
| 1 | 1019 | 321 | 157 | 236 | 273, 220, 391 | 4 |
| 2 | 160 | 77 | 49 | 74 | 341, 378, 255 | 7 |

The normal slacks are $64s_0\delta_{00}+65D\ell+64\bar g-504\ell$. The rung slacks are $g(t-1)+g(t+1)+\sum_i\ell(t,i)-8g(t)$. For example the first normal slack is $3200000+65(2\cdot1019+2\cdot1007)-504\cdot6871=396$. These are precisely the lower inequalities of the truncated linear map, after moving its self term to the left. The largest row sum of its update form is at most $6/8$ (on a normal it is $(4\cdot65/64+1/8+1)/8$). Thus its lower table lies below its fixed point by monotone iteration. The exact child response dominates that point.

Sum the two *exact* equations (1) on the ideal line. Write $R=2b(1)+\sum_i h(0,i)$. The missing update at the pinned rung gives
```math
 H=x[1+4H+4B+H(H+4B)],\qquad B=x(2B+H-R).
```
The table gives $R\ge R_0=(6871+2\cdot1007+300+2\cdot236)/50000=9657/50000$. Take $A=29333/100000$ and $J=1671/100000$. The chosen coupling satisfies
```math
 A=x[1+4A+4J+A(A+4J)],\qquad J-x(2J+A-R_0)=\frac{6641510531}{2345808666100000}>0.        \tag{5a}
```
Here is why $H\le A$ and $B\le J$. Since $B\le x(H-R_0)/(1-2x)$, the convex quadratic
```math
 F(y)=1+y^2+\frac{4x(1+y)(y-R_0)}{1-2x}-(1/x-4)y
```
satisfies $F(H)\ge0$. Equation (5a) gives $F(A)\le0$. Section 2 gives $H\le H+4B\le0.92$. The inequalities $1/x-2>5.9$, $1/x-4>3.9$ and $0.92-R_0<0.73$ give $F(0.92)<0$. Convexity excludes $A<H\le0.92$. The rung bound then gives $B\le J$.

At the root the unpinned row kernel $K=x(D+2m*)$ has constant sum $\sigma=x[4+2(H+4B)]<1$. Without a pin the unit terminal sum from any site is $1/(1-\sigma)$. Killing on first arrival at the pin changes this to $(1-f_i)/(1-\sigma)$, where $f_i$ is the sum of first-hit path weights from site $i$. This follows by splitting unpinned paths at their first visit to the pin.

Each live site has a self step of weight at least $2x\cdot6871/50000$. Each nearest-neighbour step has weight at least $x(1+2\cdot1007/50000)$. For the axial neighbour the table actually gives $(1019+236)/50000\ge1007/50000$ for $m$. Allow any number of self steps before each move. The weight per chosen move is at least
```math
 \frac{50000+2\cdot1007}{8\cdot50000-2\cdot6871}>\frac{2693}{20000}=:c .
```
For either starting neighbour there are at least 1, 5 and 44 first-hit walks of lengths 1, 3 and 5 on the square grid of axial and normal labels. The unconstrained counts from a neighbour are 1, 9 and 100, by the binomial theorem. The return counts from the origin at lengths 2 and 4 are 4 and 36. Subtract earlier hits to get $9-4=5$ and $100-36-5\cdot4=44$. These paths ending at the lifted origin cannot hit a different image in the normal circle of length four first. Reaching that image and coming back needs at least seven steps from either neighbour. Thus $f_i\ge c+5c^3+44c^5>0.1488$. For the last inequality use $c^3>0.002441$ and $c^5>0.00004425$.

At $v_P=2$ both normalized directional costs are at most the same scalar bound. Put $\sigma_0=x[4+2(A+4J)]$. The two mass caps, the first-hit bound, and (5a) give
```math
 q_{\rm hand}\le
 \frac{x(1-0.1488)[2(1+A)+8J]}{(1-\sigma_0)(1-A)}
 =\frac{2A(1-0.1488)}{(1-A)^2}
 =1-\frac{174969}{4993824889}.
```
The equality follows on substituting the value of $x$ from (5a). On the physical square take $L=1024$, $d=1026$ and $N\ge2^{40}$. Since $46\cdot22+2\le1024$ and $\beta_h<2511/5000$, §4 gives error at most $28/2^{22}+4096\cdot1026/2^{40}=1409/134217728<174969/4993824889$. Hence the finite comparison is strict at $\beta_h$. Positivity covers all smaller couplings, including those below $1/2$, using the comparison already obtained at $\beta_h$. The first row of (5a) has positive slope and is tight, so **$\beta_h$ is the largest point for these fixed mass caps and this test**. The hand gain over $88/201$ is $294061573832/4715075418861=0.0623662503\ldots$.

## 6. The larger integer certificate and its ceiling

**ARGUED, computational proof step pending.** The standalone Lean file contains all entries. Normalize each by the scale in its row. The four table columns after the scale are *integer numerators* of the masses and the two root entries in §3. [Integer certificate](../lean/strongedge/BigBlockEdge.lean)

| Test | Axial period | Scale | $H$ | $B$ | $u$ | $a$ |
|---|---:|---:|---:|---:|---:|---:|
| Upper at $b_*$ | 2048 | $10^{20}$ | 29535217817404935255 | 1624619683605636643 | 206295993660201348465 | 206826158675659730994 |
| Lower at $b_{\rm hi}=125531150839/250000000000$ | 32 | $10^{18}$ | 295352178177519467 | 16246196836465057 | 2062959936617580917 | 2068261586772283257 |

For the upper test, the supplied tables satisfy (1) and (2) with the upper sign. Their weight $v=45961368594591051332/22921777073355705385$ lies between 1 and 3. Substitution in (3) and (4) gives
```math
 q_{\rm upper}=
 \frac{2353346738694267667384213424905051914403738161281464087553401171972752313401079}
      {2353346738702479319799999641014566966823254454947326752512650278303833176145920}<1.
```
The margin is about $3.48935\times10^{-12}$. To find the largest input for this fixed table, hold all its entries fixed and solve each linear row for $\beta$. Take the smallest cap, including the strict directional test. The limiting row is the root spoke opposite its pin at axial distance 24. Its raw numerator and denominator are $58181586517570372236400000000000000000000$ and $115870813995051551142063958330415517764414$. Their gcd is 2. That row is an equality at $b_*$. Every other required weak inequality passes, and the directional inequality stays strict. Thus the endpoint is included.

**PROVED implication for the reverse test.** Merely reversing (1) would leave a fixed-point question. To settle it use the supplied companion upper child table at the *same* lower-test period, scale and coupling. It dominates the lower child table componentwise and has $H_+<2/5,\ B_+<1/10$. For two arguments between zero and this companion let $A_0=\|\Delta h\|_1,\ C_0=\|\Delta b\|_1$. The map given by the right sides of (1), with the pinned rung kept zero, has difference bounds
```math
 \begin{split}
 A_1&\le x[(4+2H_++4B_+)A_0+(4+4H_+)C_0],\\
 C_1&\le x(A_0+2C_0).
 \end{split}
```
These follow by expanding the difference of the convolutions and using $\|\bar b\|_1=4\|b\|_1$. In the norm $A_0+2C_0$, the factors are at most $7.2x$ and $9.6x/2$, both below one since $x<0.126$. The map preserves the interval and is monotone. Iteration from zero and from the lower table converges to the same point. Consequently the lower table is below the actual walk sum. With its child coefficients held fixed, (2) also contracts in sup norm since $x[4+2(H+4B)]<1$. Its lower root table is below the true root sum by the same argument. Positive terminals and the series for $T$ preserve the lower bounds.

At $b_{\rm hi}=0.502124603356$ the lower test gives, after (4),
```math
 q_{\rm lower}=
 \frac{75660983749153782144652035903033762144303098915395454087}
      {75660983748129725170791219200000000000000000000000000000}>1 .
```
The excess is about $1.35348\times10^{-11}$. The lower table's own $v=2a/u$ gives at least this ratio in every orientation. Thus the finite normalized comparison matrix $C$ has a positive vector with $Cv\ge q_{\rm lower}v$. No positive reweighting makes this matrix contract. This applies to the specified recursive pin choice, chord step price and all translated planar squares with $N\ge2^{72}$. Positivity extends the obstruction to larger $\beta$, even if the internal walk series then diverges. The upper and lower calculations place this family's limiting coupling in $[b_*,\,b_{\rm hi}]$, of width strictly below $2\times10^{-12}$. The exact maximum established for the *displayed upper data* is $b_*$. Other block shapes, narrower rectangles, different internal update rules or sharper one-link bounds have their own ceilings.

## 7. Hand proofs of the ceilings

**PROVED by hand for the same nested square rule.** It fails by $\beta=13/25=0.52$ on every square with $N\ge2^{72}$. This ceiling uses only the eleven small inequalities in §5.1. Start at $\beta_0=509/1000$, with $x_0=509/4000$. The lower front in that table gives $B\ge J_0=620/50000$. The exact mass equation then gives $H\ge A_0=299/1000$. Indeed $x_0[1+4y+4J_0+y(y+4J_0)]-y$ decreases on $[0,A_0]$ and has value $320913/20000000000>0$ at $A_0$. At $H$ its value is nonpositive.

For a lower root kernel use just $K_0=x_0(D+2m_0*)$, where $m_0=(\ell+\bar g)/50000$ from §5.1 has mass $M=16027/50000$. Call the four nearest neighbours of the pin the near sites. Assign the pin zero, a near site $c=2$, and any other site $d_0=2232/1000$. A near site has input to the pin at most $1.0502x_0$ and total input to the near sites at most $2Mx_0$. A far site has the corresponding upper bounds $0.02228x_0$ and $(2+2M)x_0$. To see this, the largest $m_0$ at a neighbour is $(1019+236)/50000$ and the largest off the origin and its neighbours is $(321+236)/50000$. No grid edge joins two near sites. A far site has at most two near grid neighbours.

Start with the constant value $d_0$, then deduct the loss at the pin and the near sites. The two resulting lower slacks for the root equation are
```math
\begin{split}
1+x_0[(4-1.0502)d_0+2Mc]-c&=2407389/2500000000,\\
1+x_0[(2-0.02228)d_0+(2+2M)c]-d_0&=23385623/12500000000.
\end{split}
```
Both are positive, and $K_0$ has row sum $x_0(4+2M)<1$. Monotone iteration gives $u,a\ge c$. With planar weight 2 both bulk directional ratios are at least $q_0=2x_0c(1+A_0+4J_0)/(1-A_0)=3432187/3505000$.

On the finite square take $L=10242$ and $d=10244$. Bernoulli's inequality gives $(510/509)^{512}\ge1+512/509>2$. Keeping deep words of length less than $L-2$ therefore loses at most $28/2^{20}+4096d/2^{72}<1/35000$ in each ratio. Now increase $\beta$ to $0.52$. Every response word contains at least one step, so its weight grows by at least $520/509$. Before the finite loss, $(520/509)q_0-1=34/87625$. Even after subtracting $(520/509)/35000$, the excess is positive in every orientation. Thus no choice of positive link weights can make this comparison contract there.

**PROVED.** Consider any *single* admissible gauge forest on the whole square, followed by the elementary one-link walk bound. The forest can depend on the changed exterior link. Let $n=N^2$, let $P$ count free internal planar bonds, and let $f$ count fixed normal spokes. Two fixed normal spokes at the same vertex would join two exterior roots. A single vertex gauge can set both to one only if their initial values obey a relation. The forest fixes at most $n$ links in total. There are $2N(N-1)$ internal planar bonds, so $P\ge n+f-2N$ and $f\le n$.

Retain the $P$ bonds and the $4n-f$ free normal spokes in the plaquette adjacency matrix $D_F$. The numbers of edges between the two types obey
```math
 E_{PP}\ge4P-3n-8N,\qquad E_{PN}\ge8P-4f,\qquad E_{NN}\ge12n-8N-6f.
```
For the first inequality a planar face with $k$ free bonds contributes $\binom{k}{2}\ge2k-3$. In summing $k$ only boundary bonds miss their second face, and at most $4N$ incidences are lost. Each retained planar bond meets eight normals. Deleting a normal costs at most four such contacts. Finally there are four perpendicular normal pairs per site and four matching pairs per internal planar bond. A deleted normal loses at most two perpendicular and four matching contacts.

Give a retained planar bond value 5 and a normal value 4. The Rayleigh numerator is at least $520P+234n-352f-656N$. Its denominator is $25P+64n-16f\ge48n$. Subtract $\lambda=754/89$ times the denominator from the numerator and insert $P\ge n+f-2N$. This leaves at least $(168-9\lambda)f-(1696-50\lambda)N>-1296N$. Hence
```math
 \rho(D_F)\ge\frac{754}{89}-\frac{27}{N}.
```
For $N\ge60$ even $\beta=1/2$ makes $x\rho(D_F)>1$. Along growing squares every $\beta>178/377=0.472148541\ldots$ eventually fails the single-forest walk test. This explains why growing Carbon's static square cannot give the edge in §6. **CITED.** Row 836, Proposition CEIL, gives the separate all-block one-site obstruction at $\beta\ge4/(2+\sqrt{10})=0.77485\ldots$. [Proposition CEIL](gap-blockcrit-opus.md)

**PROVED.** There is also an obstruction if a nested method changes the inner pin rule but still terminates in our axial one-row leaf with one available pin and the same chord step. With $R$ axial sites that leaf has $6R+2$ vertices before the pin. At each site four normals and two rungs have four perpendicular neighbours and two axial contacts (including end replacements). Each outward axial end spoke meets its six perpendicular spokes. The graph is 6-regular. Removing one pin leaves $18R$ edges and $6R+1$ vertices. The constant-vector Rayleigh quotient is $36R/(6R+1)$. A full one-link walk majorant on this leaf requires
```math
 \beta<\frac{4(6R+1)}{36R}.
```
In particular the long-row limit of this broader leaf test is at most $2/3$, with no uniform inverse margin at equality. The much closer obstruction in §6 accounts for both the interior returns and the outer block multiplicities. None of these ceilings is a singularity of the Wilson measure.

## 8. What the block inequality controls

**PROVED implication using CITED transfer inputs.** Let $K_{je}$ sum the response rows of §1 over translated squares, $D_n=\operatorname{diag}(n_j)$, and $C=D_n^{-1}K$. The upper test gives $Cv\le qv$ for an orientation-constant $v>0$ and $q<1$, uniformly in the periods specified in §1. Exact cover counts enter on the *row* side. On the four orientations let $\bar C$ be the matrix of directional row sums. For $\theta=(1+q)/2$ set $w^T={\bf1}^T(I-\bar C/\theta)^{-1}$. Translation invariance and equal numbers of links in the four orientations lift $w^TC\le\theta w^T$ to the full matrix. Thus $w^TD_n^{-1}$ supplies the left weights of (BC-gen), with margin at least $(1-\theta)\min n_j$. The corrected Theorem R gives the block heat-bath gap and spatial exponential clustering, for every fixed choice of centre signs. [Theorem R](gap-blockcrit-opus.md) · [Check 841, §§6–7](gap-blockcrit-check-astra.md)

For the ordinary untwisted Wilson transfer let $V$ be a periodic spatial box with two sides at least $N+2$ and third side at least six. Write $S(a;V)=\sum_{i>0}(\lambda_i/\lambda_0)^a$. For integer $a\ge6$ comparison of periods $a$ and $2a$ gives
```math
 0\le\log(1+S(a;V))\le
 \Phi_V(a):=2\log Z(a,V)-\log Z(2a,V)
 \le C_N\,\beta a |V|\,\theta^{\lfloor(a-4)/3\rfloor}.                    \tag{5}
```
Here $C_N$ is finite and independent of the periods. To see the uniformity, fold the longer time circle as in row 1843 §4. Only vertex layers $0$ and $a-1$ have bad conditionals. Each comparison step changes midpoint time by at most $3/2$ because each block has vertices in one time layer. A central test plaquette is at distance at least $(a-4)/2$ from the bad links. Only the tail beginning at $\lfloor(a-4)/3\rfloor$ of $(I-C)^{-1}$ can reach it. In the sum over bad blocks each link occurs at most $\max n_j$ times. The bound $w^TC^k\le\theta^k w^T$ then gives a period-independent constant times that geometric tail times the four plaquette seminorms. Integrate the mean plaquette discrepancy in the coupling from zero. The same upper data and left weights can be used throughout by positivity. Positive untwisted transfer gives the first two inequalities in (5). [Period folding and transfer identity, §§4–5](gap-strong-edge-astra62.md)

For fixed $V$, (5) implies the lattice transfer gap is at least $-\log(\theta)/3$, by taking $a$th roots. For $V=(2a)^3$ or $(512a)^3$, it gives $S(a;V)<1/5041$ for all sufficiently large integers $a$. The normalized neutral-sector purity is at least $(1+S(a;V))^{-2}>457/625$, since the positive ground state is neutral. The certificates use $N=2^{34}$ at $156/323$, $N=2^{40}$ at $\beta_h$, and $N=2^{72}$ at $b_*$. These very large sizes enter the proof and restrict its finite-box statement. It establishes zero calibrated passing cutoffs and supplies no continuum transport estimate.

## 9. Computation and trust

**ARGUED, exact arithmetic until kernel receipt.** I formed upper tables by positive integer rounding on the cyclic equations, then found the endpoint by exact rational division. The reverse test used lower rounding and a separate upper barrier. Python 3 ran isolated (`python3 -I`) with integer operations and `fractions.Fraction`. The numerical jobs ran one at a time. The machine declined the `nice` priority adjustment. The geometric cross-check built unit faces from 4D coordinates, eliminated child variables by rational Gaussian elimination, and compared that result with a reduced row calculation. At $\beta=1/2$ and $(v_1,v_2,v_3,v_4)=(2,2,1,1)$ the two sample costs on an open $3\times3$ square agreed exactly, with numerator/denominator bit lengths 55/56 and 161/161. Explicit enumeration found block counts $(20,20,32,32)$ and 372 exterior events on $4\times4$. On $7\times5$ it found $(40,42,70,70)$ and 732 events. Every changed exterior link in either enumeration met exactly one incident face.

The Lean source imports only `Init` and uses closed `Nat` inequalities and `decide +kernel`. One base-$2^{384}$ digit stores one coefficient. Natural multiplication multiplies axial polynomials, and one cyclic fold adds the high half to the low half. The four normal labels are convolved explicitly. A room test bounds every cross-multiplied digit below half the radix. Direct digit comparisons then test (1) and (2). For the upper data the near profiles end by distance 45. A product of two deviations from their far constants has support of radius at most 90, which fits inside half the short period 192. Writing $f=c+u,\ g=d+v$ shows that going from 192 to 2048 adds $(2048-192)cd$ to every convolution entry, summed over normal labels. The two terms linear in a deviation have the same sums in both periods. Linear neighbour tests use the same constant tails. The lower period 32 is used in full. The digit sum modulo $2^{384}-1$ gives the short-period mass because that mass is smaller than the modulus.

I read the literals back from the Lean file. An independent full-period polynomial product modulo $(2^{384})^p-1$ gave the same masses, all coefficient tests, and limiting fraction as the generating calculation. A second check followed the file's actual packed rotations, ordinary fold, direction products, and digit comparisons. The largest packed input to a multiplication had 73,412 bits. This design avoids reducing polynomials of length 2048 in Lean. Arithmetic operands have sizes of order 18 KiB or less. The lead run will measure Lean process peak.

The scratch runs recorded the following checks. Sections 5 and 6 give the exact margins.

~~~text
upper all rows full and compressed match; alpha 0.9999999999949173
lower all rows full and compressed match; alpha 1.000000000015128
hand finite budget 25/262144 net margin 10592829/35985817600
hand table above 1/2: beta 11733200000/23458086661 finite loss 1409/134217728 net margin 16447642381831/670259830631432192
opposite root rows 0..23 and 25..191 pass; row 24 exact equality
~~~

Scratch sources and logs are in `/tmp/ym4d-bigblock-qyhcfBhH`. The reproducible proof input is the standalone `BigBlockEdge.lean`, SHA-256 `611261dc400b7c588f9e86e2beb271cf1fb2aecdfd15fcc06b5a3cea434f0375`. The lead command is `lean -j1 -M 4000 BigBlockEdge.lean` in `lean/strongedge`. It checks `handEdge`, `handMassEdge`, `bigBlock_edge`, `bigBlock_fixed_max`, and `bigBlock_policy_ceiling` and prints their axioms. The intended trusted base is Lean 4's kernel, its natural-number reduction, and the imported `Init` declarations. **Gap.** This file has no kernel run, measured peak, or axiom printout here. A successful receipt would discharge the finite integer tests. Sections 1–5, the analytic reverse-test argument, the geometry, and the transfer application are hand mathematics.

RESULT: 0.5021246033540000000035271… ($b_*$ above, included) is the new integer-certificate edge, a gain of 0.06431365808… over 88/201, pending the Lean kernel check. PROVED by hand through 11733200000/23458086661 = 0.5001771955897371… inclusive. For the same nested square comparison, the hand ceiling is 0.52 and the reverse certificate gives 0.502124603356 pending its kernel check. These are bare lattice couplings. No scientific status is assigned.
