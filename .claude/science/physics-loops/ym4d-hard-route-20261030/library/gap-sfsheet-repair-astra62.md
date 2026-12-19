# Repo search

Row 2116, research text at `0a4155825`. The five searched refs are `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141`. The search for `SF-SHEET`, `strand-sheet`, `SF-IMM`, `doubled torus`, `doubled cube`, heavily self-intersecting sheets and Brauer-type cancellations found unrelated torus doublings. On `pr/10114` and `pr/10133`, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/BFT_B.md:2824` doubles a domain by reflection and `REVIEW_BFT_B_S6.md:271` checks the odd extension. The lane's `parts/upper-chain.md:1550` on `pr/10134` represents a Dirichlet density by reflection. On all five refs, `docs/THROUGH_LATTICE_ROLE_MARKING_TWO_FINITE_NEGATIVES_BOUNDED_COMPUTATION_NOTE_2026-09-03.md:120` and `.claude/science/review-fixes/carriers-7869-7880-20260908/REVIEW_CORRECTION.md:529` tile discrete witnesses. None of these hits bounds a Wilson activity. The row-specific prior digest is absent. The general digest at `library/prior/repo-search-2026-11-08.md` covers earlier RG work. The sheet terms gave no competing owner in `library/open-registry.md`, `library/open-core.md` or `library/l17c.md`.

**CITED.** Neon (agy), row 2105, `library/gap-newmech-neon.md` §3, gives the strand-sheet majorant. Row 2109, `library/gap-sfsheet-check-astra62.md`, checks it and corrects the low-excess decoder. Row 2111, `library/gap-sfsheet2-astra62.md` §§1–3, gives the short-sheet counts, even area, the winding tail, colour submultiplicativity and the rooted-tree bound. Its embedded and low-excess budget is below $1452/100000$. On its fully doubled torus the positive construction counts at least $60^E4^P$ connected immersed sheets, whereas the fixed-colour Wilson contribution is at most $(9r_2)^P$. Here $E$ and $P$ count physical links and plaquettes. The repair retains the Haar contractions before taking absolute values.

**CITED.** The method query included `Wilson character polymer`, `Haar contraction`, `Schur gluing`, singlet rank, four-colour plaquettes and KP near `11/20` or `0.55`. On `pr/10133`, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CW_CROSSOVER_ATTACK.md:209–233` gives the same Bessel normalization. Its O-KP uses $|w(X)|\le(\sum d_k^2r_k)^{|X|}$ and reports small-coupling numerical thresholds with an open counting input. `origin/main:.claude/science/physics-loops/gb1-cf-pair-20261107/CHECKER.md:106–122` integrates two fundamental traces on one link to half the merged trace. `docs/GAUGE_VACUUM_PLAQUETTE_INTERNAL_LINK_CONTRACTION_DERIVED_NARROW_THEOREM_NOTE_2026-06-12.md:108–133` gives the inverse-dimension factor for an SU(3) two-strip coefficient. The spatial-Wilson-mixing `LITERATURE_BRIDGES.md`, `ROUTES.md` and `ROUTE_PORTFOLIO.md` under `.claude/science/physics-loops/spatial-wilson-mixing-20260907/` give the five-face cap and a two-slice small-coupling application. None supplies the rooted estimate at the requested coupling.

**CITED.** The search in `library/sa-index/` locates the abstract KP hypothesis and adjacent tree theorem in `chunk-01.md:129–145` and `obligations.md:36–44`. Ethan Sussman and Levent Alpoge, writing with Claude and Codex, say “The estimate on the activities remains a separate analytic task.” Their outline assumes the activity inequality at `YM4_sketch_500.tex:1271–1280` and applies it at lines 1357–1373. Lines 2195–2239 give the one-bond convolution and its Bessel ratios (`chunk-02.md:89–92`). No sheet-specific statement appeared in the outline chunks or complete-account statement index. CA-II `theorem_0_complete_account_raw_II.tex:26458–26468` uses doubled cubes for Balaban’s partition of unity. Balaban’s RG results are recorded in `library/lit-balaban.md` §3. The cited outline and account are from the supplied snapshot `31a47c543775`.

