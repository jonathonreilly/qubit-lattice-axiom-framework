# Repo search

Row 2178, research at `7e22b5e46`. The row-specific prior note is absent. The lead's five-ref search, reported in rows 2165 and 2174, found no marked-block price at this coupling. The November 8 digest concerns earlier RG obligations. I checked the nearby hits. Main (`8b11ae2bb95e`) gives a small-activity pinned KP criterion in the September 7 Wilson spatial-loop note, lines 64–73, and a fixed-size tile-walk estimate in `research/ym4d/library/out-pi.md`, lines 326–336. On PR 10133, `MASS_GAP_CW_CROSSOVER_ATTACK.md`, lines 209–229, has the Wilson Bessel ratio and an open counting assumption. `CODEX_REVIEW_STEP.md`, lines 134–139, and `RTARGET.md`, lines 716–725, concern Hessian resolvents. The open registry has no competing owner for E-85. Claude Fable 5.2 posed E-85 in row 2176. Rows 2172–2175 supply finite walk data and the current endpoint.

**Endpoint obtained.** Full rooted KP holds through \(|\beta|=808825368/10^9\) for the majorant, signs, gauges and periods specified below. At \(x=21/100\) the block-tail argument also prices all blocks with at most one excess selected visit per 4096 strands, and a second sector with many walks or repeated visits. E-85 for the complementary sector remains open.

## Target and falsifier fixed before running

Seek full rooted KP for row 2165's fully integrated Wilson majorant on the even rectangular four-tori of minimum period 26, for arbitrary plaquette signs and real coupling through 17/20. An alternative success is a certified endpoint above 800053/1000000 with the same roots, weights and consumers. The intermediate target E-85 prices minimal zero-mark multisets at strand weight 21/100.

1. Test a local way to retain parity inside a long walk. At fixed ends of short nonbacktracking pieces, allow an oracle to prescribe the exact mark of **each** piece. Use the largest remaining mark bin at each endpoint and sum over endpoints. This is an optimistic test for obtaining enough contraction from those pieces. At 21/100 the required weighted continuation rate is below 100/21. If even the optimistic row mass has rate at least 100/21 at the tested depth, that depth alone is insufficient. If it is smaller, price the information needed to prescribe the pieces' marks. A passing local test grants no bound for a whole zero-mark block.
2. Test a second route using the **whole physical mark across both open ends**, with the collision bound allowed to depend on the length being priced. Preserve the finite tables of row 2174 wherever they are stronger. For a proposed positive endpoint require convergence of the block series, a planted price strictly below the available charge, and a tilted Bessel weight strictly below the trial fugacity. A failure of the old scalar pole at 17/20 applies only to a price still using that pole.
3. Certify the best successful construction in `ym4d-e85/`, or identify the first failing inequality, its value and its kill kind. Only kernel-checked finite inputs enter any claimed proof.

The local mark test used the two directed arc classes of row 2174 and the exact physical links as mark bits in the walk generator. The maximum row sums over the two seeds at depths 2, 3, 4, 5, 6 were respectively 25, 121, 451, 1439.867 and 3967 (rounded). The corresponding rates at depths four and six are 4.6084 and 3.9788, rounded up. This is a floating-point GUIDE. It gives the individual pieces their marks for free. Switching between two paths to the same endpoint can change the next piece's required mark, so multiplying these row sums would leave an unproved independence assumption.

Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the conditional KP tree and logarithm implications in outline lines 1271–1284 and 1302–1318, the Bessel coefficient and ratio in 2206–2239, and the tree Haar identity in 7660–7681. CA-I 22645–22664 assumes bounds for the RG activities. I used the outline index and its obligations and the CA-I index at revision `31a47c543775`. The finite-coupling walk geometry comes from Carbon and Neon and the cited hard-route rows. No Balaban numerical bound enters here.

The second test tracks ordinary spatial returns and marked returns to distinct quotient states. A mark reduced to the 32 complementary link residues modulo the two-site cell remains well defined after winding around **any** allowed period. Spatial closure on the lift can be priced separately from winding. This permits a collision split deeper than half the shortest period.

## The long nonbacktracking kernel

