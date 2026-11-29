# Repo search

Row 1843. Research text at `507fb414d`. The new bare Wilson edge is **$88/201$**. The proof bounds the full thermal trace, including the neutral sector. It uses the block comparison of row 836 with a different block and different link weights.

- **CITED.** I searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` for Dobrushin, single-link Wasserstein comparison, strong-coupling thresholds, gauge-fixed walk sums and neutral purity. On main, `research/mass-gap/library/gap-ds-gauge.md`, Theorem W, gives contraction from a weighted block test. Its line 212 leaves the Wilson test beyond the single-link range open. On PR 10133, `MASS_GAP_CW_CROSSOVER_ATTACK.md`, Proposition S, gives $\beta<1/9$ conditional on OL-S1. On main, §7 of `docs/SU2_TWO_REGION_BOUNDARY_RESPONSE_BOUNDED_THEOREM_NOTE_2026-11-08.md` gives a volume-independent response bound when $q+8s_L\lambda^2<1$, condition (33). The six-state strip and constrained Wilson-staggered fibre hits concern other laws. The search for `0.36092`, the square-root formula, larger flat blocks and `gap-strong-edge` found no match on the five refs. A second search for capped tubes, two-row Wilson strips and the new fraction also returned no match.
- **CITED.** In the pinned lane, `gap-blockcrit-opus.md` §§2–5, Opus row 836, proves the star criterion and the full seed for $0<\beta<(\sqrt{37}-5)/3$. Astra check 841 supplies the corrections to disintegration, comparison and free energy. Section 6.1 of row 836 gives numerical guides for lines and rectangles. Its $4\times4$ square crosses near $0.42143$ in that guide. The method and this lead belong to row 836. Row 835, checked in 840, gets the full seed below $1/3$ by cutting a gauge forest. Row 1839 identifies the star seed as the edge to beat.
- **CITED.** Rows 1714/1725 and 1726/1747 give connected loop decay up to $69/250$ at rank two. Rows 1720/1743 give planar uniqueness at $19/200$ in planar units. Row 825 gives a charged rectangle area law below $2/3$. Rows 1787/1811/1815 certify plaquette means at $\beta=2,4,8$. Row 1801 controls frustrated sheets on $[2,8]$. Neon row 1812 leaves the stiff block gap open. Row 1832 needs the cold seed. These results supply neither of the two strip row sums below.
- **CITED.** The task-specific prior file is absent. The 8 November inventory covers earlier port and repair targets. The registry's TWO-PER entry belongs to row 1520 and concerns a trajectory inequality. FINISH explicitly assigns rows 1840 and 1843 as twins. Sussman and Alpoge, with Claude and Codex, state inverse-square component clustering under the outline's phase inputs at lines 7027–7037. Lines 588–599 explain why such a rate permits spectrum at zero. The index entries are in chunks 06 and 01 and the obligations list. CA-I lines 2698–2712 give the scope of the account's own theorem. The index identifies the source revision as `31a47c543775`. No estimate from Balaban is needed for the strip.

## Statement and plan

**PROVED below, using the cited single-link bound and Wilson transfer identities.** Use unit spacing and plaquette weight $\exp[-\beta(1-\tfrac12\operatorname{tr}U_p)]$. Put

```math
 b=88/201,\qquad \theta=19999/20000,\qquad \eta=1/150.
```

Let $B$ be an untwisted periodic spatial box. Write $|B|$ for its number of sites. Use direction 1 along a side of length $r\ge512$ and take the other two sides at least 6. For every integer $a\ge6$ and every $0\le\beta\le b$,

```math
 0\le\log(1+S(a;B))\le
 \Phi_B(a)=2\log Z(a,B)-\log Z(2a,B)
 \le 12\,2^{56}\,\beta\,a|B|\,e^{-(a-4)/300}.                         \tag{1}
