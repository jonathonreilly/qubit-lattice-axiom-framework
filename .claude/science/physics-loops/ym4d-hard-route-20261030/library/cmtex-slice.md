OpenAI gpt-6.3-astra max (launch designation, FINISH row 2446), 24da8427992c058a87e2abcfa1d10dfd1d169191, research text, not an audit.

## Repo search

**CHECKED by this author.** No `prior/cmtex-slice.md` in the lane. The lead supplied rows 2438–39 and no separate list of exact hits. Codex's `prior/repo-search-2026-11-08.md:13–53,76–133,395,487,499–530` covers older targets. Its closest lead, Astra's `MASS_GAP_LOCAL_BLOCK_ASTRA.md:106–149` on PR 10114, gives the fundamental loop multiplier and a lower bound on one correlation. The registry's WMIX-SLICE (line 1030) concerns a different two-slice law and bounded tests. Searching for the kernel, shared spatial slice and coupling with slice or boundary weight in the lane and cached main 8b11ae2bb95e and PRs 10114/33/34/41/44 found the gluing in `gap-limit-astra.md:199–207`, `cmteh-thermalport-astra62.md:89` and unrelated scalar `q_u(a)` (PRs 10114/33, MANUSCRIPT_RG:823–824). No matching upper bound found. I use local copies under the logistics no-download instruction.

## Scope of the result

**PROVED below.** Throughout the probe \(b=s=17/20\) except for the requested Haar control. Write \(D(Y)=\log[\nu_b(Y^2)/\nu_b(Y)^2]\). If \(Z_j\) integrates the unnormalized spatial weight with \(j\) copies of the normalized vertex kernels on the same \(A\), then \(Z_j/Z_0=\nu_b(Q_U^j)\) and
\[
 D(Q_U)=\log Z_2-2\log Z_1+\log Z_0 .
\]
Equation (28) gives my strongest bounds on two partial sums of the **one-copy exponent**. Including all connected temporal supports on up to seven distinct links gives \(D<0.0486\). Adding all winding supports through twelve gives \(D<0.0503\). These are exact finite differences of restricted logs as defined at (21), followed by full exponentiation and the spatial average. Equations (15) and (17) instead bound actual truncation errors for \(D(Q_U)\). The two kinds of bounds are separate.

**ARGUED, open.** I neither prove nor disprove (T). The first unestimated supports include contractible eight-cycles. The last section gives the residual budget and a sufficient coefficient of variation of \(1/40\) for the missing factor. The calculations supply no physical or audit status.

## Test fixed before the estimate

**CITED** from the brief and `cmtex-slice-guide.md:34–70` (Gemini 4 Carbon High). On the period-eight cubic graph with 1536 links and 1536 squares, take \(U=1\) and \(H=\sum_p x(A_p)\). With probability Haar, \(k_s=e^{sx}/\int e^{sx}\), \(\nu_b\propto e^{bH}\), \(Q_U\) the vertex average in the question and \(f_U=Q_U/\nu_b Q_U\), my first exact falsifier is
\[
  \big(\nu_b(f_1 H)-\nu_b H\big)^2 >
        (e^{1/16}-1)\operatorname{Var}_{\nu_b} H
  \quad (s=b=17/20).
\]
**PROVED.** The variance is positive by full support and nonconstancy. Cauchy–Schwarz against \(f_1-1\) proves sufficiency. A smaller quotient cannot certify the upper bound. I had seen the GUIDE outcome in FINISH before this probe. I will check the Haar scale and junction, then bound the two-copy excess with the spatial action on. Success requires the entire log excess at most \(1/16\) for every background, or a strict violation for one.

**CHECKED by this author, source scope.** The two local `ym4d-papers/sa-ca` files have the SHA-256 values in `mu.md:17–18` for 31a47c543775. Credit Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text. I searched `sa-index` (README, chunks, obligations, CA 4.12–4.19 and ca-full) for the coupling, shared layer, convolution, replicas and transfer. From chunk-02:88–105 and obligations:66–70, the outline at 2195–2239 gives the one-bond GL3–4 below, 2315–2345 and 2371–2381 use a contractive insertion. Chunk-25:52–54 leads to 27498–27516, a Gaussian monotone tilt. Neither comparison supplies (T). No relevant matching item found in CA-I by index and anchor search. No inference of global absence from this search.

## Normalization and first falsifier

**PROVED, verifying the controls requested.** Write \(h=s/2=17/40,\ d_n=n+1,\ r_n=I_{n+1}(s)/I_1(s),\ u=r_1\), and use highest weights. As in GL3–4, Haar angles have density \(2\sin^2\theta/\pi\) (the unit three-sphere). Multiplying \(\chi_n=\sin(d_n\theta)/\sin\theta\) into this density gives the difference of cosine coefficients \(I_n-I_{n+2}=d_n I_{n+1}/h\) for the exponential. Here \(I_m=\sum_{k\ge0}h^{m+2k}/[k!(m+k)!]\), by multiplying the two exponential series in \(e^{\pm i\theta}\), and subtraction gives the recurrence. Thus
\[
 k_s=\sum_{n\ge0}d_n r_n\chi_n,\qquad r_n\le h^n/(n+1)!.
\]
Compare the \(k\)-th terms for the bound. Absolute uniform convergence and sine completeness justify the expansion. Matrix averaging in an irreducible gives the scalar trace divided by dimension (the average commutes with the group), hence the convolution eigenvalue is \(r_n\).

A conjugation rewrites the edge argument as \(g_x^{-1}A_e g_y U_e^{-1}\). Change \(A\) by this vertex gauge across the entire slice. Plaquette traces and invariant tests are unchanged, so one tilt uses just the product of \(k_s(A_e U_e^{-1})\) against \(\nu_b\), renormalized (GUIDE:48–69). In particular at \(b=0\) each link mean is \(uU_e\). Each square trace \(x(A_p)\) has Haar mean zero and variance \(1/4\), and distinct squares have zero covariance by integrating a private link. The falsifier quotient there is \(4\cdot1536\,u^8\) by independence in the tilt, below \(1/16\) since \(u\le17/80< 2/9\) and \(16\cdot6144\cdot 2^8<9^8\). This tests the control only. At \(b=s\) the exact quotient is unknown here. **CITED** GUIDE:301–329,352–375 reports no sampled violation, used for direction only.