**CITED.** Within the lane, row 1886, `library/gap-strong-cluster-astra62.md:142–183`, gives bare KP through $1/6$ on periods at least ten and classifies nonzero small supports. Row 1892, `library/gap-strong-branch-astra62.md:629–636,665–681`, uses two forests of plaquette orientations and a vertex count. Its $13/20$ sparse-sector statement tags **centre parity**, groups character labels and assumes periods at least ten. Its full branched test is a face-cumulant test. Below the tag is the individual fundamental representation, the absolute value is taken at fixed colours, and periods six and eight are included. Row 1872, `library/gap-band-mid-neon.md`, Lemma 3.4, integrates along trees of degree-two links. `library/gap-band-mid-neon-check-opus.md`, F6 and F8, accepts that patch contraction and finds that the subsequent signed transfer bound was applied after taking absolute values. We use the two orientation forests with squared characters throughout.

**CITED.** Row 2097, `library/gap-ecut-rank-astra62.md` §“Uniform cut estimate”, and its check in row 2101, `library/gap-ecut-rank-check-opus.md` §§2–6, bound the marked electric sum on one free-box cut by $31/200$ at $4/5$. We use their exact two-sided singlet contraction and their counting of identical walks. The graph, the return counts on periodic lattices, and the conversion to a four-dimensional physically connected support are derived below. A supplemental Git search at the pinned checkout encountered a missing promisor object. The five-ref searches used the full repository. A filesystem search of the files present outside the lane in this checkout returned no additional hit for strand sheets, fixed-colour Haar integration, Schur gluing or Kotecký–Preiss. Paths beginning with `library/` and `ym4d-` are relative to the row's lane folder.

**PROVED in the written argument.** On every even rectangular four-torus of periods at least six, the full edge-rooted sum at $\beta=11/20$ is below $419/30000$ for $a=3/200$, $b=1/1000$. The margin below $a$ is greater than $31/30000$.

## Criteria fixed before calculation

Use the untwisted Wilson gas on even rectangular four-tori with all periods at least six. The target is the supremum over edges of the sum of $|\phi(\Gamma)|\exp((a+b)|E(\Gamma)|)$ over connected supports through the edge. It must be at most $a$. First use $\beta=11/20$, $a=3/200$ and $b=1/1000$ from row 2111. Reserve $4/10000$ for the missing part.

On the $6^4$ torus test the one fixed colouring $k_p=2$ on all plaquettes. Also test $k_p=2$ on an elementary cube boundary, including all such boundaries through a fixed edge. In both tests charge the full edge exponential. Use the Haar integral with all colours on a plaquette already combined into its irreducible character. A finite upper bound strictly below $4/10000$ passes each test. If the full-torus test exceeds the budget, stop and locate its coupling threshold. A pass calls for a uniform sum over the remaining terms. The round ends under the kill rule if that sum has neither a proof nor an exactly evaluated sufficient finite test.

## The two contraction tests

For a connected occupied plaquette set $\Gamma$, write $I(k)=\int\prod_{p\in\Gamma}\chi_{k_p}(U_p)\prod_e dg_e$, using independent normalized Haar links. Put $r_k=I_{k+1}(\beta)/I_1(\beta)$, where the subscripted $I_n$ is the modified Bessel function, and $b_k=(k+1)r_k$. The normalized Wilson plaquette weight is $1+\sum_{k\ge1} b_k\chi_k$. Its polymer activity is therefore $\phi_\beta(\Gamma)=\sum_{\operatorname{supp}k=\Gamma}I(k)\prod_{p\in\Gamma} b_{k_p}$. For GL4, in the series for $I_{n+1}$ the term indexed by $m$ is the corresponding term of $I_n$ times $(\beta/2)/(m+n+1)$. The positivity of all terms gives $r_k\le(\beta/2)^k/(k+1)!$.

**PROVED.** Write $x=\tfrac12\operatorname{tr}U=\cos\theta$. Normalized Haar measure on class functions is $(2/\pi)\sin^2\theta\,d\theta$ on $[0,\pi]$. Thus $M_{2j}=\int x^{2j}=\binom{2j}{j}/(4^j(j+1))$, by integration by parts, starting with $M_0=1$ and multiplying by $(2j-1)/(2j+2)$ at step $j$. This gives $M_2=1/4$, $M_4=1/8$ and $M_{10}=21/512$. The adjoint character $\chi_2=4x^2-1$ has dimension three at the identity, Haar mean zero and squared norm one. The coefficients of $\beta$ in $\int e^{\beta x}\chi_1$ and of $\beta^2$ in $\int e^{\beta x}\chi_2$ are $1/2$ and $1/8$. Dividing by the respective dimensions recovers $r_1\sim\beta/4$ and $r_2\sim\beta^2/24$ in the normalization of GL3. Termwise division bounds on successive Bessel series (GL4) give $r_2<\beta^2/24=121/9600<1/75$.

