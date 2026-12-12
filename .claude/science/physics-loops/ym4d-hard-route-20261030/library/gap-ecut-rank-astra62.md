# Repo search

Row 2097. Author's research text at `d316cbb11`. The target-specific prior file was absent. I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`), and `pr/10141` (`c73ad7b177d9`). Terms included electric component or support, whole-component erasure, the rank cutoff, branch recoupling, Schur orthogonality, spin-network ladders, singlet pairings, nonbacktracking loop soups and four-colour plaquettes. Queries specific to the rank cutoff, branch-vertex ladders, singlet-projector pairings and plaquette colours returned no matching estimate. The broad queries were capped.

- **CITED.** `docs/SIGNED_FOREST_FIXED_ORDER_REMAINDERS_AND_RESTRICTED_LOOP_SUMS_BOUNDED_THEOREM_NOTE_2026-09-15.md` 1544–1557 gives $|\langle j,u_e\rangle|\le C_f\min(am,a^2m^2)$ for a conserved *integer* electric component of $\ell^1$ mass $m$. The cubic-cut Wilson insertion has SU(2) representation labels. The closed-walk search also found the four-step split into simple paths and squares in `docs/work_history/repo/review_feedback/pr8047-eighth-diagonal-evidence/originals/native-eighth-global-reduction-root/pr8047-originals-native-eighth-global-reduction-root-CONTRACT.md` 3–5. It counts length-four walks in an ice background.
- **CITED.** `archive/notes/docs/THETA_SECTOR_LEVEL_LOOP_INSERTIONS_CLOSED_SURFACE_BOUNDED_THEOREM_NOTE_2026-07-02.md` 74–90 restricts a closed-surface channel to $j_2\in\frac12\otimes j_1$ and keeps an intertwiner for generic link arguments. `docs/BRIDGE_GAP_HK_THERMODYNAMIC_STRETCH_NOTE_2026-05-06.md` 100–105 gives a Wigner–Racah sum for an SU(3) heat-kernel plaquette insertion. `docs/GAUGE_VACUUM_PLAQUETTE_WINDOW_INTERTWINER_BASIS_DISPLACEMENT_BOUNDED_NOTE_2026-06-12.md` 81–96 gives pairing Gram entries $9,9,3$ in its three-colour space. The rank-aware spin-foam entry in `.claude/science/physics-loops/gauge-plaquette-spatial-env-character-20260710/ROUTE_PORTFOLIO.md` is deferred. These supply no marked component estimate.
- **CITED.** Row 867, `library/gap-sep-opus.md`, Lemma QS and Corollary QS-2, evaluates a link average at the length of its staple sum. Its product bound with $r_k(5\beta)^4$ assumes separation between the selected edges' endpoints. I use the single-link integral on each half of the cut. Row 2096, `library/gap-newmech-astra62.md` (1)–(5), gives the component projector, the erasure inequality and the low-rank charge below $761/1000$. It labels the remaining $239/1000$ bound GUESSED. The registry and `library/prior/repo-search-2026-11-08.md` yielded no other owner of that estimate. FINISH assigns decay between cuts to row 2098.
- **CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex, give the half-trace action in `YM4_sketch_500.tex` 32530–32538. Their outline leaves the mass-gap estimate separate at 32487–32490, indexed in `library/sa-index/chunk-30.md` and `library/sa-index/obligations.md`. Their account at the supplied revision `31a47c543775` excludes a mass gap from its asserted result in `theorem_0_complete_account_raw_I.tex` 2705–2710. The index search for electric components, spin networks, Schur orthogonality and recoupling found no matching row. Balaban's work on regular critical backgrounds is cited through `library/lit-balaban.md`. The cut proof below uses the bare Wilson measure.

## Falsifier criteria fixed before computation

