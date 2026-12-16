# Orientation-forest plaquette deletion and a MAP sign-fiber compression

OpenAI GPT-6.2 research lead, 15 December 2026. Pure four-dimensional isotropic Wilson SU(2), probability Haar on each raw link. Working deductions from the uniform rectangular pressure bound (H17.1) in [heat17](heat17.md). Use the simultaneous nonnegative-coupling transfer folding of [audit19](audit19.md) (rederived in outline below). No passing seed or continuum construction is assumed. The result improves the **actual thermal** sign-fiber deletion error across all cuts, not merely stationary sign concentration.

## 1. An orientation graph, not a count of removed degrees of freedom

Consider periods \(n_i\ge4\), \(i=0,1,2,3\), volume \(V=\prod_i n_i\), fixed \(\beta\ge2\). Denote the six plaquette orientations by edges of the complete graph on four axes. For \(D\) a subset of these orientations let \(Z_D\) be the raw partition with zero coupling on all faces in \(D\), otherwise the ordinary Wilson coupling \(\beta\) with \(h_f=1-\operatorname{Re}U_f\). Put \(Z=Z_\emptyset\).

Let the *retained* orientation graph \(K_4\setminus D\) have \(k\) connected components. Choose a rooted spanning forest within it, with parent axis \(p(i)\) for each nonroot axis \(i\). Define
\[
 J=\sum_{i\ {\rm nonroot}} V(1-1/n_{p(i)}).
\]
There are \(4-k\) such axes. There are exactly \(J\) selected retained plaquette coordinates that are mutually independent probability Haar under raw link Haar, without independence of the corresponding Wilson fields.

To see this, leave every root-direction link free. Process nonroot axes in parent-first order. For each \(i\) and each line parallel to its parent axis \(p=p(i)\), indexed by all other coordinates, leave \(U_i(x)\) at \(x_p=0\) free. In successive layers \(0\le x_p<n_p-1\), replace the yet unused child link \(U_i(x+\hat p)\) by the oriented plaquette of type \(p,i\), based at \(x\). The two \(p\)-direction links are already known everywhere (the parent has already been processed); \(U_i(x)\) is known from the preceding layer or the free base link. Inversion and multiplication by known group elements recover the new \(i\)-direction link from the new plaquette. These changes are a triangular sequence of conditional Haar-preserving bijections, on all layers except the wrap. Different lines at this step use disjoint child-direction variables. Reconstruction of a whole parent direction, not just its selected plaquettes, precedes its children. No gauge fixing is needed. Thus the free links and all selected plaquettes have product Haar reference measure; the selected faces are distinct because different children use different forest edges and each layer's origins are distinct.

With \(z_1(\beta)=\int_{SU(2)}e^{-\beta(1-\operatorname{Re}U)}dU\le C\beta^{-3/2}\) (integrate \(\sin^2\theta\,e^{-\beta(1-\cos\theta)}\) on \(0\le\theta\le\pi\)), dropping every other nonnegative action bounds \(Z_D\le z_1(\beta)^J\). Divide by (H17.1). For \(D\ne\emptyset\), after relaxing nonpositive terms,
\[
 \frac1V\log\frac{Z_D}{Z}\le C+
  \frac32\left(k-1+\sum_{i\ {\rm nonroot}}\frac1{n_{p(i)}}\right)\log\beta .             \tag{M19.1}
\]
For \(D=\emptyset\) instead use the exact cost zero. In particular \(k-1\le |D|/2\): isolating two connected components needs at least three deleted edges, three components at least five, and four components six. The sum is at most \(3/n_{\min}\). Thus the cost per deleted orientation is at most \(C+(3/4+9/(2n_{\min}))\log\beta\), including when all orientations are deleted. This is substantially less than charging the full isotropic pressure exponent \(9/2\) per deleted orientation. More significantly, if the deleted orientations are a subset of a fixed complement of one spanning tree, use that same tree throughout. For deletion of any subset of the *spatial* three orientations, use the temporal star parent \(0\) for all other axes, giving
\[
 \frac1V\log(Z_D/Z)\le C+\frac{9}{2n_0}\log\beta\qquad
              (\emptyset\ne D\subset\{12,13,23\}).                                  \tag{M19.2}
\]
This bound is for arbitrary spatial extents, including very short temporal length. It is independent of \(V\) after dividing by \(V\), but there is an explicit finite-period price.

## 2. Fold arbitrary marks with the full tilt

Take a deterministic set \(S\) of distinct faces, change precisely those couplings to zero in the numerator of the full exponential moment. For a time-neutral experiment the action and mark are the *signed* ones, with the actual twisted seam and its twist weights before normalization.