**PROVED.** Use one independent \(g\) for each copy, the same \(A\) in both. At \(b=0\) the one-copy mass is 1. In the two-copy integral first change gauge by the first field, leaving \(w=g^{-1}g'\). On each edge integrate \(A_e\) by the change \(A_e U_e^{-1}=B_e\). The two factors are \(k_s(B_e)\) and \(k_s(B_e U_e w_y U_e^{-1} w_x^{-1})\). Inversion symmetry gives \(k_s*k_s\) with coefficients \(d_n r_n^2\). Around one simple cycle each bivalent contraction cancels a dimension by matrix orthogonality, leaving \(r_n^L\chi_n(A_\gamma)\chi_n(U_\gamma)\) in one copy and \(r_n^{2L}\chi_n(U_\gamma)^2\) after Haar pairing. Thus the fundamental square sum in the second moment is \(4u^8\sum_p x(U_p)^2\), attaining the control quotient. This agrees with `cmtex-slab-check.md:24–34,44–48` (Claude Fable 5.2) and the GUIDE:377–399. I do not redo the existing full Haar bound.

**PROVED, junction check.** At identity transports the length-\(1,3,3\) paths with labels \(1,1,2\) reduce to \(\chi_1,\chi_1/4,\chi_2/9\) of the relative endpoint variable by convolution. Since \(\chi_1^2=1+\chi_2\), the integral is \(1/36\). The dimensions give \(2^4 3^3/36=12\). Consequently the contributions with identity transports are \(12u^4 r_2^3\) before pairing and \(12u^8 r_2^6\) in the Haar second moment. For arbitrary transports the two remaining vertex averages are rank-one projections because the invariant multiplicity is one by the same integral. The trace of their product with intervening unitaries has modulus at most one. This verifies the distinction in Astra's `gap-cells-repair-astra62.md:42–60` and Fable's `cmtex-slab-check.md:69–73`. A restriction to cycles of odd labels alone would lose this term.

## A spatial estimate at the requested coupling

**PROVED below.** Put
\[
 q_p(A)=1+\sum_{n\ge1}r_n^4\chi_n(U_p)\chi_n(A_p),\qquad
 P=\prod_p q_p,\qquad R=Q_U/P .
\]
Here \(q_p\) is the exact vertex average restricted to that square, hence strictly positive. The two-copy log excess for \(P\) is less than \(243/10000\) on the *actual spatial measure*, uniformly in \(U\). This sums all labels on individual squares in each copy, including the product's disconnected contributions, distant spatial correlations and higher cumulants. It does not assert independent plaquettes. The exact remainder will include the correction for multiplying squares with common vertices and the junction above. This choice is motivated by the GUIDE:409,419–426. The same price also works for \(P=\exp(\sum_p4u^4 x(U_p)x(A_p))\) by the response estimate below with the indicated change of switch.

### Walk expansion of the spatial partition function

**CITED method.** I specialize and modify the two-colour argument in Astra's `gap-walks-push-astra62.md:71–143` and Fable's `gap-effkp-fable.md:45–64`, with the strand projector of rows 2097/2101 and colouring idea of Carbon and Neon. The selection, short counts and prices here are for the three-dimensional spatial measure. For the connected logarithm I use the Kotecký–Preiss argument of Sussman and Alpoge, text authored with Claude and Codex, outline 1236–1347 (chunk-01:127–140, obligations:39–43).

**PROVED.** Let \(t_p\) be positive spatial couplings. Divide each exponential by \(\Phi(t_p)=\int e^{t_p x}\). At fixed face labels \(n_p\ge0\) set \(K=\sum n_p\), \(F=\#\{p:n_p>0\}\). Write \(I(n)=\int\prod_p\chi_{n_p}(A_p)\,dA\). Use as polymers nonempty labelled supports connected by sharing physical links, of activity \(z=I(n)\prod_{p:n_p>0}d_{n_p}r_{n_p}(t_p)\), excluding one another on those links. The partition function after division by \(\prod\Phi\) is exactly the sum of products on compatible sets by independence. At each used link the total label is even (change sign), and at least two distinct faces are used (integrate one nonconstant character), or the integral vanishes.

Select a link parallel to axis \(i\) if its other two coordinates have **different** parity. Write \(C\) for sites with all coordinate parities equal, \(D\) for the other sites. A square has exactly one \(C\) corner. The two links opposite that corner are selected and meet at a \(D\) site. A \(D\) site has four selected links, in the two directions of its majority parity. Define \(G\) on selected links with a graph edge per square joining its two selected links. It is simple, 4-regular, the union of one \(K_{2,2}\) at each \(D\) site, with its two parts the two axes. Two such pieces share at most one graph vertex. Colour a selected link parallel to \(i\) by its coordinate parity along \(i+1\) cyclically. At a \(D\) site the two represented axes have opposite colours, so \(G\) is bipartite. Reflections, axis permutations and translations by vectors with all three parities equal act transitively on directed graph edges (specify the minority axis, ordered majority axes, signs and site). There are 1536 unoriented graph edges.

**PROVED, bound for fixed labels.** Suppose
\[
    r_1(t_p)\le r,\qquad (2/3)t_p/4\le r
\]
for every face. Then
\[
 |z|\le\sum_W\prod_\ell \frac{(4r^{|\ell|}/p_\ell)^{h_\ell}}{h_\ell!}.
 \tag{1}
\]
Here \(W\) is a multiset of unoriented cyclic non-backtracking walks in \(G\) with traversal counts \(n_p\); \(h_\ell\) counts copies and \(p_\ell\) is repetition of the primitive word. Every traversal marks the two unselected physical sides of its square modulo two. Only multisets with total mark zero are required by the parity test.

For clarity, orient every physical link from even to odd coordinate sum (invert the corresponding background link too), and hold the unselected links fixed. Each face character is that of \(g_i B g_j^{-1}D'\) on the symmetric \(n_p\)-th power of the doublet, by choosing its orientation, with fixed unitary transports. Use the doublet's invariant alternating form \(\epsilon\), a unitary identification with the dual, to treat reversed factors. For \(2s\) doublet ends the vertex Haar projector is
\[
  \frac{1}{(s+1)!}\sum_{\text{pairings }M}
            |\epsilon_M\rangle\langle\epsilon_M|
\]
where \(\epsilon_M\) is the product of **unnormalized** alternating tensors. Indeed on one quaternion matrix \(g\), \(\int g_{ab}g_{cd}=\epsilon_{ac}\epsilon_{bd}/2\) by invariance and determinant one. For \(2s\) entries, Gaussian Wick contraction of the four real coordinates divided by the radial moment \(4\cdot6\cdots(2s+2)\) gives the displayed coefficient, since each Gaussian pair gives \(2\epsilon_{ac}\epsilon_{bd}\). This follows by differentiating the standard Gaussian generating function and integrating the radial density proportional to \(r^3e^{-r^2/2}\). Both sides of each strand block are symmetrized, killing pairs within that block. Thus a pairing cannot immediately retrace a graph edge.

Expand the two symmetrizers on each edge as independent uniform permutations. The two index circuits on the two sides of the pairing tensors are read by following the pairs with the respective permutations across the edges. Each circuit traces a product of unitaries, including possible alternating forms and transposes, of modulus at most 2. For fixed pairings the product of the two averages of \(2^{\#\text{circuits}}\) is bounded by the average of \(4^{\#\text{circuits}}\) by Cauchy–Schwarz (the two permutation laws coincide). Relabel at one end of each edge to absorb the permutations in the sum over pairings. For fixed \(W\) the number of tuples is at most \(\prod n_p!/\prod_\ell p_\ell^{h_\ell}h_\ell!\). Assign traversal slots bijectively and divide by rotations preserving the word and by permutations of equal components, all acting freely on assignments.

Put \(y_p=t_p/4\). The series for \(I_m\) gives
\[
 d_n r_n(t_p)n!/2^n
   = y_p^n A_{n+1}/A_1\le r_1(t_p)y_p^{n-1},\quad
 A_j=\sum_{l\ge0}\frac{(t_p/2)^{2l}j!}{l!(j+l)!}
 \quad(n\ge1),
\]
since \(A_j\) decreases. The projector denominators supply \(2^{-K}\prod_v 2^{s_v}/(s_v+1)!\) over used vertices, where \(s_v\) counts visits. Each last factor is at most \((2/3)^{s_v-1}\). The number of used vertices is at most \(F\), by the distinct-face test. This pays \(K-F\) factors of \(2/3\), proving (1). The same argument works with any nonnegative upper bounds on the individual character coefficients that obey this last price comparison.

### Counting spatial walks

**PROVED.** Fix a directed edge \(f\) of \(G\). Let \(C_m\) count cyclic non-backtracking words of length \(m\) starting with \(f\), and \(C_m^h\) those of mark \(h\). For zero mark the count is independent of \(f\). The needed short bounds are
\[
 C_4=1,\quad C_6=2,\qquad
 C^0_4=0,\quad C^0_6=2,\quad C^0_8=1,\quad C^0_{10}\le30.
\]
There are no odd lengths or length two. To see the first two counts, split a word into runs in the \(K_{2,2}\)'s. A word in one piece just goes round its square. With more than one piece the successive changes make a closed physical walk along selected links. A reversal there costs a run of at least four instead of one. The selected physical graph has no square, since each geometric square uses only two selected links. A two-step physical walk has two reversals, and a four-step one has at least two (a lift has a tree as support). Consequently through length six the only other possibility is a six-step physical walk turning at every site. The minority parity axis at one site becomes one of the majority axes at the next, and a turn must use this axis. Starting with the two signed directions of \(f\), this forces the third axis and repeats the three axes in order. Closure forces the last three signs, leaving two choices for the third. These six links run around the cube omitting its opposite \(C\) corners. Its six faces occur once, of total mark zero. Each square word in a single piece has mark consisting of eight distinct unselected links, two at each of four \(C\) sites. This mark determines the word up to rotation and reversal. Indeed the two perpendicular links at each such \(C\) specify the square opposite the run site, hence that site.

For zero mark the squares traversed oddly form a binary two-cycle, by the selected-link and unselected-link parities. Here is the small-area argument in this geometry (cf. `gap-walks-push-astra62.md:79–91`). For one link-connected component cut between successive coordinate planes. A nonempty intersection consists of edges forming a binary cycle on a transverse square torus, so has at least four edges. Thus at area at most ten each axis has an empty cut. Cutting open, the component lifts, and at tight width \(l\) there are at least \(4l\) crossing faces and at least one transverse face at each extreme. For the latter, an extremal edge of a crossing face parallel to the cutting plane can have no second crossing face there, so needs a transverse one. Width zero would give a nonempty planar finite cycle of faces, impossible by an outermost edge. Hence every component costs at least six and there is only one. Width two forces exactly two unit square sections and one face at each end. At the middle the sections must agree by even incidence, so this is the straight double cube. Otherwise the component is a cube boundary by propagation on its six faces. There is no area eight.

A cube boundary induces a six-cycle in \(G\), with no chord since any two of those selected links in a common square determine a face of that cube. A word supported on it alone has equal traversal counts. There is no one-edge addition without a leaf or chord. At length ten with precisely that odd set the only possible enlargement is two distinct edges traversed twice, a two-step detour between vertices at distance two on the six-cycle, by bipartiteness and absence of leaves. Each original two-step segment admits at most one such detour by the four-cycle count. Contracting the three routes, the repeated route has to alternate with the others, so there is only one unoriented word per detour. For ten odd faces the double cube has selected degree two wherever used, thus at most one word. With empty odd set through length ten, minimum degree two, simplicity and bipartiteness on at most five edges force a four-cycle (an extra edge would be a leaf or chord). This gives only the doubled square at eight. By transitivity, the length-ten count per initial arc is bounded by \(10(6\cdot512+3\cdot512)/1536=30\), using six detours per cube and three double cubes per site.

**PROVED, long returns.** Use either the base directed non-backtracking matrix \(B\), or the lift recording the running parity at the tail of the arc and adding the traversed edge's mark at each step. Both have row and column sums three. In the lift, the entry of \(B^m\) returning to \(f\) with parity \(h\) from \(f\) at zero is \(C_m^h\). Let \(D_j\) bound the squared row norm of \(B^j\), also the squared column norm by reversal. With \(c_{2i}=C_{2i}\) in the base or \(C^0_{2i}\) in the lift, take
\[
 D_j=3^j+2\sum_{i=2}^{j-1}(j-i)3^{j-1-i}\,4c_{2i}.
\]
Indeed count ordered paths with equal last arc. Equal paths give the first term. In the other pairs remove their common prefix and suffix among the \(j-1\) interior arcs. The two different paths in the middle give a cyclic non-backtracking word, by reversing the second, of even length \(2i\) and zero mark in the lifted case. For prefix length \(d\) and suffix length \(e\), \(d+e=j-1-i\), there are at most \(3^d\) prefixes and at most \(4c_{2i}\) such words starting there. Of the four outgoing arcs after the two paths rejoin, at most two can serve both paths. There are at most \(2\cdot3^e\) choices to the end including the common terminal arc. This proves the bound. Splitting \(j\) steps off each end gives any entry at length \(m\ge2j\) at most \(D_j3^{m-2j}\) by Cauchy–Schwarz and the row and column sums. In particular the base \(D_4\) is 145 and the lifted \(D_4,D_5,D_6\) are bounded by \(97,347,1449\) respectively. The argument is on the period-eight graph throughout.

### Convergence with two derivatives to spare

**PROVED.** Set \(x_*=6/25,\ d=1-9x_*^2,\ r=212/1000,\ \theta=8/100\). In this paragraph only write \(v=x_*\). Price a walk by \(4v^{|\ell|}/p_\ell\). Define
\[
 A=v^4+2v^6+145v^8/d,\quad
 Z=2v^6+v^8+30v^{10}+1449v^{12}/d,\quad
 J=4v^4+16(97v^8+347v^{10}/d).
\]
The mass through a prescribed graph edge, counted with traversal multiplicity, is at most \(4A\), or \(4Z\) for zero mark. Indeed, rooting and orienting to the specified arc counts the multiplicity divided by the period repetition. There is no reversing symmetry since it would fix an edge with coinciding ends or a vertex with immediate reversal. The bounds now follow by summing the preceding returns. The unrestricted mass through a selected physical link is at most \(8A\) (four adjacent graph edges, divide by two). At an unselected link it is at most \(16A\) (four incident squares). For any *prescribed nonzero* mark the total walk mass is at most \(J\). Pick one unselected link in that mark. There is at most one length-four type, none at six, then use the two lifted bounds on the four incident squares.

Partition a zero-total-mark multiset into minimal nonempty zero-total-mark blocks by successive removal. Each block is physically link-connected. Start with any walk, and until the current mark vanishes take another walk covering a prescribed link in that mark with odd multiplicity. This is possible by zero total mark, and minimality prevents early termination. The last walk for a nonsingleton must realize the precise remaining mark. Thus the total block mass rooted at a graph edge with traversal multiplicity (retaining the internal factorials until rooting) is at most
\[
 B_*=4Z+\frac{4A J}{1-16A}.
\]
For this counting argument price a block by the product of its walk prices. For each possible initial type with multiplicity on the root edge, take it once as initial type and count its traversal multiplicity, choosing the remaining order deterministically. If there are \(j\) identical initial walks in a block, rooting any of those gives an additional \(j\) for the marked sum. **To retain this multiplicity, use the internal factorial** \(1/\prod h_{\ell,\mathrm{block}}!\) in the block price, which pays this \(j\). Equivalently, drop the remaining factorials only *after* singling out one occurrence. The mass through a physical selected or unselected link is at most \(2B_*\) or \(4B_*\), respectively. These are below \(s_*=7/1000,\ u_*=14/1000\) (`Prices.lean`, `walkPrices`). For a collection of blocks use also the factorial denominator for equal blocks. This is legitimate because
\[
  \prod_{\mathrm{blocks}}\prod_\ell h_{\ell,\mathrm{block}}!
     \ \prod_{\mathrm{block\ types}}j_{\mathrm{type}}!
     \le\prod_\ell h_\ell! .
\]
The quotient counts partitions of distinguishable copies into the specified block multiset.

For a polymer \(X\) let \(N_s,N_u\) count its used selected and unselected physical links and put \(c(X)=s_*N_s+u_*N_u\). Both counts are at most \(F\), since every square has two links of each kind and each used link sees at least two distinct faces. Then
\[
    r^K e^{\theta K+2c(X)}\le v^K .
\]
Indeed \(w=\theta+2(s_*+u_*)\) satisfies \(r[1+w+w^2/(2(1-w))]<v\) (`treePrices`), and the bracket bounds \(e^w\) termwise.

To pay for connectedness, plant a block. Process reached links once each in a fixed order among those pending. At each selected (respectively unselected) link choose the multiset of further blocks first revealed there, paying their product divided by multiplicity factorials times \(e^{-s_*}\) (respectively \(e^{-u_*}\)). The sum of choices is at most one by the exponential series. Finish when there is no pending link. Every connected multiset with a specified plant is recovered, and the record determines it. Equal unplanted copies are discovered together. The planted type saves its copy multiplicity, as required when weighting by the sum of traversal counts of the root square. Thus (1) gives
\[
 \sum_X n_p(X)|z_X|e^{\theta K(X)+c(X)}\le B_*,
\qquad
 \sum_{X\ni e}|z_X|e^{\theta K(X)+c(X)}
       \le\begin{cases}s_*&e\text{ selected},\\u_*&e\text{ unselected}.\end{cases}
 \tag{2}
\]
Here \(X\ni e\) means using the physical link. The union discount is exactly \(e^{-c(X)}\), hence the two copies of \(c(X)\) in the preceding price comparison. One may first bound all walk lengths and multiplicities and then take increasing limits.

For clarity, (2) holds with \(|z_X|\) replaced by any nonnegative majorant \(\widehat z_X\) satisfying (1) on admissible labels and zero otherwise. In the formal logarithm, the coefficient on an ordered list \(X_1,\ldots,X_j\) is \(1/j!\) times the alternating sum over connected spanning subgraphs of the incompatibility graph, including incompatibility with an identical copy. This follows by expanding the product of \(1-\mathbf1_{\rm incompatible}\) and factoring graphs into connected components. Order the edges. Toggling the first edge whose ends are joined by smaller occupied edges preserves components and pairs off opposite signs. All survivors are trees, since a cycle makes its largest edge eligible. The rooted tree sum with one root fixed and weight \(e^{\theta K}\widehat z\) on nonroots is at most \(e^{c(\mathrm{root})}\). In fact the height-zero bound is 1 and at the next height one exponentiates the sum over incompatible children of their weights times the previous bound. The exponential gives the factorials for unordered child lists and distributing nonroot labels gives \(1/(j-1)!\). Equation (2) bounds this exponent by \(c(\mathrm{root})\). This proves absolute convergence, and exponentiating recovers the partition function by the formal identity, first scaling the activities inside the unit disc and then using continuity at one. For positive real integrals the real logarithm is therefore the connected series. Denote absolute connected terms with the majorants, including their list factorials, by \(M\), and let \(K,n_p\) now be totals on each list. Rooting at one traversal yields
\[
       \sum M n_p e^{\theta K}\le B_*<7/2000,
 \qquad \sum M K e^{\theta K}\le1536\cdot7/2000 .
 \tag{3}
\]
No connected weight was assumed positive.

### Applying the bound to both copies

**PROVED.** For each face write \(h_p=q_p-1\). Switch it independently in the two copies using \(1+\lambda h_p,\ 1+\mu h_p\), \(0\le\lambda,\mu\le1\). These factors are positive. For character series let \(\preceq\) denote domination in absolute value coefficient by coefficient. Domination multiplies because \(\chi_i\chi_j=\sum_{l=0}^{\min(i,j)}\chi_{i+j-2l}\), obtained by summing geometric eigenvalue strings. Put
\[
 a=73/10000,\quad t=b+2a,\quad g=1007/1000,\quad
 V(w)=w/(4+w^2/(6+w^2/8)).
\]
The recurrence gives \(r_1(w)\le V(w)\), by writing each successive Bessel ratio as \(w/(2j+w I_{j+1}/I_j)\) for \(I_j/I_{j-1}\), and bounding \(I_4/I_3\le w/8\). Also \(r_1(w)\ge w/(4+w^2/6)\). In particular \(4u^4<a\) (`facePrices`).
We have
\[
 h_p\preceq e^{a x}-1\preceq a x e^{a x}.
\]
Indeed \((n+1)r_n^4\le (2u^4)^n/n!\) for \(n\ge1\). At \(n=1\) equality holds, and the ratio after multiplying by \(n!\) from \(n\) to \(n+1\) is at most \((b/2)^4/(n+2)^3\le 2u^4\) by the lower bound just given. Use the top label in \(\chi_1^n\). For the alternative exponential choice of \(P\), use \(e^{\lambda 4u^4 x(U_p)x}\) in place of \(1+\lambda h_p\) and likewise for \(\mu\). Its positive-order part and first switch derivative have the same majorants.

Let \(B_n\) be the face coefficient of \(\chi_n\) in \(e^{b x}\) times both switches, divided by \(\Phi(b)\), let \(m=B_0\), and \(H_n(w)=\int e^{w x}\chi_n\). The product bounds give
\[
 |B_n|\le H_n(t)/\Phi(b),\qquad
 |\partial_i B_n|\le aH_n'(t)/\Phi(b),\qquad
 |\partial_{12}B_n|\le a^2H_n''(t)/\Phi(b)
\]
for \(i=1,2\), by multiplication with the majorants \(e^{2ax}, ax e^{2ax}, a^2 x^2e^{2ax}\), respectively. The change from the unswitched product is majorized by \(e^{b x}(e^{2ax}-1)\) before division. Hence \(m\ge 2-\Phi(t)/\Phi(b)\). Since \(\Phi'/\Phi=r_1(w)\le w/4\), setting \(\delta=2at/4\) gives
\[
 \frac{\Phi(t)}{\Phi(b)}\le e^\delta\le\frac1{1-\delta},\quad
 m\ge\frac{1-2\delta}{1-\delta}>0.996,\qquad
 \frac{\Phi(t)}{\Phi(b)m}\le \frac1{1-2\delta}< g .
\]
Here and below terminating decimals denote rationals.

For the needed derivative estimates, \(H_n(w)\) is a positive constant times \(w^n A_{n+1}(w)\) in the series of (1). Thus
\[
 (\log H_n)'= n/w+v_n(w),\quad v_n=I_{n+2}/I_{n+1},\quad
 0\le v_n'(w)\le 1/(2n+4).
\]
Indeed \(A_{n+1}\) is the moment generating function of one coordinate of a uniform unit vector in dimension \(2n+4\). Its even moments follow by dividing the one-coordinate Gaussian moments by the radial moments, giving the stated series. Its log second derivative is a variance. Moreover \(v_n/w\) is the weighted mean of \(1/[2(k+n+2)]\) with weights the positive terms of \(A_{n+1}\) indexed by \(k\), by differentiation. That mean decreases with \(w\), since its derivative is \(2/w\) times its covariance with \(k\), nonpositive by pairing two independent indices. This gives the upper bound, in particular \(\operatorname{Var}_{k_b} x\le1/4\).

For the local mass, the mixed derivative of \(\log m\) equals \(\operatorname{Var}_{k_b}(h_p)/m^2\), directly from \(m=1+(\lambda+\mu)\mathbb E h_p+\lambda\mu\mathbb E h_p^2\). The part of \(h_p\) above the fundamental has sup norm at most
\[
 \sum_{n\ge2}(n+1)^2 r_n^4 \le
   9[(b/2)^2/6]^4/(1-1/100)<8\cdot10^{-6},
\]
using the adjacent-ratio bound and `squareTail`. By the triangle inequality for centered \(L^2\) norms the standard deviation of \(h_p\) is at most \(a/2+8\cdot10^{-6}\). Therefore \(|\partial_{12}\log m|\le0.254a^2\). The exponential switch gives the same estimate with \(0.25\) by the variance bound at the shifted coupling. Also \(|\partial_i\log m|\le agt/4<0.22a\).

At \(n\ge1\) take the normalized coefficient \(c_n=B_n/m\) and its constant majorant \(C_n=g d_n r_n(t)\). These satisfy (1) with \(r=0.212\) by `facePrices`, since only one \(g\) per occupied face is needed. The derivative majorants give
\[
 |c_n|\le C_n,\quad
 |\partial_i c_n|\le C_n a(1.53n),\quad
 |\partial_{12}c_n|\le C_n a^2[(1.53n)^2+0.51].
\]
In fact \(H_n'/H_n\le n/t+t/6\), \(H_n''/H_n\le(n/t+t/6)^2+1/4\), and differentiating \(1/m\) adds \(0.22\) inside the linear factor and \(0.254\) to the constant in the mixed bound. See `derivativePrices`. No division by a possibly zero \(B_n,\ n>0\), is used.

For each connected list, take \(\widehat z=|I|\prod C_n\) in (3). By the product rule its mixed derivative in absolute value is bounded by \(M a^2[(1.53 K)^2+0.51 K]\), where the number of occupied face occurrences is at most \(K\). These series and their first derivatives converge uniformly by (3). Integrating the mixed derivative of the whole logarithm over the unit square cancels both single-copy terms and every copy-independent term. With \(K e^{-\theta K}\le1/(e\theta)\le75/16\) by \(e>8/3\), this proves
\[
 0\le D(P):=\log\frac{\nu_b(P^2)}{\nu_b(P)^2}
 \le 1536a^2\left[0.254+\frac7{2000}
       \left(1.53^2\frac{75}{16}+0.51\right)\right]
 <\frac{243}{10000} .
 \tag{4}
\]
The lower bound is Cauchy–Schwarz. The last strict comparison is `fullSquare`. This includes the spatial normalization \(Z_0\) and has no small-\(b\) extrapolation.

**PROVED, remaining price.** Define \(\rho_j(dA)=P^j\nu_b(dA)/\nu_b(P^j)\). With the exact \(R=Q_U/P\),
\[
  D(Q_U)=D(P)+\log\rho_2(R^2)-2\log\rho_1(R).
 \tag{5}
\]
Thus \(382/10000\) suffices for the final two terms together. This splitting is algebraic. In particular one cannot replace \(\rho_1\) by \(\rho_2\), nor discard a cross term on grounds of sign.

## Paying the first nonsquare term at full spatial coupling

**PROVED below.** Let
\[
 H_6=4u^6\sum_{\gamma:\,|\gamma|=6}x(U_\gamma)x(A_\gamma)
\]
over unoriented simple cycles. This includes *all* 11264 cycles of the GUIDE:377–399. Write
\[
 F(\tau)=D(P R^\tau).
\]
The part of \(F'(0)\) linear in \(H_6\) is exactly \(2(\rho_2H_6-\rho_1H_6)\). Here \(\log R\) begins with \(H_6\) in a formal expansion where the factor \(r_n(s)\) in the temporal kernel is marked by \(z^n\) (the spatial action stays fixed). Indeed nonzero one-copy terms have no leaves, and up through six edges the only supports are cycles. A four-cycle allows no chord or extension by one edge, and on five vertices six edges would require \(K_{2,3}\). Two distinct sites have at most two common neighbours, by the coordinate steps. The square terms cancel against \(P\), and products of nonconstant terms first enter at order eight. No convergence of this formal log at \(z=1\) will be used.

**PROVED, choosing the links for one insertion.** The definition of \(C\) can be translated, giving four choices according to the opposite parity pair. A simple six-cycle in two axes bounds a domino. In three axes it lies in one cube, uses each axis once in each direction and misses two vertices of opposite parity by bipartiteness. An adjacent omitted pair leaves a unique bent domino boundary (two faces with common edge), and an opposite pair leaves a skew cycle. In the adjacent case the four vertices of degree two in the remaining graph force the cycle, in the opposite case all six have degree two. This gives \(6+12=18\) dominos and 4 skew cycles per site. For a domino, select the common link by a choice of \(C\). Exactly two selected links survive on the boundary, joined in \(G\) by a specified two-step path \(P_2\) across the two faces. For a skew cycle choose \(C\) so neither omitted vertex is in \(C\). The two selected links on the cycle are opposite in the six-cycle of \(G\) on the cube. Indeed they are what remains on deleting the four selected links through the two omitted opposite sites. The three faces at one omitted site give a three-step path \(P_3\) between them. Its endpoints are not adjacent since that six-cycle is induced. In either case the insertion joins the two endpoints as one extra graph edge, called a chord here, and its four unselected links give the mark of the specified path (internal sides cancel). Both choices exist even across a periodic cut.

**PROVED, open path counts.** For a specified \(P_l\), \(l=2,3\), let \(P_l(v)\) and \(P_l^0(v)\) below denote power series *upper bounds* on the sums of \(v^j\) over non-backtracking paths of length \(j\) returning between its endpoints, respectively unrestricted and with the mark of the specified path. The same letter with argument means a bound, not the path itself. Set \(d(v)=1-9v^2,\ T(v)=1+12v^2/d(v)\). Coefficientwise one may take
\[
\begin{aligned}
 P_2(v)&=2v^2+16v^4+60v^6 T(v),\\
 P_3(v)&=5v^3+64v^5/d(v),\\
 P_2^0(v)&=v^2+2v^4+5v^6+144v^8 T(v),\\
 P_3^0(v)&=3v^3+5v^5+38v^7+576v^9/d(v).
\end{aligned}
\]
For the tails take the squared row sum of the length-\(i\) non-backtracking *vertex* kernel, on the base or on the parity lift. Identical paths give \(4\cdot3^{i-1}\). Two distinct ones with the same endpoint give a cyclically reduced core by deleting common initial and final segments, as before. At \(i=2\) the bound is \(12+4=16\), at \(i=3\) it is \(36+4\cdot4+8=60\) (see the prefix count below), and on the lift at \(i=4\) it is \(108+4\cdot8+4=144\). For a core shorter by two, a common last step gives at most two choices after the core. For a common first step the count is the same by reversing both paths and using transitivity, or directly by excluding the two core directions at the first junction and summing over the incoming step. More explicitly, over the four possible incoming steps, each oriented core at a fixed junction forbids two specific directions. The two common-end cases together contribute **four** times the number of oriented cores at the vertex. Splitting at length \(2i\) bounds that entry by the squared row bound by Cauchy–Schwarz, with a multiplier \(4\cdot3^{k-1}\) for a middle segment of length \(k>0\) by its row and column sums. This proves the indicated tails.

For the short entries concatenate with the specified path and cancel at the two junctions to get a cyclically reduced word. Empty reduction requires the identical path in reverse. A nonempty core of length \(m\) still containing a specified step has at most \(C_m\) choices (or \(C_m^0\) with the mark constraint), for each way of assigning the number of cancellations to the ends. At length two returning along \(P_2\) there is the reverse and at most one other path by the four-cycle count, and only the reverse has zero combined mark. At length three against \(P_3\) there are at most \(1+2+2\cdot1=5\), at most \(1+2\) of zero combined mark. For \(P_2\) at return lengths four and six with the mark constraint take 2 and \(1+2\cdot2\). For \(P_3\) at lengths five and seven take \(1+2\cdot2\) and \(30+2\cdot1+3\cdot2\). If all specified steps cancel, any nonempty residual in these cases has length at most four, impossible at zero mark.

### A marked connected sum

**PROVED.** I give a second counting rule to control the first length moment with an insertion. It will use the same blocks as (2). Bound the connected logarithm termwise by trees on **blocks** with a factor 2 per tree edge and requiring a physical link meeting at each edge.

Here are the factorial details. Start with the ordered list of polymers, use the tree inequality for its incompatibility graph, and expand each activity majorant into multisets of blocks, with the factorial denominators above. Within a polymer these blocks are connected by links, so one can charge a spanning tree of them. For each tree edge between polymers choose two meeting blocks, one on each side. Summing over all such trees and pairs majorizes the original count. With \(d\) blocks in total, make them labelled with divisor \(d!\). This gives precisely the unordered multiset factors within each polymer and the list divisor, since distributing labels among the groups gives the multinomial coefficient and permuting the groups cancels the list divisor. The decorated tree on the \(d\) labels now specifies the groups by deleting its edges between groups. Summing over the two possible decorations gives \(2^{d-1}\). This remains valid with a distinguished traversal, whose root label can be fixed with divisor \((d-1)!\). Overcounting invalid unions is harmless here, after the weight (1) has been assigned.

For a block with ordinary length \(k\), the numbers of used selected and unselected links are at most \(k,k\). The first follows by visits, the second by zero mark. With one chord and \(k\) ordinary steps they are at most \(k+1,k+2\). The factor \(4r^{|\ell|}\) in (1) is replaced on the inserted walk by \(r^k\) if it has \(k\) ordinary steps. Indeed the normalized trace \(x=\chi_1/2\) gives a price \(1/4\) in place of one \(r\), and the factor 4 cancels it. The proof of (1) uses only the two selected links, so the longer unselected transports make no difference. The step has its own identity even if parallel to another edge. On an ordinary support with the extra six-cycle, \(K-F\) for ordinary faces still bounds the required repeat discount from below in the following sense. With \(K+1\) total visits and at most \(F+1\) used vertices, the number of excess visits is at least \(K-F\).

Use the rational series \(A(v),Z(v),J(v),B_*(v)\) of (2), and let
\[
 Y(v)=J(v)/(1-16 A(v)),\qquad
 G_l(v)=P_l^0(v)+P_l(v)Y(v).
\]
This bounds the block containing a specified insertion. Either its walk already has zero mark or one must add a sequence ending in a prescribed nonzero mark. The earlier bounds hold coefficientwise, so also bound derivatives in \(v\) with nonnegative coefficients. For ordinary blocks the total mass at a given physical link is at most \(2B_*(v)\) **for either kind of link**. Indeed the sum of lengths of blocks with their prices is at most \(1536 B_*(v)\) by rooting at a graph edge. There are 768 links of each kind and the symmetry group is transitive on each kind. Use the actual multiset of all minimal blocks, invariant under this group, and the two link counts \(k,k\). The derivative version follows in the same way.

Set \(v=27/125,\ \sigma=3/1000,\ M_1=24/1000\), and write a dot for \(v\partial_v\). Then
\[
 r e^{4\sigma}\le v,\quad
 2 B_*<\sigma,\quad 2\dot B_*(1+4 M_1)< M_1
 \quad\text{(`Chords.lean`, `atRadius`).}
\]
An ordinary rooted block tree through a given root link, at price \(r\) and with the factor 2 on every connecting edge, has mass at most \(\sigma\) and first total length moment at most \(M_1\). In fact if the bounds hold up to height \(d\), summing unordered children at a block of length \(k\) costs at most \(e^{4k\sigma}\) by the two link counts. Counting the length at the root or in a child tree costs a further \(k(1+4M_1)\) by marking one child in the exponential. This proves the induction from empty child lists, and the limit follows by positivity. The root with one chord similarly has total ordinary length moment at most
\[
 e^{6\sigma}\big[(1+4 M_1)\dot G_l+6 M_1G_l\big]<0.18
 \tag{6}
\]
by `chordMoments` using \(e^{6\sigma}\le1/(1-6\sigma)\).

To identify the quantity bounded, insert \(1+\epsilon x(A_\gamma)\) with \(\epsilon^2=0\) in the spatial integral. In its log the coefficient of \(\epsilon\) is precisely the tilted expectation of \(x(A_\gamma)\). Ordinary mass factors \(m\) cancel. The connected series with one chord computes this coefficient: the rooted estimate just proved bounds the one-chord series absolutely (also for the zeroth moment by the same child bound). Equivalently expand the exponential identity through first order with a scalar on ordinary activities, pass to the endpoint by absolute convergence and divide by the positive constant term. This justifies the use of a marked series without any assumption of uniform convergence for arbitrary numbers of insertions. The bound (6) applies with the majorants \(C_n\) from (4). Holding \(\lambda=1\) and differentiating in \(\mu\) costs at most \(1.53aK\) per list by the derivative estimate there, where \(K\) excludes the chord. The normalizations at \(\mu=0,1\) are exactly those for \(\rho_1,\rho_2\). Consequently, by integration,
\[
  |2(\rho_2 H_6-\rho_1 H_6)|
 \le 2\cdot11264\,(4u^6)\,1.53a\cdot0.18
 <141/10000
 \tag{7}
\]
(`price6`). The estimate is linear in the six-cycle insertions but to **all orders in the spatial faces and the square weights**.

## All powers of the fundamental six-cycles

**PROVED in this section.** The following is an estimate for a specified part of the exponent, with both switches fully on:
\[
          D(Pe^{H_6}) < \frac{554}{10000}.
 \tag{8}
\]
It treats the interference in (7) and the whole remaining centered exponential of \(H_6\), with no sign restriction on \(x(U_\gamma)\).

**PROVED, reduction to four augmented graphs.** Average over the four choices of \(C\) above. For each choice form \(H_C\) using only the good chords, multiplying the domino coefficients by 2 and the skew coefficients by \(4/3\). Each domino's common link is selected twice. Each skew cycle is good for three choices, since the omitted opposite pair can be in \(C\) in exactly one choice. Thus the average is \(H_6\). Jensen below and above gives
\[
 D(Pe^{H_6})\le D(P)+2(\rho_2H_6-\rho_1H_6)
   +\operatorname{avg}_C\left(\log \rho_2 e^{2H_C}-2\rho_2 H_C\right).
 \tag{9}
\]
Indeed \(\log\rho_1 e^{H_6}\ge\rho_1 H_6\), and the log moment generating function is convex by Hölder. This is why only one selection at a time needs to represent all inserted loops.

There are 4608 good dominos, one for each unoriented non-backtracking two-step path of \(G\) (take the two faces through the common selected link), and 1536 good skews, three per cube. The latter chords each have two three-step representatives with the same mark, by taking the complementary paths on the cube. No such representative is used twice: its three faces at the omitted site determine the cube and the omitted pair. The selected degree counts of the two chord types are 12 and 4, by transitivity. The new character argument is a word with two selected links, joined by fixed unselected transports after conditioning. These links are traversed in opposite signs since every face has selected signed sum zero, which adds over the oriented two-face or three-face filling. Thus as in (1) after replacing an inverse doublet by its transposed alternating conjugate, the column indices of the two variables are joined on one side and the row indices on the other. This also explains why the two index circuits in the symmetrizer argument stay separate. Thus the proof of (1) continues to apply on the multigraph, retaining a distinct identity per insertion. Two different parallel edges can form a two-step walk. The prohibition is only on reversing on the very same graph edge.

Write \(b_c\) for the signed coefficient of \(x(A_\gamma)\) in \(2H_C\); put \(y_0=31/100000\). Then \(|b_c|/4\le y_0\) or \((2/3)y_0\) by `price6`. After taking out \(\Phi(b_c)\), a chord traversal can be charged that respective price: \(d_n|r_n(b_c)|n!/2^n\le(|b_c|/4)^n\), also for negative couplings by sign change. At a selected link, the excess-visit discount for the ordinary faces is still sufficient by the total distinct-face test, counting chords as additional faces. The normalized spatial factors are those in (4) at \((1,1)\).

### Path estimates on the augmented graph

**PROVED.** In this section use the following sharper entries for \(P_l,P_l^0\) in (6), writing \(Z_l=P_l^0\):
\[
\begin{aligned}
 P_2(v)&=2v^2+4v^4+60v^6 T(v),\\
 P_3(v)&=4v^3+31v^5+240v^7/d(v),\\
 Z_2(v)&=v^2+2v^4+5v^6+144v^8 T(v),\\
 Z_3(v)&=2v^3+5v^5+38v^7+576v^9/d(v).
\end{aligned}
\]
For \(P_2\) at four, reduce against the two-step path. There are at most two six-cycles and at most one square for each of two end cancellations. For \(P_3\) at three, the full three-step path can lie in only one six-cycle: those are cube boundaries and the specified three faces determine the cube. This saves one in both entries at three. At five split two and three steps, using \(\sqrt{16\cdot60}<31\). At seven and up split three steps off both ends. This proves the sharpened entries. Continue to write \(G_l=Z_l+P_lY\) with these entries for the rest of the proof.

Set
\[
 v_1=0.218,\quad v_2=0.24,\quad v_3=0.26,\quad
 y=0.000325,\quad D_*=(12+4\cdot2/3)y,\quad R_*=2D_* .
\]
At counting radius \(v\) give each ordinary traversal weight \(v\), each domino chord \(y\), and each skew chord \(2y/3\). Write \(\langle F_l\rangle=(9F_2+2F_3)/11\) for the chord-price average, since \(4608:(2/3)1536=9:2\). The factor 4 times the total chord prices per 768 selected links is \(R_*\). For a specified oriented chord remove that occurrence and read the return between its endpoints. We need paths using at least one further chord. We may allow all transitions at the joins to these further chords except where a prohibition is specifically invoked.

Here are the bounds for these returns, unmarked and at the required mark, respectively:
\[
\begin{aligned}
 L(v)&=1+4v/(1-3v),\qquad
 \alpha=(1+v^2)/(1-3v^2),\quad \beta=(1-v^2)/(1-3v^2),\\
 D_0(v)&=1+4v^4+60v^6 T(v),\\
 X(v)&=\frac{D_*[\alpha D_0+\beta\dot D_0]}{1-D_* L(v)},\\
 X_2(v)&= y(K_2-1)+X(v)D_*L(v),\\
 X_3(v)&= y(K_3/3-2/3)+X(v)D_*L(v).
\end{aligned}
 \tag{10}
\]
The dot differentiates only in \(v\) and includes the factor \(v\). Define \(M_l(i)=(\alpha+i\beta)Z_l+\beta\dot Z_l\). Then
\[
\begin{aligned}
 K_2&=v^{-2}M_2(-2)+2 M_2(0)+9v^2 M_2(2),\\
 K_3&=v^{-3}M_3(-3)+2v^{-1}M_3(-1)+6v M_3(1)+27v^3 M_3(3).
\end{aligned}
\]
To verify (10), let \(N_j\) count ordinary non-backtracking paths between vertices at length \(j\), either on \(G\) or its parity lift, \(N_0=I\), and put \(N=\sum_j v^jN_j\). With \(A_G\) the ordinary adjacency, \(N_2=A_G^2-4I\) and \(N_{j+1}=A_G N_j-3N_{j-1}\) for \(j\ge2\) by removing initial reversals. Hence
\[
 N=(1-v^2)(I-v A_G+3v^2 I)^{-1},\qquad
 N^2=\alpha N+\beta\dot N .
\]
The second identity follows by differentiation, and all series converge for \(v<1/3\) by the row sum \(L(v)\). Each diagonal of \(N\) is bounded coefficientwise by \(D_0\) from the four-cycle and vertex split counts. For weighted chord adjacency \(J_c\), its operator norm is at most \(D_*\) by row and column sums. The contribution with \(m\ge1\) additional chords is bounded by the corresponding entry of \(N(J_c N)^m\), at most
\[
 [\alpha D_0+\beta\dot D_0]D_*(D_* L(v))^{m-1}
\]
by the squared row norm of \(N\). Sum to obtain \(X\), or \(XD_* L\) for \(m\ge2\). This uses positive real evaluations, with no assertion of coefficientwise domination by an operator norm.

For exactly one additional chord at specified mark, \(J_c\le y(N_2+N_3/3)\) entrywise in the lift, by the two representatives for each skew. The endpoint parities retain only the term of the correct parity. In \(N N_l N=N_l N^2\) write \(s_j=(\alpha+j\beta)v^j\) for the coefficients of \(N_j\) in \(N^2\). The coefficient of \(N_j\) after multiplication by \(N_2\), for \(j\ge2\), is \(s_{j-2}+2s_j+9s_{j+2}\), and after \(N_3\), for \(j\ge3\), it is \(s_{j-3}+2s_{j-1}+6s_{j+1}+27s_{j+3}\). These follow by the displayed adjacency recurrence: with \(k\) initial cancellations at a join one gets \(2\cdot3^{k-1}\) choices for \(0<k<l\) when neither side is exhausted, and \(3^l\) for an exhausted prefix of length \(l\) with a nonempty residual. At zero cancellations there is one choice. Smaller \(j\) cannot reach the endpoints. All coefficients in these expressions at fixed \(v\) are positive. Applying the marked path bounds gives \(K_l\) as displayed. Finally the actual chord adjacency includes the forbidden direct reversal on the removed chord with no ordinary step. Subtract its counting weight \(y\) or \(2y/3\) after majorizing the unrestricted entry. This proves (10).

### Rooted blocks and trees with additional chords

**PROVED.** The following argument retains the other occurrences of the very same chord. Write \(A,J,Y,B_*\) as in the ordinary block calculation, evaluated at the indicated argument \(v\). For \((v,w,f)=(v_1,v_2,4)\) or \((v_2,v_3,5)\) put
\[
\begin{aligned}
 \Omega(v)&=R_*\left(2\langle\dot P_l(v)\rangle+4\langle P_l(v)\rangle
                         + f X(w)+4X(v)\right),\\
 \Delta Y(v)&=\frac{J(v)+\Omega(v)}{1-16A(v)-\Omega(v)}-Y(v),\\
 E(v)&=\langle X_l(v)\rangle+ X(v)Y(v)
              +(\langle P_l(v)\rangle+X(v))\Delta Y(v).
\end{aligned}
 \tag{11}
\]
The mass of walks with a chord meeting any prescribed unselected link is at most \(\Omega(v)\). To see this, sum over unselected links, then divide by 768 by transitivity (weights for this majorant depend only on type). With \(k\) ordinary and \(m\ge1\) chord steps a walk has at most \(2k+4m\) incidences at unselected links. Rooting at a chord counts it \(m\) times, with period factors as in (1). For \(m=1\) the result follows by the first two terms. For \(m\ge2\), \((2k+4m)/m\le k+4\), and \(k(v/w)^k\le f\). For the latter, \(k e^{-ck}\le1/(ec)\); take \(c=11/120+(11/120)^2/2\) or \(1/13\) from the log series, and \(e>8/3\). Thus one may estimate the actual path sum, with its nonnegative coefficients, at radius \(w\) for the factor \(k\), and use (10) there. The radius change avoids differentiating the operator norm bound.

The mass of blocks rooted at one chord, divided by four times its counting price and averaged over root chords, is at most \(\langle G_l\rangle\) for exactly one chord, and \(E(v)\) for at least two. Indeed if the initial walk includes a further chord and has zero mark, use \(X_l\). If it includes a further chord and needs only ordinary walks to finish, use \(XY\). If any further walk has a chord, in the ordered mark completion the last walk has price bound \(J+\Omega\), the intermediate ones \(16A+\Omega\). Retain the terms with at least one \(\Omega\) by subtracting \(Y\) **in the majorant**, giving \(\Delta Y\). The denominators are positive by `baseComparison`. Rooting before dropping internal factorials is essential to all these statements.

Use the two-decoration tree proof preceding (6) now with ordinary traversal price \(r\) and chord prices \(y_0,(2/3)y_0\). A block with \(k\) ordinary and \(m\) chord occurrences meets at most \(k+m,k+2m\) selected and unselected links by zero total mark. Set
\[
 \sigma_s=0.0051,\quad \sigma_u=0.0056,\qquad
 \omega_s=0.00225,\quad \omega_u=0.0028,\qquad
 B=B_*(v_1),\quad E_i=E(v_i).
\]
I claim through each link of kind \(i=s,u\) a rooted tree mass at most \(\sigma_i\), and for trees having a chord anywhere, at most \(\omega_i\). Put \(g_0=\langle G_l(v_1)\rangle,\ g_1=\langle\dot G_l(v_1)\rangle\). Here are the inequalities used, all in `Decorations.lean`, `baseComparison` and `augmentedPrices`:
\[
\begin{aligned}
 r e^{2(\sigma_s+\sigma_u)}&\le v_1,\qquad y_0 e^{2(\sigma_s+2\sigma_u)}\le y,\\
 2B+\omega_i&<\sigma_i,\\
 R_*[g_1+jg_0+2E_2+jE_1]+4\dot B(\omega_s+\omega_u)&<\omega_i,
 \qquad j=1\ (s),\quad j=2\ (u).
\end{aligned}
 \tag{12}
\]
The exponential comparisons use \(e^t\le1/(1-t)\). Induct on height. All children at the root are paid for by the first line, since the exponent is at most \(2[(k+m)\sigma_s+(k+2m)\sigma_u]\). If the root block contains a chord, sum its link counts and divide by 768. For \(m=1\) this costs \(R_*[g_1+jg_0]\). For \(m\ge2\) divide the incidence count by \(m\) for rooting, so it is at most \(k/2+j\); the two-radius comparison gives \(R_*[2E_2+jE_1]\). If the root block is ordinary and some child tree contains a chord, marking one such child costs at most \(2k(\omega_s+\omega_u)\) on top of the full exponential. This gives the last term in (12). Without any chord the bound through a link is \(2B\). This proves the induction including empty child lists. Monotone limits prove the rooted bounds, hence also absolute convergence of the augmented connected log as in (2)–(3).

**PROVED, centered integral.** In \(\log \rho_2 e^{2H_C}\) the chord-free connected terms cancel. The terms with at least two chord occurrences have absolute sum at most
\[
 \frac{768R_*}{2}\left\{
 E_1+2[(\omega_s+\omega_u)g_1+(\omega_s+2\omega_u)g_0]\right\}.
 \tag{13}
\]
Root at a chord occurrence and divide by two. If there is another in the root block, use \(E_1\) after paying for all children. Otherwise mark one child tree with a chord, using \(k+1,k+2\) for the root link counts. This proves (13), including repeated polymers.

The local masses add at most
\[
 \sum_c b_c^2/8\le 2y_0^2[4608+(2/3)^2\,1536]
\]
by integrating \(\Phi'/\Phi\le t/4\) and evenness. To subtract \(2\rho_2 H_C\) exactly, scale the whole exponent by a scalar in \([0,1]\) and take its derivative at zero. At degree one, the normalized label-1 coefficient \(2r_1(b_c)\) is replaced by \(b_c/2\). Its relative error against this linearization is at most \(b_c^2/24\) by the two recurrence bounds, with zero error at zero. All higher traversal terms vanish in the derivative by the summable majorant with a factor of the scalar per chord traversal. The remaining linearization error is at most \(768R_*g_0(4y_0)^2/24\) by the single-chord root bound. Hence the total centered cost, including (13), is less than \(17/1000\) (`squareAndSix`). Equations (4), (7), (9) give (8).

The proof so far does **not** replace \(Q_U\) by the approximation in (8) when stating (T). Longer or intersecting labelled graphs in the vertex integral still need to be controlled.

## Controlling an actual tail of the vertex integral

The estimate (8) by itself bounds no discarded part. I next cut the *actual* one-copy harmonic series, controlling the error also for its square on the Wilson slice. This is a way to specify a finite unpaid term without any assumption on convergence of a log series for \(Q_U\).

**PROVED, lower bound at arbitrary transports.** Let the unit quaternions on the odd sites be fixed. At each even site its six incident trace arguments have sum \(\sigma_x\cdot S_x\), where \(S_x\) is a sum of six separately rotated neighbouring quaternions. Multiplication on either side by a unit quaternion and inversion are orthogonal maps. The six vectors in each sum are independent and uniform before conditioning. Integrate the even sites and use Jensen:
\[
 \log Q_U(A)\ge 256\,[\mathbb E\log\Phi(s|S_6|)-6\log\Phi(s)]>-18,
\]
where \(S_m\) denotes a sum of \(m\) independent unit four-vectors. Indeed \(\mathbb E|S_6|^2=6,\ \mathbb E|S_6|^4=51\) since the fifteen distinct dot products have variance \(1/4\) and are pairwise orthogonal. Integrating the ratio bounds \(w/4-w^3/96\le r_1(w)\le w/4\) gives the loss at most \(256\cdot51s^4/384\). This is an unconditional bound under every probability measure on \(A\).

**PROVED, upper moment method.** Put \(B_m(t)=\mathbb E\Phi(t|S_m|)^m\). On any simple \(m\)-regular bipartite graph with \(n\) vertices on each side and arbitrary fixed orthogonal transports, the unnormalized spin integral is bounded by \(B_m(t)^{n/m}\). After integrating one side as above, each remaining variable occurs in \(m\) factors. Integrate variables one at a time by Hölder with those \(m\) exponents, each factor becoming its partial \(L^m\) norm. At the end every factor gives \(B_m(t)^{1/m}\), proving the bound. In particular
\[
 Q_1(1)\le B_6(s)^{256/6}/\Phi(s)^{1536}.
\]
Here the subscript 1 on \(Q\) denotes the identity array.

**PROVED, exact series for these upper bounds.** With \(b_{m,k}=\mathbb E|S_m|^{2k}\), independence in one coordinate and rotational invariance give
\[
 \Phi(t)^m=\mathbb E\Phi(t|S_m|),\quad
 b_{1,k}=1,\quad
 b_{m,k}=\sum_{i=0}^k
     \frac{\binom{k}{i}\binom{k+1}{i}}{i+1}\, b_{m-1,k-i}.
\]
Compare coefficients of \((t/2)^{2k}\) after multiplying by one more \(\Phi\). Thus
\[
 B_m(t)=\sum_{k\ge0}\frac{(t/2)^{2k} b_{m,k}^2}{k!(k+1)!}.
\]
For a tail starting at \(k=J\), use \(b_{m,k}\le m^{2k}\) and a geometric ratio \(m^4(t/2)^2/[(J+1)(J+2)]\) when this is less than one.

**CHECKED by Lean and PROVED by the series argument.** `HarmonicTail.lean` uses the last recurrence with descending vectors for the moments. Its integer multiplier is integral because it equals \(\binom{k}{i}^2-\binom{k}{i-1}\binom{k}{i+1}\), with out-of-range values zero. Starting from 1 the ratio to the next multiplier is \((k-i)(k+1-i)/[(i+1)(i+2)]\), so the division after multiplication is exact. With \(t/2=p/q\), `terms` increments the two power factors by \(p^2\) and \(q^2(k+1)(k+2)\). Rounding each term times \(10^{12}\) down and adding one bounds the sum from above, and subtracting the number of terms bounds it from below. The omitted sum starting at 55 (20 for \(m=1\)) is less than \(10^{-12}\) by `tailOK`. These comparisons and the exponential series give
\[
 B_6(s)<165.3<e^{5.11},\quad B_4(2b)<2774<e^{7.93},\quad
 \Phi(2b)<1.4075<e^{0.342},\quad
 \Phi(b)>1.09307>e^{0.0889},\quad \log2>0.693 .
\]
For the upper exponential comparisons in `expBounds` twice the first omitted term suffices by the term ratios. Consequently \(Q_1(1)<e^{82}\).

**PROVED, density bound.** Write \(Z(t)=\int e^{t\sum x(A_p)}dA,\ W=d\nu_b/dA\). Equation (3) gives \(\log Z(b)\ge1536\log\Phi(b)-1536(7/2000)/6\), since every nonzero connected list has at least six traversals (minimum graph length four, nonzero mark at four, no odd lengths). To bound \(Z(2b)\), fix the links along two axes. Integrating the links in the third direction gives eight independent degree-four spin integrals on the two-tori, 32 sites per parity per layer. Every plaquette using the third direction couples its two such links by an orthogonal transport. The remaining factor is the partition function on eight independent square two-tori. In each such torus a nonzero labeling has all faces equal since each link is used twice. At label \(n\) its contribution after normalization is \(r_n(2b)^{64}\): every edge contracts by \(1/d_n\) and every vertex gives one trace \(d_n\) by consistent orientation of the square faces. There are 64 vertices and 128 edges. Thus the log correction over eight planes is below \(8\sum_{n\ge1}2^{-64n}<1/1000\) by the ratio bound \(r_n(2b)\le(b/2)^n\). It follows that
\[
 \log\|W\|_2=\tfrac12\log Z(2b)-\log Z(b)
 \le \tfrac12[64\log B_4(2b)+512\log\Phi(2b)+1/1000]-\log Z(b)<206.
 \tag{14}
\]
The norm in (14) is Haar. No claim on changing the target coupling is used: the doubled spatial action arises only in squaring its density.

**PROVED, uniform high-degree bound for the actual two-copy problem.** Expand the one-copy \(Q_U\) into temporal edge labels \(\mathbf n\), write their total as \(k\), and let \(T_{\mathbf n}(A,U)\) be one term. The next bounds also hold if each link multiplier \(r_n\) is reduced to an arbitrary number between 0 and \(r_n\), including the constant multiplier.

For each labeling the product of \(d_n\chi_n(A_e U_e^{-1})\) is the kernel of an orthogonal projection, by matrix coefficient orthogonality. Vertex averaging commutes with this projection by invariance under simultaneous gauges. Thus \(T_{\mathbf n}\) is the product of its nonnegative multipliers times a projection kernel. Cauchy–Schwarz for the projection columns, then over the labels, bounds the sum of absolute values at \((A,U)\) by the geometric mean of the full original diagonal values \(Q_A(A),Q_U(U)\). Each is at most \(Q_1(1)\) by the positive exponential expansion: the odd vertex moments vanish and the even moments are positive sums of pairings of coordinate indices divided by the radial moment, as above. Each resulting trace of a product of orthogonal four-dimensional transports is at most 4 in modulus and is 4 at the identity. Absolute convergence follows from the exponential series on the compact product. This is the partition-function comparison of Durhuus and Fröhlich by the Brydges–Fröhlich–Seiler loop method as used by Fable (`cmtex-slab-check.md:36–42`). In particular any subsum has sup norm at most \(e^{82}\).

Different labelings are orthogonal as functions of \(A\) under Haar. Their squared norms are the diagonal kernels with squared multipliers. To bound the sum with weight \(4^k\), apply the pairing proof of (1) to the *physical nearest-neighbour graph*, integrating the relative vertex variables, with coefficients \(d_n4^n r_n^2\) as in the initial normalization check. This use of (1) requires no marks. The price per traversal is at most \(v=0.171\), since
\[
 4^n d_n r_n^2 n!/2^n
 \le 4u^2[4(b/2)^2/6]^{n-1}\le v^n .
\]
Indeed one factor \(r_n\) uses the \(A_{n+1}/A_1\) comparison and the other the adjacent ratios. No vertex discount beyond \(2^s/(s+1)!\le1\) is needed.

There are 1536 squares and 11264 hexagons and no shorter cycles. Through length six cyclically non-backtracking words are simple, as a repeated vertex would require two pieces each at least four. The length-four and length-six rooted oriented counts per vertex are 24 and 264. For lengths \(m\ge8\) the directed-arc split in the proof of (2) now has five successors and at most four common continuations, giving per vertex at most \(6D_4\,5^{m-8}\), \(D_4=5^4+4(2\cdot5\cdot24+264)\). A word has \(2m/p_\ell\) directed readings. Dropping all constraints on walk multisets and using their exponential factorials gives
\[
 \sum_{\mathbf n}4^k\|T_{\mathbf n}\|_{L^2(dA)}^2
 \le\exp\left(4\left[1536v^4+11264v^6+
 \frac{512\cdot6D_4 v^8}{16(1-25v^2)}\right]\right)<e^{12}.
\]
All final comparisons through here are `haarPrices`. Therefore **any subsum** \(T_{\rm high}\) on \(k\ge512\) has
\[
 \|T_{\rm high}\|_{L^2(\nu_b)}
 \le\|W\|_2^{1/2}\|T_{\rm high}\|_\infty^{1/2}
               \|T_{\rm high}\|_{L^2(dA)}^{1/2}
 <e^{103+41+3}2^{-256}< e^{-30}.
 \tag{15}
\]
This uses Hölder on the square with precisely the same spatial links. Since \(Q_U\ge e^{-18}\), removing the high degrees from \(Q_U\) changes both its mean and its \(L^2(\nu_b)\) norm by relative error below \(e^{-12}<10^{-5}\), hence \(D(Q_U)\) by less than \(4/99999\), by \(|\log(1+t)|\le |t|/(1-|t|)\). Neither a physical truncation of the interior nor a continuum comparison is involved.

## Including the three-path check, and the cost of the long single-cycle corrections

**PROVED.** For every simple cycle let \(q_\gamma=1+\sum_{n\ge1}r_n^{|\gamma|}\chi_n(A_\gamma)\chi_n(U_\gamma)\). This is positive by the one-cycle integral. Let \(J_{\rm ear}\) sum the **actual one-copy terms** on all \(1,3,3\) theta graphs of the test with both long paths and the short path active and at least one long path labelled above 1. There are \(1536\binom42=9216\) such unlabelled graphs: choose the short edge and two of the four plaquettes there. The two long paths have no common internal vertex. Write
\[
 V_*=\sum_{\gamma:\,|\gamma|\ge6}
       [\log q_\gamma-4u^{|\gamma|}x(A_\gamma)x(U_\gamma)]
       +J_{\rm ear},\qquad M_*=Pe^{H_6+V_*}.
\]
I obtain
\[
     \|V_*\|_\infty <0.011,\qquad D(M_*)<0.061 .
 \tag{16}
\]

Here is the proof, with arithmetic in `Ears.lean`. In this paragraph replace \(u\) in **upper bounds** by \(u_*=V(b)\), with \(V\) the continued fraction in the square estimate. Put \(w=u_* b/(6+b^2/(8+b^2/10))\ge r_2\), by the same recurrence. At length \(l\ge6\) the nonfundamental part is bounded by \(10w^l\), since the first term is at most \(9w^l\) and the ratio is at most \((4/3)^2(h/4)^6<1/10\). The whole deviation of \(q_\gamma\) from one is at most \((4+10/6^6)u_*^l<1/100\). By the power series for the logarithm the displayed cycle difference is bounded by \(10w^l+9u_*^{2l}\). Summing with the counts of (15), that is, using
\[
   L(v)=11264v^6+512\cdot6D_4 v^8/[16(1-25v^2)]
\]
with the **physical** \(D_4\) of (15), costs \(10L(w)+9L(u_*^2)<0.0008\). This includes all windings in the simple-cycle class; their fundamental linear terms are still owed.

For the theta graph the contraction after suppressing the bivalent vertices is bounded by \(\prod_{i=0}^2 d_{n_i} r_{n_i}^{l_i}\), \(l_i=1,3,3\). The two end projectors have rank at most one by the character product formula above; a nonzero rank requires the triangle conditions with even total label. Put \(c=3/5,\ L_1=2u_*^3,\ L_2=3w^3,\ L_3=4(wh/4)^3/(1-1/100)\). The short-path sum is at most \(\sum_{n\ge1}h^n/n!\le h/(1-h/2)<c\). On a long path the sum from label 3 on is at most \(L_3\), by the ratio \((5/4)(h/5)^3<1/100\). With the two long labels 1 and 2 the short label must be 1 or 3. Thus
\[
 \|J_{\rm ear}\|_\infty\le9216\left[
  2L_1L_2(2u_*+4wh/4)+c(2L_1L_3+(L_2+L_3)^2)\right]<0.0101 .
\]
In particular the positive \(12u^4r_2^3\) at the identity was charged for **each** of the two assignments at every such graph. The different assignment with label 2 on the *short* edge is not in this bound.

These are genuine exponent contributions in the following sense. Attach a separate formal variable to each pair (edge, positive label) in the vertex integral. A monomial supported precisely on the links of a simple cycle in the formal log is read from \(\log q_\gamma\), since every proper restriction there is a forest. Each of the theta terms with one specified label per used edge also appears with its original coefficient in the formal log: a partition into nonempty contributing edge-disjoint pieces is impossible since every cycle of the theta uses two whole paths. The estimate on the explicit positive \(M_*\) requires no convergence assumption on the other monomials. In particular its exponential generates certain products whose coefficients in the exact \(Q_U\) can be different. Those differences must be retained in the remainder.

To prove (16), write \(Y=Pe^{H_6}/\nu_b(Pe^{H_6})\), \(m=\nu_b(Y^2)\). The two probability densities \(Y^2/m,Y\) differ in \(L^1\) by at most \(\sqrt{m-1}\), since \(\nu_b[Y|Y-m|]/m\le\sqrt{m(m^2-m)}/m\). This is below \(0.24\) by (8). For \(|V_*|\le\delta=0.011\), the log moment generating function of \(V_*\) under either probability has second derivative at most \(\delta^2\) at every real parameter, by the tilted variance. Bound the numerator log at 2 by its linear term plus \(2\delta^2\), and the denominator log at 1 below by its linear term. The increase of \(D\) is at most \(2\delta\sqrt{m-1}+2\delta^2\), giving (16).

## A finite version of the remaining test

**PROVED.** Let \(p\) be the sum through degree 14 of the Taylor series of \(e^{s x}\), then discard from that polynomial all characters with highest weight above 9. This is an explicit rational polynomial: multiply by \(x=\chi_1/2\) at each Taylor step using the character product rule, then restrict the resulting expansion. Its coefficients are nonnegative and bounded by those of the exponential. With \(h=s/2\), set
\[
 \epsilon=6\left(\frac{s^{15}}{15!}
        +\frac{11h^{10}}{10!(1-1/20)}\right),\qquad
 l=\frac{1536\epsilon}{1-\epsilon}.
\]
The relative error pointwise is at most \(\epsilon\). The Taylor error before division is at most \(e^s s^{15}/15!\). The character tail before division is bounded by \(\Phi(s)\sum_{n\ge10}(n+1)h^n/n!\) by positivity of the coefficients, with ratios at most \(12h/121<1/20\). Use \(\Phi(s)\le e^s\), \(e^{2s}<6\) by the series. In particular \(p>0\).

Replace each spatial factor by \(p\) and each temporal kernel by \(p/\Phi(s)\) temporarily. The unnormalized spatial integrals with \(j\) copies change by log error at most \((1+j)l\), hence their second log difference by at most \(8l\). Under the new spatial probability the tail norm in (15) is at most \(e^{l-30}\), because the probability density relative to the old is bounded by \(e^{2l}\) and the new temporal multipliers have only decreased. The new one-copy weight is pointwise at least \(e^{-l-18}\) by the same product comparison. The tail's relative effect on mean and norm is therefore at most \(e^{2l-12}<10^{-5}\) (`Finite.lean`). Discard all temporal assignments of total weight at least 512, **separately in each copy**. The mean stays positive even though no pointwise positivity of this final cut is required.

Equivalently, remove the common normalizers \(\Phi(s)\) and define \(\widehat Q\) by integrating the product of temporal \(p\)'s with that total-degree restriction on character labels. Only even totals occur by the centre parity at every black vertex. Set
\[
 B_j(U)=\int \prod_{p'\ {\rm face}}p(A_{p'})\,
                       \widehat Q_U(A)^j\,dA,\qquad
 \widehat D(U)=\log \frac{B_2(U)B_0}{B_1(U)^2}.
\]
Then
\[
       |D(Q_U)-\widehat D(U)|\le8l+4/99999<1/10000 .
 \tag{17}
\]
Each \(B_j\) is polynomial over the rationals in the four coordinates of each link of \(U\), restricted to unit quaternions. Quaternion multiplication and inversion there are polynomial, and Haar coordinate moments are rational by the radial pairing formula. The integral uses one and the same \(A\) for both factors. The uniform polynomial inequality
\[
  10000\, B_2 B_0\le10643\, B_1^2
 \tag{18}
\]
would suffice by `closingTest`. A reverse strict inequality with 10647 at any one array would refute (T). This gives a finite range for the remaining problem with a proved truncation error. It is **not** a check of (18). Even before imposing vertex constraints the temporal labeling count is a partial coefficient sum through degree 510 of \((1+z+\cdots+z^9)^{1536}\) per copy. Direct expansion of those polynomials was not run. No certificate of their uniform sign is claimed.

## Sharper prices at the same coupling

**PROVED, written argument with the finite counts and comparisons checked by Lean.** I improve (8) to \(0.0424\) and (16) to \(0.0473\). This uses the same graphs and couplings. The earlier prices give a separate version requiring only the hand counts. The changes are as follows.

**First derivatives and mixed derivative.** In (4), for the exact square switches, replace \(1.53\) by \(4/3\). At \(n\ge2\) use \(1/t+(t/8+0.22)/2<4/3\) in the same calculation. For \(n=1\), on the one-face law with density proportional to \(k_b(1+\lambda h_p)(1+\mu h_p)\) one has \(c_1=\mathbb E(2x)\). Its first derivative is the covariance with \(S_\lambda=h_p/(1+\lambda h_p)\) or \(S_\mu\); the mixed derivative is the expectation of the product of the three centered variables \(2x,S_\lambda,S_\mu\) by differentiating that covariance. Put \(p_\pm=1\pm(a+8\cdot10^{-6})\). The law has density at most \((p_+/p_-)^2\) relative to \(k_b\), so each standard deviation is bounded by its original value times \(p_+/p_-\) (test the old center). For a score use the original bound \((a/2+8\cdot10^{-6})/p_-^2\), by the Lipschitz constant of \(z/(1+\lambda z)\) and the independent-pair formula for variance. Thus Cauchy–Schwarz bounds the first derivative by \((p_+/p_-)^2(a/2+8\cdot10^{-6})/p_-^2\), since the original standard deviation of \(2x\) is at most one. The centered \(2x\) has absolute value at most \(5/2\) since \(|c_1|\le C_1\le2r<1/2\); use this and Cauchy–Schwarz on the scores for the mixed derivative. The comparisons follow from \(C_1\ge2t/(4+t^2/6)>2/5\) and `tightenedDerivative`. The \(0.51\) additive constant stays unchanged. For (4) retain the *original* (3).

**Finite count description and results.** `HalfWalks.lean` uses the period-eight graph itself. Sites are \(x+8y+64z\); a link is three times the index of its positive base plus its zero-based axis. A directed graph edge is a \(D\) site with two ordered signed spokes pointing out of it. Its mark is XOR of the two bits indexed by the opposite sides of the square. From the last spoke there are precisely three non-reversing continuations, one at the same site with the opposite sign on the earlier axis, and both signs on the other majority axis at the far end. `half` generates those continuations, keeping the last two link numbers and XOR mask. Induction on remaining length gives each path once, with multiplicities kept even when the end data agree. Two halves concatenate exactly when the end links agree and predecessor links differ. Equal masks enforce zero combined mark. For cyclic words start at \(D=(1,0,0)\) going from \(+y\) to \(+z\), count the specified step once with its mask, and at the other end use the reverse only to forbid reversal at the closing transition. This gives lengths \(m/2-1\) and \(m/2\) after initialization and a unique split for each word.

For open paths `start` allows both choices at either end of the initial link, giving all four first steps. Split at \(\lfloor j/2\rfloor\), with the specified path mask on just one side. Up to symmetry the flat and bent paths have initial graph edge as above. The second step goes to \(-y\) at the same site or to \(-x\) at \((1,0,1)\). These exhaust the possibilities by reflection along the unused axis. For the skew case prepend the step from \(-x\) to \(-y\) at \((1,1,0)\) to the bent path. This takes the three faces at \((1,0,0)\) in the positive unit cube. All such triples are equivalent by translation preserving the parity pair, reflections and axis permutations. These are the three cases in `path`. The enumeration is a different count from the hand argument, by the same author.

| Quantity in `HalfWalks.lean` | Lengths | Counts without mark condition | Counts with the required mark |
|---|---|---|---|
| Cyclic, prescribed first arc | 4,6,8,10 | 1,2,25,130 | 0,2,1,10 |
| Flat | 2,4,6,8 | 2,0,22,104 | 1,0,5,14 |
| Bent | 2,4,6,8 | 1,3,15,106 | 1,1,2,19 |
| Skew | 3,5,7,9 | 2,6,36,272 | 2,0,6,38 |

**Tail and substitution.** In (6) and (10)–(13) use
\[
\begin{aligned}
 A&=v^4+2v^6+25v^8+130v^{10}+4265v^{12}/d(v),\\
 Z&=2v^6+v^8+10v^{10}+1289v^{12}/d(v),\\
 J&=4v^4+16[25v^8+130v^{10}+1289v^{12}/d(v)],\\
 P_2&=2v^2+3v^4+22v^6+106v^8+6480v^{10}/d(v),\\
 P_3&=2v^3+6v^5+36v^7+272v^9+19440v^{11}/d(v),\\
 Z_2&=v^2+v^4+5v^6+19v^8+520v^{10}T(v),\\
 Z_3&=2v^3+6v^7+38v^9+2080v^{11}/d(v).
\end{aligned}
\]
The two directed-arc \(D_6\) bounds are \(4265,1289\) by the displayed formula with the table; the prescribed-mark entries at 8 and 10 are bounded by unrestricted counts. The unrestricted path tails use the old length-three vertex split \(60\cdot4\cdot3^{j-7}\). For the lift at vertex split length five the squared row norm is at most
\[
 4\cdot3^4+16\cdot8+4\cdot4+40=508<520 .
\]
In detail, core length six leaves a total of two common steps. Both at the end give at most \(2\cdot3\) choices, both at the beginning the same by reversing the two paths and summing over all initial sites then using transitivity. One at either end gives at most \(2\cdot2\) choices per core when counting over all sites. Core length eight leaves one step (factor 4), and length ten none (40 oriented cores per vertex). Transitivity on the lift here follows by lifting the coordinate symmetries with the induced permutation of marks, and translating the mask. This gives the two marked tails with the length-five split. No assumption that the paths are embedded is needed.

For (6) use \(v=0.216,\ \sigma=0.0022,\ M_1=0.017\). For (10)–(13) use
\[
 v_1=0.216,\ v_2=0.24,\ v_3=0.26,\ y=0.00032,\quad
 (\sigma_s,\sigma_u)=(0.0039,0.0043),\quad
 (\omega_s,\omega_u)=(0.00166,0.0021).
\]
The radius comparison from \(v_1\) to \(v_2\) now uses \(-\log(0.9)\ge0.1\). Keep all other formulas including \(D_0\) and the \(y_0\) price. `tightenedRoots` and `tightenedDerivative` give the inductive comparisons. `sharper` sums the actual rational bounds, before rounding, from (4), (7) with \(9216\) times the type-2 price and \(2048\) times type 3, and the centered cost in (9). They are respectively below \(0.0234,0.0084,0.0107\), and their sum is below \(0.0424\). In (16) use \(\sqrt{e^{0.0424}-1}<0.21\). Hence
\[
     D(Pe^{H_6})<0.0424,\qquad
     D(M_*)<0.0473 .
 \tag{19}
\]

## The shared-edge interaction

**PROVED.** An additional term can be included without losing the budget. For each unordered pair \(p,q\) sharing an edge write \(X_p=x(A_p),\ x_p=x(U_p)\), and let \(Z_\gamma=x(A_\gamma),\ z_\gamma=x(U_\gamma)\) on the corresponding domino. Put \(a_0=4u^4,\ j=(4/3)u^6r_2\). Define
\[
 M_\#=M_* \exp\sum_{p\sim q}
 \left\{j(4X_pX_q-Z_\gamma)(4x_px_q-z_\gamma)
                    -a_0^2 x_p x_q X_p X_q\right\}
\]
where the sum is unordered. Then \(D(M_\#)<0.055\). This includes the short-edge-2 junction and the leading logarithmic correction from two squares sharing a link.

To see the normalization, the product \(\chi_1(A_p)\chi_1(A_q)\) has Haar projection \(Z_\gamma\) onto label zero on the shared link by the degree-two integral. The remainder has label 2 there by the character product rule, and 1 on all other links. The full product has norm one by independent private links, while \(Z_\gamma\) has squared norm \(1/4\). Thus \(4X_p X_q-Z_\gamma\) has squared norm \(3/4\). The invariant subspace at this labeling is one-dimensional: at every vertex the invariant multiplicity is one, and grouping the endpoint indices at their vertices makes the averaging projector the tensor product of those vertex projectors. Its kernel therefore gives precisely the term with coefficient \(j\). At the identity it is \(12u^6 r_2\). For a degree mark \(z^n\) on each edge of label \(n\), this term occurs at degree eight in \(Q_U\); in the log the two ordered square products contribute the negative term displayed above. This does not remove the whole higher-order interaction on this support.

Absorb the linear part in \(H_6\), calling the resulting field \(H'\). Its domino coefficient becomes \(4u^6z_\gamma-j(4x_px_q-z_\gamma)\), bounded by \(0.00032\) in absolute value because \(|4x_p x_q-z_\gamma|\le3\). For the last inequality identify the two holonomies based along the common link with unit four-vectors \(v,w\) whose dot product is \(z_\gamma\). Then the form is \(v^T\operatorname{diag}(3,-1,-1,-1)w\). The rest is
\[
 V=\sum_{p\sim q}d_{pq}X_p X_q,\qquad
 d_{pq}=4j(4x_p x_q-z_\gamma)-16u^8 x_p x_q .
\]
Here \(16j\le16u^8\) by \(I_3/I_2\le b/6\le3u/4\), so \(|d_{pq}|\le16u^6(u^2-r_2)<d_*=0.000018\). Use \(r_2\ge [b/(4+b^2/6)]b/(6+b^2/8)\). Thus \(\|V\|_\infty<1/6\). The prices in this section are checked in `Overlap.lean`.

### Spatial variance of the quadratic term

**PROVED.** Under \(\rho_2\),
\[
        \operatorname{sd}(V)<0.0034 .
\]
For the proof introduce ordinary one-face sources \(e^{t_p'X_p}\) and differentiate the normalized cluster expansion at zero. The coefficients of the log generating function give the joint cumulants by definition. Use (3) with \(b_*=0.0024\) instead of \(7/2000\), and \(\theta=0.1\). Indeed \(B_*(0.24)<b_*\) by the sharper counts, and the transitive estimate of \(2B_*\) for both sorts of links applies to the exploration in (2). Thus \(r e^{\theta+8b_*}<0.24\) suffices (`cumulantPrices`).

The sum of absolute derivatives of order \(i\le4\) over all ordered choices of \(i\) faces in a list is bounded by \(M (1.8K)^i\). Here are details to justify this derivative estimate including repeated faces. For the unnormalized source coefficient at label \(n>0\) use the bound by \(H_n(t+z)/H_n(t)\) relative to \(C_n\), with \(t=b+2a\) and \(z\) a formal nonnegative variable. Indeed absolute derivatives in the numerator are bounded by the exponential with both switches majorized, times the corresponding power of \(x\), as in (4); divide by the local mass at zero source. The last ratio equals \((1+z/t)^n\) times the moment generating function of a coordinate in dimension \(2n+4\) tilted by \(t\). Its mean is bounded by \(0.145\), second and all higher absolute moments by \(1/6+(t/6)^2<0.19\). For the local normalizer the mean of \(X_p\) in modulus is at most \(0.22\) by \(C_1/2\), and the second moment is at most \(g[1/4+(t/4)^2]<0.31\) by the same character domination at label zero. With \(L(z)=e^z-1-z\), the normalized face series is thus majorized through order four, relative to \(C_n\), by the \(n\)-th power of
\[
 \frac{(1+z/t)(1+0.145z+0.19 L(z))}
      {1-0.22z-0.31 L(z)}.
\]
The reciprocal estimate is the formal geometric series. Raising the nonconstant majorants to the larger power only increases coefficients. Its first four coefficients are at most \(1.8^i/i!\) by `cumulantPrices`. Multiplication over the list and putting all source variables equal after taking coefficient majorants proves the assertion. Differentiation is valid since these series majorants also tend to 1 at zero per unit of \(K\), so a small common disc is absorbed by \(e^{\theta K}\). The numerical majorants \(M\) are translation and axis symmetric even when \(U\) is not, since they use \(C_n\) and \(|I|\). Thus for one prescribed first face the derivative bound summed over all remaining faces and lists is obtained by dividing the symmetric upper sum by 1536. In detail, distribute the scalar series for each factor to its own face variable before setting all arguments equal. The resulting tensor is symmetric under lattice automorphisms and its sum over all indices is bounded as above.

It follows that the full means have modulus at most \(0.22+1.8b_*<0.225\), and the absolute covariance row sum is at most \(0.31+1.8^2b_*(10\cdot3/8)<0.34\). Here the one-face log supplies the local terms, and \(K e^{-0.1 K}\le10/e\). For fourth cumulants with at least two distinct arguments the one-face log contributes zero. Their total absolute sum is at most
\[
 C_4'=1536 b_*\,1.8^4(30\cdot3/8)^3
\]
by \(K^3 e^{-0.1K}\le(30/e)^3\).

Center all \(X_p\). The linear part of \(V\) then has variance at most \(1536\cdot0.34(12 d_*\,0.225)^2\), by the covariance norm bound and the 12 neighbours per square. The centered-variable quadratic form has variance at most \(d_*^2(9216\cdot0.34^2+C_4'/4)\). Indeed take the symmetric zero-diagonal matrix of the form with entries \(d_{pq}/2\) on ordered adjacent pairs and zero elsewhere. The fourth cumulant term is bounded by \(d_*^2 C_4'/4\). Of the three pair contractions, one cancels the squared mean and the other two are bounded together by twice the squared Frobenius norm of the matrix times the squared covariance operator norm. These are exactly the terms obtained by differentiating the exponential of the centered log generating function four times. The two standard deviations are below \(0.0012,0.0022\) respectively (`variancePrices`), proving the claim by the triangle inequality.

### Remaining moment generating function for this interaction

**PROVED.** Use (9) for \(H'+V\), applying Hölder with exponents \(6/5,6\) to the centered numerator under \(\rho_2\) before the chord average. The linear price for \(H'\) is at most \(0.0084(32/31)\) by the same derivative majorant as in (19). The \(6/5\)-scaled chord calculation, divided by \(6/5\), costs less than \(0.0154\). In (10)–(13) and the sharper counting polynomials take
\[
 y_0=0.000384,\ y=0.000400,\ v_1=0.218,\quad
 (\sigma_s,\sigma_u)=(0.0048,0.0054),\quad
 (\omega_s,\omega_u)=(0.0023,0.0029)
\]
with the original \(v_2,v_3\) and radius factors \(4,5\). The comparisons are `augmentedOverlap`.

Since \(\rho_2[(d\rho_1/d\rho_2)^2]=e^{D(P)}\), the linear contribution \(2(\rho_2 V-\rho_1 V)\) is at most \(2(0.0034)(0.16)\) by Cauchy–Schwarz and \(D(P)<0.0234\). The other Hölder term is at most
\[
 \tfrac16\log\rho_2\exp(12(V-\rho_2 V))
 \le (0.0034)^2\,9(e^4-1-4)/6 .
\]
Expand the exponential, bound every factor after the second by \(1/3\), then use \(\log(1+x)\le x\). Summing these prices and \(D(P)\), with \(e^4<55\), gives \(D(Pe^{H'+V})<0.05\). Finally add \(V_*\) by the perturbation argument of (16), now with \(\sqrt{\exp(D(Pe^{H'+V}))-1}<0.23\). `completePrice` checks the sum before rounding, giving
\[
                        D(M_\#)<0.055 .
 \tag{20}
\]

## Exact log contributions through seven links

**PROVED below.** There is a finite, support-based version of the approximation with a precise boundary. For each subset \(S\) of temporal bonds let \(Q[S]\) denote the vertex average using only its bonds, still evaluated on the full spatial field. Define
\[
 \psi_S=\sum_{T\subseteq S}(-1)^{|S|-|T|}\log Q[T],\qquad
 M_7=\exp\sum_{|S|\le7}\psi_S.
\]
No log series convergence is at issue. All these averages are positive, and summing the signs gives \(\sum_S\psi_S=\log Q_U\). I obtain the uniform spatial bound
\[
                         D(M_7)<0.061 .
 \tag{21}
\]
This is a bound at full strength on the exponent indicated, **not** a bound on the error from larger supports.

**PROVED, exact support description.** A leaf makes \(\psi_S=0\) by integrating the leaf vertex and pairing restrictions with and without that edge. A disconnected set gives zero by additivity of the log. A simple cycle contributes precisely \(\log q_\gamma\). In addition to the cycles through six, every remaining connected leafless support of size at most seven is one of the theta graphs of (20). Indeed a six-cycle plus one edge needs a chord necessarily joining opposite vertices, with two three-step paths. If a four-cycle is the longest cycle, any added path outside it returning to it needs at least three edges: chords are impossible, and an external two-step path across a diagonal would be a third common neighbour. With three edges it must connect adjacent vertices and produce a six-cycle. A return to the same vertex, or a separate cycle, needs at least four extra edges. This exhausts the possibilities since an added tree otherwise has a leaf. The two length-three paths together form a domino boundary with its unique short chord. For a planar rectangle this is the middle link; for a bent domino it is the unique unused chord in the six-vertex subgraph of the unit cube. Thus
\[
 M_7=P\prod_{\text{skew }\gamma} q_\gamma
       \prod_{p\sim q}\frac{Q[\theta_{pq}]}{q_p q_q}.
 \tag{22}
\]
In fact the theta log difference subtracts its two square logs and its six-cycle log; the latter cancels in the product. This is why the error in (20) on the theta cannot simply be ignored.

### Two specified insertions

**PROVED.** I will use a spatial variance bound for \(X_p Z_\gamma\). First work with the good domino chords in a single selection and \(\rho_2\) from (5). Introduce two different sets of switches, one of each colour even on an identical chord, each factor \(1+t_c Z_c\) with \(Z_c=x(A_{\gamma_c})\). A derivative at zero inserts the specified chord. Keep at most one of each colour in the connected expansion. The mixed derivative is \(\operatorname{Cov}(Z_c,Z_d)\), with no restriction \(c\ne d\). Differentiating also in the spatial sources of `Spatial variance` gives the joint cumulants of the inserted traces and spatial traces. As before the proof follows by exponentiating the formal identity through the indicated degrees; the absolute bounds below give the requisite convergence. The two switches here mark observables inside one spatial measure.

For a specified first chord, the absolute connected mass with it alone is at most \(0.051\), and its first **ordinary length** moment at most \(0.13\). With it and one second chord, **summed over all good second dominos**, the corresponding bounds are \(2.1\) for the mass and \(103\) for its second ordinary length moment. Here mass again uses the list coefficients and the \(C_n\) majorants of (4), before ordinary differentiations. I give the generating bounds explicitly, since two repeated occurrences of a chord must not be dropped.

In this subsection \(B=B_*(v),\ P_0=P_2(v),\ Z_0'=Z_2(v),\ F=Z_0'+P_0Y\) use the sharper series from (19), with \(Y=J/(1-16A)\). For a series \(f\), write
\[
 \mathcal L f=
 v^{-2}[(\alpha-2\beta)f+\beta\dot f]+
 2[\alpha f+\beta\dot f]+9v^2[(\alpha+2\beta)f+\beta\dot f]
\]
with \(\alpha,\beta\) from (10). This is the length-two chord calculation there, applied coefficientwise. For a monomial \(v^j,\ j\ge2\), the potentially negative shift in the first bracket leaves \(\alpha+(j-2)\beta\), with nonnegative series coefficients. We can therefore use the path majorants also when taking moments.

With one first chord rooted, summing blocks containing the other chord in the **same block** costs at most
\[
   F_{\rm same}=\frac{\mathcal L Z_0'+Y\mathcal L P_0}{4}
       + P_0\frac{6(2\dot P_0+4P_0)(1+Y)}{1-16A}.
 \tag{23}
\]
To verify the first term, price the second insertion by \(1/4\), without a repetition discount for two distinct colours. If it is in the same walk, its adjacency is \(N_2/4\), since every ordinary two-step path supplies one good domino, with the induced mark. If the walk needs no completion use the marked path price; otherwise use the unrestricted one and the ordinary completion \(Y\). There is no direct reversal subtraction because the two insertions have distinct identities. For a second chord in a different walk of this block, the unselected-link mass of walks with that chord summed over choices is at most \(6(2\dot P_0+4P_0)\) by the same incidence count as (11), with \(4608/768=6\). In the mark-completion sequence put it last or in an intermediate position. The generating factor is \(1/(1-16A)+J/(1-16A)^2=(1+Y)/(1-16A)\), proving (23).

Here is the tree summation with an ordinary length variable \(z\) giving weight \(e^{zk}\). Solve by increasing iteration for \(v=v(z)\) in
\[
 v=r e^z e^{8B(v)},\qquad H=(1-12B(v))^{-1}.
\]
A plain rooted tree through either kind of link costs at most \(2B(v)\), by the proof of (12). The child bound contributes \(e^{8k B}\) for \(k\) ordinary occurrences and \(e^{12B}\) for each chord. Use \(H\) to majorize the latter coefficientwise. These assertions can also be read directly as coefficient majorants in \(r e^z\), by iterating from zero with a height bound and allowing extra child choices. At \(z=0\) the fixed point is below \(0.214\), since \(r/(1-8B(0.214))<0.214\), and \(8\dot B(0.214)<1\). The same strict inequalities hold for sufficiently small positive \(z\) with \(r e^z\) in place of \(r\). Thus the moment bounds via derivatives at zero are valid by nonnegative convergence in a neighbourhood.

For a child subtree with one second chord anywhere, divide out its \(H\) factor. Its through-link bounds \(W_s,W_u\) solve
\[
 W_i=6(\dot F+jF)+4\dot B(W_s+W_u),\qquad
     j=1\ \text{for }s,\quad j=2\ \text{for }u.
\]
The first term roots directly on the marked block and uses transitivity of the actual block sum per kind of link. The second marks one child at an ordinary root, just as in (12). Thus \(W=W_s+W_u=6(2\dot F+3F)/(1-8\dot B)\). The one-insertion and summed two-insertion bounds, respectively, are
\[
    H F,\qquad H^2\left[F_{\rm same}
                     +2\{W\dot F+(W+W_u)F\}\right].
 \tag{24}
\]
The second term puts the other chord in a child tree. These are nonnegative series majorants, including all decorated trees. The logarithmic first and second derivatives of \(v(z)\), meaning derivatives of \(\log v(z)\), are \(d_1=(1-8\dot B)^{-1},\ d_2=8\ddot B\,d_1^3\). To price length and length squared use \(d_1\dot f\) and \(d_1^2\ddot f+d_2\dot f\) for each \(f(v)\) in (24). Evaluation at \(0.214\) bounds evaluation at the fixed point by positivity. `Seven.lean`, `treeBounds` checks the four prices above. Its `Jet` stores the value and first three Euler derivatives, with multiplication by Leibniz and division by solving Leibniz successively. After shifting by one derivative only entries through the second are used.

### Denominator correction

**PROVED.** Write \(H'=\sum_c h_c Z_c\) using the coefficients in (20). Put \(A_p'=a_0 x_pX_p\), \(b_1=0.0073,\ b_2=0.00032,\ e_*=2b_1 b_2\), so \(|A_p'|\le b_1,\ |h_c|\le b_2\). The next term I retain is
\[
 W_{\rm den}=-\sum_{c=pq} h_c(A_p'+A_q') Z_c ,
 \qquad \operatorname{sd}_{\rho_2}(W_{\rm den})<0.0036 ,
 \tag{25}
\]
where only dominos occur. To see this, average over the four selections, doubling the summands for the good dominos and omitting the rest in each selection. Each domino occurs twice. For a single selection the sum has coefficients \(e_{cp}\) of \(Z_c X_p\) of modulus at most \(e_*\), for the two faces \(p\in c\). Each face is in six good dominos since it has two selected links, each incident to three other faces.

Use \(\rho_2\) throughout this calculation, and superscript \(o\) for subtraction of the mean. The single and double insertions above imply
\[
 |\rho_2 Z_c|\le0.051,\qquad
 \sum_d|\operatorname{Cov}(Z_c,Z_d)|\le 2.1,\qquad
 \sum_p|\operatorname{Cov}(Z_c,X_p)|\le I:=1.8(0.13).
\]
For the last inequality differentiate in the ordinary sources. On each connected list the price is at most \(1.8 K_p\) times the list majorant for differentiation at \(p\), where \(K_p\) counts ordinary occurrences there. This is the facewise version of the estimate in `Spatial variance`. With two distinct faces the multiplier is at most \(1.8^2 K_p K_r\). The separate one-face log has no mixed term with a chord. Also \(\sum_c|\operatorname{Cov}(Z_c,X_p)|\le3I\) for each fixed face. Indeed the nonnegative derivative majorant summed over the two indices is at most \(4608 I\), and is transitive in the face index after summing over chords (the selected graph with all good dominos has the original face symmetries of the selection). Divide by 1536. This uses symmetry of the bound, irrespective of \(U\).

The two linear pieces after centering \(X\) and \(Z\) have variances at most
\[
 4608(2.1)(2\cdot0.225e_*)^2,\qquad
 1536(0.34)(6\cdot0.051e_*)^2
\]
respectively, by the row bounds. Their standard deviations are below \(0.00025,0.00005\). For the remaining terms let \(C_c=Z_c^o\sum_{p\in c}e_{cp} X_p^o\). For each \(c\), at most 11 dominos \(d\), including itself, share a face with it. Price each covariance of \(C_c,C_d\) here by \(4e_*^2(0.34)(1+0.051)^2\) by Cauchy–Schwarz, since \(|Z_c^o|\le1+0.051\).

For disjoint face sets use the fourth cumulant and the two surviving pairings. For the cumulant the sum of the ordinary derivative factors at a given list is bounded by
\[
 1.8^2\Big(\sum_{p\in c}K_p\Big)\Big(\sum_{r\in d}K_r\Big)
        \le 1.8^2 K^2/4.
\]
Thus the cost summed over \(d\) is at most \(e_*^2 1.8^2(103)/4\) by (24). Pairing \(Z\) with \(Z\) costs at most \(4e_*^2(0.34)(2.1)\). For the cross pairing, sum first over \(r\in d\) for the covariance with \(Z_c\), at most \(I\), then over \(d\) for the covariance with each of the two \(X_p\), at most \(3I\) each. This costs \(2e_*^2 I(3I)\). The pairing internal to each \(C\) cancels in the covariance. Adding all costs and multiplying by 4608 gives variance below \(0.0033^2\) (`pairBounds`). The triangle inequality for the three pieces and the four-selection average proves (25).

**PROVED.** Set \(G=V+W_{\rm den}\). Then \(\operatorname{sd}_{\rho_2}G<0.007\). Also \(\rho_2 X_p^2<0.34\). Indeed the local second moment bound \(g[1/4+(t/4)^2]\) used above is actually below \(0.30\) since \(t<0.865\). The difference of variances is bounded by \(1.8^2 b_*(10\cdot3/8)\) and the difference of squared means by \(2(0.225)(1.8)b_*\), with \(b_*=0.0024\), as in the covariance estimate. Hence
\[
 \|G-\rho_2G\|_\infty
 \le 9216[d_*(1+0.34)+e_*(1+0.59)]<0.30
\]
by Cauchy–Schwarz and \(0.59^2>0.34\). In the original (25), without selection or doubling, the absolute coefficients of the two faces sum to at most \(e_*\) per domino.

Use exactly the Hölder split of (20), now with \(G\) in place of \(V\). The same power series estimate gives
\[
 D(Pe^{H'+G})\le m_* :=
 0.0234+0.0084(32/31)+0.0154+2(0.007)(0.16)
        +\frac{0.007^2}{6(0.30)^2}(37-1-12\cdot0.30).
 \tag{26}
\]
Here \(e^{3.6}<37\) by bounding \(e^{0.9}\) by the series through degree four with the tail from degree five bounded by a geometric series of ratio \(0.9/6\). We have \(m_*<0.053,\ \sqrt{e^{m_*}-1}<0.24\) (`pairExponent`).


### Returning to the exact seven-link integral

**PROVED.** Put \(\tau=8\cdot10^{-6},\ z=b_1+\tau,\ D_*'=(1-z)^{-2}\). Write \(q_p=1+A_p'+\epsilon_p,\ |\epsilon_p|\le\tau\) as in (4). On the graph of a domino set \(D_{pq}=1/(q_p q_q)\). Then
\[
 \frac{Q[\theta_{pq}]}{q_p q_q}
 =1+D_{pq}\big(h_c Z_c+d_{pq}X_p X_q+R_{pq}\big),
 \qquad |R_{pq}|\le R_0 :=
 10(0.03)^6+2b_1\tau+\tau^2+0.0101/9216.
\]
Indeed \(Q[\theta_{pq}]-q_p q_q\) contains the nonconstant part of \(q_c\), the terms with all three paths active, and \(-(q_p-1)(q_q-1)\). These exhaust all possibilities by the bivalent vertices. The fundamental part of \(q_c\), the active term with both long labels one, and \(-A_p'A_q'\) give exactly the two terms of (20) displayed inside the parentheses. The other active terms cost at most \(0.0101/9216\) **per graph** by the uniform bracket estimate for \(J_{\rm ear}\) in (16). The nonfundamental part on the six-cycle is bounded as in (16) with \(w\le0.03\), by \(u_*\le0.207\) and \(b/6\) for the next ratio.

Expand the two reciprocal factors geometrically. The bounds on \(|D_{pq}|, |D_{pq}-1|, |D_{pq}-1+A_p'+A_q'|\) are \(D_*', D_*'-1, D_*'-1-2z+2\tau\), respectively. The ratio differs from one by at most \(d_0=D_*'(b_2+d_*+R_0)<0.001\). Consequently its log differs from \(h_c Z_c+d_{pq}X_p X_q-h_c Z_c(A_p'+A_q')\) by at most
\[
 D_*'R_0 + d_*(D_*'-1)+ b_2(D_*'-1-2z+2\tau)
                 +d_0^2/[2(1-0.001)].
\]
Multiply this by 9216 and add \(2048[10(0.03)^6+9(0.207)^{12}]\) for the skew logs as in (16). By (22) and `Seven.lean`, `seven`, this proves
\[
       \|\log M_7-\log P-H'-G\|_\infty<0.0155.
\]
Finally apply the tilted variance comparison of (16) to (26). Using the unrounded \(m_*\),
\[
    D(M_7)\le m_*+2(0.0155)(0.24)+2(0.0155)^2<0.061 ,
\]
as claimed in (21). Both placements of the long-path label 2 in the junction test are included, with no sign assumed. All prices are uniform in the fixed link array.


## Winding supports through twelve links

**PROVED.** There is an addition to (21) which does not need the chord representation. Call a support winding if it contains a simple cycle of nonzero winding in the three-torus. Define
\[
 M_{\rm w}=M_7\exp\!\!\sum_{\substack{|S|\le12\\S\ {\rm winding}}}\psi_S.
 \qquad\text{Then}\qquad D(M_{\rm w})<0.0623 .
 \tag{27}
\]
This concerns the full restricted vertex integrals, not just fundamental labels. In particular (27) includes some supports on which the selection used for (9) would have no good choice.

**PROVED, counting.** Only connected leafless supports can contribute. Work per axis, and fix the orientation of a simple winding cycle to have positive displacement 8 along that axis in the lift. This is possible and unique since no other nonzero winding component or multiple is possible in twelve steps. There are at most
\[
  c_8=64,\qquad c_{10}=512\cdot4\cdot7/2,\qquad
  c_{12}=512(8\cdot165+24\cdot84+4\cdot35)/4
\]
such cycles of lengths eight, ten and twelve. The shortest ones are straight lines. At length ten, two opposite transverse steps must separate the eight positive steps into two positive runs. Specify the site and direction of one transverse step and the length of the subsequent run, then divide by two. At length twelve a pair of opposite transverse steps would leave nine positive and one negative axial steps. They have to be in separate runs to avoid reversal, forcing a repeated vertex on the length-nine run. With no transverse steps a non-reversing cycle is straight. Thus there are four transverse steps. The ordered transverse words closing in the two transverse coordinates consist of eight square words without adjacent reversals, 24 words with two cyclic adjacent reversals, and four with four reversals. Indeed for one axis there are two choices times six orderings of two steps of each sign, four of these alternating. With both axes there are 24 permutations of the four signed steps, eight going around a square and the rest having two reversal pairs. After each of the four steps assign a nonnegative run of axial steps with total eight, requiring at least one at each reversal. This gives \(\binom{11-j}3\) choices for \(j=0,2,4\), equal to 165, 84 and 35. Divide by the four choices of the first transverse step on a simple cycle. Counting invalid runs only increases the bound.

There are just four other types for which we need a bound. Denote a theta by its three path lengths \(a,b,c\), where \(a+b\) is contractible and the two cycles through \(c\) wind. The per-axis counts are bounded as follows.

| Support | Bound |
|---|---|
| \((1,3,7)\) | \(64\cdot8\cdot4\) |
| \((2,4,6)\) | \(64\cdot8\cdot4\) |
| A square and a straight cycle meeting just at a vertex | \(64\cdot8\cdot4\) |
| \((2,2,8)\) | \(4 c_{10}/2\) |

To prove completeness take a shortest winding cycle in the support. Edges outside the cycle, if any, must contain a path with both ends on it, possibly the same end, or lead to a separate cycle. A separate cycle and connecting edge would need at least five extra edges. From a straight cycle, an external path to distinct sites costs at least three. With three edges it is the detour around one square on a consecutive pair, and no fourth edge can join any other pair of vertices of this graph (the two new sites are adjacent only to each other and their own bases in the graph). With four edges it joins sites two steps apart, going out one transverse step, moving two steps along the line and returning. Indeed a four-step displacement of four along the line would use only the original line. A return to the same site is a transverse square, since an axial edge there would already be used. Each case has eight base positions and four transverse choices.

If a shortest winding cycle has length ten, one extra chord would split it into cycles of lengths at most eight with nonzero winding in at least one, which is impossible. With two edges a new path must join corners two steps apart on the cycle. Otherwise the split gives lengths six and eight with the same contradiction. The endpoints must span a turn to admit a second path of length two. There are four turns. Each resulting theta is seen twice, from its two length-ten cycles. A shortest winding cycle of length twelve exhausts the support. This also proves uniqueness of the winding axis for every contributing support in this calculation.

**PROVED, separating the center signs.** For each axis, multiply by \(-1\) all spatial links crossing one coordinate cut perpendicular to that axis. The three involutions preserve Haar and every plaquette, hence \(\nu_b\), and fix \(M_7\) since every cycle used there has zero winding. More generally, the sign of a term on labels \(n_e\) is given by the intersection parity of the odd-labelled edges with the cut, since \(-1\) acts as \((-1)^{n_e}\) in that representation. These edges are a binary cycle by the vertex integrals. On a theta as listed, the sign for its winding axis is negative exactly for odd label on path \(c\). The other two cut signs are positive. This statement is independent of the chosen cut and holds also if some labels vanish.

Let \(v=V(b),\ w=vb/(6+b^2/(8+b^2/10))\) as in (16), and define
\[
  E_l=10 w^l,\quad \Delta_l=4v^l+E_l,\quad
  g_1(x)=x^2/[2(1-x)] .
\]
For \(l\ge4\), the full nonconstant part of a cycle has sup norm at most \(\Delta_l\), and the part above label one at most \(E_l\), by the adjacent-ratio argument of (16) using exponent four. For a winding cycle use as odd part the odd labels of \(q_\gamma-1\). Its absolute value is at most \(\Delta_l\); the log remainder is bounded by \(E_l+g_1(\Delta_l)\) by the log series. The remainder need not be even. Here and below `Wind.lean` checks the rational sums.

For a theta the proper subgraphs contributing connected logs are just the three cycles. Write \(s_0=a+b,\ l=a+c,\ k=b+c\), and denote their weights by \(q_{s_0},q_l,q_k\), with \(L_i=q_i-1\). Let \(F\) denote the part of \(Q[\theta]\) with every path active. Then
\[
 \psi_\theta=\log\left(1+\frac{L_l+L_k+F}{q_{s_0}}\right)
                    -\log(1+L_l)-\log(1+L_k).
\]
For each length \(i\), set \(p_i=2v^i,\ t_i=3w^i/[1-(4/3)(h/4)^i],\ A_i=p_i+t_i\). These bound the path prices at label one, above one and at all positive labels by the proof of (16). In particular the three labels cannot all be one. Bounds for \(F\) and for its part even in the winding sign are respectively
\[
 F_* = t_a A_b A_c+p_a t_b A_c+p_a p_b t_c,\qquad
 F_{\rm e}= A_a A_b t_c .
\]
Use the odd part of the linearized logarithms, namely
\[
 \frac{F^{\rm odd}-L_{s_0}(L_l^{\rm odd}+L_k^{\rm odd})}{q_{s_0}} .
\]
With \(d=(F_*+\Delta_l+\Delta_k)/(1-\Delta_{s_0})\), the price of this odd function and of the remaining error are respectively at most
\[
 \frac{F_*+\Delta_{s_0}(\Delta_l+\Delta_k)}{1-\Delta_{s_0}},\qquad
 \frac{F_{\rm e}+\Delta_{s_0}(E_l+E_k)}{1-\Delta_{s_0}}+
              g_1(d)+g_1(\Delta_l)+g_1(\Delta_k).
\]
These bounds keep the subtraction of the two long cycle terms before taking absolute values.


For the graph with a common vertex, hold its variable \(g\) fixed. The other integrations factor into two functions \(W_4(g),W_8(g)\) of means \(q_4,q_8\). Each is a sum of \(d_n r_n^l\) times a character at the product of the two holonomies with one conjugated by \(g\), by successive convolution. Thus the same \(\Delta_l,E_l\) bound the nonconstant and higher-label parts **before** the \(g\) integration. Now
\[
 \psi_S=\log(1+C/(q_4 q_8)),\qquad C=\operatorname{Cov}_g(W_4,W_8).
\]
Take \(C^{\rm odd}/q_4\) as the odd function, bounded by \(o=\Delta_4\Delta_8/(1-\Delta_4)\) by Cauchy–Schwarz. Put \(t'=o/(1-\Delta_8)\). The error is bounded by
\[
      \Delta_4 E_8/(1-\Delta_4)+t'\Delta_8+g_1(t')
\]
by replacing \(q_8^{-1}\) by 1 in the linear term, then removing its even part. Independence at the common vertex was not used.

By `windInputs` all log series here are within their indicated radii. Per axis the odd prices on simple cycles sum to less than \(0.0157\), and the other odd prices to less than \(0.001\) (`windMain`). The corresponding errors sum to less than \(10^{-7}\) and \(2\cdot10^{-6}\) (`windError`). Consequently
\[
    \log(M_{\rm w}/M_7)=\sum_{i=1}^3 O_i+E,\qquad
    |O_i|<0.0167,\quad |E|<3(0.0000021).
\]
Each \(O_i\) flips under its own cut and is invariant under the other two. Under the probability proportional to \(\nu_b M_7^j\), \(j=1,2\), averaging over the eight cut choices makes the mean of the sum zero and replaces its exponential at argument 2 by \(\prod_i\cosh(2O_i)\). Bound \(\cosh x\le e^{x^2/2}\) by the series, and use Jensen below at argument 1. By (26) and the final comparison of (21),
\[
 D(M_{\rm w})\le
  m_*+2(0.0155)(0.24)+2(0.0155)^2+
       6(0.0167)^2+12(0.0000021)<0.0623
\]
by `windSum`. This proves (27). The same comparison checks \(D(M_7)<0.0606\) before rounding. No assumption about the distribution of winding sectors entered the argument.


## Sharpening by contracting the other two junctions

**PROVED.** My best bounds on these two exact support sums are
\[
                 D(M_7)<0.0486,\qquad D(M_{\rm w})<0.0503 .
 \tag{28}
\]
The improvements use the same estimates with three changes. I include the formulas for all the prices used by `Fine.lean`.

**Square and chord prices.** From the angle density, integration of the derivative of \(\sin^3\theta\,e^{b\cos\theta}\) gives \(3u=b\mathbb E_{k_b}(1-x^2)\). Thus \(\operatorname{Var}_{k_b}x=1-3u/b-u^2<0.48^2\) using the lower continued-fraction bound. In the local mass estimate of (4) this replaces \(0.254\) by \(0.234\), since \((0.48a+\tau)^2/0.996^2<0.234a^2\). Use (3) with \(b_*=0.0024,\ \theta=0.1\) from the variance proof, and \(4/3\) for the switch derivative factor from (19). Hence
\[
 B_{\rm sq}=1536a^2[0.234+0.0024((4/3)^2(10\cdot3/8)+0.51)]
   \ \ge D(P),\qquad \sqrt{e^{B_{\rm sq}}-1}<0.15 .
\]
For \(H'\), the domino coefficient has absolute value at most \(4u^6+j\). In the four-vector expression of (20) its matrix has diagonal entries \(4u^6-3j,4u^6+j,4u^6+j,4u^6+j\), so the claim follows by the operator norm. In particular \(|h_c|\le0.000313\) for all six-cycles. Also \(|d_{pq}|\le d'=0.0000171\) using the same \(16u^6(u^2-r_2)\) bound. The linear cost for \(H'\) is therefore at most \(0.0084(313/310)\), since `cross` in `Refinement.lean` uses \(0.000310\) for the coefficient. For the centered Hölder calculation at \(6/5\) use (10)–(13) and (19) with
\[
 v_1=0.216,\quad v_2=0.24,\quad v_3=0.26,\quad
 y_0=0.000376,\quad y=0.000388,\quad
 (\sigma_s,\sigma_u)=(0.0043,0.0048),\quad
 (\omega_s,\omega_u)=(0.0021,0.0026).
\]
Here \((6/5)0.000313<y_0\), and the radius factors remain 4 and 5. Let \(C_H\) be \(5/6\) times the sum of the right side of (13), the local mass price and linearization error directly following it. This is below \(0.0136\) by `refinedChord`.

**Junctions and variance.** The long-path label 2 contributes, for each choice of \(p\) of the two faces at the domino, precisely
\[
       k(4X_p Z_c-X_q)(4x_p z_c-x_q),\qquad
       k=\tfrac43 u^4 r_2^3,\quad 0<k<k'=61\cdot10^{-9}.
\]
To see this apply the projection argument of (20) to the two cycles \(p,c\), whose common part is a three-edge path. The product transport on the path is Haar under Haar links and appears in both cycles. Its label-zero part is \(X_q\) in the product of the two unnormalized characters by the degree-two integral. Label 2 of the product transport puts label 2 on each of the three links, since its matrix is the ordered product of their representation matrices. The rest of the normalization is unchanged, including the norm squared \(3/4\), since the two cycles have private links. At the identity this gives exactly \(12u^4r_2^3\).

Add both such terms per domino to \(G\) of (26), giving \(G'\). The coefficient of \(X_p Z_c\) now equals
\[
  -a_0 x_p h_c+4k(4x_p z_c-x_q)
  =-[a_0(4u^6+j)-16k]x_p z_c+4a_0 j x_p^2 x_q-4k x_q.
\]
The bracket is positive since \(16k'<16[b/(4+b^2/6)]^{10}\). Thus the modulus is at most
\[
 a_0(4u^6+5j)-12k < e'=0.00000171 .
\]
This retains the product subtraction. For the upper comparison use \(a_0\le a,\ u\le V(b),\ r_2\le V(b)b/6\) in positive terms and the bounds below (20) on \(u,r_2\) in the negative term. The additional linear coefficient of \(X_q\) per ordered pair is bounded by \(3k'\), using the same four-vector argument with the shared path as common transport. The sum of the linear terms has variance at most \(1536(0.34)(36k')^2<(0.000052)^2\) by the row bound. In (25) the variance proof is homogeneous in the coefficient bound after doubling for good dominos. Consequently
\[
 \operatorname{sd}_{\rho_2}(G')\le
 \sigma'=0.0034+0.0036(2e'/e_*)+0.000052,\qquad
 \|G'-\rho_2G'\|_\infty\le
 9216[d'(1+0.34)+2e'(1+0.59)+6k'(1+0.225)]<0.27 .
\]
Use \(e^{12(0.27)}<26\) with the same degree-four geometric bound as in (26). The new bound on \(D(Pe^{H'+G'})\) is
\[
 m'=B_{\rm sq}+0.0084(313/310)+C_H+
             2\sigma'(0.15)+\frac{(\sigma')^2(26-1-12(0.27))}{6(0.27)^2}.
\]
We have \(m'<0.0463,\ \sqrt{e^{m'}-1}<0.22\) by `refinedBase` and `refinedVariance`.

**Exact log error.** In the return to (22), the remaining per-graph numerator error is now
\[
 R'=10(0.03)^6+2b_1\tau+\tau^2+
      2L_1 L_2(4wh/4)+(3/5)[2L_1 L_3+(L_2+L_3)^2],
\]
using (16). Indeed the two terms just contracted remove the \(2u_*\) part of the short-label sum when the long labels are 1 and 2. Their combined modulus is at most \(18k'\) by the four-vector bound on each factor. They incur the denominator error factor \(D_*'-1\), just like the \(d_{pq}\) term. Accordingly put
\[
\begin{aligned}
 d_1' &=D_*'(0.000313+d'+18k'+R'),\\
 \delta' &=2048[10(0.03)^6+9(0.207)^{12}]\\
 &\quad +9216\left[D_*'R'+(d'+18k')(D_*'-1)+
    0.000313(D_*'-1-2z+2\tau)+\frac{(d_1')^2}{2(1-0.001)}\right].
\end{aligned}
\]
We have \(d_1'<0.001,\ \|\log M_7-\log P-H'-G'\|_\infty\le\delta'<0.0052\). By (16) the bound on \(D(M_7)\) becomes \(m'+2\delta'(0.22)+2(\delta')^2\). Add the same \(6(0.0167)^2+12(0.0000021)\) as in (27) for \(M_{\rm w}\). The unrounded sums give (28) by `refinedFull`.


## Kernel checks

**CHECKED by this author, Lean 4.36.0 kernel.** The 13 standalone source files and their full successful logs are in `../ym4d-cmtex-slice/` relative to this note. I ran them in `/Volumes/SANDISK SSD/lean-replay/r2446` with `~/.elan/bin/lean -j1 -M 4000 <file>`, checking `memory_pressure` before each job. The final replay of all 52 statements had 75 percent free before each file and the output matched each saved log byte for byte. This is a replay, not an independent proof. All files import only `Init` and use `by decide +kernel`, the kernel-reduction form of the decision proof. No native decision procedure, added axiom or placeholder is used. The trusted base for these finite computations is the Lean kernel including its reduction rules and the axioms listed below. The mathematical identification of the recursions with walks and moments, the majorants and the analytic arguments here are written proofs. They are outside those kernel statements. Exploratory evaluations were not used as certificates.

**CHECKED failures during development.** Ordinary tactic reduction of the rational comparisons in `Prices` and an explicit reflexivity attempt failed. I used kernel reduction. Initial versions of the `Decorations` and `HarmonicTail` comparisons also failed, and I revised the bounds. The failed attempts are excluded from the proof. Their diagnostics in the replay directory are `first-decide.log`, `first-refl.log`, `initial-decorations.log`, `first-tail.log` and `second-tail.log`.

Verbatim `#print axioms` output grouped by log filename follows.

```text
[Chords.log]
'atRadius' depends on axioms: [propext, Classical.choice, Quot.sound]
'chordMoments' depends on axioms: [propext, Classical.choice, Quot.sound]
'price6' depends on axioms: [propext, Classical.choice, Quot.sound]
[Decorations.log]
'baseComparison' depends on axioms: [propext, Classical.choice, Quot.sound]
'augmentedPrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'squareAndSix' depends on axioms: [propext, Classical.choice, Quot.sound]
[Ears.log]
'singleLabels' depends on axioms: [propext, Classical.choice, Quot.sound]
'earAndCyclePrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'logPerturbation' depends on axioms: [propext, Classical.choice, Quot.sound]
[Fine.log]
'refinedChord' depends on axioms: [propext, Classical.choice, Quot.sound]
'refinedBase' depends on axioms: [propext, Classical.choice, Quot.sound]
'refinedVariance' depends on axioms: [propext, Classical.choice, Quot.sound]
'refinedFull' depends on axioms: [propext, Classical.choice, Quot.sound]
[Finite.log]
'edgeReduction' depends on axioms: [propext, Classical.choice, Quot.sound]
'closingTest' depends on axioms: [propext, Classical.choice, Quot.sound]
[HalfWalks.log]
'four' depends on axioms: [propext]
'six' depends on axioms: [propext]
'eight' depends on axioms: [propext]
'ten' depends on axioms: [propext]
'valuesEight' depends on axioms: [propext]
'valuesTen' depends on axioms: [propext]
'flatPath' depends on axioms: [propext]
'bentPath' depends on axioms: [propext]
'skewPath' depends on axioms: [propext]
[HarmonicTail.log]
'spin6' does not depend on any axioms
'spin4' does not depend on any axioms
'spin1' does not depend on any axioms
'expBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'haarPrices' depends on axioms: [propext, Classical.choice, Quot.sound]
[Overlap.log]
'overlapPrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'augmentedOverlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'cumulantPrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'variancePrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'completePrice' depends on axioms: [propext, Classical.choice, Quot.sound]
[Prices.log]
'walkPrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'treePrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'facePrices' depends on axioms: [propext, Classical.choice, Quot.sound]
[Refinement.log]
'tightenedRoots' depends on axioms: [propext, Classical.choice, Quot.sound]
'tightenedDerivative' depends on axioms: [propext, Classical.choice, Quot.sound]
'sharper' depends on axioms: [propext, Classical.choice, Quot.sound]
[Response.log]
'squareTail' depends on axioms: [propext, Classical.choice, Quot.sound]
'derivativePrices' depends on axioms: [propext, Classical.choice, Quot.sound]
'fullSquare' depends on axioms: [propext, Classical.choice, Quot.sound]
[Seven.log]
'treeBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'pairBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'pairExponent' depends on axioms: [propext, Classical.choice, Quot.sound]
'seven' depends on axioms: [propext, Classical.choice, Quot.sound]
'residualPrices' depends on axioms: [propext, Classical.choice, Quot.sound]
[Wind.log]
'windInputs' depends on axioms: [propext, Classical.choice, Quot.sound]
'windMain' depends on axioms: [propext, Classical.choice, Quot.sound]
'windError' depends on axioms: [propext, Classical.choice, Quot.sound]
'windSum' depends on axioms: [propext, Classical.choice, Quot.sound]
```


## What is still owed

**PROVED, exact residual and sufficient estimate.** With separate switches on the two vertex integrals use
\[
 \mathcal Z(\lambda,\mu)=Z_0\,\nu_b\!\left[
 (1+\lambda(Q_U-1))(1+\mu(Q_U-1))\right].
\]
It is positive on the switch square. Integrating \(\partial_\lambda\partial_\mu\log\mathcal Z\) gives \(D(Q_U)\), killing every one-switch term. The two factors still integrate independent fields on the **same** spatial links. The refinements above use separate switches on the face factors in (4) and then keep the log differences including terms linear in the new exponent against the two different tilted laws. No auxiliary variable has been passed between slabs.

For \(M=M_{\rm w}\), define \(\eta_j=M^j\nu_b/\nu_b(M^j)\), \(R_M=Q_U/M\), and
\[
 L_M=\log R_M
   =\sum_{\substack{|S|\ge8\\ S\ {\rm not\ winding}}}\psi_S
           +\sum_{\substack{|S|\ge13\\ S\ {\rm winding}}}\psi_S .
\]
The exact unpaid term and a sufficient budget from (28) are
\[
 D(Q_U)-D(M)=\log\eta_2(e^{2L_M})-2\log\eta_1(e^{L_M})
                    \ \stackrel{\rm wanted}{\le}\ 0.0122 .
 \tag{29}
\]
The two projections of the missing factor onto the constant and its fluctuations can also be separated. Let \(c_M=\operatorname{sd}_{\eta_2}(R_M)/\eta_2(R_M)\) and \(d_M=\sqrt{e^{D(M)}-1}\). Then
\[
 \frac{\eta_1(R_M)}{\eta_2(R_M)}\ge1-c_M d_M,\qquad
 D(Q_U)\le D(M)+\log(1+c_M^2)-2\log(1-c_Md_M)
 \tag{30}
\]
whenever \(c_Md_M<1\). Indeed the density of \(\eta_1\) relative to \(\eta_2\) has squared norm \(e^{D(M)}\) and mean one. Apply Cauchy–Schwarz after centering both that density and \(R_M\), and use the definition of the second moment. No lower bound close to one on \(\eta_2(R_M)\) by itself is needed.

Thus **any one** of the following uniform estimates would suffice. They use different remainders.

| \(M\) | Bound on \(D(M)\) | Sufficient \(c_M\) |
|---|---|---|
| \(M_{\rm w}\) of (27) | \(0.0503\) | \(1/40\) |
| \(M_7\) of (21) | \(0.0486\) | \(0.028\) |
| \(M_*\) of (16) | \(0.0473\) | \(0.03\) |

Use \(\log(1+c^2)\le c^2\) and \(-\log(1-x)\le x/(1-x)\) with \(d_M\le0.23,0.225,0.221\), respectively (`refinedFull`, `residualPrices`). Separately, on the **full** \(Q_U\) the pointwise bounds used in (15) give only \(0\le D(Q_U)<100\) directly, since \(\nu_b(Q_U^2)\le e^{82}\nu_b(Q_U)\) and \(\nu_b(Q_U)>e^{-18}\). The controlled high-degree tail of (15) does not imply a small \(c_M\). Even one eight-cycle in \(L_M\) has a degree-eight fundamental term far below that cutoff.

**CHECKED by this author, limit of the method.** A planar \(2\)-by-\(2\) perimeter always has a multiple of four selected links. Its four links in each direction all have the same transverse parities, since the opposite sides are two units apart. Thus a selection gives zero, four or eight selected links and never the two required by the chord estimate. A straight winding line similarly has zero or eight. The latter case was treated in (27). There are also two squares meeting only at a vertex on eight links. Their vertex integrals cannot be assumed independent on grounds of disjointness of links, as the computation with \(W_4,W_8\) illustrates. An estimate uniform over the remaining supports in (29), controlling their joint fluctuations with the Wilson action and both tilts, is the first missing physical estimate in this argument. The finite polynomial test (18) is a different outstanding sign problem.

**ARGUED, unresolved.** No exact violating background was obtained. The Haar projection check and the GUIDE do not certify (T). I have no proof of any of the three sufficient bounds in the last column, and no sign calculation for (18). The restriction of the chord calculation is a limitation of this method alone. No inference about the continuum comparison or a hidden slab channel follows.

RESULT: Unresolved for (T). With the full spatial action, proved uniform log excess below 0.0486 for the exponent summed through seven-link supports and below 0.0503 after adding winding supports through twelve. Proved a separate truncation error below 0.0001 in (17) for the actual target. The chord estimate misses some contractible eight-link supports. The first unproved step is bounding the joint remaining log contribution (29) by 0.0122 or otherwise controlling it sufficiently. No counterexample or audit status.