```

Here $S(a;B)=\sum_{i>0}(\lambda_i/\lambda_0)^a$ includes all excited Wilson transfer states. The same local comparison gives a transfer gap of at least $1/150$ in lattice units on every such box. For **every** integer $a\ge36000$ the full seed on $(2a)^3$ is below $1/5041$. On $(512a)^3$ the neutral purity at time $a$ exceeds $457/625$. Section 5 gives an explicit extension of the gap to the smaller periodic cubes.

The saved plan was to check prior work, improve the block test, compare the two periods and evaluate the three twins. A straight-line test led to the two-row block below. The proof uses the stated mathematical inputs and the rational inequalities below. The separate integer replay checks the arithmetic.

## 1. The block and the comparison to be proved

**CITED.** Identify SU(2) with the unit quaternions on $S^3$. The link distance is the Euclidean chord. For a one-link probability density proportional to $\exp(F\cdot U)$, its Wasserstein distance from the density for $F'$ is at most $|F-F'|/4$. See `gap-vmf-lip.md` Theorem V and Corollary V1, lines 59–78 and 209–220, check 790. Each shared Wilson plaquette therefore costs at most $x=\beta/4$ per unit chord change. The bound holds at every exterior field. We test all nonnegative walk bounds at $x=b/4=22/201$.

**PROVED, with the gauge and comparison input of row 836.** The four axes are the long axis $A$, the short axis $B_s$, and two normal axes. Time is one of the normals. Use the whole periodic long direction. Let $Q$ consist of two adjacent short-axis rows at the same normal coordinates. Write $B(Q)$ for all links touching these $2r$ vertices. Use each distinct translated strip once. Give the link directions the positive weights

```math
 v_A=16,\qquad v_{B_s}=333/250,\qquad v_{N_1}=v_{N_2}=1 .
```

Each strip contains $2r$ long links, $3r$ short links and $8r$ normal links. Every long link lies in two strips, every short link in three and every normal link in four. Write $n_j$ for this multiplicity.

To compare exteriors differing at $j$, let $u$ be its long-axis base coordinate. Leave the axial bonds starting at $u+\lfloor r/2\rfloor$ in row 0 and at $u+\lfloor r/2\rfloor+3$ in row 1 free, with positions read modulo $r$. Fix every other joining bond in the two rows. Each row is now a path. Fix one middle rung between the paths and one more link from a path to an outside vertex. These links form a tree with one outside root. Gauge rotations at the $2r$ strip vertices set the tree to the identity. Processing the tree from its root factors out product Haar measure on the rotations. Each remaining link changes by an isometry when the rotations are restored. This is the admissible forest of row 836, Lemmas F and GF, with the seminorm **inequality** of check 841 §1. A new choice of tree is allowed for each exterior link $j$.

In a block let $D$ be the symmetric adjacency matrix on free links. Two distinct links receive one entry for each shared plaquette. Let $d_j$ count their shared plaquettes with $j$. The positive comparison vector is $K^Q_{j,\bullet}=x(I-xD)^{-1}d_j$, read as a row and padded by zeros. To recall why, one changed neighbour changes the one-link conditional law by its chord distance times the corresponding entry of $xD$. Comparing the two conditional laws by successive single-site updates sums $\sum_{m\ge0}(xD)^m x d_j$. Equivalently, apply the refined chord comparison of row 836, Lemma GF and Remark GF′. Section 2 bounds the series uniformly. For the block expectation $\Gamma_Q$ and separate link Lipschitz constants $\delta_e$, this gives

```math
 \delta_j(\Gamma_Q f)\le \delta_j(f)+\sum_e K^Q_{je}\delta_e(f)
 \quad(j\text{ exterior}),\qquad \delta_j(\Gamma_Qf)=0\quad(j\in B(Q)).
```

Put $K=\sum_Q K^Q$, $N=\operatorname{diag}(n_j)$ and $C=N^{-1}K$. The new test is the **row inequality**

```math
 Cv\le qv,\qquad q=999945/1000000.                                    \tag{2}