**Domain.** Let $X_n=[0,n]^3\cap\mathbb Z^3$, with nearest-neighbour edges. Use the middle cut of $X_n\times[0,2h+1]$ with free Wilson boundary, integers $n\ge1,h\ge0$, and $\beta=4/5$ on every plaquette. For a connected edge set $H$ write $m=|E(H)|$ and $g=m-|V(H)|+1$. The edge boundary consists of all edges outside $H$ incident to its vertices. In $Z_+(H)$ the edges of $H$ have positive labels and the boundary has label zero. In $Z_0(H)$ both have label zero. The rest of the cut keeps its full Wilson convolution. The size mark is $z=101/100$.

Count every connected support through the root with $10000(g-1)>m$ and a singlet at each vertex. Start with the planar two-square ladder and the spatial cube with two sites per side. Use exact Schur projections at the vertices. Keep all positive spins, with an explicit upper bound on the tail if the enumeration cuts it off. A certified upper bound at most $239/1000$ passes that finite test. A lower bound on the actual Wilson ratio sum strictly above $239/1000$ refutes the claim. An upper bound above budget is inconclusive. Test inequivalent root edges or give a bound for every root. Then test the branch estimate on ladders of unbounded length against the marked decay of row 2096.

## The one-step Wilson tests

**ARGUED.** The rational enumeration in `ym4d-ecut-rank/finite_cut.py` gives these outward-rounded intervals for the actual marked sum at $h=0$. Every root of the planar ladder belongs to its sole high-rank support. The cube is edge-transitive.

| Spatial graph | Lower bound | Upper bound |
| --- | ---: | ---: |
| Two squares sharing an edge | 0.000000026070879 | 0.000000026070880 |
| Two sites in each of three directions | 0.000000008433047 | 0.000000584945494 |

Both pass. These are one-step tests. The finite-box decision also has the hand bound below. The narrower intervals use rational Python enumeration and have no kernel certificate.

**PROVED (weights used in the test).** Write $d_p=p+1$ and $r_p=I_{p+1}(\beta)/I_1(\beta)$. Use normalized $w=\sum_{p\ge0} d_p r_p\chi_p$. On the two squares, each of the three outer edges of the first square forces its face label $p$. The second square forces $q$ on its other three edges. Haar projection on the common edge extracts one summand $V_c$ in $V_p\otimes V_q^*$. Its squared fraction in the product of face traces is $d_c/(d_p d_q)$. Indeed, integrate the two independent outer path holonomies. Schur orthogonality gives the normalized Hilbert-Schmidt trace of that projector. The allowed $c$ run from $|p-q|$ to $p+q$ in steps of two. This follows by multiplying the diagonal characters $t^p+t^{p-2}+\cdots+t^{-p}$ and its $q$ analogue and grouping the terms into such strings. Keeping $p,q,c>0$ gives the exact ladder sum
$$
 z^7\sum_{p,q\ge1} d_p d_q r_p^5r_q^5
        \sum_{c>0:\,V_c\subset V_p\otimes V_q^*} d_c r_c .
$$
Here the normalized magnetic vacuum is one. The program keeps $p,q\le7$ and bounds the rest with $r_p\le5^{-p}$.

For the cube, every connected support of minimum degree two and rank at least two has at least six vertices and seven edges. On five vertices the only possible bipartition with at least six edges would require two vertices with three common neighbours. Two distinct cube vertices have at most two. The vertices outside the support therefore carry a forest, where a nonzero invariant label is impossible. All denominators are $(\int M)^2$, with $M$ the product of the six magnetic face densities. Different complete edge-label sectors are orthogonal.

First replace each face by $1+2r_1\chi_1$ to get $M_1$. For a selected set of fundamental faces the edges separating unequal face labels have electric label 1. An edge between two selected faces has label 0 or 2. On its space of two-by-two matrices use the Hilbert-Schmidt basis $I/\sqrt2,\sigma_1/\sqrt2,\sigma_2/\sqrt2,\sigma_3/\sqrt2$. Between unlike faces use the two matrix units from dimension one to two, or their adjoints. For fixed electric labels, the squared norm of the product of the selected face traces is the product of vertex factors divided by $\prod_e d_{k_e}$. To see this, expand each edge action on the matrices from one face space to the other. Its coefficient in each electric block is a matrix entry of $V_{k_e}$. At each end of the edge the three face contractions form $\operatorname{tr}(E_a E_b E_c)$ in cyclic order. Integrating the two copies of an edge identifies their indices at each end and gives $1/d_{k_e}$. Thus each vertex factor is $\sum_{a,b,c}|\operatorname{tr}(E_aE_bE_c)|^2$.