In one axis of period \(P\), write slice tangential multipliers \(M_j>0\) and crossing kernels \(K_j\ge0\) with the chosen nonuniform nonnegative crossing coefficients (zero coefficients are allowed). The latter are positive semidefinite by the same product inner-product exponential and commuting gauge projection used in (H17.3), including the Haar average. Each step is \(B_j=M_j^{1/2}K_jM_{j+1}^{1/2}\). Use trace Schatten Hölder on this nonselfadjoint chain, separating any closing flat twist unitary of norm one; then factor \(K_j^{1/2}\) and apply the Schatten \(2P\) bounds to both factors. This gives the product over \(j\) of the two homogeneous-in-this-axis partitions formed by copying crossing marks at \(j\) and tangential marks at \(j\) or \(j+1\), each raised to \(1/(2P)\). Precisely the norm of \(M_j^{1/2}K_j^{1/2}\) in \(S_{2P}\) is \([\operatorname{Tr}(M_j^{1/2}K_jM_j^{1/2})^P]^{1/(2P)}\), and similarly for the other factor. All these traces are ordinary untwisted and the argument works for arbitrary spatially varying marks. A seam unitary commutes with the gauge projection, tangential multipliers and the crossings since all spatial transformations are the same flat center flips on both boundaries. The signed crossing at the seam is exactly the kernel with that flip applied on one boundary. See audit19 for the trace-class details.

Repeat for the other three axes: each branch is taken with its fractional exponent, so the product is a geometric average over fully orientation-uniform deletion models. Replicating a tangential pattern from layer \(j\) or \(j+1\) and a crossing pattern from \(j\) preserves the *mean fraction of marked faces of each orientation* in this average. Indeed for an orientation either all its face origins in a layer belong to its tangential pattern or all belong to its crossing pattern, and the uniformly averaged \(j\) (or \(j+1\)) is uniform modulo the period. This remains true after every replication, even though different orientation marks in a branch are dependent. At the end \(\mathbb E_{\rm fold}|D|=|S|/V\). This fold expectation is over deterministic replication branches, not a probability law of Wilson fields. In particular \(\Pr_{\rm fold}(D\ne\emptyset)\le |S|/V\).

Using (M19.1) in the geometric average, with the exact no-mark cost, gives
\[
 \mathbb E_{\rm ordinary}\exp(\beta\sum_{f\in S}h_f)
   \le [C\beta^{3/4+9/(2n_{\min})}]^{|S|}.
                                                                            \tag{M19.3}
\]
In the neutral positive experiment the same numerator comparison is uniform in the closing twist, and averaging/normalizing divides by \(W_0\ge Z/8\); multiply the bound by eight. For a two-arc neutral law, move the two seams to one by the exact flat changes of variables of audit18, preserving signed insertions. For \(S\) drawn wholly from spatial orientations, (M19.2) gives instead
\[
 \mathbb E \exp(\beta\sum_S h_f)\le C_0 [C\beta^{9/(2u)}]^{|S|},\qquad
 C_0=1\ {\rm ordinary},\quad 8\ {\rm neutral},                  \tag{M19.4}
\]
where \(u=n_0\) is the time period. No independence of the plaquette events or absolute smallness of \(|S|\) is required. This is a full-Wilson-coupling tilt. In particular at \(u\ge c\log\beta\) with fixed \(c>0\) the per-face price in (M19.4) is bounded by a constant independent of all periods. At short periods retain the explicit power of \(\beta\).

## 3. A common slice sign decoder whose disagreement is much rarer

Take spatial side \(n\ge4\), \(N=n^3\). On one spatial slice write \(B\) for the adjoint record and choose measurable lifts \(b_e(B)\). The actual parity \(c\) of the spatial face cochain of link signs belongs to the exact code \(C_s=\operatorname{im}\delta:C^1\to C^2\) on the three-dimensional spatial torus. Let
\[
 c_*(B)=\arg\max_{d\in C_s}\sum_{f\ {\rm spatial}}\operatorname{Re}(b_{\partial f})(-1)^{d_f}.
\]
This is a **test** spatial Gibbs MAP label. The true conditional parity law at a finite-temperature slice of a four-dimensional Wilson model need not equal that spatial Gibbs law. We only use maximality and the actual four-dimensional full-tilt moment, not that identification.

Ties have raw Haar measure zero. Indeed for any two candidate words at a lifted configuration the difference is a nonempty signed sum of elementary face characters. Distinct spatial faces have at least one link used only in the first of the pair, hence their characters are orthogonal in product Haar by integration over that link. Each has positive squared norm. The signed sum is a real analytic function of the independent SU(2) link variables and is not identically zero. Its zero set is Haar-null on the connected product. There are finitely many signed sums for a finite slice, and lifting signs only permutes this finite set. Ordinary and positive twisted Gibbs measures have densities relative to Haar, preserving this null property. Under changes of lifts, vertex gauges or any flat sign operation, the label transforms by the same code translation as the actual c; uniqueness gives equivariance almost everywhere. On the tie set one can reject all fibers without altering any integrals. Thus all tests of the Hamming distance \(d(c,c_*)\) are bona fide gauge- and flat-invariant spatial multipliers.