```

Rows correspond to exterior links. The weights in (2) multiply the responses *inside* the block. Section 4 converts this test to the local period comparison.

## 2. Count the links that respond

**PROVED.** First leave the middle rung and the last outward link free. Away from the two free axial bonds the graph agrees locally with $\mathbb Z\times H$. At one axial coordinate, the section graph $H$ has eleven vertices.

| Free link | Neighbours within a section |
|---|---|
| Middle rung $M$ | All eight normal spokes |
| Outer short link $O_\sigma$ in row $\sigma=0,1$ | The four normal spokes of that row |
| Normal spoke $N_{\sigma i}$ in signed direction $i\in\{\pm3,\pm4\}$ | $M$, $O_\sigma$, the matching spoke in the other row, and the two perpendicular normal spokes in its own row |

There is also an edge to the identical vertex in each adjoining section. To see the count, a plaquette in the two normal axes gives a corner of two perpendicular spokes. A plaquette through $M$ in a normal axis contains its two matching spokes, producing all three pairs. The face through $O_r$ contains one spoke. In an axial plaquette the joining links are fixed, leaving the equal-type pair in consecutive sections. The axial face between the rows connects consecutive middle rungs.

On the actual circle the base graph is $(\mathbb Z/r)\times H$. Each of the two free axial bonds adds one vertex. It meets five outward links at either endpoint (four normal spokes and one outer short link) and the middle rung at both endpoints. All the base adjacencies survive. The two axial bonds have disjoint endpoint sections. Thus no base vertex meets both. In particular, the axial face between rows at a free bond contains the two middle rungs and that bond, since the other row's axial bond is fixed there.

Set $L_M=L_{\rm free\ axial}=3/2$, and set $L=1$ on all other vertices. On the ordinary strip the ratios at $M,O,N$ are $22/3,6,15/2$, so $DL\le8L$. On the circle with the two extra vertices, $DL\le9L$. A normal vertex gets at most another $3/2$, a middle rung gets at most another $1$ in the ratio, and the ratio at a free axial bond is $(8+2+2\cdot3/2)/(3/2)=26/3$. Deleting pinned vertices reduces the sums. Thus $9x=66/67<1$ suffices for the finite graph. On the infinite graph $v\le(4/3)L$, so one source has weighted cost at most $x(4/3)(3/2)/(1-8x)<2$.

Each exterior link changes exactly one plaquette of the strip. At a chosen section the following counts are per axial unit. The middle rung is pinned in the source section in each of the three tight cases. The last column is the cost $\sum_e K^Q_{je}v_e$ on the infinite strip.

| Exterior event | Count and direction | Extra pin and surviving source | Cost |
|---|---|---|---|
| Two normal axes | 16 normal | Pin one of the two perpendicular spokes. Start at the other in the same row. | $p$ |
| Outer short edge and a normal | 8 short, 8 normal | Pin the outer short link. Start at the normal spoke in its row. | $o$ |
| Middle rung and a normal | 4 short | Pin one normal spoke. Start at its match in the other row. | $k$ |
| Axial plaquette with an outside axial link | 10 axial | Pin one of the two matching outward links. Start at the other. | $\le2$ |

For the first count there are four normal corners per row, each with two exterior links. For the second there are four faces at each of the two outer short links, each with two exterior links. Through the middle rung there are four faces, each with one exterior link. An axial bond has five outward transverse neighbours per row. The axial face between the rows has no exterior link. Reflections of the normal axes may be averaged when a pin has two choices. Translation of these choices gives the same row sum at every link of a given orientation. The candidate bulk row ratios are therefore

```math
 2p+o,\qquad (8o+4k)/(3v_{B_s}),\qquad 10\cdot2/(2v_A).
                                                                    \tag{3}
```

## 3. Evaluate the three costs by hand

**PROVED.** In this section $x=22/201$. Write $H$ also for the adjacency matrix of the eleven-link section. Give each unpinned link the terminal value $xv_e$. Before the last two pins its infinite walk sum $z$ is constant along the strip. The three equations are

```math
 (1-5x)z_N=x(1+z_M+z_O),\quad
 (1-2x)z_M=x(v_{B_s}+8z_N),\quad (1-2x)z_O=x(v_{B_s}+4z_N).
```

They give

```math
 z_N=592922/1059875,\quad z_M=135412849/166400375,\quad
 z_O=83235713/166400375.                                           \tag{4}
```

Let $G$ be the unpinned walk Green matrix between vertices in the *same* section, including the length-zero walk. Fourier transformation along the line gives

```math
 G=[(I-xH)^2-4x^2 I]^{-1/2}.
```

Indeed a section eigenvalue $\lambda$ contributes the average of $(1-x\lambda-2x\cos t)^{-1}$ over one circle. Substitution $u=\tan(t/2)$ gives $g_\lambda=((1-x\lambda)^2-4x^2)^{-1/2}$. The positive branch applies since the walk series converges. On pinning a vertex $h$, first arrival at $h$ has weight $G_{ih}/G_{hh}$ from $i$. Split a walk at that arrival. The new sum and Green matrix are

```math
 z'_i=z_i-G_{ih}z_h/G_{hh},\qquad
 G'_{ij}=G_{ij}-G_{ih}G_{hj}/G_{hh}.                              \tag{5}
```

We apply (5) first to $M$. In the resulting matrix, $P$ denotes a same-row perpendicular pair of normal spokes, and $X$ a same-direction pair in opposite rows. The source and pin have equal $z'_N$ in either case. Equation (5) for the second pin gives

```math
 p=z'_N(1-G'_P/G'_{NN}),\qquad k=z'_N(1-G'_X/G'_{NN}),\qquad
 o=z'_N-z'_O G'_{NO}/G'_{OO}.                                     \tag{6}
```

Here is the reduction of $G$ to two square roots of two-by-two matrices. The four normals in each row form a square with eigenvalues $2,0,0,-2$. On the constant normal vector take the even and odd combinations of the two rows, normalized to length one. In the even space the normal vector couples to the even outer link with coefficient $2$ and to $M$ with coefficient $\sqrt8$. The unit direction of this coupling is $(O_++\sqrt2 M)/\sqrt3$, where $O_+=(O_0+O_1)/\sqrt2$. Its orthogonal complement in this plane has eigenvalue zero. In the odd space the coupling to the odd outer link is $2$. The two blocks of $H$ are therefore

```math
 T_{h,j}=\begin{pmatrix}h&\sqrt j\\ \sqrt j&0\end{pmatrix},
 \qquad (h,j)=(3,12),(1,4).
