# Repo search

Row 2186, Codex, checkout `f6e81cd5f`. The row-specific prior note is absent. The lead's five-ref search in row 2165 found a small-activity implication, a single-transfer Bessel estimate and a soft-Hessian walk proposal. The November 8 digest concerns earlier RG work. The closest quantitative inputs here are rows 2159, 2165, 2178/2179 and 2182/2183. Claude Fable 5.2's row 2184 tests the finite floor of a particular chain price. The registry has no walk85c entry. Research text, with no status grant.

On the fetched refs I checked the September 7 spatial Wilson-loop note on main (`8b11ae2bb95`, lines 64–73, small-activity hypothesis), PR 10114's `MASS_GAP_LOCAL_BLOCK_ASTRA.md` (106–149, one Bessel transfer), `RTARGET.md` (716–725) and `CODEX_REVIEW_STEP.md` (134–139, soft-Hessian proposal), and PR 10133's `MASS_GAP_CW_CROSSOVER_ATTACK.md` (209–229, open paths). Main and PR 10141's `research/ym4d/library/out-pi.md` (326–336) counts paths of tiles. Target-term searches on PRs 10134 and 10141 found no closer construction outside this lane. The PRINT-GAS and TWO-PER entries in the open registry concern other objects.

The outline index, chunks 01, 02, 05, 07 and 18, its obligations and the CA-I 4.12–4.19 index locate the source material. Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, give the KP hypothesis, rooted sum and logarithm in `YM4_sketch_500.tex` 1271–1284, 1302–1318 and 1357–1375, the Bessel normalization at 2210–2239, relative logarithms at 5468–5479, and tree Haar disintegration at 7660–7681. Their OSF14 estimate at 19747–19754 and `theorem_0_complete_account_raw_I.tex` 22645–22664 take activity control as a hypothesis. CA-I 43103–43107 specifies the Wilson interaction. These references use upstream revision `31a47c543775`. The estimates below concern the bare finite-volume gas. The RG-scale bounds in those references have separate activity hypotheses. [Outline](https://raw.githubusercontent.com/ethanwsussman/Yang--Mills-LLM-experiment/31a47c543775/YM4_sketch_500.tex), [Complete account I](https://raw.githubusercontent.com/ethanwsussman/Yang--Mills-LLM-experiment/31a47c543775/theorem_0_complete_account_raw_I.tex)

**Result.** The written proof gives full rooted KP through $|\beta|=0.816009490$, an increase of $0.003197436$, on the specified tori, in every specified gauge and for every plaquette sign. Here $K$ counts strands, $m$ counts walk occurrences, and $D$ counts selected visits beyond the first at each occupied link. At $17/20$ the estimates cover all blocks with $K>15000$ satisfying at least one of $2820m\le K$, $32m+33D/5\ge K$ or $19m+299D/40\ge K$. Their union includes every $15D\ge2K$. The uniform remainder and the finite prices are stated below.

## Falsifier fixed before the first run

The target is full rooted KP for row 2165's bare Wilson majorant, for every sign and every real coupling through $17/20$ on all the specified tori and forests. First test the two-walk part of the block sum with both short walk marks retained. For two four-step walks, equality of their physical marks must force the same flat patch. Price the resulting unordered double occurrence with its copy factorial and all shared visits, at both kinds of root. Compare it with the four-by-four term obtained by separately pricing the first walk and the prescribed last mark. If the marks fail to identify the patch, or if the normalized charge at either root is as large as the separated charge, discard this saving. Test also the six-step pairs by equality of the entire mark. The cheap finite test can refute the proposed identifications. Its passing supplies no estimate for longer walks.

Then test whether a joint short-pair price, with a proved bound for every omitted length and block size, passes the full nonlinear KP and fugacity tests. Start with the existing witness, increase the coupling if it passes, and test the target separately. Seek a tail estimate that can use parity without guessing the marks of previous walks. If no lemma above $812812054/10^9$ results, record the exact first failure and kill kind. A numerical search is a guide only. The final arithmetic must run in the Lean 4.36.0 kernel.

## Short physical marks

The first run used doubled midpoints on the lift and matched the entire complementary link set, with cyclic reversal and rotation removed. At a selected root it found two double flats, and at a complementary root four. Every cancelling four-by-four pair used the identical square. There was no four-by-six pair. The six-by-six list contains distinct pairs even with disjoint selected vertices (144 such pairs at each root in the guide). Thus a shared-visit saving cannot be applied uniformly to six-by-six pairs. The script `short_guide.py` prints the breakdown and the copy counts. Its enumeration has guide status.

There is a direct proof for length four. The classified four-step cycles in rows 2159/2174 are the four-plaquette patches. Their physical marks are their eight-link perimeters, which determine the centre and plane, also on these tori. Each selected link has two patches (one at each endpoint). A complementary link belongs to at most four patches by the eight oriented through-words of row 2174. The two occurrences of the same loop give \(4^2/2!=8\), and all four selected vertices have two visits. At either root the sum is at most \(32g(2)^4x^8\), counting a block once through the root. The separated price assigns \(32x^8\) to this combination. The through-root half-incidence convention is valid here since every flat uses each of its complementary perimeter links once. For length six the proof below can retain upper bounds even where the guide counted fewer pairs.

## Smoothing a pinned patch walk

Row 2182 removes a pinned face and bounds the remaining open path with a prescribed mark by a sum over all its possible endpoints. Closure specifies its endpoint. Freeze an additional \(2d\) initial steps, including their physical marks. At fixed new start \(u\) and terminal vertex \(v\), the patch proof bounds the remaining sum, for *each* prescribed mark, by the same nonnegative kernel \(G_z(u,v)\). This kernel sums the frozen-endpoint skeletons after replacing each opposite or adjacent exit factor by \(A\) or \(B\) as in row 2182. Reversal preserves every skeleton weight, including the same-entrance and parallel runs. Hence \(G_z\) is symmetric and its column sums are at most the open-path bound \(C_z\). The marks of the revealed prefixes can depend on the prefix paths. The bound after conditioning is independent of that dependence. Splitting the visits at the cut can be done by including both endpoints on the remaining path and dropping every visit factor on the revealed steps, since \(g(s)\) decreases for \(s\ge1\).

Let \(F_j(v,u)\) count linear nonbacktracking paths of length \(j\), with all six initial arcs allowed. For \(d\ge1\) write
\[
 L_d=6\,5^{d-1}+V_{2d}
          +4\sum_{k=1}^{d-1}5^{k-1}V_{2(d-k)}
\]
where \(V_j\ge\sup_v F_j(v,v)\). For two \(d\)-step paths from \(v\) with the same endpoint, erase their maximal common suffix. Identical paths give the first term. A suffix of length zero leaves one linear nonbacktracking return. After erasing a positive, proper suffix the two preceding edges differ, so it has at most four initial choices and five at each further step. This bounds \(\sum_u F_d(v,u)^2\) by \(L_d\). Reversal, splitting at step \(d\) and Cauchy–Schwarz give \(F_{2d}(v,u)\le L_d\) for arbitrary \(v,u\). Each pinned cyclic walk of length at least \(1+2d\) now has total prescribed-mark price at \(z\) at most \(z^{1+2d}L_d C_z\) per specified first face. Indeed sum the revealed prefixes against the column of \(G_z\), after dropping the two junction restrictions. This is a bound on the sum over *all* remaining lengths. The same conditioning works for multiple independently pinned paths with a prescribed *aggregate* mark by applying the row-2182 joint parity argument to all remaining skeletons before summing their endpoint kernels.

Use \(V_{2j}=O[2j]+W_j\) from row 2178 up to \(j=28\), with zero winding correction below 26 steps. These are vertex returns, as needed for this cap. The finitely many constants and the cutoff used below are specified in the arithmetic certificate.

## Rooted KP at the first witness

With the old ordinary and residue arms, the two new estimates already give full KP at \(\beta=813210/10^6\), \(x=200118/10^6\), \(c=47074/10^7\). Lean accepted the planted, footprint and Bessel inequalities in FirstPrice.lean. A sharper ordinary estimate is tested below. The nonlinear weight, scope of the forest transfer and inherited hypotheses are given at the final witness.

For the first walk of length six in a pair, the old normalized upper coefficient for physically nonzero choices is \(2(168-24)=288\) at either root. At an odd link of that mark the length-six completion list contains the first walk itself. All six of its selected vertices are distinct by girth four, so that completion costs at most \(4\rho^6x^6\). The old cap \(32x^6\) bounds the unweighted list and includes this option at least once with weight \(4x^6\). Thus the two-short-walk savings from the row-2178 price are at least
\[
32(1-\rho^4)x^8+1152(1-\rho^6)x^{12}.
\]
Use the first term in the \(\pi=0\) branch, where the complete short-last price is \(4x^4\), and both upper sums defining \(C\) contain the first-flat coefficient \(8x^4\). Use the second term from the base \(32x^6\) six-step allowance. If a six-step first walk has zero residue, its physical mark still cannot be a flat mark, so its entire short completion obeys the reduced six-step cap. At a complementary plant two identical copies may be distinguished by the completed-root incidence. The bound uses the visit saving once for that completion. The long-last and three-or-more-walk estimates can all be retained in this comparison.

## Testing a larger independent set of patch perimeters

For each complementary axis \(j\) at a site \(s\), the two centres on one side of a \(j\)-edge in the perimeter equation should have the form \(s\pm e_i\). The two at \(s+e_j\) should have the form \(s+e_j\pm e_k\), with \(i,j,k\) distinct. Test these identities on all sixteen site types and every applicable axis, including the induced pairing of centre types. If an edge has another incident patch or the type pairing fails to be an involution, the following single-slice deletion needs repair. If it works, test whether the resulting \(12/13\) retention improves the actual patch radius and the entire rooted tail for some \(m/K>1/16384\) at \(x=21/100\), with explicit cost at \(K>15000\).

## Independent physical perimeters with retention \(12/13\)

Write \(f(v)\in\mathbb F_2\) for the coefficient of the patch at \(v\) in a relation among the retained perimeters. Put it equal to zero on deleted centres. The two selected axes of a site depend only on its type \(a=v\bmod 2\). At a complementary \(j\)-link from \(s\) to \(s+e_j\), exactly four patch perimeters are incident. Their centres are \(s\pm e_i\) and \(s+e_j\pm e_k\), with \(i,j,k\) distinct. Indeed a contributing square meeting an endpoint must be centred one transverse step away, and both axes must be selected at its centre. Applying the row-2174 colour formula to the sixteen site types gives exactly one transverse axis at each end. The finite theorem \(\mathrm{typePairs}\) checks these facts, including the reverse pairing. Thus \(f(s+e_i)+f(s-e_i)\), with the local \(i\) at each site, is constant along the complementary \(j\)-line.

For a type \(a\) with selected axes \(i,j\), evaluate this expression at \(s=v+e_i\). The difference \(f(v)+f(v+2e_i)\) is invariant under translation by \(2e_j\). The edge equation identifies it with \(f(w)+f(w+2e_k)\) at \(w=v+e_i+e_j-e_k\). Translation by this fixed vector bijects all sites of type \(a\) with all sites of the partner type. On the incidences \((a,j)\) this pairing is an involution without fixed points. The sixteen types therefore form a finite degree-two multigraph, each vertex with one incidence per selected axis. Orient each circuit, allowing a circuit of two parallel edges. Call the outgoing axis at \(a\) its \(j(a)\).

Independently for each type erase its centres at one uniformly chosen \(j(a)\)-level in its two-site coordinate circle, of size \(p_{j(a)}=L_{j(a)}/2\ge13\). At the erased slice the two \(f\)'s in its transverse difference both vanish. Invariance under \(2e_{j(a)}\) propagates this zero difference to the entire type. The edge equation transfers it to the difference on the paired type. Every edge has a tail, so both selected-direction differences vanish on every type. The value of \(f\) is constant on each corresponding two-dimensional cell plane. Every such plane meets the erased slice, hence \(f=0\). This proves independence for each choice of slices, with retention probability at least \(12/13\) at every centre. The argument uses each actual period and permits unequal periods. Row 2174's affine colour symmetries transport it to every pair containing the forest colour.

## A joint price at \(x=21/100\) for the sparse-walk part of E-85

Use the row-2182 square-run decomposition with \(\gamma=12/13,\ z=0.21125,\ A=0.6021,\ B=0.9601,\ \rho_*=0.687\). For a patch with \(a\) opposite and \(b_1\) adjacent exits, the actual visit loss contributes at most \(\rho_*^{(3a+2b_1-4)_+/2}\). Conditional on the discarded parities and the same-entrance runs, a fixed total physical mark prescribes at most one vector of retained parities. The geometric mean over cuts costs at most \(2^{-\gamma}\) if \(a>0\), or \(\{[1+(2p-1)^{b_1}]/2\}^{\gamma}\) otherwise, where \(p=(1+z^6)/[(1+z^2)(1+z^4)]\). The base cases \(b_1=1,2\) or \((a,b_1)=(1,0),(2,0),(1,1)\), followed by the factors \(\rho_*^{3/2}\) and \(\rho_*\) for additional runs, give the bound \(A^aB^{b_1}\). See the rational comparisons in Sector.lean. With \(J_z=1+2z/(1-z)\), this gives the symmetric open-path kernel above with row sum at most
\[
 G(z)=J_z+\frac{2J_z^2 Q}{1-Q(1+4z/(1-z))},
 \qquad Q=\frac{2B(z+z^3)+2Az^2+2z^4}{1-z^4}.
\]

Write \(W_y(B)\) for row 2165's block weight, including \(y^K\), the factors \(4/j_\ell\) per walk, the inverse copy factorials and the actual visit product. Put \(B_0=1/30000,\ \delta=1/4000000,\ z'=z(1-B_0)^8\). For each root \(e\), there is a joint bound
\[
 \sum_{B\ni e\ \mathrm{minimal},\,\mathrm{mark}(B)=0} W_{z'}(B)\,\delta^{m(B)}\ \le B_0.
\]
Here and throughout a complementary root is a physical retained link through an occupied face. Join occurrences if their complementary supports meet. A disconnected partition would have zero total mark in each component, contradicting minimality. Root a spanning tree at an occurrence through \(e\) and give each child a prescribed oriented face through a complementary contact. This costs at most twelve oriented face choices per plant. The tree records recover the entire multiset. Dropping copy denominators and \(1/j_\ell\) gives an upper bound.

At each walk of length \(n\le28\), reveal the whole oriented cyclic path. Place two contact slots on each face. The sum of such paths, including the walk factor four and all root orientations, costs at most \(8\sum_{i=2}^{14} f_i(O)z^{2i}\), where \(f_i\) is row 2178's normalized six-slot table. At a longer walk reveal the pinned face and the next 28 steps, place two slots on every revealed face or remaining parallel step, and eight on each remaining square run. These cover all child contact links before its internal route and lap parity are chosen. At fixed skeleton tree condition on the revealed faces and impose one aggregate mark for all remaining paths. The visit estimate uses the distinguished visits on those paths together. Removing at least one face per walk lets both ends of a nonempty remaining path contribute their distinct cyclic visits. An empty remainder contributes its single vertex once. Dropping the other visits enlarges the bound. Reversal and the column-sum argument above now cost at most \(48 z^{29} L_{14} G(z)\) per long walk. The aggregate parity and visit argument first produces a product of positive, mark-independent skeleton weights, retaining all endpoints and slot locations. The uniform bounds on child lists can then be applied before the endpoint sums.

Every revealed face, parallel step or square run costs at least one strand. The conversion \(z\mapsto z'\) supplies \((1-B_0)^8\) per such token. A list of children at a slot costs at most \((1-B_0)^{-1}\) by finite-depth induction. At most eight slots per token are offered, including for fully revealed short walks. Removing the lists leaves a per-walk cost at most \(\delta[8\sum f_i(O)z^{2i}+48z^{29}L_{14}G(z)]<B_0\). Monotone convergence finishes the tree estimate. This construction sums all walks jointly under one physical parity constraint.

At \(x=21/100\) take \(\eta=0.99975\). For \(2820m\le K\), \((\eta z'/x)^K\ge\delta^{-m}\). The entire rooted cost in this sector at \(K>15000\) is at most \(B_0\eta^{15000}<10^{-6}\), for every \(D,h_0\) and the full target coupling \(17/20\). It covers in particular \(2820m\le K<16384m\), including the part with many pieces and low visit excess. It replaces the earlier sparse-walk charge \(1/40000\). Combining with the other disjointly assigned upper bounds from rows 2178 and 2182 leaves more than \(43/10^6\) of the \(1/5000\) long-block budget. The finite \(K\le15000\) part is a separate obligation.

## Ordinary returns through length 118

Use the signed coordinate permutations and two-site translations of row 2174 to centre the walk at its representative selected link. Its vertex has one of 32 types. Write its displacement from the representative of the terminal type as \(2d\) in site coordinates. The checked 192-arc board determines each cell increment. For a return to the starting type, \(|d_i|\le n/2\) at time \(n\), since one step moves a midpoint by at most one in site \(\ell^1\) distance. Track the type and one of five homomorphic images of cell displacement. Four images keep a single coordinate modulo 127. The fifth keeps \(d_0+17d_1+149d_2+751d_3\bmod2048\).

Let \(O_j\) be the new fifth-image return count at time \(2j\), \(j<60\). For each axis and each \(13\le p\le j\) sum its one-coordinate counts of the starting type at all nonzero multiples of \(p\) in \([-j,j]\). Take the maximum over \(p\) separately on each axis, then sum the four maxima to give \(W_j\). The empty maximum is zero. Every true nonzero period translate is charged on at least one axis, and none of these signed integers aliases another on the 127-circle. The recentering may permute the actual periods. Taking the separate maxima covers every such permutation. Thus \(O_j+W_j\) bounds a physical vertex return and \(W_j\) alone bounds returns to nonzero translates. For a lift-closed *cyclic* path subtract row 2178's discardable noncyclic flat and six-step cores with attached tails from \(O_j\). Minimize also with the earlier lift bounds at their certified lengths. Call the result \(o_j\). On a large homogeneous reference torus the selected-root six slots and the half-normalized complementary twelve slots have the same four-square, two-parallel composition for this true lift predicate. On the actual rectangle a fixed arc's nonzero-translate return is at most \(W_j\), so \(o_j+6W_j\) is a uniform six-slot cyclic bound. This last term deliberately allows the six arcs to start at different selected links.

For the six-slot squared collision norm at half-depth \(r\), equal endpoint lifts give at most
\[
 6\,5^r+16\sum_{j=2}^{r-1}(r-j)5^{r-j-1}o_j .
\]
This is the ordinary lifted cyclic-difference-core decomposition of row 2178. The diagonal gives the first term. Differing paths split at their first and last unequal slots into a cyclic core, with at most four choices at either end for a common segment and five thereafter. Only the ordinary lift-closed predicate is used, so the formula extends through \(r=60\). For unequal lifts ending at the same physical directed arc, strip that final common arc. It has at most five choices given the first preceding path. In the two remaining length-\(n=r-1\) paths strip the maximal common physical suffix of length \(k\). Their lifted displacement difference is unchanged and nonzero, so \(k<n\). At \(k=0\) the first path followed by the translated reverse of the second is a linear nonbacktracking return to a nonzero translate. At \(k>0\) the reduced return has length \(2(n-k)\), and the common suffix has at most \(4\,5^{k-1}\) choices, since the preceding two arcs differ. Thus the additional cost over all six starting slots is at most
\[
 30\left[W_{r-1}+4\sum_{k=1}^{r-2}5^{k-1}W_{r-1-k}\right].
\]
The same proof applies to reversed arcs. Denote the sum of these two displayed bounds by \(d_r\). Use \(f_j=o_j+6W_j\), minimized with the old physical ordinary coefficient for \(j\le28\) and with \(d_j\) for \(55\le j<60\). The two-ended Cauchy–Schwarz and middle row/column bounds of rows 2173, 2178 and 2182 now give
\[
 A_u(T)=2\left[\sum_{j=2}^{59} f_j u^{2j}+d_{60}u^{120}T\right].
\]
All choices of minima are upper bounds for the same physical predicate. Ordinary.lean specifies them and their ranges.

The nonbacktracking recurrence for these five tables acts on the 32 vertex types of the cover. From \(F_0=\delta,\ F_1=\mathcal A\delta\) it computes \(F_{n+1}=\mathcal A F_n-5F_{n-1}\), with 6 in place of 5 at \(n=1\). Removing the immediate reversals from walks ending with an added arc proves this recurrence also for folded graphs with parallel arcs. Heat.lean packs each spatial circle in unsigned radix \(2^{288}\), one word per type. Rotations implement translations with the per-arc vector Heat.offsets. The positive adjacency side before subtraction is bounded digitwise by \(36\cdot5^{120}<2^{288}\). The recurrence counts nonnegative paths, so subtraction produces no cross-digit borrow. The time slices check both shared boundary arrays and all even-time readouts. Separate 24-arc checks tie every spatial shift to the checked board.

## Interpolating the prescribed-mark tail

For the strong endpoint use \(z=0.2104,\ d=19\), and the same \(A,B,\gamma\) as in the joint sector. The six-slot price at \(z\) of all prescribed-mark lengths \(n\ge48\) is at most \(M_z=6z^{39}L_{19}G(z)<0.944\). The smoothing bound already starts at \(n=39\). Here \(L_{19}\) uses \(O_j+W_j\) from the new tables. A uniform estimate for a different mark at each length would be insufficient for this step. In \(Z\) the mark is zero at every length. In \(H\) it is a single physical mark fixed by the preceding walks. The same holds for either root orientation bundle, with its usual normalization.

Use the two pending-return bounds proved below. They give coefficient caps \(a_n\) at the even lengths \(48\le n<234\). Their finite polynomial \(A(v)=\sum a_n v^n\) is cut in Price.lean. It uses the ten-step bound through middle half-length 19, then 73 powers starting at half-length 20 of the fourteen-step ratio. For the actual marked coefficients, \(\sum_{n\ge48}p_nz^n\le M_z\) and \(p_n\le a_n\) in the finite range. Subtract \((x/z)^{234}\sum p_nz^n\) from the desired mass. Above the cutoff every remaining coefficient is nonpositive, below it each multiplier is positive. This gives
\[
 A(x)+(x/z)^{234}\{M_z-A(z)\}.
\]
This finite comparison still holds when \(A(z)>M_z\) or the infinite middle at \(z\) diverges. For the ordinary arm at \(x\), use \(U=A_x(T)-48x^6\), with \(T\) the convergent middle sum below. The \(C,J,Z\) finite parts can also take the minimum with the new ordinary bound at each length, excluding the cube choices in \(J\) before taking its minimum. The last-arm \(H\) retains the per-mark peak coefficients of row 2174 through length 20.

## Two further sectors at \(17/20\)

With every visit factor removed and with multiplier \(\lambda\) per walk, row 2178's ordinary exploration bounds the enlarged rooted sum by \(s/(1-2s)\), where \(s=\lambda A_u((1-25u^2)^{-1})\). In each original block the actual visit factors are at most \(\rho_{85}^D\), here using \(\rho_{85}=\frac23(1+(17/20)^2/24)\). Thus if \(\lambda^m\rho_{85}^{-D}\ge H^K\), \(H=(21/100)/(u\eta)\), the original sector above \(K=15000\) costs at most \(\eta^{15000}s/(1-2s)\). The two choices below use the new uniform return and collision estimates.

| \(u,\lambda,\eta\) | Sufficient sector | Enlarged sum | Rooted cost for \(K>15000\) |
|---|---|---:|---:|
| \(0.1986,\ 6.3,\ 0.999\) | \(32m+33D/5\ge K\) | \(<11\) | \(<4/10^6\) |
| \(0.1999,\ 2.6,\ 0.99905\) | \(19m+299D/40\ge K\) | \(<9\) | \(<6/10^6\) |

Dense.lean verifies \(H^{32}<\lambda,\ H^{33}\rho_{85}^5<1\) for the first row and \(H^{19}<\lambda,\ H^{299}\rho_{85}^{40}<1\) for the second. In particular **every \(D\ge2K/15\)** is paid. Either \(2820m\le K\), or \(19m+299D/40>K(19/2820+(299/40)(2/15))>K\), as required. The first row also contains the entire previous \(18m+25D/4\ge K\) sector. Its old \(3\,2^{-15}\) charge can therefore be removed. The enlarged-walk estimates use an ordinary geometric sum at \(u<1/5\), so their convergence follows from \(25u^2<1\).

## A wider pending-return falsifier

Before extending the pending certificate, test horizons 12 through 18. Compute the candidate birth probability by subtracting all possible later returns following an earlier first return, and bound outstanding events along a single reverse path as in row 2182. Only pursue the wider window if its contraction, including the larger number of uncontracted steps in each finite and infinite middle, increases the planted and Bessel slack at the current witness. A floating-point pass calls for a new kernel certificate.

The guide's contraction at horizon 14 passed the test. The exact construction uses horizons \(h=4,6,8,10,12,14\). At a specified incoming arc \(f\), forbid its reverse on the first step. Write \(u_f(n)\) for the return count on the old 257-circle divided by \(5^n\). It is an upper bound for the true conditional return probability. The fifth-image return \(O_{n/2}\) is *exact* through \(n=14\). WidePending.smallLift excludes a nonzero kernel displacement of \(\ell^1\)-norm at most seven, and the torus has minimum period 26. Subtract from it the folded number of paths starting with the forbidden arc, obtained by taking the all-first-arcs count on the 257-circle minus its allowed count. Division by \(5^n\) gives a lower bound \(l_f(n)\). At each horizon use
\[
 \Pr_f(\text{first return by }h)\ \ge\
 \sum_{4\le n\le h,\ n\ {\rm even}}\left[l_f(n)-u_f(n)
           \max_{f'}\sum_{4\le j\le h-n,\ j\ {\rm even}}u_{f'}(j)\right].
\]
Indeed the expected number of all returns minus the first-return probability counts extra returns. Condition on the first return at \(n\), bound the conditional later expectation by the indicated maximum and use \(u_f(n)\) to bound the probability of that first return. The two incoming arc classes suffice by the row-2174 symmetry. In increasing order of horizon the certified lower probabilities are \((4800,14655,19225,22417,24653,26315)/10^6\).

For the outstanding events with maximum horizon 14, keep row 2182's reverse-path construction. At age \(a\), its score at a proposed earlier site is the sum of the \(n-a\) step folded probabilities over even \(n=4,\dots,14\) with \(n>a\). A first return occurring in the future is at most this expected count. Extend the reverse path from the current vertex through its forbidden face. Add each age's score to the maximum continuation over five arcs, terminating after age 13. The folded score bounds every actual endpoint whether or not its lift is unique. The per-age, per-arc equalities and two seed comparisons give \(Q_{14}=1607/1000\) as an upper bound on the *sum* of pending conditional success probabilities. For horizons through ten the corresponding \(Q_{10}=1023/1000\) is row 2182's checked bound. Releasing an event with a shorter horizon can only decrease this upper bound. The wide recurrence uses 48-bit digits with the guard-bit comparison and reversal of row 2182. Each cell score is at most \(6\cdot5^{13}\) in its integer units, and the complete age sum fits below the guard bit.

In a middle of \(k\) transitions, release at the first \((k-h)_+\) positions events with at least \(h\) available steps, choosing at each position the largest eligible even horizon up to \(h_{\max}\). Each event dies by the end. At most one outstanding first return can succeed on a step because the latest prior visit to the arrival vertex is unique. With \(B_i\) the current sum of pending success probabilities and \(F_i=Q+(1-\rho)^{-1}-B_i\), the conditional identity for outstanding probability gives
\(\mathbb E[\rho^{I}F_{i+1}\mid\mathcal F_i]\le F_i-p_i\),
where \(I\) records this step's success and \(p_i\) is the probability of success of its newly released event. This follows by subtracting \((1-\rho)\mathbb E[I F_{i+1}]\) and using \(F_{i+1}\ge(1-\rho)^{-1}\). The endpoints have \(B=0\). A success charges a distinct excess visit. Thus use \(t_h(Q)=1-p_h/(Q+(1-\rho)^{-1})\) for every guaranteed release of horizon \(h\). For each \(h<h_{\max}\) the exponent is \(\min(2,(k-h)_+)\), and for \(h=h_{\max}\) it is \((k-h_{\max})_+\). Multiplying these factors with \(5^k\) bounds the weighted row and, by reversal, the column. In the final price use the ten-step bound for \(k=2j,\ j<20\), and the fourteen-step bound thereafter. This deterministic choice suffices without proving where the two estimates cross. The infinite sum \(T\) has ratio \(25x^2t_{14}(Q_{14})^2<1\) after the switch.

## Further short physical refunds

At one complementary anchor row 2174's complete list gives 336 oriented six-step words. In row 2178's checked sorted hash table there are exactly 40 nonzero hash classes of size two. Each consists of a simple primitive walk and its reverse. Both orientations of every face occurrence through the anchor appear in the list. Therefore such a walk hits the anchor exactly once, making it an odd link of its physical mark. Every other completion with the same physical mark would have to pass through this same anchor and have the same hash. Its only possible completion of length six is itself. This conclusion uses the hash solely as a necessary condition for physical equality in the anchored short lift. The certificates check the old sorted table against the board and count the two-entry runs.

At a complementary plant this supplies at least 40 distinct walks times normalized weight \(4/2\). At a selected root there are at least 20 distinct walks with this uniqueness property. To see it, count pairs of a unique walk and a qualifying odd anchor in a large homogeneous reference torus. Every complementary link supplies at least 40 pairs. Each six-step walk has at most twelve such links and six distinct selected vertices. There are equal numbers of selected and complementary links. Transitivity on selected links therefore gives at least \(40\cdot6/12=20\) qualifying walks at each selected root. The property that a short walk admits a unique six-step completion is invariant under the isometries. Every competitor shares an odd link with the first walk and both length-six walks lift there inside the local box, so the bound transfers to every permitted rectangle. At either plant this gives first-walk weight at least \(80x^6\). For each of these walks the six-step completion bound drops by a further \(28x^6\) after the diagonal refund above. Even if the residue is zero, the six-step physical mark cannot be a flat mark, by row 2174's disjoint short mark lists. Thus the additional two-walk refund is \(2240x^{12}\).

In the singleton price \(Z\), every double traverse of a simple flat and every double traverse of a simple six-step walk has physical mark zero. The unweighted six-slot sums contain respectively 4 and 168 such cyclic roots, also in the normalized complementary bundle. The visits at the four or six different selected links all occur twice. Keep \(\rho^4\) or \(\rho^6\) for these occurrences, even if their power-index or positive-incidence convention would permit a further saving. The resulting refund is \(8(1-\rho^4)x^8+336(1-\rho^6)x^{12}\). These singleton contributions are distinct from the two-walk contributions above.

## Full rooted Kotecký–Preiss bound

Take
\[
 \beta_0=\frac{816009490}{10^9},\qquad x=\frac{20065024}{10^8},
 \qquad c=\frac{45458565}{10^{10}},\quad b=x^{14}.
\]
Set \(t_0=1+\beta_0^2/24,\ \rho=2t_0/3,\ R=(\beta_0/4)/t_0,\ h=4R^6,\ f=4x^6,\ w_s=h+\rho f,\ w_u=h+f\). The visit weight at \(s\ge1\) is \(g(s)=2^s t_0^{s-1}/(s+1)!\), so \(g(2)=\rho\). With \(U,Z,H,C,J\) as specified above and in Price.lean, \(Z\) pays a singleton. The next term sums a nonempty unrestricted prefix followed by a prescribed mark. The third term charges the higher short-completion price only for zero prefix residue. The resulting bound is
\[
 \begin{split}
 P={}&Z+\frac{U(H+32x^6)}{1-2U}
       +(4x^4-32x^6)\left(C+\frac{2UJ}{1-2U}\right)\\
    &-40(1-\rho^4)x^8-\big[1488(1-\rho^6)+2240\big]x^{12}.
 \end{split}
\]
Here the \(Z\) displayed is before the explicit singleton refunds. The free-arm factor in this smaller-coupling proof is finite. The separate sparse-walk proof at \(17/20\) used the aggregate physical mark of the entire spanning tree. Row 2184's obstruction for the old tables at \(17/20\) is not invoked as a theorem here.

For retained links of a face support \(X\), put
\[
 L(E)=\sum_{\text{elementary cubes }C_0}(|E\cap E'(C_0)|-1)_+,\qquad
 a(X)=(c-b)|E'(X)|-hL(E'(X)).
\]
Row 2165's absolute majorant comes from the retained Haar integral and bounds the marked Wilson activity at unit face-marker radii. In a base forest its nonzero fully integrated supports have \(E'_s\le7F/10,\ E'_u\le F,\ F\le K\) for \(F\) occupied faces. In the block exploration a selected contact costs \(\rho c\), a complementary one costs \(c\). For every \(|\beta|\le\beta_0\) one may raise the fundamental term of each cube from \(4r(|\beta|)^6\) to \(4r(\beta_0)^6\), where \(r=I_2/I_1\) with its limit at zero. The monotonicity of \(r\) (its derivative is a variance) and the endpoint strand comparison bound this larger majorant. Also \(r(\beta_0)\ge R\) by one Bessel recurrence. The planted lists lose \(f\) or \(\rho f\) on redundant offers of this fully integrated cube. In the incompatibility sum the same cube polymer appears once for every shared retained link and may be charged once, saving at least \(h\) for each additional occurrence. These are the two distinct sums in rows 2182/2183.

The resulting per-face exponent is \(Y=[2+7(1+\rho)/10]c-49w_s/10-77w_u/20\). Price.lean checks the signs needed in the substitution of the two footprint bounds, \(0<2U<1\), \(0<Y<1\), \(P+b<c\), and the four-substitution Bessel upper bound \(r_{\rm hi}(\beta_0)<x(1-Y+Y^2/2-Y^3/6)\le xe^{-Y}\). Thus the per-strand price \(x\) pays the exploration, including its test weight. The result for each test polymer \(X\) is
\[
 \boxed{\displaystyle\sum_{S:\,S\not\sim X}
      M_\beta(S)\exp\{a(S)+b|E'(S)|\}\ \le\ a(X).}
\]
Each added link changes \(L\) by at most twelve, so the per-link lower rate in \(a\) is \(c-b-12h>0.0016\). The single-link rooted bound transfers to every tree extension because the footprint shrinks, its positive weight is monotone, any remaining connected support was connected before extension, and the integrated coefficient is gauge invariant. Cubes stay connected. Removing their additional offers in the extension's incompatibility sum gives the stated \(a(X)\) with that extension's \(E'\). This covers every row-2159 forest and translate and every allowed extension, every even rectangular four-torus of periods at least 26, every assignment of plaquette signs and every real coupling in the interval. The marked normalization is nonzero, its connected logarithm converges absolutely, and the rooted cluster estimates have factor \(e^{a(X)}\) and additional exponential retained-link margin \(b\).

## First unproved step at \(17/20\)

Use \(x=21/100,\ t_0=1+(17/20)^2/24\). For an unoriented cyclic word \(\ell\) with power index \(j_\ell\) and multiplicity \(n_\ell\), let \(m=\sum n_\ell,\ K=\sum |\ell|n_\ell,\ D=K-\#\{v:s_v>0\}\). The number \(h_0\) counts the double-face and minimal binary-cycle pieces of row 2182. In the exact block weight \(W_x=\prod_\ell\frac{(4x^{|\ell|}/j_\ell)^{n_\ell}}{n_\ell!}\,\prod_{s_v>0}g(s_v)\), take the remainder of row 2182, lines 205–228, and further impose
\[
 K>15000,\quad 2820m>K,\quad 4096h_0>K,\quad
 32m+(33/5)D<K,\quad 19m+(299/40)D<K .
\]
It follows that \(D<2K/15\). Retain the exclusions from row 2178 and the ordinary-walk and piece sectors from row 2182. No part of row 2184's conditional Lemma P is charged. For the union already paid, use \(10^{-6}\) for the joint sparse-walk sector, \(10/10^6\) for the two dense sectors together, \(1/45000\) for row 2182's ordinary-walk/piece union, and \([6(23/100)+1/1000]2^{-15}\) for the remaining row-2178 terms. An admissible first open estimate is therefore
\[
 \sup_{\Lambda,e}\ \sum_{\substack{B\ni e\\ B\ {\rm in\ this\ remainder}}}W_{21/100}(B)
 \ \le\
 \frac1{5000}-\frac{6(23/100)+1/1000}{2^{15}}-\frac1{45000}-\frac{11}{10^6}.
\]
The right side exceeds \(124/10^6\), so a price of \(19/10^6\) on this smaller remainder would suffice for the revised KP allocation. To establish the original numerical subclaim of \(19/10^6\) on the entire row-2182 remainder, the additional sectors cost less than \(11/10^6\), leaving \(8/10^6\) as a sufficient bound for the part still open. A finite rooted price through \(K=15000\) fitting the full KP inequality is also open. The high-fugacity joint bound still contains \(\delta^m\), which the comparison at \(x\) pays only in the stated sparse sector. The separate fourteen-step middle also reaches its pole below the target. Price.widePoleAtTarget gives \(5t_{14}(Q_{14})(2040/9889)>1.02\) at the target visit factor, and \(2040/9889\le r(17/20)\). The E-85 sector estimates above use other convergent prices.

## Formal computation and scope

The [replay driver](../ym4d-walk85c-repair/replay.py) takes a new empty scratch directory. From its own folder, one can reproduce the complete new computation with

```sh
sa_replay_dir=$(mktemp -d /tmp/sa-gap-walk85c-repair-replay.XXXXXX)
python3 -B replay.py "$sa_replay_dir"
```

The trusted numerical base is the Lean 4.36.0 kernel, its natural/integer/rational arithmetic and Init's logical principles as reported for each theorem. The existing geometry, table and short-word definitions come from the pinned checkout. The witness elaborator reads byte strings solely to propose natural numerals. Every new trajectory starts at a specified seed and consecutive checks share named boundary arrays. Ordinary kernel reduction checks the recurrences, comparisons and rational prices. The full four-torus geometry, suffix injections, patch parity and forest-to-KP implications are written proofs. The short Python enumeration and the search for witness parameters are guides.

The clean replay rebuilds the row-2174 board and short words, the row-2178 scalar data and all 21 short-hash correspondence slices, and row 2182's patch comparisons. For the inherited Fourier histories, earlier depths and the ten-step pending maximum it relies on the published-in-repository kernel receipts of rows 2174, 2178 and 2182 and their checks. This run adds the coordinate and cyclic folds, the bounded 14-step history, the independent-perimeter type table and the planted inequalities. Earlier trial batches crossed the deliberately lower 1.8 GB guard. The final driver splits them by time, arc range or short-mark range. Independent cross-provider review of row 2186 is pending. This research note grants no scientific status.

The clean run from the pinned inputs succeeded for all 430 new theorem statements. The kernel verified \(c-P-b>10^{-9}\) and \(x(1-Y+Y^2/2-Y^3/6)-r_{\rm hi}(\beta_0)>5\cdot10^{-10}\). Its printed axiom sets use only propext, Classical.choice and Quot.sound. The largest recorded Lean RSS in this replay was 1,971,060,736 bytes in the inherited ShortMarks module. New theorem checks peaked at 1,566,343,168 bytes. The full logs and raw theorem receipts are under `/tmp/sa-gap-walk85c-repair-astra62.g1YK5S/clean-replay/`. The [receipt](../ym4d-walk85c-repair/receipts.txt) includes the theorem counts, axiom sets and digests.

RESULT: The written full rooted Kotecký–Preiss inequality for row 2165's bare Wilson SU(2) majorant holds for every real |beta| <= 816009490/10^9, every plaquette sign and every specified forest gauge and extension on the stated tori. At 17/20 the first unproved step is the uniform rooted price for the remaining many-walk, many-piece blocks at x = 21/100 and K > 15000. Their excess satisfies D < 2K/15. The finite rooted prices through K = 15000 also remain open.
