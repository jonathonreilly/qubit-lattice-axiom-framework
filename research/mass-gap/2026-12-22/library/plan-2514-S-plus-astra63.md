> **Expert prompt · Alain Connes** (my reconstruction, not a quotation)  
> Win by proving that continuation and recursive local subtraction commute with the map between the two descriptions of a labelled graph. Shell matching stops too early, a finite catalogue misses nesting, and global smoothness may cost more than uniqueness needs.  
> Try to break the map at a marked contraction first. Keep tensor slots, all regulators and the empty and full forests visible. Prove equality before projection, or isolate the first coefficient no permitted identification removes.

# S+ · What survives continuation and subtraction?

**ARGUED — choice of question.** I would keep the four-dimensional existence and positive spectral gap problem and ask here which *specified short-distance data* can be carried into a construction. A normalization of a formal series alone cannot supply the theory or a spectral bound. “Ordinary” needs an independent prescription for the same regulated objects before an equality of whole germs makes sense. I will first seek equality in fixed conventions, then ask what is invariant. No purchase, account or publication is needed.

**Protocol.** L is the staged lane at the supplied tip 799a847aa, N the staged November YangMills directory. S and C denote L/library/plan-S-astra63.md and its -check.md. File ranges below are inclusive. CHECKED denotes inspection or a test by this author, or the named verifier. No reliance on replay of the base construction.

**Falsifier fixed before testing.** Use the first admissible marked proper subdivergence and a containing subtraction. Compare the two orders of applying its local tensor to the complement and integrating the remaining parameters. A changed scale power, a derivative acting on the wrong factor, a changed label weight or a nonzero Laurent coefficient after the specified common identifications fails the corresponding matching assertion. Also test whether the asserted face bounds survive the simplest degenerate boundary. Failure of an auxiliary bound alone kills only that argument. Success in a test establishes neither all-order continuation nor the forest identity.

**PROVED — reading guide.** The answer to both questions is **yes**, under the common prescription of §2. For G1′ the closed-cube estimate (E) and the radial interchange (H)–(I) give (14). The key to (21) is to vary the upper length of a *prepared* sector. Its variation has no pole, so its pole tensor is homogeneous by (L). Cutting at the first selected counterterms then gives the ordinary preparation (N) by a bijection, including overlap and marked parts. Sections 3–5 constitute the bulk and single-mark proof. They require no public OPE theorem.

For G2 the position comparison (W) and calibration are in §§6–9. Sections 10–13 distinguish what the graph estimates imply directly about a shrinking cluster from what transfers with an imported determination. Formula (AN) isolates the remaining physical field identification. For G3 all upper lengths refer to the heat integrals. The result specifies no physical volume. The scope and first unresolved test are collected in §16.

## 1. First test and target

**CHECKED (author, discrete checks in Probe.lean).** At order zero there is only a mark. Expand its polynomial in external and paired momenta. Every self-pair with a monomial of loop degree \(j\) gives a shell power \(2-D-j\) from the two gauge slots and the measure. This is strictly negative at zero regulator, so even several independent self-pairs give no ordinary pole. I tested the first two-vertex possibility at order one. Use the trivalent \(g^0\) part of a height-six, grade-three curvature mark (e.g. three different curvature components contracted with the invariant bracket), a cubic gauge vertex and three labelled parallel lines. This is a test of slots in the allowed span. I do not assume this particular contraction is a selected basis vector or that its residue is nonzero. The outer word is empty, the inner word consists of two \(A\)'s. All three possible two-line parts through the mark overlap one another.

Delete the spectator and then choose the larger edge of the inner pair. Conversely choose the pair and its order, leaving a one-edge quotient. The lists agree up to reversal. Two ordered choices at each close cancel the halves, and there is no factor for switching sides of the marked bridge. For a trial inner residue \(P_{ij}(q,-q)\) the resonant ray degree is four. At inner upper length \(r\) the coefficient is \(r^{2-6}P(rq,-rq)=P(q,-q)\). It multiplies the spectator shell. Extracting the inner ray coefficient differentiates only the subgraph. In unit coordinates the shell contributes \(r^{4-2}\), the measure \(r^{-4-2z}\), and the polynomial \(r^{-4}\). The quotient uses \(r^{-6-2z}\), as on page **one**. Weighting the collapsed loop again would give \(r^{-6-4z}\), changing even the integrated monomial. The empty word cannot support a degree-six overall ray coefficient. This observation by itself does not cancel the subdivergences.

For the same test the forced edge gives a row \((a,b)\) on the two unit chords. At the corner where both coefficients vanish the chord matrix is still the identity. Its determinant everywhere is \(1+a^2+b^2\) by expansion. No falsification of matching here. This test cannot certify cancellation among pages, the complete tensor residue or uniformity of the analytic operations.

**CITED and ARGUED.** [Jaffe and Witten, pp. 5–6, §4 and footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) put the gap in the vacuum representation and allow subtleties in identifying local fields. I see no contradiction in that problem. I would specify the correspondence as a filtered family with justified mixing, the precision and sense of each short-distance asymptotic expansion (including spectator fields), and require the same nontrivial reconstructed theory to have unique vacuum and \(0<\inf\operatorname{spec}(H|_{\Omega^\perp})<\infty\), for each compact simple group. S+ earns its place because the domain of the evaluator's totalized operations and the loss of line ordering upon contraction can both be settled at finite order. SU(2) in the supplied conventions is included. The arguments operate on the stated tensor data for any release gauge, without passing between global forms of a group.

## 2. The two sides

**CITED / CHECKED (author).** Write M for N/../YM/MS, G/ for M/Graphical/, and omit .lean in source references. S:20–48,53–100,103–156,182–191,265–277,316–326,404–415 set the comparison. C:317–355,496–563 separates positive shells, germs and imported premises. Labels govern the text through the next label.

**PROVED (unpacking the inputs).** At level \(m\) use \(d_m=4+2m\) Euclidean coordinates, old indices and momenta embedded first, new momentum components zero. The field list \(A_\mu,c,K_\mu,c^*\) has parities \(0,1,1,0\), dimensions \(1,1,2,2\), ghost numbers \(0,1,-1,-2\). Use the same release color coordinates, representation, metric and commutator on both sides. Write \(d(w)\) for total field dimension, \(p\) for all real momenta, and \(D=4+2z\). Use individually labelled external slots, in derivative normalization, the bulk interaction part of the connected amputated kernel on \(\sum p=0\) (including vacuum if requested), and one distinguished mark at the origin on arbitrary words (spur \(-\sum p\)). For analytic estimates only extend the bulk to **all** words by the evaluator's routing.

With \(Q_{\mu\nu}=[A_\mu,A_\nu]\), \(F^0=dA\), \(\partial_\mu=ip_\mu\), the log weight uses
\[
 B=g(-F^0\cdot Q/2+K_\mu\cdot[A_\mu,c]+c^*\cdot[c,c]/2)
          -g^2 Q\cdot Q/4 .
\]
The cubic curvature products agree since even. The negative scalar phase multiplies the negative scalar variation. Expand M/Motif/{Receipt:13–22,Channel:10–13,Beat:18–20,Matrix:16–25,Vary:12–16,26–30,Plateau:27–31,Pulp:10–24,Shift:10–13,26–30}. The ranks are \(3,4\), the degree \(4-d(w)\). There is no stand-alone free propagator. With \(r=e^s, P=q^2\), each pair carries \(ds\), the color delta and
\[
 C_s^{A_\mu A_\nu}(q)=2r^4 e^{-r^2P}(P\delta_{\mu\nu}-q_\mu q_\nu),\qquad
 C_s^{cK_\mu}(q)=C_s^{K_\mu c}(q)=2r^4e^{-r^2P}iPq_\mu .
\]
Other pairs vanish. Use first endpoint momentum \(q\), second \(-q\). For a scalar antighost comparison substitute \(K_\mu(p)=-ip_\mu\bar c(p)\) on contracted slots and on external ones when restricted, and remove the scalar source. Reversal of the odd propagator accounts for the antighost-first contraction sign. An arbitrary open source word remains a comparison in the extended calculus. See M/{Arts/Par:9–21,Arts/Range:11–22,Landau:17–31,LandauCost:13–14,Properties:28–33,City/Lines:11–17}, G/Lines:17–35 and S:53–100.