```

The nonconstant normal modes acquire $+1$ or $-1$ from exchange of rows. Their eigenvalues belong to $\{1,-1,-3\}$.

Write the corresponding two blocks of $G$ as
$\left(\begin{smallmatrix}a_\pm&\sqrt j\,e_\pm\\\sqrt j\,e_\pm&d_\pm\end{smallmatrix}\right)$,
with the even block first. Projecting back gives

```math
\begin{aligned}
 m=G_{MM}&=(2d_++g_0)/3,& t=G_{OM}&=(d_+-g_0)/3,&G_{NM}&=e_+,\\
 G_{OO}&=((d_++2g_0)/3+d_-)/2,&G_{NO}&=(e_++e_-)/2,\\
 8G_{NN}&=a_++a_-+2(g_1+g_{-1})+g_{-1}+g_{-3},\\
 8G_P&=a_++a_--g_{-1}-g_{-3},\\
 8G_X&=a_+-a_-+2(g_1-g_{-1})+g_{-1}-g_{-3}.
\end{aligned}                                                       \tag{7}
```

For example, in one normal square the alternating mode has diagonal $1/4$ and entry $-1/4$ across a side. The zero-mode projector has diagonal $1/2$ and zero across a side. Taking the same or the opposite row gives the signs in the last three lines.

The following rational enclosures give the margin in (3). Details are included because the margin in the short-direction row is less than $1/10000$. Put $D_0=201$ and $s=22$. For either block set

```math
 A=(D_0-hs)^2+(j-4)s^2,\quad B=D_0^2+(j-4)s^2,\quad C_0=s(2D_0-hs),
 \quad H_0=\sqrt{AB-jC_0^2},\quad J_0=\sqrt{A+B+2H_0}.
```

Then $(a,d,e)=D_0(B+H_0,A+H_0,C_0)/(H_0J_0)$. To verify, the matrix under the inverse square root, multiplied by $D_0^2$, has diagonal $A,B$ and off-diagonal $-\sqrt j\,C_0$. Its square root is that matrix plus $H_0I$, divided by $J_0$, by its quadratic identity.

In the table, a lower integer at scale $S$ means that the number lies between that integer divided by $S$ and the next integer divided by $S$.

| Block | $A,B,C_0$ | $H_0^2$ | Lower integers for $H_0,J_0$ at $10^5$ | Lower integers for $a,d,e$ at $10^7$ |
|---|---|---:|---|---|
| Even | $22097,44273,7392$ | $322600513$ | $1796108329,31983146$ | $21775625,14016271,2586451$ |
| Odd | $32041,40401,8360$ | $1014930041$ | $3185796668,36899584$ | $12355157,10925727,1429429$ |

For a direct square check, write $S=10^5$ and let $u,v$ be the two lower integers for $H_0,J_0$. The positive remainders for $S^2H_0^2-u^2$, $(u+1)^2-S^2H_0^2$, $S^2(A+B)+2Su-v^2$ and $(v+1)^2-S^2(A+B)-2S(u+1)$ are respectively

```math
 (496827759,3095388900,37742684,26023609),\qquad
 (160097776,6211495561,34226944,39372225).
```

For $a$, for example, the rational endpoints before rounding are
$D_0 S(BS+u)/((u+1)(v+1))$ and $D_0 S(BS+u+1)/(uv)$. Use $A$ for $d$ and $C_0 S$ for the numerator factor in $e$. For $\lambda=0,1,-1,-3$, the lower integers for $g_\lambda$ at $10^7$ are respectively $10248568,11584485,9194199,7632440$. These follow by squaring $201/\sqrt{n}$ with $n=38465,30105,47793,69353$, respectively.

For clarity, substitution in (4), (5) and (7), with integer endpoints, gives the following one-sided bounds in units of $10^{-6}$.

```math
\begin{array}{c|rrrrrrr}
 &z'_N&z'_O&G'_{NN}&G'_P&G'_X&G'_{OO}&G'_{NO}\\ \hline
 \text{bound}&<394479&>420119&<1104010&>163875&>144609&<1109150&>175337 .