**PROVED.** Use the four-colouring of Carbon (agy), row 2016, `library/gap-crux-carbon3.md` §8, also used by Neon (agy), row 2105, `library/gap-newmech-neon.md` §2.1, candidate 4. Each plaquette has one link in each class. Fix a class and condition on the other three. Orient each incident trace to contain the selected link forward, using $\chi_k(g^{-1})=\chi_k(g)$. Its integral on one selected link has the exact form $\operatorname{Tr}(P B)$, where $B$ is the tensor product of the unitary staple matrices and $P=\int\bigotimes_i D_{k_i}(u)\,du$. Haar invariance and inversion make $P$ the orthogonal projection onto the singlets. Hence $|\operatorname{Tr}(P B)|\le\operatorname{rank}P$, by summing diagonal matrix elements in its range. This takes an absolute value **after** the link contraction. Distinct links of the class consume disjoint plaquettes. The remaining Haar integrations have total mass one. Credit for the link-projector identity also goes to `library/gap-rg-step-sizing-astra62.md`, row 1418.

| $k=2$ throughout the specified support | Bound through a fixed edge, including the edge exponential | Verdict at $11/20$ |
|---|---|---|
| All plaquettes of $6^4$ | $[15(3r_2)^6e^{4c}]^{1296}< (1/8{,}000{,}000)^{1296}$ | Pass |
| All elementary cube boundaries through the edge | $108r_2^6 e^{12c}<10^{-9}$ | Pass |

Here $c=a+b=2/125$. For the first row put $V=6^4$, $E=4V$, $P_{\rm faces}=6V$. Each selected link consumes six plaquettes, hence there are $V$ such links. Its rank is $\int\chi_2^6=15$. For a short hand check use the basis $\chi_k$. Multiplication by $\chi_2$ sends $\chi_0$ to $\chi_2$ and $\chi_{2j}$ to $\chi_{2j-2}+\chi_{2j}+\chi_{2j+2}$ for $j\ge1$, by the sine character formula. Thus $\chi_2^3=\chi_0+3\chi_2+2\chi_4+\chi_6$. Orthogonality gives $1+9+4+1=15$. Since $e^{4c}\le1/(1-4c)<2$, the base is below $30/25^6<1/8{,}000{,}000$ ($25^6=244{,}140{,}625$).

For the second row reuse the exact Schur cap integral $1/81$ from row 2109. The weighted contribution is $12(3r_2)^6e^{12c}/81$. There are $\binom32 2^2=12$ placements through the edge and twelve distinct edges on each cube. Since $e^{12c}\le125/101<5/4$, the bound is below $135/75^6<10^{-9}$ ($75^3=421875>400000$). The class-projector bound alone also passes here. Each selected occupied link meets two adjoints and has rank one, giving at most $12(3r_2)^6 e^{12c}$. Even the sum of the two displayed test bounds fits $1/2500$. Both prices include every contraction of the specified fixed colouring.

## A uniform part of the high-excess sum

**PROVED.** Put $F=|\Gamma|$ for the number of distinct occupied plaquettes, and let $n_1$ count those with $k_p=1$. On the entire requested torus family at $11/20$,

$$
\sup_{e_0}\sum_{\Gamma:\ e_0\in E(\Gamma)}e^{c|E(\Gamma)|}
\sum_{\substack{\operatorname{supp}k=\Gamma\\16n_1\le F}}
\left|I(k)\right|\prod_{p\in\Gamma}(k_p+1)r_{k_p}<\frac1{5000}.
$$

Here and below supports are edge-connected. This estimate pays for *all* intersections in its colour sector, including repeated high spins on arbitrarily large supports. Write $b_k=(k+1)r_k$. Partition the six face orientations into the two paths $01,12,23$ and $02,03,13$ on the four axes. Apply Cauchy–Schwarz to their two products in $I(k)$. In each squared integral remove orientations in leaf order as in row 1892. For a leaf axis $i$ joined to $j$, an $i$-link is private to this orientation. After fixing the other variables the $i$-links form rows in direction $j$. A partially occupied row peels from either end, with integral one per squared character by Haar orthogonality. In a complete row the successive Schur integrals keep both boundary holonomies. For a row of length $m$ their common character label is $2s$, with $0\le s\le\min_p k_p$. Indeed $\chi_k^2=\sum_{s=0}^k\chi_{2s}$ by the sine formula. The two boundary traces have modulus at most $(2s+1)^2$ together. Each face contributes the convolution eigenvalue $1/(2s+1)$. The scalar contribution is exactly one. Hence the conditional row integral is at most