For a mark let \(h,k,v\) be **its own** height, internal grade and item. Take \(A_a=(X.\mathrm{optics}\ h\ v)(a)\) for \(X:\mathrm{Booked}\ B'\). The coupling \(g\) is independent of \(z\). The first conjunct of the law, M/{Mach/Land:10–15,Mach/Pick:11–13}, is a span condition on the *function of the coupling*. Thus the coefficients come from finite sums with fixed color arrays of products of \(k\) ordered covariant jets of \(F^0+gQ\), axes in the first four, with \(\sum(2+\#\mathrm{jets})=h\). Indeed the generators have these factors by M/{Mach/Mark:13–19,27,Mach/Plate:18–21,Halo/Air:21,Lifting/Brand:11–18,Motif/Pulp:10–19}. Equality of the evaluated polynomials gives coefficient equality on each word. The base curvature has one field and one derivative, or two fields and one \(g\). Every further covariant derivative adds a momentum or one field and one \(g\). Hence nonzero \(A_a\) has rank \(k+a\le h\), only \(A\) slots and momentum degree \(h-k-a\). The empty product is allowed. All vertices are even graded symmetric derivatives since expanding the graded product selects positions with the shuffle sign and each field is a singleton. No internal trace unrelated to an argument is needed at a leaf. In particular the curvature sums in \(B\) have their indices tied to vector slots.

**CITED (premises for the specific public labels).** M/{Menus/Glyph:8–14,Rake/Sequence:11–14}, G/Leading:10–13 and N/PerturbativeMatching/GraphCoefficients:19–33,43–49 use the common upper sector, individual heights, grades and basis indices. Use \(B'=\mathrm{portDeck}\ G\) and \(X=\mathrm{OpenAxis.Plot}\ B'\). The premises are the typed deck with its stated basis and the Booked law for that plot. For comparison with the polynomial representative one additionally uses, **at every coupling as a family at all levels**, the invoice evaluation equality (priceR) of M/../FVA2/Position/Table:50–63 for \(\mathrm{Theater.Resume}\ B'\ h\ k\) applied to the real basis element, and the same seed map (Browse:25–34,49–62). The free \(g=0,m=0\) row alone would not suffice. M/../FVA2/Press/Deck:26–40,49–57 uses the range of the refined section at nonnegative weights, with asserted spanning and disjointness from the null sector (41–48). No numerical choice of a basis, alternative lift, removal of equation-of-motion terms or uniqueness of representatives is inferred. I use the supplied source statements as interfaces without certifying their dependencies. For the identical optics the span law suffices.

### The independent ordinary prescription

**PROVED (definitions and reduction).** Use the numbered connected matchings of S:(1). For \(b=B\) there are \(p_B\ge1\) numbered positive-order vertices. For \(b=M\) take \(p_B\ge0\) and also a last vertex \(*\) of order \(a\ge0\). Retain total coupling order \(n\). Give each vertex its numbered slots, attach the ordered external positions injectively and pair the rest without ordering. Use weight
\[
             \frac{\epsilon}{p_B!\prod_v r_v!}.
\]
The sign inside index sums moves the odd slots of the vertex lists into oriented pairs followed by the required external order. Apply the vertex derivatives, impose conservation on bulk vertices (strip the redundant delta) and integrate independent loop momenta. This follows also by expanding the Wick expectation of \(\exp B\) and its product with \(A\), taking the connected part. Exponentiation of the pair derivative with factor \(1/2\) gives both orientations and all orders of distinct pairs, cancelling \(2^{|E|}|E|!\) by graded transpose and even pair blocks. Decomposition into components gives the exponential of the connected sum by distributing the numbered bulk vertices, or this exponential times the connected marked component. Thus the logarithm and the marked ratio respectively give these matching weights, including self-pairs and repeated labels.

At fixed log lengths \(s_e\le T\) integrate in dimension \(D\) by the Gaussian moment rule. Each loop contributes \(e^{-2zy}d^Dq/(2\pi)^D\). For scalar loop matrix \(M_0\) in the heat exponent the scalar factor apart from the scale weights is
\[
 (4\pi)^{-LD/2}(\det M_0)^{-D/2}e^{-Q_0(p)}.
 \tag{A}
\]
Here \(Q_0\) is the minimum quadratic cost. Shift to the minimizing mean and sum centered pairings with covariance \(M_0^{-1}\otimes I/2\), counting each free index circuit as \(D\), keeping fixed-axis arrays fixed. These rules follow in integer dimension by completing squares with a linear source and differentiating its exponential. They define the continuation of the moments. The determinant is positive by the chord terms. Integral unimodular loop changes, translations and successive Schur complements preserve the prescription by square completion with the same source. Take the length integrals first where convergent **after** this operation and then continue. The factors \(e^{-2zy}\) are not attached to loops inside an already computed counterterm. A tensor pole is extracted with its open slots in all test spaces together, after its internal traces and before any new trace in the quotient.

**CITED (choice of conventional recursion).** For the spinney form see [Herzog, §3.1, equations (1)–(2)](https://arxiv.org/pdf/1711.06121#page=5) and S:404–415. To remove any ambiguity about the version being compared, here are the rules independently of the November histories.

**PROVED (definition of the right side of (21)).** In one connected matching \(\Gamma\), before its global weight, take a subgraph by a nonempty subset of actual internal edges and their incident vertices. Expose every leftover half-edge there, even two ends of an omitted edge. A part must be connected with at least one loop, stay connected under deletion of any single internal line (1PI), and have
\[
      \omega=H-d(w_\gamma)\ge0,\qquad
      H=4\ \text{without a mark},\quad H=h\ \text{with it}.
\]
This degree follows by summing vertex degrees, line powers \(d_i+d_j-4\) after length integration and \(4\) per loop, using \(L=|E|-|V|+1\). It is an upper bound when particular components cancel. Define the preparation \(\bar R_\Gamma\) by summing the integrated quotient over sets of **vertex-disjoint proper** such parts, including the empty set, inserting \(C_\gamma=-K\bar R_\gamma\) at every contracted vertex, with \(K\) the full negative Laurent projection. Replace a part through \(*\) by a mark of the same height. Pass the complement momenta and field indices, with signs, into each open slot. Keep all quotient edges including newly created self-loops. Use no new vertex factorial at this substitution. Define \(R_\Gamma=\bar R_\Gamma+C_\Gamma\) if eligible, \(\bar R_\Gamma\) otherwise. The preparation and projection use the same reference \(T=y=0\) initially. Sum with the original weights. With fixed edge endpoints one may put the entire Koszul permutation sign outside this recursion for fixed species, or factor it by using a consistent boundary order each time. The latter signs compose because each internal pair block is even. Recursive expansion is the nested forest convention. Parts sharing a vertex without containment cannot be contracted simultaneously to separate vertices. In particular this prescription does not assume independent projections on overlapping parts.

## 3. Analytic lemma, including the domain of actual pole selection

**PROVED.** Call a local input of height \(H_v\) admissible here if, for fixed species, it is a finite sum of polynomial tensors in all incoming momenta of degree **homogeneous** \(H_v-d(w_v)\), zero in negative degree, made from deltas, momentum components, color and fixed four-axis arrays, with meromorphic scalar coefficients at 0. Use stable formulas at every test level (no hidden test-dimension traces). Assume a common finite pole bound and disc, finitely many ranks, even vertices, and the same height pattern, \(4\) except possibly one mark. One can keep prescribed boundary slots throughout. No permutation symmetry of a single component is needed. We prove the sector lemma for these inputs, permitting a pole polynomial itself as a leaf. For the continuation to a left half-plane use constant or finite Laurent leaf coefficients, the only cases needed for integral representations below. More general meromorphic scalars can simply be factored out of the continued integrals.

A sector recursively chooses one largest remaining edge, then does so in each component after its deletion. Stop at isolated vertices. With one child it is a close, with two a bridge. Use bulk left if marked, and \(q=-\sum u\) from its exposed left word before prepending the endpoint, with \(-q\) on the right. For the off-conservation analytic extension keep that choice even in bulk. Net discrepancy passes entirely to the right child, and closes leave it unchanged. Thus every substitution is linear on all momenta. On the comparison locus it solves exactly the conservation equations since the bridge edges are a spanning tree and the close momenta are free. Leaf elimination uses only addition, negation and coefficients \(\pm1\), giving integer affine routing inverses.

At target height \(H\), if \(\ell\) uncollapsed closes remain, simultaneous log-length shift by \(t\) gives the rule
\[
 S_{\ell,H}(t)F(p)=e^{(d(w)-H-2z\ell)t} F(e^t p).
 \tag{B}
\]
Indeed a line at shifted length has factor \(e^{(4-d_i-d_j)t}\) times the unshifted one on scaled momentum, a vertex the factor \(e^{(d(w_v)-H_v)t}\) in this convention, and each freely integrated momentum \(e^{-Dt}\). Use \(\sum H_v=4(|V|-1)+H\). The determinant in (A) gives the complex volume exponent. This proof applies equally to a contracted vertex. The scalar poles in it cost no new shift.

### A closed cube bound with constants

Normalize the top length to 1. Put \(u_e=\exp(s_e-s_{\rm parent})\), parent log length 0 at the root. The logarithmic Jacobian is one by triangularity. At each node use its **own** unit scale, scaling the entering external momenta by \(u_e\). Call its subtree \(D_e\), its number of closes \(\ell_e\), and its output dimension and height \(d_e,H_e\). Fix the species, including which endpoint is the ghost. Formula (B) factors out
\[
 \prod_{e:\ell_e>0} u_e^{d_e-H_e-2z\ell_e}
 \quad\text{and, for the remaining nodes, instead}\quad
 \prod_{e:\ell_e=0} u_e^{4|E(D_e)|}.
 \tag{C}
\]
All measures are \(du_e/u_e\). To see the second product, take each maximal no-close subtree at the scale of its parent. Omit its internal changes of momentum scale. All edge momenta are now fixed by conservation or by the stated extension. Each line has its absolute length relative to that parent to power four in front of a polynomial independent of those lengths and a heat Gaussian. A ratio occurs in exactly the lines below it including itself. This proves the formula on the open cube and leaves **no division by any ratio** in that tree. It also handles an all-tree diagram and large \(h\).

For clarity one can generate all coefficients of the remaining Gaussian as follows. Start with rows selecting \(p\). At a positive-loop node multiply old rows by \(u_e\). At a bridge append minus the sum on the left and its negative to the two children. Record that forced row for the heat cost. At a close introduce a new independent row selecting \(Q_e\), append it and its negative to the child, and record \(|Q_e|^2\). Within the flattened trees just described append the forced rows without scaling, multiplying the recorded heat row by the product of the tree ratios along its path. Induction gives polynomial entries in every row and gives exactly
\[
 |Q|^2+|B Q+b p|^2,\quad M_0=I+B^\top B,\quad
 \mu=-M_0^{-1}B^\top b p,\quad
 Q_0=p^\top b^\top(I-BM_0^{-1}B^\top)b p .
 \tag{D}
\]
Rows act identically on vector components. The numerator before integration is a polynomial in these rows, \(p,Q\) and Kronecker tensors. This derivation may first be made with ordinary Gaussians. In (A) changing each chord to its own unit coordinate has exactly the Jacobian in (B), once per affected close, and the corresponding covariance change. This verifies (D) for the continued moments without interpolating an unknown scalar function of dimension.

Here are quantitative bounds. Work even on the real box \([-1,2]^E\), taking the smooth formula after stripping (C). The matrix \(M_0\ge I\) there. For order \(r\) bound derivatives of a scalar polynomial \(P=\sum c_\alpha u^\alpha\) by
\[
 N_r(P)=\sum |c_\alpha|\,2^{|\alpha|}(1+|\alpha|)^r .
\]
Use sums of entry bounds for matrices. Write \(J=\det M_0\) (1 if empty), so \(1\le J\le N_0(J)\). Set \(A_r=\max(1,N_r(J))\). Derivatives of \(1/J\) of order at most \(r\) are bounded by
\(U_0=1,\ U_r=1+2^r A_r U_{r-1}\)
by differentiating \(J(1/J)=1\) and isolating the undifferentiated \(J\). Thus entries of \(M_0^{-1}\) are bounded through order \(r\) by \(2^r U_r N_r(\operatorname{adj}M_0)\) for nonempty \(M_0\). For compact \(Z\) in the \(z\)-plane put \(b_Z=\max(1,\sup_Z |D/2|)\). A bound on \(J^{-D/2}\) starts at \(V_0=A_0^{b_Z}\) and one may take
\[
 V_r=V_{r-1}(1+3^{r} b_Z U_r A_r)
\]
by differentiating once as \((-D/2)J^{-D/2}J^{-1}\partial J\), then distributing at most \(r-1\) derivatives. Every other coefficient of (D) is bounded by sums and products, using \(2^r\) times the product of two order-\(r\) bounds at a multiplication. In particular all mixed derivatives through order \(r\) of \(Q_0\) are bounded by \(W_r(1+|p|)^2\), where \(W_r\) can be taken as twice the sum of the entry bounds of its coefficient matrix, including vector components. Since \(Q_0\ge0\) by minimization, a derivative of order \(j\le r\) of its exponential is bounded by
\[
 (1+r)^r(1+W_r)^r(1+|p|)^{2r}.
\]
Indeed differentiating the exponential gives one term per partition of the \(j\) derivative positions into nonempty blocks, with a derivative of the cost per block. There are at most \(j^j\) for \(j>0\). Empty derivative has bound 1.

After clearing scalar leaf poles, the moment numerator is a finite sum of products of these coefficients, at most the original polynomial degree \(b_0\) in \(p\) by the mean and covariance rule. Apply the same product bound to each term (a momentum factor has normalized bound 1 against \(1+|p|\)). With (A) this yields for the stripped smooth part \(f\)
\[
 \max_{|\alpha|+|\nu|\le r}
 |\partial_u^\alpha\partial_p^\nu f(u,z,p)|
 \le C_{r,Z}(1+|p|)^{b_0+2r},
 \tag{E}
\]
where the preceding finite sums and recurrences, multiplied by the supremum of the scalar factors on \(Z\), give sufficient constants. One may include the positive \(u_e^{d_e}\) in \(f\) using \(N_r\) (here “positive” includes exponent zero). All \(z\)-dependence is entire after the specified Laurent clearing. Cauchy estimates on a slightly larger compact give the corresponding \(z\)-derivatives. Constants may depend on level, word, history and chart. Powers and pole radii below do not need a supremum of those constants. This proves smoothness simultaneously at intersecting faces.

### Continuation and the order of operations

**PROVED.** Take \(\ell_{\max}\) at least 1 bounding the number of chords in these sectors. After (C), absorb \(u_e^{d_e}\) on the loop nodes into (E). With \(\beta_e=-H_e-2z\ell_e\) apply on each such coordinate
\[
 {\cal M}_e f=
 \int_0^1 u^{\beta_e}\left(f(u)-\sum_{j=0}^{H_e} f_j u^j\right)\frac{du}{u}
 +\sum_{j=0}^{H_e}\frac{f_j}{\beta_e+j},
 \qquad f_j=\partial_u^jf(0)/j!.
 \tag{F}
\]
For sufficiently negative \(\Re z\) every loop exponent in (C) is positive in real part. This is a domain for (A) integrated in parameters. No original radial integral is assumed there. In that half-plane (F) is just integration. For a term of the expanded product with remainder set \(U\) and jet set \(V\), before scalar denominators its integrand apart from the weights is bounded by
\[
 \|\partial^{\alpha} f\|_\infty
 \prod_{e\in U}\frac{u_e^{H_e+1}}{(H_e+1)!}
 \prod_{e\in V}\frac1{j_e!},\qquad
 \alpha_e=H_e+1\ (e\in U),\quad \alpha_e=j_e\ (e\in V),
 \tag{G}
\]
zero otherwise, supremum over ratios only. This is repeated one-variable Taylor remainder with integral kernel \((1-v)^H/H!\) at \(uv\). Mixed derivatives commute by (E). The same formula holds with external derivatives first. On a compact whose largest real part is \(c<1/(2\ell_{\max})\) one can use \(c_+=\max(c,0)\). Each integrated loop remainder then costs at most \(1/(1-2c_+\ell_e)\), each tree coordinate \(1/(4|E(D_e)|)\), apart from (G). Log derivatives are controlled by \(\int_0^1 u^{a-1}|\log u|^k du=k!/a^{k+1}\) for \(a>0\) by substitution and integration by parts. This proves local uniform convergence, differentiability and holomorphy away from the indicated denominators by domination, and Fubini for all these remainder integrals. It gives the continuation on the connected half-plane \(\Re z<1/(2\ell_{\max})\). Scalar poles aside, at most one pole per loop-bearing node occurs near 0. For \(|z|<1/(4\ell_{\max})\) the nonresonant denominators have modulus at least \(1/2\), while for \(j=H_e\) multiplication by \(z\) clears the pole. In particular one radius and one pole bound work for all levels and all words of a finite history.

The actual root functional on a word has \(f(u)=u^{d(w)}F(up)\). The functions M/{Hem/Aryl:11,RayRules:83–87,RayLimit:38–42,Charted:50–52} give exactly \(f_j\), zero below \(d(w)\). At a finite lower cut \(\delta=e^{\rm cut}\) the polynomial terms integrate to \(f_j(1-\delta^{\beta+j})/(\beta+j)\). The tail in G/Sector:16–28 adds the missing lower terms. What remains converges by (G). At \(\ell=0\) there is no tail and the root belongs to a no-close tree, already integrable. Thus the actual limit is (F) or the tree integral, at nonzero sufficiently small \(z\), whenever the child evaluation may be passed through. Here and below we only infer limUnder values from genuine limits.

We give that interchange in detail. The induction hypothesis includes (E)–(G) for every child as a function on *unrestricted* external momentum space, for all finite derivative orders and levels. A finite fixed linear substitution of operator norm \(a\) costs at most \(\max(1,a)^r\) on operator derivatives of order through \(r\) and \((1+a)^b\) on growth of degree \(b\), with finite coordinate norm conversion if needed. At a bridge both child sets of variables are disjoint. Apply (G) in each and multiply, with the forced linear substitutions. Shell derivatives at unit scale have polynomial bounds. This proves joint smoothness and interchange at a bridge. The same proof applies to one-parameter rays, or to the root variable \(u\) scaling the external data on \([0,1]\) (differentiate \(up\), adding at most a polynomial per derivative).

For a close, G/Lines:36–45, M/{Plane:53–58,Arts/Tall:12–14,Arts/Meter:14–15,Arts/Rare:10,Arts/Step:11–12,Arts/Par:16–21,Arts/Cabs:10–13,Rock/Stone:13–15} use both ordered endpoints with half the shell. At output level \(m\), \(q=(x,t,0)\) at level \(m+1\). Old data are zero-extended with momenta \(\lambda p\). Sum the ordinary trace there plus \(2(z-m-1)\) times the equal fresh vector diagonal at level \(m+2\), with both slots and old data lifted. Only the \(AA\) term survives in that diagonal. Put \(R(t,\lambda,p)\) equal to this sum integrated in \(x\in\mathbb R^{d_m}\). The remaining operation, by M/{Arc/Leaves:11–13,Arc/Pumps:11–13,Arc/R1:9,Train/MeasureD:11–13}, at unit scale and \(y=0\), is
\[
 \frac{\pi^z}{(2\pi)^D\Gamma(1+z)}\,\pi^{-m}2(-1/2)^{m+1}
 \int_0^\infty t^{2z+1}\,{\cal D}^{m+1}R(t,1,p)\,dt,\qquad
 {\cal D}R(t,\lambda,p)=\int_0^1\partial_t^2 R(vt,\lambda,p)\,dv .
 \tag{H}
\]

Take \(|\lambda|\le A\), arbitrary finite \(A>1\). Before the child length functional, a derivative in \(x,t,\lambda,p\) of total order at most \(r\), including also the mixed child derivatives of (G) through total order \(n_*\), is bounded, after stripping the scalar weights, by
\[
 C e^{-|x|^2-t^2}(1+|x|+|t|+|p|)^B,\qquad
 B=b_0+2(n_*+r)+2r+3 .
 \tag{I}
\]
Indeed derivatives of the degree at most three shell polynomial times the Gaussian give a polynomial of degree at most \(3+r\) times that Gaussian, by \(P\mapsto \partial_iP-2q_i P\). Substitution \((x,t,\lambda,p)\mapsto(q,-q,\lambda p)\) has derivatives of orders one and two bounded by \(c_A(1+|p|)\) and higher ones zero. The partition formula for a composite (differentiate an existing block or create a singleton) costs at most \((1+r)^r\max(1,c_A)^r(1+|p|)^r\) times the child derivative bound evaluated at arguments of norm \(\le c_A(1+|x|+|t|+|p|)\). Multiply by \(2^r\) for Leibniz, the finite shell polynomial coefficient bounds and the bounded trace weights on the chosen compact. This gives (I). After the child jets and differences it is multiplied by the factorials and powers in (G). On compacta avoiding poles the remaining weights are absolutely integrable by the preceding estimates. The \(x\) integral costs at most \(\int e^{-|x|^2}(1+|x|)^B dx<\infty\), leaving \(e^{-t^2}(1+|t|+|p|)^B\). Finite-dimensional difference quotients in each coordinate are dominated by the same estimates one order higher on slightly larger compact sets. By induction all mixed partials exist and are continuous. Thus there is joint real Fréchet smoothness, including at \(t=0\), in \((t,\lambda)\) and the external momenta. In particular the directional derivatives in chop really are the derivatives in (H).

Reflection of the first fresh axis fixes all old momenta and indices and negates \(t\). It preserves the summed integrand by the delta tensor calculus in (A) and fixes the extra diagonal. This holds before applying the child functionals, including their jets and remainders. Hence \(R\) is even. On \(|t|\le1\) the supremum of \(\partial_t^i\partial_{\lambda,p}^\nu {\cal D}^k R\) in absolute value is bounded by the corresponding supremum for \(\partial_t^{i+2k}\partial_{\lambda,p}^\nu R\), by iterating the defining integral with \(v^i\le1\). For \(t\ge1\), \({\cal D}R=R'(t)/t\) by evenness, and \({\cal D}\) preserves evenness. The coefficients in \((t^{-1}\partial_t)^k\) multiply \(t^{j-2k}\partial_t^j\), \(0\le j\le k\). Starting with 1, the sum of absolute coefficients grows by at most \(2k+1\) at the next step by the product rule. Thus (I) after the \(x\) integration, with finitely more derivatives, still gives Gaussian decay there. The remaining radial weight is integrable at zero for \(\Re z>-1\). This proves interchange with (G), including all differentiations used by pruning, by absolute domination. For later use the estimates also show that (H) takes a holomorphic smoothly polynomially bounded child of this reflection type to a holomorphic output near zero. No meromorphic representation of such a child by individual holomorphic pages is needed.

To identify the resulting positive-parameter contraction, first use integer auxiliary dimension \(4+2N\) larger than all displayed test spaces. At a bridge an outside index on a gauge line forces an outside diagonal. Reflection kills a child with one such free index. The ghost line has zero outside component. At a close rotate the complementary momentum into the sampled direction. Each diagonal outside \(d_{m+1}\) has equal value, giving the factor \(2(N-m-1)\). These arguments apply to children after Gaussian integration. Upon stripping the common scalar Gaussian factors all these identities are polynomial in the *trace dimension*. Scalar coefficients of local tensors may be held fixed as independent parameters throughout this polynomial argument. Thus it also works for Laurent coefficients without evaluating a germ at large integers. After rotation and tracing, dependence on \(t\) is a sum of \(t^{2j}e^{-a t^2}\), \(a\ge1\), since the complementary axis has no cross term with old momenta and the unit shell contributes \(t^2\). For the zeroth monomial (H) gives
\[
 \frac{\pi^z\pi^{-m}2(-1/2)^{m+1}}{(2\pi)^D\Gamma(1+z)}
 (-2a)^{m+1}\frac{\Gamma(1+z)}{2a^{1+z}}
 =(2\pi)^{-D}(\pi/a)^{z-m}.
\]
Apply \((-\partial_a)^j\) using Gaussian domination. This is exactly the complement Gaussian rule, with the entire Fourier normalization. Consecutive completions with sources give (A), including powers and shifts. This also proves the normalization at any finite shell by (B), or by the same calculation with \(a\ge e^{2s}\).

There is a minor ordering point for trees. When a no-close child is handled before its parent, its integrable factors are those at the **child's upper scale**, which is the parent's running length. After moving its functional outside, (B) at the parent converts all arguments together. If the parent is itself a tree, flatten the whole tree in absolute lengths as in (C), which proves ordinary Fubini there. Otherwise the new root variable occurs in the scaled external arguments at its unit operation, independent of the child ratios. The root jets commute with the child operations by (I) or the bridge bound. The resulting simultaneous remainder bound is (G) applied to (D). This finishes the induction. It avoids treating (H) in dimension far to the left of zero and avoids linearity assumptions on totalized integrals outside their domains.

### The global premise behind minus principal part

**CITED.** G/Block:16–36 uses poleBound on **all pages** of the preparation \(X\), then ruby on the paid Parade at \(y=T=0\) and puts the negative pole on page 0. See M/{Pearl/Flats:11–15,Pearl/Broach:14–18,Alps/Easy:11–14,Hem/Choose:4–5,Shine/Mud:10–11,Shine/Heart:11–18,Shine/Later:12–18,Shine/Perch:7–8,Shine/Pick:12–17,Shine/Purity:10,Rock/Claim:13–16,Rock/Fell:13,Arc/Estate:11,Arc/Terrain:17–19,41–44,Charted:21–26}. The predicate Hol includes a bound on every finite-dimensional linear chart.

**PROVED.** Suppose a preparation is expanded into finitely many sectors with admissible leaves as above, possibly different numbers of remaining loops, each on its own page. Choose the disc and clearing exponent \(b\) commonly, adding leaf pole bounds to the number of loop-bearing integrations along each expanded term, then taking the maximum. All vector components of a given species were summed with the same exponents. Rank support is finite, species choices finite, and the varying test level introduces no denominator near zero (H was computed in (A)). Shrink the disc if necessary for the common gamma factor. Define each cleared page at 0 by its analytic extension simultaneously on all words and levels, and arbitrarily outside the disc. On every closed ball therein, (E)–(G) bound every fixed real derivative by \(C(1+|p|)^{b'}\), where the growth exponent can be chosen separately for each order. On a linear chart \(p=Lx\) use \(1+|Lx|\le(1+\|L\|)(1+\|x\|)\) and multiply the \(r\)-derivative bound by \(\|L\|^r\), allowing norm conversion. This is exactly fell at cost zero and weight one, by the bound form of veg. The pointwise complex differentiability is already proved. This constructs Live for each paid page, with common eventual equality on the punctured disc as **functions**, including the off-conservation bulk values. Zero pages qualify too. Thus Rent holds for some \(b\).

For the actual least \(b_*\) found, those page extensions still exist by the predicate itself. Finite sums preserve their bounds by maxima of exponents and sums of constants. At zero reference scales Parade is the sum, so ruby is on a Live input. Any Lift must read the unique pointwise limit. Dividing after removing that value gives the first Taylor quotient. Iterating reads exactly the coefficient of \(z^i\) in \(z^{b_*}\sum_\ell X_\ell\) (existence follows also by analytic division with the same chart bounds on smaller discs, using the Cauchy circle formula). Therefore
\[
                \mathrm{selectCT}(H,X)=-K\sum_\ell X_\ell .
 \tag{J}
\]
This is a statement of germs. It holds even when \(b_*\) exceeds the pole order of the sum. It gives linearity on the domain proved here, a fact needed before expanding the multiset through projections.

## 4. Locality without assuming a forest theorem

**PROVED.** For either an actual history or a fixed labelled deletion sector, let \(X_\ell\) denote integrated pages before its own counterterm. Children include theirs. The following claims hold inductively.

1. Its pages are finite sums of the sectors just proved, with any stopped child replaced by a local Laurent polynomial on page zero.
2. \(C=-K\sum_\ell X_\ell\) is a stable homogeneous tensor of degree \(H-d(w)\) or zero, including on the analytic extension used by the code.
3. At every finite \(T,y\), the prepared sum
\[
   U(T,y;p)=\sum_\ell e^{-2z\ell y} S_{\ell,H}(T)X_\ell(p)
 \tag{K}
\]
has pole part \(-C(p)\). Adding the page-zero counterterm gives a holomorphic germ, smoothly polynomially bounded on compact scale and regulator sets. A literal is simply its own holomorphic output with no counterterm.

To prove the induction step expand the child pages and combine them by bridge or close. With no use of the parent's projection this gives claim 1 by (B)–(I). The uncollapsed loop count is added at a bridge and increased by one at a close. Coefficients and signs are constant for the relevant allocations. This proves all hypotheses of (J) for the preparation, without presupposing locality of its own projection.

First set \(y=0\). For finite \(T_1,T_2\), \(U(T_2,0)-U(T_1,0)\) is the integral between these bounds of the forced last edge acting at \(s\) on the **full renormalized children at \(s\)**. Indeed for one expanded sector the upper shift in (B) equals changing the upper length of its parameter integral. The difference keeps that edge in the finite strip and leaves its children with upper bound \(s\). This follows on the left parameter half-plane, then by (F)–(I) or by cancelling the common analytic lower tails in absolute log coordinates. To make the continuation in the strip explicit, on compact \(s\)-intervals only the descendants require (F), and (D) in unit coordinates gives the same bounds with bounded external dilations. Near zero their sum is the actual forced operation by (H). Claim 3 for the children and the last holomorphy assertion for (H) show this strip integral is holomorphic, with the analogous chart estimates. It follows that every negative coefficient of \(U(T,0)\) is independent of \(T\).

Here independence is stronger than a pointwise assertion at the reference. Write \(a_{\ell,-j}(p)=[z^{-j}]X_\ell\) and \(A_{-j}=\sum_\ell a_{\ell,-j}\), \(j\ge1\). With a common pole bound \(b\), independence says
\[
 A_{-j}(p)= e^{(d-H)T}\!
 \sum_{\ell}\sum_{i=0}^{b-j}
 \frac{(-2\ell T)^i}{i!}\,a_{\ell,-j-i}(e^T p).
 \tag{L}
\]
Taylor expand each smooth coefficient at 0 through degree \(N\ge\max(H-d,0)\). The remainder after the prefactor tends to zero as \(T\to-\infty\), bounded for fixed \(p\) by \(C_p(1+|T|)^b e^{(N+1+d-H)T}\). Each lower term is a polynomial in \(T\) times \(e^{(j'+d-H)T}\). A negative exponent is impossible unless its total polynomial vanishes, by dividing first by the fastest growing exponential and then proceeding in order. At exponent zero the polynomial must be constant since the left side has a finite limit. Positive exponents disappear. Hence \(A_{-j}\) equals precisely its homogeneous Taylor term of degree \(H-d\), and vanishes if that degree is negative. Setting \(p\) in a zero-dimensional space gives the same conclusion, with constants possible only at degree zero.

These jets have stable tensor formulas. In (D) the only vector operations are dot products, Kronecker connections and the given arrays. In the expanded moments, each free summed circuit has already produced \(D\) or a contraction of fixed arrays. Extracting a finite momentum jet expands the external exponential only to finite degree. The scalar parameter integrations and Laurent coefficients of the resulting finite list of tensors use line-space matrices independent of test level, with all interchanges justified by (E)–(G) and a small Cauchy circle. This proves claim 2 as an identity **before** any contraction of the boundary indices. In particular taking a four-dimensional trace first could turn \(O(z)\) factors times poles into wrong finite terms. No projection onto the original basis of marks has occurred.

Finally
\[
 U(T,y;p)=e^{-(d-H)y}U(T+y,0;e^{-y}p).
 \tag{M}
\]
By homogeneity its pole is unchanged. The scheduled page-zero \(C\) is also unchanged. Pole cancellation gives claim 3, with all real derivatives locally bounded as stated by Cauchy integration after clearing. This closes the induction. A useful consequence for the ordinary prescription is that using the actual scale weight on every *remaining* loop at any finite \(y\) leads recursively to exactly the same pure counterterms.

**PROVED (top pages and (14)).** Let \(L(D')\) count original close nodes. In a loopless history the tree is integrable with no \(z\)-dependence, so (J) is zero. Otherwise every stopped nonzero child removes at least one close. Induction in G/{Diagram:17–42,Lines:29–45,Block:16–36} now gives support \(\ell\le L(D')\), top page the pure sector with no stopped nodes, lower pages all terms with at least one stop, including the root stop. Do this before adding histories on equal page indices. Missing entries are zero by the formulas, also if the prescribed operations are evaluated at a zero input.

For the top-page sum, (E)–(I) permit evaluating each fixed-length Gaussian sector by the actual nested limit. In the convergent parameter half-plane the recursively ordered regions partition the log-length domain, up to ties. Their labels and weights are those of S:(14a), with an average over the auxiliary edge names if used. Thus uniqueness of continuation gives at every fixed finite order
\[
 \sum_{D'} e^{-2zL(D')y} S_{L(D'),H}(T)P_{D'}(L(D'))=
             {\cal W}^{\rm par}(z;y,T)
 \tag{14}
\]
on the stated words at all levels, as full meromorphic germs. The incidence argument including its extension to stopped nodes is given next. The proof uses no common convergence strip for the unprocessed radial integral and the bare UV integral.

## 5. From ordered sectors to all proper subtractions

**PROVED.** The following argument works one numbered matching at a time. No identity of an individual history with an entire matching, or of the ancestors of a particular edge with all possible forests, is used.

### Resolving the labels through the projection

Use M/Dock/Recipes:6–7 and G/{Enumeration:12–24,Ladder:12–22,Diagram:17–42,Leading:10–13}. The multiset in bulk enumerates positive splits \(i+j=n\), either component first, no bulk at zero. With a mark it enumerates \(i>0,j\ge0\), bulk first, including \(i=n\). Remove the maximal run of closes and one recovers either the literal or exactly the two recursive entries and their split. Each run length is listed once. The bounds \(2n+2,2n+h\) on the rank before a run follow by induction, since a bridge consumes two slots and a close consumes two more. Projection preserves the boundary word and cannot create a missing rank. More sharply the surviving boundary has \(n+2-2L\) or \(n+k-2L\) slots by counting the original vertices and edges. Here \(L\) continues to count the original closes even after a stop. In particular no legal nonzero term is lost to padding.

Give all bulk leaves distinct names in every way with the common factor \(1/p_B!\), and expand each derivative at a leaf as the signed average over bijections to its numbered slots with factor \(1/r_v!\). Graded symmetry proves this identity even for repeated arguments. One can carry the external positions as formal names at every intermediate boundary. On a split, M/KoszulAllocate:23–27,48–52 sums over all subsets of positions, with sign for inversions between right and later left odd positions. This follows by induction on the head, which crosses the remaining left word just when sent right. With endpoints prepended, the further move from \((i,u)(j,v)\) to \((i,j)(u,v)\) costs \((-1)^{|j||u|}\), exactly G/Lines:22–30. An ordered close requests the pair already first. Pair blocks and complete nonzero vertex lists are even, so these moves compose to the Wick permutation, including a closed ghost loop sign without any further divisor. A subgraph with internal pairs removed still has even total parity. Its exposed order may be changed with the transported Koszul permutation. Projection is linear and changes no such sign.

More explicitly, for a labelled sector assign a boundary order to the half-edges of each component. Contract the incident sublists in these orders, including the sign of the permutation back to the parent's requested list. These tensors may remember which slot was attached where. Under a boundary reordering **transport the attachment map as well**. At a leaf this is the signed slot bijection. At a bridge and close it follows by composition of the preceding permutations. At a projection it follows coefficient by coefficient from (J). Thus the tensor for a fixed port assignment need not itself be symmetric under moving field values while keeping the assignment fixed. We never expand a counterterm as an independent new symmetric vertex with a new set of factorials.

Conversely, start with a matching and a recursive choice of largest edges. Expose the ends of the chosen edge. If connected after deletion, choose either end first and prepend the ordered pair. Otherwise restrict the existing boundary to each component, prepend its incident end, and choose either component first in bulk or only the unmarked one first in marked mode. The restriction fixes the allocation of positions and hence the child orders and words. Recurse to the literals to recover precisely the leaf names and slot assignments. The rules invert each other. Distinct sets of names can be assigned in both ways even on two identical bulk subtrees. Reversing endpoints changes the covariance by the same graded sign as exchanging the slots after negating the momentum. Exchanging two bulk children costs in total \((-1)^{(|i|+|u|)(|j|+|v|)}=1\) on their support, using conservation for the reversed bridge momentum. These identities are on the comparison locus. A close reversal includes change of routing, justified by (A) and (H). Thus the two ordered choices cancel each close half and each true-mode bridge fee, respectively. A marked bridge has no such choice or fee.

These inversions may be performed **inside** a stopped node. First resolve the finite contributions to its preparation, keeping the vector sums needed for the radial rule. Then (J) permits projecting their sum by projecting each labelled contribution, without any change of pole-bound convention. Section 4 applies separately to each such sector, since its induction uses only a forced final edge with renormalized children, regardless of the fees, fixed attachments and external slot order. Internal orientations therefore have the same cancellation after projection. A bulk part is always tested at zero net, even as a child of a marked part, and the ray derivatives there remain in that locus. This proves that the multiset sum is exactly the weighted sum over labelled matchings of the following recursion with **unit** weight for each abstract sector. All extra name and slot factors have remained at the original graph. It proves the multiplicity assertion used for (14) by omitting the stops.

### Cutting the sectors

Fix \(\Gamma\), suppress its weight and resolve endpoint species consistently, retaining vector contractions. Write \(\sigma\) for its recursive deletion sector. Let \(X_\sigma\) be its preparation, \(c_\sigma=-K X_\sigma(0,0)\) its signed stop tensor, \(R_\sigma=X_\sigma+c_\sigma\), using scheduled values for the first and last quantities. A bare isolated vertex has zero stop. A node always includes **all** incident vertices of the edges in the component still being processed, with older removed edges already external. Define \(c(\gamma)=\sum_{\rho\text{ on }\gamma} c_\rho\) in any transported boundary order. At this point even reducible connected subgraphs are allowed.

Expand \(X_\sigma\) by choosing, starting just below the root, either to use a child's signed tensor (stop) or to continue into its preparation. Stop the expansion of that branch at the first such choice. The chosen nodes form an antichain, meaning that none is an ancestor of another. Distinct nodes of an antichain lie on opposite sides of a splitting deletion and are vertex-disjoint. On replacing them by vertices the remaining operations are precisely the **bare sector of the quotient with these tensor leaves**. Indeed each outside close or bridge has the same boundary as before, and the page count is the number of its remaining closes. The stopped leaf scales as its height with page zero by §4. This last fact lets the quotient use ordinary lengths even for a differentiated marked tensor. The signed tensor is evaluated on the incoming momenta, possibly remaining integration variables, inside the numerator of (A). Momentum powers are multiplied and integrated there. Only a subsequent projection on a containing part differentiates or extracts coefficients of the subsequent prepared integral.

Here is the exact inverse needed for the sum over sectors. The data on the other side are

* a set \(S\) of vertex-disjoint, proper, connected nonempty edge subgraphs,
* a recursive sector of \(\Gamma/S\), and
* independently one recursive sector of each \(\gamma\in S\).

Contraction retains labelled dangling slots and all uncontracted edges. Follow the quotient sector from the root while expanding each contracted vertex back to its connected subgraph. Deleting an outside edge gives exactly the same connectivity decision because any path downstairs lifts using paths inside each expanded vertex, and paths upstairs contract to walks downstairs. This holds also when that outside edge is now a self-pair. In the split case every expanded vertex lies wholly on a specified side. Induct until the corresponding isolated vertices of the quotient are reached. Graft their prescribed sectors there and mark their roots as stops. This is the unique possible lift and erases back to the given data. Connectedness and properness exclude a stopped whole root in the preparation. With the empty set we simply have all bare sectors. A stopped sector carries no residual length to order against the outside edges. In particular there is **no interleaving factor** for its former scales. Independent live branches still have the product domain, partitioned by their own successive maxima.

Consequently at fixed \(T,y\)
\[
 \sum_\sigma X_\sigma =
 \sum_{S\ {\rm as\ above}} {\cal W}^{\rm par}_{\Gamma/S}
                       [\,c(\gamma):\gamma\in S\,],\qquad
 c(\Gamma)=-K\left(\sum_\sigma X_\sigma\right)_{T=y=0}.
 \tag{N}
\]
In this formula the notation for the quotient is a fixed graph integral without the original graph weight. Finiteness permits summing the independent inner sectors by multilinearity in their tensor leaves. For each quotient use the ordered partition in the convergent parameter half-plane followed by continuation as in §3. This proves (N) **for germs**, not just for polar coefficients. The second equality follows from linearity after the first preparation, without moving \(K\) across multiplication by a nonconstant germ.

### Why only ordinary 1PI parts survive

By §4, \(c(\gamma)=0\) in negative degree and for a tree. For any graph with a separating edge \(e\), argue by induction in edge number. A proper connected part containing \(e\) still has \(e\) separating, hence zero stop by the smaller case (a single edge is a tree). Every surviving proper part lies entirely in one of the two sides \(U,V\) of \(\Gamma-e\). Conversely arbitrary choices on the two sides, **including each whole side if it has a stop**, are simultaneously permitted. The right side of (N) therefore factors as the integrated forced bridge at the fixed cut momentum times the two full side results at the same upper bound, with the specified index sums and sign. To check this factorization, in each quotient use independent loop coordinates on the sides, no integration for the bridge momentum, and integrate its log length independently up to \(T\). This is valid first for the convergent parameters and then by continuation. The outside-index reflection argument of §3 covers the bridge trace. Its length integral is regular at finite \(T\), even at zero momentum by the shell formula. Each full side is holomorphic by §4. The preparation has zero pole, proving the induction. A *last bridge sector* alone need not have that property.

The remaining subgraphs in (N) are exactly the possible parts of §2. Inducting on edge number, their tensors are exactly the ordinary signed counterterms defined there. The whole graph receives its own \(-K\bar R\) once when eligible. This covers a part with a marked vertex, one-vertex loops, disconnected selections, nested selections inside a stopped tensor, and overlaps. For two overlapping candidates the inverse constructs separate choices in (N) and no joint choice, but allows any eligible containing part to take its own projection of the sum. This implements the preparation even when neither of the two candidates is a node of some particular original sector. The proof requires locality for a **prepared** stop, and makes no locality claim for an arbitrary single expanded term inside that projection.

### Equalities for bulk and one mark

**PROVED.** With all names restored,
\[
 \sum_{D'\in\mathcal E_{b,n}}\sum_{\ell=0}^{L(D')}
     e^{-2z\ell y} S_{\ell,H}(T) P_{D'}(\ell)
       ={\cal R}^{\rm Wick}_{b,n}(z;y,T).
 \tag{O}
\]
In particular subtracting (14) gives exactly
\[
 \boxed{\displaystyle
 \sum_{D'}\sum_{\ell<L(D')}[P_{D'}(\ell)(z)]_m(w)
   ={\cal R}^{\rm Wick}_{b,n}(z;0,0;w)
       -{\cal W}^{\rm par}_{b,n}(z;0,0;w).}
 \tag{21}
\]
The equality with the same dilation and weight on the lower pages holds at arbitrary finite scales as well. Both differences *asked to vanish* are zero, coefficient by coefficient including the positive Laurent tail. The nonempty-forest sum itself need not be zero or regular. By §4 the **total** (O) is holomorphic at zero and G/PricePin:11–13 reads its actual value by punctured limit. In particular if \(a_{\ell,j}(p)\) are Laurent coefficients of the total pages at unit scales, the answer at finite \(T,y\) is
\[
 e^{(d-H)T}\sum_{\ell}\sum_{j=0}^{b}
       \frac{[-2\ell(T+y)]^j}{j!}\, a_{\ell,-j}(e^Tp).
 \tag{P}
\]
This is also a direct scale-convention conversion including pole times evanescent factors. For the empty word and one mark of positive height it tends to zero as \(T\to+\infty\), exponentially times a polynomial. At height zero only a constant mark is possible, unconnected to any other vertex, so the singleton is just that constant at order zero. Bulk vacuum has height four. Formula (P) alone is no estimate on arbitrary fixed nonzero momenta at \(T\to+\infty\).

## 6. Beyond (21) · separated insertions

**PROVED below.** There is a further comparison that uses the same prescription and reaches the position-space *moments* read by graphCorrelation. It is on the open configuration space. It makes no identification on the diagonals. We prove it directly since merely citing an infrared limit of a different implementation would leave the comparison of the two integrands open.

### Several independent sources, finite upper length

Keep a finite ordered set \(S\) of individually named insertions at distinct \(x_i\in\mathbb R^4\). Give each its own height and Booked literal. In the ordinary connected Wick sum use the same bulk and slot factorials and one vertex of each indicated name, without integration over their positions. Impose momentum conservation at bulk vertices. For \(S\ne\varnothing\) take out the translation phase at \(x_S=x_{\min S}\), i.e. use the phase
\[
       \exp\!\left(i\sum_{j\in S}(x_j-x_S)\cdot
                         \operatorname{pr}_4 P_j\right)
 \tag{Q}
\]
where \(P_j\) is the net incoming momentum at mark \(j\). Apply (A) with this additional linear imaginary source. There are \(|E|-p_B\) independent integrations, one per ordinary cycle and one extra for each mark beyond the first. Use \(e^{-2zy}\) on **each** such integration. Equivalently, the marked vertex represents a translated field in the first four coordinates, at zero in the other coordinates, with this common Fourier normalization. It is important to specify the normalization also on free lines between two marked vertices. The MS parts are those with at most one mark as in §2. We will see why no other projection is required here.

**CITED.** The corresponding source is G/{Panels:15–29,ManyRoot:12–37,DeepClusters:12–13,Registered:12–14,NextWick:12–14,Anchoring:11–13,IntegratePins:11–14}, M/{Rake/Cluster:10–12,CoverFlow:24–26,Tone/Beat:10–11,SineMomentum:17–21,Hem/Glory:10}. Positions are in M/Theater/Scale:16–17 coordinates. Distinctness means M/../Space/Configurations:56–66, including when some projections onto individual axes coincide.

**PROVED.** Call a component pure if it contains zero or one mark and mixed if it contains at least two. Pure components are already dealt with. For mixed components the largest edge can give the following operations.

* If it is a close, use the ordered half-shell and its integral on the same set of marks.
* If deletion separates off bulk only, this is the full forced bridge with bulk left. Its positive order leaves the mixed side at strictly smaller order. This is exactly groupedTree with paths \(0,\ldots,n-1\) on that side.
* If both components are marked, put the set \(U\) not containing \(\min S\) on the left. These are precisely picks, once each. The first endpoint momentum \(q\) is free, with the second \(-q\). If \(u\) is the left allocation before adding that leg, the new phase is \(\exp(i(x_U-x_S)\cdot\operatorname{pr}_4(q+\sum u))\). Indeed summing all net momenta at left marks cancels internal pairs and all conserved bulk vertices. This proves (Q) by induction and verifies the sign and side of bring, also if \(U\) itself has several marks. All order splits including either zero occur in touchPair.

For this last operation expand the shuffle product in wickJoin on the list with the two new slots prepended. If both go left, the block crosses no odd slot of the other factor. If both go right, their combined parity is even. Their sums are exactly the two terms subtracted in G/NextWick:12–14, since a pair going into one translated factor has zero net. For the extra diagonal the spectator with lifted arguments has unchanged value by stability under zero extension. In the integral, a spectator independent of \(x,t\) may depend on the ray parameter, but chop differentiates in the \(t\) direction only. The two cross assignments are related by reversal with its Koszul sign and a change of integration variable. They combine to one full shell and the crossing sign of §5. This argument uses convergence and stability verified just below. There is no component-order fee for this split and the two subtractions are not pole projections.

Integrate each of these forces from \(-\infty\) to the current \(T\) in log length, as in mend. A maximal run of \(j\) closes after a split gives exactly the \(j\)-th iterate in runCloses. Before such a run, rank is at most \(2n+\sum_{i\in S}h_i\). Indeed that bound holds for singleton inputs, is preserved at a bulk join by losing two slots, and has two slots to spare at a join of two marked sides. Each close loses two. Thus pinTower is sufficient, and no empty mixed starting literal is needed. This proves the incidence and coefficient bijection by the same deletion inverse as §5. A free momentum at a marked split is required because neither side has its net prescribed. Forced edges solve the other equations by successive elimination with unit pivots. This gives free coordinates with volume Jacobian one and proves the integration count above. The base with no marks inside the public cluster recursion is zero. The bulk schedule there is a separate object.

### Absolute control of the mixed integrals

Fix a recursive sector with all pure stops exposed, i.e. replace maximal stopped subtrees by their tensors. It suffices to estimate a quotient with polynomial vertices and scalar Laurent coefficients. Keep absolute lengths \(r_e\) for the mixed nodes, \(0<r_e\le R=e^T\) and \(r_e\le r_{\rm parent}\) when the parent is mixed. Each maximal pure branch has upper length \(r\) at its attachment. Apply (B) to it and then the pure ratio representation (C)–(D). A literal obeys the same rule with zero loop count. A mixed forced line at length \(r\) has scalar power \(r^{4-d_i-d_j}\) in unit coordinates. A mixed close or free marked join has in addition \(r^{-D}\) from its free momentum \(q=Q_e/r\). There is one \(dr_e/r_e\) per mixed edge.

Here are bounds uniform down to the short end, including for all mixed derivatives in the **pure** ratios needed by (G). Fix \(R\) bounded above, and positions in a compact separated set with minimum pair distance \(\delta>0\). In the variable part of the integrand every incoming momentum at a mixed node is read in units \(r_e\). From its parent it acquires a factor \(r_e/r_{\rm parent}\le1\), or at the root a factor \(r_e\). The rules of (D) therefore give the same cost with \(I\le M_0\le C I\) uniformly. In detail, each free momentum supplies a row of the identity, and forced rows are built by the same additions, multiplications by bounded ratios and flattening of pure trees. Their entries and pure derivatives are bounded by the polynomial coefficient estimate of §3 with the upper bound enlarged to \(\max(2,R)\). One can take \(C=1+\sum_{ij}(\sup |B_{ij}|)^2\). There is no division by a pure ratio in the phase since it is a product of the phase contributions of the marked splits, involving only the old external and mixed free momenta. Write it as \(\exp(i\theta+i\,\xi\cdot Q)\). Here \(\xi\) is real, supported on the first four axes, with zero rows at pure chords. The coefficients of \(\xi,\theta\) can be bounded by a fixed polynomial in \(1+|p|\) and \(1+r_e^{-1}\), directly from the additions and the factors \(Q_e/r_e\).

Completing the square changes the moment mean to \(\mu+i M_0^{-1}\xi/2\) and multiplies the scalar in (A) by
\[
      \exp(i\theta+i\xi\cdot\mu-\xi^\top M_0^{-1}\xi/4).
 \tag{R}
\]
For integer dimension this follows by the real Gaussian Fourier transform with a source (or analytic continuation in the source by Gaussian domination). The same formula defines the complex-dimensional moments. In particular its modulus is bounded by \(\exp(-|\xi|^2/(4C))\).

The important point is to use **terminal** mixed nodes, those with no mixed child. Each must split into two singleton-mark sides, since a close or a bulk split would leave a mixed child. Its own free unit momentum has phase coefficient exactly \((x_U-x_S)/r_e\) in that component's notation. No ancestor depends on that free variable because momentum arguments are passed from parent to child. There is no phase below it. Distinct terminal variables are independent. Hence
\[
             |\xi|^2\ \ge\ \delta^2\sum_{e\ \mathrm{terminal}} r_e^{-2}.
 \tag{S}
\]
Merely finding one oscillatory edge somewhere in the graph would not give this simultaneous estimate.

After clearing scalar poles, any fixed derivatives in pure ratios, external momenta or positions add only powers of \(1+|p|\) and \(1+r_e^{-1}\) to the bounds of §3, by (R), the inverse-matrix bounds and the product rule. All mixed scalar powers on a compact \(z\)-set cost at most additional such powers with constants depending on the upper bound. To absorb these costs, assign each mixed node to a terminal descendant. Then \(r_e^{-1}\le r_{\rm terminal}^{-1}\). Given any \(N>0\), divide the estimate also by \(\prod_{\rm mixed}r_e^N\) and use the same assignment. Each terminal factor is bounded since \((1+x)^A e^{-\delta^2 x^2/(4C)}\) has finite supremum on \(x\ge0\) for any finite \(A\). Thus **before** the pure Taylor remainders the stripped bound, including mixed scalar powers, is
\[
                 C_N(1+|p|)^b \prod_{\rm mixed} r_e^N.
 \tag{T}
\]
All constants can depend on the prescribed derivatives and compact sets. The estimate is uniform on the whole pure cube, also at pure faces where we evaluate jets. Apply (G) on every pure branch. Mixed integrals now converge even on the larger product of intervals \((0,R]\), at a cost \(\prod R^N/N\). With no pure subtractions the same proof works in the initial convergent half-plane of the pure powers. It gives precisely the ordinary fixed-length parametric continuation. There is no new polar denominator from a region where several distinct marks contract together.

To check the nesting in the evaluator, induct in the mixed subtree. At any fixed positive parent length, a mixed child, with its loop integrations already done but parameter functionals outside, satisfies (T) on its own variables, polynomially in the incoming momenta with all required derivatives. The pure children satisfy (E)–(G) with the finite upper dilation. Multiplication by the parent shell and translation phase gives the analogue of (I) with \(e^{-r^2(|x|^2+t^2)}\) and constants allowed to depend on that positive \(r\). The phase has modulus one and derivatives grow polynomially. For a trace on the shuffle product use both child bounds. The argument after (I) gives joint smoothness and exactly the same interchange with all child integrals, both for cross terms and for the two cancelled terms. On lifting the test level the integrated expressions are stable by (A),(R) since no new test trace occurs and phases are in fixed axes. In particular they are invariant under fresh reflections. In the sampled \(t\) direction there is no linear Fourier term and no cross term with old momenta. Thus the same monomials times \(e^{-a t^2}\), now \(a\ge r^2\), prove the Gaussian identification in (H) by differentiation. This verifies all uses of the actual close, and the two cross orientations agree after the full integration. The parent parameter integral can now be taken by (T) on the enlarged mixed subtree. No bound uniform in \(r\) on the *unintegrated* oscillatory momentum integrand has been invoked.

It follows that the expanded mixed sectors are meromorphic and agree with the ordinary prescription near zero. To prove holomorphy of the sum, first fix the last length. At this length the pure children have already been renormalized, the mixed children are holomorphic by induction, and (I) at that length makes the force holomorphic. For the short end the force itself, before the last \(dr/r\), obeys (T) on a common small circle \(|z|=\eta\) after summing the finitely many cleared representations (divide by the fixed circle powers). The maximum principle on the holomorphic force extends the bound to the interior, also for external derivatives by the same estimates or Cauchy's formula. This proves holomorphy through the integral, with all momentum and position derivatives on separated compacta. It gives the actual punctured limit and allows specialization at zero on **full** child forces. It also gives decay faster than every positive power of the upper length at the short end for mixed kernels with fixed or polynomially growing momenta.

Finally the cut-and-graft inverse of §5 applies unchanged with stops allowed just at pure nodes. Contracting a pure part leaves the same mark set and position if it contains a mark. The phase of that part is then carried by the net entering the contracted tensor since bulk nets vanish. Thus one loses neither the anchor nor an external leg. Every ordinary spinney of pure parts lifts. All its quotient mixed nodes are integrated as above. A mixed component has no overall subtraction on separated positions. This proves equality of the full mixed cluster germs at finite scales with the ordinary connected dimensionally continued Wick sum with pure MS forests. The absence of further poles here gives no rule for distributions supported at coincident positions.

## 7. The long end, assembly and a scale check

### Integrable tails in the actual scalar reading

**PROVED.** The infrared limit required by G/Panels:27 is on the empty word. We can take it locally uniformly on a small complex disc for the analytically extended connected sums, with arbitrary fixed position derivatives on compact separated sets. Here is a direct estimate. It does not give a gap.

Fix the orders and labels and work per recursive sector, retaining a pure sector's *whole* renormalized answer. Let \(E_0\) bound the original edge counts, including inside stops. Take a small radius \(\eta\) within the preceding discs with \(2\eta E_0<1\). Write \(s\ge0\), \(r=e^s\), and evaluate the output at \(p=e^{-s}P\), differentiating in \(P\) and positions. A bound of exponent \(\alpha\) below means
\[
 C(1+s)^a(1+|P|)^b \exp\big((\alpha+2\eta E')s\big)
 \tag{U}
\]
on \(|z|\le\eta\), with \(E'\) the number of original edges of the component. Exponents \(a,b\) and constants may depend on the fixed derivative orders, words, levels and compact sets. Use slightly larger compact separated sets to justify differentiating.

For a pure component of height \(H\) the exponent is \(d-H\) by (K) with its page-zero addition, on the circle, then by the maximum principle inside. A constant height-zero mark has no nonempty boundary. Thus on a nonempty word every genuine marked pure child admits exponent \(d-1\), and a bulk child \(d-4\). We claim exponent \(d-1\) on nonempty words also for a mixed result integrated up to \(s\), and exponent \(d-1\) **on all words for its last-edge force**.

To prove this, count exponents at the common running length. Denote the new endpoint dimensions by \(i,j\), the old subword dimensions by \(a_1,a_2\), \(a_1+a_2=d\). At a free integration change to unit momentum. The shell contributes \(4-i-j\), the volume \(-4\) with loss at most \(2\eta\). At a forced bridge there is no volume factor. This gives the following force exponents without the already budgeted \(2\eta E'\).
\[
\begin{array}{c|l|c}
 &\text{sum} &\text{exponent}\\ \hline
\text{close} & -i-j+(d+i+j-1)& d-1\\
\text{two marked sides} &-i-j+(a_1+i-1)+(a_2+j-1)&d-2\\
\text{bulk left} &4-i-j+(a_1+i-4)+(a_2+j-1)&d-1 .
\end{array}
\]
All children here have an endpoint, hence nonempty words. To verify the volume in (H), observe that \(x,t\mapsto e^s x,e^s t\) in the integrand gives \(e^{-d_m s}\) from \(dx\), \(e^{-(2z+2)s}\) from the radial measure and \(e^{2(m+1)s}\) from pruning by the chain rule for chop. Their product is \(e^{-Ds}\). After this substitution all substitutions on \(P\) are fixed linear maps and phases have arguments with factor \(e^{-s}\le1\). Their position and momentum derivatives cost only polynomials. The absolute bounds in (I) and after (H), with the polynomial growth from (U) in place of the child bounds, preserve the table through every fixed derivative. The fees and \(e^{-2zy}\) at fixed \(y\) are bounded. In particular this uses no decay hypothesis on the pure answers as functions of large *unscaled* external momenta beyond their proved polynomial bounds.

For an integrated nonempty output up to \(T\ge0\) the portion \(s\le0\) is bounded polynomially in \(P\) by (T) at upper length 1 applied to \(e^{-T}P\). On \(0\le s\le T\) evaluate the force at normalized variable \(e^{s-T}P\), a contraction even on derivatives. Since \(d\ge1\), integration retains (U) at \(T\) with at most one more power of \(1+T\). This closes the induction. For the empty word the force is bounded by
\(C(1+s)^a e^{-(1-2\eta E_0)s}\).
Its integral past \(T\) is at most
\[
 C(1+T)^a e^{-\kappa T}\int_0^\infty (1+u)^a e^{-\kappa u}\,du,
 \qquad \kappa=1-2\eta E_0>0 .
 \tag{V}
\]
Singletons have the direct pure bound with \(d=0\) and the constant exception of (P). This proves the claim by uniform convergence, including convergence of the derivatives (use the derivative bounds on compact neighborhoods) and holomorphy by locally uniform limits. At \(z=0\) specifically the same argument can take polynomial factors from (P) and zero exponent loss. We have justified the order in the definition, first regularPart at finite \(T\), then irRemoved, and even commutation on these *renormalized analytic extensions*. We do not commute the two limits on separate pole graphs.

### From clusters to the actual position coefficient

**CITED / PROVED.** G/Panels:25–29 calls bouquet. M/Puff/{State:12–23,Live:4,Euler:15–22,Ring:39–48,80–89,Subsets:11–23,37–45} implements ordinary series convolution and ordered subset splitting. Its power \(j\) assigns an ordered disjoint list of \(j\) subsets with union \(S\), and distributes the coupling order among them. This follows by taking the first subset and the complement at each multiplication, the empty-list unit being supported on the empty set at order zero. The empty cluster is zero since the empty recursion in G/ManyRoot:33–37 is identically zero and both limits are genuine. Thus nonzero blocks are nonempty, and each unordered partition occurs \(j!\) times cancelled by phase \(1/j!\). The cutoff \(|S|\) suffices. This is exactly the moment from connected marked components, with vacuum-only components divided out. It also gives 1 for the empty tuple at order zero and 0 there in positive orders.

The basis in M/Theater/Horizon:18–27,65–70 consists of the reduced films in the common sector. Its label of a given height and grade has the same underlying polynomial at larger bounds, by the definition of Letters. Expanding in a larger sector therefore retains the smaller expansion padded with zeros by linear independence. Together with the §2 premises this proves compatibility of the moment computation under enlarging the common cutoff. Take the inclusion and coordinate product of N/PerturbativeMatching/GraphCoefficients:19–33,43–49. For every tuple of labels and \(x\) in N/Geometry:57–73 separated, the result is
\[
 \boxed{\mathrm{graphCorrelation}(g;n,k,a,x)
  =[g_{\rm cpl}^k]\,
   \langle A_1(x_1)\cdots A_n(x_n)\rangle^{\rm Wick,MS}_{\rm normalized}}
 \tag{W}
\]
with each field expanded in those same lifts, \(y=(\gamma_E-\log(4\pi))/2\), and the precise heat, dimension and removal prescription of §§2,6,7. Here \(g\) names the group and \(g_{\rm cpl}\) is the formal coupling. Smoothness off the diagonals and equality after multiplying by any compactly supported separated test and integrating follow from the estimates. This conclusion does not depend on a formula for contact terms. The color convention for this use of the public group is N/MatrixGauge:10, M/../Gauge/Colors:41–76,136–154 and M/Wilson/{Space:9–17,LieWords:11–17}, namely the commutator with metric \(-\Re\operatorname{tr}(XY)/\dim_{\rm rep}\), in particular divisor two for the specified fundamental SU(2).

**PROVED (independent scale check on what (W) can measure).** For a homogeneous tuple of heights with sum \(e\), shift every position by a common translation and dilate relative positions by \(e^t\). Translation drops out. For a connected nonempty marked quotient at empty word, rescale all lengths by \(e^t\) and all momenta by \(e^{-t}\) in (Q). If \(p_B'\) bulk vertices and \(E'\) edges survive, their total exponent, including \(E'-p_B'\) integrations, is
\[
   -4p_B'-e+4E'-(4+2z)(E'-p_B')
             =-e-2z(E'-p_B').
\]
The identity also holds for a singleton literal on its support. Local vertices have the same heights and no remaining internal phase. Thus the finite-upper formula at \(T+t,y,e^t x\) is \(e^{-et}\) times that at \(T,y+t,x\). Continue, specialize, take (V), and multiply over partitions. At fixed order the resulting \(e^{et}\)-rescaled value is a polynomial in \(t\). To prove this at finite \(T\), extract the constant term of each quotient with \(e^{-2z\ell(y+t)}\), of degree at most the common pole bound. The degree is independent of \(T\). Interpolate at finitely many distinct \(t\)'s and use convergence there to pass to the limit. This estimates simultaneous scaling only. It does not shrink one cluster while keeping spectators fixed.

## 8. Two calibrations that can be checked directly

Here R0 denotes the directory N/.. (November lean root). We use the polynomial and basis interfaces in §2. The point of the following independent normalization checks is to compare to explicit free and first-order formulas, rather than infer a normalization from the name of the scheme.

### Free moment on every separated tuple

**CITED.** See N/{FreeFields:15–28,46–88,99–110,MaxwellReference:15–33,79–87}, M/{Theater/Bread:18,34–36,Theater/DataK:12–13,25–26,38–41,Theater/Horizon:18–27,30–33}, M/../{Labels/Polynomial:20–32,48–54,FVA2/Position/Echo:18–27,51–73,FVA2/Position/Browse:47–56,61–62,Maxwell/Equation:47–64,Maxwell/Shell:44–52,Maxwell/Exterior:156–161,218–224}.

**PROVED.** In order zero there are no bulk vertices. An edge from one mark to another is a free integration. Each at-site pairing has a polynomial numerator and a single heat length. Expanding into monomials separates all integrals. A self-pair with \(j\) powers of its momentum in the vertex gives a multiple of
\(R^{2-D-j}/(2-D-j)\)
at upper length \(R\), by changing momentum to unit scale and continuing the length integral. Products are regular at zero regulator. Thus such pairs give no MS terms and disappear in the long limit if the cross pairs have finite limits.

Write \(h_u(x)=(4\pi u)^{-2}\exp(-|x|^2/(4u))\). A curl kills the longitudinal part in a gauge propagator. At dimension four its remaining scalar potential with lengths between \(\epsilon\) and \(R\) is
\[
 G_{\epsilon,R}=\int_{\epsilon^2}^{R^2} h_u\,du+
                   \epsilon^2 h_{\epsilon^2}-R^2 h_{R^2}.
 \tag{X}
\]
Indeed the Fourier multiplier is the integral of \(uP e^{-uP}\,du\) on those squared lengths, by §2, so integration by parts gives (X). This uses the Fourier transform of the product Gaussian from (A). Off the origin the limit is \(G=1/(4\pi^2|x|^2)\) by substitution. All derivatives converge on compacta off zero. More precisely, for derivative order \(j\) their absolute values are bounded by
\[
 C_j \left(\int_0^\infty u^{-2-j/2} e^{-|x|^2/(8u)}du+
                \sup_{u>0}u^{-1-j/2}e^{-|x|^2/(8u)}\right)
 \le C'_j |x|^{-2-j}.
\]
This follows by differentiating the Gaussian, absorbing the polynomial in \(x/\sqrt u\) in half the exponential. For \(j=0,1\) the bound is locally integrable, so further derivatives converge in distributions by integration by parts. For free cross pairs evaluation at four dimensions before taking these limits follows also directly from the Gaussian Fourier factor at nonzero separation. In particular all remaining free cross pairs of curvature jets have finite limits.

At \(g_{\rm cpl}=0\) each sampled order-\(j\) radial coordinate in Echo is
\[
       \frac1{(j+2)j!}\sum_i x_i (x\cdot\partial)^j F^0_{ia}.
\]
The samples determine all coordinates by polarization (a symmetric multilinear form vanishing on the diagonal is zero). This equals the contracted radial potential of the curvature Taylor tensor \(\partial^j F^0/j!\) on the Maxwell shell, by contracted_diag. Thus the vertex on these tests is exactly the substitution reduceEq of the film. Both endpoint responses in a separated covariance lie on the shell because the double curl of the scalar propagator has closed indices by commuting derivatives, and divergence zero since \(\Delta G=0\) off the origin and the remaining longitudinal term is killed by the other curl. More explicitly the right curl is \(\delta_{bk}\partial_lG-\delta_{bl}\partial_kG\), whose divergence in \(b\) vanishes. The left curl and higher Taylor coefficients therefore have the stated equations at each point. The same holds on the other side. Differentiating at the second point gives \((-1)^j\) for order \(j\) after its own curl. The arbitrary linear left inverse in FreeFields:69–75 acts on tensors already in its subspace. This proves equality of every cross coordinate with that covariance, including both Taylor factorials, for the film representing the given basis field. Expanding a product and its pairings now gives exactly wickMonomial (each pair once, no within-site pair), hence by multilinearity the specified Maxwell moment. This proves the tree requirement in R0/MSPositionFrame:120–122 at all degrees. It also gives a useful check on the unit. Weight zero has constant film, the same constant at all couplings. Inserting 1 leaves the other moments unchanged.

### A signed check at the first coupling order

**PROVED.** For the precise chiral triangle of R0/MSPositionLabels:17–51,55–82 we obtain, pointwise when the pair distances exceed five times the indicated support radius,
\[
 \mathrm{firstConnected}(x)=\mathrm{bareTriangle}(c,x).
 \tag{Y}
\]
The right side uses R0/MSPositionCubic:21–90. Here are details including the exceptional contact in the cubic integration.

Let \(H_i^\pm\) be the real antisymmetric arrays chiral there, including \(1/\sqrt2\), and denote
\[
 F_i^\pm=H^\pm_{i,ab}\partial_a A_b,\qquad
 Q_i^\pm=\tfrac12 H^\pm_{i,ab}[A_a,A_b].
\]
These are the **linear** and nonlinear coefficients. The triangle fields are the literal polynomials in \(F_i^\pm+g_{\rm cpl}Q_i^\pm\) given by those sources, with weights/grades \((6,3),(4,2),(4,2)\). To see that the lift really gives this, the coordinate change reduceEq preserves the pair (weight, number of factors) since it sends each generator linearly to the same jet order. The basis films are homogeneous for this pair. Independence of their reductions and evaluation on arbitrary real towers (polynomial uniqueness by finitely many real variables) leave only the indicated bidegrees. At weight twice the number of factors every generator has jet order zero. For order-zero curvature the Maxwell equations on constant Taylor tensors add nothing to antisymmetry. The radial substitution \(F\mapsto (x\mapsto x^iF_{ia}/2)\) is invertible on radial linear potentials by taking the curl. Consequently the specified polynomial on this space determines the film, and the same substitution in Echo gives the full curvature, even at higher test levels in the first four axes. No use of free equations on a nonlinear jet is needed.

Here and in (Y) let the three points be \(u,v,b\), the cubic at \(u\). We sum connected diagrams by the ordinary third cumulant because the omitted slots are units. The signed structure constants \(f_{abc}=\langle e_a,[e_b,e_c]\rangle\) are totally alternating by cyclic trace. The cubic coefficient is \(\sum\epsilon_{ijk} f_{abc}F_i^{+,a}F_j^{+,b}F_k^{+,c}\), with cyclic positive orientation. Each quadratic has factor \(1/2\) and identifies its two colors and polarizations. At order zero the total number of curvatures is odd.

We use two identities. With \(P=q^2\), the contraction of \(H^s_{i,ab}q_a\) with \(H^s_{j,cb}q_c\) is \(\delta_{ij}P/2\). Also the six \(H\)'s are a complete orthonormal basis of two-forms for the inner product with factor \(1/2\), and their two completeness sums differ by a totally alternating array. Indeed each pair of complementary coordinate wedges is changed by the orthogonal sum and difference matrix. For the first identity the three vectors for fixed chirality are, up to \(1/\sqrt2\), the vectors with time component \(-q_i\) and spatial part \(q_0 e_i\) plus or minus the cross product of the spatial momentum with \(e_i\) (spatial indices relabelled cyclically, with sign fixed by the wedge order). Opposite mixed products cancel and the spatial cross products have inner product \(\delta_{ij}|\mathbf q|^2-q_i q_j\). The difference of completeness sums consists of the two orders of each complementary wedge pair with the orientation sign. The two finite component identities are also checked in Calibration.lean after clearing the square roots. Hence like-chirality free curvature lines are exactly \(\delta_{ij}\delta(x)/2\) with color delta in the limit, zero at separated points. Their smoothed version uses \(-\Delta G_{\epsilon,R}/2\). The unlike contraction from \(+\) to \(-\) is twoCurls, and the contraction of \(A_a(w)\) to \(F_j^-(v)\) is oneCurl at \(w-v\), since differentiating at \(v\) gives minus the derivative at \(w-v\).

**PROVED (discarded terms).** A first-order mark replacement uses one \(Q\). A bulk vertex at this order is cubic. Ghost and source terms cannot contribute, except for a possible ghost tadpole with zero color trace. Self-pairings at a cubic bulk vertex likewise have zero color trace. At unchanged quadratic marks a self-pair disconnects the graph, and at the unchanged cubic two such slots paired together give zero color. With a single mark replacement and no bulk, self-pairs vanish by the order-zero single-line power argument, which applies to all polynomial numerators here.

One must also justify discarding a direct free \(F^-F^-\) line from \(v\) to \(b\) **before** assuming that the other factors have a finite limit. In every such term the line is in no pure subtraction part. At both ends the ordinary marked polynomial has expanded into individual factors, so those two linear factors carry just their own differentiations. Hold the endpoint colors and physical indices fixed. Conservation is imposed only at bulk vertices. The line thus has independent momentum, its own phase and no other dependence on that momentum. Pull out its scalar integral, first on the parameter half-plane. In a pure subgraph either endpoint is a boundary leg. Its curvature factor pulls through the pole projection as a \(z\)-independent external polynomial. Removing that leg lowers the affected mark height by two, subtracts one field dimension and factors one momentum. If the residual part has negative degree, its projected tensor is zero by §4, so allowing the original degree test changes nothing. This proves factorization recursively through all preparations, including a possible changed eligibility for the whole residual part. The remaining diagram, possibly disconnected, is a product of diagrams with polynomial marks of the lower heights and open color coefficients. The proof of (V) applies to each such fixed attachment by the same even tensor and height argument, without requiring invariant colors. Thus its scalar renormalized limit is finite and the separated like-chirality line does kill the term. This argument uses the unchanged individual \(F^-\) factors, also if the other factor at one of the quadratic sites was replaced.

For the remaining bulk graphs each of the three bulk legs goes to a mark. If two go to the same unchanged quadratic, their colors are equal and the structure constant kills the term, even through projection. There are two residual free pairs, each joining \(u\) to one of \(v,b\), since neither self-pairs nor \(v\)-to-\(b\) pairs remain. Thus exactly one bulk leg goes to \(u\), and one to each of \(v,b\). With the \(Q^+\) replacement at \(u\), both quadratic sites connect only to \(u\), and the two \(Q\) legs must go to different sites by color. With \(Q^-\) at \(v\), the single \(v\)-to-\(b\) edge must use one of its legs, and the other goes to \(u\). The remaining two pairs join \(u\) to \(v,b\) respectively. Exchanging \(v,b\) gives the last case. These statements enumerate all possibilities by valence. In each case one linear plus at \(u\) pairs with a linear minus at \(v\) and another with a linear minus at \(b\). The remaining elementary three-point function has one plus and two minus legs.

**PROVED (sign of the elementary vertex).** Those surviving graphs have no pure loop. At zero regulator use the physical four-dimensional free lines with common lower length \(\epsilon\), then \(\epsilon\downarrow0\) at finite \(R\). This is legitimate by the absolute parameter bounds of §6 with only pure trees and mixed nodes. For positive cuts Fourier inversion and integration at the bulk point are ordinary Schwartz operations. In this elementary tree the bulk cubic \(-\frac12 F^0\cdot Q\) integrated in position equals
\(-2\sum_r\int F_r^-\cdot Q_r^-\).
Indeed the difference of the two chiral cross terms is the integral of a totally alternating contraction of \(\partial_a A_b\cdot[A_c,A_d]\), a divergence. Differentiating the corresponding contraction of \(A_b\cdot[A_c,A_d]\) gives three equal terms by trace cyclicity and antisymmetry. Integrate the polarized identity on the three smoothed lines. No reduction of a dimensionally divergent Yang–Mills loop to four-dimensional chiral algebra has been made.

The differentiated minus at the bulk vertex can hit either minus site. Its contact \(+\delta/2\) with the coefficient \(-2\) cancels the respective \(Q^-\) at that site, including both contractions of the commutator. If it hits the plus site the differentiated contraction is
\[
 \sum_{l,m}\mathrm{contract}(-,+,r,i,l,m)\,
       \partial_l(-\partial_m G)(w-u).
\]
The two remaining \(A\)'s hit the two minus sites. Their two assignments cancel the \(1/2\) in \(Q_r^-\) since the color and wedge exchanges have the same sign. The same two assignments give precisely the direct term from \(Q_i^+\). Factoring out \(f_{abc}\) in the order plus, first minus, second minus leaves **direct minus twice bulk** as in MSPositionCubic:66–71.

To justify the contact and derivative pairing, split the bulk integration into the three disjoint cutoff neighborhoods and the exterior using \(c\) and \(1-c\). Products of two different translates of \(c\) vanish. Away from the three points ordinary convergence follows from (X), with tail \(O(|w|^{-4-3-3})\) at infinity for the differentiated product. At the point supporting the differentiated line integrate by parts once onto the cutoff and the other two smooth lines. The remaining singular bound is \(C|w-u|^{-3}\), locally integrable in four dimensions. At the other points only a first derivative can be singular, with the same integrable bound. This proves passage to both limits and gives exactly exterior, primary (including the cutoff derivative) and the two secondary terms of MSPositionCubic:49–62. The same argument for the trace combination gives the delta contact since \(-\Delta G=\delta\), by radial flux \(-\partial_r G\) times \(2\pi^2r^3\) equal to one. It is essential to keep this distributional derivative.

Finally the two choices of which slot on each quadratic participates cancel its \(1/2\). The three roles at the plus site have \(3!\) bijections, with orientation and color signs changing together. The remaining color sum is \(\sum f_{abc}^2\), exactly colorNorm with the supplied trace metric. The two spectator lines are twoCurls. This proves (Y) with the factor 6, the displayed three polarization sums and the two quadratic polarization sums of MSPositionCubic:85–90. In particular on every admissible profile of MSPositionLabels:86–98 the real support and clearance hypotheses give RawSlopeAgrees by integration. Negativity of the prescribed scalar is a menu hypothesis. No numerical nonzero value or particular menu was assumed in proving (Y).

## 9. Finite position calibration at a common menu

**CITED.** R0/{MSPositionPrescription:12–30,MSPositionScreens:15–89,MSPositionFrame:20–52,89–104,120–131,MSConversion:22–54,81–116,MSScalarInverse:13–21,MSFormalSeries:21–41,MSGradeProjection:95–108,FormalConversion:22–95} and N/PerturbativeMatching/Calibration:20–71 fix this comparison. Assume an admissible menu with the stated free screen range, tangent, compatibility and triangle conditions. Existence of the menu is a separate premise. The claim is for that same menu on the two sides, including the group choice if that is used.

**PROVED.** The coefficient arrays in (W) give identical position conversions. In fact one can verify the defining formal calibration conditions here.

* Order zero is §8. Start the raw input map \(L\) at the identity. At step \(k+1\), put the previous prefix in each slot and sum allocations with degrees at most \(k\) per slot and total at most \(k+1\), taking the moment of the remaining order. This residual is multilinear and smooth on separated positions by (W). It gives a lawful report, linear in the separated test, since the integrals have compact separated support. Append **minus** the real screen reading of this report. It is an allowed change by the range condition. The only omitted terms in the next full normalized moment have one slot of order \(k+1\) and all others of order zero against the free moment. They are precisely the free variation. By the tangent condition the normalized reading at positive order is zero, and the correction is unique in the allowed space. By induction residual reports agree on adjacent cutoffs for identical polynomial inputs, since (W) does and the previous prefixes do. The screen nesting condition therefore gives the same correction at both cutoffs. Iterating gives full nesting. This proves RawValid, including integrability of both reports.
* The series used for the coupling is the third cumulant of the **raw transformed** face moments at one geometry, followed by the triangle test. Its order zero is zero. Order one differs from (Y) only by a free cumulant with one field corrected. A positive-order correction kills the unit, so this follows by the ordinary Leibniz expansion of the face products. For a corrected cubic, the unchanged two minus quadratics cannot pair with each other off the diagonal. The corrected slot would need at least four curvature factors, impossible at cutoff six. For a corrected quadratic there are at most two factors. Even ranks give odd total number with the unchanged cubic and quadratic. At rank one both legs of the unchanged quadratic must go to the cubic and identify two of its alternating colors, giving zero. This uses filtration and the free cross-pair rule only. Thus the signed slope after input calibration is still \(c_T\). The profiles make every coefficient integrable.
* For real fields the coefficients are real. Indeed the basis films have real coefficients by DataK:12–13 and their reductions are real, so real fields have real expansions in that complex basis by uniqueness under conjugation. Conjugation of the vertices and lines at real coupling reverses momenta, and of (Q) does the same. In (A)–(R) complex conjugation also sends \(z\) to \(\bar z\). Equivalently use the real Gaussian coefficients and reverse centered and mean momenta, with the Fourier source conjugated. The pure continuation and \(K\) respect this involution by uniqueness. The raw corrections preserve reality by the range condition, and the profile is real. Hence centering and dividing by the stipulated negative \(c_T\) gives a real series \(\chi(g_{\rm cpl})=g_{\rm cpl}+O(g_{\rm cpl}^2)\).
* There is a unique compositional inverse \(f\) with identity linear part. At degree \(l\ge2\) set \(f_l=-\sum_{j=2}^l\chi_j [t^l]f_{<l}(t)^j\), exactly the inverseCoupling recursion. This gives \(\chi\circ f=\mathrm{id}\), and substitution of \(\chi\) on the right plus left cancellation by \(\chi\) gives the other identity (compare the first unequal power). Put \(D_L=L\circ f\), \(Z=\operatorname{diag}_{\rm weight}D_L\), \(N_L=D_L^{-1} Z\). For an endomorphism series \(A=1+O(t)\) the inverse is \(\sum_{j\ge0}(1-A)^j\) coefficientwise, in both orders. Thus \(D_L N_L=Z\), the identities for the inverse fields hold and \(N_L-1=D_L^{-1}(Z-D_L)\) is strictly lowering. These are finite operations at each degree. Weight projections preserve invariants because the adjoint action preserves jet order and is linear on each jet. The same holds for signed coordinate permutations. On towers the latter act by permuting the two form indices with their signs and pulling back all derivative arguments by the signed isometry, preserving the two differential constraints by orthogonality. The relation RelatedByAxes is precisely equality of evaluations after this substitution, hence splits by weight (rescale each order-\(j\) jet by \(\lambda^{j+2}\) and compare polynomials). Therefore taking equal-weight blocks preserves the required equivariance, nesting, real form and unit. Composition, real reparametrization and inversion preserve these properties. This proves the ConversionValid conditions with the same \(f,Z,Z^{-1},N_L\). Applying these maps to (W) gives the identical converted correlation at each degree.

**PROVED (smooth numerical choice, separate from the formal inverse).** The realization in N/PerturbativeMatching/Calibration:31–56 has the same numerical values for these data, including terms beyond the jets. To see the existence properties in R0/MSNumericalAdjustment:17–44, first note that the positive coefficients of \(N_L\) belong to Change in R0/YM/XSpace/Influence:11–31. The filtration and unit conditions were just proved, coefficient reality for a complex linear map means commutation with conjugation by decomposing into real and imaginary polynomials, and the signed-axes condition is commutation with the substitution above. In detail R0/YM/{Space/Orthogonal:86–107,Next/MAXWELL/Turn:23–24,138–150,Next/MAXWELL/Covariance:57–66,86–88} uses a signed matrix \(s e_i=\sigma_i e_{\pi(i)}\) and evaluates reflectPol on the tower transformed by \(s^{-1}\), giving the factors \(\sigma_a\sigma_b\) and derivative arguments transformed by \(s\). Polarizing its diagonal gives the full multilinear substitution. Real tower evaluations determine the polynomial. Thus no positive coefficient is discarded by the membership branch.

Write \(a_{dn}\) for the source's real correction coordinates (zero at \(n=0\)), \(S_d=1+\sum_{j\le d}\|a_{dj}\|\), \(W_n\) for cutoffWidth. For \(n\ge d\),
\(\|a_{dn}\|\le S_d 2^{-n-1}W_n\), directly by the cap sum. The common smooth bump \(b(v)\), product of the two transitions at \(2\pm v\), is 1 near 0 and supported on \([-2,2]\). For fixed derivative order \(j\), \(n>j\), the \(j\)-th derivative of \(t^n b(W_n t)\) is bounded by
\(C_j(1+n)^j 2^n W_n^{j-n}\)
by Leibniz on \(|t|\le2/W_n\). Since \(W_n\ge2^{n+1}\), multiplication by the coordinate bound gives summable tails in every derivative for each fixed \(d\). Thus the realization is smooth, with the prescribed Taylor jet at 0, and has the stated little-oh remainder by Taylor's theorem. At nonzero \(t\) the sum is finite with the same weights in every sector. It preserves all the indicated linear compatibilities, and is identity plus a strictly lowering operator, hence invertible by a finite geometric sum. At zero it is identity. This verifies the smooth choice without deducing a numerical function merely from equality of asymptotic series.

**ARGUED (boundary).** This calibrates a shared regulated lift and a shared test prescription. Even an identical normalized coupling slope does not imply equality of the higher field conversions for two unrelated choices of lift. In particular (W) does not prove an equivalence theorem for evanescent, BRST-exact and equation-of-motion redefinitions in arbitrary schemes.

## 10. A direct exterior estimate, and what is still needed for the OPE

**PROVED (without importing OPE determination).** Let the public gauge have simple nonabelian Lie algebra, use the invariant basis films, and write \(A_k\) for (W). Take an arbitrary homogeneous cluster \(a\) of total engineering weight \(e\) and any fixed spectator labels \(b\). Let \(x\) range over a compact set of separated cluster configurations, \(y'\) over a compact set with \((0,y')\) separated. Put \(\rho=e^{-t}\). For \(t\) sufficiently large, uniformly on these sets,
\[
 \left| A_k(a,b;\rho x,y')
       -\sum_{j=0}^k A_j(a;\rho x) A_{k-j}(b;y')\right|
 \le C(1+t)^L \rho^{2-e}.
 \tag{Z}
\]
This gives the ordinary exterior estimate through output cutoff one, in the precise convention of R0/MSOrdinaryOPE:20–64, with the identity coefficient determined at every order by the isolated cluster. The power two follows from color and dimension counting. We give the proof because replacing the left side by a simultaneous scaling law would miss the main issue.

**Color and the improved long estimate.** Retain the sums over internal colors. Invariance holds separately on every recursive history evaluated with invariant vertices. The film is invariant on radial jets by M/Theater/DataK:12–13 and R0/YM/Labels/{Polynomial:97–104,Jet:58–69}. The covariant jets and radial contraction transform by the adjoint by the matrix commutator and the fixed color metric, R0/YM/Gauge/Colors:114–134,136–154. Products, contractions with the color delta, the integrations and Laurent projection preserve it. A nonzero one-leg output would supply a fixed complex covector in the adjoint. Its real and imaginary parts correspond by the metric to fixed Lie algebra vectors. Differentiating conjugation by the one-parameter subgroups puts those in the center, which is a proper ideal of a nonabelian simple algebra and hence zero (N/Geometry:25–45). Thus nonempty outputs have \(d\ge2\). The same observation removes one-factor invariant polynomials on each shell jet, since each such space is a direct sum of adjoint copies (the linear equations on the spacetime array are identical on every color). In particular the only homogeneous field below weight four is the unit up to scalars, and constants cannot participate in a connected split. Every nonconstant marked singleton has height at least two, which suffices below.

At \(z=0\), on every surviving nonempty marked word the integrated bound (U) improves to exponent \(d-2\), with no regulator loss, and for the mixed force it is \(d-2\) on **all** words. Indeed the singleton follows by (P). In the three rows of the table replace each marked child saving of one by two. The exponents become \(d-2,d-4,d-2\), respectively, and integrating preserves the first for \(d\ge2\). Rank one vanishes before needing such an integration estimate. For \(d=0\) we only use the improved **force** estimate and the boundedness of its integral. These arguments apply at arbitrary fixed \(y\), with a polynomial cost in \(1+|y|\) at specialization. To check uniformity in \(y\), use (P) for the pure case. In every expanded mixed quotient each integration contributes an exponential of \(-2zy\), while all pure stop tensors are independent of \(y\). The pole bound is finite and independent of lengths. Extracting the constant term gives a polynomial in \(y\) of bounded degree. Equivalently use interpolation at a fixed finite set of \(y\)'s, so the same short and long estimates carry this polynomial cost for all \(y\).

**Two spatial groups.** Classify a connected marked subexpression as internal if all its marks are in the shrinking group, exterior if all are spectators, and crossing if it has both. For estimates use momenta \(p=e^{-s}P\) at upper log length \(s\). Keep any fixed number of derivatives in \(P\), with polynomial dependence on \(1+|P|\). For an internal component with heights summing to \(e_I\), nonempty output, the cost at \(s\ge0\) is at most
\[
       C(1+t+s)^L \rho^{2-e_I}\exp((d-2)s)(1+|P|)^b .
 \tag{AA}
\]
For \(s\le0\) replace \(\exp((d-2)s)\) by \(e^{-M s}\) for some \(M\ge0\) **independent of the number of \(P\)-derivatives** (the other exponents and constants may depend on that number). To verify this, rescale the internal component by \(\rho\). The open-word version of the scale check in §7 adds \(d\) to the shift exponent and reads, with \(y\) fixed,
\[
 K_{\rho x}(s,y;e^{-s}P)=
        \rho^{d-e_I}K_x(s+t,y-t;e^{-(s+t)}P).
\]
It follows by the same counting of the output slots, including phases from external momenta. For \(s+t\ge0\) use the improved long bound, giving (AA), with \(d-2\ge0\). For \(s+t<0\) an internal mixed component at unit positions is rapidly small by (T) even in these rescaled inputs, using arbitrarily many powers to absorb polynomial growth and the derivative factors \(e^{-(s+t)}\). A singleton instead has exponent \(d-e_I\) in (P) and polynomial log cost. Its possible growth on the short side is bounded by \(e^{-M s}\) with \(M=\max(e_I-d,0)\), independent of derivative order since the momentum has already been normalized. Also \(\rho^{d-e_I}\le\rho^{2-e_I}\). This proves both bounds, allowing a polynomial in \(1+t+|s|\). Exterior components have the same estimates without the \(\rho\) factor or \(t\)-cost by §7 and (T),(P). A pure bulk child has exponent \(d-4\), again with derivative-independent short-side growth rate.

For a crossing component with internal heights \(e_I\) claim the following for its last-edge force, including the empty word. Keep the factor \(\rho^{2-e_I}\) and polynomial costs as in (AA). At \(s\le0\) the additional bound is \(e^{Ns}\) for every \(N>0\). At \(s\ge0\) it is \(e^{(d-2)s}\). Its integrated nonempty outputs have the same respective bounds. Prove this recursively with the complete children at the last scale. At a close or a bulk split the marked child already crosses. At a free marked split with a crossing child one has the rapid bound on that child for negative \(s\), and at most exponential losses on the others, on the shell and on differentiated phases. Use the unit-variable bounds of (I),(H), taking the arbitrary power sufficiently large. If both sides contain shrinking marks the product of the two \(\rho\) factors is \(\rho^{4-e_I}\le\rho^{2-e_I}\). For positive \(s\) the improved table proves the result.

The remaining case, the first join of one internal and one exterior component, is essential. Their anchors differ by a vector \(a\) with \(|a|\ge c>0\) uniformly for large \(t\), since \(x\) is bounded and spectator points stay uniformly away from zero. In the unit free momentum the join phase contains \(e^{i e^{-s}a\cdot X}\) in the four physical coordinates \(X\). At specialization and external level zero one may use the ordinary four-dimensional integral directly since in (H) at \(m=z=0\) the integral of \(t{\cal D}R\) is \(-R(0)\), the prefactor “gage” is \(-1\), and the sampled trace at \(t=0\) reduces to the physical trace because its two extra diagonals are cancelled by the coefficient \(-2\). Stability and reflection or rotation of the unused axes follow from (A),(R) with phases confined to the physical axes. Thus one needs only level-zero children throughout this particular specialization. Alternatively the same integration by parts below is in the physical \(X\)-plane of (H).

Integrate by parts \(l\) times with \(a\cdot\nabla_X/(i|a|^2)\), gaining \(e^{ls}\). The remaining external phase does not depend on \(X\). Derivatives of the two normalized child arguments are fixed linear maps. By the derivative-independent growth rate just proved, the differentiated product apart from the oscillation is bounded by
\[
 C_l \rho^{2-e_I}(1+t+|s|)^{L_l} e^{-M' s}
 (1+|X|+|P|)^{b_l}e^{-|X|^2}
\]
with \(M'\) independent of \(l\). Here any fixed number of external derivatives on the separate phase has been included in \(M'\). Gaussian decay kills boundary terms and \(l\) is arbitrary. This proves the desired rapid bound for the crossing force. Integration at \(s\le0\) preserves it since earlier scales \(v\le s\) use \(e^{v-s}P\). At \(s\ge0\) integrate the nonempty output as in §7 with \(d\ge2\). The empty-word tail is integrable by \(d-2=-2\). This completes the induction. Only the physical level is needed for (Z).

A full moment with no crossing block is exactly the product series subtracted in (Z). Every other partition has at least one crossing block, contributing its saving of two. Purely internal empty-word blocks cost at most \(\rho^{-e_J}\) times logarithms by simultaneous scaling. Exterior blocks are bounded. The finite sum proves (Z). Empty clusters or empty spectator sets give zero difference by the unit. Linearity and homogeneous decomposition give the statement for the prescribed homogeneous labels.

**PROVED (consequence and limit).** Write \(\mathbf1\) for the polynomial unit. Then
\[
       p_{0,k}(t,x)=e^{-et} A_k(a;e^{-t}x)\,\mathbf1
       \qquad (x\ \text{separated})
 \tag{AB}
\]
is polynomial in \(t\) with bounded degree by §7 and is continuous and polynomially bounded on the required compacta by interpolation. Set it to zero on collisions. Weight one is zero. Substitution in MSOrdinaryOPE:33–38 and the unit identity turns the residual there into (Z). For cutoff zero this is even a stronger remainder than required, and for cutoff one it is exactly sufficient. The coefficient is forced by testing with no spectators since all positive-weight one-point functions vanish by §7 and the weight-zero one is the constant. A polynomial decaying like a polynomial times \(e^{-t}\) is zero. This proves the scalar channel independently of a full exterior expansion. At cutoff **two** the same zero positive-weight content would require \(O((1+t)^L\rho^{3-e})\). The above bound does not supply that extra power. Two open gauge legs are allowed by the color argument.

## 11. Exterior coefficients beyond the scalar estimate

### All output weights at order zero

**PROVED.** There is a direct formula at the free order. Use N/FreeFields:20–28,30–56,58–88 and §8. For homogeneous inputs first take monomials and distinguish occurrences. Sum over **partial** pairings within the cluster, pairing only between different sites. Give each such pair its Maxwell covariance at the *unscaled* points \(x\). For each remaining order-\(j\) occurrence at \(x_i\), apply its coordinate functional to
\[
       \sum_{l\ge0} {j+l\choose l}
       A_{j+l}(\,\cdot\,^{j},x_i^{\,l}) ,
       \tag{AC}
\]
where \(A_r\) is the order-\(r\) Taylor two-form at the origin, the two form indices are unchanged and the dot slots are the \(j\) multilinear arguments. Form the product as a polynomial field at one point. Keep just total weight \(w\) in those remaining coordinates, sum with the pair factors and the original polynomial coefficients, and set the answer to zero on cluster collisions. This is \(p_{w,0}\), constant in log time. All sums for a weight are finite. In particular no self-contractions of this output are to be made.

Here is the proof with the coefficient and remainder conventions. Each summand of (AC) belongs to the order-\(j\) shell by taking a homogeneous part of the translated polynomial two-form of order \(j+l\). Translation preserves both constant-coefficient equations, and homogeneous components satisfy them separately. The binomial coefficient is the expansion coefficient of that translation, also \((j+l)!/(j!\,l!)\) in derivative normalization. Pairing and translation commute with simultaneous color rotation, since the covariance has the invariant color metric and the translation only changes spacetime arguments. Thus summing on invariant inputs yields a field in the prescribed sector. The coefficients are smooth for separated \(x\), bounded on each such compact set and independent of the ambient cutoff on the same polynomial.

Fix a full Wick pairing with spectators. Its internal cluster pairs scale exactly with the inverse power of \(\rho\) given by the sum of the weights of their endpoints, by homogeneity of the double curl and its derivatives. Let \(w_0\) be the sum of the weights of the unpaired cluster occurrences. The internal factor is therefore \(\rho^{w_0-e}\). The remaining pairing is between those occurrences and spectators, with possible spectator pairs. At small enough \(\rho\) all these kernels are smooth on one fixed compact away from their poles, uniformly for both position sets. Their product has Taylor expansion in \(\rho\) through order \(h-w_0\), with bounded remainder times \(\rho^{h-w_0+1}\) if \(h\ge w_0\), by the one-variable integral remainder. If \(h<w_0\), boundedness alone suffices. Termwise translation of the differentiated covariance at each endpoint is exactly (AC) with factor \(\rho^l\), by its two Taylor factorials. The remaining full pairings are precisely the free moment of the resulting single output and the spectators. This is a bijection on occurrences, also for equal coordinates, since one can expand a product of linear forms by multilinearity before counting pairs. Multiplication gives the required remainder \(O(\rho^{h+1-e})\) at every \(h\). This proves the order-zero exterior equations, including the empty tuple. No interacting determination is used.

### Uniqueness and an extraction formula with finitely many probes per weight

**CITED premise.** For the detection assertion use N/FreeFields:99–110, instantiated in N/MaxwellReference:66–87. It says a field killed by all separated free exterior moments is zero. I use that interface here. It is weaker than assuming any positive-order OPE.

**PROVED.** For each weight \(w\), the exact-weight subspace \(V_w\) is finite-dimensional. Only finitely many jet orders, basis coordinates and monomials occur by the positive key weights. The linear maps
\[
     v\longmapsto A_0(v,b;0,y')
\]
on \(V_w\) separate points by §8 and detection, translating the first point to 0. Choose a finite list successively reducing the common kernel until it is zero. This needs at most \(\dim V_w\) scalar probes, with zero probes on the zero space. Denote their vector by \(D_w\) and choose a linear left inverse \(L_w\) on their values, extended to the sample space. The selection uses only the free theory and the grade. It can even be restricted to rational positions and basis spectators by continuity, density and multilinearity.

For a proposed expansion, induct first on \(w\), then on \(k\) (or within a fixed maximum order throughout). Use the sample vector of the full \(A_k(a,b;\rho x,y')\). Subtract all truncation terms of weights below \(w\) through order \(k\), and those of weight \(w\) with Wilson order \(j<k\), including their exterior interactions of order \(k-j\). Multiply the resulting vector by \(\exp(-(e-w)t)\), and call it \(R_{wk}(t,x)\). The equation at horizon \(w\) implies
\[
      L_w R_{wk}(t,x)=p_{w,k}(t,x)+O_K((1+t)^B e^{-t}).
      \tag{AD}
\]
Here \(K\) is any separated cluster compact. Take maxima of the thresholds and powers for the finite list. Any two possible polynomials must coincide, since their difference tends to zero. Together with the collision rule this proves uniqueness, also at the two directly proved ranges above. By the finite homogeneous decomposition of §9, multilinearity and invariance under presentation of the same inputs extend uniqueness to the full reader.

For a degree bound \(d_*\) the value at log time zero is in fact
\[
 p_{w,k}(0,x)=
 \lim_{s\to\infty}\ \sum_{j=1}^{d_*+1}
     \left(\prod_{\substack{1\le l\le d_*+1\\l\ne j}}
                    \frac{-l}{j-l}\right)L_w R_{wk}(js,x).
 \tag{AE}
\]
These are the Lagrange weights of the distinct nodes \(js\) at zero. They recover the polynomial exactly and the errors go to zero uniformly on \(K\). For a fixed other time \(t_0\), replace \(-l\) by \(t_0/s-l\), still bounded as \(s\to\infty\). One degree bound works for a weight and order since there are finitely many coordinates. If unspecified, all sufficiently high finite interpolation orders give the same limit whenever the expansion exists. This identifies the actual field from separated graph amplitudes. Agreement at these finitely many probes *alone* cannot establish the error for every other spectator.

### Exactly what transfers from a public determination

**CITED.** R0/MSOrdinaryOPE:33–64,69–98 defines ExteriorExpansion, Valid, Determined and read. N/PerturbativeMatching/Reference:13–45 uses these definitions on graphCorrelation. N/WilsonProof/ReferenceElection:10–25 specifies an electedReference for a supplied simple gauge. Using its opeDetermined, scheme, calibration or stressUnique below is an explicit import of that component. I have not checked the underlying construction or replayed these proofs.

**PROVED (transfer).** Extend the ordinary moments of (W) by any values on the diagonals. They and graphCorrelation admit **exactly the same** ExteriorExpansion witnesses, and hence the same Valid readers. Indeed all spectator calls in truncation have the separated positions \((0,y')\). The full call uses \((e^{-t}x,y')\). On nonempty specified compacta, the cluster radii are bounded and, when spectators exist, their distances to zero have a positive lower bound. Thus this call too is separated for all sufficiently large \(t\), uniformly. Empty sets or tuples cause no extra condition. Every eventual inequality is therefore equivalent by (W), and all other conditions on the witness are independent of the correlation. This proves the assertion in both directions, including the uniqueness clause. With **only** the imported OPEIsDetermined in addition to the graph comparison, the ordinary reader exists uniquely and is
\[
     O_{h,k}(a,x)=\sum_{w\le h}p_{w,k}(0,x)
        =(\mathrm{msbarCoefficients}\ g\ \mathrm{determined}).\mathrm{ope}
                          (n,h,k,a,x)
     \tag{AF}
\]
on homogeneous inputs, with inclusions into the common sector, and by multilinear extension in general. Formula (AE) now computes it in the sense of limits with the additional free detection premise. A separate ordinary proof of existence with the same exterior tests would give the same answer. The transfer does not prove that a different composite-operator prescription obeys these estimates.

**PROVED (conversion).** For a nested grade-preserving formal conversion of R0/FormalConversion:41–95, let \(u\) denote the new coupling. In series notation its exact rules are
\[
 A'(u;a)=A(f(u);Z(u)a),\qquad
 p'_w(u;t,x;a)=Z_w^{-1}(u)\,p_w(f(u);t,x;Z(u)a).
 \tag{AG}
\]
Here the input transformation is on every slot. The original homogeneous witnesses are multilinear when they exist uniquely. For example linear combination in one slot gives a witness for the corresponding combination of inputs of that weight by the triangle inequality and linearity of the moments, hence it is the unique one. For the second rule substitute the first in the truncation on a transformed cluster and spectators. On the output leg \(Z_w Z_w^{-1}=1\), at each weight separately. Powers of \(\rho\) are unaffected. At fixed degree only finitely many terms enter because \(f(0)=0\). The residual is a finite linear combination of the original residuals, with the same target power and at most a new constant and log degree. The coefficient regularity and collision conditions pass by the same finite sums. The inverse series transformation has the same properties by §9 and formal inversion, or uniqueness follows by (AD) since the free moments are unchanged. Summing through \(h\) at time zero gives exactly Conversion.ope, including the independent inverse-output order in its last sum. Thus (AF) transfers through the shared calibration with no untested commutation of a nonhomogeneous field change past the engineering powers. The strictly lowering numerical adjustment of §9 is a separate operation.

**PROVED (Ward data).** For the common conversion the predicate on an arbitrary candidate stress series in N/PerturbativeMatching/WardIdentities:16–56 is the same for both prescriptions. The inserted series uses only finite sums of converted correlations. Separated tests and their derivatives are supported away from diagonals. In the extra flux integral the derivative of the window vanishes near the first point where the window is constant and near every other point outside its closed support by N/StressTensor:25–35. Consequently every integrand, including its zero extensions, agrees. This transfers integrability as well as the identities. Thus importing stressUnique gives precisely the same unique series. This argument supplies no independent construction of a conserved interacting stress tensor in a physical Hilbert space.
## 12. Removing the analytic OPE question before projecting onto physical fields

**PROVED below, with a larger output space.** The two-power estimate leaves open a specific local question. One can go further directly, still without the public interacting determination. First allow *all* local polynomial tensors in the gauge-fixed fields as outputs. The coefficients then exist at every weight and order, with the exterior error of MSOrdinaryOPE. This does not by itself put them in the Maxwell sectors. We derive an exact test for that last step and resolve its first orders at weight two.

### Grouping the shrinking vertices

Use the specialized physical level \(m=z=0\) after taking the full finite-scale limit in the regulator. Write \(J_s(F)\) for the full close with its two ordered ends and half fee, and \(B_s(U,F)\) for the forced bridge from bulk \(U\) to \(F\), at that length. Use \(B^{\rm ren}(s,y)\) for the bulk series starting at order one. Write \(\Delta_s(F,H)=J_s(FH)-(J_s F)H-F(J_s H)\) with the graded shuffle product. Here all factors in these formulas are even. The derivative is in the log length \(s\) at **fixed physical momenta**. By the strip proof of §4 and the mixed proof of §6 the last-edge differentiations are genuine. At this specialization the operators on the full regular children are the four-dimensional ones by the calculation after (AA). In particular there is no derivative of a pole page left in the differential equation. At a free operation the \(y\) factor outside the children specializes to 1.

Use origin 0 as common anchor, multiplying each connected block at arbitrary output by its phase \(\exp(i x_S\cdot\sum p)\) to restore the translation removed in (Q). This commutes with closing opposite ends and with taking a bridge from a conserved bulk side. It converts the translated join into \(\Delta_s\) on the restored blocks. For a nonempty list \(a\) at points \(x\), let \(F_a(s,y)\) be the sum of shuffle products of these blocks over **all partitions** of its named sites, still with arbitrary external fields. Its series is computed by convolution. Then
\[
            \partial_s F_a=J_s F_a+B_s(B^{\rm ren},F_a).
            \tag{AH}
\]
Indeed, at the last edge in the differentiated block a close gives the within-factor terms of \(J_s\). A split into two marked blocks corresponds bijectively to two different blocks in the finer partition, joined once. They give the cross terms of \(J_s\), since its two derivatives can hit at most two factors. A forced bulk bridge selects one block for its marked endpoint. Its momentum is determined by the bulk subword alone, so summing this choice gives the stated bridge on the product. These assertions follow also by allocating the prepended slots as in §6, with all remaining slots allocated by the associative shuffle. This proves (AH), including signs and fees. For the empty input take 1.

For any subset \(C\) of additional spectator sites let \(Y_C\) sum the partitions of \(a\cup C\) in which each block meets \(a\), restoring all translations. Thus \(Y_\varnothing=F_a\). Write \(K_D\) for a connected spectator block with translations restored. The same differentiation gives
\[
 \partial_s Y_C=J_s Y_C+B_s(B^{\rm ren},Y_C)
       +\sum_{\varnothing\ne D\subseteq C}
                       \Delta_s(Y_{C\setminus D},K_D).
 \tag{AI}
\]
For the extra term precisely one of the two children has no site of \(a\). Its sites are \(D\). The other side of the split is selected by the endpoint on the product defining \(Y_{C\setminus D}\). This accounts for all terms once. For \(C\ne\varnothing\) there is a mixed block involving a spectator and a site of \(a\), so \(Y_C\) tends rapidly to zero at the short end for each fixed separated configuration, by (T) and the at-most-power costs on the other blocks. The full moment is the sum over \(C\) of its empty-word long limit times the moment of the remaining spectators. This decomposition separates the spectator-only blocks uniquely.

### Matching by local Taylor coefficients

Let \(V_w^{\rm loc}\) consist of graded symmetric even, ghost-number-zero physical-coordinate tensors of momentum degree \(w-d\) on dimension \(d\), zero if \(d>w\), with simultaneous global color invariance. Include position-independent constants at \(w=0\). These are finite-dimensional spaces, since rank is bounded by \(w\). Lift each polynomial by retaining its physical axes, projecting all vector slots and momenta to those axes. Other stable lifts could be used with the same physical tree tensors. For \(L\) in this space write \(K[L]\) for the pure one-mark solution with literal \(L\) of height \(w\), **without** an initial coupling power. This is the ordinary Wick operation of §§2–5 extended to polynomial marks. It is not necessary that the extra marks be Booked. The proof there uses admissibility alone once the input derivatives are given. Equivalently use a finite enumeration with the actual rank bound. The separated continuations and long scalar limits of §§6–7 likewise use only polynomial marks, with nonconstant height at least one. The free coefficient of \(K[L]\) for a literal of rank \(r\) has no larger rank and at rank \(r\) equals exactly \(L\), independent of \(s,y\). At smaller ranks self-pairs can occur. The solution obeys (AH) by §4. All statements about equality with the source still use the original optics for the actual inputs.

Fix a maximum perturbative order \(k_*\) and horizon \(h\). For \(x\) in a compact separated set at unit relative scale there are tensor polynomials \(L_{w,j}(y,x)\in V_w^{\rm loc}\) for \(w\le h,j\le k_*\), polynomial in \(y\) and smooth in \(x\), such that the difference
\[
       E=F_a-\sum_{w\le h,\ j\le k_*}
                 g_{\rm cpl}^j K[L_{w,j}(y,x)]
 \quad\text{satisfies}\quad
 \left|\partial_P^\alpha E_k(s,y;e^{-s}P)\right|
       \le C(1+s+|y|)^b(1+|P|)^b e^{(d-h-1)s}
 \quad(s\ge0,\ k\le k_*).
 \tag{AJ}
\]
Constants and powers may vary with the fixed data and derivatives. One can include any fixed position derivatives. Work on homogeneous inputs of total weight \(e\). Invariance and the other algebraic conditions on the tensors are preserved by the flow as in §10, with the ghost number of each pair zero. For noninvariant inputs the same construction simply omits that condition.

Induct in increasing order \(k\), and within an order in **decreasing** external rank. The common rank is bounded above by \(\max(e,h)+2k_*\) by the vertex bounds and loss of two slots per bridge or close. During this induction keep the residual after all corrections already made. Its equation is (AH) by linearity, since \(y,x\) in the coefficients are fixed during this evolution. Its force \(G=\partial_s E_k\) depends only on already treated entries. In fact \(J_s\) uses rank larger by two at this order. The bridge has positive bulk order. By their estimates and the table of §7 its bound in normalized variables, with all fixed derivatives, has exponent \(d-h-1\). The two sums of exponents are
\[
      -i-j+(d+i+j-h-1),\qquad
      4-i-j+(a_1+i-4)+(a_2+j-h-1),
\]
both \(d-h-1\). This includes differentiation in the incoming momentum after normalization, with the Gaussian shell polynomial bounds. Translation factors are already in the children. At \(s=0\) the residual and all its derivatives are polynomially bounded by §§3,6, also in \(y\) by the coefficient argument of §10.

For \(d\le h\), at rank under treatment subtract as the new literal of weight \(w=d+|\nu|\) the Taylor monomial with coefficient
\[
        \frac{1}{\nu!}\left(\partial_p^\nu E_k(0,y;0)
              +\int_0^\infty\partial_p^\nu G(s,y;0)\,ds\right),
                \qquad |\nu|\le h-d .
 \tag{AK}
\]
Take all species, slots and monomials of each such rank and weight together. Permutations act by permuting coordinates and slots with signs, so the Taylor tensors are graded symmetric. The integral converges since a physical derivative costs \(e^s\) and \(d+|\nu|-h-1\le-1\). The smooth compact estimates pass derivatives in \(x\) through it. Polynomial dependence on \(y\) has uniformly bounded degree at each step by finite perturbative order, (P) and §10, and passes through the integral by interpolation. The literal correction, supplied at order \(k\), subtracts just this polynomial on the current rank, affecting no earlier entry. For these jets the residual at time \(s\) is now the negative tail of the integral, before the Taylor factorial, bounded by a polynomial times \(e^{(d+|\nu|-h-1)s}\).

For every \(|\nu|\ge h+1-d\) the physical derivative at \(p=e^{-s}P\) is bounded by integrating the derivative of the force at this **fixed** \(p\) from \(0\) to \(s\), adding its initial value. At an intermediate \(v\) the normalized argument is \(e^{v-s}P\), and the exponential is \(e^{(d+|\nu|-h-1)v}\) with nonnegative exponent. Thus the bound is polynomial times \(e^{(d+|\nu|-h-1)s}\), allowing one further power of \(1+s\). This applies to every derivative when \(d>h\). For lower derivatives Taylor's formula at \(p=0\) through the last subtracted degree uses the tail bounds and the first unsubtracted derivative along the segment. Each extra momentum gives \(e^{-s}\) times a component of \(P\). Finally the \(|\alpha|\) normalized derivatives give \(e^{-|\alpha|s}\). This proves (AJ) and closes both inductions.

These coefficients agree on extending the horizon. To see uniqueness through \(h\), take the difference of two choices with that bound. At the first differing order and largest differing literal rank, only the literal polynomials remain on that rank. At \(e^{-s}P\) their distinct degrees have factors \(e^{(d-w)s}\), all strictly larger in exponent than \(d-h-1\). Thus each is zero. For \(w>h\) a further local solution itself has exponent \(d-w\le d-h-1\) by (P), so ignoring such solutions preserves the smaller-horizon bound. This proves compatibility and also multilinearity by uniqueness.

### The error with spectators

**PROVED.** For the shrinking cluster put \(L_{w,j}^t=L_{w,j}(y-t,x)\). In the full moments, using brackets for one additional ordinary polynomial mark at zero, the resulting statement is
\[
 A_k(a,b;\rho x,y')=
 \sum_{w=0}^h \rho^{w-e}\sum_{j=0}^k
          A_{k-j}([L_{w,j}^t],b;0,y')
       +O\big((1+t)^B \rho^{h+1-e}\big).
 \tag{AL}
\]
Here \(y\) is the fixed reference parameter on both sides, \(y'\) the spectator positions. The powers are uniform on the very compacta of §10. The marks in brackets use the auxiliary fixed-axis lifts just chosen.

To prove this, first form the corresponding difference for \(Y_\varnothing\). At \(s+t\ge0\) the open-word shift of §10, now including all the translations and products, identifies it in normalized variables with \(\rho^{d-e}E_k(s+t,y-t;e^{-(s+t)}P)\). For the subtracted terms use the same shift at height \(w\) for \(K[L]\). Thus the bound is a polynomial in \(1+|s|+t,1+|P|\) times
\[
                     \rho^{h+1-e}e^{(d-h-1)s}.
 \tag{AM}
\]
For the empty word this also proves the estimate on its long limit. Denote by \(E_C^\rho\) the difference for \(Y_C\) with the same coefficients and separated spectator sites. These satisfy (AI) with \(Y\) replaced by \(E^\rho\), by linearity in the grouped insertion. For \(C\ne\varnothing\) the short boundary value is zero, for each fixed sufficiently small \(\rho\), for both the original and the comparison with single local marks.

We detail the two small-length ranges because momentum differentiation of a restored translation is not uniformly cheap there. A join of \(E_\varnothing^\rho\) and a connected spectator block is the first interaction in (AI). For \(-t\le s\le0\) keep the error together. The spectator block has its anchor phase, with coefficient of its unit joining momentum \(\pm e^{-s}y'_i\), where \(|y'_i|\) is bounded below. After removing that phase the block has bounds with derivative-independent short-side power by (P),(T) as in §10. The other factor has (AM) for *all* normalized derivatives. Integrate by parts in the joining variable as in §10. Every number of integrations gains the corresponding power of \(e^s\) and adds only polynomial costs. This proves a bound by \(\rho^{h+1-e} e^{Ns}\) times polynomial costs for every \(N>0\).

For \(s<-t\) expand the original cluster product and the comparison terms **separately**. For the former use the shift \(\rho^{d-e}\) and the unit configurations at \(s+t<0\). For each block remove its own external translation. Mixed blocks then satisfy (T) at normalized momenta, singletons (P). They have at most \(e^{-M s}\) growth, independent of the number of normalized momentum derivatives, since \(s\le s+t<0\) and the rapid power in (T) can absorb the rescaling per derivative. The endpoint lies in exactly one block in each allocation, so the restored phase in the joining variable has coefficient \(\pm e^{-s}(y'_i-\rho x_l)\) for some \(l\). This separation remains uniform. The other phases have modulus one, and any fixed number of derivatives on the *external* phases costs at most another fixed exponential independent of the integrations by parts. Each comparison mark has short bound from (P) with translation at zero. In these estimates one may replace \(\rho^{d-e}\) or \(\rho^{w-e}\) by \(\rho^{h+1-e} e^{-(h+1)s}\), since \(d,w\ge0\) and \(s<-t\). Thus the same integrations by parts give the same arbitrary rapid power, with uniform constants. The cross operation really uses only one independent joining momentum by the two cancellations in §6.

At \(s\ge0\) (AM) gives at least the one-unit saving of (U) on the nonempty word needed in this first join. Restored spectator phases cost at most polynomials in normalized variables. For the other terms of (AI) induct first in spectator cardinality, then order, then decreasing rank as in (AJ), with a finite rank bound enlarged by the spectator heights. Each remaining force contains an already treated nonempty error, multiplied at most by one bulk or spectator child. Thus it has the common factor \(\rho^{h+1-e}\), rapid decay to every power for \(s\le0\) by the short bounds, and exponent at most \(d-1\) for \(s\ge0\) by the table in §7. The integration from the short end preserves the rapid bound for \(s\le0\) and gives the same long bound on nonempty outputs, since earlier normalized arguments contract. The empty-word force integrates at infinity. Polynomial powers in \(t\) may increase finitely often. This proves the claimed bound after summing the spectator-only partitions and proves (AL).

### The remaining projection and the first possible obstruction

**PROVED.** Write \({\cal I}(u)\) for the *actual* physical polynomial-to-mark series under the basis and priceR premises, \(u=g_{\rm cpl}\). Preserve its lift in all dimensions. For a fixed \(w,k_*\), compare two finite-dimensional spaces of formal jets through \(u^{k_*}\). One contains (AL)'s auxiliary marks of weight \(w\). The other is \({\cal I}(u)V_w[[u]]\) truncated there. On their sum take the kernel \({\cal N}\) of **all** separated exterior readings on these single marks, at every order through \(k_*\), including the vacuum reading. If the two lifts of a tensor differ, use the formal sum of the two spaces with their respective lifts, retaining them separately. Take the \(t\)-polynomial one coefficient at a time. The exact remaining comparison is
\[
 \sum_{j\le k_*} u^j [L_{w,j}(y-t,x)]
              \ \in\ {\cal I}(u)V_w[[u]]+{\cal N}
                       \pmod {u^{k_*+1}} .
 \tag{AN}
\]
With the detection premise, (AN) at every such index and separated \(x\) is **equivalent** to the physical exterior characterization, given (W).

In fact, for necessity compare (AL) to a physical witness through \(w\), subtracting the already equal exterior readings of every smaller weight. Divide by \(\rho^{w-e}\). The remaining polynomial in \(t\) at each order and spectator must decay like \(O((1+t)^B e^{-t})\), hence vanish identically. This proves necessity by induction. Conversely the map of physical jets into the quotient by \({\cal N}\) is injective by the first nonzero order and free detection. Its inverse on its image is a fixed finite-dimensional linear map. Thus (AN) supplies unique polynomial coefficients, smooth on the separated set, with compact bounds and uniform finite degrees, from those in (AK). The restrictions to lower orders agree by injectivity there. They are multilinear by construction. Set them to zero on collisions. Substituting them into (AL) and using linearity gives exactly the required estimates. The grade projections then give Valid as in §11. An intersection of kernels on this finite-dimensional space can be reached with a finite subset by strict dimension descent. This existence observation does not give a certified stopping rule for a proposed list of tests. In particular the interacting null space cannot be replaced automatically by its free part.

At weight zero (AB) is recovered. At one the enlarged invariant space vanishes by §10. At weight two the only possibility in the enlarged space is
\[
       \tfrac12\, C^{ab}_{\mu\nu} A_\mu^a A_\nu^b,\qquad
       C^{ab}_{\mu\nu}=C^{ba}_{\nu\mu},
       \tag{AO}
\]
with invariant color tensor. Indeed singletons have no invariant color and the only dimension-one ghost has nonzero ghost number. There is no physical field at that weight. Moreover the free exterior tests detect **every** tensor (AO). For fixed \(\mu,\nu\) take a physical axis \(\tau\) different from both. Use one quadratic spectator at \(r e_\tau,\ r>0\), the polynomial
\(\sum_{a,b}\overline{C^{ab}_{\mu\nu}}F_{\tau\mu}^a F_{\tau\nu}^b\)
for that pair of indices. It is invariant and uses order-zero curvature. By the single curl of (X) the covariance of \(A_\alpha^c(0)\) with \(F_{\tau\mu}^a(r e_\tau)\) is \(\delta^{ca}\delta_{\alpha\mu}G'(r)\), with \(G'(r)\ne0\). The free reading is \((G'(r))^2\sum_{a,b}|C^{ab}_{\mu\nu}|^2\), the two assignments cancelling the half. Other self-pair terms disappear by the same powers as in §8. One may apply the test to a fixed polynomial coefficient. At the first nonzero coupling order no lower term can mask this free reading. Thus at this weight (AN) says **exactly** \(L_{2,j}=0\) in (AO), coefficientwise. There is no latitude to call a nonzero tensor there an invisible gauge term.

In fact \(L_{2,0}=L_{2,1}=0\) directly. Work at \(h=2\) and \(d=2\) on two external gauge legs. No higher rank admits a subtraction at this horizon. The only lower-weight possible literal is constant, so has no such output even with bulk interactions. At order zero every exposed gauge leg is differentiated by its original linear curvature factor. At zero momentum the two-leg value vanishes for every finite \(s\), giving the first assertion by (AK). At order one the earlier weight-two correction is therefore absent as well. A leg on an unchanged linear factor still kills the value. In a mark of order one there is a single nonlinear choice. An extra covariant-derivative commutator has just one undifferentiated new field and the curvature inside still differentiates its own linear leg. If both undifferentiated fields come from a nonlinear curvature, they occur together in a bracket. The other possibility is two exposed legs at the sole cubic bulk vertex. Its two gauge colors likewise occur in the alternating structure tensor. In either case the remaining contracted coefficient has one free adjoint index and is invariant, hence zero. This reasoning survives MS projection since an external derivative factors through each preparation containing that slot as its fixed momentum polynomial, and color maps commute with each integration and projection. It also applies to a product of blocks. Thus the zero-momentum value is again identically zero, and (AK) proves the assertion. This proves the physical exterior bound through cutoff two also at coupling order one. At order zero §11 covers every cutoff.

**PROVED (reduction).** At order two no earlier weight-two literal remains, so (AK) is the large-\(s\) limit of the grouped two-gauge-leg value at zero momentum. Two separate vertices can supply the legs. The one-bracket argument ends here.

## 13. The two-leg cancellation at order two

**PROVED.** For every homogeneous cluster in the public invariant films of a simple gauge,
\[
                        L_{2,2}(y,x)=0.
                        \tag{AP}
\]
Thus the direct physical estimate at cutoff two runs through coupling order **two**. The following argument uses the common bare lift, §5 and the regulator. It does not assume gauge independence of renormalized amplitudes.

**Reduction to a flat constant background.** Every invariant color bilinear form is symmetric here. For its real or imaginary antisymmetric part use the invariant metric to write the form with a skew operator \(T_0\). Invariance under the one-parameter subgroups makes \(T_0\) commute with every \({\rm ad}_X\). Thus \([T_0 X,Y]=T_0[X,Y]\), by applying commutation to \([Y,X]\). The product \(T_0{\rm ad}_X\) of commuting skew operators is symmetric, but is also \({\rm ad}_{T_0 X}\), hence skew. It vanishes, so \(T_0 X\) is central and zero. This proves the claim for each pair of spacetime indices. Consequently (AO) is symmetric separately in spacetime and in color. By polarization in the two spaces it suffices to test \(A_\mu=v_\mu X\) with one real color \(X\) and any real four-vector \(v\).

Select the two zero-momentum external slots by replacing the gauge field by \(\alpha+\lambda v X\) at the original vertices and taking the coefficient of \(\lambda^2\), leaving \(\alpha\) to be contracted. This gives half the second derivative on these inputs. Use the graph expansion of \(F_a\), so every component must meet a cluster mark. Counterterm projection commutes with this selection because on a part containing an attachment it is contraction with fixed \(z\)-independent external data, at the actual zero momenta. It is performed after that part's internal sums and before any further contractions as in §5. Selection sums over all attachments, including at the bulk vertices.

Write \(u\) for the coupling, \(\sigma=u\lambda\). In each surviving term the power of \(\lambda\) is no larger than the power of \(u\). In fact the constant field has zero curl and brackets with itself vanish. A curvature becomes
\[
 D_\mu\alpha_\nu-D_\nu\alpha_\mu+u[\alpha_\mu,\alpha_\nu],
 \qquad D_\mu=\partial_\mu+\sigma v_\mu{\rm ad}_X.
\]
A covariant derivative becomes \(D_\mu+u\,{\rm ad}_{\alpha_\mu}\). These are literal expansions of M/Motif/Pulp:10–19 and M/../FVA2/Position/Echo:18–27. In the bulk use the difference of the two curvature squares with and without the interaction from M/Motif/Receipt:13–21. The free square is unaltered by a constant. At \(u^2\lambda^2\) every factor must therefore have equal powers. Only the **linear** \(D\)-curvatures and their \(D\)-jets remain at the marks. At the bulk only the quadratic change in the gauge kinetic form and a possible quadratic ghost vertex remain. Ghost components then have no connection to the marks. They are absent by normalization. The equal-power selection is valid during expansion of preparations as well, since projections are linear and preserve the counts. In particular a bracket of two copies of \(X\) at one vertex vanishes before the other edges are contracted.

**No hidden subtraction on the resulting chains.** The quantum gauge slots at bulk vertices are now bivalent. The graph is a pairing of individual linear jet occurrences at the marks, with a possibly empty chain of bivalent vertices on each pair. There are no pure bulk cycles since they would be disconnected. The chain keeps one momentum throughout because every background leg has zero momentum. To see why the pairing rule has no additional factorial, choose one orientation from the named endpoints of a pair, order its intermediate vertices along the path, and distribute the numbered bulk vertices among those ordered paths. The permutations cancel the bulk factorial. The two choices of quantum slot at each quadratic vertex cancel its quadratic half. This is precisely the geometric series of propagator insertions.

A pure loop part that is 1PI must consist of one or more complete return paths at a single mark. Any unfinished path has a separating edge, and a path between distinct marks is excluded. For a return path between jet orders \(j,j'\), with power \(\sigma^b\), the overall length exponent is
\[
                      -D-j-j'+b,\qquad 0\le b\le2 .
                      \tag{AQ}
\]
Indeed the two linear endpoints have joint momentum degree \(2+j+j'\) before substitutions, a bulk quadratic change of order \(l\) has degree \(2-l\), and each line gives length degree 2 after rescaling its momentum, with one integration of degree \(-D\). One loses one momentum for each \(\sigma\) at the endpoints. The exponent at \(z=0\) is strictly negative. To check the continuation, put the largest length of the path at 1 in each sector. Every proper remaining edge set on that path is a forest, integrable by the no-close bound of §3. The normalized integrand at zero external background momentum thus gives a finite holomorphic angular factor. The only common length integral is the continued monomial \(R^{-D-j-j'+b}/(-D-j-j'+b)\), \(R=e^s\). Other jet factors at this mark involve independent momenta, since there is no conservation constraint there. Retain their output indices as needed. Multiple returns factor into independent path integrals with the same conclusion, with tensor coefficients contracted at the mark. This factorization holds first in the parameter half-plane, then by continuation. By induction any smaller return stop already vanishes on these data. The argument allows arbitrary momenta on the other quantum legs, so it applies before insertion in the quotient. Thus there is no pole on the selected data and any return path disappears at the long end, provided the different-site paths are bounded there.

**Different-site paths and removal of the cutoff.** With the regulator removed use an orthonormal complex eigenbasis of the real skew operator \({\rm ad}_X\), with eigenvalues \(i\beta\), \(\beta\) real. The invariant bilinear color metric pairs opposite eigenvalues. Orient a path with momentum \(q\) and charge \(\beta\) at its first mark. Write
\[
 Q=q+\sigma\beta v,\quad M(q)=q^2 I-qq^\top,\quad
 C(q)=\Pi_{q^\perp}/q^2,\quad V=M(q)-M(Q).
\]
The sign of \(V\) follows from the negative curvature square, which is \(-\alpha^\top M(Q)\alpha/2\) on the paired modes. The other endpoint uses \(-Q\). At upper length \(R\) replace \(C(q)\) by \(\chi_R C(q)\), \(\chi_R=1-(1+R^2q^2)e^{-R^2q^2}\), by integration of §2. The chain sum is the corresponding expansion of
\[
               C+CVC+CVCVC+\cdots
               \tag{AR}
\]
through degree two, with the curls and extra derivatives using \(Q\) at the ends.

For clarity, the uncut homogeneous symbol of each term including endpoints, at coefficient \(b\), is bounded by \(c|q|^{j+j'-b}\) by degree and smoothness on the sphere. This is locally integrable even at \(b=2\) and has polynomial growth. For a path with \(n\) lines the difference from the cutoff symbol is bounded by
\[
     c |q|^{j+j'-b}\, n (1+R^2q^2)e^{-R^2q^2}.
\]
It has \(L^1\) norm \(O(R^{-4-j-j'+b})\) by scaling. The Fourier interpretation at finite \(R\) is justified by first keeping a positive lower length. The multiplier per line then uses \(\chi_R-\chi_\epsilon\), bounded by 1, and converges on Schwartz tests by domination. For a distinct-site chain its separated value also converges locally uniformly by (T) and the pure tree bounds by treating its two linear endpoint factors as the two marks and its constant background legs as external slots at zero. It has no pure loop. Thus the distributional limit agrees there with the separated kernel. To see smoothness of the uncut transform away from zero, separate a neighborhood of \(q=0\) with a smooth cutoff, then integrate by parts on the complement in the direction of the position, enough times to make the differentiated symbol integrable at infinity. The same works after multiplying by any fixed polynomial in \(q\), using further derivatives. Equivalently use an expanding smooth upper momentum cutoff in this argument, whose differentiated boundary terms vanish with the same choice of derivative count. This proves the required boundedness and identifies the long limit, without ever assigning an ordinary UV integral to a return path.

At \(q\ne0\) the uncut series (AR) is the inverse of \(M(Q)\) compressed to \(q^\perp\), extended by zero on \(q\). Its constant term there is invertible. For a right-end curl source \(b_0\) with \(Q\cdot b_0=0\), the solution satisfies \(M(Q)u_0=b_0+c q\). Contract with \(Q\). Since \(Q\cdot q\) has nonzero constant term, \(c=0\) formally. Then \(u_0-b_0/Q^2\) is parallel to \(Q\) and the other curl kills it. The full result including jets is therefore just the ordinary free curvature-pair symbol evaluated at \(Q\). This argument keeps the Landau projection at \(q\) throughout.

Through second order this shift of the symbol is also a shift in the sense of distributions. The derivatives through order two of the original symbol of degree \(j+j'\) are locally integrable. In integrating by parts across a sphere of radius \(\delta\) about zero the surface terms have powers at least \(\delta^{3+j+j'-1}\), so there is no contact at \(q=0\). Hence in position space one obtains the free answer times
\[
                  e^{-i\sigma\beta v\cdot(x_i-x_l)}
\]
through degree two for a pair from \(i\) to \(l\). All phases together are the action at each mark of the adjoint rotation generated by \(-\sigma (v\cdot x_i)X\) on its free jet factors. Every individual film is invariant under this action. Equivalently each nonzero invariant color component has zero sum of incident charges by differentiating this rotation. The total degree-two term is zero. This proves (AP), by polarization and (AK). The argument is restricted to the coefficient with two background legs and two powers of the coupling. At higher coupling orders interacting fluctuation vertices remain.

## 14. How much regulator independence follows?

**PROVED.** There is some freedom even before finite field conversions. In the ordinary prescription let different original edges have bounded measurable multipliers \(m_e(s)\) on their log-length measures. Assume they equal 1 below \(T\), vanish above \(T+c\) and have a uniform absolute bound, for a fixed \(c\ge0\) as \(T\to\infty\). Allow them to depend on \(T\). In subgraphs restrict the same edge assignments. The tensor MS poles are unchanged at finite \(T\), and the long separated scalar answers agree, locally uniformly on the small disc of §7 and with the same position derivatives. This includes a bounded ratio of sharp upper lengths and smooth transitions on that band. It concerns the infrared cutoff.

For the proof work per labelled sector with its proper stops included. Below \(T\) use the previous answer. To reach \(S\in[T,T+c]\) add
\[
       \int_T^S m_e(s)\,
       \mathrm{Force}_{e,s}(\text{modified full children up to }s)\,ds
\]
at its root edge \(e\), keeping the original signed stop. The identity with the modified expanded parameter prescription follows by splitting at \(T\) on the parameter half-plane for each quotient and continuing as in §4. Descendants on the strip use bounded multipliers and the same domination. Induction makes the addition holomorphic at zero. Thus redoing pole selection on the modified preparation gives the very same stop. Cutting and grafting preserve all surviving edge factors. The bridge factorization still holds with its own multiplier. This proves the assertion about the ordinary recursion, including the distinction between a weight on a surviving line and a weight on an integrated local vertex.

On the strip, evaluating at \(e^{-S}P\), every intermediate normalized input has an additional contraction \(e^{s-S}\) or \(e^{T-S}\). The pure bounds of (U) propagate with exponent \(d-H\) since the close adds \(-i-j\) to \(d+i+j-H\), and the bulk bridge adds \(4-i-j\) to \(a_1+i-4+a_2+j-H\). For either sign of the exponent, integrating on a band of width \(c\) preserves the bound up to a constant, since \(e^{\alpha(s-S)}\le e^{|\alpha|c}\). Count the same regulator losses by original edges. The mixed estimates propagate by the table of §7. Thus the extra strip at empty word tends uniformly to zero by the negative scalar force exponents, with the constant singleton unchanged. A finite sum of products gives the assertion. This proves equality of the actual separated limits for this family of alternatives. No claim follows for changing the UV extension, subtracting finite parts in a different tensor algebra or choosing an unrelated calibration.

## 15. Verification record

**CHECKED (Codex).** I used the supplied copies and the named external references for the problem statement and subtraction convention. The staged lane revision is supplied provenance. The file checks compare with the local release manifest and do not authenticate a repository revision. I did not run the November construction, inspect its whole dependency proof or change the team's record. The report and the scratch directory ym4d-S-2520 are the only outputs. Scripts, logs and the single updated checkpoint are in that directory.

**CHECKED (Lean 4.36.0 kernel on the Mini, standalone Std files).** Probe.lean checks the named-edge test, fee count, powers and a determinant polynomial identity. Calibration.lean checks the cleared chiral component identities, the valence implication and the exponent sums. Cut.lean proves the two directions of walk transport with connected fibers and lifting of each surviving quotient edge, used in §5 after any outside deletion, and checks the general dimension sums. The connected-fiber hypothesis holds because all internal edges of each connected stopped part are still present. These are finite or algebraic checks. The analytic estimates, graph bijection as a whole, identification with the November definitions and all-order conclusions are written proofs. They have not been formalized in Lean.

**CHECKED (failures).** Two preliminary versions of the theta check failed. The first tried sorting triples without an order instance. In the second, kernel reduction of the sorted lists of numerical keys got stuck. The resulting placeholder diagnostics in probe.log and probe2.log are rejected. In both failed logs the axiom lines were verbatim

```text
'S2520.theta' depends on axioms: [propext, sorryAx, Quot.sound]
'S2520.normalized' does not depend on any axioms
'S2520.scaling' does not depend on any axioms
'S2520.allFaces' depends on axioms: [propext]
```

**CHECKED (successful runs).** The final theta proof compares the explicit lists in reverse order by kernel reduction. Each run used kernel.zsh with the specified compiler and ~/.elan/bin/lean -j1 -M 4000 on the indicated file after memory_pressure. The two preliminary preflights each reported 66% free. The successful logs below include all #print axioms lines verbatim.

**probe3.log**  ·  66% free

```text
Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
'S2520.theta' does not depend on any axioms
'S2520.normalized' does not depend on any axioms
'S2520.scaling' does not depend on any axioms
'S2520.allFaces' depends on axioms: [propext]
```

**cal1.log**  ·  60% free

```text
Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
'S2520.sameChirality' depends on axioms: [propext]
'S2520.decomposition' depends on axioms: [propext]
'S2520.cubicStar' depends on axioms: [propext, Classical.choice, Quot.sound]
'S2520.powers' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**cut1.log**  ·  61% free

```text
Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
'S2520.splice' does not depend on any axioms
'S2520.projectWalk' does not depend on any axioms
'S2520.liftWalk' does not depend on any axioms
'S2520.sameComponents' does not depend on any axioms
'S2520.improvedPowers' depends on axioms: [propext, Classical.choice, Quot.sound]
```

**CHECKED (Codex, bookkeeping).** The script verify.py parses the cited file ranges, checks their endpoints and November source hashes, and checks theorem names, preflights, successful transcripts and report boundaries. The first inventory is in inventory.log. The source check in verification.log found all parsed spans in bounds, matching manifest hashes for 123 November files and all 13 theorem transcripts present in the passing runs. The two lane inputs were checked for line bounds and hashed separately. The concluding file check is in final-check.log. These checks are independent of a release build and provide no proof of imported propositions.

**CHECKED (machine limitation).** I invoked nice with the single-thread environment for the small Python bookkeeping and text-editing scripts. The sandbox denied setpriority. The scripts ran and the priority reduction could not be confirmed. The first lines of inventory.log and verification.log show the warning. A process-status check and the system background scheduling alternative were also denied. No numerical simulation was run. The final check uses ordinary file and text utilities. The Lean runs used the specified thread, memory and preflight settings independently.

## 16. What can be used

**PROVED (scope of the written results).**

| Data | What the comparison supplies | Required inputs or boundary |
|---|---|---|
| (14), (21), (O) | Zero difference of the two specified bare germs and zero difference of the two nonempty subtraction sums, to every Laurent order. The total is regular. | Finite perturbative order, all stated words and test levels, common lifted Wick rules and tensor MS, any finite \(T,y\). Bulk on conservation, one mark with arbitrary spur. Booked law as in §2. |
| (P), (V), (W) | Actual regulator removal and the long scalar limit, all separated moments with any finite number of insertions, also the IR variants of §14. | Same literal tensors. The public polynomial reading needs the deck, basis and invoice identifications of §2. No diagonal extensions or general long-limit theorem for off-shell vertices. |
| (X), (Y), §9 | Free Maxwell reading, signed cubic normalization, common formal field and coupling conversions and the specified smooth adjustment. | Common admissible menu for conversion. Availability or selection of the menu is an input. |
| (AL), (AN), (AP) | Exterior expansion to arbitrary weight and order in the enlarged gauge-fixed space. Exact projection criterion. Direct physical exterior estimates for every weight at order zero, through weight one at every order and through weight two at orders one and two. | Simple gauge, invariant public films. Free detection for uniqueness and the equivalence formulation. No interacting OPE import for the direct estimates. |
| (AF), (AG), Ward series | Equality of the full physical **formal reference** reader and its conversion at every finite horizon, and of the unique stress series. | Conditional on the indicated determination and uniqueness interfaces in §11. A proof of the underlying physical theory is outside these implications. |

**ARGUED (choice of first open obligation).** In a direct derivation without the imported interacting determination, order the remaining questions first by horizon, then by coupling order. The next one is
\[
    \lim_{s\to\infty}
     F_{a,3}(s,y;\,(A_\mu^a,0),(A_\nu^b,0))=0
     \quad\text{for every admissible cluster at separated unit positions}.
\]
The subscript \(a\) denotes the cluster. Superscripts designate color. Equivalently test the rank-two constant (AK) at weight two and order three, at all reference parameters, or its polynomial in \(y-t\). The limit exists by (AJ)–(AK) and the lower cancellations. The remaining terms now include a fluctuation interaction. The shifted free covariance argument alone does not decide them. On inputs of fixed internal grades \(k_i\) the total rank before joining has parity \(\sum_i k_i+n\) at coupling order \(n\) by §5 and the marked rank formula, and joins remove two slots. Thus at order three only odd \(\sum_i k_i\) need testing. One may remove unit inputs. For a single remaining nonconstant site the limit is already zero by (P) since its height is at least four, so at least two such sites are needed. A nonzero value would obstruct the physical exterior estimate at that horizon by the quadratic spectator in §12. No such value has been found. If the public determination is imported, (AN) implies the cancellation at every order.

For an identification across genuinely different UV schemes the extra obligation is a justified map of the lifted field representatives, including evanescent and redundant operators, and proof of equality after the allowed finite changes. No universal such map was postulated. For the Clay goal, even accepting the whole formal comparison leaves the link to actual measurements of the **same** nontrivial theory. For example N/PerturbativeMatching/{Correlations:17–71,OperatorProducts:20–70} require small-distance remainders for the measured correlations and fields, including shape derivatives, with the specified clock and frame. No such physical error estimate, reconstruction or spectral lower bound follows from the formal graph estimates here. The reference scales impose no physical box side.

RESULT: PROVED on paper that the differences in (14) and (21) vanish as full germs at every finite order in the common conventions, with regular total, separated position limits, shared calibration under its stated premises and the enlarged exterior expansion (AL). No surviving discrepancy was found. Two preliminary Lean tests failed and were corrected. The public all-weight physical OPE comparison transfers conditionally. The first unproved direct projection is the weight-two zero-momentum tensor at coupling order three for odd total internal grade. Equivalence across arbitrary schemes and the physical mass gap remain unproved.