\end{array}
```

For these substitutions subtract $e_+^2/m$ from each of $G_{NN},G_P,G_X$. Subtract $t^2/m$ from $G_{OO}$ and $e_+t/m$ from $G_{NO}$. For $z'_N,z'_O$ subtract $e_+z_M/m,tz_M/m$, respectively. All denominators are positive. Equation (6) now gives, in the same units,

```math
\begin{aligned}
 10^6p&<394479(1-163875/1104010)<335925,\\
 10^6k&<394479(1-144609/1104010)<342809,\\
 10^6o&<394479-420119(175337/1109150)<328066 .
\end{aligned}
```

Thus $2p+o<999916/10^6$. For the short row the numerator $8o+4k$ is less than $3995764/10^6$, and $3v_{B_s}=999/250$. Both bulk ratios are below $999942/1000000$. This is a hand proof by square and product bounds. The preliminary strip search only chose the shape and the weights.

**Finite circle.** In every row of the event table the source lies in section $u$ or $u+1$. Its first 240 steps cannot reach an extra axial bond or its endpoints. They also embed in the infinite line since $2\cdot240+2<r$. With the same two pins, the finite and infinite path sums therefore agree up to length 239. For the finite tail use $v\le16L$, the global bound $DL\le9L$, and the ordinary-strip bound through the first 240 steps:

```math
 x(xD)^{240}\sum_{\ell\ge0}(xD)^\ell v
 \ \le\ \frac{16x}{1-9x}(8x)^{240}L
 \ \le\ 176(8/9)^{240}<176\,2^{-40}.
```

The last inequality uses $2\cdot8^6<9^6$. There is one source per event. The largest number of events per unit directional budget is at most four, by (3). Hence each finite ratio increases above its infinite upper bound by less than $4\cdot176\,2^{-40}<10^{-8}$. This proves (2). Using the whole spatial circle removes the boundary loss of a finite open strip. Smaller $\beta$ decreases every coefficient of the positive walk series for the same trees.

## 4. Compare the two periods

**PROVED.** Compress $C$ to a four-by-four matrix $\bar C$ by summing a fixed row over links of each orientation. Translation of a row preserves these sums. The four orientations have the same number of links in the torus. Thus a left inequality for $\bar C$ lifts to the same left inequality for $C$ with the weights repeated by orientation. This follows also by counting all entries between each pair of orientations.

To obtain a local comparison with constants independent of the volume, set

```math
 w^T=\mathbf1^T(I-\bar C/\theta)^{-1}.
```

The series converges by (2). It gives $w^T\bar C=\theta(w^T-\mathbf1^T)\le\theta w^T$. Moreover $1\le w_i<4\cdot10^6$, since $w_i v_i\le\sum_j v_j/(1-q/\theta)$, $\sum_jv_j<20$, $v_i\ge1$ and $1-q/\theta>5/1000000$.

Let $\mu$ be the short torus law. Let $\widetilde\mu$ agree with its block conditional expectations except on a collection $\mathcal D$ of blocks. For a Lipschitz $f$ the comparison is

```math
 |\widetilde\mu f-\mu f|
 \le2\sum_{Q\in\mathcal D}\sum_{e\in\operatorname{block}(Q)}
       \left[\sum_{m\ge0} C^m N^{-1}\delta f\right]_e .             \tag{8}
```

Average the block updates to obtain $P$, with $M_0$ translates. The vector of seminorms after one update is at most $[I-(N-K)/M_0]\delta f$. This nonnegative matrix contracts the weighted maximum norm with weights $v$ by at least the margin $(1-q)\min n_j/M_0$. Hence $P^t f$ converges uniformly to $\mu f$ on each finite torus, since its oscillation is at most $2\sum_e\delta_e(P^t f)$ and $\mu$ is stationary. Telescope $\widetilde\mu(P^t f-P^{t+1}f)$. Good blocks give zero. A bad block costs at most twice the sum of its link seminorms, by the chord diameter. Summing the matrix series gives $(N-K)^{-1}=(I-C)^{-1}N^{-1}$, which proves (8).

For $\widetilde\mu$ take the links with base times $0,\ldots,a-1$ of the long torus of time $2a$, with time read modulo $a$ in the short torus. Each block lies in one time layer of vertices. If that time lies in $[1,a-2]$, its plaquettes and all their links are retained with their original incidences. The long-torus conditional law depends only on those exterior links. Conditioning once more on the retained exterior gives the short-torus kernel. Thus only blocks at $0$ and $a-1$ enter $\mathcal D$. This is the folding argument of row 836, Lemma M*, applied to the strip.

**Time reflection improves the rate.** Give each link its midpoint time. A response step from a block link $e$ to an exterior link $j$ changes this time by a signed amount $d(j,e)$ of absolute value at most $3/2$. On a circle of length at least 6 there is a unique such lift. Average the comparison coefficients with their time reflections. This gives valid coefficients, leaves $\bar C$ and (2) unchanged, and pairs every step from a fixed $e$ with a step of opposite time change and the same weight. The reflection is about the midpoint time of $e$. It preserves $e$ as an unoriented link, also when $e$ is temporal. The weights $w_j$ are constant on orientations.

Set $C^\pm_{je}=C_{je}\exp(\pm\eta d(j,e))$ on the response edges and zero elsewhere. The pairing gives

```math
 w^TC^\pm\le \theta\cosh(3\eta/2)\,w^T.