$$
1+\sum_{s\ge1}(2s+1)^{2-m}\le 1+3^{-4}+\tfrac12\int_3^\infty t^{-4}\,dt=55/54 .
$$

We used $m\ge6$. The rows removed across both paths are face-disjoint, so at most $F/6$ are complete. Restoring the square roots gives $|I(k)|\le (55/54)^{F/12}$. The unit contribution of an incomplete row and the singlet in the complete row fix the normalization. A degree-one link forces zero in the original integral. Thus every contributing support has $|E(\Gamma)|\le2F$. Put $u=e^{2c}(55/54)^{1/12}$. Concavity gives $u\le(125/121)(1+1/648)<26/25$.

GL4 gives $b_k\le y^k/k!$ with $y=11/40$. Consequently $u b_1<3/10$ and

$$
u\sum_{k\ge2} b_k\le u\frac{y^2/2}{1-y/3}<7/160 .
$$

Row 1892, lines 669–679, proves by a local vertex count that $\sum_{\Gamma\ni p}(9/80)^F\le1/5$ over all connected supports without a degree-one edge. Its even-period proof only needs the eight distinct lattice rays and two opposite even corners of a square. They exist on every torus here. Summing over the six faces at $e_0$ counts a contributing support at least twice, giving $3/5$ in the edge-rooted estimate. The minimum size is six and the only size below ten is a cube boundary, by row 1886, lines 173–181. The small-support classification applies here because a nonempty transverse slab of a support without a degree-one edge has at least four faces. A support of fewer than ten faces misses a slab along every axis even at period six, and lifts across those cuts.

For $F<16$ the condition forces $n_1=0$. Extending its area sum to all sizes costs $12(7/160)^6$ for the cubes and at most $(3/5)(7/18)^{10}$ from area ten. For $F\ge16$ and $16n_1\le F$, multiply the weight by $64^{F/16-n_1}\ge1$. After the colour sum each face now costs at most $64^{1/16}(7/160+3/640)$. Since $(13/10)^{16}>64$ (already $(13/10)^4>2.85$, and $2.85^4>64$), its ratio to $9/80$ is below $403/720<14/25$. The large-area charge is at most $(3/5)(14/25)^{16}$. The three charges total less than $1/5000$. For a hand comparison use $7/18<2/5$, $(2/5)^{10}<11/100000$, $(14/25)^4<1/10$, and $12(7/160)^6<1/10^6$.

## Two link colours

**PROVED.** The full KP inequality holds with $a=3/200$ and $b=1/1000$. Fix the physical root link $e_0$. Index the four axes by $\mathbb F_2^2$ with integer names $0,1,2,3$. Let $J$ permute the nonzero vectors by $1\mapsto2\mapsto3\mapsto1$, fixing zero. This is linear and $1+J=J^2$. In Neon's formula the colour of the positive $i$-link at $z$ is

$$
i\oplus\bigoplus_j(z_j\bmod2)J(i\oplus j).
$$

The same formula gives its colour at its other endpoint since the $j=i$ term is zero. At a site of even parity the linear part in $i$ is the identity. At an odd site it is $J^2$. In an $ij$-square write $d=i\oplus j$. The two colours at the base differ by $d$ or $J^2d$ according to the base parity, and translation to an opposite side adds $Jd$. These differences are distinct and nonzero, giving all four colours of the square. Select the pair $\{0,1\}$ or $\{2,3\}$ containing the colour of $e_0$. Make a graph $G$ with these selected links as nodes. Every plaquette joins its two selected links by one graph edge. Two distinct links that bound a common square determine that square uniquely at these periods. Thus $G$ is simple, bipartite by selected colour, and has degree six.

At the even endpoint of a node of axis $i$, its two adjacent neighbours have axis $i\oplus1$. At the odd endpoint their axis is $i\oplus2$. The two remaining neighbours are parallel translates by $\pm e_{i\oplus3}$. Indeed opposite $i$-links in an $ij$-square differ in colour by $J(i\oplus j)$. These rules work for either colour pair.