Use the two-colour graph and physical marks of rows 2159/2165. A walk transition chooses one of five exits after an incoming arc. The charge of \(s\ge1\) visits to a selected link is \(g(s)=t_0^{s-1}2^s/(s+1)!\). In particular \(g(1)=1\), and \(g(i+j)\le\rho g(i)g(j)\) for \(i,j\ge1\), with \(\rho=2t_0/3\). Take \(t_0=1+\beta_0^2/24\) for the coupling interval under test. The global \(25/24\) version will also be used in the separate E-85 estimate.

For the middle of a word take \(\rho_*=687/1000\), an upper bound for \(\rho\) through \(17/20\). Consider uniform nonbacktracking continuations from any directed state. At a selected junction release an event that succeeds if the **first** subsequent return to that vertex occurs within ten transitions. Its conditional probability is at least \(p=21/1000\). To see this, count all expected returns by time ten. Upon the first return, at time at least four, the expected number of additional returns is bounded by the all-first-arcs return sum through six more steps with denominator \(5^\ell\). Dividing by one plus this latter sum gives a lower bound for the probability of a first return. The initial excluded arc has either of the two geometric types. A continuation of length \(\ell\) from a fixed incoming arc has probability \(5^{-\ell}\). Dropping the first-slot restriction in the upper count keeps this denominator. The short certificate checks the resulting integer inequality. The 257-cell fold is faithful for a return through ten steps because an actual same-type displacement is \(2z\), \(\|z\|_1\le5\), and the spatial linear form distinguishes zero on this ball. Each projected step moves at most one in midpoint \(\ell^1\). The physical periods introduce no further short returns. The per-target upper counts for one through nine steps are \(1,2,4,8,36,184,537,2180,8457\), in order.