```

Put $y=3\eta/2=1/100$. Since $\theta=1-y^2/2$, the power series gives

```math
 (1-y^2/2)\cosh y\le1-5y^4/24<1-1/(5\cdot10^8).
```

Indeed the term of degree two vanishes, the coefficient of $y^4$ is $1/24-1/4$, and each higher coefficient is negative.

Suppose every offending block link is at circular time distance at least $d$ from the support of $\delta f$. For each path contributing in (8), the sum $s$ of its signed time steps satisfies $|s|\ge d$, even if it winds. Thus $1\le e^{-\eta d}(e^{\eta s}+e^{-\eta s})$. Sum the two resulting positive matrix series for $C^+$ and $C^-$. Use at most $n_e$ offending blocks per final link and $w_e\ge1$. This proves the local comparison

```math
 |\widetilde\mu f-\mu f|\le
 \frac{4(\max n_j/\min n_j)\,\max w_j}
 {1-\theta\cosh(3\eta/2)}
 \left(\sum_e\delta_e(f)\right)e^{-\eta d}
 <2^{54}\left(\sum_e\delta_e(f)\right)e^{-\eta d}                 \tag{9}
```

for nonconstant $f$. A constant has zero discrepancy. The prefactor is independent of all four periods.

In the folded problem the offending links have times in $\{a-3/2,a-1,a-1/2,0,1/2\}$. Test a spatial plaquette at $\lfloor a/2\rfloor$ or a temporal plaquette in the preceding slab. Its links have distance at least $\lfloor a/2\rfloor-3/2\ge(a-4)/2$ from the offending links. The sum of the four link seminorms of its normalized trace is at most four. Its mean therefore changes by at most $2^{56}e^{-(a-4)/300}$. Average the six orientations and use translation invariance at each period. The same bound holds for the difference of the two mean plaquette energies.

For the stated Wilson normalization, $\partial_\beta\log Z(t,B)$ equals $-6t|B|$ times that mean. Both free energies vanish at zero coupling. Integration of (9) from $0$ to $\beta$ gives the upper bound in (1). **CITED.** The positive Wilson transfer has $Z(t,B)=\operatorname{tr}T^t$ and its positive ground state is centre neutral. See `gap-vmf-lip.md` lines 423–437, 506–520 and 538–547, and check 841 §5. Thus

```math
 \Phi_B(a)=2\log(1+S(a;B))-\log(1+S(2a;B))\ge\log(1+S(a;B)),
```

using $0\le S(2a;B)\le S(a;B)$. This completes (1).

## 5. Spectral gap and purity payment

**PROVED.** The transfer gap also follows directly from (9) at the full time-separation rate. On a time circle of period $T\ge\max(6,2t)$ put a real Lipschitz slice observable $f$ at zero and a bounded real slice observable $g$ at time $t\ge1$. For $g\ne0$, tilt the law by $H=1+g/(2\|g\|_\infty)$ and normalize by $\mu H$. Only blocks meeting the support of $g$ can change their conditional kernels. Their vertices lie at time $t$, so their links are at distance at least $t-1/2$ from the initial slice. Since $\mu H\le3/2$, (9) gives

```math
 |\operatorname{Cov}(f,g)|\le 3\,2^{54}\|g\|_\infty
 \left(\sum_e\delta_e(f)\right)e^{-(t-1/2)/150}.