**PROVED, separation of the two index contractions.** Write $\lambda$ for the linear bit with $\lambda(1)=\lambda(2)=1$. At a selected link of axis $i$ put $\sigma=\lambda(i)\oplus{\bf1}_{\rm upper\ colour}$, with the larger of the two selected integer colour names called upper. Designate its even endpoint as side $X$ if $\sigma=0$, and its odd endpoint as $X$ otherwise. The other endpoint is $Y$. For adjacent selected links $\sigma$ agrees. For opposite ones it differs. Therefore the two paths along the remaining sides of a square join like sides, including a path of length zero at a common endpoint. Orient each selected link from $X$ to $Y$. With all unselected Haar links fixed, each plaquette character is exactly of the form

$$
\chi_{k_p}(g_v A_p g_w^{-1} B_p).
$$

Here $v,w$ are the lower and upper colour nodes in $G$. The fixed matrices $A_p,B_p$ are unitary. Reversing a Wilson plaquette leaves its SU(2) character unchanged. This orientation is what permits the two copies of the contraction in rows 2097/2101 to be used on this graph.

**CITED and applied.** Rows 2097/2101, [fixed-spin projector and walk count](gap-ecut-rank-astra62.md) and [check](gap-ecut-rank-check-opus.md), give the following bound at fixed $A_p,B_p$. At a node with $2s$ strand ends the Haar projector is $\sum_P|\epsilon_P\rangle\langle\epsilon_P|/(s+1)!$. Odd degree in strands gives zero. The singlet $\epsilon$ has squared norm two, so at $s=1$ the formula is the rank-one orthogonal projector. The matrix-entry normalization also gives $\int |g_{11}|^2=2M_2=1/2$. Project each $k_p$-strand block onto $\operatorname{Sym}^{k_p}(\mathbb C^2)$. A pair within one block vanishes by antisymmetry. For each surviving node pairing the row indices contract along the $X$ paths and the column indices along the $Y$ paths. The duality matrices from inverses are unitary.

The symmetrizer commutes with a tensor power and is idempotent. Placing one copy on each side gives each half its own average over the strand permutations on the graph edges. For a permutation choice with $L$ closed strands, every trace in that half has modulus at most two. The two halves have the same combinatorial permutation average of $2^L$. Its square is at most the average of $4^L$ by Cauchy–Schwarz. In the sum over pairings a permutation can be absorbed by relabelling slots at one end of its edge. This is a bijection of the allowed pairings. It leaves a multiset of closed, cyclically nonbacktracking walks on $G$. The perimeter of a projected walk counts plaquettes with multiplicity. Assigning the slots to the traversals gives every labelled pairing tuple for a fixed multiset. Permuting the $h_\ell$ identical copies of each walk acts freely on the assignments and preserves the tuple. This leaves at most $\prod_p k_p!/\prod_\ell h_\ell!$ tuples. Rotation, reversal and repeated periods of a walk can only reduce this upper bound.

If $K=\sum k_p=\sum_v s_v$, the remaining node factors obey $\prod_v 1/(s_v+1)!\le2^{-K}$. GL4 gives $b_k k!/2^k\le(\beta/4)^k$. Thus the absolute fixed-colour contribution is bounded by the sum, over its projected walk multisets, of

$$
\frac{\prod_\ell [4(\beta/4)^{|\ell|}]^{h_\ell}}{\prod_\ell h_\ell!}. \tag{1}
$$

For a normalization check use a fundamental cube from row 1886. Every selected physical link on its boundary has degree two there. The projected graph is simple and bipartite, so its six edges form one six-cycle. The projector coefficient before the GL4 relaxation gives $4(2r_1)^6/2^6=4r_1^6$, the exact Schur value for this cube.

The conditional bound holds for every choice of the unselected matrices, so their Haar integration preserves it. A walk multiset fixes the original colouring by its numbers of traversals of the plaquettes. It is counted only once on summing fixed-colour bounds. The finite-volume character sum is absolutely integrable since $|\chi_k|\le k+1$ and GL4 gives a factorial majorant. Sheets of high excess are included, with no strand-sheet decoder on the remaining links. The first two tests used a single-class bound and Schur's exact value. The minimum of those applicable bounds and (1) bounds the same whole colouring. For a colouring all of whose sheet resolutions are low or embedded one may also take its row-2111 bound in this minimum. This preserves the restricted estimate and avoids charging it a second time in the full gas.