With zero or one selected incident face this factor is 1 or 2. With two it is $d_k$ on the shared edge, by the unit Hilbert-Schmidt norms. With three it is $1/2,0,3/2,3$ for zero, one, two or three triplets, by the traces of products of Pauli matrices. The parity boundary determines a face selection up to its complement since the dual cube graph is connected. A high-rank admissible sector has a trivalent vertex, hence at least one nonzero even label. In the truncation this is a triplet. Its two selected faces rule out the complement. Thus no amplitudes of distinct selections need to be combined in the high-rank sum. Enumeration gives 109 rooted high-rank supports and 531 nonzero truncated sectors. The marked squared norm before vacuum normalization is between $0.000000183542228$ and $0.000000183542229$.

For the tail, sphere sewing as in row 2096 gives $Z(a)=\sum_{k\ge0}d_k^2(a_k/d_k)^6$ for six identical central faces $a=\sum_k a_k\chi_k$. Thus $\int M=Z(w)\ge1$ and $\|M-M_1\|_2^2=Z(w^2)+Z(w_1^2)-2Z(ww_1)$, where $w_1=1+2r_1\chi_1$. An occupied trivalent vertex forces at least one positive even label. The marked multiplier on the tested sectors is therefore at most $(zr_1)^6zr_2$. The triangle inequality in the weighted norm gives the cube interval above. The program uses positive Bessel series with a geometric bound from the first omitted term. It includes every electric label in the error.

**PROVED (finite decision by hand).** On the cube, $\int M\ge1$ and $\|M\|_2^2\le\|M\|_\infty\int M$. Jensen gives $\int \exp(\beta\chi_1/2)\ge1$. Hence $\|M\|_\infty\le \exp(24/5)<3^5$, since $\exp(1)<3$ by the factorial series. The high-rank sum is at most $3^5(1/5)^6(3/100)<239/1000$, using row 2096's $zr_1<1/5$, $zr_2<3/100$. The two-face ladder obeys the same bound since the magnetic vacuum is one and its supremum is smaller. These tests do not use a floating-point decision.

## Uniform cut estimate

**PROVED (link averages in the two halves).** Fix a component $H$ and its positive labels $k_e$. Set the incident boundary edges to spin zero as in row 2096. Use $Z_0(H)$ as the normalizer and keep the positive Wilson integrand on all edges outside the cut insertion. The kernel on $H$ is the product of fixed-spin link kernels, averaged over one copy of the vertex gauges. This is the gauge projection used before (2) in row 2096. Each link contributes $d_k r_k(\beta)$ times a trace. Its dependence on the link of either half is linear in the matrix entries of $V_k$ or its dual.

With either orientation convention the fixed-label ratio equals
$$
 \left(\prod_{e\in H}d_{k_e}r_{k_e}(\beta)\right)
 \mathbb E_0\int\prod_{e=(a,b)\in H}
   \chi_{k_e}(g_a U_e g_b^{-1}V_e^{-1})\prod_{a\in V(H)}dg_a .
$$
Here $U,V$ are the two outer spatial slices and $\mathbb E_0$ uses the positive measure just described. Inserting the $g$ average preserves the integral by half-box gauge invariance. The zero boundary disconnects these gauges from every exterior cut kernel. The vacuum term ensures $Z_0(H)>0$. This formula fixes the dimension factor and the single vertex average used below.

Colour the positive spatial edge $(x,x+e_i)$ with a pair of bits. Write the four bit pairs as $0,1,2,3$ with bitwise addition $\oplus$. Put $b_1=0,b_2=1,b_3=2$ and $a_{12}=2,a_{13}=3,a_{23}=1$, with $a_{ij}=a_{ji}$. Set
$$
 c_i(x)=b_i\oplus\bigoplus_{j\ne i}(x_j\bmod 2)a_{ij}.