Disagreement \(D=c+c_*\) is an exact primal two-cochain and its dual is a closed mod-two edge set in the three-dimensional spatial torus. Split into connected components by shared dual vertices. Each is closed (all vertex incidence even), contains a cycle, and has at least four edges: a period-\(\ge4\) cubic lattice has no loops, doubled edges or triangles. A component with nontrivial homology has at least \(n\) edges, by projection onto a winding direction. Each exact component \(\gamma\) can be removed from \(D\) leaving an exact cochain, hence maximality of \(c_*\) forces its activity relative to the *actual* word,
\[
 w_\gamma=\exp[-2\beta\sum_{f\in\gamma}(1-h_f)],
\]
to be at least one. Equivalently \(\sum_\gamma h_f\ge|\gamma|\). The sum \(D_{\rm ne}\) of **all** nonexact components is also exact (subtract the individually exact components from \(D\)). If nonempty, its combined activity is likewise at least one by removing all those components together. It may be invalid to remove a single nonexact component; we do not do so.

Set \(b=C\beta^{9/(2u)}e^{-\beta}\). By (M19.4) and Markov, for every fixed spatial subset \(S\) the probability of its combined activity being at least one is \(\le C_0 b^{|S|}\). Let \(F=3N\) and \(D_1=12\) be a safe bound on face adjacency degree (a dual edge meets at most ten other edges). At most \(D_1^{2(s-1)}\) connected size-\(s\) sets contain a specified edge (deterministic spanning-tree depth-first walk). Sum this bound over possible roots and over \(s\ge4\); it bounds expected *total size* of exact components of \(D\) by
\[
 C_0 F \sum_{s\ge4} s D_1^{2s} b^s .
\]
For a union of nonexact components of total length \(s\ge n\), the number of components is \(q\le s/n\). For each \(q\) choose roots in at most \(F^q\) ways, their sizes by at most \(2^s\) compositions, and rooted connected sets by \(D_1^{2s}\) choices. Summing over \(q\le s/n\) costs at most another \(2^s\). Ignoring overlaps and admissibility increases the count. Since \(F^{1/n}=(3n^3)^{1/n}\) is bounded absolutely for \(n\ge4\), the number of such unions is at most \(C_1^s\). Therefore \(\Pr(D_{\rm ne}\ne\emptyset)\le C_0\sum_{s\ge n}(C_1 b)^s\); its expected size is at most \(F\) times that bound. Uniformly for all \(u,n\ge4\) and all sufficiently large \(\beta\), \(b\to0\) (even using \(u=4\)), so both series converge with constants independent of \(n,u,\beta\). As \(n\ge4\) we conclude
\[
 \boxed{\ \mathbb E d(c,c_*(B))\le C N[\beta^{9/(2u)}e^{-\beta}]^4.\ }           \tag{M19.5}
\]
Use the same statement for stationary cylinders by taking the ordinary long-time limit at fixed \(n,\beta\). The bound there improves to \(CN e^{-4\beta}\). No extra sign uncertainty from spatial flat sectors enters the neutral fiber. This argument charges defects of the *MAP label*, not negativity of an arbitrary lifted face. Unencountered whole configurations can still have large mismatch. The corresponding cross-entropy bound of audit19 also works with this refined per-face tilt; the Hamming estimate here additionally controls an accepting fiber radius.

## 4. Thermal comparison with actual Perron normalization

Let \(T=R\Pi\) be precisely the neutral compact positive operator of [compress18](compress18.md), normalized by the original top, and \(M_0(u)=\operatorname{Tr}T^u\). Put \(G_a=1_{\{d(c,c_*)\le3Na\}}\), \(0<a\le1/2\). The number of retained parity words per adjoint slice is bounded simultaneously by
\[
 \sum_{j\le\lfloor3Na\rfloor}{3N\choose j}\le\exp(3Nh(a)).
\]
Here \(h(a)\) is binary entropy. For \(G_0\), use exact equality \(d=0\); this accepts at most one code label (almost every B has one). It need not be the all-positive face pattern. By (M19.5) and Markov, stationary and actual ordinary one-slice deletion probabilities are bounded by
\[
 \delta_a=\min(1,C\,\beta^{18/u}e^{-4\beta}/a),\quad
 \delta_0=\min(1,C N\beta^{18/u}e^{-4\beta}).
                                                                            \tag{M19.6}
\]
Apply (C18.1)–(C18.5) exactly as written, with these \(\delta\)'s: \(G_a\) is a common multiplication projection and commutes with \(\Pi\); in the ordinary period law the insertion is the actual one before normalization; the neutral trace of this insertion is at most eight times the ordinary deletion mass in relative units. The union bound in the \(T\)-kernel path law costs at most \(8u\delta_a\); the truncated top is at least \(1-\delta_a\) by vacuum concentration. In particular if \(T_a=G_aTG_a\) and \(r_a=\|T_a\|\),
\[
 \max(0,1-8u\delta_a)\le
 \frac{r_a^{-u}\operatorname{Tr}T_a^u}{M_0(u)}
 \le(1-\delta_a)^{-u}\qquad(\delta_a<1).
\]
The power/min-max and low subspace bounds from C18 hold as well. At \(u\ge c\log\beta\), \(a=e^{-\gamma\beta}\) for any fixed \(0<\gamma<4\), the relative thermal comparison holds with vanishing error whenever \(u e^{-(4-\gamma)\beta}\to0\), without a volume restriction. This improves the earlier Markov-negative-face time regime. The one-label compression now works when \(u N e^{-4\beta}\to0\), still not all physical box scalings. The effective kernel retains continuous adjoint variables and uses the preferred *valid* cochain, so the compatibility constraint and Haar fiber normalization of compress18 cannot be discarded. In particular, no small normalized heat or positive spectral edge follows without a new bound on this adjoint-dominated kernel.