## A three-step return calculation

Use $x=3/20$ for projected walks. Row 2111 uses its own $29/200$ for sheets. Let $S_s$ bound $\sum_{\ell\ni e}4x^{|\ell|}$ for a selected physical link, hence a node of $G$. Let $S_u$ bound the same sum when the walk uses a plaquette incident to an unselected physical link. We will use $S_s\le S$ and $S_u\le2S$ with $S<1/60$.

Write $B_{fg}=1$ if the directed graph edge $g$ can follow $f$ without reversing, and zero otherwise. Both row and column sums are five. Therefore $\|B\|_{2\to2}\le5$ by Cauchy–Schwarz. The number of length-$m$ cyclic words starting with $f$ is $(B^m)_{ff}$. A walk through a node gives at least two different words rooted there by taking the two directions at one visit. A walk using a prescribed graph edge gives at least one word with that first edge in a prescribed direction. These facts include walks which are proper powers.

There are four adjacent transitions and two parallel transitions out of a node. Among the six faces at an unselected physical link, the parallel-face pair occurs in the plane with the unique other axis differing by $3$. In that plane the complementary two selected links are opposite. In the other two planes they are adjacent. On the $6^4$ torus, all directed transitions of each type are equivalent, including their reverses, if both colour pairs are allowed. To see this, work in the union of both graphs, with the neighbour rules above. Even translations and coordinate reflections preserve those rules. Axis permutations $i\mapsto i\oplus k$ preserve the three axis differences. They interchange the two axes of an adjacent transition if needed. An odd translation combined with the axis permutation interchanging bits $1,2$ interchanges even and odd endpoints, preserves opposite transitions and interchanges the two adjacent rules. Reflections choose the signs of the incident links, or the sign of the displacement between parallel links. These operations carry each directed transition to its representative. The same symmetries apply on the cover. We need no axis permutation symmetry of a general rectangular torus.

Start on the positive axis-$0$ link at the origin. Use commuting variables $u,v,w,t$ for **doubled midpoint displacement** in the four axes. Write $C_z(j)=z^j+z^{-j}$. A node of axis $i$ reached at displacement $D$ points from even to odd in the positive direction if $s=(-1)^{\sum_jD_j/2}=+1$. A step to a parallel neighbour changes $D$ by $\pm2e_{i\oplus3}$. A step at the even endpoint changes it by $-s e_i+q e_{i\oplus1}$, and a step at the odd endpoint by $s e_i-q e_{i\oplus2}$, where $q=\pm1$. Define the linear operator $T$ on lists of four Laurent polynomials by sending each monomial to its six neighbours in their axis entries. If $H_n$ counts nonbacktracking $n$-step endpoints, $H_0=(1,0,0,0)$, $H_1=TH_0$, $H_2=TH_1-6H_0$, and $H_3=TH_2-5H_1$. The subtraction deletes a last immediate reversal.

For clarity, the four entries of $H_2$ in axis order are

$$
\begin{aligned}
&2C_u(2)+C_t(4),\\
&C_v(1)[u^{-1} C_w(2)+u C_t(2)],\\
&C_w(1)[u^{-1} C_t(2)+u C_v(2)],\\
&C_t(1)[u^{-1} C_v(2)+u C_w(2)] .
\end{aligned}
$$

There are two doubled coefficients, at $u^{\pm2}$. Hence there are exactly two four-cycles through the starting node. These are the two $K_{2,2}$ squares on the four selected rays at its two physical endpoints. Each adjacent transition lies in precisely one, each parallel transition in zero. Four steps cannot wind at period six.

Applying the stated step rule once more and subtracting $5H_1$ gives the following three entries. The entry for axis $2$ follows from the axis-$1$ entry by $u\leftrightarrow u^{-1}$ and $v\leftrightarrow w$.

$$
\begin{aligned}
(H_3)_0={}&4C_u(2)C_t(2)+(C_u(2)+2)C_v(2)C_w(2)+C_t(6),\\
(H_3)_1={}&u^{-1}C_v(1)(1+C_t(4)+C_w(4))+2u^{-1}C_v(3)\\
 &+2uC_v(1)C_w(2)C_t(2)+2u^3C_v(1),\\
(H_3)_3={}&(u^{-3}C_v(2)+u^3 C_w(2))C_t(1)\\
 &+(u^{-1}C_w(2)+uC_v(2))(4C_t(1)+C_t(3)).