At time \(i\), after observing its vertex and before releasing a new event there, let \(B_i\) be the sum of the conditional future success probabilities of the outstanding events. For a success \(s\) moves later the old start is one of at most \(\#\{\ell\in\{4,6,8,10\}:\ell>s\}\) previously observed vertices. Drop the first-return condition and the forbidden incoming slot to bound the probability of hitting any one of these by \(u_s/5^s\), where \(u_s\) is the maximum all-first-arcs vertex count on the 257-cell fold. At most one lift of the target is reachable for \(s\le9\), since \(2s<26\). Summing gives \(B_i\le Q=137/100\). This bound uses separate birth times even when several of their vertices coincide.

Let \(I_{i+1}\) count successes at the next junction. It is at most one because the last visit to that vertex before time \(i+1\) is unique. If the present event is released with probability of success \(p_i\), conditional expectation gives
\[
 {\mathbb E}_i(B_{i+1}+I_{i+1})=B_i+p_i .
\]
Set \(C_0=Q+1/(1-\rho_*)\), \(F_i=C_0-B_i\). Since \((1-\rho_*)F_{i+1}\ge1\),
\[
 {\mathbb E}_i[\rho_*^{I_{i+1}}F_{i+1}]
 \le F_i-p_i .
\]
This is at most \(t F_i\) on a release, with \(t=1-p/C_0\), and at most \(F_i\) otherwise. In the \(k\) allocated middle junctions release at the first \((k-10)_+\) of them. Every success lies among these \(k\) junctions, even at the right end. At both endpoints of the experiment the outstanding sum is zero. Distinct successes charge distinct repeated visits, so the normalized visit product is at most \(\rho_*^{\sum I_i}\). Iteration bounds a row sum of the weighted kernel by \(5^k t^{(k-10)_+}\). The parity-cover projection preserves row mass and reversal gives the same column bound. The Schur bound gives this operator norm in the two-ended Cauchy–Schwarz estimate of row 2173. There is no endpoint prefactor. Its even-middle generating function is
\[
 T=\sum_{j=0}^4 w^j+\frac{w^5}{1-wt^2},\qquad w=25x^2 .
\]

## Longer counts, including unequal periods

Use row 2174's 32 selected types per two-site cell, its 192 directed slots, and its complementary-link types. Write \(L(z)=z_1+7z_2+19z_3+43z_4\) in cell coordinates. The three new tables count nonbacktracking **vertex returns**, so relaxing cyclic closure is allowed. The spatial moduli, periods of the label as a function of the cell coordinate, numbers of mark bits, and maximum strand lengths are respectively
\[
 O=(1024,1,0,56),\quad M=(256,2,8,46),\quad C=(128,1,4,46).
\]
For the two marked tables the label of a complementary link is a fixed bit vector indexed by its type and \(L(z)\) modulo its label period. Each step adds the two labels by XOR. The table counts zero in the projected mark. Any label assignment gives this implication for a lifted zero mark. The \(C\) labels also factor through the 32 true link residues under translations by two physical sites on every axis. Write \(\pi\) for that full 32-bit residue parity. A true \(\pi=0\) implies zero in the \(C\) table. This distinction matters when translating a word or changing coordinate axes.

For a character \(\chi\), sign each edge by its mark character and denote the resulting adjacency by \(A_\chi\). The signed vertex generating function \(f\), started at selected type 0 in cell 0, satisfies
\[
 (1-TA_\chi+5T^2)f=(1-T^2)\delta.
\]
Multiplying one more step and deleting immediate reversals subtracts \(6\delta\) at length two and \(5f_{n-2}\) subsequently. Edge reversal preserves its sign. Averaging the resulting root counts over characters gives the count with zero projected mark. The letter \(T\) in this identity is a formal indeterminate.

Each character certificate gives every coefficient through the stated last length, packed with bias \(2^{150}\) in 160-bit digits. The kernel checks the initial value and recurrence together by zero-truncated time shifts in each cell, cyclic spatial shifts, and moving all negative summands across the equality. Its guard bounds each biased digit strictly below \(2^{155}\). Each side of the equation has fewer than 32 such summands, including the bias terms, so equality is digitwise without carries. Each unbiased coefficient has absolute value at most \(6\cdot5^{n-1}\) for \(n>0\) by the walk interpretation. Hence character averaging and the equality of packed root polynomials recover the individual coefficients. Sign orthogonality makes each averaged coefficient integral, and the walk bound places each rebiasing within a single radix digit. The ordinary table is checked by unsigned spatial slices, each referencing its two named predecessors. Python produces proposed witnesses and their printed values. The Lean checks determine which values can be used.

For a lifted closed walk of length \(2i\) the selected midpoint range in any one coordinate has width at most \(i\) because the two trips between extrema have total length at most \(2i\). Including the complementary sides increases width by at most two. Thus for \(i\le23\) reduction onto the physical torus identifies no distinct complementary midpoints of the same direction. In a pair of colliding \(r\)-transition paths to the same **lifted** directed arc, strip the common prefix and suffix as in row 2159. Those pieces cancel in the mark difference even if they crossed a cut. The remaining cyclic core has length \(2j\), \(2\le j<r\). When \(j\le23\), physical mark equality therefore forces exact lifted zero mark on the core. For \(\pi\), equal residue is sufficient at every depth. These true predicates and unmarked closure are invariant under a change of root on a sufficiently large equal-sided reference torus. Apply row 2174's checked symmetries before folding to a computational table. The four A plus two B out-arcs and eight A plus four B through-arcs then give the same capped sum per six slots. Cyclic rooting at a neighbouring vertex preserves the zero predicate. Only the physical predicates enter this symmetry reduction.

Estimate unequal endpoint lifts directly on the physical torus. Row 2169's tilted midpoint walk uses \(25/4\) and positive axis weights \(2,9/10,1,1\). Its positive arc weight has ratio bounded by five, and its tilted continuation row norm is at most eight in each of the eight signed coordinate directions. Thus the six-slot sum for physical winding is at most \(W_i=240\,8^{2i}(4/25)^{26}\) at \(2i\ge26\), and zero below. For unequal endpoint lifts apply opposite tilts to the two paths. Dropping their endpoint constraint costs \(5W_i\), also for the reversed bundle. The required finite tilt inequalities are included in the arithmetic check.

A further subtraction removes words admitted by the vertex recurrence that reverse across their root. Each of the four oriented flat words and the 168 oriented six-step words at a selected node is primitive by girth four. Of the latter, 24 are true cubes with zero mark. These counts also follow from the eight and 336 through-anchor words and the 48 through-anchor cube words in row 2174, by counting all rootings on the homogeneous lift. Every even power has zero physical mark, and a flat word of any power has zero 32-link residue. The table gives a lower count \(L_j(V)\) of disjoint cyclic roots at strand length \(2j\).

| Rooted family | \(O\) | \(M\) | \(C\) |
|---|---:|---:|---:|
| Powers of flats | 4 if \(2\mid j\) | 4 if \(4\mid j\) | 4 if \(2\mid j\) |
| Powers of length-six words | 168 if \(3\mid j\) | 168 if \(6\mid j\), 24 if \(j\equiv3\bmod6\) | same as \(M\) |

All other entries vanish. To any such cyclic word attach a rooted tail of length \(i-j>0\), returning by its reverse after traversing the core. The two forbidden directions at the core are distinct. There are four choices at the core and five for each remaining step. The maximal stripped tail and the cyclic word are recovered from the resulting rooted word. Count over all core vertices of a large homogeneous reference box and divide by its number of selected vertices. This gives
\[
 D_i(V)=4\sum_{j=2}^{i-1}5^{i-j-1}L_j(V)
\]
discardable words at every lifted root. They survive folding as distinct arc-slot sequences and have the required projected mark. Each is noncyclic across its root, also after folding. In particular the subtraction applies to each new table *before* the minimum with earlier cyclic bounds.

Define \(o_i=O[2i]-D_i(O)\), minimized with row 2174's ordinary coefficient through \(i=11\). Take \(z_i=\min(M[2i]-D_i(M),o_i)\), minimized also with its zero-mark coefficient through \(i=10\). Take \(v_i=\min(C[2i]-D_i(C),o_i)\). For any such column \(V\) use the caps
\[
 d_r(V)=6\,5^r+16\sum_{j=2}^{r-1}(r-j)5^{r-j-1}V_j+5W_r,
 \qquad f_i(V)=\min(V_i+W_i,d_i(V)).
\]
The diagonal pair contributes \(6\,5^r\). For a nontrivial cyclic difference core, first and last differing slots leave at most four choices at each end and five at each free common step. Summing the \(r-j\) prefix/suffix splits is row 2159's collision identity in upper-bound form. When a core is rerooted its mark is taken over the core only. This gives \(d_r\) for equality of the two end marks. For a prescribed shift of those marks the two-ended Cauchy–Schwarz inequality uses the **same** norm squares, since translating the backward mark variable is a permutation. This gives \(d_i\) as an alternative upper bound even in the finite part. For a zero or ordinary predicate one may also use the direct return cap, hence \(f_i\).

## Pricing a block by its penultimate mark

Put \(A(V,r)=2\{\sum_{i=2}^{r-1} f_i(V)x^{2i}+d_r(V)x^{2r}T\}\). Let \(r_o,r_m,r_c\) be the chosen ordinary, marked and residue half-depths. Set
\[
 U=A(o,r_o)-48x^6,\quad Z=A(z,r_m),\quad
 C=\min\{U,A(v,r_c)-48x^6\}.
\]
\(Z\) bounds a singleton zero-mark block. \(U\) pays the first nonzero-mark walk. \(C\) pays that walk when its 32-link residue is zero. The subtractions are the rooted zero-mark cubes, included in both upper sums at length six. There are two rooted words per primitive visit, also for a power after multiplying by its visit number. With walk factor \(4/j\), this gives the factor two in \(A\). The through-list at a complementary root uses its double number of arcs and divides by two for even positive incidence in the **completed** block. These are the root conventions of rows 2159 and 2173.

For a nonzero physical mark prescribed at a complementary root, let \(H\) bound only lengths eight and above. With \(\mathrm{peak}_i\) the per-arc cap of row 2174, put
\[
 H=4\left\{\sum_{i=4}^{10}\mathrm{peak}_i x^{2i}
 +\sum_{i=11}^{r_m-1}d_i(z)x^{2i}+d_{r_m}(z)x^{2r_m}T\right\}.
\]
For a prescribed **residue** mark on an intermediate walk that is physically nonzero, use the normalized half-price
\[
 J=\min\left\{U,\,2\left[
 \sum_{i=2}^{r_c-1}\min\{f_i(o)-24\,{\bf1}_{i=3},d_i(v)\}x^{2i}
 +d_{r_c}(v)x^{2r_c}T\right]\right\}.
\]
The actual through-link intermediate charge is \(2J\). At a given length one may forget the residue and exclude the cubes, or Cauchy–Schwarz the prescribed shift using the residue collision norm.

At lengths four and six, fix the final physical mark **before** summing its words. Row 2174's anchored list is exhaustive. Its length-four physical marks occur at most twice and are disjoint from the length-six marks. All eight length-four words have \(\pi=0\). Of the 336 length-six words through an unselected anchor, the 48 with zero short hash are already accounted for by the 48 true cube words. Each remaining hash occurs at most 16 times. Equality of true anchored marks implies equality of these short hashes on the lifted box. It follows that the final walk of prescribed nonempty mark \(h\) costs at most
\[
 H+32x^6+{\bf1}_{\pi(h)=0}(4x^4-32x^6)
\]
when \(8x^2\le1\). The chosen residual physical link is in \(h\), so its incidence is positive. This price includes the walk's \(4/j\).

With at least two walks the prefix has nonempty physical mark by minimality. Sum first at \(U\), then at \(2U\) per intermediate walk. The term \(4x^4-32x^6\) requires the prefix residue to vanish. A one-walk prefix satisfying this restriction costs at most \(C\). In a longer prefix, **after fixing all but its last walk**, that walk must have residue equal to the preceding residue. The choice of an odd physical link at that stage is already determined by the preceding walks. Use \(2J\) there, and \(2U\) at the unrestricted intermediate stages. This prices the entire minimal block by
\[
 P=Z+\frac{U(H+32x^6)}{1-2U}
       +(4x^4-32x^6)\left(C+\frac{2UJ}{1-2U}\right).
\]
For a rooted complementary plant the half factor can be taken across the sum of all choices of first incidence because each completed block supplies at least two. A deterministic residual-link rule then always allows a next constituent, because no proper nonempty submultiset has mark zero. Dropping restrictions on the other constituents only increases the sum. The multiplicity factorials are allowed throughout by the rooted exploration of row 2165. The bound for the last residue is uniform in the previously chosen walks. The preceding walks determine that residue.

The forest construction of rows 2159/2165 now takes \(c\) as a bound for the block price, charges \(\rho c\) at a shared selected link, and charges \(c\) at a complementary link. Indeed the exact visit product across a selected contact saves at least the factor \(\rho\). The retained-link estimates are \(E'_s\le7F/10,\ E'_u\le F,\ F\le K\). Their total exponential charge is at most \(\kappa cK\), \(\kappa=2+7(1+\rho_*)/10\). The pinned Bessel ratio is \(r=I_2/I_1\). Apply four decreasing continued-fraction substitutions to \(q_5\le\beta/12\) to bound \(r=q_1\) from above. For \(y=\kappa c\), \(1-y+y^2/2-y^3/6\le e^{-y}\). Thus the certified comparisons \(r(\beta_0)<xe^{-\kappa c},\ P+x^{14}<c,\ 2U<1\) imply, with \(b=x^{14}\) and \(a=c-b\),
\[
 \sup_e\ \sum_{\substack{S\ {\rm retained\text{-}connected}\\e\in E'(S)}}
 M_\beta(S)\,\exp((a+b)|E'(S)|)\ \le P<a .
\]
The supremum is over retained roots of every allowed forest. Signs drop under the same integrated majorant. Monotonicity of the tilted Haar mean (its derivative is its variance) treats the whole real interval in \(|\beta|\), including the trivial zero-coupling case. Summing this inequality over the links of a test support gives the full KP condition with \(a(X)=a|E'(X)|\), exponential margin \(b|E'(X)|\), and the same rooted cluster and logarithm estimates as row 2165. The representation is the bare Wilson measure with its forest Haar identity.

## Two sectors of E-85 at \(x=21/100\)

Write \(K\) for strands, \(m\) for walks counted with multiplicity, \(D=K-N_s\) for the total excess of selected visits over occupied selected links. The exact visit product is bounded by \(\rho^D\) by splitting off single visits successively. For this paragraph allow the full row-2165 choice \(t_0=25/24\), giving \(\rho=25/36\).

First enlarge every walk by a factor three and price its strands at \(u=99/500\), dropping all visit factors. The raw ordinary sum \(S_*(u)\) uses twice row 2174's ordinary coefficients through length 22 and twice its depth-12 ordinary collision cap times \(u^{24}/(1-25u^2)\). It bounds even winding tails by the physical middle norm. The kernel test is \(S_*<1/7\). The first normalized walk costs \(3S_*\), all subsequent choices through a residual marked link at most \(6S_*\). This includes a possible final walk without requiring its prescribed mark. The total enlarged price is at most \(3S_* /(1-6S_*)<3\). This also covers a singleton and respects all copy factorials. Put \(\eta=999/1000,\ h=x/(u\eta)\). The tests \(h^{18}<3\) and \(h^6(25/36)<1\) show that when \(18m+6D\ge K\) the original weight is at most \(\eta^K\) times the enlarged weight. For \(t_0=1+(17/20)^2/24\), the test \(h^{25}\rho^4<1\) extends this sector to \(18m+25D/4\ge K\).

Next take \(D=0\). Each occupied selected link pairs its only two ends, which belong to distinct faces by nonbacktracking. A doubled face would supply both ends at its selected sides and force a reversal. Thus the face set determines a disjoint union of simple selected circuits. A binary subcycle must take all or none of each circuit. Since the full complementary mark vanishes, the whole face set is a physical binary cycle. A proper nonempty binary subcycle would contradict block minimality. The face set therefore determines the whole multiset, with factor \(4^m x^K\). For \(18m<K\) this is bounded by \((x4^{1/18})^K\).

For a specified face \(f\), row 2169's corner growth gives
\[
 \sum_{C\ni f,\ C\ {\rm minimal\ binary\ cycle}} (23/100)^{|C|-1}\le1 .
\]
Here are the constants and the torus argument. Take independent uniformly located cyclic cuts. Away from the top levels, at the greatest-coordinate-sum boundary vertex, the odd rays point down, on distinct axes. Add an acyclic set of missing faces in the target with exactly those odd rays. Such a set exists by parity after deleting cycles in the eight-ray corner graph \(K_{2,2,2,2}\). For two odds the additions form a simple path, with at least one unavailable incident edge at each endpoint. For four odds the forbidden edges include either one odd–odd edge and known incident edges at both remaining odds, or a known odd–even edge at each odd ray. The local weights at \(z=6/25\) sum to at most one in either case. The two-ray test enumerates simple paths. For four rays, first forbid only the edge \(0\!-\!2\) between two odds, or the edge \(0\!-\!3\) between an odd and an even (by axis permutation). The test sums the parity-correct subsets through size seven by averaging the product of the four odd-ray signs times \((1+z)^{m-c}(1-z)^c\) over the 256 sign choices, where \(m\) is the number of available edges and \(c\) the number crossing the sign cut. The coefficient recurrence follows by differentiating this polynomial. The first price is already at most one. From the second delete at least two distinct three-edge subsets and one four-edge subset. For every possible choice of the other three known odd–even edges the kernel checks witnesses of those sizes, their odd boundary, avoidance of the first forbidden edge, and intersection with the other known edges. The remaining price is at most one. At a top level add one missing face at an odd link there, with at most five choices at weight \(1/5\). A prescribed target always admits such a record. Only the whole minimal target can terminate, and the record determines its face set. All terminal weights at fixed cuts sum to at most one by this branching rule. Any nonroot face touches a top level with probability at most \(6/26\), by counting its coordinate levels. Jensen's inequality applied to the log of its target's record weight gives mean product at least \([z(5/6)^{3/13}]^{|C|-1}\). Since \((23/24)^{13}<(5/6)^3\), this proves the claim for all periods, including winding cycles.

There are at most six choices of \(f\) through the root link. Since \(4x^{18}<[(23/100)\eta]^{18}\), the \(D=0,\ 18m<K\) tail is at most \(6(23/100)\eta^N\) for \(K>N\). The combined sectors at \(N=15000\) cost at most
\[
 [3+6(23/100)]\eta^{15000}< [3+6(23/100)]\,2^{-15}<1/5000
\]
by the binomial lower bound \((1000/999)^{1000}\ge1+1000/999>2\). This estimates the two sectors together. E-85 also requires the omitted sector \(D>0,\ 18m+6D<K\) under the global visit convention. With the target-coupling visit factor one can replace \(6D\) by \(25D/4\). Its price must fit in the remaining budget.

## Paying for a positive density of repeat visits

The corner estimate also bounds some blocks with \(D>0\), even when an occupied face repeats and the selected pairings are ambiguous. For a fixed face multiset put all pairs of identical faces aside, two copies per piece. The odd faces form a binary cycle by the full link parity. Decompose that cycle into face-disjoint inclusion-minimal binary cycles, choosing deterministically whenever there is a choice. The pieces together determine all face multiplicities. Their union is connected by physical links. Otherwise each walk would stay in its own link component, and the total complementary mark would vanish in each component, contradicting minimality.

Let \(h_0\) be the number of pieces. If a cycle piece avoids all selected vertices of multiplicity \(s_v\ge2\), its two incidences at each of its selected vertices are paired to one another. It then consists of complete walks and has zero complementary mark. It cannot be a proper piece of a minimal block. A duplicate pair touching only selected degree-two vertices would require immediate backtracking. Thus for \(D>0\) every piece touches a defective selected vertex. Each piece touching one uses at least two of its \(2s_v\) incidences, by parity. Consequently
\[
 h_0\le\sum_{s_v\ge2}s_v\le 2D .
\]
This bound does not require the chosen binary-cycle decomposition to be unique.

Temporarily distinguish equal face copies. A pairing at each selected link specifies disjoint circuits, so the number of possible unoriented unlabelled walk multisets supported by these fixed multiplicities is at most \(\prod_v(2s_v-1)!!\). Indeed every admissible walk multiset can be obtained by assigning labels to its occurrences and pairing along its prescribed walks. Dropping the power and copy divisors increases its price. With the actual visit factors,
\[
 (2s-1)!!\,g(s)=t_0^{\,s-1}\frac1{s+1}{2s\choose s}
 \le (4t_0)^{s-1}\quad(s\ge1).
\]
The last inequality follows from the successive Catalan ratios \(2(2s+1)/(s+2)<4\) and the value one at \(s=1\). At fixed strand count the total cost of the selected pairings is therefore bounded by \((4t_0)^D\) after setting aside the loop factors \(4^m\).

For a sum over rooted connected piece multisets take \(u_0=228/1000\) per strand, \(\delta=1/2000\) per piece, and \(B=1/1000\). They have total mass at most \(B\) at any prescribed link. To prove this, encode a connected multiset by a rooted spanning tree of its piece occurrences with ordered child lists at the parent's incident links. All such multisets have an encoding, and the tree gives the multiset back. An arbitrary finite-depth tree whose child bound is \(B\) has attachment factor at most \((1-B)^{-4k}\) for a piece with \(k\) strands, by the geometric series at each link. This also permits coincident copies. The effective weight \(u_0(1-B)^{-4}\) is at most \(23/100\). A root cycle costs at most \(6(23/100)\) by the corner bound. A root pair costs at most \(6(23/100)^2\). Their sum times \(\delta\) is less than \(B\). Induction and the monotone finite-depth limit prove the assertion uniformly.

It follows that at \(x=21/100\) the following whole sector with \(D>0\) costs at most \(B\eta^N\) for \(K>N\) whenever
\[
 4^m\big(4t_0/\delta^2\big)^D \le
      \left(\frac{\eta u_0}{x}\right)^K .
\]
Indeed the weight of all pairings in this sector at a fixed profile is at most \(\eta^K\delta^{h_0}u_0^K\), since \(h_0\le2D\). When the profile permits several \(m\), use the largest allowed \(4^m\) in the sector before bounding the number of pairings. This applies even for \(t_0=25/24\). In particular it includes **all** blocks with \(0<D\le K/4096,\ 18m<K\). The kernel verifies \(4^{1/18}<10801/10000\), \((4(25/24)/\delta^2)^{1/4096}<10041/10000\), and the product of those rational upper bounds times \(x\) is below \(\eta u_0\).

The union of the three priced sectors has tail at most \([3+6(23/100)+1/1000]\,2^{-15}<1/5000\) at \(N=15000\). Use disjoint restrictions when summing the sector bounds. Thus a remaining block must satisfy \(4096D>K\), \(18m+6D<K\), and violate the last displayed exponential budget. At the target's smaller visit factor the second necessary condition strengthens to \(18m+25D/4<K\). The unresolved sum must fit within \(1/5000-[3+6(23/100)+1/1000]\,2^{-15}\) for this particular allocation.

## Endpoint, replay and remaining obligation

| Quantity | Kernel-checked witness or strict bound |
|---|---:|
| Uniform endpoint \(\beta_0\) | \(808825368/10^9\) |
| Trial \(x\), half-depths \((r_o,r_m,r_c)\) | \(199876962/10^9,\ (29,24,24)\) |
| Charge \(c=a+b\), with \(b=x^{14}\) | \(4700771602/10^{12}\) |
| Intermediate price \(2U\) | \(<295/1000\) |
| Planted slack \(c-P-b\) | \(>1/10^{12}\) |
| Fugacity slack \(xe^{-\kappa c}-r(\beta_0)\) | \(>3/10^{11}\) |

The local oracle test does not transfer to an unrestricted long block. The whole-mark and residue prices pass through the stated endpoint. The specific middle bound still fails at \(17/20\). Convergence requires \(5tx<1\), whereas \(x\ge r(17/20)\ge2040/9889\) and \(5t(2040/9889)>1\). The lower Bessel bound follows from \(y/r\le1+\beta^2/24\). This is a K3 obstruction to this price at the target. All three E-85 sector estimates at \(21/100\) are separate from that pole.

The [replay driver](../ym4d-e85/replay.py) builds the three tables from row 2174's board, checks every sector and unsigned slice, then checks the [short-return bounds](../ym4d-e85/ShortMarks.lean), [corner bounds](../ym4d-e85/Corner.lean), and [price inequalities](../ym4d-e85/Endpoint.lean). From the hard-route folder, run the following with the specified Lean toolchain and Python with NumPy.

```sh
scratch=$(mktemp -d /tmp/sa-gap-e85-replay.XXXXXX)
PYTHONDONTWRITEBYTECODE=1 python3 -B ym4d-e85/replay.py "$scratch"
```

[Return coefficients](../ym4d-e85/returns.tsv) give the vertex-return counts before tail subtraction (NA marks lengths beyond a table's depth). The [axiom output](../ym4d-e85/axioms.txt) records 528 distinct theorem receipts from 425 successful Lean invocations, including inherited modules rechecked here. These include 256 marked character histories, 16 residue histories and 57 ordinary slice checks. The full per-invocation output and sampled RSS/timings from this run are under `/tmp/sa-gap-e85-repair-astra62.gmFfVh/replay/`. Across the final versions the highest sampled Lean RSS was 2,387,361,792 bytes. All the checks ran sequentially with `~/.elan/bin/lean -j1 -M 5000` and one numerical thread. The driver guards child RSS at 3.9 GB. Earlier monolithic short-hash and corner checks reached that guard. Their replacements verify a sorting permutation in batches and two Fourier prices with explicit deleted subsets. The floating-point oracle and parameter search provide no proof input. The bounds use only the successful certificates.

The computational trusted base is the Lean 4.36.0 kernel (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), its numeral arithmetic and the printed logical axioms `propext`, `Classical.choice`, `Quot.sound`. The binary witness elaborator emits natural numerals. Each computed proposition is discharged by kernel reduction of `decide` or ordinary equality and has a printed axiom check. The transfer-to-lattice arguments, record injections, first-return estimate and KP implication are written proofs using the cited predecessor results. The downloaded sources stayed in the new scratch directory. This is a research result awaiting independent review.

RESULT: Full rooted KP for row 2165's bare Wilson SU(2) majorant is proved for every real |beta| <= 808825368/1000000000 on every specified torus, for every sign and row 2159 forest gauge. At 17/20 the first unproved step is the uniform E-85 tail at x = 21/100 for blocks with 4096D > K, 18m + 6D < K and insufficient piece weight in the displayed exponential budget (use 25D/4 in place of 6D with the target-coupling visit factor). Exact short-block prices would still be needed to finish the 17/20 KP test by this route.