For repeated independent complete path experiments the fold log price adds and the common-projection discarded probability is at most the sum over cuts and experiments; neither correlated cuts in one path nor components of one disagreement are independent draws. For a Gaussian massless control with a trivial binary fiber the MAP label is deterministic and every deletion cost is zero while the gapless modes persist. Also the rank-one parity fiber over the *continuous* adjoint base is never asserted to mean rank one of the transfer.

## Source follow-up

Reused the exact source pins in [reading-openai](reading-openai.md) and [reading-alpoge](reading-alpoge.md). At OpenAI's d8a83e95f2784780115951f4e26343f0de305676 read Euclidean intro.tex 12–118 (restrictions, mean-width prices and direct sums), arithmetic main.tex 432–520 (identity subblocks and size/divisibility rank argument), 2013–2064 (correction placement entropy and its assumptions), 6991–7084 (abelian code cut, unit coefficients), adelic 368–459 (weighted norm gaps bounded by height, place laws and wire movement), simultaneous 683–864 (common field restriction limits, followed by common convexity), and Dedekind 444–512 and 5813–5970 (residual digit freedom, explicit per-occurrence binomial cost and mask/activation pressure). The orientation-forest construction is a different, genuine Haar-coordinate price and the deterministic folding costs are simultaneous over all marks; conditioning solely on a selected orientation label would not remove the other triangle constraints. The mean fraction is preserved for each branch orientation, not by postulating independent masks. No arithmetic norm, divisibility argument or automorphic result gives M19.1–6.

Separately read [the original November outline](https://alpo.ge/remark.pdf) p. 1 and p. 4 items 8–10, 12, 14–16: iterated theta lifts of square-root depth, multiplicity, norm/divisibility cost, common period through seesaw/Bessel, and additional averaging. The December [project-zeros checks](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) report successful Lean checks; the actual source objects inspected again were from the unofficial mirror, not the official tarballs. At pinned e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92 read M40988 w155627,w873176; M29208 weighted shares definitions and w238839,w536640; M71675 w354439 (approximation, finite number-field alphabet, prime ideal norm constraint and rare exceptional terms); M56340 w621260 statement importing five constraints; M62381 w525077 square-root ceiling and absorption of logarithmic errors only for δ<1/2; M98999 w979540 subset restriction and displacement using nonnegative prime weights bounded by one; M13249 w528948,w442776 assembly calling w525077 and w979540; M58923 w085564 Galois extension reduction; M87040 w937773 analytic nonvanishing; M80051 w012975 completion. The common period in our sign test is the actual same thermal period throughout the folds and normalization; no theta-lift multiplicity or prime character average is imported. Still no matching of mirror bytes with archives, no dependency-wide proof audit or local Lean replay, and no independent verification of any Yang–Mills inference.

Scoped literature search on arbitrary plaquette coupling deletion/chessboard estimates found ordinary finite-temperature chessboard replication (e.g. *Finite Temperature SU(2) Lattice Gauge Theory*, eq. 2.6, cited as in the saved source notes); no matching orientation-forest or MAP Hamming estimate was located. This is not a priority claim. The [finite checks](map19.py) verify the graph count, triangular coordinate Jacobian analog on a finite abelian group, replication orientation bookkeeping, the nonexact family counting regime, and a MAP counterexample to arbitrary positive-label fixing. They do not check the Wilson pressure premise. Next: carry the stronger spatial sign projection into an actual normalized continuous adjoint transfer estimate, account for Perron normalization across short/long periods, or attack interacting matching independently. The full pure SU(2) goal and the general compact simple-group problem remain open.