\end{aligned}
$$

For example, in axis $0$ the parallel part of $TH_2$ is $(2C_u(2)+C_t(4))C_t(2)$. The adjacent parts together give $2C_u(2)C_t(2)+(C_u(2)+2)C_v(2)C_w(2)+4C_t(2)$. Subtract $5C_t(2)$ and use $C_t(4)C_t(2)=C_t(6)+C_t(2)$. The squared coefficient sums on the cover are $64+8+16+2=90$ for axis $0$, $10+8+32+8=58$ each for axes $1,2$, and $8+128+8=144$ for axis $3$. On $6^4$ reduce midpoint exponents modulo twelve. The only collision is $t^6=t^{-6}$, increasing the first sum by two. Thus the squared endpoint count from a node is $92+58+58+144=352$.

On $6^4$, there are $6\cdot5^2=150$ three-step paths from a node. Hence $352-150=202$ ordered pairs of **distinct** paths have a common final node. Of these, sixteen share a first transition. After that common step there are two paths around a square at the next node. There is one available square for each of four adjacent arrivals and two for each of two parallel arrivals, giving $2(4+2\cdot2)=16$. The sixteen pairs sharing a last transition come from two squares at the start, two orders for their first two paths and four common allowed exits. Distinct three-step paths cannot have both their first and last transitions in common. Joining a pair with both ends different gives exactly the cyclic six-step words. Their number at the starting node is $202-16-16=170$. There are four cyclic four-step words there.

For a directed edge $f$ let $D_4(f)=\sum_g (B^4)_{fg}^2$. Sum this over the six **incoming** $f$ of the node. For each of the 150 identical pairs of middle three-step paths, there are five allowed arrivals and five exits. For a distinct pair there are four choices at each end, increasing to five at an end where they agree. The sum on $6^4$ is therefore

$$
150\cdot25+202\cdot16+(16+16)\cdot4=7110 .
$$

By the type symmetry this is also the outgoing sum. To transfer the estimates to any admitted torus, lift the walks to the cover. A closed four- or six-step word has endpoint translation of lattice $\ell^1$ norm at most six, since each midpoint step has norm one. A periodic translation this short is zero or $\pm6e_i$ and closes on $6^4$. For a collision counted in $D_4(f)$ the tails of the two common final arcs are reached in **three** steps from the head of $f$. Their translation also has norm at most six, and the heads of the arcs have the same translation by local uniqueness of the lifted step. Thus each count for a fixed type is bounded by its $6^4$ count. Different words or pairs stay distinct because each path has a unique lift given its start.

For $m\ge8$, split $B^m$ after four transitions at each end. The column norm equals the row norm for the reversed edge $\bar f$ by path reversal. This gives

$$
(B^m)_{ff}\le \sqrt{D_4(f)D_4(\bar f)}\,5^{m-8}.
$$

At $6^4$ the two types are each invariant under reversal. At any selected link the six outgoing edges therefore cost at most $7110\cdot5^{m-8}$ together. The same bound holds for the six prescribed directed plaquettes at any unselected link, with the same type multiplicities. Only even lengths occur. Using the two rooted-word bounds above gives $S_s\le S$, $S_u\le2S$, where

$$
S=2\left(4x^4+170x^6+\frac{7110x^8}{1-25x^2}\right)
=\frac{4550823}{280000000}<\frac1{60}.
$$

## From walks to the physical edge sum

**PROVED.** Let $E_s,E_u$ denote the numbers of distinct selected and unselected physical links in a support. A plaquette has two of each. A nonzero fixed-colour integral has at least two **distinct plaquettes** on every used link, since a lone nontrivial irreducible matrix integrates to zero. Consequently $E_s\le F$ and $E_u\le F$, even when the plaquette colours are large. Charging each link once gives

$$
\frac{\beta}{4}\, e^{2c+3S}<x.
$$

Indeed $2c=4/125$, $3S<1/20$, and $x(1-4/125-1/20)=1377/10000>11/80$. Use $e^t\le1/(1-t)$.

Here is the counting argument that charges distinct links once. The physical image of a projected walk consists of its plaquettes and all their sides. Consecutive plaquettes share a selected link. Thus a multiset contributing to (1) on a connected support has connected union under physical link sharing, including meetings on unselected links. Put $w(\ell)=4x^{|\ell|}$. Plant one walk through $e_0$ with weight $w(\ell_0)$ and queue its physical links. Pop the least unprocessed link. Reveal a multiset of walks there which contain no previously processed link. Give the choice of new multiplicities $j_\ell$ the weight