$$
On an $ij$ face the opposite colours differ by $a_{ij}$. The colours at the lower corner differ by either $b_i\oplus b_j$ or $(b_i\oplus b_j)\oplus a_{ij}$, since $a_{ik}\oplus a_{jk}=a_{ij}$ for the third direction $k$. Neither difference belongs to $\{0,a_{ij}\}$. Thus all four colours occur on each face.

Let $A_k=\sup_{0\le y\le4} r_k(y)$. In either half, condition on all links except those of a chosen colour in $H$ on the cut slice. Keep the inner time layers in this conditioning. No spatial plaquette contains two chosen links. Each temporal plaquette in that half contains at most one link on that slice. The chosen links are conditionally independent in the positive denominator measure, also between halves. Each has density proportional to $\exp(\beta\,\operatorname{Re}(U B))$ in unit-quaternion notation. The staple $B$ is a sum of at most four spatial terms and one temporal term. Schur integration replaces the edge matrix by the matrix of a unitary link times $r_k(\beta|B|)$, including for dual orientation. At $B=0$ the nontrivial matrix average is zero. This is the single-link calculation of row 867, Lemma QS, applied before bounding the component kernel. Integration on one colour in both halves gains $\prod_{e\text{ chosen}} A_{k_e}^2$. Choose the best of the four colours for this label assignment. Its gain is bounded above by the geometric mean, $\prod_{e\in H} A_{k_e}^{1/2}$. The remaining argument permits arbitrary unitary values on both copies of every edge.

**PROVED (exact vertex projector).** Realize $V_k$ as the symmetric $k$th tensor power of the fundamental $V=\mathbb C^2$. Identify $V^*$ with $V$ using the unitary antisymmetric matrix $\epsilon$, with $\epsilon_{12}=1$. A vertex with an odd number of incident strands has zero Haar average by the centre. With $2s$ incident strands its Haar projector on the full tensor power is
$$
 \frac1{(s+1)!}\sum_P |\epsilon_P\rangle\langle\epsilon_P| ,
 \qquad \epsilon_P=\bigotimes_{\{i,j\}\in P,\ i<j} (|0_i1_j\rangle-|1_i0_j\rangle).
$$
Here $P$ ranges over pairings of strand positions, and each two-index tensor has squared norm two. To verify the identity, write a fundamental matrix as a linear function of a uniform real unit quaternion. The even coordinate moment of the unit three-sphere is the sum of products of paired Kronecker deltas divided by $4\cdot6\cdots(2s+2)$. Indeed four independent standard normal coordinates have the paired moment by differentiation of $\exp(|t|^2/2)$, and radial integration gives the stated even radial moment. In the fundamental matrix $\left(\begin{smallmatrix}a+ib&c+id\\-c+id&a-ib\end{smallmatrix}\right)$, contraction of the four real coefficient matrices in two entries gives $2\epsilon_{ik}\epsilon_{jl}$ for entries $ij,kl$. This yields the displayed projector, with no sign choice in an outer product. The symmetric power has weights $k,k-2,\ldots,-k$ on the diagonal subgroup. The raising and lowering matrices connect adjacent monomials of degree $k$, giving the spin $k/2$ irrep with $d_k=k+1$.

Sandwich this projector between symmetrizers on every incident edge block in both copies. A pair from one edge is annihilated by its symmetrizer, by antisymmetry. Keep only the other pairings. For each edge and each half, the symmetrizers at the two ends commute through its tensor power and give one symmetrizer. Expand it as the uniform average over permutations of the $k$ strands. With pairings and permutations fixed, a half contracts into closed strands. Each gives the trace of a product of unitary two-dimensional matrices, including the duality matrices, so its absolute value is at most two. No strand can traverse an edge and immediately return along it, also across the closure of the walk.