```

The zero observable has zero covariance. For a fixed spatial box let $T\to\infty$ and take the two observables to be the same real gauge-invariant function at the two times. The transfer trace formula gives the ground-state limit with the positive normalized ground vector $h$ (also `gap-transfer.md` §6). For $u=(f-\langle f\rangle)h$ the resulting matrix element $\langle u,(\mathsf T/\lambda_0)^t u\rangle$ thus decays at least as $e^{-t/150}$. If the spectral measure at $u$ charged any closed interval above $e^{-1/150}$ this would fail for large integer $t$, by positivity of $\mathsf T$. Such $u$ span a dense subspace orthogonal to $h$ in the gauge-invariant space. Indeed, Lipschitz functions are dense on the compact slice, gauge averaging preserves their Lipschitz property, and multiplication by the continuous strictly positive $h$ has a bounded inverse there. Complex functions follow from their real and imaginary parts. The gauge-averaged transfer has its nonzero spectrum in this space. Hence every excited ratio is at most $e^{-1/150}$. In particular the connected ground-state time correlation of bounded gauge-invariant slice observables $F,G$ is at most $\|F\|_\infty\|G\|_\infty e^{-t/150}$ for all integer $t\ge0$, including in the neutral vacuum.

For completeness there is a single positive rate for **all** periodic spatial cubes of integer side $n\ge3$. **CITED.** `gap-transfer.md` Lemma A3 and §5.2 give $\lambda_1/\lambda_0\le1-\exp(-24\beta n^3)$ at positive coupling. The kernel is the half-spatial-weight sandwich with one temporal Haar average, also given in `lean/gapchain/GapChain/Transfer.lean` lines 548–563. At zero coupling the transfer has rank one. Combining the finite-cube bound for $n<512$ with the slice bound above for $n\ge512$ gives

```math
 \rho=\max\{e^{-1/150},\,1-\exp[-24b\,512^3]\}<1
```

as an upper bound on the excited eigenvalue ratios over every integer $n\ge3$.

**PROVED.** Put $a_0=36000$. For $a\ge a_0$ and either cube side $n=2a$ or $n=512a$, (1) gives $\Phi_B(a)<2^{87}a^4 e^{-(a-4)/300}$. This envelope decreases there because $4/a<1/300$. At $a_0$ we have $a_0<2^{16}$ and $(a_0-4)/300>171\cdot7/10$. The first four exponential series terms give $e^{7/10}>2$. Thus the envelope is less than $2^{87+64-171}=2^{-20}$. Consequently

```math
 \Phi_B(a)<2^{-20},\qquad
 S(a;B)\le e^{\Phi_B(a)}-1<1/(2^{20}-1)<1/5041.                   \tag{10}
```

This pays both the printed Theorem S seed and the $1/1650$ shape seed on $(2a)^3$. The elementary exponential bound used here is $e^u\le1/(1-u)$ for $0\le u<1$.

On $(512a)^3$, $P_0$ averages the eight spatial centre translations and projects onto zero electric flux. The thermal purity is $\mathcal P_0(a)=\operatorname{tr}(P_0T^{2a})/\operatorname{tr}(P_0T^a)^2$. Let $X_0(a)=\log\operatorname{tr}(P_0T^a)-a\log\lambda_0$. The ground state belongs to $P_0$, so $0\le X_0(a)\le\log(1+S(a;B))$. The neutral log purity cost satisfies

```math
 -\log\mathcal P_0(a)=2X_0(a)-X_0(2a)\le2X_0(a)<2^{-19}
 < h=\log(625/457).