$$
\exp(-s_e)\prod_{\ell}\frac{w(\ell)^{j_\ell}}{j_\ell!},
\qquad s_e=S\text{ on a selected link},\qquad s_e=2S\text{ otherwise}.
$$

Queue their physical links and process each link only once. At each pop the sum of choice weights is at most one by the exponential series and the root bounds. This argument can first use a finite length cutoff. There are finitely many physical links, so induction bounds the mass of all terminal records by the planted mass. The same $s_e$ work at every cutoff, so monotone convergence gives the untruncated bound.

For an admissible multiset choose any fixed deterministic plant through $e_0$. Reveal every other copy at the first processed link of its image. Connectivity ensures they are all found. Distinct target multisets give distinct records. Every record so obtained has weight at least

$$
\exp(-S E_s-2S E_u)\prod_\ell \frac{w(\ell)^{h_\ell}}{h_\ell!}.
$$

In fact the plant replaces $h_{\ell_0}!$ by $(h_{\ell_0}-1)!$. This weight dominates (1) times $e^{c(E_s+E_u)}$, since $E_s,E_u\le F\le K$ and $(\beta/4)e^{2c+3S}<x$. These incidence inequalities are used only for the target multiset. Other terminal records can have private links.

Two terminal records can be subtracted explicitly. Plant either four-cycle at $e_0$ and make no further discoveries. Each consists of the four lattice squares in a flat $2\times2$ patch about an endpoint of $e_0$. Its four selected links are internal and its eight boundary links are unselected and private. Its sole colouring has zero Haar integral. The two empty-continuation records have weight $4x^4 e^{-20S}$ each and cannot represent an admissible multiset. They are present at every cutoff at least four. The planted mass is at most $S$, so, uniformly in $e_0$,

$$
\sum_{\Gamma:\ e_0\in E(\Gamma)} |\phi_\beta(\Gamma)| e^{(a+b)|E(\Gamma)|}
\le S-8x^4e^{-20S}
<\frac1{60}-8(3/20)^4(1-20/60)
=\frac{419}{30000}<\frac3{200}.
$$

We used $e^{-t}\ge1-t$. The absolute value on the left includes the full sum over colours on $\Gamma$. The proof bounds the sum of their absolute contributions, after Haar contraction. A colouring with both embedded and high-excess resolutions enters once with all its contractions. The total bound $419/30000$ is already below row 2111's restricted allowance $1452/100000$. Adding that earlier estimate to the new one would count overlapping contributions twice.

## Verification and scope

The written proof obtains its finite counts by two Laurent-polynomial multiplications and the displayed ordered-pair count. [Falsifier diagnostics](../ym4d-sfsheet-repair/check.py) reproduce the Haar values and the rational bounds for both prescribed colourings. [Walk diagnostics](../ym4d-sfsheet-repair/walks.py) build neighbours directly from plaquette boundaries and independently count directed walks on the six-torus. The scripts also verify every displayed coefficient of the two- and three-step polynomials and the sparse-fundamental-sector arithmetic. Both passed using integers and rational numbers.

[Repair.lean](../ym4d-sfsheet-repair/Repair.lean) supplies five optional finite statements for the lead to replay with Lean 4.36.0. They cover the two-step multiplicities, the three-step squared counts by axis, the two falsifier comparisons, the cyclic-word arithmetic, and the final price and budget comparisons. The intended trusted base is Lean's kernel with `Init` and ordinary `decide`. Each theorem has a `#print axioms` command. Local kernel replay was unavailable because the Lean executable was absent. The Laurent-polynomial identities, projector argument and rooted sum are proved in the text.

This is a research result for the finite-volume Wilson character-polymer inequality. The comparison yardstick supplied by rows 2016/2017 is $123/250$ on the wide family and $1/2$ when two planar periods are at least fourteen. The weak endpoint remains existential. The Clay continuum mass gap and a gap lemma inside the band remain open here. This row grants no audit status.

RESULT: PROVED in the written argument at $\beta=11/20$ on every even rectangular four-torus with all periods at least six, with $a=3/200$, $b=1/1000$ and full rooted KP sum below $419/30000$. Both prescribed doubled tests pass. No kill kind applies.