If $L$ is the number of closed strands, the product of the two half bounds for the same vertex pairings is at most $(\mathbb E_{\pi}2^L)^2\le\mathbb E_\pi4^L$. Both halves have the same permutation count. In the sum over all surviving vertex pairings, relabel the strands at one end of each edge by its permutation. This bijection absorbs all the permutations. Thus at fixed spins the remaining color sum is bounded by $\sum_P4^{L(P)}/\prod_v(s_v+1)!$, with identity edge matchings. This keeps the exact joint Haar coefficients at the branch vertices.

**PROVED (pass to connected families of closed walks).** A pairing now specifies a multiset of unoriented cyclically nonbacktracking walks. Conversely, for a fixed multiset let $k_e$ count its uses of $e$ and $h_\ell$ count copies of a walk shape $\ell$ (modulo reversal and rotation). Assign the $k_e$ distinguishable strands bijectively to the traversals at $e$. This produces every pairing in the multiset. Permuting identical walk copies leaves the pairing fixed and acts freely on these assignments. Hence there are at most $\prod_e k_e!/\prod_\ell h_\ell!$ pairings. No assumption on simplicity of a walk or on trivalence of the support enters this count.

Write $K=\sum_e k_e=\sum_v s_v$. For $s\ge1$, $2^s/(s+1)!\le(2/3)^{s-1}$ by successive ratios. A family with connected union and $L$ walks has $\sum_{v\in H}(s_v-1)=K-|V(H)|\ge L-1$. Order the walks so each after the first meets an earlier one. Each new walk of length $j$ adds at most $j-1$ vertices. The total marked charge through a fixed edge is consequently bounded by the sum over these connected multisets through one fixed endpoint, with weight at most
$$
 \frac{(2/3)^{L-1}}{\prod_\ell h_\ell!}\,4^L
 \prod_{e\in H}\frac{z\,d_{k_e}k_e!}{2^{k_e}}\,
                r_{k_e}(4/5)\sqrt{A_{k_e}} .
$$
All preceding bounds apply to the actual insertion divided by its own $Z_0(H)$. The positive normalizer has disappeared separately for each $H$. The sums can first be made with finite spin and size cutoffs in the upper bounds and then increased by monotonicity.

**PROVED (price per strand).** Each edge factor in the last product is at most $u^{k_e}$ for $u=4/25$. Here are the constants. At argument $y$, let $R_j=I_j/I_{j-1}$. The positive Bessel series and its adjacent-order recurrence give $R_j\le y/(2j)$ and $R_j=y/(2j+yR_{j+1})$. Each $R_j$ increases with $y$. In fact, for $j\ge2$, integrate $\exp(yt)(1-t^2)^{j-3/2}$ from $-1$ to $1$. Expanding the exponential and integrating even powers gives a constant times $y^{1-j}I_{j-1}(y)$, since consecutive even moments have ratio $(2a+1)/(2a+2j)$ at powers $2a,2a+2$. Its logarithmic derivative is $R_j$ by the series, and its second logarithmic derivative is a variance.

At $y=4$, $R_6\le1/3$ gives successively $R_5\ge6/17$, $R_4\le17/40$, $R_3\ge40/77$, $R_2\le77/117<33/50$. Also $R_5\le2/5$ gives $R_4\ge5/12$ and $R_3\le12/23$. Thus $A_1<33/50$. The product of the bounds for $R_2,R_3$ is below $(3/5)^2$, and every later ratio is at most $1/2$. Hence $A_k\le(3/5)^k$ for $k\ge2$. At argument $4/5$, row 2096 gives $r_1<38/195$. For $k=1$ the required bound is
$$
 (101/100)(38/195)\sqrt{33/50}<4/25 .
$$
For $k\ge2$ the ratio bound gives $d_k k! r_k(4/5)\le(2/5)^k$. Since $z\le z^{k/2}$, the bound follows from $\sqrt{101/100}\sqrt{3/5}/5<4/25$. Both comparisons follow on squaring.

**PROVED (return count on the cubic lattice).** Let $x=9/50$ and let $\ell$ range over unoriented, cyclically nonbacktracking closed walks up to rotation. With $v$ a fixed site, put
$$
 S(x)=\sum_{\ell\ni v}4x^{|\ell|}.