```

The last comparison follows from $h\ge168/625$. The bound spends at most $2^{-19}$ of the allowed log cost at this bare Wilson exit. The corresponding budget payment on the calibrated sequence $\beta_K$ is zero proved e-folds. Applying the estimate there would require a proved transport to these Wilson laws, or a bound for the actions that blocking actually produces.

## 6. Twin readings

The graph count, one-link comparison, time reflection and positive transfer are the four inputs. Time reflection is available for all three isotropic twins. The local cost and the graph determine whether the trace argument receives a bound.

| Input | 4D compact Wilson U(1) | 5D Wilson SU(2) | K7, the 4D fundamental–adjoint SU(2) weight |
|---|---|---|---|
| One-link law and local cost | **PROVED.** With $U=e^{i\varphi}$ and $x_p=\cos\varphi_p$, the coordinate test at zero field has derivative $\int\cos^2\varphi\,d\varphi/(2\pi)=1/2$. The SU(2) coefficient $1/4$ fails. A valid coarse coefficient for a shared plaquette is $\beta$. | **CITED/PROVED.** The same $S^3$ theorem gives $\beta/4$. There are three, hence six signed, normal directions in the strip. | **PROVED.** With all staples equal to the identity, the link log density contains a nonzero multiple of $(\operatorname{Re}U)^2$ whenever $\beta_A\ne0$. The linear-field theorem then has a missing hypothesis. A valid coarse cost is $\lvert\beta_F\rvert+8\lvert\beta_A\rvert/3$. |
| Strip test at $b=88/201$ | **PROVED.** Even a uniform one-link constant $1/2$ would give price $b/2$. Choose the sections away from the two pins and the two free axial bonds. The ordinary strip has degree at least six. A constant trial vector on 16 sections loses only $2/16$ in its adjacency Rayleigh quotient. Thus $(b/2)(6-2/16)>1$, which prevents the walk sum. | **PROVED.** In the bulk the normal, middle and outer row counts give the matrix $\left(\begin{smallmatrix}7&1&1\\12&2&0\\6&0&2\end{smallmatrix}\right)$, including the two axial neighbours. Its largest eigenvalue is $(9+\sqrt{97})/2$. Take its positive type vector on 16 consecutive sections away from the pins and the free axial bonds. The axial truncation costs $2/16$ in the quotient. Since $\sqrt{97}>49/5$, the Rayleigh quotient times $22/201$ exceeds one. | **PROVED/CITED.** The graph is four-dimensional. At the ladder benchmark $(\beta_F,\beta_A)=(3/2,9/10)$ the coarse cost is $39/10$, above $22/201$. The location and interpretation of the first-order line are the ladder's benchmark, `ladders/README.md`, citing rows 669 and 708. This calculation makes no phase claim. |
| Seed and budget | The positive-transfer arithmetic applies in the zero-charge sector when a seed is supplied. The same strip comparison with the coarse cost works for $0\le\beta\le22/201$. This result makes no claim in the weak U(1) phase. | The spectral and purity inequalities apply with a three-to-four change in the number of spatial directions and with the corresponding neutral projection. The proposed strip supplies no seed at matched $b$ in five dimensions. | With positive transfer and a neutral ground state the trace arithmetic is identical. Near the benchmark this proof pays no purity budget. The same numerical strip test applies whenever the coarse local cost is at most $22/201$. |

For the two coarse costs, interpolate the endpoint log densities of one conditional link. The derivative of the expectation of a chord 1-Lipschitz test is its covariance with the log-density difference. A covariance is at most one quarter of the product of the two oscillations, by Cauchy–Schwarz and the variance bound for a bounded interval. The test has oscillation at most two. A changed neighbour by chord $r$ changes each plaquette trace coordinate by at most $r$. For the mixed term use $|x_p^2-y_p^2|\le2r$. This proves the stated costs also for changes of finite size. In the five-dimensional test the displayed matrix is the action on functions constant on each link type. The full adjacency is symmetric. Truncating the type eigenvector in the axial direction removes one matching edge at each end per type, which gives the stated Rayleigh loss.

## Independent arithmetic check

I generated plaquettes from their four lattice coordinates on a periodic $512\times2$ strip, independently of the eleven-link section and its spectral decomposition. The unfixed axial bonds start in sections 256 and 259. The block link counts by orientation were $(1024,1536,2048,2048)$, and the counts of exterior links at section zero were $(10,12,12,12)$. Each exterior link met one incident plaquette. The maximum of $(DL)_e/L_e$ before the last two pins was $9$.

For each pin pair I summed walks of lengths zero through 220 directly on this graph. Section zero lies farther from the axial bonds than any such walk reaches. With $u_0=250v$ on the free sites, the integer recurrence was $u_{m+1}=201^{m+1}u_0+22D u_m$. Divide $22u_{220}$ by $250\cdot201^{221}$, then allow $176(8/9)^{221}$ for the tail as in §3. The resulting intervals for $(p,k,o)$ in units of $10^{-8}$ were $[33592325,33592326]$, $[34280756,34280757]$, $[32806468,32806469]$. This Python integer replay checks the hand arithmetic. The proof uses (4)–(7) and the rational square bounds. The replay has no Lean-kernel check.

## Ladder update

**PROVED here, author hand proof.** For the bare Wilson weight the certified point moves from the previous supremum $(\sqrt{37}-5)/3$ to the included rational $88/201$. The increase is $(423-67\sqrt{37})/201$, about $0.07689$. Time reflection of the strip responses gives the lattice decay rate $1/150$. The new edge is a lower bound on the supremum of the controlled bare interval. The seed and neutral purity pay the fixed-coupling exit directly. **ARGUED.** The calibrated strong-to-weak transport and the weak endpoint $y_F$ still require their own estimates. This text has no cross-provider check or Lean verification and assigns no audit or ladder status.

RESULT: beta_new = 88/201 = 0.4378109… (included). PROVED by hand for every real 0 ≤ beta ≤ 88/201 of the untwisted 4D SU(2) Wilson law: (1) holds for all integer a ≥ 6 and all periodic spatial boxes with sides n1 ≥ 512, n2,n3 ≥ 6, with transfer gap ≥ 1/150 in lattice units there and ≥ −log rho of §5 on every periodic cube of integer side n ≥ 3. For every integer a ≥ 36000, the full seed S(a;(2a)^3) < 1/5041 and the neutral purity on (512a)^3 at time a has −log purity < 2^(−19) < log(625/457). The bare-edge gain is (423−67 sqrt(37))/201. Zero calibrated passing cutoffs established. Author only.