$$
A walk through $v$ has at least two different rooted words there. Their first edges at a chosen visit are different by nonbacktracking across the visit. Each word identifies its walk shape. It follows that $S(x)\le2\sum_{m\ {\rm even},\,m\ge4}N_m(0)x^m$, where $N_m(y)$ counts ordinary nonbacktracking walks from $0$ to $y$ on $\mathbb Z^3$. The infinite lattice bounds every free box.

The following short arithmetic certificate includes the infinite tail. Let $A$ be nearest-neighbour adjacency. Then $N_j(y)=[P_j(A)]_{0y}$ with $P_0=1$, $P_1=t$, $P_2=t^2-6$ and $P_{j+1}=tP_j-5P_{j-1}$ for $j\ge2$. Appending one step forces subtraction of the immediate reversals. There are five choices of the reversed extension after a nonempty prefix, and six after the empty one. The unrestricted moments $\nu_{2a}=[A^{2a}]_{00}$ are
$$
 \nu_{2a}=\sum_{i=0}^a {2a\choose2i}{2i\choose i}{2a-2i\choose a-i}^{2}.
$$
Choose the first-axis steps and their signs. On the other two axes the sum and the difference of the coordinates take independent steps of sign $\pm1$. For $a=0,\dots,5$ this gives $1,6,90,1860,44730,1172556$. Substitution in the polynomials gives $N_2(0),N_4(0),N_6(0),N_8(0),N_{10}(0)=0,24,360,6120,114576$. Also $P_5=t^5-21t^3+85t$, so
$$
 B=\sum_y N_5(y)^2
   =\nu_{10}-42\nu_8+611\nu_6-3570\nu_4+7225\nu_2
   =152406 .
$$
For $m\ge12$, fix the word of the middle $m-10$ steps, with displacement $a$. Removing the restrictions at its two joins gives at most $\sum_y N_5(y)N_5(-y-a)\le B$ completions by Cauchy-Schwarz. There are $6\cdot5^{m-11}$ middle words. The four terms through length ten are bounded above respectively by $51,25,14,9$ divided by $1000$. The remaining even lengths have total at most
$$
 \frac{12}{5}B x^{10}\frac{(5x)^2}{1-(5x)^2}
 =\frac{12}{5}\,152406\,(9/50)^{10}\frac{81}{19}<56/1000 .
$$
These five bounds give $S(x)<31/200<1/6$.

**PROVED (sum over geometries).** Let $\alpha=2/3$. Give a walk of length $j$ bare weight $4u^j$. The connected family sum has one factor $\alpha$ per walk after the first and the factorials for equal copies derived above. Bound it by trees as follows. Order $L$ copies and divide by $L!$. Choose a first walk through the specified endpoint and sum over rooted spanning trees of the intersection graph. A connected family admits at least one such choice. Use root index 1 and the remaining denominator $(L-1)!$ by symmetry. Each child must meet its parent at some vertex.

For a fixed root shape $\ell$, the sum of rooted trees of depth at most $d$ with this root has weight $T_d(\ell)$. It includes the bare weight of the root. At depth zero $T_0(\ell)=4u^{|\ell|}$. At the next depth, partition the other ordered indices among the subtrees of the children. Their multinomial coefficient cancels their label factorials, leaving $1/q!$ for $q$ unordered children. Summing $q$ gives
$$
 T_{d+1}(\ell)=4u^{|\ell|}
   \exp\!\left(\alpha\sum_{\ell':\,V(\ell')\cap V(\ell)\ne\varnothing}T_d(\ell')\right).
$$
One can start with finitely many allowed shapes and then increase that set. If $T_d(\ell')\le4x^{|\ell'|}$, the sum inside the parentheses before multiplication by $\alpha$ is at most $|\ell| S(x)$. Since $\alpha S(x)<1/9$ and $\exp(1/9)<9/8$ by the geometric series, $u\exp(\alpha S(x))< (4/25)(9/8)=x$. Induction gives $T_d(\ell)\le4x^{|\ell|}$. Increase the depth and sum over root shapes through the fixed endpoint. Positivity gives a total below $31/200$. In particular, for every $n\ge1$, $h\ge0$ and root edge $e$,
$$
 \sum_{\substack{H\ni e\ {\rm connected}\\10000(g-1)>m}}
       z^m\,Z_+(H)/Z_0(H) < 31/200 < 239/1000 .
$$
The uniform walk sum also includes the low-rank components. Thus the same $31/200$ bounds the full left side of (E). Using only the requested high-rank result with row 2096 would give $761/1000+31/200=916/1000$.

**PROVED (ladder kill test).** On a fixed two-rail ladder, also when embedded in a larger box, count only walks in the ladder. Its maximum degree is three. At $x_L=9/40$ the root walk sum is at most $3(2x_L)^4/(1-(2x_L)^2)<1/6$. This counts at most $3\cdot2^{j-1}$ rooted words at each even length $j\ge4$ and uses both orientations as above. Add a further factor $5/4$ per occupied edge. It is at most that factor per strand. Now $(5/4)u\,(9/8)=x_L$, so the same tree sum applies. The original marked charge of components of size at least $m$ confined to this ladder is at most $(4/5)^m/6$, uniformly in its length. The two half-box link averages bound the price per strand. The vertex coefficient $2^s/(s+1)!$ supplies a factor at most $2/3$ per extra meeting.

For the full $2\times2\times k$ tube use the infinite prism $C_4\times\mathbb Z$. It has degree four. Each site lies on five squares, hence $N_4(0)=10$. In two nonbacktracking steps, the opposite site of the transverse square is reached twice, two longitudinal sites once each, and four mixed sites twice each. Thus $\sum_y N_2(y)^2=22$. Split off two steps at each end for lengths at least six. The same Cauchy-Schwarz bound gives, at $x_P=11/50$,
$$
 S_P(x_P)\le20x_P^4+\frac{8}{3}\,22\,x_P^4
                      \frac{(3x_P)^2}{1-(3x_P)^2}<1/6 .
$$
An extra $6/5$ per occupied edge works since $(6/5)u(9/8)=27/125<11/50$. The original marked charge of components of size at least $m$ confined to the tube is at most $(5/6)^m/6$ for every length $k$. Row 2096 gives $r_1>19/100$, so $4/5<5/6<\rho=5zr_1$. Both ladder bounds decay faster than $\rho^m$.

## Verification and scope

`ym4d-ecut-rank/results.txt` records the two exact Python runs. Both finished in under a second with one BLAS thread. `ym4d-ecut-rank/finite_cut.py` also checks the sum of squared electric projections separately for each of the 64 magnetic face selections. An independent face sewing gives one for every proper selection and $1+1/81$ for all six faces, since $\chi_1^2=1+\chi_2$. `ym4d-ecut-rank/check_counts.py` counts walks by endpoint and last direction. It reproduces the five even return counts and $B=152406$ without the polynomial recurrence. It also checks all 24 parity faces of the colouring and scaled idempotence of the two-, four- and six-strand pairing sums.

`ym4d-ecut-rank/CutBounds.lean` is an Init-only arithmetic replay for Lean 4.36.0. It states the moment and return evaluations and the positive-denominator margins, including the prism bound. The intended trusted base is the ordinary Lean kernel with `decide`. A local Lean executable was unavailable. Kernel replay and independent review are pending. The written proof uses the finite moment identities and inequalities displayed above. The tighter Python intervals are diagnostics.

**CITED (Clay yardstick).** Rows 2016/2017 and `library/gap-crux-carbon3-check-a-astra62.md`, “Meaning of the band”, place the strong endpoint at $123/250$ on the wide family. The weak endpoint is existential. The result here controls the spatial size of an electric component on a single reflection cut at a fixed bare coupling. A mass-gap conclusion still requires control across time cuts and the stated limits. This research text grants no status.

RESULT: PROVED by the written argument. At $\beta=4/5$ the high-rank marked sum is below $31/200$, uniformly in $n,h,e$. This meets the $239/1000$ budget and completes (E) on the stated free boxes. The Clay mass gap remains open.
